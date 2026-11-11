#!/usr/bin/env python3
"""Fail-closed regressions for 26 curated body terms and stale-SHA gating."""
from __future__ import annotations

import json
from pathlib import Path
import shutil
import tempfile
import unittest

from route_canon_heading_locator import OBSERVED_MAIN
from route_curated_canon_body_locator import (
    BASE, INDEX, ROOT, SOURCE_ORDER, WORDS, BodyLocatorError,
    _matcher, audit, find, validate,
)
from validate_main_delta_overlay import BASE as APPEND_BASE, EXPECTED as APPEND_EXPECTED
from validate_nonappend_delta_preview import BASE as PATCH_BASE, EXPECTED as PATCH_EXPECTED


class CuratedBodyLocatorTests(unittest.TestCase):
    def test_exact_corpus_coverage_and_small_index(self):
        result = validate(ROOT)
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["authority_mode"], "preview_only")
        self.assertEqual(result["cutover_status"], "BLOCKED")
        self.assertEqual(result["indexed_terms"], 26)
        self.assertEqual(result["indexed_domains"], 7)
        self.assertEqual(result["index_bytes"], 15750)
        self.assertEqual(result["line_postings"], 3380)
        self.assertEqual(len(WORDS) * len(SOURCE_ORDER), 182)

    def test_heading_miss_corpus_uses_existing_substring_baseline(self):
        receipt = audit(validate(ROOT))
        self.assertEqual(receipt["term_domain_combinations"], 182)
        self.assertEqual(receipt["pairs_with_literal_line_hits"], 139)
        self.assertEqual(receipt["pairs_with_exact_term_heading_hits"], 53)
        self.assertEqual(receipt["pairs_with_existing_substring_heading_hits"], 56)
        self.assertEqual(receipt["positive_pairs_missed_by_existing_heading_substring"], 83)
        self.assertEqual(receipt["positive_pairs_without_exact_term_heading"], 86)

    def test_body_only_terms_return_numbered_file_lines(self):
        result = validate(ROOT)
        for term, expected in (
            ("Price of Severance", 3), ("Umbral Lotus", 6),
            ("Filo", 12), ("phasing", 7),
        ):
            matches = find(result, term, verified_live_main_sha=OBSERVED_MAIN)
            self.assertEqual(len(matches), expected, term)
            self.assertTrue(all(
                item["matched_line_is_heading"] is False
                and item["source_ref"] == OBSERVED_MAIN
                and item["authority_mode"] == "preview_only"
                and item["not_character_knowledge_or_fact"] is True
                and 1 <= item["suggested_initial_start_line"] <= item["matched_line"]
                <= item["suggested_initial_end_line"] <= item["suggested_initial_start_line"] + 4
                for item in matches
            ), term)
            for item in matches:
                lines = result["_lines"][SOURCE_ORDER.index(item["domain"])]
                self.assertTrue(_matcher(term).search(lines[item["matched_line"] - 1].lower()))

        # Not present in a Relationship Map heading, but present in body source.
        aven = find(result, "Aven", "relationship_map", OBSERVED_MAIN)
        self.assertTrue(aven)
        self.assertTrue(all(row["matched_line_is_heading"] is False for row in aven))

    def test_whole_term_not_accidental_substrings(self):
        result = validate(ROOT)
        eve = find(result, "Eve", verified_live_main_sha=OBSERVED_MAIN)
        self.assertEqual(len(eve), 212)
        self.assertTrue(any(x["matched_line_is_heading"] for x in eve))
        self.assertEqual(
            find(result, "price of severance", verified_live_main_sha=OBSERVED_MAIN),
            find(result, "Price of Severance", verified_live_main_sha=OBSERVED_MAIN),
        )

    def test_missing_corpus_term_or_unverified_sha_fail_closed(self):
        result = validate(ROOT)
        for wrong in (None, "0000000000000000000000000000000000000000"):
            with self.assertRaises(BodyLocatorError):
                find(result, "Mira", verified_live_main_sha=wrong)
        for unknown in ("Lyra", "Mira baking disaster", ""):
            with self.assertRaises(BodyLocatorError):
                find(result, unknown, verified_live_main_sha=OBSERVED_MAIN)
        with self.assertRaises(BodyLocatorError):
            find(result, "Aven", "ROOT", OBSERVED_MAIN)

    @staticmethod
    def fixture(root: Path) -> Path:
        for src in (BASE, APPEND_BASE, PATCH_BASE):
            shutil.copytree(ROOT / src, root / src)
        srcs = [
            info["path"] for info in APPEND_EXPECTED.values()
        ] + [
            "canons/ASCENDANT/" + info["filename"] for info in PATCH_EXPECTED.values()
        ]
        for src in srcs:
            target = root / src
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / src, target)
        return root / INDEX

    def test_corrupt_line_posting_fails_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            index = self.fixture(root)
            data = json.loads(index.read_text(encoding="utf-8"))
            data["terms"][0][1][0][1][0] += 1
            index.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaises(BodyLocatorError):
                validate(root)

    def test_forged_activation_fails_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            index = self.fixture(root)
            data = json.loads(index.read_text(encoding="utf-8"))
            data["authority_mode"] = "active"
            index.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaises(BodyLocatorError):
                validate(root)

    def test_changed_frozen_source_fails_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.fixture(root)
            source = root / "canons/ASCENDANT/03_Relationship_Map.md"
            source.write_bytes(source.read_bytes() + b"\nchanged")
            with self.assertRaises((BodyLocatorError, ValueError)):
                validate(root)


if __name__ == "__main__":
    unittest.main()
