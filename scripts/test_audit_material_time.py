import base64
import unittest
from audit_material_time import audit, content_url

MARKER = "MT-2026-12-18"
MANIFEST = {
    "schema_version": 1, "checkpoint": MARKER,
    "source": {"repo": "o/sto", "evidence_path": "docs/mt", "branch": "main", "revision": "old"},
    "receipts": [
        {"repo": "o/a", "mode": "merged-document", "branch": "main", "path": "docs/mt.md"},
        {"repo": "o/b", "mode": "issue-receipt", "issue": 7},
    ],
}


def file_payload(body):
    return {"encoding": "base64", "content": base64.b64encode(body.encode()).decode()}


def response(source_changed=False, marker_present=True, issue_state="open"):
    old = [{"name": "a.md", "type": "file", "sha": "1"}]
    new = [{"name": "a.md", "type": "file", "sha": "2"}] if source_changed else old
    return {
        content_url("o/sto", "docs/mt", "old"): old,
        content_url("o/sto", "docs/mt", "main"): new,
        content_url("o/a", "docs/mt.md", "main"): file_payload(MARKER if marker_present else "old checkpoint"),
        "repos/o/b/issues/7": {"body": MARKER, "state": issue_state},
    }


class AuditTests(unittest.TestCase):
    def test_current(self):
        result = audit(MANIFEST, response().__getitem__)
        self.assertFalse(result["source_changed"])
        self.assertEqual([x["state"] for x in result["receipts"]],
                         ["marker-present", "pending-formal-incorporation"])

    def test_changed_evidence(self):
        self.assertTrue(audit(MANIFEST, response(source_changed=True).__getitem__)["source_changed"])

    def test_missing_marker(self):
        self.assertEqual(audit(MANIFEST, response(marker_present=False).__getitem__)["receipts"][0]["state"],
                         "missing-marker")

    def test_closed_issue_requires_review(self):
        self.assertEqual(audit(MANIFEST, response(issue_state="closed").__getitem__)["receipts"][1]["state"],
                         "closed-issue-review-disposition")

    def test_missing_repo_data(self):
        data = response()
        del data["repos/o/b/issues/7"]
        self.assertEqual(audit(MANIFEST, data.__getitem__)["receipts"][1]["state"], "unavailable:KeyError")


if __name__ == "__main__":
    unittest.main()
