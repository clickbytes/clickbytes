import contextlib
import io
from pathlib import Path
import unittest
from unittest.mock import patch

import lab_cli as cli


class LabCommands(unittest.TestCase):
    def run_lab(self, *args):
        output = io.StringIO()
        with contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
            self.assertIn(cli.main(args), (None, 0))
        return output.getvalue()

    def test_select(self):
        projects = cli.fetch.catalog()
        domain, _, _ = cli.select(projects, "physics")
        self.assertIn("PRISM", domain)
        self.assertIn("FRACTALS", domain)
        self.assertIn("PRISM", cli.select(projects, "prism")[0])
        with self.assertRaises(ValueError):
            cli.select(projects, "invalid-lab")

    def test_reports(self):
        self.assertIn("flowchart LR", self.run_lab("graph", "PRISM"))
        self.assertIn("Verified", self.run_lab("audit"))
        self.assertIn("Cross-project experiments", self.run_lab("research", "physics"))
        with patch.object(cli, "identical_files") as files:
            self.assertIn("candidates", self.run_lab("overlaps"))
            files.assert_called_once()

    def test_preview(self):
        projects = cli.fetch.catalog()
        with patch.object(cli, "inspect", return_value=("missing", "-")), patch.object(cli.subprocess, "run") as run, patch.object(cli.fetch, "catalog", return_value=projects):
            for target in ("physics", "PRISM", "all"):
                self.assertIn("Preview only", self.run_lab("get", target, "--dry-run"))
            self.assertIn("missing", self.run_lab("status"))
            run.assert_not_called()

    def test_update_protects_work(self):
        projects = {"A": ("physics", "physics/A", "pin")}
        with patch.object(cli, "sync_one") as sync, contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            for state in ("dirty", "occupied", "on-branch"):
                with patch.object(cli, "inspect", return_value=(state, "abc")):
                    self.assertEqual(cli.workspace(projects, {"A": "all"}, "update", False), 2)
            sync.assert_not_called()

    def test_public_checkout_keeps_local_default_and_separate_extension(self):
        projects = cli.fetch.catalog()
        with patch.object(cli, "workspace", return_value=0) as workspace:
            self.run_lab("get", "all")
            full = workspace.call_args.args[1]
            output = self.run_lab("get", "all", "--public-only")
            public = workspace.call_args.args[1]
        self.assertIn("Public checkout excludes core: UUL", output)
        self.assertNotIn("ASAP-SPACE-FINGERPRINTS", full)
        self.assertIn("UUL", full)
        self.assertEqual(set(full), set(projects))
        self.assertEqual(set(public), set(full) - {"UUL"})
        with self.assertRaisesRegex(ValueError, "No matching projects"):
            self.run_lab("get", "UUL", "--public-only")

    def test_update_rejects_rewind(self):
        with patch.object(cli.subprocess, "run", side_effect=[
                cli.subprocess.CompletedProcess([], 0), cli.subprocess.CompletedProcess([], 1)
        ]) as run:
            self.assertEqual(cli.sync_one(Path("."), "new", "old"), "diverged")
            self.assertEqual(run.call_count, 2)
