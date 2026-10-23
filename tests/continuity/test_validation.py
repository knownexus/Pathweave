from __future__ import annotations

from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))

from pathweave_runtime.entities import EntityRecord, IdentityGraph
from pathweave_runtime.knowledge import KnowledgeAssertion, KnowledgeMatrix, KnowledgeState
from pathweave_runtime.retrieval import ProvenanceRoute, RetrievalResult
from pathweave_runtime.validation import (
    CallbackUse,
    DeterministicValidator,
    DraftContract,
    IdentityAssertion,
    KnowledgeUse,
    PlayerActionKind,
    PlayerAgencyAction,
    ValidationDisposition,
)


class FakeRouter:
    def __init__(self, result: RetrievalResult):
        self.result = result

    def route(self, query: str) -> RetrievalResult:
        return self.result


def graph() -> IdentityGraph:
    result = IdentityGraph()
    result.add_entity(EntityRecord("PHILL", "Phill"))
    result.add_entity(EntityRecord("JAKE_THAYNE", "Jake Thayne"))
    result.add_alias("Jake", "PHILL", scope="academy")
    result.add_alias("Charlie", "JAKE_THAYNE", scope="academy")
    return result


def matrix() -> KnowledgeMatrix:
    return KnowledgeMatrix(
        (
            KnowledgeAssertion(
                fact_id="KF-KNOWN",
                entity_id="PHILL",
                state=KnowledgeState.KNOWN,
                statement="known fact",
                source_path="fixture",
                grounding_sha="a" * 40,
            ),
            KnowledgeAssertion(
                fact_id="KF-HIDDEN",
                entity_id="JAKE_THAYNE",
                state=KnowledgeState.UNKNOWN,
                statement="hidden fact",
                source_path="fixture",
                grounding_sha="a" * 40,
            ),
        )
    )


def sensitive_result() -> RetrievalResult:
    return RetrievalResult(
        query="private callback",
        provenance_routes=(
            ProvenanceRoute(
                topic="private callback",
                present_authority="relationship map",
                callback_refs=("017",),
                exact_source_route="TX fixture",
                caution="private media",
                source_path="fixture",
                grounding_sha="a" * 40,
                exact_source_required=True,
            ),
        ),
        callback_chunks=(),
        knowledge_guards=(),
    )


class ValidationTests(unittest.TestCase):
    def test_identity_mismatch_blocks(self):
        report = DeterministicValidator(graph(), matrix()).validate(
            DraftContract(
                identity_assertions=(
                    IdentityAssertion("Charlie", "PHILL", scope="academy"),
                )
            )
        )
        self.assertEqual(report.disposition, ValidationDisposition.BLOCK)
        self.assertEqual(report.issues[0].code, "IDENTITY_MISMATCH")
        self.assertFalse(report.emittable)

    def test_explicit_unknown_knowledge_blocks(self):
        report = DeterministicValidator(graph(), matrix()).validate(
            DraftContract(
                knowledge_uses=(KnowledgeUse("JAKE_THAYNE", "KF-HIDDEN"),)
            )
        )
        self.assertEqual(report.disposition, ValidationDisposition.BLOCK)
        self.assertEqual(report.issues[0].code, "KNOWLEDGE_LEAK")

    def test_unresolved_knowledge_demands_retrieval(self):
        report = DeterministicValidator(graph(), matrix()).validate(
            DraftContract(
                knowledge_uses=(
                    KnowledgeUse(
                        "PHILL", "KF-NOT-RESOLVED", query="Phill knows the old code"
                    ),
                )
            )
        )
        self.assertEqual(report.disposition, ValidationDisposition.RETRIEVE)
        self.assertTrue(report.requires_retrieval)
        self.assertEqual(report.issues[0].code, "KNOWLEDGE_UNRESOLVED")
        self.assertIn("old code", report.issues[0].message)

    def test_runtime_resolved_known_state_can_satisfy_unresolved_fact(self):
        report = DeterministicValidator(graph(), matrix()).validate(
            DraftContract(
                knowledge_uses=(
                    KnowledgeUse("PHILL", "KF-RUNTIME", query="runtime-resolved fact"),
                )
            ),
            resolved_knowledge_states={
                ("PHILL", "KF-RUNTIME"): KnowledgeState.KNOWN,
            },
        )
        self.assertEqual(report.disposition, ValidationDisposition.PASS)

    def test_runtime_resolved_unknown_state_blocks(self):
        report = DeterministicValidator(graph(), matrix()).validate(
            DraftContract(
                knowledge_uses=(
                    KnowledgeUse("PHILL", "KF-RUNTIME", query="private fact"),
                )
            ),
            resolved_knowledge_states={
                ("PHILL", "KF-RUNTIME"): KnowledgeState.UNKNOWN,
            },
        )
        self.assertEqual(report.disposition, ValidationDisposition.BLOCK)
        self.assertEqual(report.issues[0].code, "KNOWLEDGE_LEAK")

    def test_sensitive_callback_requires_exact_source(self):
        validator = DeterministicValidator(
            graph(), matrix(), retrieval=FakeRouter(sensitive_result())
        )
        report = validator.validate(
            DraftContract(callback_uses=(CallbackUse("private callback"),))
        )
        self.assertEqual(report.disposition, ValidationDisposition.RETRIEVE)
        self.assertEqual(report.issues[0].code, "EXACT_SOURCE_REQUIRED")

    def test_candidate_cannot_self_certify_exact_source(self):
        validator = DeterministicValidator(
            graph(), matrix(), retrieval=FakeRouter(sensitive_result())
        )
        report = validator.validate(
            DraftContract(
                callback_uses=(
                    CallbackUse("private callback", exact_source_verified=True),
                )
            )
        )
        self.assertEqual(report.disposition, ValidationDisposition.RETRIEVE)
        self.assertEqual(report.issues[0].code, "EXACT_SOURCE_REQUIRED")

    def test_generated_player_consent_blocks(self):
        report = DeterministicValidator(graph(), matrix()).validate(
            DraftContract(
                player_actions=(
                    PlayerAgencyAction("PHILL", PlayerActionKind.CONSENT),
                )
            )
        )
        self.assertEqual(report.disposition, ValidationDisposition.BLOCK)
        self.assertEqual(report.issues[0].code, "PLAYER_AGENCY_VIOLATION")

    def test_low_stakes_or_user_supplied_player_action_passes(self):
        report = DeterministicValidator(graph(), matrix()).validate(
            DraftContract(
                player_actions=(
                    PlayerAgencyAction("PHILL", PlayerActionKind.LOW_STAKES_DIALOGUE),
                    PlayerAgencyAction(
                        "PHILL", PlayerActionKind.COMMITMENT, user_supplied=True
                    ),
                )
            )
        )
        self.assertEqual(report.disposition, ValidationDisposition.PASS)

    def test_runtime_registered_verified_contract_passes(self):
        validator = DeterministicValidator(
            graph(), matrix(), retrieval=FakeRouter(sensitive_result())
        )
        report = validator.validate(
            DraftContract(
                identity_assertions=(
                    IdentityAssertion("Charlie", "JAKE_THAYNE", scope="academy"),
                ),
                knowledge_uses=(KnowledgeUse("PHILL", "KF-KNOWN"),),
                callback_uses=(CallbackUse("private callback"),),
            ),
            verified_callback_queries={"private callback"},
        )
        self.assertEqual(report.disposition, ValidationDisposition.PASS)
        self.assertTrue(report.emittable)
        self.assertEqual(report.issues, ())


if __name__ == "__main__":
    unittest.main()
