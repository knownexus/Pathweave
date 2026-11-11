#!/usr/bin/env python3
"""Regression gates for pinned, read-only, exact-source newer-main review routing."""
from __future__ import annotations

import shutil
from pathlib import Path
import tempfile
import unittest

from route_newer_main_append_units import DeltaRouteError, build_index, find_literal
from validate_main_delta_overlay import BASE, EXPECTED, ROOT


class NewerMainAppendUnitTests(unittest.TestCase):
    def test_every_suffix_codepoint_is_routed_without_promotion(self):
        index = build_index(ROOT)
        self.assertEqual(index["status"], "PASS")
        self.assertEqual(index["authority_mode"], "preview_only")
        self.assertEqual(index["cutover_status"], "BLOCKED")
        self.assertEqual(len(index["routes"]), 103)
        self.assertEqual(sum(s["appended_headings"] for s in index["sources"]), 14)
        self.assertEqual(sum(s["suffix_codepoints"] for s in index["sources"]), 23152)
        self.assertTrue(all(not r["can_activate_without_review"] for r in index["routes"]))
        self.assertTrue(all(r["review_status"] == "requires_fact_level_reconciliation"
                            for r in index["routes"]))
        self.assertTrue(all(r["part_routes"] for r in index["routes"]))

    def test_cross_part_split_is_covered_and_small(self):
        index = build_index(ROOT)
        self.assertTrue(any(len(r["part_routes"]) == 2 for r in index["routes"]))
        self.assertLess(max(r["chars"] for r in index["routes"]), 1200)
        for route in index["routes"]:
            self.assertEqual(
                route["chars"],
                sum(part["end_char"] - part["start_char"] for part in route["part_routes"]),
            )

    def test_literal_lookup_is_not_semantic_owner_claim(self):
        index = build_index(ROOT)
        hits = find_literal(index, "Uncle Jake", "relationship_map")
        self.assertTrue(hits)
        self.assertTrue(all(h["authority_mode"] == "preview_only" for h in hits))
        self.assertTrue(all(h["lead_label_literal"] is None or isinstance(h["lead_label_literal"], str)
                            for h in hits))
        self.assertTrue(all("_exact_text" not in h for h in hits))
        self.assertEqual(find_literal(index, "zzzznotpresentzzzz"), [])
        with self.assertRaises(DeltaRouteError):
            find_literal(index, "   ")

    def test_mechanics_append_can_be_located_without_concluding_currentness(self):
        index = build_index(ROOT)
        hits = find_literal(index, "Pain severance", "mechanics_reference")
        self.assertTrue(hits)
        self.assertTrue(all(row["source_path"] == "canons/ASCENDANT/07b_Mechanics_Reference.md" for row in hits))
        self.assertTrue(all(row["authority_mode"] == "preview_only" for row in hits))
        self.assertTrue(all(row["review_status"] == "requires_fact_level_reconciliation" for row in hits))

    def test_modified_append_source_fails_closed(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            shutil.copytree(ROOT / BASE, root / BASE)
            for info in EXPECTED.values():
                dest = root / info["path"]
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ROOT / info["path"], dest)
            part = root / BASE / "relationship_map/part-000.md"
            part.write_bytes(part.read_bytes() + b"forged")
            with self.assertRaises(DeltaRouteError):
                build_index(root)


if __name__ == "__main__":
    unittest.main()
