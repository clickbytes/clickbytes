"""Default tests are offline. Run the separate replay.py for source executions."""
import unittest
from unittest.mock import patch

import audit


class AuditTests(unittest.TestCase):
    def test_public_scan_excludes_only_verified_leaf_metadata(self):
        fixture = {"UUL": ("systems/UUL", "a" * 40)}
        with patch.object(audit, "catalog", return_value=fixture), patch.object(
                audit.json, "loads", return_value={"UUL": {"pin": "a" * 40, "links": []}}) as snapshot:
            self.assertEqual(audit.scan({"UUL"})["checked_projects"], 0)
            for record in ({"pin": "b" * 40, "links": []}, {"pin": "a" * 40, "links": ["SEED"]}):
                snapshot.return_value = {"UUL": record}
                with self.assertRaisesRegex(ValueError, "Excluded consumer"):
                    audit.scan({"UUL"})

    def test_tree_and_index(self):
        sha = "a" * 40
        expected = {"related/a": sha}
        self.assertEqual(audit.links(f"160000 commit {sha}\trelated/a\0"), expected)
        self.assertEqual(audit.links(f"160000 {sha} 0\trelated/a\0"), expected)
        with self.assertRaises(ValueError):
            audit.links(f"160000 {sha} 2\trelated/a\0")

    def test_unsafe_path(self):
        for path in ["../repo", "a/.Git/config", "/abs", "C:/bad", "a\\b", "a//b"]:
            with self.subTest(path=path), self.assertRaises(ValueError):
                audit.check_path(path)

    def test_configuration(self):
        text = '[submodule "one"]\npath = related/seed\nurl = https://github.com/clickbytes/SEED.git\n'
        links = {"related/seed": "a" * 40}
        self.assertEqual(audit.provider(audit.module_config(text, links)["related/seed"]), "SEED")
        for bad in [text.replace("clickbytes", "other"), text.replace("related", "vendor"),
                    text + text.replace("one", "two").replace("related/seed", "related/SEED")]:
            with self.assertRaises(ValueError):
                audit.module_config(bad, links)

    def test_cycle_is_not_the_entire_connected_component(self):
        ring = [("a", "b"), ("b", "c"), ("c", "a")]
        self.assertEqual(audit.in_cycles(ring + [("x", "a"), ("a", "z")]), ring)
        self.assertEqual(audit.in_cycles([("a", "b"), ("b", "c")]), [])


if __name__ == "__main__":
    unittest.main()
