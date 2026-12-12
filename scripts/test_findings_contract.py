import copy
import unittest

if __package__:
    from .findings_contract import validate_export
else:
    from findings_contract import validate_export


def fixture():
    return dict(schema="clickbytes-findings/1", title="", repository="", version=None,
                state="active", released=None, hypothesis=None, counts={"claims": {"checked": 1}},
                claims=[{"id": "C-0003", "status": "checked"}], overturned=["C-0001"],
                last_iteration=None, open_questions=[{"id": "Q-1", "needs": ["C-0003"]}])


class ExportTest(unittest.TestCase):
    def test_preservation(self):
        for doc in (fixture(), dict(fixture(), state=None, extra={}, last_iteration={"id": "I", "new": 1},
                                    released={"date": "2026", "version": "1"})):
            original = copy.deepcopy(doc)
            self.assertIs(validate_export(doc), doc)
            self.assertEqual(doc, original)

    def test_all_required(self):
        for key in fixture():
            with self.subTest(key=key), self.assertRaises(ValueError):
                doc = fixture()
                del doc[key]
                validate_export(doc)

    def test_shape(self):
        for doc in ([], None, {"schema": "clickbytes-findings/1"}):
            self.assertRaises(ValueError, validate_export, doc)
        for key, value in (("schema", "clickbytes-findings/999"), ("claims", {}),
                           ("overturned", {}), ("counts", []), ("open_questions", {}),
                           ("counts", {"claims": {"open": True}}), ("claims", [None]),
                           ("overturned", [42]), ("claims", [{"id": []}]),
                           ("open_questions", [{"id": "Q", "needs": {}}]),
                           ("last_iteration", {"id": " "}), ("released", [])):
            with self.subTest(key=key), self.assertRaises(ValueError):
                validate_export(dict(fixture(), **{key: value}))
