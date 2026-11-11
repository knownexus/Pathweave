#!/usr/bin/env python3
"""Pathweave Site scene-endpoint selection regression contract.

Checks the actual immutable ASCENDANT main source plus synthetic successive
checkpoint/resume cases. This does NOT exercise the Site's managed backend;
apply/port the selector there and run server integration tests separately.
"""
from __future__ import annotations

import unittest

from read_immutable_git_evidence import pinned_source_text
from check_saved_scene_endpoint import inspect_saved_endpoint, EndpointSelectionError

CURRENT_PATH = "canons/ASCENDANT/00_CURRENT_STATE.md"
CURRENT_BLOB_SHA = "60db204d827b9861785136a958e18ac60c2eda77"
OLD_SCENE = (
    "still the late night of the day after the Court day; Phill's "
    "soul space, after the rotating obstacle course."
)


def synthetic() -> str:
    return (
        "# ASCENDANT — current state\n\n"
        "**Current checkpoint:** ALT-CP-20261111-047\n"
        "**Saved endpoint:** \x60TX-ASC-20261111-031\x60 msg 0012, "
        "**Jake Thayne's lab** in Phill's facility, with Eve.\n"
        "**Scene status:** paused at latest evidence.\n"
        "\n## Earlier checkpoint endpoint — ALT-CP-20261102-034 (superseded for resumption)\n"
        "**When/where:** still the late night of the day after the Court day; "
        "Phill's soul space, after the rotating obstacle course.\n"
        "\n## Resume instruction — ALT-SYNC-20261111-110\n"
        "**Location:** Jake Thayne's lab in Phill's private facility, with Eve.\n"
        "**Exact endpoint** \x60TX-ASC-20261111-031\x60 msg 0012 (Eve).\n"
    )


class SceneEndpointRegression(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.current = pinned_source_text(CURRENT_PATH, CURRENT_BLOB_SHA)

    def test_real_current_state_rejects_observed_old_tool_summary(self):
        receipt = inspect_saved_endpoint(self.current, OLD_SCENE)
        self.assertEqual(receipt["status"], "REJECT_SUPERSEDED_SCENE_SUMMARY")
        self.assertEqual(receipt["saved_transcript_id"], "TX-ASC-20261111-031")
        self.assertEqual(receipt["saved_message_number"], 12)
        self.assertEqual(receipt["canonical_location"], "Jake Thayne's lab")
        self.assertTrue(receipt["superseded_scene_location_match"])
        self.assertTrue(receipt["active_resume_endpoint_crosschecked"])
        self.assertFalse(receipt["scene_summary_authorized_for_rp"])
        self.assertFalse(receipt["character_knowledge_granted"])
        self.assertFalse(receipt["unsaved_chat_events_checked"])

    def test_real_saved_endpoint_is_structurally_consistent(self):
        receipt = inspect_saved_endpoint(
            self.current, "Jake Thayne's lab in Phill's facility"
        )
        self.assertEqual(
            receipt["status"], "LOCATION_STRUCTURALLY_CONSISTENT_NOT_STORY_APPROVED"
        )
        self.assertFalse(receipt["scene_summary_authorized_for_rp"])

    def test_newer_saved_endpoint_beats_old_checkpoint_heading(self):
        out = inspect_saved_endpoint(synthetic(), OLD_SCENE)
        self.assertEqual(out["status"], "REJECT_SUPERSEDED_SCENE_SUMMARY")
        self.assertEqual(out["canonical_location"], "Jake Thayne's lab")

    def test_latest_resume_and_header_must_agree(self):
        bad = synthetic().replace(
            "**Exact endpoint** \x60TX-ASC-20261111-031\x60 msg 0012",
            "**Exact endpoint** \x60TX-ASC-20261111-030\x60 msg 0012",
        )
        with self.assertRaisesRegex(EndpointSelectionError, "contradicts"):
            inspect_saved_endpoint(bad, "Jake Thayne's lab")

    def test_resume_location_cannot_conflict(self):
        bad = synthetic().replace(
            "**Location:** Jake Thayne's lab in Phill's private facility, with Eve.",
            "**Location:** Villy's garden",
        )
        with self.assertRaisesRegex(EndpointSelectionError, "location conflicts"):
            inspect_saved_endpoint(bad, "Jake Thayne's lab")

    def test_duplicate_leading_saved_endpoints_are_rejected(self):
        duplicate = synthetic().replace(
            "**Scene status:**",
            "**Saved endpoint:** \x60TX-ASC-20261111-029\x60 msg 0009, **Old room**.\n"
            "**Scene status:**",
        )
        with self.assertRaisesRegex(EndpointSelectionError, "exactly one"):
            inspect_saved_endpoint(duplicate, "Jake Thayne's lab")

    def test_missing_leading_saved_endpoint_never_falls_back_to_older_checkpoint(self):
        missing = synthetic().replace("**Saved endpoint:**", "**Archived endpoint:**")
        with self.assertRaisesRegex(EndpointSelectionError, "exactly one"):
            inspect_saved_endpoint(missing, OLD_SCENE)

    def test_unknown_scene_is_review_not_approval(self):
        out = inspect_saved_endpoint(synthetic(), "another laboratory")
        self.assertEqual(out["status"], "REVIEW_UNVERIFIED_SCENE_SUMMARY")
        self.assertFalse(out["scene_summary_authorized_for_rp"])

    def test_missing_scene_is_review_not_approval(self):
        out = inspect_saved_endpoint(synthetic(), None)
        self.assertEqual(out["status"], "REVIEW_NO_SCENE_SUMMARY")
        self.assertFalse(out["scene_summary_authorized_for_rp"])

    def test_missing_explicit_location_fails_closed(self):
        bad = synthetic().replace("**Jake Thayne's lab**", "Jake Thayne's lab")
        with self.assertRaisesRegex(EndpointSelectionError, "location lacks"):
            inspect_saved_endpoint(bad, OLD_SCENE)

    def test_untrusted_nontext_source_input_fails_closed(self):
        with self.assertRaises(EndpointSelectionError):
            inspect_saved_endpoint(None, OLD_SCENE)
        with self.assertRaises(EndpointSelectionError):
            inspect_saved_endpoint(synthetic(), {"location": OLD_SCENE})


if __name__ == "__main__":
    unittest.main()
