#!/usr/bin/env python3
"""Tests for non-authoritative sharding preview validation."""
from __future__ import annotations
import json
from pathlib import Path
import shutil
import tempfile
import unittest

from validate_canon_shard_previews import (
    DOMAINS, MIGRATION_ROOT, ShardPreviewError, lookup_heading, search_mentions, validate_domain
)

ROOT = Path(__file__).resolve().parents[2]


class PreviewTests(unittest.TestCase):
    def test_all_sources_reconstruct_exactly(self):
        for domain in DOMAINS:
            with self.subTest(domain=domain):
                result = validate_domain(ROOT, domain)
                self.assertEqual(result["status"], "PASS")
                self.assertEqual(result["authority_mode"], "preview_only")
                self.assertGreater(result["heading_routes"], 50)
                self.assertLessEqual(result["max_part_codepoints"], 16000)

    def test_known_subjects_route(self):
        targets = {"character_bible": "Mira (Mirael Fen)",
                   "relationship_map": "Phill & Mira"}
        for domain, phrase in targets.items():
            matches = lookup_heading(ROOT, domain, phrase)
            self.assertGreaterEqual(len(matches), 1)
            self.assertTrue(all(hit["authority_mode"] == "preview_only" for hit in matches))
            self.assertTrue(all(hit["preview_paths"] for hit in matches))

    def test_literal_search_finds_dated_additions(self):
        for domain in DOMAINS:
            matches = search_mentions(ROOT, domain, "Umbra", max_results=100)
            self.assertGreater(len(matches), 1)
            self.assertTrue(all(r["authority_mode"] == "preview_only" for r in matches))
            self.assertTrue(all(r["literal_match_count"] >= 1 for r in matches))
            self.assertTrue(any("SYNC" in hit["heading"] or
                                "Currentization" in hit["heading"]
                                for hit in matches))
            self.assertTrue(all(hit["preview_paths"] for hit in matches))

    def test_search_short_phrase_rejected(self):
        with self.assertRaises(ShardPreviewError):
            search_mentions(ROOT, "relationship_map", "x")

    def copy_fixture(self, root: Path, domain: str) -> Path:
        mf = ROOT / MIGRATION_ROOT / f"{domain}_preview/manifest.json"
        target = root / MIGRATION_ROOT / f"{domain}_preview/manifest.json"
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(mf, target)
        data = json.loads(target.read_text(encoding="utf-8"))
        source = ROOT / data["source_path"]
        copy_source = root / data["source_path"]
        copy_source.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, copy_source)
        for part in data["parts"]:
            old = ROOT / MIGRATION_ROOT / part["path"]
            new = root / MIGRATION_ROOT / part["path"]
            new.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(old, new)
        return target

    def test_stale_source_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = self.copy_fixture(root, "character_bible")
            data = json.loads(manifest.read_text(encoding="utf-8"))
            source = root / data["source_path"]
            source.write_bytes(source.read_bytes() + b"unexpected")
            with self.assertRaises(ShardPreviewError):
                validate_domain(root, "character_bible")

    def test_wrong_authority_mode_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = self.copy_fixture(root, "relationship_map")
            data = json.loads(manifest.read_text(encoding="utf-8"))
            data["authority_mode"] = "active"
            manifest.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaises(ShardPreviewError):
                validate_domain(root, "relationship_map")

    def test_missing_route_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = self.copy_fixture(root, "character_bible")
            data = json.loads(manifest.read_text(encoding="utf-8"))
            data["heading_routes"].pop(4)
            manifest.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaises(ShardPreviewError):
                validate_domain(root, "character_bible")

    def test_path_traversal_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = self.copy_fixture(root, "relationship_map")
            data = json.loads(manifest.read_text(encoding="utf-8"))
            data["parts"][0]["path"] = "../../outside.md"
            manifest.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaises(ShardPreviewError):
                validate_domain(root, "relationship_map")

    def test_corrupt_part_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = self.copy_fixture(root, "relationship_map")
            data = json.loads(manifest.read_text(encoding="utf-8"))
            p = root / MIGRATION_ROOT / data["parts"][3]["path"]
            p.write_bytes(p.read_bytes() + b"oops")
            with self.assertRaises(ShardPreviewError):
                validate_domain(root, "relationship_map")


if __name__ == "__main__":
    unittest.main()
