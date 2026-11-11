#!/usr/bin/env python3
"""Pinned historical Git evidence loader safety tests (no network or story reads)."""
from __future__ import annotations

from pathlib import Path
import tempfile
import unittest

from read_immutable_git_evidence import (
    PinnedEvidenceError, pinned_source_bytes, pinned_source_text,
)
from route_canon_heading_locator import ROOT, _blob_sha

REF_PATH = "canons/ASCENDANT/reference/Mira_Baking_Incidents_and_Domestic_Kitchen_Callbacks.md"
REF_SHA = "8792d80d77229d12498e00f9c638e90c4efe7497"
KNOWLEDGE_PATH = "canons/ASCENDANT/07a_Communication_and_Knowledge_Invariants.md"
KNOWLEDGE_SHA = "f5d0010bdbab9d5854e9327582995bdf6ef2093a"


class PinnedEvidenceTests(unittest.TestCase):
    def test_immutable_main_commit_sources_are_hash_verified(self):
        raw = pinned_source_bytes(REF_PATH, REF_SHA)
        text = pinned_source_text(REF_PATH, REF_SHA)
        self.assertEqual(raw.decode("utf-8"), text)
        self.assertEqual(_blob_sha(raw), REF_SHA)
        self.assertIn("REF-ASC-MIRA-BAKING-001", text)
        guard = pinned_source_text(KNOWLEDGE_PATH, KNOWLEDGE_SHA)
        self.assertIn("Relationship ≠ communication channel", guard)

    def test_wrong_hash_and_unallowed_paths_fail_closed(self):
        with self.assertRaises(PinnedEvidenceError):
            pinned_source_bytes(REF_PATH, "0" * 40)
        for invalid in (
            "../secret.md",
            "control/00b_Project_Instructions_and_Session_Rules.md",
            "canons/ASCENDANT/../ROOT/00_CURRENT_STATE.md",
            "/canons/ASCENDANT/reference/x.md",
        ):
            with self.subTest(invalid=invalid):
                with self.assertRaises(PinnedEvidenceError):
                    pinned_source_bytes(invalid, REF_SHA)

    def test_temporary_fixture_bytes_need_exact_git_hash(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            file = root / REF_PATH
            file.parent.mkdir(parents=True)
            exact = pinned_source_bytes(REF_PATH, REF_SHA)
            file.write_bytes(exact)
            self.assertEqual(pinned_source_bytes(REF_PATH, REF_SHA, root), exact)
            file.write_bytes(exact + b"\nforged")
            with self.assertRaises(PinnedEvidenceError):
                pinned_source_bytes(REF_PATH, REF_SHA, root)

    def test_symlink_is_not_a_fixture_source(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            file = root / REF_PATH
            file.parent.mkdir(parents=True)
            copy = file.parent / "other.md"
            copy.write_bytes(pinned_source_bytes(REF_PATH, REF_SHA))
            file.symlink_to(copy)
            with self.assertRaises(PinnedEvidenceError):
                pinned_source_bytes(REF_PATH, REF_SHA, root)


if __name__ == "__main__":
    unittest.main()
