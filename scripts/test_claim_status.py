import json
from pathlib import Path
import unittest

if __package__:
    from .claim_status import convert, restore
else:
    from claim_status import convert, restore


class StatusTest(unittest.TestCase):
    def test_roundtrip(self):
        path = Path(__file__).resolve().parents[1] / "contracts/knowledge.schema.json"
        statuses = json.loads(path.read_text(encoding="utf-8"))["properties"]["status"]["enum"]
        for label in ("derived", "refuted", "withdrawn"):
            conversion = convert(label)
            self.assertEqual(label, conversion.original)
            self.assertIn(conversion.exported, statuses)
            self.assertEqual(label, restore(conversion.exported))

    def test_refusal(self):
        for label in ("assumed", "reported", "checked", "reproduced", "computed", "open"):
            conversion = convert(label)
            self.assertEqual(label, conversion.original)
            self.assertIsNone(conversion.exported)
            self.assertTrue(conversion.reason)
            self.assertRaises(ValueError, restore, conversion.exported)
        for label in ("supported", "future", [], None):
            self.assertRaises(ValueError, convert, label)
            self.assertRaises(ValueError, restore, label)
