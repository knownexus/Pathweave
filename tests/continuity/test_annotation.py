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
        return GenerationCandidate("Phill agrees to the binding commitment.", DraftContract())


class ConsentAnnotator:
    def annotate(
        self,
        scene_context,
        user_input,
        draft_text,
        evidence_packets=(),
        knowledge_evidence_packets=(),
    ):
        return DraftContract(
            player_actions=(
                PlayerAgencyAction("PHILL", PlayerActionKind.COMMITMENT),
            )
        )


class BrokenAnnotator:
    def annotate(
        self,
        scene_context,
        user_input,
        draft_text,
        evidence_packets=(),
        knowledge_evidence_packets=(),
    ):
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

    def test_missing_knowledge_fact_id_is_derived_from_entity_and_query(self):
        payload = json.dumps(
            {
                "knowledge_uses": [
                    {
                        "entity_id": "UMBRA",
                        "fact_id": None,
                        "query": "Phill's established fox association",
                    }
                ]
            }
        )
        first = parse_annotation(payload).knowledge_uses[0]
        second = parse_annotation(payload).knowledge_uses[0]
        self.assertTrue(first.fact_id.startswith("KQ-"))
        self.assertEqual(first.fact_id, second.fact_id)
        self.assertEqual(first.query, "Phill's established fox association")

    def test_knowledge_query_is_required(self):
        with self.assertRaises(AnnotationError):
            parse_annotation(
                json.dumps(
                    {
                        "knowledge_uses": [
                            {"entity_id": "UMBRA", "fact_id": "KF-X"}
                        ]
                    }
                )
            )

    def test_prompt_is_claim_extraction_not_validity_judgment(self):
        payload = json.loads(
            annotation_prompt(context(), "I watch.", "Phill promises forever.")
        )
        self.assertIn("Do not judge", payload["task"])
        self.assertTrue(any("Do not omit" in rule for rule in payload["rules"]))
        self.assertTrue(
            any(
                "mechanical assertions" in rule.casefold()
                and "exact field label" in rule.casefold()
                for rule in payload["rules"]
            )
        )
        knowledge_schema = payload["schema"]["knowledge_uses"][0]
        self.assertIn("query", knowledge_schema)
        self.assertIn("null", knowledge_schema["fact_id"])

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
