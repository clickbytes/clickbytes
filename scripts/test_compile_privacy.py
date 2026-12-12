"""Synthetic public, historical and local private compile paths with isolated files."""
import json
import os
import tempfile
import unittest
from unittest.mock import patch

import compile as compiler


class CompilePrivacyTests(unittest.TestCase):
    def test_partial_refresh_and_cached_highlights(self):
        for private in (False, True):
            with self.subTest(private=private), tempfile.TemporaryDirectory() as root:
                self.exercise(root, private)

    def exercise(self, root, private):
        c = compiler
        cfg = json.loads(c.read(c.CONFIG))
        cfg["include_private"] = private
        with patch.multiple(c, CONFIG=os.path.join(root, "index.json"), CACHE=os.path.join(root, "cache"),
                            README=os.path.join(root, "README.md"), HIGHLIGHTS=os.path.join(root, "story.json")), \
                patch.dict(os.environ, {"GITHUB_OUTPUT": ""}), patch.object(c, "log") as logs:
            c.write(c.CONFIG, json.dumps(cfg))
            listed = []
            for name in ("uUl", "Other", "Broken"):
                p = {"name": name, "url": "https://github.com/clickbytes/" + name}
                listed.append(p)
                data = c.unread(p)
                data["source"] = "summary"
                data["hypothesis"] = "excluded-marker" if name == "uUl" else "outside-catalog-description"
                data["claims"] = [{"id": "test", "title": "test", "statement": "test", "status": "computed"}]
                c.write(os.path.join(c.CACHE, name + ".json"), json.dumps(data))
            c.write(c.HIGHLIGHTS, json.dumps({"key": "obsolete",
                    "text": "- stale-marker https://github.com/clickbytes/Other"}))
            with patch.object(c, "projects", return_value=listed), \
                    patch.object(c, "load_cache", wraps=c.load_cache) as cache, \
                    patch.object(c, "read_project", side_effect=ValueError("error-marker")) as refresh:
                self.assertEqual(c.main(["--only", "Broken", "--no-llm"]), 0)
                refresh.assert_called_once()
                self.assertEqual(refresh.call_args.args[0]["name"], "Broken")
                files = [os.path.basename(call.args[0]) for call in cache.call_args_list]
                self.assertEqual("uUl.json" in files, private)
                self.assertEqual(c.main(["--only", "Broken", "--no-llm", "--require-complete"]), 1)
            report = c.read(c.README) + str(logs.call_args_list)
            self.assertEqual("excluded-marker" in report, private)
            self.assertIn("outside-catalog-description", report)
            self.assertNotIn("error-marker", report)
            if not private:
                self.assertNotIn("stale-marker", report)

    def test_malformed_policy_precedes_cache_access(self):
        with tempfile.TemporaryDirectory() as root, \
                patch.multiple(compiler, CACHE=os.path.join(root, "cache"),
                               README=os.path.join(root, "README.md"),
                               HIGHLIGHTS=os.path.join(root, "story.json")), \
                patch.dict(os.environ, {"GITHUB_OUTPUT": ""}), \
                patch.object(compiler, "read", return_value="{}"), \
                patch.object(compiler, "projects", return_value=[]), \
                patch.object(compiler, "load_cache") as cache, self.assertRaises(ValueError):
            compiler.main(["--no-llm"])
        cache.assert_not_called()
