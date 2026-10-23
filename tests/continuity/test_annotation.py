from __future__ import annotations

import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))

from pathweave_runtime.annotation import (
    AnnotationError,
    JsonDraftAnnotator,
    annotation_prompt,
    parse_annotation,
)
from pathweave_runtime.context import SceneContext
from pathweave_runtime.entities import EntityRecord, IdentityGraph
from pathweave_runtime.generation import GenerationCandidate, GenerationOrchestrator, GenerationStatus
from pathweave_runtime.knowledge import KnowledgeMatrix
from pathweave_runtime.validation import (
    DeterministicValidator,
    DraftContract,
    PlayerActionKind,
    PlayerAgencyAction,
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


class OneCandidateGenerator:
    def generate(self, request):
        # Deliberately omits the dangerous claim from its own sidecar.
        return GenerationCandidate("Phill agrees to the binding commitment.", DraftContract())


class ConsentAnnotator:
    def annotate(self, scene_context, user_input, draft_text, evidence_packets=()):
        return DraftContract(
            player_actions=(
                PlayerAgencyAction("PHILL", PlayerActionKind.COMMITMENT),
            )
        )


class BrokenAnnotator:
    def annotate(self, scene_context, user_input, draft_text, evidence_packets=()):
        raise AnnotationError("fixture failure")


class AnnotationTests(unittest.TestCase):
    def test_parser_does_not_accept_model_source_verification_or_player_authorization(self):
        contract = parse_annotation(
            json.dumps(
                {
                    "callback_uses": [
                        {"query": "private callback", "exact_source_verified": True}
                    ],
                    "player_actions": [
                        {
                            "actor_entity_id": "PHILL",
                            "kind": "CONSENT",
                            "user_supplied": True,
                        }
                    ],
                }
            )
        )
        self.assertFalse(contract.callback_uses[0].exact_source_verified)
        self.assertFalse(contract.player_actions[0].user_supplied)

    def test_prompt_is_claim_extraction_not_validity_judgment(self):
        payload = json.loads(
            annotation_prompt(context(), "I watch.", "Phill promises forever.")
        )
        self.assertIn("Do not judge", payload["task"])
        self.assertTrue(
            any("Do not omit" in rule for rule in payload["rules"])
        )

    def test_generator_cannot_bypass_validation_by_omitting_sidecar_claim(self):
        outcome = GenerationOrchestrator(
            OneCandidateGenerator(),
            DeterministicValidator(graph(), KnowledgeMatrix()),
            annotator=ConsentAnnotator(),
            max_attempts=1,
        ).run(context(), "I watch.")
        self.assertEqual(outcome.status, GenerationStatus.BLOCKED)
        self.assertEqual(
            outcome.validation.issues[0].code,
            "PLAYER_AGENCY_VIOLATION",
        )

    def test_annotation_failure_is_fail_closed(self):
        outcome = GenerationOrchestrator(
            OneCandidateGenerator(),
            DeterministicValidator(graph(), KnowledgeMatrix()),
            annotator=BrokenAnnotator(),
        ).run(context(), "continue")
        self.assertEqual(outcome.status, GenerationStatus.BLOCKED)
        self.assertEqual(outcome.validation.issues[0].code, "ANNOTATION_FAILURE")
        self.assertIsNone(outcome.text)

    def test_json_annotator_adapter(self):
        annotator = JsonDraftAnnotator(lambda prompt: '{"callback_uses":[]}')
        contract = annotator.annotate(context(), "continue", "draft")
        self.assertEqual(contract, DraftContract())


if __name__ == "__main__":
    unittest.main()
