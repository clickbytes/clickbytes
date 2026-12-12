"""Lock generation must preserve Git status markers and reject borrowed parent HEADs."""
import contextlib
import io
import json
from pathlib import Path
from subprocess import CompletedProcess
import tempfile
import unittest
from unittest.mock import patch

import build_dependency_lock as lock


class LockTests(unittest.TestCase):
    def setUp(self):
        self.root = Path(self.enterContext(tempfile.TemporaryDirectory())).resolve()
        self.output = self.root / "registry/dependency-lock.json"
        self.output.parent.mkdir()
        self.paths = ["test/" + n for n in "ABCDE"]
        (self.root / ".gitmodules").write_text("".join(
            f'[submodule "{p}"]\npath = {p}\nurl = https://github.com/clickbytes/{p[-1]}.git\n'
            for p in self.paths), encoding="utf-8")
        for p in self.paths:
            (self.root / p / ".git").mkdir(parents=True)
        self.sha = "a" * 40
        self.status = "".join(f"{m}{self.sha} {p} (main)\n" for m, p in zip("  +-U", self.paths))
        self.wrong_root = False
        self.enterContext(patch.object(lock, "ROOT", self.root))
        self.enterContext(patch.object(lock.subprocess, "run", side_effect=self.git))
        self.enterContext(contextlib.redirect_stdout(io.StringIO()))

    def git(self, args, **kwargs):
        if args[1:] == ("ls-files", "--stage"):
            value = "".join(f"160000 {self.sha} 0\t{p}\n" for p in self.paths)
        elif args[1:] == ("submodule", "status"):
            value = self.status
        elif args[-1] == "--show-toplevel":
            value = str(self.root if self.wrong_root else self.root / args[2])
        elif args[-1] == "HEAD":
            value = self.sha
        elif args[-1] == "--show-current":
            value = ""
        else:
            self.fail(str(args))
        return CompletedProcess(args, 0, stdout=value, stderr="")

    def test_leading_spaces_survive_and_other_markers_remain_distinct(self):
        lock.main()
        rows = json.loads(self.output.read_bytes())["submodules"]
        self.assertEqual([r["submodule_status"] for r in rows], ["matched", "matched", "+", "-", "U"])

    def test_empty_directory_and_wrong_git_root_cannot_borrow_parent_head(self):
        marker = self.root / self.paths[0] / ".git"
        marker.rmdir()
        for wrong in (False, True):
            if wrong:
                marker.mkdir()
                self.wrong_root = True
            with self.subTest(wrong=wrong), self.assertRaisesRegex(ValueError, "Missing project checkout"):
                lock.main()
            self.assertFalse(self.output.exists())

    def test_malformed_line_preserves_existing_output(self):
        self.output.write_bytes(b"previous")
        self.status += "unexpected line\n"
        with self.assertRaisesRegex(ValueError, "status"):
            lock.main()
        self.assertEqual(self.output.read_bytes(), b"previous")
