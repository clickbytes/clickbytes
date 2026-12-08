"""The relations registry is consistent, and the checker catches what it should.

    python -m unittest scripts/test_relations.py
"""

import copy
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import relations as R  # noqa: E402


class Registry(unittest.TestCase):
    def setUp(self):
        self.reg = R.load()

    def test_the_registry_is_clean(self):
        self.assertEqual(R.problems(self.reg), [])

    def test_relations_md_is_current(self):
        self.assertEqual((R.ROOT / "RELATIONS.md").read_text(encoding="utf-8").replace("\r\n", "\n"), R.document(self.reg))

    def test_every_declared_edge_is_visible_from_both_sides(self):
        for e in self.reg["edge"]:
            if e["status"] == "declared":
                self.assertIn(e["to"], [r[0] for r in R.rows(self.reg, e["from"])], e)
                self.assertIn(e["from"], [r[0] for r in R.rows(self.reg, e["to"])], e)

    def test_proposed_edges_are_never_printed(self):
        for e in self.reg["edge"]:
            if e["status"] == "proposed":
                self.assertNotIn(e["to"], [r[0] for r in R.rows(self.reg, e["from"])]
                                 if not any(x["status"] == "declared" and {x["from"], x["to"]} == {e["from"], e["to"]}
                                            for x in self.reg["edge"]) else [])

    def test_the_block_is_deterministic_and_found(self):
        b = R.render(self.reg, "SEED")
        self.assertEqual(b, R.render(copy.deepcopy(self.reg), "SEED"))
        self.assertTrue(R.has_block("# t\n\n" + b + "\n\ntail\r\n", b))
        self.assertFalse(R.has_block("# t\n", b))


class Checker(unittest.TestCase):
    def setUp(self):
        self.reg = R.load()

    def edge(self, **kw):
        e = {"from": "SEED", "to": "dessert", "kind": "continues", "status": "declared", "note": "n", "evidence": "SEED:README.md"}
        e.update(kw)
        return e

    def test_unknown_project_and_kind(self):
        self.reg["edge"] = [self.edge(to="nowhere"), self.edge(kind="loves")]
        out = "\n".join(R.problems(self.reg))
        self.assertIn("unknown project 'nowhere'", out)
        self.assertIn("unknown kind", out)

    def test_evidence_must_name_one_of_the_two_repositories(self):
        self.reg["edge"] = [self.edge(evidence="quasars:README.md")]
        self.assertIn("evidence must be", "\n".join(R.problems(self.reg)))

    def test_a_symmetric_edge_said_twice_is_caught(self):
        a = self.edge(kind="sibling-of")
        b = self.edge(kind="sibling-of", **{"from": "dessert", "to": "SEED", "evidence": "dessert:README.md"})
        self.reg["edge"] = [a, b]
        self.assertIn("said twice", "\n".join(R.problems(self.reg)))

    def test_two_kinds_between_one_pair_are_caught(self):
        self.reg["edge"] = [self.edge(), self.edge(kind="imports")]
        self.assertIn("two declared kinds", "\n".join(R.problems(self.reg)))

    def test_a_readme_without_its_block_fails_the_check(self):
        with tempfile.TemporaryDirectory() as d:
            for name in {e[end] for e in self.reg["edge"] if e["status"] == "declared" for end in ("from", "to")}:
                (Path(d) / name).mkdir()
                (Path(d) / name / "README.md").write_text("# " + name + "\n\n" + R.render(self.reg, name) + "\n", encoding="utf-8")
            self.assertEqual(R.main(["check", "--readmes", d]), 0)
            (Path(d) / "SEED" / "README.md").write_text("# SEED\n", encoding="utf-8")
            self.assertEqual(R.main(["check", "--readmes", d]), 1)


if __name__ == "__main__":
    unittest.main()
