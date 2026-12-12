"""Unselected and restricted caches must remain unread during overlap scans."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import detect_overlap


class OverlapPrivacy(unittest.TestCase):
    def setUp(self):
        self.root = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.enterContext(patch.object(detect_overlap, "ROOT", self.root))
        registry = self.root / "registry"
        registry.mkdir()
        (registry / "public-scope.json").write_text(json.dumps({
            "historical_when_unlisted": ["Restricted", "Extension"]}), encoding="utf-8")
        (registry / "responsibilities.json").write_text('{"responsibilities":[]}', encoding="utf-8")
        self.findings = self.root / "findings"
        self.findings.mkdir()
        for name in ("rEsTrIcTeD", "Extension"):
            (self.findings / (name + ".json")).write_bytes(b"invalid JSON must stay unread")
        (self.findings / "Public.json").write_text(json.dumps({"open_questions": [
            {"id": "Q1", "title": "How do observations vary with distance?"}]}), encoding="utf-8")

    def test_scope_and_project_filter_are_checked_before_read(self):
        self.assertEqual([r["repository"] for r in detect_overlap.load_records()], ["Public"])
        (self.findings / "Other.json").write_bytes(b"unselected cache")
        selected = {"Public", "rEsTrIcTeD", "Extension"}
        self.assertEqual([r["repository"] for r in detect_overlap.load_records(selected)], ["Public"])
        self.assertEqual(detect_overlap.load_records(set()), [])

    def test_invalid_policy_aborts_before_cache_access(self):
        (self.root / "registry/public-scope.json").write_text("{}", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "historical_when_unlisted"):
            detect_overlap.load_records()
