import contextlib
import io
import json
import subprocess
import unittest
from unittest.mock import patch

import lab_cli as cli
import lab_review as review


class ResearchReview(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.projects = cli.fetch.catalog()
        cls.experiments = {row["id"]: (row, state) for row, state in cli.experiment_rows()}

    def setUp(self):
        self.doc = review.load()

    def validate(self):
        review.validate(self.doc, self.projects, self.experiments)

    def test_six_decisions_in_the_first_review(self):
        self.validate()
        self.assertEqual({name: row["experiment"] for name, row in self.doc["reviews"].items()}, {
            "OBSERVABILITY": "X04", "FOUNDATION": None, "PERSISTENCE": "X05",
            "PROVENANCE": "X09", "INVARIANTS": "X02", "RESEARCH-COORDINATION": "X10",
        })

    def test_incomplete_or_duplicate_scope(self):
        self.doc["scope"] = [name for name in self.doc["reviews"] if name != "PERSISTENCE"]
        del self.doc["reviews"]["PERSISTENCE"]
        with self.assertRaisesRegex(ValueError, "scope"):
            self.validate()
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            json.loads('{"owner":"A","owner":"B"}', object_pairs_hook=review.unique)

    def test_assigned_experiment_cannot_be_removed_from_retain(self):
        self.doc["reviews"]["INVARIANTS"]["experiment"] = None
        with self.assertRaisesRegex(ValueError, "X02"):
            self.validate()

    def test_unjustified_decisions(self):
        card = self.doc["reviews"]["PROVENANCE"]
        for change in ({"owner": "GERG"}, {"decision": "todo"}, {"decision": "propose"},
                       {"experiment": "X04"}, {"experiment": "X99"}, {"experiment": None},
                       {"test": " "}, {"reject": "TBD"}, {"baseline": None}, {"reopen": "-"}):
            with self.subTest(change=change), patch.dict(card, change), self.assertRaises(ValueError):
                self.validate()

    def test_source_checks(self):
        refs = self.doc["reviews"]["OBSERVABILITY"]["sources"]
        with patch.dict(refs, {"GERG": "../file"}), self.assertRaises(ValueError):
            self.validate()
        with patch.dict(refs, {"unknown": "README.md"}), self.assertRaises(ValueError):
            self.validate()
        del refs["TRUTH"]
        with self.assertRaisesRegex(ValueError, "X04"):
            self.validate()

    def test_verify_uses_gitlink_at_review_revision(self):
        base, pin = "a" * 40, "b" * 40
        doc = {"lab_revision": base, "reviews": {"EXAMPLE": {"sources": {"SEED": "README.md"}}}}
        projects = {"SEED": ("physics", "physics/SEED", "c" * 40)}
        entry = f"160000 commit {pin}\tphysics/SEED"
        with patch.object(review.fetch, "git", side_effect=["commit", entry, "blob"]) as git, \
                patch("pathlib.Path.exists", return_value=True):
            self.assertEqual(review.verify_sources(doc, projects), 1)
            self.assertIn(base, git.call_args_list[1].args)
            self.assertIn(pin + ":README.md", git.call_args_list[-1].args)

    def test_missing_object_or_directory_is_not_a_source_file(self):
        doc = {"lab_revision": "a" * 40, "reviews": {"EXAMPLE": {"sources": {"clickbytes": "lab"}}}}
        for value in ("tree", subprocess.CalledProcessError(128, "git")):
            with self.subTest(value=value), patch.object(review.fetch, "git", side_effect=["commit", "", value]), \
                    self.assertRaises(ValueError):
                review.verify_sources(doc, {})

    def test_cli_separates_inventory_from_verification(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output), patch.object(review, "verify_sources", return_value=25) as verify:
            cli.main(["review", "provenance"])
            verify.assert_not_called()
            self.assertIn("6/6 recommendations", output.getvalue())
            self.assertIn("MATTER/claims/C-0003.md", output.getvalue())
            cli.main(["review", "--verify-sources"])
            verify.assert_called_once()
            self.assertIn("Verified 25 Git source files", output.getvalue())
            with self.assertRaisesRegex(ValueError, "Unknown review"):
                cli.main(["review", "absent"])
