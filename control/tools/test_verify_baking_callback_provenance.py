#!/usr/bin/env python3
"""Phase 4h: immutable transcript-provenance and knowledge-scope safety checks."""
from __future__ import annotations

from pathlib import Path
import shutil
import tempfile
import unittest

from read_immutable_git_evidence import pinned_source_bytes, pinned_source_text

from verify_baking_callback_provenance import (
    BASE, ROOT, OBSERVED_MAIN, BAKING_REFERENCE, BAKING_MANIFEST, BAKING_SHARD,
    PACKAGE_ID, REFERENCE_ID, SOURCES, SHARD_SHA256,
    CallbackEvidenceError, _messages, verify,
)


class BakingCallbackProvenanceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = verify(ROOT, verified_main_sha=OBSERVED_MAIN)

    def test_complete_selected_callback_evidence_is_sha_verified(self):
        report = self.result
        self.assertEqual(
            report["status"], "PASS_SOURCE_PROVENANCE_ONLY_NOT_SEMANTIC_DEPLOYMENT"
        )
        self.assertEqual(report["authority_mode"], "preview_only")
        self.assertEqual(report["cutover_status"], "BLOCKED")
        self.assertFalse(report["actionable_routes"])
        self.assertEqual(report["observed_main_sha"], OBSERVED_MAIN)
        self.assertEqual(report["source_messages_total"], 41)
        self.assertEqual(report["source_messages_authored_by_player"], 20)
        self.assertEqual(report["source_messages_assistant_narration"], 21)
        self.assertEqual(report["verified_source_files"], 9)
        self.assertEqual(report["all_verified_source_blob_bytes"], 169866)
        self.assertEqual(report["core_evidence_full_bytes"], 33142)
        self.assertEqual(report["manifest_blob_sha"], SOURCES["manifest"][1])
        self.assertEqual(report["source_shard_blob_sha"], SOURCES["shard"][1])
        self.assertEqual(report["source_shard_sha256"], SHARD_SHA256)
        self.assertEqual(report["correct_reference"], BAKING_REFERENCE)
        self.assertEqual(report["package_id"], PACKAGE_ID)

    def test_known_bad_heading_does_not_become_miras_canonical_incident(self):
        result = self.result
        self.assertTrue(result["wrong_subject_lexical_route_rejected"])
        self.assertEqual(result["historical_eyewitness_boundary"],
                         "Phill_observed_aftermath_not_baking_process")
        self.assertEqual(result["historical_vs_retelling_audience"],
                         "distinguished_no_automatic_knowledge_transfer")
        self.assertTrue(result["provenance_complete_for_selected_callback"])
        self.assertEqual(result["automatic_story_answers_authorized"], 0)
        self.assertEqual(result["automated_character_knowledge_grants"], 0)
        self.assertFalse(result["end_to_end_retrieval_latency_measured"])
        self.assertFalse(result["standalone_github_live_token_tested"])
        self.assertFalse(result["general_natural_language_relevance_measured"])

    def test_selected_message_ordinals_and_user_narration_scope(self):
        report = self.result
        probes = {p["id"]: p for p in report["evidence_probes"]}
        self.assertEqual(report["verified_evidence_probe_count"], 9)
        self.assertEqual(probes["phill_reports_after_hunt"]["source_ordinal"], 16)
        self.assertEqual(probes["phill_reports_after_hunt"]["source_header_line"], 401)
        self.assertEqual(probes["phill_reports_after_hunt"]["archive_role"], "USER")
        self.assertEqual(probes["mira_disputes_bomb_metaphor"]["source_ordinal"], 17)
        self.assertEqual(probes["phill_absent_for_baking_itself"]["source_ordinal"], 18)
        self.assertEqual(probes["phill_absent_for_baking_itself"]["archive_role"], "USER")
        self.assertEqual(probes["mira_eggs_explanation"]["source_ordinal"], 19)
        self.assertEqual(probes["mira_eggs_explanation"]["archive_role"], "ASSISTANT")
        self.assertEqual(probes["ordinary_recipe_lava_cake"]["source_ordinal"], 20)
        self.assertEqual(probes["cake_mix_bowl_callback"]["source_ordinal"], 24)
        for p in report["evidence_probes"]:
            self.assertFalse(p["answer_authorized"])
            self.assertTrue(p["not_a_character_knowledge_grant"])
            self.assertEqual(p["source_package"], PACKAGE_ID)
            self.assertEqual(p["source_blob_sha"], SOURCES["shard"][1])
            self.assertGreaterEqual(p["source_header_line"], 1)

    def test_source_precision_guards_not_literalized_or_transferred(self):
        report = self.result
        self.assertEqual(report["explicit_non_inference_guard_count"], 5)
        denied = {p["id"] for p in report["non_inference_guards"]}
        self.assertEqual(denied, {
            "explosion_as_literal_event", "sentient_flour_as_mechanic",
            "abnormal_egg_mechanics", "invented_exact_baking_date",
            "invented_cause_of_mistake",
        })
        self.assertTrue(all(
            p["disposition"] == "BLOCK_UNESTABLISHED_LITERALIZATION_OR_CAUSAL_DETAIL"
            and not p["character_knowledge_granted"]
            for p in report["non_inference_guards"]
        ))

    def test_shard_parser_has_the_same_immutable_forty_one_ordinals(self):
        text = pinned_source_text(BAKING_SHARD, SOURCES["shard"][1])
        messages = _messages(text)
        self.assertEqual(len(messages), 41)
        self.assertEqual(messages[16]["header_line"], 401)
        self.assertEqual(messages[17]["header_line"], 406)
        self.assertEqual(messages[18]["header_line"], 452)
        self.assertEqual(messages[19]["header_line"], 457)
        self.assertIn("the flour attacked her", messages[18]["text"])
        self.assertIn("They were not behaving the way eggs ought to behave.",
                      messages[19]["text"])
        self.assertNotIn("I unfortunately was out hunting dinner.",
                         messages[19]["text"])

    def test_unverified_main_does_not_access_any_evidence(self):
        for sha in (None, "0" * 40, "a" * 40):
            result = verify(ROOT, verified_main_sha=sha)
            self.assertEqual(result["status"], "BLOCKED_STALE_OR_UNVERIFIED_MAIN")
            self.assertFalse(result["actionable_routes"])
            self.assertEqual(result["transcript_messages_reviewed"], 0)
            self.assertEqual(result["authorized_answers"], 0)

    @staticmethod
    def _copy_bundle(destination: Path):
        for path, expected_sha in SOURCES.values():
            target = destination / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(pinned_source_bytes(path, expected_sha))

    def test_tampered_shard_reference_and_manifest_all_fail_closed(self):
        for kind in ("shard", "reference", "manifest", "packages", "boundaries"):
            with self.subTest(kind=kind), tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                self._copy_bundle(root)
                path = root / SOURCES[kind][0]
                path.write_bytes(path.read_bytes() + b"\nFORGED APPROVAL\n")
                with self.assertRaises(CallbackEvidenceError):
                    verify(root, verified_main_sha=OBSERVED_MAIN)

    def test_missing_evidence_is_not_silently_reconstructed(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self._copy_bundle(root)
            (root / SOURCES["manifest"][0]).unlink()
            with self.assertRaises(CallbackEvidenceError):
                verify(root, verified_main_sha=OBSERVED_MAIN)

    def test_symlink_to_other_file_is_rejected_even_if_content_same(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self._copy_bundle(root)
            ref = root / SOURCES["reference"][0]
            contents = ref.read_bytes()
            original = ref.with_name("copy.md")
            original.write_bytes(contents)
            ref.unlink()
            ref.symlink_to(original)
            with self.assertRaises(CallbackEvidenceError):
                verify(root, verified_main_sha=OBSERVED_MAIN)


if __name__ == "__main__":
    unittest.main()
