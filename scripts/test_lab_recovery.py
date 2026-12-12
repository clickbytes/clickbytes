"""Use real commits in disposable clones without writing user refs or changing identity."""
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import lab_cli


class Recovery(unittest.TestCase):
    def test_detached_forward_dirty_branch_and_restore(self):
        projects = lab_cli.fetch.catalog()
        _, path, pin = projects["SEED"]
        source = lab_cli.ROOT / path
        if not (source / ".git").exists():
            self.skipTest("Initialize SEED for the checkout test")
        with tempfile.TemporaryDirectory() as tmp:
            # Windows runners may expose TEMP through an 8.3 path alias.
            root = Path(tmp).resolve()
            work = root / path
            work.parent.mkdir()
            subprocess.run(["git", "clone", "-q", "--no-checkout", "--shared",
                            str(source), str(work)], check=True)
            def git(*args):
                return lab_cli.fetch.git(*args, cwd=work)
            prior = git("rev-parse", pin + "^")
            git("checkout", "-q", "--detach", prior)
            old_tree = git("write-tree")
            with patch.object(lab_cli, "ROOT", root):
                def update():
                    return lab_cli.workspace(projects, {"SEED": "test"}, "update", False)
                marker = work / "lab-recovery-sentinel.txt"
                marker.write_text("keep", encoding="utf-8")
                self.assertEqual(update(), 2)
                self.assertEqual(marker.read_text(encoding="utf-8"), "keep")
                marker.unlink()
                git("switch", "-q", "-c", "local-lab-recovery")
                self.assertEqual(update(), 2)
                self.assertEqual(git("rev-parse", "HEAD"), prior)
                git("checkout", "-q", "--detach", prior)
                self.assertEqual(update(), 0)
                self.assertEqual(git("rev-parse", "HEAD"), pin)
                self.assertEqual(lab_cli.sync_one(work, pin, prior), "diverged")
                git("checkout", "-q", "--detach", prior)
                self.assertEqual(git("write-tree"), old_tree)
                self.assertEqual(git("status", "--porcelain"), "")
