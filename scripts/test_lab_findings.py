"""Frozen public metadata from the 70be890 review."""
import unittest
from unittest.mock import patch

import status
from lab_findings import compare_revision


class RevisionTests(unittest.TestCase):
    def test_frozen_mismatches(self):
        fixtures = {
            "SEED-G": ("c0584e7f0e127f667127c2bdbb1712d8582d86e6", "9abe0a040759998020603ea1e21ef4f871fb4132"),
            "TRUTH": ("fd136de73c56f5c652c0d8c9f3189bf4a91003b5", "50643db7d8650d2089e5938e7fe93232dffb29ef"),
            "quasars": ("18f9eb418e67d0e824d6f4829ea042e7e0402467", "85e8605fa86dcecd07a6855603e6f53f1fa83f8e"),
        }
        for name, (observed, expected) in fixtures.items():
            meta = {"stale": False, "read_sha": observed, "sha": expected}
            self.assertEqual(compare_revision(meta, expected), ("mismatch", observed, expected))
            domain = {"title": "test", "scope": "test", "repos": [{"name": name, "role": "", "path": name}]}
            with patch.object(status, "finding", return_value={"_index": meta}):
                for _ in range(2):
                    page = status.domain_page(domain, {}, pins={name: expected})
                    self.assertEqual(page.count("Revision mismatch"), 1)
                    self.assertIn(observed, page)
                    self.assertIn(expected, page)

    def test_missing_and_legacy_are_distinct(self):
        pin = "c" * 40
        self.assertEqual(compare_revision({"read_sha": pin}, pin).state, "match")
        self.assertEqual(compare_revision({"read_sha": pin}, None).state, "unpinned")
        self.assertEqual(compare_revision({"sha": pin}, pin).state, "legacy")
        self.assertEqual(compare_revision({"sha": pin, "read_sha": ""}, pin).state, "unread")
        self.assertEqual(compare_revision(None, pin).state, "no-data")
        self.assertEqual(compare_revision({"read_sha": "0"*40}, "0"*40).state, "unread")
