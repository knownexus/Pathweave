#!/usr/bin/env python3
"""Regression tests for Umbra's complete, non-authoritative first-pass triage."""
from __future__ import annotations

import json
from pathlib import Path
import shutil
import tempfile
import unittest

from validate_umbra_remaining_triage import (
    MIGRATION_ROOT, PILOT, TRIAGE, RemainingTriageError, validate
)

ROOT = Path(__file__).resolve().parents[2]


class RemainingTriageTests(unittest.TestCase):
    def test_complete_scoped_coverage_not_promoted(self):
        receipt = validate(ROOT)
        self.assertEqual(receipt["status"], "PASS")
        self.assertEqual(receipt["authority_mode"], "preview_only")
        self.assertEqual(receipt["historical_sections_with_new_scoped_findings"], 42)
        self.assertEqual(receipt["total_sections_with_at_least_one_scoped_finding"], 76)
        self.assertEqual(receipt["fully_reconciled_sections"], 0)

    def _fixture(self, dest: Path) -> Path:
        for filename in (
            "01_Character_Bible.md", "03_Relationship_Map.md",
            "00_CURRENT_STATE.md", "11_LIVE_SESSION_LEDGER.md",
        ):
            src = ROOT / "canons/ASCENDANT" / filename
            target = dest / "canons/ASCENDANT" / filename
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, target)
        mirror = ("canons/ASCENDANT/character_sheets/current/"
                  "Umbra_Character_Sheet.md")
        dest_mirror = dest / mirror
        dest_mirror.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / mirror, dest_mirror)

        migration = ROOT / MIGRATION_ROOT
        dest_migration = dest / MIGRATION_ROOT
        dest_migration.mkdir(parents=True, exist_ok=True)
        for folder in (
            "character_bible_preview", "relationship_map_preview",
            "subject_routes", "umbra_passages",
        ):
            shutil.copytree(migration / folder, dest_migration / folder)
        shutil.copytree(migration / "normalization/pilots/umbra",
                        dest_migration / "normalization/pilots/umbra")
        return dest / TRIAGE

    def _mutate(self, fn):
        with tempfile.TemporaryDirectory() as work:
            root = Path(work)
            path = self._fixture(root)
            doc = json.loads(path.read_text(encoding="utf-8"))
            fn(doc)
            path.write_text(json.dumps(doc, ensure_ascii=False), encoding="utf-8")
            with self.assertRaises(RemainingTriageError):
                validate(root)

    def test_drop_section_fails(self):
        self._mutate(lambda d: d["records"].pop(2))

    def test_duplicate_section_fails(self):
        self._mutate(lambda d: d["records"][1].update(
            source_section_id=d["records"][0]["source_section_id"]
        ))

    def test_tampered_exact_quote_fails(self):
        self._mutate(lambda d: d["records"][4]["evidence"].update(
            exact_text="made-up past event"
        ))

    def test_candidate_activation_fails(self):
        self._mutate(lambda d: d["records"][0].update(
            requires_review_before_activation=False
        ))

    def test_whole_section_promotion_fails(self):
        self._mutate(lambda d: d["records"][0].update(
            full_section_reconciliation="resolved"
        ))

    def test_wrong_owner_fails(self):
        self._mutate(lambda d: d["records"][0].update(
            proposed_future_owner="canons/ASCENDANT/authority/umbra.md"
        ))

    def test_stale_baseline_fails(self):
        self._mutate(lambda d: d.update(baseline_followup_sha="0" * 40))

    def test_stale_source_blob_fails(self):
        self._mutate(lambda d: d["records"][7]["evidence"].update(
            source_blob_sha="0" * 40
        ))

    def test_stale_minor_character_statement_guard_fails(self):
        self._mutate(lambda d: next(
            r for r in d["records"]
            if r["source_section_id"] == "character_bible-section-027"
        ).update(provisional_class="historical_context"))


if __name__ == "__main__":
    unittest.main()
