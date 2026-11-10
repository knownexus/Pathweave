#!/usr/bin/env python3
"""No-loss and inactive-authority regression tests for mixed-section unit routing."""
from __future__ import annotations

import json
from pathlib import Path
import shutil
import tempfile
import unittest

from validate_mixed_owner_units import (
    DOMAINS, MIGRATION_ROOT, OWNER_ROOT, OwnerUnitRouteError, route, validate
)

ROOT = Path(__file__).resolve().parents[2]


class MixedOwnerUnitTests(unittest.TestCase):
    def test_exact_source_and_no_active_owners(self):
        receipt = validate(ROOT)
        self.assertEqual(receipt["status"], "PASS")
        self.assertEqual(receipt["authority_mode"], "preview_only")
        reports = {r["domain"]: r for r in receipt["reports"]}
        self.assertEqual(reports["character_bible"]["sections"], 54)
        self.assertEqual(reports["relationship_map"]["sections"], 62)
        self.assertEqual(reports["character_bible"]["source_units"], 863)
        self.assertEqual(reports["relationship_map"]["source_units"], 804)
        self.assertEqual(reports["character_bible"]["candidate_hint_units"], 66)
        self.assertEqual(reports["relationship_map"]["candidate_hint_units"], 28)
        self.assertEqual(sum(x["fully_reconciled_sections"] for x in reports.values()), 0)

    def test_route_requires_explicit_label_and_preview_mode(self):
        for domain, hint in (
            ("character_bible", "characters/umbra"),
            ("relationship_map", "relationships/phill_umbra"),
        ):
            answer = route(ROOT, domain, hint, 30)
            self.assertGreater(answer["matches"], 0)
            self.assertTrue(all(x["authority_mode"] == "preview_only" for x in answer["results"]))
            self.assertTrue(all(x["label"] for x in answer["results"]))
            self.assertTrue(all(x["proposed_hint"] == hint
                                for x in answer["results"]))

    def test_ambiguous_jake_is_not_an_alias(self):
        with self.assertRaises(OwnerUnitRouteError):
            route(ROOT, "relationship_map", "characters/jake", 20)

    def _fixture(self, root: Path) -> tuple[Path, Path]:
        for doc in ("01_Character_Bible.md", "03_Relationship_Map.md"):
            p = root / "canons/ASCENDANT" / doc
            p.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / "canons/ASCENDANT" / doc, p)
        migration = ROOT / MIGRATION_ROOT
        target = root / MIGRATION_ROOT
        target.mkdir(parents=True, exist_ok=True)
        for folder in ("character_bible_preview", "relationship_map_preview"):
            shutil.copytree(migration / folder, target / folder)
        norm = target / "normalization"
        norm.mkdir(parents=True, exist_ok=True)
        shutil.copy2(migration / "normalization/ownership.json", norm / "ownership.json")
        shutil.copytree(migration / "normalization/owner_units", norm / "owner_units")
        return (
            root / OWNER_ROOT / "character_bible" / "part-000.json",
            root / OWNER_ROOT / "character_bible" / "manifest.json",
        )

    def _modify(self, target, mutator):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            part, manifest = self._fixture(root)
            p = part if target == "part" else manifest
            data = json.loads(p.read_text(encoding="utf-8"))
            mutator(data)
            p.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            with self.assertRaises(OwnerUnitRouteError):
                validate(root)

    def test_dropped_unit_fails(self):
        self._modify("part", lambda d: d["units"].pop(0))

    def test_forged_source_offset_fails(self):
        self._modify("part", lambda d: d["units"][1].update(s=999999))

    def test_invented_ownership_hint_fails(self):
        def forge(d):
            item = next(x for x in d["units"] if x["h"] is None)
            item["h"] = "characters/umbra"
        self._modify("part", forge)

    def test_premature_activation_fails(self):
        self._modify("manifest", lambda d: d.update(authority_mode="active"))

    def test_lost_section_fails(self):
        self._modify("manifest", lambda d: d["review_sections"].pop(2))

    def test_empty_batch_definition_fails(self):
        self._modify("manifest", lambda d: d["parts"].pop())

    def test_forced_incorrect_hint_counter_fails(self):
        self._modify("manifest", lambda d: d.update(candidate_hint_units=0))

    def test_moved_baseline_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._fixture(root)
            p = root / "canons/ASCENDANT/01_Character_Bible.md"
            p.write_bytes(p.read_bytes() + b"\n")
            with self.assertRaises(OwnerUnitRouteError):
                validate(root)


if __name__ == "__main__":
    unittest.main()
