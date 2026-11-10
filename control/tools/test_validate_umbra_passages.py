#!/usr/bin/env python3
"""Regression tests for lossless Umbra excerpt runs and explicit skipped-source routes."""
from __future__ import annotations

import json
from pathlib import Path
import shutil
import tempfile
import unittest

from validate_umbra_passages import (
    DOMAINS, MIGRATION_ROOT, SUBDIR, UmbraPassageError,
    find, validate
)

ROOT = Path(__file__).resolve().parents[2]


class UmbraPassageTests(unittest.TestCase):
    def test_complete_source_cover_and_small_shards(self):
        answer = validate(ROOT)
        self.assertEqual(answer["status"], "PASS")
        self.assertEqual(answer["authority_mode"], "preview_only")
        r = {x["domain"]: x for x in answer["reports"]}
        self.assertEqual(r["character_bible"]["tracked_sections"], 39)
        self.assertEqual(r["relationship_map"]["tracked_sections"], 37)
        self.assertEqual(r["character_bible"]["tracked_paragraphs"], 149)
        self.assertEqual(r["character_bible"]["selected_paragraphs"], 64)
        self.assertEqual(r["character_bible"]["excerpt_parts"], 8)
        self.assertEqual(r["relationship_map"]["tracked_paragraphs"], 65)
        self.assertEqual(r["relationship_map"]["selected_paragraphs"], 46)
        self.assertEqual(r["relationship_map"]["excerpt_parts"], 9)
        self.assertTrue(all(x["max_part_codepoints"] <= 12000
                            and x["all_paragraphs_source_locatable"]
                            for x in answer["reports"]))

    def test_focused_lookup_stays_preview_only(self):
        response = find(ROOT, "engag", "relationship_map", 25)
        self.assertGreater(response["total_matches"], 0)
        self.assertTrue(response["incomplete_by_design"])
        self.assertTrue(all(x["authority_mode"] == "preview_only" for x in response["results"]))
        self.assertTrue(all(x["preview_paths"] for x in response["results"]))

    def fixture(self, dst: Path) -> Path:
        for name in ("01_Character_Bible.md", "03_Relationship_Map.md"):
            target = dst / "canons/ASCENDANT" / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / "canons/ASCENDANT" / name, target)
        original = ROOT / MIGRATION_ROOT
        output = dst / MIGRATION_ROOT
        output.mkdir(parents=True, exist_ok=True)
        for name in ("subject_routes", "character_bible_preview", "relationship_map_preview",
                     "umbra_passages"):
            shutil.copytree(original / name, output / name)
        return output / "umbra_passages/character_bible/manifest.json"

    def test_removed_paragraph_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = self.fixture(Path(tmp))
            data = json.loads(p.read_text(encoding="utf-8"))
            data["paragraphs"].pop(4)
            p.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaises(UmbraPassageError):
                validate(Path(tmp))

    def test_silent_selection_change_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = self.fixture(Path(tmp))
            data = json.loads(p.read_text(encoding="utf-8"))
            selected = next(p for p in data["paragraphs"] if p["selected"])
            selected["selected"] = False
            p.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaises(UmbraPassageError):
                validate(Path(tmp))

    def test_forged_source_offset_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = self.fixture(Path(tmp))
            data = json.loads(p.read_text(encoding="utf-8"))
            data["runs"][0]["source_start_char"] += 1
            p.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaises(UmbraPassageError):
                validate(Path(tmp))

    def test_modified_part_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = self.fixture(Path(tmp))
            data = json.loads(p.read_text(encoding="utf-8"))
            part = p.parents[2] / data["parts"][0]["path"]
            part.write_bytes(part.read_bytes() + b"x")
            with self.assertRaises(UmbraPassageError):
                validate(Path(tmp))

    def test_activation_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = self.fixture(Path(tmp))
            data = json.loads(p.read_text(encoding="utf-8"))
            data["authority_mode"] = "active"
            p.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaises(UmbraPassageError):
                validate(Path(tmp))

    def test_original_changes_fail(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.fixture(Path(tmp))
            original = Path(tmp) / "canons/ASCENDANT/01_Character_Bible.md"
            original.write_bytes(original.read_bytes() + b"\n")
            with self.assertRaises(UmbraPassageError):
                validate(Path(tmp))


if __name__ == "__main__":
    unittest.main()
