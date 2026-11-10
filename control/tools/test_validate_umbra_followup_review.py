#!/usr/bin/env python3
"""Fail-closed tests for additional Umbra source-reconciliation candidates."""
from __future__ import annotations
import json
from pathlib import Path
import shutil
import tempfile
import unittest

from validate_umbra_followup_review import (
    DOMAINS, HISTORY, MIGRATION_ROOT, PATH,
    FollowupReviewError, validate
)

ROOT = Path(__file__).resolve().parents[2]


class FollowupReviewTests(unittest.TestCase):
    def test_provisional_scoped_followup(self):
        result = validate(ROOT)
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["authority_mode"], "preview_only")
        self.assertEqual(result["new_claim_level_cases"], 15)
        self.assertEqual(result["exact_anchors"], 32)
        self.assertEqual(result["previously_untargeted_sections"], 61)
        self.assertEqual(result["newly_targeted_sections"], 19)
        self.assertEqual(result["still_without_targeted_review"], 42)
        self.assertTrue(result["all_full_section_reviews_pending"])

    def _fixture(self, root: Path) -> Path:
        for name in (
            "01_Character_Bible.md", "03_Relationship_Map.md",
            "00_CURRENT_STATE.md", "11_LIVE_SESSION_LEDGER.md",
        ):
            target = root / "canons/ASCENDANT" / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / "canons/ASCENDANT" / name, target)
        mirror = ("canons/ASCENDANT/character_sheets/current/"
                  "Umbra_Character_Sheet.md")
        dest = root / mirror
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / mirror, dest)
        base = ROOT / MIGRATION_ROOT
        output = root / MIGRATION_ROOT
        output.mkdir(parents=True, exist_ok=True)
        for directory in (
            "character_bible_preview", "relationship_map_preview",
            "subject_routes", "umbra_passages",
        ):
            shutil.copytree(base / directory, output / directory)
        shutil.copytree(
            base / "normalization/pilots/umbra",
            output / "normalization/pilots/umbra"
        )
        return root / PATH

    def _mutate(self, change):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = self._fixture(root)
            doc = json.loads(path.read_text(encoding="utf-8"))
            change(doc)
            path.write_text(json.dumps(doc, ensure_ascii=False), encoding="utf-8")
            with self.assertRaises(FollowupReviewError):
                validate(root)

    def test_quote_tampering_fails(self):
        self._mutate(
            lambda doc: doc["cases"][0]["evidence"][0].update(
                exact_text="fabricated dialogue"
            )
        )

    def test_lost_untargeted_section_fails(self):
        self._mutate(lambda doc: doc["unresolved_queue"].pop())

    def test_premature_whole_section_closure_fails(self):
        self._mutate(
            lambda doc: doc["unresolved_queue"][0].update(
                full_section_reconciliation="MERGED"
            )
        )

    def test_premature_claim_promotion_fails(self):
        self._mutate(
            lambda doc: doc["cases"][0].update(
                requires_review_before_activation=False
            )
        )

    def test_stale_source_version_fails(self):
        self._mutate(
            lambda doc: doc["source_blobs"]["character_bible"].update(
                sha="0" * 40
            )
        )

    def test_dropped_case_fails(self):
        self._mutate(lambda doc: doc["cases"].pop(3))

    def test_misclassified_priority_fails(self):
        self._mutate(
            lambda doc: doc["unresolved_queue"][0].update(
                priority="P3_portrayal_incidental"
                if doc["unresolved_queue"][0]["priority"] != "P3_portrayal_incidental"
                else "P1_identity_knowledge"
            )
        )


if __name__ == "__main__":
    unittest.main()
