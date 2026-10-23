from __future__ import annotations

from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))

from pathweave_runtime.context import SceneContext
from pathweave_runtime.critic import (
    SemanticCategory,
    SemanticCriticReport,
    SemanticIssue,
)
from pathweave_runtime.entities import EntityRecord, IdentityGraph
from pathweave_runtime.generation import (
    GenerationCandidate,
    GenerationOrchestrator,
    GenerationStatus,
)
from pathweave_runtime.knowledge import KnowledgeMatrix
from pathweave_runtime.validation import (
    DeterministicValidator,
    DraftContract,
    IdentityAssertion,
    KnowledgeUse,
    PlayerActionKind,
    PlayerAgencyAction,
)


def context() -> SceneContext:
    return SceneContext(
        grounding_sha="e" * 40,
        canon_id="ASCENDANT",
        canon_path="canons/ASCENDANT",
        location="fixture",
        participants_raw="Phill, Charlie",
        participant_entity_ids=("PHILL", "JAKE_THAYNE"),
        active_scopes=("academy",),
    )


def graph() -> IdentityGraph:
    result = IdentityGraph()
    result.add_entity(EntityRecord("PHILL", "Phill"))
    result.add_entity(EntityRecord("JAKE_THAYNE", "Jake Thayne"))
    result.add_alias("Charlie", "JAKE_THAYNE", scope="academy")
    return result


class SequenceGenerator:
    def __init__(self, candidates):
        self.candidates = list(candidates)
        self.requests = []

    def generate(self, request):
        self.requests.append(request)
        index = min(len(self.requests) - 1, len(self.candidates) - 1)
        return self.candidates[index]


class OneRewriteCritic:
    def __init__(self):
        self.calls = 0

    def review(self, scene_context, candidate):
        self.calls += 1
        if self.calls == 1:
            return SemanticCriticReport(
                (
                    SemanticIssue(
                        SemanticCategory.VOICE_CARICATURE,
                        "Jake is reduced to a one-note joke delivery mechanism.",
                        entity_id="JAKE_THAYNE",
                    ),
                )
            )
        return SemanticCriticReport()


class GenerationTests(unittest.TestCase):
    def test_deterministic_block_regenerates_then_emits(self):
        generator = SequenceGenerator(
            [
                GenerationCandidate(
                    "bad",
                    DraftContract(
                        identity_assertions=(
                            IdentityAssertion("Charlie", "PHILL", scope="academy"),
                        )
                    ),
                ),
                GenerationCandidate(
                    "good",
                    DraftContract(
                        identity_assertions=(
                            IdentityAssertion(
                                "Charlie", "JAKE_THAYNE", scope="academy"
                            ),
                        )
                    ),
                ),
            ]
        )
        outcome = GenerationOrchestrator(
            generator, DeterministicValidator(graph(), KnowledgeMatrix())
        ).run(context(), "continue")
        self.assertEqual(outcome.status, GenerationStatus.EMIT)
        self.assertEqual(outcome.text, "good")
        self.assertEqual(len(outcome.receipt.attempts), 2)
        self.assertTrue(generator.requests[1].feedback)
        self.assertIn("IDENTITY_MISMATCH", generator.requests[1].feedback[0])

    def test_retrieval_state_is_never_emitted(self):
        generator = SequenceGenerator(
            [
                GenerationCandidate(
                    "guess",
                    DraftContract(
                        knowledge_uses=(KnowledgeUse("PHILL", "KF-UNKNOWN"),)
                    ),
                )
            ]
        )
        outcome = GenerationOrchestrator(
            generator, DeterministicValidator(graph(), KnowledgeMatrix())
        ).run(context(), "continue")
        self.assertEqual(outcome.status, GenerationStatus.NEEDS_RETRIEVAL)
        self.assertIsNone(outcome.text)
        self.assertFalse(outcome.emittable)

    def test_semantic_critic_can_force_rewrite(self):
        generator = SequenceGenerator(
            [GenerationCandidate("first", DraftContract()), GenerationCandidate("second", DraftContract())]
        )
        critic = OneRewriteCritic()
        outcome = GenerationOrchestrator(
            generator,
            DeterministicValidator(graph(), KnowledgeMatrix()),
            critic=critic,
        ).run(context(), "continue")
        self.assertEqual(outcome.status, GenerationStatus.EMIT)
        self.assertEqual(outcome.text, "second")
        self.assertEqual(len(outcome.receipt.attempts), 2)
        self.assertIn("VOICE_CARICATURE", generator.requests[1].feedback[0])

    def test_repeated_hard_failures_end_blocked(self):
        generator = SequenceGenerator(
            [
                GenerationCandidate(
                    "invented consent",
                    DraftContract(
                        player_actions=(
                            PlayerAgencyAction("PHILL", PlayerActionKind.CONSENT),
                        )
                    ),
                )
            ]
        )
        outcome = GenerationOrchestrator(
            generator,
            DeterministicValidator(graph(), KnowledgeMatrix()),
            max_attempts=2,
        ).run(context(), "continue")
        self.assertEqual(outcome.status, GenerationStatus.BLOCKED)
        self.assertIsNone(outcome.text)
        self.assertEqual(len(outcome.receipt.attempts), 2)

    def test_receipt_contains_hash_not_candidate_text(self):
        generator = SequenceGenerator([GenerationCandidate("secret draft text", DraftContract())])
        outcome = GenerationOrchestrator(
            generator, DeterministicValidator(graph(), KnowledgeMatrix())
        ).run(context(), "continue")
        payload = outcome.receipt.as_dict()
        self.assertNotIn("text", payload["attempts"][0])
        self.assertEqual(len(payload["attempts"][0]["candidate_sha256"]), 64)


if __name__ == "__main__":
    unittest.main()
