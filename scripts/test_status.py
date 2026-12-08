"""The status files list every project of a domain and keep the hand-written notes.

    python -m unittest scripts/test_status.py
"""

import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import status as S  # noqa: E402


class StatusTest(unittest.TestCase):
    def test_every_repository_in_one_domain(self):
        names = [r["name"] for d in S.load_domains() for r in d["repos"]]
        self.assertEqual(len(names), len(set(names)))

    def test_domain_page_lists_every_project(self):
        for dom in S.load_domains():
            page = S.domain_page(dom, {})
            for r in dom["repos"]:
                self.assertIn("](https://github.com/clickbytes/%s)" % r["name"], page)
                self.assertIn("`%s`" % r["path"], page)

    def test_notes_are_kept(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "x.md")
            S.write(p, "generated\n" + S.NOTES_START + "\nmy note\n" + S.NOTES_END + "\n")
            self.assertEqual(S.notes_of(p, "default"), "my note")
            self.assertEqual(S.notes_of(os.path.join(d, "missing.md"), "default"), "default")

    def test_table_rows_have_whole_cells(self):
        for dom in S.load_domains():
            for line in S.domain_page(dom, {}).split("\n"):
                if line.startswith("| ["):
                    self.assertEqual(line.count(" | "), 7, line)


if __name__ == "__main__":
    unittest.main()
