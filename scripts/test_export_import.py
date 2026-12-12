import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import compile as index  # noqa: E402
from test_findings_contract import fixture  # noqa: E402


class ImportTest(unittest.TestCase):
    def attempt(self, *outputs):
        responses = [subprocess.CompletedProcess([], int(x is None), json.dumps(x).encode(),
                                                 b"DO-NOT-LOG") for x in outputs]
        with tempfile.TemporaryDirectory() as tmp, patch.object(index, "log") as log, \
                patch.object(index, "run", side_effect=responses) as run:
            tools = Path(tmp) / "tools"
            tools.mkdir()
            for script in ("records", "generate", "findings"):
                (tools / (script + ".py")).touch()
            result = index.from_records(tmp)
            self.assertEqual(len(outputs), run.call_count)
            self.assertNotIn("DO-NOT-LOG", str(log.mock_calls))
            for path in tools.iterdir():
                self.assertNotIn(b"DO-NOT-LOG", path.read_bytes())
            return result

    def test_primary(self):
        doc = dict(fixture(), extra="extension")
        self.assertEqual(self.attempt(doc), dict(doc, source="project"))

    def test_fallback(self):
        for bad in (dict(fixture(), schema="clickbytes-findings/999", title="DO-NOT-LOG"),
                    dict(schema="clickbytes-findings/1", title="DO-NOT-LOG"), None):
            self.assertEqual(self.attempt(bad, fixture()), dict(fixture(), source="vendored"))
            self.assertIsNone(self.attempt(bad, bad))
