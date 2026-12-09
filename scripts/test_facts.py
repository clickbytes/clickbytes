import re
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class FactsFile(unittest.TestCase):
    def setUp(self):
        self.facts = tomllib.loads((ROOT / "facts.toml").read_text(encoding="utf-8"))["fact"]

    def test_every_fact_has_its_fields(self):
        for f in self.facts:
            for key in ("id", "what", "owner", "value", "status", "stale"):
                self.assertIn(key, f, f.get("id"))
            self.assertIn(f["status"], {"current", "pending", "disputed"})

    def test_ids_are_unique(self):
        ids = [f["id"] for f in self.facts]
        self.assertEqual(len(ids), len(set(ids)))

    def test_patterns_compile_and_match_the_old_value(self):
        by_id = {f["id"]: f for f in self.facts}
        for f in self.facts:
            for s in f["stale"]:
                re.compile(s)
        old = by_id["axion-window"]["stale"][0]
        self.assertTrue(re.search(old, "the axion at 0.02–0.3 µeV"))
        self.assertFalse(re.search(old, "the axion at 50 to 200 µeV"))


if __name__ == "__main__":
    unittest.main()
