#!/usr/bin/env python3
"""Corruption and non-activation tests for the pinned newer-main append overlay."""
from __future__ import annotations

import json
from pathlib import Path
import shutil
import tempfile
import unittest

from validate_main_delta_overlay import BASE, EXPECTED, MainOverlayError, validate

ROOT = Path(__file__).resolve().parents[2]


class MainDeltaOverlayTests(unittest.TestCase):
    def test_reconstructs_four_exact_main_blobs_without_promotion(self):
        receipt = validate(ROOT)
        self.assertEqual(receipt["status"], "PASS")
        self.assertEqual(receipt["authority_mode"], "preview_only")
        self.assertEqual(receipt["cutover_status"], "BLOCKED")
        self.assertEqual(receipt["changed_main_paths"], 154)
        self.assertEqual(receipt["appended_total_codepoints"], 23152)
        self.assertEqual(len(receipt["sources"]), 4)
        self.assertEqual(sum(s["new_heading_routes"] for s in receipt["sources"]), 14)

    def test_mechanics_append_has_pinned_git_blobs_and_reconciliation_gate(self):
        receipt = validate(ROOT)
        source = next(s for s in receipt["sources"] if s["domain"] == "mechanics_reference")
        self.assertEqual(source["original_blob_sha"], "02ea3b90550388683ee6cb38569ed702b3373d0d")
        self.assertEqual(source["reconstructed_main_blob_sha"], "49a6d88b45d90d38ed5c0c610d35d4a361a9b99d")
        self.assertEqual(source["appended_codepoints"], 6304)
        self.assertEqual(source["new_heading_routes"], 3)
        self.assertEqual(receipt["cutover_status"], "BLOCKED")

    def _fixture(self, dst: Path) -> Path:
        target = dst / BASE
        shutil.copytree(ROOT / BASE, target)
        for info in EXPECTED.values():
            source = dst / info["path"]
            source.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / info["path"], source)
        return target

    def _mutate_json(self, name: str, callback) -> None:
        with tempfile.TemporaryDirectory() as work:
            root = Path(work)
            directory = self._fixture(root)
            file = directory / name
            original = json.loads(file.read_text(encoding="utf-8"))
            callback(original)
            file.write_text(json.dumps(original, ensure_ascii=False), encoding="utf-8")
            with self.assertRaises(MainOverlayError):
                validate(root)

    def test_cutover_activation_forbidden(self):
        self._mutate_json("manifest.json", lambda v: v.update(authority_mode="active"))

    def test_forged_reconstructed_main_sha_fails(self):
        self._mutate_json(
            "manifest.json",
            lambda v: v["sources"][0].update(new_blob_sha="f" * 40),
        )

    def test_dropped_suffix_part_fails(self):
        self._mutate_json("manifest.json", lambda v: v["sources"][0]["parts"].pop())

    def test_modified_append_heading_route_fails(self):
        self._mutate_json(
            "manifest.json",
            lambda v: v["sources"][1]["appended_headings"][0].update(
                source_start_char=17
            ),
        )

    def test_inventory_must_retain_critical_stat_sheet(self):
        self._mutate_json(
            "changed_files.json",
            lambda v: v["paths"].__setitem__(
                next(i for i, x in enumerate(v["paths"])
                     if x["path"] == "canons/ASCENDANT/02_Phill_Stat_Sheet.md"),
                {"path": "example/blank", "status": "modified", "additions": 0,
                 "deletions": 0, "cutover_review": "other_review_required"},
            ),
        )

    def test_corrupt_excerpt_bytes_fails(self):
        with tempfile.TemporaryDirectory() as work:
            root = Path(work)
            folder = self._fixture(root)
            file = folder / "character_bible/part-000.md"
            file.write_bytes(file.read_bytes() + b"unsafe")
            with self.assertRaises(MainOverlayError):
                validate(root)

    def test_old_source_drift_fails(self):
        with tempfile.TemporaryDirectory() as work:
            root = Path(work)
            self._fixture(root)
            file = root / EXPECTED["relationship_map"]["path"]
            file.write_bytes(file.read_bytes() + b"\n")
            with self.assertRaises(MainOverlayError):
                validate(root)


if __name__ == "__main__":
    unittest.main()
