#!/usr/bin/env python3
"""Regression gate for offline incremental canon locator rebuilds.

Only synthetic source mutations are used; no numbered canon file is written.
"""
from __future__ import annotations

import json
from pathlib import Path
import tempfile
import unittest

from rebuild_canon_locator_preview import (
    ROOT, SOURCE_ORDER, OBSERVED_MAIN, IncrementalLocatorError,
    _blob_sha, preview_manifest, rebuild, seed_snapshot, write_preview,
)


class IncrementalLocatorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = seed_snapshot(ROOT)

    @staticmethod
    def receipt(snapshot):
        return {
            domain: snapshot.segments[domain].source_sha
            for domain in SOURCE_ORDER
        }

    def _update_stat(self):
        previous = self.baseline
        old = previous.segments["phill_stats"].text
        marker = "### [The Abyss That Remembers You]"
        self.assertEqual(old.count(marker), 1)
        changed = old.replace(marker, "## SIMULATED REBUILD TEST SECTION\n" + marker, 1)
        receipt = self.receipt(previous)
        receipt["phill_stats"] = _blob_sha(changed.encode("utf-8"))
        newer, report = rebuild(previous, "a" * 40, receipt, {"phill_stats": changed})
        return newer, report

    def test_seed_reconstructs_the_exact_pinned_baseline_and_no_authority(self):
        original = self.baseline
        self.assertEqual(original.claimed_main_sha, OBSERVED_MAIN)
        self.assertEqual(list(original.segments), SOURCE_ORDER)
        manifest = preview_manifest(original)
        self.assertEqual(manifest["authority_mode"], "preview_only")
        self.assertFalse(manifest["actionable_routes"])
        self.assertFalse(manifest["freshness_verified_by_tool"])
        self.assertEqual(manifest["cutover_status"], "BLOCKED")
        self.assertEqual(len(manifest["sources"]), 7)
        total_headers = 0
        total_postings = 0
        for domain, segment in original.segments.items():
            heads = json.loads(segment.headings)
            terms = json.loads(segment.body)
            self.assertFalse(heads["actionable_routes"])
            self.assertFalse(terms["actionable_routes"])
            self.assertEqual(heads["source_blob_sha"], segment.source_sha)
            self.assertEqual(terms["source_blob_sha"], segment.source_sha)
            total_headers += len(heads["headings"])
            total_postings += sum(len(hits) for _, hits in terms["terms"])
        self.assertEqual(total_headers, 707)
        self.assertEqual(total_postings, 3380)

    def test_one_source_change_rebuilds_two_parts_only_and_shifts_lines(self):
        newer, report = self._update_stat()
        self.assertEqual(report["status"], "PREVIEW_BUILT_UNVERIFIED")
        self.assertEqual(report["changed_source_domains"], ["phill_stats"])
        self.assertEqual(len(report["unchanged_source_domains"]), 6)
        self.assertEqual(report["regenerated_physical_index_blobs"], 2)
        self.assertEqual(report["reused_physical_index_blobs"], 12)
        self.assertEqual(report["invalidated_live_route_cache_domains"], SOURCE_ORDER)
        self.assertFalse(report["actionable_routes"])
        self.assertTrue(report["external_same_commit_tree_verification_required"])
        for domain in SOURCE_ORDER:
            before, after = self.baseline.segments[domain], newer.segments[domain]
            if domain == "phill_stats":
                self.assertNotEqual(before.source_sha, after.source_sha)
                self.assertNotEqual(before.headings, after.headings)
                self.assertNotEqual(before.body, after.body)
            else:
                self.assertIs(before, after)
                self.assertEqual(before.headings, after.headings)
                self.assertEqual(before.body, after.body)

        before_headers = json.loads(self.baseline.segments["phill_stats"].headings)["headings"]
        after_headers = json.loads(newer.segments["phill_stats"].headings)["headings"]
        marker = "The Abyss That Remembers You"
        before_line = next(row[0] for row in before_headers if marker in row[2])
        after_line = next(row[0] for row in after_headers if marker in row[2])
        self.assertEqual((before_line, after_line), (426, 427))
        self.assertEqual(len(after_headers), len(before_headers) + 1)
        old_terms = dict(json.loads(self.baseline.segments["phill_stats"].body)["terms"])
        new_terms = dict(json.loads(newer.segments["phill_stats"].body)["terms"])
        self.assertNotEqual(old_terms["Abyss"], new_terms["Abyss"])

    def test_second_commit_only_rebuilds_its_newly_changed_source(self):
        first, _ = self._update_stat()
        source = first.segments["current_state"].text
        updated = source + "\n## SIMULATED SECOND COMMIT ONLY\n"
        receipt = self.receipt(first)
        receipt["current_state"] = _blob_sha(updated.encode("utf-8"))
        second, report = rebuild(first, "b" * 40, receipt, {"current_state": updated})
        self.assertEqual(report["changed_source_domains"], ["current_state"])
        self.assertEqual(report["regenerated_physical_index_blobs"], 2)
        self.assertEqual(report["reused_physical_index_blobs"], 12)
        self.assertIs(first.segments["phill_stats"], second.segments["phill_stats"])
        self.assertNotEqual(first.segments["current_state"].headings,
                            second.segments["current_state"].headings)
        self.assertEqual(first.segments["phill_stats"].source_sha,
                         second.segments["phill_stats"].source_sha)
        self.assertEqual(len(json.loads(second.segments["current_state"].headings)["headings"]),
                         len(json.loads(first.segments["current_state"].headings)["headings"]) + 1)
        self.assertEqual(report["invalidated_live_route_cache_domains"], SOURCE_ORDER)

    def test_unrelated_commit_reuses_all_physical_indexes_but_invalidates_live_routes(self):
        same, report = rebuild(self.baseline, "c" * 40, self.receipt(self.baseline), {})
        self.assertEqual(report["changed_source_domains"], [])
        self.assertEqual(len(report["unchanged_source_domains"]), 7)
        self.assertEqual(report["regenerated_physical_index_blobs"], 0)
        self.assertEqual(report["reused_physical_index_blobs"], 14)
        self.assertEqual(report["invalidated_live_route_cache_domains"], SOURCE_ORDER)
        self.assertTrue(all(
            same.segments[domain] is self.baseline.segments[domain]
            for domain in SOURCE_ORDER
        ))
        self.assertFalse(preview_manifest(same)["actionable_routes"])

    def test_missing_new_source_or_wrong_source_sha_fails_closed(self):
        baseline = self.baseline
        receipt = self.receipt(baseline)
        changed = baseline.segments["phill_stats"].text + "\nSIMULATED DRIFT\n"
        receipt["phill_stats"] = _blob_sha(changed.encode("utf-8"))
        with self.assertRaises(IncrementalLocatorError):
            rebuild(baseline, "a" * 40, receipt, {})
        with self.assertRaises(IncrementalLocatorError):
            rebuild(baseline, "a" * 40, receipt, {"phill_stats": "forged text"})
        with self.assertRaises(IncrementalLocatorError):
            rebuild(baseline, "a" * 40, self.receipt(baseline),
                    {"phill_stats": changed})

    def test_missing_domain_bad_commit_and_inplace_update_rejected(self):
        baseline = self.baseline
        receipt = self.receipt(baseline)
        del receipt["live_ledger"]
        with self.assertRaises(IncrementalLocatorError):
            rebuild(baseline, "a" * 40, receipt, {})
        with self.assertRaises(IncrementalLocatorError):
            rebuild(baseline, OBSERVED_MAIN, self.receipt(baseline), {})
        with self.assertRaises(IncrementalLocatorError):
            rebuild(baseline, "fake head", self.receipt(baseline), {})
        with self.assertRaises(IncrementalLocatorError):
            rebuild(baseline, "a" * 40, {**self.receipt(baseline), "ROOT": "0" * 40}, {})

    def test_output_is_staging_only_and_all_saved_files_verify(self):
        newer, _ = self._update_stat()
        with tempfile.TemporaryDirectory() as parent:
            out = Path(parent) / "preview"
            result = write_preview(newer, out)
            self.assertEqual(result["status"], "STAGING_ONLY_NOT_LIVE_VERIFIED")
            self.assertFalse(result["actionable_routes"])
            self.assertEqual(result["files_written"], 15)
            manifest = json.loads((out / "manifest.json").read_text(encoding="utf-8"))
            self.assertFalse(manifest["freshness_verified_by_tool"])
            self.assertFalse(manifest["actionable_routes"])
            self.assertEqual(manifest["claimed_main_sha"], "a" * 40)
            for source in manifest["sources"]:
                for path_key, sha_key in (
                    ("heading_path", "heading_blob_sha"),
                    ("body_path", "body_blob_sha"),
                ):
                    self.assertEqual(
                        _blob_sha((out / source[path_key]).read_bytes()), source[sha_key]
                    )
            with self.assertRaises(IncrementalLocatorError):
                write_preview(newer, out)

    def test_cannot_write_under_the_repository_or_to_canon(self):
        with self.assertRaises(IncrementalLocatorError):
            write_preview(self.baseline, ROOT / "canons/ASCENDANT/new")
        with self.assertRaises(IncrementalLocatorError):
            write_preview(self.baseline, ROOT / "control/unsafe")


if __name__ == "__main__":
    unittest.main()
