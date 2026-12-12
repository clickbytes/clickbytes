"""Full-clone validation against real catalog identities and synthetic Git state."""
import contextlib
import io
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import validate_registry as registry


class RegistryTests(unittest.TestCase):
    def setUp(self):
        self.root = Path(self.enterContext(tempfile.TemporaryDirectory())).resolve()
        self.paths = [r["path"] for d in registry.load_json(registry.ROOT / "domains.json")["domains"]
                      for r in d["repos"]]
        for path in self.paths:
            (self.root / path / ".git").mkdir(parents=True)
        self.modules = self.root / ".gitmodules"
        self.modules.write_bytes((registry.ROOT / ".gitmodules").read_bytes())
        self.original = registry.ROOT
        load = registry.load_json
        self.refs = {}
        def data(path):
            name = path.relative_to(self.root)
            if name not in self.refs:
                self.refs[name] = load(self.original / name)
            return self.refs[name]
        self.enterContext(patch.object(registry, "ROOT", self.root))
        self.enterContext(patch.object(registry, "load_json", side_effect=data))
        self.enterContext(patch.object(registry.subprocess, "run", side_effect=self.git))
        self.stdout = self.enterContext(contextlib.redirect_stdout(io.StringIO()))
        self.marker = " "

    def git(self, args, **kwargs):
        pin = "a" * 40
        if args[-2:] == ["ls-files", "--stage"]:
            output = "".join(f"160000 {pin} 0\t{p}\n" for p in self.paths)
        elif args[-2:] == ["submodule", "status"]:
            output = "".join(f"{self.marker if i == 0 else ' '}{pin} {p}\n"
                             for i, p in enumerate(self.paths))
        elif args[-1] == "HEAD":
            output = pin if self.marker != "+" else "b" * 40
        elif args[-1] == "--show-toplevel":
            output = args[2]
        else:
            self.fail(str(args))
        return subprocess.CompletedProcess(args, 0, stdout=output, stderr="")

    def test_valid_aliases_and_counts(self):
        registry.main()
        for text in ("47 initialized", "48 programme assignments", "16 owners"):
            self.assertIn(text, self.stdout.getvalue())

    def test_duplicate_or_swapped_urls_rejected(self):
        source = self.modules.read_text(encoding="utf-8")
        a, b = [line.strip().split("=", 1)[1].strip() for line in source.splitlines()
                if line.strip().startswith("url")][:2]
        for altered in (source.replace(a, b), source.replace(a, "@temp@").replace(b, a).replace("@temp@", b)):
            self.modules.write_text(altered, encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "submodule source"):
                registry.main()

    def test_duplicate_mechanism_owner_is_case_insensitive(self):
        rows = registry.load_json(self.root / "registry/ownership.json")["mechanisms"]
        rows.append(dict(rows[0], mechanism=rows[0]["mechanism"].swapcase(), owner=rows[1]["owner"]))
        with self.assertRaisesRegex(ValueError, "duplicate mechanism"):
            registry.main()

    def test_uninitialized_conflicted_and_advanced_checkouts(self):
        for self.marker in "-U+":
            with self.subTest(marker=self.marker), self.assertRaises(ValueError):
                registry.main()
