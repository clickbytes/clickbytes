"""Public research output keeps revision provenance and excludes restricted records."""
import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import lab_cli as cli


class Research(unittest.TestCase):
    def test_revision_and_access(self):
        pin = "f"*40
        observed = "a"*40
        names = ("sample", "private", "missing")
        projects = {n: ("lab", "lab/" + n, pin) for n in names}
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "registry").mkdir()
            (root / "findings").mkdir()
            (root / "registry/public-scope.json").write_text(
                json.dumps({"historical_when_unlisted": ["PRIVATE"]}), encoding="utf-8")
            (root / "findings/private.json").write_text("never parse this", encoding="utf-8")
            (root / "findings/sample.json").write_text(json.dumps({
                "_index": {"read_sha": observed},
                "open_questions": [{"id": "Q1", "title": "Open question"}],
            }), encoding="utf-8")
            output = io.StringIO()
            experiment = ({"repositories": ["sample", "private"]}, {})
            with patch.object(cli, "ROOT", root), patch.object(cli, "experiment_rows", return_value=[experiment]), \
                    contextlib.redirect_stdout(output):
                cli.research(projects, "lab")
            text = output.getvalue()
            for item in (pin, observed, "mismatch", "cached findings", "Q1", "no-data"):
                self.assertIn(item, text)
            self.assertNotIn("private", text)

    def test_public_context_cannot_follow_private_root(self):
        projects = {n: ("lab", "lab/" + n, "f"*40) for n in ("A", "B", "C")}
        links = {"A": {"pin": "f"*40, "links": ["B"]},
                 "B": {"pin": "f"*40, "links": ["C"]},
                 "C": {"pin": "f"*40, "links": []}}
        with patch.object(cli, "public_projects", return_value={"A", "C"}), \
                patch.object(cli.json, "loads", return_value=links):
            self.assertEqual(cli.select(projects, "A", True)[0], {"A": "project"})
            with self.assertRaisesRegex(ValueError, "No matching projects"):
                cli.select(projects, "B", True)
