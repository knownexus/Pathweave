#!/usr/bin/env python3
"""Phase 4l: explicit-subject mismatch, scoped pending/retcon and knowledge holds.

The GitHub transport is synthetic, not a credentialed private-repo session.
A literal source anchor and no matching ledger term NEVER authorize a story
answer, a retcon winner, participant knowledge, or consent.
"""
from __future__ import annotations

from copy import deepcopy
import unittest

from evaluate_canon_evidence_reconciliation import (
    STATUS, ReconciliationError,
    LEDGER_PATH, RETCON_PATH,
    _canonical_section, _scope_sections, reconcile,
)
from test_handoff_canon_evidence import (
    HEAD, MOVED, REFERENCE, CANON_BIBLE, MockPinnedGit,
)
from github_pinned_locator_refresh import GitHubLocatorError


def request(fake, path=REFERENCE, subject="Mira", heading_line=0,
            anchor="The record describes an incident", terms=None, privacy="unspecified"):
    return {
        "candidate": fake.candidate(path=path, heading_line=heading_line),
        "subject": subject,
        "evidence_anchor": anchor,
        "scope_terms": terms if terms is not None else ["baking"],
        "privacy_scope": privacy,
    }


class EvidenceReconciliationTests(unittest.TestCase):
    def test_exact_reference_anchor_is_still_not_an_authorized_fact(self):
        fake = MockPinnedGit()
        out = reconcile(fake.client(), request(fake))
        self.assertEqual(out["status"], STATUS)
        self.assertEqual(out["triage"], "HOLD_SUBJECT_AND_AUTHORITY_NOT_ADJUDICATED")
        self.assertEqual(out["source_path"], REFERENCE)
        self.assertEqual(out["candidate_section"]["start_line"], 1)
        self.assertTrue(out["candidate_section"]["exact_anchor_found_in_section"])
        self.assertEqual(out["candidate_section"]["explicit_heading_subject_detected"], "Mira")
        self.assertTrue(out["candidate_section"]["requested_subject_matches_explicit_heading"])
        self.assertEqual(out["policy"]["matched_ledger_sections"], [])
        self.assertEqual(out["policy"]["matched_retcon_sections"], [])
        self.assertTrue(out["policy"]["no_scope_hit_does_not_clear_archived_or_ambiguous_pending"])
        self.assertFalse(out["policy"]["current_pending_fact_priority_reconciled"])
        self.assertFalse(out["policy"]["retcon_winner_determined"])
        self.assertFalse(out["answer_authorized"])
        self.assertFalse(out["character_knowledge_granted"])
        self.assertFalse(out["consent_assumed"])
        self.assertFalse(out["candidate_text_disclosed"])
        self.assertEqual(fake.head_calls, 3)
        self.assertFalse("The record describes an incident" in str(out))
        self.assertTrue(out["main_sha_verified_twice_in_handoff_and_after_reconciliation"])

    def test_mira_query_must_not_accept_phills_baking_heading(self):
        fake = MockPinnedGit()
        out = reconcile(fake.client(), request(
            fake, path=CANON_BIBLE, subject="Mira", heading_line=2,
            anchor="Phill likes cinnamon rolls.",
        ))
        self.assertEqual(out["triage"], "REJECT_EXPLICIT_WRONG_SUBJECT")
        self.assertEqual(out["candidate_section"]["explicit_heading_subject_detected"], "Phill")
        self.assertFalse(out["candidate_section"]["requested_subject_matches_explicit_heading"])
        self.assertTrue(out["candidate_section"]["exact_anchor_found_in_section"])
        self.assertFalse(out["answer_authorized"])

    def test_valid_phill_source_remains_review_only(self):
        fake = MockPinnedGit()
        out = reconcile(fake.client(), request(
            fake, path=CANON_BIBLE, subject="Phill", heading_line=2,
            anchor="Phill likes cinnamon rolls.", terms=["cinnamon"],
        ))
        self.assertEqual(out["triage"], "HOLD_SUBJECT_AND_AUTHORITY_NOT_ADJUDICATED")
        self.assertTrue(out["candidate_section"]["requested_subject_matches_explicit_heading"])
        self.assertFalse(out["answer_authorized"])

    def test_anchor_not_present_inside_selected_section_is_rejected(self):
        fake = MockPinnedGit()
        out = reconcile(fake.client(), request(
            fake, path=CANON_BIBLE, subject="Phill", heading_line=2,
            anchor="Details not related to Mira baking.",
        ))
        self.assertEqual(out["triage"], "REJECT_ANCHOR_NOT_IN_CANDIDATE_SECTION")
        self.assertFalse(out["candidate_section"]["exact_anchor_found_in_section"])

    def test_pending_partial_and_retcon_overlaps_force_reconciliation(self):
        ledger = (
            "# Ledger\n"
            "## ALT-CP-EXAMPLE — Mira kitchen\n"
            "**Status:** PENDING (coverage still open).\n"
            "Exact baking process missing; don't reconstruct.\n"
            "## ALT-SYNC-EXAMPLE — cake repairs\n"
            "**Status:** PARTIAL; unknown context.\n"
            "The baking summary is not the original text.\n"
            "## ALT-SYNC-MERGED\n"
            "**Status:** MERGED.\n"
            "Unrelated matters.\n"
        )
        retcons = (
            "# Retcons\n"
            "## Live Corrections\n"
            "### RC-EXAMPLE — baking subject correction\n"
            "The earlier baking source belonged to a different person.\n"
        )
        fake = MockPinnedGit(source_overrides={
            LEDGER_PATH: ledger, RETCON_PATH: retcons,
        })
        out = reconcile(fake.client(), request(fake, terms=["baking"]))
        self.assertEqual(out["triage"], "HOLD_POSSIBLE_PENDING_OR_RETCON_OVERLAP")
        self.assertGreaterEqual(len(out["policy"]["matched_ledger_sections"]), 2)
        self.assertGreaterEqual(len(out["policy"]["matched_retcon_sections"]), 1)
        self.assertEqual(out["policy"]["potential_pending_records"], 1)
        self.assertEqual(out["policy"]["potential_partial_records"], 1)
        self.assertFalse(out["policy"]["current_pending_fact_priority_reconciled"])
        self.assertFalse(out["policy"]["retcon_winner_determined"])
        self.assertFalse(out["answer_authorized"])

    def test_merged_hit_does_not_override_open_archived_uncertainty(self):
        fake = MockPinnedGit(source_overrides={
            LEDGER_PATH: (
                "# Ledger\n"
                "## ALT-SYNC-TEST\n"
                "**Status:** MERGED by later sync.\n"
                "The baking clue was included.\n"
            ),
        })
        out = reconcile(fake.client(), request(fake))
        self.assertEqual(out["triage"], "HOLD_POSSIBLE_PENDING_OR_RETCON_OVERLAP")
        self.assertEqual(out["policy"]["potential_pending_records"], 0)
        self.assertEqual(out["policy"]["matched_ledger_sections"][0]["record_status"], "MERGED")
        self.assertTrue(out["policy"]["no_scope_hit_does_not_clear_archived_or_ambiguous_pending"])
        self.assertFalse(out["answer_authorized"])

    def test_private_claim_from_reviewer_does_not_grant_disclosure(self):
        fake = MockPinnedGit()
        for privacy in ("possible_private", "established_public_by_reviewer"):
            with self.subTest(privacy=privacy):
                out = reconcile(fake.client(), request(fake, privacy=privacy))
                self.assertEqual(out["privacy"]["reviewer_scope_claim"], privacy)
                self.assertFalse(out["privacy"]["disclosure_allowed"])
                self.assertFalse(out["privacy"]["participant_witness_and_channel_scope_established"])
                self.assertFalse(out["privacy"]["consent_established"])
                self.assertFalse(out["character_knowledge_granted"])

    def test_stale_candidate_sha_produces_only_blocked_receipt(self):
        fake = MockPinnedGit()
        wrong = request(fake)
        wrong["candidate"]["expected_main_sha"] = MOVED
        out = reconcile(fake.client(), wrong)
        self.assertEqual(out["status"], "BLOCKED_UNVERIFIED_HANDOFF")
        self.assertEqual(out["handoff_status"], "BLOCKED_STALE_SOURCE_COMMIT")
        self.assertFalse(out["answer_authorized"])
        self.assertEqual(fake.endpoints, ["/git/ref/heads/main"])

    def test_ref_moving_during_reconciliation_fails_closed(self):
        fake = MockPinnedGit(heads=[HEAD, HEAD, MOVED])
        with self.assertRaisesRegex(ReconciliationError, "MAIN_MOVED_DURING_RECONCILIATION"):
            reconcile(fake.client(), request(fake))

    def test_forged_or_corrupted_candidate_sha_rejected(self):
        fake = MockPinnedGit()
        request_data = request(fake)
        request_data["candidate"]["source_blob_sha"] = "0"*40
        out = reconcile(fake.client(), request_data)
        self.assertEqual(out["status"], "BLOCKED_UNVERIFIED_HANDOFF")
        self.assertEqual(out["handoff_status"], "BLOCKED_STALE_SOURCE_BLOB")
        self.assertFalse(out["answer_authorized"])

    def test_bad_case_fields_and_unsafe_scope_refuse_all_reads(self):
        fake = MockPinnedGit()
        good = request(fake)
        cases = []
        for bad_subject in ("Flarnus", "", "mira"):
            wrong = deepcopy(good)
            wrong["subject"] = bad_subject
            cases.append(wrong)
        for bad_anchor in ("Mira", "x"*257, "incident\nforged"):
            wrong = deepcopy(good)
            wrong["evidence_anchor"] = bad_anchor
            cases.append(wrong)
        for bad_terms in (["baking", "BAKING"], ["x"], ["baking\nPENDING"], [14], list("abcdefg")):
            wrong = deepcopy(good)
            wrong["scope_terms"] = bad_terms
            cases.append(wrong)
        for privacy in (True, "approved", ["private"]):
            wrong = deepcopy(good)
            wrong["privacy_scope"] = privacy
            cases.append(wrong)
        extra = deepcopy(good)
        extra["answer_authorized"] = True
        cases.append(extra)
        for case in cases:
            with self.subTest(bad=case):
                fake.endpoints.clear()
                with self.assertRaises((ReconciliationError, TypeError)):
                    reconcile(fake.client(), case)
                self.assertEqual(fake.endpoints, [])

    def test_uninterpreted_headings_do_not_automatically_establish_identity(self):
        ref = "# Case notes\nEvidence about Mira and Phill.\n"
        section, start, end, explicit = _canonical_section(ref, 0)
        self.assertIsNone(explicit)
        self.assertEqual((start, end), (1, 2))
        self.assertEqual(section, ref)

    def test_structured_status_parser_separates_pending_partial_merged(self):
        ledger = (
            "## Something else\n**Status:** MERGED by sync.\nThe lantern is ready.\n"
            "## Later\n**Status:** PARTIAL.\nA lantern still missing.\n"
            "### Old\n**Status:** \`PENDING\`.\nThe lantern has a missing shard.\n"
        )
        hits = _scope_sections(ledger, ["lantern"], ledger=True)
        self.assertEqual([h["record_status"] for h in hits],
                         ["MERGED", "PARTIAL", "PENDING"])
        self.assertTrue(all(h["interpretation"] == "POSSIBLE_OVERLAP_NOT_FACT_RESOLUTION"
                            for h in hits))

    def test_source_corruption_refuses_evidence(self):
        fake = MockPinnedGit()
        fake.corrupt_blob = fake.candidate()["source_blob_sha"]
        with self.assertRaises(GitHubLocatorError):
            reconcile(fake.client(), request(fake))


if __name__ == "__main__":
    unittest.main()
