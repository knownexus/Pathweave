from __future__ import annotations

from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))

from pathweave_runtime.context import SceneContext
from pathweave_runtime.entities import EntityRecord, IdentityGraph
from pathweave_runtime.generation import (
    GenerationCandidate,
    GenerationOrchestrator,
    GenerationStatus,
)
from pathweave_runtime.knowledge import (
    KnowledgeAssertion,
    KnowledgeMatrix,
    KnowledgeState,
)
from pathweave_runtime.knowledge_retrieval import KnowledgeEvidencePacket
from pathweave_runtime.validation import (
    DeterministicValidator,
    DraftContract,
    IdentityAssertion,
    KnowledgeUse,
)


SHA = "f" * 40


def context() -> SceneContext:
    return SceneContext(
        grounding_sha=SHA,
        canon_id="ASCENDANT",
        canon_path="canons/ASCENDANT",
        location="private fixture with SECRET_CONTEXT_SENTINEL",
        participants_raw="Phill, Umbra, Charlie",
        participant_entity_ids=("PHILL", "UMBRA", "JAKE_THAYNE"),
        active_scopes=("academy",),
    )


def graph() -> IdentityGraph:
    result = IdentityGraph()
    result.add_entity(EntityRecord("PHILL", "Phill"))
    result.add_entity(EntityRecord("UMBRA", "Umbra"))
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


class KnownResolver:
    def resolve(self, scene_context, *, entity_id, fact_id, query):
        matched = KnowledgeAssertion(
            fact_id="KF-SOURCE",
            entity_id=entity_id,
            state=KnowledgeState.KNOWN,
            statement=query,
            source_path="fixture-current-mirror.md",
            grounding_sha=scene_context.grounding_sha,
            precedence=30,
        )
        return KnowledgeEvidencePacket(
            entity_id=entity_id,
            fact_id=fact_id,
            query=query,
            state=KnowledgeState.KNOWN,
            grounding_sha=scene_context.grounding_sha,
            matched_assertion=matched,
            supporting_excerpts=(),
        )


class ReceiptContextFingerprintTests(unittest.TestCase):
    def test_retry_without_context_change_reuses_context_fingerprint(self):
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
            generator,
            DeterministicValidator(graph(), KnowledgeMatrix()),
        ).run(context(), "continue")

        self.assertEqual(outcome.status, GenerationStatus.EMIT)
        self.assertEqual(len(outcome.receipt.attempts), 2)
        first, second = outcome.receipt.attempts
        self.assertEqual(len(first.context_sha256), 64)
        self.assertEqual(first.context_sha256, second.context_sha256)

    def test_resolved_knowledge_changes_next_attempt_context_fingerprint(self):
        use = KnowledgeUse(
            "UMBRA",
            "KQ-FOX",
            query="Phill's established fox association",
        )
        generator = SequenceGenerator(
            [
                GenerationCandidate("re-ask", DraftContract(knowledge_uses=(use,))),
                GenerationCandidate(
                    "familiar response",
                    DraftContract(knowledge_uses=(use,)),
                ),
            ]
        )
        outcome = GenerationOrchestrator(
            generator,
            DeterministicValidator(graph(), KnowledgeMatrix()),
            knowledge_resolver=KnownResolver(),
        ).run(context(), "continue")

        self.assertEqual(outcome.status, GenerationStatus.EMIT)
        first, second = outcome.receipt.attempts
        self.assertNotEqual(first.context_sha256, second.context_sha256)
        self.assertEqual(
            generator.requests[1].context.knowledge.state("UMBRA", "KQ-FOX"),
            KnowledgeState.KNOWN,
        )

    def test_receipt_exposes_hash_not_context_prose(self):
        outcome = GenerationOrchestrator(
            SequenceGenerator([GenerationCandidate("safe", DraftContract())]),
            DeterministicValidator(graph(), KnowledgeMatrix()),
        ).run(context(), "continue")
        payload = outcome.receipt.as_dict()
        attempt = payload["attempts"][0]
        self.assertEqual(len(attempt["context_sha256"]), 64)
        self.assertNotIn("context", attempt)
        self.assertNotIn("SECRET_CONTEXT_SENTINEL", str(payload))


if __name__ == "__main__":
    unittest.main()
