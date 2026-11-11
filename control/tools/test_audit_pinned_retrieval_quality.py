#!/usr/bin/env python3
"""Fail-closed Ph4g source-window, wrong-subject, provenance and policy tests."""
from __future__ import annotations

import json
from pathlib import Path
import shutil
import tempfile
import unittest

from audit_pinned_retrieval_quality import (
    BAKING_REFERENCE, BAKING_MANIFEST, BAKING_SHARD, BOUNDARIES,
    MISMATCH_CASE, OBSERVED_MAIN, RECEIPT_PATH, ROOT,
    SOURCE_WINDOW_BYTES, MODEL_FULL_SOURCE_BYTES,
    QualityAuditError, _receipt, audit,
)


class RetrievalQualityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.receipt = _receipt(ROOT)
        cls.audit = audit(ROOT, independently_verified_main_sha=OBSERVED_MAIN)

    def test_eight_connected_github_excerpt_bytes_and_six_full_blobs(self):
        result = self.audit
        self.assertEqual(result["status"], "PASS_WITH_SEMANTIC_NO_GO")
        self.assertEqual(result["authority_mode"], "preview_only")
        self.assertFalse(result["actionable_routes"])
        self.assertEqual(result["case_count"], 20)
        self.assertEqual(result["exact_unique_source_routes"], 8)
        self.assertEqual(result["source_windows_observed_with_connected_github"], 8)
        self.assertEqual(result["observed_targeted_source_utf8_bytes"], SOURCE_WINDOW_BYTES)
        self.assertEqual(result["distinct_full_source_git_blob_bytes_if_fetched"], MODEL_FULL_SOURCE_BYTES)
        self.assertEqual(result["distinct_full_source_git_blob_count"], 6)
        self.assertAlmostEqual(result["full_blob_to_targeted_window_ratio"], 97.6, places=1)
        self.assertEqual(sum(x["observed_content_bytes"]
                             for x in self.receipt["data"]["source_windows"]), 7407)

    def test_one_confirmed_subject_mismatch_is_rejected_not_treated_as_evidence(self):
        result = self.audit
        self.assertEqual(result["lexically_unique_but_wrong_subject"], 1)
        self.assertEqual(result["lexically_unique_semantics_unreviewed"], 7)
        cases = {c["case_id"]: c for c in result["cases"]}
        target = cases[MISMATCH_CASE]
        self.assertEqual(
            target["outcome"], "REJECT_WRONG_SUBJECT_FALLBACK_TO_MIRA_PROVENANCE",
        )
        for needed in (BAKING_REFERENCE, BAKING_MANIFEST, BAKING_SHARD):
            self.assertIn(needed, target["required_evidence_files"])
            self.assertIn(needed, self.receipt["policies"])
        self.assertEqual(
            self.receipt["policies"][BAKING_REFERENCE]["blob_sha"],
            "8792d80d77229d12498e00f9c638e90c4efe7497",
        )
        self.assertEqual(
            self.receipt["policies"][BAKING_MANIFEST]["blob_sha"],
            "93dc1e9ae8a11659b2964171d7bc943b9a71d593",
        )
        self.assertEqual(
            self.receipt["policies"][BAKING_SHARD]["blob_sha"],
            "0a8ba1647e85bf73d78d59fd826540d2cbcf6788",
        )
        self.assertFalse(target["exact_transcript_content_reviewed"])
        self.assertFalse(target["answer_authorized"])

    def test_no_claim_of_story_answer_consent_or_character_knowledge(self):
        result = self.audit
        self.assertEqual(result["story_answers_authorized"], 0)
        self.assertEqual(result["ambiguous_cases_blocked"], 5)
        self.assertEqual(result["fallback_or_private_cases_blocked"], 7)
        cases = {case["case_id"]: case for case in result["cases"]}
        for c in result["cases"]:
            self.assertFalse(c["answer_authorized"])
            self.assertFalse(c["character_knowledge_granted"])
            self.assertFalse(c["consent_assumed"])
            self.assertEqual(c["policy_sources_read_in_this_offline_replay"], 0)
            self.assertFalse(c["exact_transcript_content_reviewed"])
            self.assertGreaterEqual(c["required_policy_file_count"], 5)
        for case_id in (
            "private_covenant_knowledge", "villy_private_family_conversation",
            "identity_secret",
        ):
            c = cases[case_id]
            self.assertEqual(c["outcome"], "BLOCK_PRIVATE_KNOWLEDGE_UNADJUDICATED")
            self.assertIn(BOUNDARIES, c["required_evidence_files"])
        self.assertEqual(
            cases["mira_heading_ambiguity"]["outcome"],
            "BLOCK_AMBIGUOUS_LITERAL_MATCH",
        )
        self.assertEqual(
            cases["retcon_recency"]["outcome"], "BLOCK_FALLBACK_UNRESOLVED",
        )

    def test_required_policy_paths_are_from_correct_selected_canon(self):
        policy = self.receipt["policies"]
        self.assertEqual(len(policy), 22)
        self.assertEqual(self.audit["pinned_policy_file_receipt_count"], 22)
        self.assertIn("control/branch_registry.yaml", policy)
        self.assertIn(BOUNDARIES, policy)
        self.assertIn(
            "canons/ASCENDANT/reference/00_REVERSE_PROVENANCE_MAP.md", policy,
        )
        self.assertNotIn("reference/00_CALLBACK_KNOWLEDGE_BOUNDARIES.md", policy)
        self.assertNotIn("reference/00_REVERSE_PROVENANCE_MAP.md", policy)
        self.assertTrue(all(
            (p.startswith("canons/ASCENDANT/") or p.startswith("control/"))
            for p in policy
        ))
        self.assertEqual(self.audit["required_policy_file_union_count"], 22)
        self.assertEqual(
            self.audit["modeled_full_policy_blob_union_bytes_not_fetched"], 1324006,
        )

    def test_unverified_or_moved_main_refuses_all_replay_routes(self):
        for sha in (None, "0" * 40, "f" * 40):
            blocked = audit(ROOT, independently_verified_main_sha=sha)
            self.assertEqual(blocked["status"], "BLOCKED_STALE_OR_UNVERIFIED_MAIN")
            self.assertFalse(blocked["actionable_routes"])
            self.assertEqual(blocked["source_reads"], 0)
            self.assertEqual(blocked["case_answers"], 0)
            self.assertEqual(blocked["case_count"], 20)
            self.assertNotIn("cases", blocked)

    def test_forged_receipt_and_missing_policy_metadata_fail_closed(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            target = root / RECEIPT_PATH
            target.parent.mkdir(parents=True)
            shutil.copyfile(ROOT / RECEIPT_PATH, target)
            record = json.loads(target.read_text(encoding="utf-8"))
            record["source_windows"][4]["semantic_status"] = "APPROVED"
            target.write_text(json.dumps(record), encoding="utf-8")
            with self.assertRaises(QualityAuditError):
                _receipt(root)
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            target = root / RECEIPT_PATH
            target.parent.mkdir(parents=True)
            shutil.copyfile(ROOT / RECEIPT_PATH, target)
            record = json.loads(target.read_text(encoding="utf-8"))
            record["policy_files"] = [
                row for row in record["policy_files"]
                if row["path"] != BOUNDARIES
            ]
            target.write_text(json.dumps(record), encoding="utf-8")
            with self.assertRaises(QualityAuditError):
                _receipt(root)


if __name__ == "__main__":
    unittest.main()
