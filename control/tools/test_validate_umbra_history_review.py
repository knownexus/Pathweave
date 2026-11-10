#!/usr/bin/env python3
"""Regression tests for the non-authoritative Umbra historical reconciliation queue."""
from __future__ import annotations

import json
from pathlib import Path
import shutil
import tempfile
import unittest

from validate_reconciliation_pilot import ALLOWED_SOURCE_PATHS
from validate_umbra_history_review import (
    HISTORY, MIGRATION_ROOT, PILOT, HistoricalReviewError, validate_history,
)

ROOT = Path(__file__).resolve().parents[2]


class HistoricalReviewTests(unittest.TestCase):
    def test_checked_source_and_complete_queue(self):
        receipt = validate_history(ROOT)
        self.assertEqual(receipt["status"], "PASS")
        self.assertEqual(receipt["authority_mode"], "preview_only")
        self.assertEqual(receipt["fact_transitions"], 10)
        self.assertEqual(receipt["exact_anchors"], 25)
        self.assertEqual(receipt["source_sections_indexed"], 76)
        self.assertEqual(receipt["sections_with_fact_level_reviews"], 15)
        self.assertEqual(receipt["sections_requiring_full_review"], 76)

    def fixture(self, root: Path) -> Path:
        for path in ALLOWED_SOURCE_PATHS.values():
            dest = root / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / path, dest)
        src = ROOT / MIGRATION_ROOT
        dst = root / MIGRATION_ROOT
        dst.mkdir(parents=True, exist_ok=True)
        for relative in ("character_bible_preview", "relationship_map_preview", "subject_routes"):
            shutil.copytree(src / relative, dst / relative)
        folder = root / PILOT
        folder.mkdir(parents=True, exist_ok=True)
        for name in ("claims.json", "PERSONA_DRAFT.md", "RELATIONSHIP_DRAFT.md",
                     "HISTORY_TRANSITIONS.json", "HISTORY_REVIEW.md"):
            shutil.copy2(ROOT / PILOT / name, folder / name)
        return root / HISTORY

    def test_quoted_evidence_tampering_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            f = self.fixture(Path(tmp))
            doc = json.loads(f.read_text(encoding="utf-8"))
            doc["transitions"][0]["evidence"][0]["exact_text"] += " fabricated"
            f.write_text(json.dumps(doc), encoding="utf-8")
            with self.assertRaises(HistoricalReviewError):
                validate_history(Path(tmp))

    def test_missing_umbra_mention_section_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            f = self.fixture(Path(tmp))
            doc = json.loads(f.read_text(encoding="utf-8"))
            doc["coverage"].pop(8)
            f.write_text(json.dumps(doc), encoding="utf-8")
            with self.assertRaises(HistoricalReviewError):
                validate_history(Path(tmp))

    def test_premature_whole_section_closure_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            f = self.fixture(Path(tmp))
            doc = json.loads(f.read_text(encoding="utf-8"))
            doc["coverage"][0]["full_section_reconciliation"] = "done"
            f.write_text(json.dumps(doc), encoding="utf-8")
            with self.assertRaises(HistoricalReviewError):
                validate_history(Path(tmp))

    def test_authority_promotion_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            f = self.fixture(Path(tmp))
            doc = json.loads(f.read_text(encoding="utf-8"))
            doc["authority_mode"] = "active"
            f.write_text(json.dumps(doc), encoding="utf-8")
            with self.assertRaises(HistoricalReviewError):
                validate_history(Path(tmp))

    def test_declared_section_must_contain_anchor(self):
        with tempfile.TemporaryDirectory() as tmp:
            f = self.fixture(Path(tmp))
            doc = json.loads(f.read_text(encoding="utf-8"))
            doc["transitions"][0]["evidence"][0]["section_id"] = "relationship_map-section-040"
            f.write_text(json.dumps(doc), encoding="utf-8")
            with self.assertRaises(HistoricalReviewError):
                validate_history(Path(tmp))


if __name__ == "__main__":
    unittest.main()
