"""Nested update guards use doubles and disposable directories, without commits."""
import contextlib
import io
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import Mock, patch

import lab_cli
import lab_update_guard as guard


class Guard(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.path = "vendor/child"
        self.child = self.root / self.path
        self.child.mkdir(parents=True)
        self.before = {self.path: "old"}
        self.inspect = Mock(return_value=("ready", "old"))

    def check(self, before, after):
        with patch.object(guard, "gitlinks", side_effect=[before, after]):
            return guard.nested_conflicts(self.root, "a", "b", self.inspect)

    def test_existing_or_removed_child(self):
        changed = {self.path: "new"}
        self.assertFalse(self.check(self.before, changed))
        (self.child / ".git").mkdir()
        self.assertFalse(self.check(self.before, self.before))
        for after in (changed, {}):
            self.assertIn("initialized", self.check(self.before, after)[0])
        self.inspect.return_value = ("dirty", "old")
        self.assertIn("dirty", self.check(self.before, self.before)[0])

    def test_occupied_and_redirected(self):
        (self.child / "notes").write_text("keep", encoding="utf-8")
        self.assertIn("occupied", self.check({}, self.before)[0])
        with patch.object(Path, "is_symlink", return_value=True):
            self.assertIn("redirected", self.check({}, self.before)[0])
        self.inspect.assert_not_called()

    def test_update_guard_and_post_checkout_race(self):
        success = subprocess.CompletedProcess(["git"], 0)
        with patch.object(subprocess, "run", return_value=success) as run, \
                patch.object(lab_cli, "nested_conflicts", return_value=["active child"]) as conflicts, \
                contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(lab_cli.sync_one(self.root, "a", "b"), "conflict")
            self.assertEqual(run.call_count, 2)
            conflicts.return_value = []
            with patch.object(lab_cli, "inspect", side_effect=[("detached", "a"), ("dirty", "b")]):
                self.assertEqual(lab_cli.sync_one(self.root, "a", "b"), "changed")
            self.assertIn("--no-recurse-submodules", run.call_args.args[0])

    def test_dry_update_never_fetches(self):
        projects = {"A": ("lab", "lab/A", "b")}
        with patch.object(lab_cli, "inspect", return_value=("detached", "a")), \
                patch.object(subprocess, "run") as process, contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(lab_cli.workspace(projects, {"A": "project"}, "update", True), 0)
            process.assert_not_called()
