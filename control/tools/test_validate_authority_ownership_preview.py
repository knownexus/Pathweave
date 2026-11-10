#!/usr/bin/env python3
"""Coverage and immutability tests for the proposed canon ownership map."""
from __future__ import annotations

import json
from pathlib import Path
import shutil
import tempfile
import unittest

from validate_authority_ownership_preview import (
    MIGRATION_ROOT, PATH, ShardPreviewError, validate_ownership
)

ROOT = Path(__file__).resolve().parents[2]


class AuthorityOwnershipPreviewTests(unittest.TestCase):
    def test_all_sections_accounted_for(self):
        receipt = validate_ownership(ROOT)
        self.assertEqual(receipt["authority_mode"], "preview_only")
        counts = {r["domain"]: r for r in receipt["domains"]}
        self.assertEqual(counts["character_bible"]["source_sections"], 75)
        self.assertEqual(counts["character_bible"]["reconciliation_required"], 54)
        self.assertEqual(counts["relationship_map"]["source_sections"], 81)
        self.assertEqual(counts["relationship_map"]["reconciliation_required"], 62)

    def fixture(self, root: Path) -> Path:
        base = ROOT / MIGRATION_ROOT
        dst = root / MIGRATION_ROOT
        dst.mkdir(parents=True, exist_ok=True)
        shutil.copytree(base / "normalization", dst / "normalization")
        for domain, name in (("character_bible", "01_Character_Bible.md"),
                             ("relationship_map", "03_Relationship_Map.md")):
            shutil.copytree(base / (domain + "_preview"), dst / (domain + "_preview"))
            source = root / "canons/ASCENDANT" / name
            source.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / "canons/ASCENDANT" / name, source)
        return root / PATH

    def test_removed_section_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = self.fixture(Path(tmp))
            data = json.loads(p.read_text(encoding="utf-8"))
            data["domains"][0]["sections"].pop()
            p.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaises(ShardPreviewError):
                validate_ownership(Path(tmp))

    def test_premature_activation_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = self.fixture(Path(tmp))
            data = json.loads(p.read_text(encoding="utf-8"))
            data["domains"][1]["sections"][2]["can_activate_without_review"] = True
            p.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaises(ShardPreviewError):
                validate_ownership(Path(tmp))

    def test_uncertain_section_cannot_be_assigned(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = self.fixture(Path(tmp))
            data = json.loads(p.read_text(encoding="utf-8"))
            candidate = next(x for x in data["domains"][0]["sections"]
                             if x["decision"] == "reconciliation_required")
            candidate["candidate_owner"] = "authority/character_bible/characters/umbra"
            p.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaises(ShardPreviewError):
                validate_ownership(Path(tmp))


if __name__ == "__main__":
    unittest.main()
