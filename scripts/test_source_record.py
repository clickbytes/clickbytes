from pathlib import Path
import subprocess
import unittest

if __package__:
    from .source_record import evidence_roots, valid_shape, verify
else:
    from source_record import evidence_roots, valid_shape, verify


class ProvenanceTest(unittest.TestCase):
    def setUp(self):
        repo = Path(__file__).resolve().parents[1]
        if not (repo / ".git").exists():
            self.skipTest("requires a coordinator checkout")
        revisions = subprocess.check_output(
            ["git", "-C", str(repo), "log", "-2", "--format=%H", "--", "README.md"],
            text=True).splitlines()
        self.revisions = revisions
        self.catalog = {"clickbytes/synthetic": repo}
        self.source = dict(repository="clickbytes/synthetic", revision=revisions[0], path="README.md")
        self.model = dict(schema_version=1, id="clickbytes/synthetic/model", owner="X09",
                          version="1", assumptions=["A", "B"], scope=["toy"], source=self.source)
        self.manifest = {self.model["id"]: self.model}

    def check(self, **source):
        record = dict(self.model, source=dict(self.source, **source))
        return verify("model", record, self.catalog, self.manifest)

    def test_substitution(self):
        if len(self.revisions) < 2:
            self.skipTest("requires two README revisions")
        self.assertEqual(self.check(revision=self.revisions[1]), "mismatch")

    def test_verification(self):
        self.assertEqual(self.check(), "verified")
        self.assertEqual(verify("model", self.model, self.catalog), "unverified")
        self.assertEqual(self.check(repository="clickbytes/elsewhere"), "unknown-provider")
        self.assertEqual(self.check(revision="a" * 41), "malformed")
        self.assertEqual(self.check(revision="0" * 40), "missing-commit")
        self.assertEqual(self.check(path="absent-file"), "missing-path")
        for path in ("../README.md", "sub/../README.md", "/README.md", "C:\\README.md"):
            self.assertEqual(self.check(path=path), "malformed")
        changed = dict(self.model, assumptions=["A"])
        self.assertTrue(valid_shape("model", changed))
        self.assertEqual(verify("model", changed, self.catalog, self.manifest), "mismatch")

    def test_readers(self):
        readers = [dict(schema_version=1, id="clickbytes/synthetic/" + reader, type="toy",
                        references=[reader], independent_roots=["measurement-1"], source=self.source)
                   for reader in ("one", "two")]
        manifest = {r["id"]: r for r in readers}
        for reader in readers:
            self.assertEqual(verify("evidence", reader, self.catalog, manifest), "verified")
        self.assertEqual(evidence_roots(readers), {"measurement-1"})
        duplicate = dict(readers[0], independent_roots=["measurement-1"] * 2)
        self.assertEqual(verify("evidence", duplicate, self.catalog, manifest), "mismatch")
