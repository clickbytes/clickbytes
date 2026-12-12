import json
import unittest

import lab_fetch as lab


class LabFetchTests(unittest.TestCase):
    def setUp(self):
        self.projects = {"A": ("physics", "physics/A", "a"),
                         "B": ("other", "other/B", "b"),
                         "C": ("other", "other/C", "c")}
        self.links = {"A": {"pin": "a", "links": ["b", "external"]},
                      "B": {"pin": "b", "links": ["A"]},
                      "C": {"pin": "c", "links": []}}

    def test_domain_crosses_cycle_once(self):
        chosen, outside = lab.resolve(self.projects, self.links, [], "domain", "physics")
        self.assertEqual(chosen, {"A": "domain", "B": "A"})
        self.assertEqual(outside, [("A", "external")])

    def test_only_confirmed_imports(self):
        edge = {"from": "B", "to": "C", "kind": "imports", "status": "proposed"}
        for status, count in [("proposed", 2), ("declared", 3)]:
            edge["status"] = status
            selected, _ = lab.resolve(self.projects, self.links, [edge], "project", "a")
            self.assertEqual(len(selected), count)

    def test_stale_pin(self):
        self.links["B"]["pin"] = "old"
        with self.assertRaisesRegex(ValueError, "Stale"):
            lab.resolve(self.projects, self.links, [], "all", "")

    def test_current_catalog(self):
        projects = lab.catalog()
        selected, _ = lab.resolve(projects, json.loads(lab.SNAPSHOT.read_bytes()), [], "all", "")
        self.assertEqual(set(selected), set(projects))
