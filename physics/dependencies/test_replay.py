"""Verify the allowlist, CI ordering and isolated negative control offline."""
from contextlib import redirect_stdout
import io
from pathlib import Path
import re
import subprocess
import unittest
from unittest.mock import patch

import replay


class ReplayTests(unittest.TestCase):
    def setUp(self):
        self.profiles = replay.lab_profiles.load(replay.lab_fetch.catalog())

    def test_check_only_does_not_clone_or_execute(self):
        with patch.object(replay, "clone_local") as clone, patch.object(replay, "run_check") as run, \
                redirect_stdout(io.StringIO()):
            replay.main(["--check-public"])
            clone.assert_not_called()
            run.assert_not_called()

    def test_reject_restricted_consumer_and_provider(self):
        for blocked, label in (("Consumer", "consumer"), ("Provider", "provider")):
            with self.subTest(blocked=blocked), self.assertRaisesRegex(ValueError, label):
                replay.check_public(["Consumer", "Provider"],
                                    {"test": {"project": "Consumer", "modules": [{"provider": "Provider"}]}},
                                    {"historical_when_unlisted": [blocked.lower()]})

    def test_reject_unreviewed_manifest_changes(self):
        replay.validate_cases(self.profiles)
        for key, value in (("check", "echo other"), ("evidence", "unrelated.py"),
                           ("modules", [{}]), ("revision", "0"*40), ("history", ["1"*40])):
            with self.subTest(key=key), patch.dict(self.profiles["linkz", "docs"], {key: value}), \
                    self.assertRaisesRegex(ValueError, "LINKZ"):
                replay.validate_cases(self.profiles)

    def test_negative_control_requires_specific_failure(self):
        with patch.object(replay, "clone_local") as clone, patch.object(replay, "run_check") as run:
            for code, error in ((0, b""), (1, b"unrelated failure"), (1, b"[Errno 2] wrong.file")):
                run.return_value = subprocess.CompletedProcess([], code, stderr=error)
                with self.assertRaisesRegex(ValueError, "missing-plan"):
                    replay.missing_plan(Path("."), None)
            self.assertTrue(clone.call_args.kwargs["missing_input"])

    def test_workflow_uses_checked_profiles_and_public_context(self):
        text = (replay.audit.ROOT / ".github/workflows/lab-profiles.yml").read_text(encoding="utf-8")
        check = text.index("physics/dependencies/replay.py --check-public")
        self.assertLess(text.index("test_lab_snapshot.py"), check)
        self.assertLess(check, text.index("scripts/lab_cli.py get "))
        self.assertNotIn("--recursive", text)
        self.assertNotIn("working-directory:", text)
        named = set()
        for line in text.splitlines():
            if "scripts/lab_cli.py get " not in line:
                continue
            args = line.split("scripts/lab_cli.py get ")[1].split()
            if "--profile" in args:
                named.add((args[0].lower(), args[2]))
            else:
                self.assertIn("--public-only", args)
        self.assertTrue(named <= set(self.profiles))
        for name, (scenario, _, _) in replay.CASES.items():
            self.assertIn((name.lower(), scenario), named)
        self.assertRegex(text, r"full:\s+if: github.event_name == 'workflow_dispatch'")
        self.assertEqual(len(re.findall(r"submodules: false", text)), 2)
        self.assertEqual(len(re.findall(r"persist-credentials: false", text)), 2)
