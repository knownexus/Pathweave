#!/usr/bin/env python3
"""No-authority routing and exact-source tests for the pinned heading index."""
from __future__ import annotations

import json
from pathlib import Path
import shutil
import tempfile
import unittest

from validate_nonappend_delta_preview import BASE as PATCH_BASE, EXPECTED as PATCH_EXPECTED
from validate_main_delta_overlay import BASE as APPEND_BASE, EXPECTED as APPEND_EXPECTED
from route_canon_heading_locator import (
    BASE, ROOT, OBSERVED_MAIN, SOURCE_ORDER, SourceLocatorError,
    find, resolve, validate,
)


class HeadingLocatorTests(unittest.TestCase):
    def test_all_headers_have_pinned_existing_source_ranges(self):
        result = validate(ROOT)
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["authority_mode"], "preview_only")
        self.assertEqual(result["cutover_status"], "BLOCKED")
        self.assertEqual(result["total_routes"], 707)
        self.assertEqual(result["total_index_bytes"], 44874)
        self.assertEqual(result["total_source_bytes"], 928396)
        self.assertEqual(len(result["sources"]), 7)
        self.assertEqual(list(result["_indexes"]), SOURCE_ORDER)
        self.assertTrue(all(row["index_bytes"] < row["source_bytes"] for row in result["sources"]))

    def test_literal_search_preserves_exact_line_anchors(self):
        result = validate(ROOT)
        mira = find(result, "Mira", "relationship_map", OBSERVED_MAIN)
        self.assertEqual(len(mira), 24)
        self.assertTrue(all(r["source_path"] == "canons/ASCENDANT/03_Relationship_Map.md"
                            and r["source_ref"] == OBSERVED_MAIN
                            and r["heading_line"] <= r["suggested_initial_end_line"] <= r["section_end_line"]
                            and r["not_character_knowledge_or_fact"] is True
                            for r in mira))
        abyss = find(result, "The Abyss That Remembers You", "phill_stats", OBSERVED_MAIN)
        self.assertEqual(len(abyss), 1)
        self.assertEqual(abyss[0]["heading_line"], 426)
        self.assertEqual(resolve(result, abyss[0]["locator_id"], OBSERVED_MAIN), abyss[0])

    def test_missing_heading_is_not_a_knowledge_claim(self):
        result = validate(ROOT)
        self.assertEqual(find(result, "Aven", "relationship_map", OBSERVED_MAIN), [])
        self.assertNotEqual(find(result, "Aven", None, OBSERVED_MAIN), [])
        with self.assertRaises(SourceLocatorError):
            find(result, "Mira", "ROOT", OBSERVED_MAIN)
        with self.assertRaises(SourceLocatorError):
            find(result, "  ", None, OBSERVED_MAIN)

    def test_requires_independently_checked_same_main_sha(self):
        result = validate(ROOT)
        for wrong in (None, "0000000000000000000000000000000000000000"):
            with self.assertRaises(SourceLocatorError):
                find(result, "Mira", verified_live_main_sha=wrong)
            with self.assertRaises(SourceLocatorError):
                resolve(result, "phill_stats:h0047", verified_live_main_sha=wrong)
        with self.assertRaises(SourceLocatorError):
            resolve(result, "phill_stats:h9999", verified_live_main_sha=OBSERVED_MAIN)

    @staticmethod
    def _fixture(dst: Path) -> Path:
        for source_dir in (BASE, APPEND_BASE, PATCH_BASE):
            shutil.copytree(ROOT / source_dir, dst / source_dir)
        from_append = [x["path"] for x in APPEND_EXPECTED.values()]
        from_patch = ["canons/ASCENDANT/" + x["filename"] for x in PATCH_EXPECTED.values()]
        for source in from_append + from_patch:
            target = dst / source
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / source, target)
        return dst / BASE

    def test_changed_heading_or_source_blob_fails_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            dst = Path(tmp)
            source_dir = self._fixture(dst)
            idx = source_dir / "indexes/character_bible.json"
            data = json.loads(idx.read_text(encoding="utf-8"))
            data["headings"][0][2] += " (forged)"
            idx.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            with self.assertRaises(SourceLocatorError):
                validate(dst)

    def test_manifest_activation_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            dst = Path(tmp)
            source_dir = self._fixture(dst)
            manifest = source_dir / "manifest.json"
            data = json.loads(manifest.read_text(encoding="utf-8"))
            data["cutover_status"] = "READY"
            manifest.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaises(SourceLocatorError):
                validate(dst)

    def test_missing_append_source_fails_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            dst = Path(tmp)
            self._fixture(dst)
            path = dst / "canons/ASCENDANT/10_World_Glossary.md"
            path.write_bytes(path.read_bytes() + b"unexpected suffix\n")
            with self.assertRaises((SourceLocatorError, ValueError)):
                validate(dst)


if __name__ == "__main__":
    unittest.main()
