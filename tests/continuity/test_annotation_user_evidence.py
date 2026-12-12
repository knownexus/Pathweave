from __future__ import annotations

import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))

from pathweave_runtime.annotation import annotation_prompt, parse_annotation
from pathweave_runtime.context import SceneContext
from pathweave_runtime.entities import EntityRecord, IdentityGraph
from pathweave_runtime.knowledge import KnowledgeMatrix
from pathweave_runtime.validation import (
    DeterministicValidator,
    PlayerActionKind,
    ValidationDisposition,
)


def context() -> SceneContext:
    return SceneContext(
        grounding_sha="a" * 40,
        canon_id="ASCENDANT",
        canon_path="canons/ASCENDANT",
        location="fixture",
        participants_raw="Phill",
        participant_entity_ids=("PHILL",),
        active_scopes=(),
    )


def graph() -> IdentityGraph:
    result = IdentityGraph()
    result.add_entity(EntityRecord("PHILL", "Phill"))
    return result


def action_payload(*, evidence=None, user_supplied=True):
    item = {
        "actor_entity_id": "PHILL",
        "kind": "CONSENT",
        "user_supplied": user_supplied,
    }
    if evidence is not None:
        item["user_evidence"] = evidence
    return json.dumps({"player_actions": [item]})


class AnnotationUserEvidenceTests(unittest.TestCase):
    def test_exact_user_evidence_authorizes_reflected_protected_action(self):
        contract = parse_annotation(
            action_payload(evidence="I consent"),
            user_input="*I consent*",
        )
        action = contract.player_actions[0]
        self.assertEqual(action.kind, PlayerActionKind.CONSENT)
        self.assertTrue(action.user_supplied)

        report = DeterministicValidator(graph(), KnowledgeMatrix()).validate(contract)
        self.assertEqual(report.disposition, ValidationDisposition.PASS)

    def test_boolean_self_authorization_without_exact_evidence_is_ignored(self):
        contract = parse_annotation(
            action_payload(user_supplied=True),
            user_input="I say nothing.",
        )
        self.assertFalse(contract.player_actions[0].user_supplied)
        report = DeterministicValidator(graph(), KnowledgeMatrix()).validate(contract)
        self.assertEqual(report.disposition, ValidationDisposition.BLOCK)
        self.assertEqual(report.issues[0].code, "PLAYER_AGENCY_VIOLATION")

    def test_paraphrased_evidence_is_not_authorization(self):
        contract = parse_annotation(
            action_payload(evidence="I agree"),
            user_input="*I consent*",
        )
        self.assertFalse(contract.player_actions[0].user_supplied)

    def test_ooc_only_evidence_does_not_authorize_in_story_action(self):
        contract = parse_annotation(
            action_payload(evidence="I consent"),
            user_input="((I consent))",
        )
        self.assertFalse(contract.player_actions[0].user_supplied)
        report = DeterministicValidator(graph(), KnowledgeMatrix()).validate(contract)
        self.assertEqual(report.disposition, ValidationDisposition.BLOCK)

    def test_same_evidence_outside_ooc_can_authorize(self):
        contract = parse_annotation(
            action_payload(evidence="I consent"),
            user_input="((Do not treat this as story: I consent))\n*I consent*",
        )
        self.assertTrue(contract.player_actions[0].user_supplied)

    def test_prompt_requires_exact_evidence_and_excludes_ooc(self):
        payload = json.loads(
            annotation_prompt(
                context(),
                "*I consent*",
                "Phill confirms his consent.",
            )
        )
        rules = "\n".join(payload["rules"])
        self.assertIn("exact verbatim substring", rules)
        self.assertIn("((double parentheses))", rules)
        self.assertIn("user_evidence", payload["schema"]["player_actions"][0])


if __name__ == "__main__":
    unittest.main()
