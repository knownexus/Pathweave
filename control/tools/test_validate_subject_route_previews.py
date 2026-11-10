#!/usr/bin/env python3
"""Fail-closed tests for candidate subject and relationship routing."""
from __future__ import annotations

import json
from pathlib import Path
import shutil
import tempfile
import unittest

from validate_subject_route_previews import (
    MIGRATION_ROOT, ShardPreviewError, _pattern,
    retrieve_routes, validate_subject_routes,
)

ROOT = Path(__file__).resolve().parents[2]


class SubjectRoutePreviewTests(unittest.TestCase):
    def test_exact_subject_index(self):
        result = validate_subject_routes(ROOT)
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["authority_mode"], "preview_only")
        self.assertEqual(len(result["domains"]), 2)
        for domain in result["domains"]:
            self.assertEqual(domain["subjects"], 12)
            self.assertEqual(domain["relationship_candidates"], 8)
            self.assertGreater(domain["subject_section_links"], 200)

    def test_lookup_scoped_and_non_authoritative(self):
        for kind, identifier in (
            ("subject", "umbra"),
            ("subject", "mira"),
            ("relationship", "phill_umbra"),
            ("relationship", "phill_art"),
        ):
            with self.subTest(kind=kind, identifier=identifier):
                r = retrieve_routes(ROOT, kind, identifier, limit=10)
                self.assertEqual(r["authority_mode"], "preview_only")
                self.assertEqual(r["returned"], 10)
                self.assertGreater(r["total_section_hits"], 10)
                self.assertTrue(all(item["authority_mode"] == "preview_only"
                                    for item in r["routes"]))
                self.assertTrue(all(item["source_path"].startswith("canons/ASCENDANT/")
                                    for item in r["routes"]))

    def test_aliases_do_not_conflate_mira_meira_art_artemis(self):
        self.assertIsNone(_pattern(["Mira", "Mirael Fen"]).search("Meira Dawnleaf"))
        self.assertIsNotNone(_pattern(["Mira", "Mirael Fen"]).search("Mira and Art"))
        self.assertIsNone(_pattern(["Art"]).search("Artemis"))
        self.assertIsNotNone(_pattern(["Art"]).search("Art and Artemis"))
        self.assertIsNone(_pattern(["Eve"]).search("Nevermore City"))

    def test_bad_subject_is_rejected(self):
        with self.assertRaises(ShardPreviewError):
            retrieve_routes(ROOT, "subject", "academy-cover-vi")
        with self.assertRaises(ShardPreviewError):
            retrieve_routes(ROOT, "relationship", "invented_connection")

    def _fixture(self, root: Path) -> None:
        mig = Path(MIGRATION_ROOT)
        orig = ROOT / mig
        dest = root / mig
        dest.mkdir(parents=True, exist_ok=True)
        shutil.copytree(orig / "subject_routes", dest / "subject_routes")
        for domain, source in (("character_bible", "01_Character_Bible.md"),
                               ("relationship_map", "03_Relationship_Map.md")):
            shutil.copytree(orig / f"{domain}_preview", dest / f"{domain}_preview")
            p = root / "canons/ASCENDANT" / source
            p.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / "canons/ASCENDANT" / source, p)

    def test_tampered_subject_route_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._fixture(root)
            index = root / MIGRATION_ROOT / "subject_routes/character_bible.json"
            data = json.loads(index.read_text(encoding="utf-8"))
            data["subject_routes"]["umbra"][0][1] += 1
            index.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaises(ShardPreviewError):
                validate_subject_routes(root)

    def test_missing_relation_route_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._fixture(root)
            index = root / MIGRATION_ROOT / "subject_routes/relationship_map.json"
            data = json.loads(index.read_text(encoding="utf-8"))
            data["relationship_routes"]["phill_umbra"].pop()
            index.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaises(ShardPreviewError):
                validate_subject_routes(root)

    def test_wrong_mode_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._fixture(root)
            catalog = root / MIGRATION_ROOT / "subject_routes/catalog.json"
            data = json.loads(catalog.read_text(encoding="utf-8"))
            data["authority_mode"] = "active"
            catalog.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaises(ShardPreviewError):
                validate_subject_routes(root)


if __name__ == "__main__":
    unittest.main()
