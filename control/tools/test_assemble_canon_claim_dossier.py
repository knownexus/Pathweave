#!/usr/bin/env python3
"""Phase 4m multi-source scope, claim-conflict and secrecy regressions.

Mocks the actual read-only GitHub REST client with one immutable synthetic
commit; assertions are illustrative, never actual Pathweave story facts.
"""
from __future__ import annotations

from copy import deepcopy
import unittest

from assemble_canon_claim_dossier import (
    ClaimDossierError, STATUS, BIBLE_PATH, LEDGER_PATH, RETCON_PATH,
    STAT_PATHS, assemble,
)
from test_handoff_canon_evidence import (
    HEAD, MOVED, REFERENCE, CANON_BIBLE, MockPinnedGit,
)
from github_pinned_locator_refresh import GitHubLocatorError

PHILL_STATS = "canons/ASCENDANT/02_Phill_Stat_Sheet.md"
SCOPE = {
    "subject": "Mira", "predicate": "synthetic-cake-fact",
    "context_id": "SYNTHETIC-EVENT-A", "time_scope": "SYNTHETIC-TIME-A",
}
OTHER_SCOPE = {**SCOPE, "context_id": "SYNTHETIC-EVENT-B"}


def story_sources():
    return {
        CANON_BIBLE: (
            "# Character Bible\n"
            "## Mira — synthetic cake notes\n"
            "Illustrative statement: the synthetic cake used ten units.\n"
            "## Phill — cooking notes\n"
            "Illustrative statement: Phill used nine units.\n"
        ),
        PHILL_STATS: (
            "# Phill stat sheet\n"
            "## Mira — synthetic mechanical table\n"
            "Illustrative mechanical counter: eleven units.\n"
        ),
        LEDGER_PATH: (
            "# Ledger\n"
            "## ALT-CP-SYNTHETIC-PENDING — Mira\n"
            "**Status:** PENDING.\n"
            "Illustrative scoped update: twelve units.\n"
            "## ALT-SYNC-SYNTHETIC-MERGED — Mira\n"
            "**Status:** MERGED.\n"
            "Illustrative merged note: twelve units.\n"
        ),
        RETCON_PATH: (
            "# Retcons\n"
            "## Mira — synthetic correction\n"
            "Illustrative correction requested: thirteen units.\n"
        ),
    }


def card(fake, path, line, anchor, value, ident, scope=None):
    return {
        "id": ident, "scope": deepcopy(scope or SCOPE),
        "value_label": value, "path": path,
        "source_blob_sha": fake.candidate(path)["source_blob_sha"],
        "heading_line": line, "evidence_anchor": anchor,
    }


def packet(fake, cards, *, scope=None, access="unknown", channel="unknown"):
    return {
        "expected_main_sha": HEAD, "target_scope": deepcopy(scope or SCOPE),
        "evidence_cards": cards,
        "knowledge_context": {
            "actor": "Jake", "channel": channel,
            "reviewer_access_hypothesis": access,
        },
    }


class ClaimDossierTests(unittest.TestCase):
    def build(self):
        return MockPinnedGit(source_overrides=story_sources())

    def bible(self, fake, value="ten", scope=None):
        return card(
            fake, CANON_BIBLE, 2,
            "Illustrative statement: the synthetic cake used ten units.",
            value, "bible", scope,
        )

    def stat(self, fake, value="eleven", scope=None):
        return card(
            fake, PHILL_STATS, 2,
            "Illustrative mechanical counter: eleven units.",
            value, "stat", scope,
        )

    def pending(self, fake, value="twelve", line=2, scope=None):
        return card(
            fake, LEDGER_PATH, line,
            ("Illustrative scoped update: twelve units." if line == 2
             else "Illustrative merged note: twelve units."),
            value, "pending" if line == 2 else "merged", scope,
        )

    def retcon(self, fake, value="thirteen", scope=None):
        return card(
            fake, RETCON_PATH, 2,
            "Illustrative correction requested: thirteen units.",
            value, "retcon", scope,
        )

    def test_stat_and_bible_conflict_flags_priority_review_never_auto_picks_stat(self):
        fake = self.build()
        result = assemble(fake.client(), packet(fake, [
            self.bible(fake), self.stat(fake),
        ]))
        self.assertEqual(result["status"], STATUS)
        self.assertEqual(result["triage"], "HOLD_COMPETING_SOURCE_ASSERTIONS")
        self.assertTrue(result["different_literal_value_labels_same_declared_scope"])
        self.assertEqual(result["stat_card_ids_requiring_mechanical_priority_review"], ["stat"])
        self.assertFalse(result["priority_winner_determined"])
        self.assertFalse(result["semantic_entailment_verified"])
        self.assertFalse(result["answer_authorized"])
        self.assertFalse(result["character_knowledge_granted"])
        self.assertFalse(result["source_text_disclosed"])
        self.assertFalse(result["claim_values_disclosed"])
        self.assertEqual(result["verified_card_count"], 2)
        self.assertEqual(result["same_scope_eligible_card_count"], 2)
        self.assertEqual(fake.head_calls, 3)
        self.assertNotIn("Illustrative statement", str(result))
        self.assertNotIn("synthetic cake used ten units", str(result))

    def test_pending_same_scope_vs_old_bible_detected_but_not_resolved(self):
        fake = self.build()
        result = assemble(fake.client(), packet(fake, [
            self.bible(fake), self.pending(fake),
        ]))
        self.assertEqual(result["triage"], "HOLD_COMPETING_SOURCE_ASSERTIONS")
        self.assertEqual(result["pending_or_partial_ledger_card_ids"], ["pending"])
        self.assertEqual(result["cards"][1]["ledger_status"], "PENDING")
        self.assertTrue(result["archived_pending_and_unseen_scope_cannot_be_cleared"])
        self.assertFalse(result["priority_winner_determined"])

    def test_merged_ledger_is_not_a_fresh_override(self):
        fake = self.build()
        result = assemble(fake.client(), packet(fake, [
            self.bible(fake, value="twelve"),
            self.pending(fake, value="twelve", line=5),
        ]))
        self.assertEqual(result["triage"], "HOLD_SEMANTIC_AND_KNOWLEDGE_ADJUDICATION")
        self.assertEqual(result["merged_ledger_card_ids_not_overriding_canon"], ["merged"])
        self.assertEqual(result["pending_or_partial_ledger_card_ids"], [])
        self.assertFalse(result["priority_winner_determined"])

    def test_owner_retcon_is_a_scope_review_not_independent_stat_override(self):
        fake = self.build()
        out = assemble(fake.client(), packet(fake, [
            self.bible(fake, "ten"), self.retcon(fake, "thirteen"),
        ]))
        self.assertEqual(out["triage"], "HOLD_COMPETING_SOURCE_ASSERTIONS")
        self.assertEqual(out["retcon_card_ids_requiring_owner_scope_review"], ["retcon"])
        self.assertFalse(out["priority_winner_determined"])

    def test_pending_from_different_event_does_not_override_requested_scope(self):
        fake = self.build()
        out = assemble(fake.client(), packet(fake, [
            self.bible(fake), self.pending(fake, scope=OTHER_SCOPE),
        ]))
        self.assertEqual(out["triage"], "HOLD_DECLARED_SCOPE_MISMATCH")
        self.assertEqual(out["out_of_declared_scope_card_ids"], ["pending"])
        self.assertEqual(out["pending_or_partial_ledger_card_ids"], [])
        self.assertEqual(out["same_scope_eligible_card_count"], 1)
        self.assertFalse(out["priority_winner_determined"])
        self.assertFalse(out["cards"][1]["scope_semantically_confirmed"])

    def test_explicit_wrong_subject_heading_rejected_without_inferred_fact(self):
        fake = self.build()
        bad = card(
            fake, CANON_BIBLE, 4,
            "Illustrative statement: Phill used nine units.",
            "nine", "wrong_person",
        )
        out = assemble(fake.client(), packet(fake, [self.bible(fake), bad]))
        self.assertEqual(out["triage"], "REJECT_INVALID_CITATION_OR_EXPLICIT_SUBJECT")
        self.assertEqual(out["rejected_card_ids"], ["wrong_person"])
        self.assertEqual(out["cards"][1]["disposition"],
                         "REJECT_EXPLICIT_HEADING_SUBJECT_MISMATCH")
        self.assertFalse(out["answer_authorized"])

    def test_heading_section_boundaries_prevent_wrong_neighbor_anchor(self):
        fake = self.build()
        bad = self.bible(fake)
        bad["evidence_anchor"] = "Illustrative statement: Phill used nine units."
        out = assemble(fake.client(), packet(fake, [bad, self.stat(fake)]))
        self.assertEqual(out["cards"][0]["disposition"],
                         "REJECT_ANCHOR_MISSING_FROM_SCOPED_SECTION")
        self.assertFalse(out["cards"][0]["exact_anchor_present"])
        self.assertFalse(out["answer_authorized"])

    def test_same_literal_value_is_never_semantic_or_knowledge_approval(self):
        fake = self.build()
        out = assemble(fake.client(), packet(fake, [
            self.bible(fake, "same"), self.stat(fake, "same"),
        ]))
        self.assertFalse(out["different_literal_value_labels_same_declared_scope"])
        self.assertEqual(out["triage"], "HOLD_SEMANTIC_AND_KNOWLEDGE_ADJUDICATION")
        self.assertFalse(out["semantic_entailment_verified"])
        self.assertFalse(out["answer_authorized"])

    def test_privacy_assertions_never_grant_character_knowledge(self):
        fake = self.build()
        for channel in ("unknown", "vex_dm", "vex_group", "covenant"):
            for access in ("unknown", "possibly_permitted", "possibly_restricted"):
                with self.subTest(channel=channel, access=access):
                    out = assemble(fake.client(), packet(
                        fake, [self.bible(fake), self.stat(fake)],
                        access=access, channel=channel,
                    ))
                    self.assertEqual(out["privacy"]["channel_hypothesis"], channel)
                    self.assertFalse(out["privacy"]["private_disclosure_authorized"])
                    self.assertFalse(out["privacy"]["consent_established"])
                    self.assertFalse(out["privacy"]["participant_channel_and_witness_scope_verified"])
                    self.assertFalse(out["character_knowledge_granted"])

    def test_moving_main_after_multi_source_reads_fails(self):
        fake = MockPinnedGit(
            heads=[HEAD, HEAD, MOVED],
            source_overrides=story_sources(),
        )
        with self.assertRaisesRegex(ClaimDossierError, "MAIN_MOVED_DURING_CLAIM_DOSSIER"):
            assemble(fake.client(), packet(fake, [self.bible(fake), self.stat(fake)]))

    def test_stale_initial_candidate_fails_before_any_other_source(self):
        fake = self.build()
        case = packet(fake, [self.bible(fake), self.stat(fake)])
        case["expected_main_sha"] = MOVED
        out = assemble(fake.client(), case)
        self.assertEqual(out["status"], "BLOCKED_STALE_OR_INVALID_STARTER_EVIDENCE")
        self.assertEqual(out["handoff_status"], "BLOCKED_STALE_SOURCE_COMMIT")
        self.assertFalse(out["answer_authorized"])
        self.assertEqual(fake.endpoints, ["/git/ref/heads/main"])

    def test_modified_secondary_source_git_sha_fails_closed(self):
        fake = self.build()
        secondary = self.stat(fake)
        secondary["source_blob_sha"] = "0"*40
        with self.assertRaisesRegex(ClaimDossierError, "blob changed"):
            assemble(fake.client(), packet(fake, [self.bible(fake), secondary]))

    def test_corrupted_secondary_git_bytes_rejected(self):
        fake = self.build()
        fake.corrupt_blob = fake.candidate(PHILL_STATS)["source_blob_sha"]
        with self.assertRaises(GitHubLocatorError):
            assemble(fake.client(), packet(fake, [self.bible(fake), self.stat(fake)]))

    def test_untrusted_approval_labels_are_rejected_before_network(self):
        fake = self.build()
        base = packet(fake, [self.bible(fake), self.stat(fake)])
        bad_cases = []
        bad = deepcopy(base)
        bad["knowledge_context"]["reviewer_access_hypothesis"] = "approved"
        bad_cases.append(bad)
        bad = deepcopy(base)
        bad["evidence_cards"][0]["authority_verified"] = True
        bad_cases.append(bad)
        bad = deepcopy(base)
        bad["target_scope"]["predicate"] = "x"
        bad_cases.append(bad)
        bad = deepcopy(base)
        bad["evidence_cards"][1]["scope"]["context_id"] = "../"
        # "../../" by itself is a label, but a structural scope claim
        # has no authority regardless of its spelling: do not rely on this
        # as a path-validation test.
        bad["evidence_cards"][1]["source_blob_sha"] = "invalid"
        bad_cases.append(bad)
        bad = deepcopy(base)
        bad["evidence_cards"][1]["heading_line"] = True
        bad_cases.append(bad)
        bad = deepcopy(base)
        bad["evidence_cards"].append(deepcopy(bad["evidence_cards"][1]))
        bad_cases.append(bad)
        for bad in bad_cases:
            with self.subTest(case=bad):
                fake.endpoints.clear()
                with self.assertRaises(ClaimDossierError):
                    assemble(fake.client(), bad)
                self.assertEqual(fake.endpoints, [])


if __name__ == "__main__":
    unittest.main()
