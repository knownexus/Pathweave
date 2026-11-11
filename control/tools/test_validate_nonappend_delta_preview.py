#!/usr/bin/env python3
"""Fail-closed regressions for non-authoritative exact nonappend change routes."""
from __future__ import annotations

import json
from pathlib import Path
import shutil
import tempfile
import unittest

from validate_nonappend_delta_preview import (
    BASE, EXPECTED, ROOT, NonappendPreviewError, literal_find, validate,
)


class NonappendPreviewTests(unittest.TestCase):
    def test_rebuilds_all_three_main_blobs_without_promoting_authority(self):
        receipt = validate(ROOT)
        self.assertEqual(receipt["status"], "PASS")
        self.assertEqual(receipt["authority_mode"], "preview_only")
        self.assertEqual(receipt["cutover_status"], "BLOCKED")
        self.assertEqual(receipt["review_hunks"], 26)
        self.assertEqual(len(receipt["sources"]), 3)
        self.assertEqual(sum(s["inserted_chars"] for s in receipt["sources"]), 16521)
        self.assertEqual(sum(s["removed_chars"] for s in receipt["sources"]), 8745)
        self.assertTrue(all(row["can_activate_without_review"] is False
                            and row["review_status"] == "requires_fact_level_reconciliation"
                            for row in receipt["_routes"]))

    def test_pinned_reconstructed_blob_and_unicode_spans(self):
        receipt = validate(ROOT)
        for source in receipt["sources"]:
            expected = EXPECTED[source["source_id"]]
            self.assertEqual(source["old_blob_sha"], expected["old_sha"])
            self.assertEqual(source["reconstructed_main_blob_sha"], expected["new_sha"])
            self.assertEqual(source["reconstructed_chars"], expected["new_chars"])
        self.assertTrue(all(row["old_start_char"] <= row["old_end_char"]
                            for row in receipt["_routes"]))

    def test_search_only_returns_review_locators(self):
        receipt = validate(ROOT)
        found = literal_find(receipt, "The Abyss That Remembers You",
                             domain="phill_stats", side="inserted")
        self.assertTrue(found)
        self.assertTrue(all(h["source_id"] == "phill_stats" for h in found))
        self.assertTrue(all("new_text" not in h and "old_text" not in h for h in found))
        self.assertEqual(literal_find(receipt, "not-a-real-git-hunk-sentinel"), [])
        with self.assertRaises(NonappendPreviewError):
            literal_find(receipt, " ")
        with self.assertRaises(NonappendPreviewError):
            literal_find(receipt, "Aven", domain="ROOT")

    @staticmethod
    def fixture(directory: Path) -> Path:
        preview = directory / BASE
        shutil.copytree(ROOT / BASE, preview)
        for source in EXPECTED.values():
            rel = "canons/ASCENDANT/" + source["filename"]
            dest = directory / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / rel, dest)
        return preview

    def test_forged_patch_bytes_fail_even_when_manifest_unchanged(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            folder = self.fixture(root)
            patch = folder / "patches/phill_stats.json"
            data = json.loads(patch.read_text(encoding="utf-8"))
            data["hunks"][0]["replacement_text"] += "wrong-value"
            patch.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaises(NonappendPreviewError):
                validate(root)

    def test_forged_authority_activation_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            folder = self.fixture(root)
            manifest = folder / "manifest.json"
            data = json.loads(manifest.read_text(encoding="utf-8"))
            data["authority_mode"] = "active"
            manifest.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaises(NonappendPreviewError):
                validate(root)

    def test_dropped_hunks_fail_even_with_patch_rehash_attempt(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            folder = self.fixture(root)
            patch = folder / "patches/live_ledger.json"
            data = json.loads(patch.read_text(encoding="utf-8"))
            data["hunks"].pop()
            patch.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaises(NonappendPreviewError):
                validate(root)

    def test_frozen_baseline_change_fails_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.fixture(root)
            file = root / "canons/ASCENDANT/00_CURRENT_STATE.md"
            file.write_bytes(file.read_bytes() + b"\n")
            with self.assertRaises(NonappendPreviewError):
                validate(root)


if __name__ == "__main__":
    unittest.main()
