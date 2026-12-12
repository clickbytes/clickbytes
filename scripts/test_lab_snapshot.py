"""Offline snapshot validation against the parent metadata and synthetic trees."""
import copy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import lab_fetch
import lab_snapshot as snapshot


class Snapshot(unittest.TestCase):
    def setUp(self):
        self.projects = lab_fetch.catalog()
        self.links = json.loads(lab_fetch.SNAPSHOT.read_bytes())
        inventory = lab_fetch.ROOT / "physics/dependencies/inventory.json"
        self.inventory = json.loads(inventory.read_bytes())

    def validate(self):
        return snapshot.validate_snapshot(self.projects, self.links, self.inventory)

    def test_complete_metadata_and_empty_clone(self):
        grouped = self.validate()
        self.assertEqual(len(grouped), len(self.projects))
        self.assertEqual(sum(map(len, grouped.values())), len(self.inventory["edges"]))
        with tempfile.TemporaryDirectory() as root:
            counts = snapshot.audit_trees(Path(root), self.projects, self.links, grouped, set(self.projects))
            self.assertEqual(counts["absent"], len(self.projects))
            self.assertEqual(counts["checked"], 0)

    def test_empty_prism_or_unlisted_targets(self):
        for bad in ([], self.links["PRISM"]["links"] + ["extra"], None):
            with patch.dict(self.links["PRISM"], links=bad), self.assertRaisesRegex(ValueError, "PRISM"):
                self.validate()

    def test_normalize_names_only(self):
        self.links["PRISM"]["links"] = [s.lower() for s in self.links["PRISM"]["links"]]
        self.validate()
        row = self.inventory["edges"][0]
        self.inventory["edges"].append(dict(row, path="another/project"))
        self.validate()
        self.inventory["edges"][-1]["path"] = row["path"].swapcase()
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            self.validate()

    def test_wrong_external_and_consumer_pin(self):
        edge = next(r for r in self.inventory["edges"] if r["version"] == "external")
        for field in ("consumer_pin", "provider_pin", "parent_pin"):
            with patch.dict(edge, {field: "f"*40}), self.assertRaises(ValueError):
                self.validate()

    def test_partial_clone_checks_exact_committed_rows(self):
        grouped = self.validate()
        rows = list(grouped["PRISM"].values())
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / self.projects["PRISM"][1] / ".git").mkdir(parents=True)
            selected = {"PRISM", "MATTER"}

            def run():
                return snapshot.audit_trees(root, self.projects, self.links, grouped, selected)

            with patch.object(snapshot.audit, "consumer_rows", return_value=rows) as read:
                counts = run()
                self.assertEqual(counts["checked"], 1)
                self.assertEqual(counts["absent"], 1)
                self.assertEqual(counts["excluded"], len(self.projects) - 2)
                for key in ("url", "path", "provider_pin"):
                    read.return_value = copy.deepcopy(rows)
                    read.return_value[0][key] += "changed"
                    with self.assertRaisesRegex(ValueError, "PRISM"):
                        run()
                read.side_effect = ValueError("missing object")
                with self.assertRaisesRegex(ValueError, "missing object"):
                    run()
