"""Profile status and Mermaid views must not run checks or fetch."""
import contextlib
import io
from pathlib import Path
import subprocess
import unittest
from unittest.mock import patch

import lab_cli as cli
import lab_profiles as profiles


class ProfileState(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.projects = cli.fetch.catalog()
        cls.profiles = profiles.load(cls.projects)

    def invoke(self, *args):
        output = io.StringIO()
        with contextlib.redirect_stdout(output), patch.object(cli.fetch, "catalog", return_value=self.projects), \
                patch.object(cli.subprocess, "run", side_effect=AssertionError("unexpected process")):
            code = cli.main(args)
        return code, output.getvalue()

    def test_graph_uses_consumer_revision_and_only_declared_edges(self):
        for name, scope, count in (("PRISM", "graph", 0), ("PRISM", "records", 1), ("MATTER", "q0002", 1)):
            _, diagram = self.invoke("graph", name, "--profile", scope)
            spec = self.profiles[name.lower(), scope]
            self.assertEqual(diagram.count("-->"), count)
            for module in spec["modules"]:
                self.assertIn(module["path"], diagram)
                self.assertIn(module["revision"][:12], diagram)
            self.assertNotIn("submodules/FRACTALS", diagram)
        with self.assertRaises(ValueError):
            self.invoke("graph", "all", "--profile", "graph")

    def test_missing_dirty_wrong_and_ready(self):
        spec = self.profiles["matter", "q0002"]
        dep = spec["modules"][0]
        for state, sha, reason in (("missing", "-", "missing"), ("dirty", dep["revision"], "dirty"),
                                   ("detached", "f"*40, "wrong SHA"), ("ready", dep["revision"], "ready")):
            with patch.object(cli, "inspect", side_effect=[("ready", spec["revision"]), (state, sha)]), \
                    patch.object(profiles, "verify_tree"):
                code, text = self.invoke("status", "MATTER", "--profile", "q0002")
                self.assertEqual(code, 0 if state == "ready" else 2)
                for expected in [reason, dep["path"], dep["revision"], "check not run"]:
                    self.assertIn(expected, text)

    def test_history_required(self):
        spec = self.profiles["prism", "r01"]
        with patch.object(cli, "inspect", return_value=("ready", spec["revision"])), \
                patch.object(profiles, "verify_tree"), \
                patch.object(cli.fetch, "git", side_effect=subprocess.CalledProcessError(1, ["git"])):
            code, text = self.invoke("status", "PRISM", "--profile", "r01")
            self.assertEqual(code, 2)
            self.assertIn(spec["history"][0], text)
            self.assertIn("missing or unrelated history", text)

    def test_redirected_project(self):
        spec = self.profiles["prism", "records"]
        with patch.object(Path, "is_symlink", return_value=True), patch.object(cli, "inspect") as inspect:
            rows = profiles.inspect_profile(cli.ROOT, spec, inspect)
            self.assertEqual(rows[0][2], "redirected")
            inspect.assert_not_called()

    def test_new_profiles_display_only(self):
        with patch.object(cli, "inspect", return_value=("missing", "-")):
            for name, scope in (("ASAP", "manifest"), ("FRACTALS", "schedule"),
                                ("LINKZ", "docs"), ("SEED-G", "integrations")):
                code, text = self.invoke("get", name, "--profile", scope, "--dry-run")
                spec = self.profiles[name.lower(), scope]
                self.assertEqual(code, 0)
                self.assertIn(spec["check"], text)
                self.assertEqual(spec["modules"], [])
            with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
                self.invoke("get", "ASAP", "--profile", "manifest", "--public-only")
