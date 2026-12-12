import contextlib
import io
import unittest
from unittest.mock import patch

import lab_cli as cli
import lab_profiles as profiles


class RecordsProfile(unittest.TestCase):
    def test_preview_selects_only_prism_tooling(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output), patch.object(cli, "workspace") as workspace:
            self.assertEqual(cli.main(["get", "prism", "--profile", "records", "--dry-run"]), 0)
            workspace.assert_not_called()
        self.assertIn("submodules/research-boilerplate", output.getvalue())

    def test_wrong_project_and_changed_pin(self):
        with self.assertRaisesRegex(ValueError, "No records profile"):
            cli.main(["get", "all", "--profile", "records"])
        projects = cli.fetch.catalog()
        projects["PRISM"] = ("physics", "physics/PRISM", "unknown")
        with self.assertRaisesRegex(ValueError, "pin changed"):
            profiles.load(projects)

    def test_preserve_local_changes(self):
        with patch.object(cli, "workspace", return_value=2), contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(cli.main(["get", "PRISM", "--profile", "records"]), 2)


class ProfileValidation(unittest.TestCase):
    def setUp(self):
        self.projects = {k: ("lab", "lab/" + k, "a" * 40) for k in ("A", "B", "C")}
        self.module = {"path": "vendor/B", "provider": "B", "revision": "b" * 40}
        self.entry = dict(name="run", project="A", revision="a" * 40,
                          evidence="tools/run.py", check="example", modules=[self.module])

    def validate(self, *entries):
        return profiles.validate({"version": 1, "profiles": list(entries)}, self.projects)

    def test_two_consumers_can_use_different_pins(self):
        other = dict(self.entry, project="C", modules=[dict(self.module, revision="c" * 40)])
        self.assertEqual(len(self.validate(self.entry, other)), 2)

    def test_malformed_modules(self):
        for bad in [{"path": "../B"}, {"path": "/B"}, {"path": "C:/B"},
                    {"path": "vendor/.git/hooks"}, {"path": "vendor\\B"},
                    {"provider": "unknown"}, {"revision": "no-sha"}]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                self.validate(dict(self.entry, modules=[dict(self.module, **bad)]))

    def test_duplicate_path_and_duplicate_profile(self):
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            self.validate(self.entry, self.entry)
        with self.assertRaisesRegex(ValueError, "overlapping"):
            self.validate(dict(self.entry, modules=[self.module, dict(self.module, path="vendor/b")]))

    def test_mandatory_cycle(self):
        other = dict(self.entry, project="B", modules=[dict(self.module, provider="A")])
        with self.assertRaisesRegex(ValueError, "cycle"):
            self.validate(self.entry, other)

    def test_conflicting_pins(self):
        alt = dict(self.entry, name="other", modules=[dict(self.module, revision="d" * 40)])
        with self.assertRaisesRegex(ValueError, "Conflicting"):
            self.validate(self.entry, alt)
