from __future__ import annotations

from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))

from pathweave_runtime.characters import CharacterBundle, SourceExcerpt
from pathweave_runtime.context import SceneContext
from pathweave_runtime.evidence import EvidencePacket, EvidenceWindow
from pathweave_runtime.knowledge import (
    KnowledgeAssertion,
    KnowledgeMatrix,
    KnowledgeState,
)
from pathweave_runtime.knowledge_retrieval import KnowledgeEvidenceResolver
from pathweave_runtime.retrieval import ProvenanceRoute, RetrievalResult


SHA = "a" * 40


def assertion(state: KnowledgeState, statement: str, fact_id: str) -> KnowledgeAssertion:
    return KnowledgeAssertion(
        fact_id=fact_id,
        entity_id="UMBRA",
        state=state,
        statement=statement,
        source_path="canons/ASCENDANT/character_sheets/current/Umbra_Character_Sheet.md",
        grounding_sha=SHA,
    )


def scene(*assertions: KnowledgeAssertion) -> SceneContext:
    mirror = SourceExcerpt(
        path="canons/ASCENDANT/character_sheets/current/Umbra_Character_Sheet.md",
        grounding_sha=SHA,
        authority="current_character_mirror",
        text=(
            "## Knowledge boundaries\n"
            "- Knows Phill has multiple partners and broad good communication with them.\n"
            "- Does not know private partner-chat wording unless told.\n"
        ),
    )
    bundle = CharacterBundle(
        entity_id="UMBRA",
        canonical_name="Umbra",
        global_aliases=(),
        active_aliases=("Vi",),
        source_excerpts=(mirror,),
        anti_drift=(),
        pending_overrides=(),
    )
    return SceneContext(
        grounding_sha=SHA,
        canon_id="ASCENDANT",
        canon_path="canons/ASCENDANT",
        location="fixture",
        participants_raw="Phill, Umbra",
        participant_entity_ids=("PHILL", "UMBRA"),
        active_scopes=(),
        character_bundles=(bundle,),
        knowledge=KnowledgeMatrix(tuple(assertions)),
    )


class FakeRouter:
    def route(self, query: str) -> RetrievalResult:
        return RetrievalResult(
            query=query,
            provenance_routes=(
                ProvenanceRoute(
                    topic=query,
                    present_authority="relationship map",
                    callback_refs=("017",),
                    exact_source_route="TX-FIXTURE",
                    caution="private disclosure",
                    source_path="fixture",
                    grounding_sha=SHA,
                    exact_source_required=True,
                ),
            ),
            callback_chunks=(),
            knowledge_guards=(),
        )


class FakeExactEvidence:
    def resolve(self, query: str) -> EvidencePacket:
        routes = FakeRouter().route(query)
        return EvidencePacket(
            query=query,
            grounding_sha=SHA,
            routes=routes,
            windows=(
                EvidenceWindow(
                    package_id="TX-FIXTURE-20261023-001",
                    manifest_path="manifest.yaml",
                    shard_path="shard.md",
                    messages_start="0001",
                    messages_end="0010",
                    shard_sha256="b" * 64,
                    hash_verified=True,
                    score=5,
                    excerpt="Exact transcript material involving Umbra and Phill.",
                ),
            ),
            exact_source_verified=True,
        )


class KnowledgeEvidenceTests(unittest.TestCase):
    def test_semantic_query_can_match_existing_explicit_known_assertion(self):
        known = assertion(
            KnowledgeState.KNOWN,
            "Phill has multiple partners and broad good communication with them",
            "KF-KNOWN",
        )
        packet = KnowledgeEvidenceResolver().resolve(
            scene(known),
            entity_id="UMBRA",
            fact_id="KF-REQUEST",
            query="Phill has multiple partners",
        )
        self.assertEqual(packet.state, KnowledgeState.KNOWN)
        self.assertTrue(packet.deterministically_resolved)
        self.assertEqual(packet.matched_assertion.fact_id, "KF-KNOWN")
        self.assertTrue(packet.supporting_excerpts)

    def test_direct_explicit_unknown_assertion_resolves_unknown(self):
        hidden = assertion(
            KnowledgeState.UNKNOWN,
            "private partner-chat wording unless told",
            "KF-HIDDEN",
        )
        packet = KnowledgeEvidenceResolver().resolve(
            scene(hidden),
            entity_id="UMBRA",
            fact_id="KF-HIDDEN",
            query="private partner chat wording",
        )
        self.assertEqual(packet.state, KnowledgeState.UNKNOWN)
        self.assertTrue(packet.deterministically_resolved)

    def test_unrelated_query_stays_unresolved(self):
        known = assertion(
            KnowledgeState.KNOWN,
            "Phill has multiple partners",
            "KF-KNOWN",
        )
        packet = KnowledgeEvidenceResolver().resolve(
            scene(known),
            entity_id="UMBRA",
            fact_id="KF-OTHER",
            query="Phill's favourite pre-System school teacher",
        )
        self.assertEqual(packet.state, KnowledgeState.UNRESOLVED)
        self.assertFalse(packet.deterministically_resolved)

    def test_verified_exact_transcript_does_not_auto_grant_character_knowledge(self):
        packet = KnowledgeEvidenceResolver(
            retrieval=FakeRouter(), exact_evidence=FakeExactEvidence()
        ).resolve(
            scene(),
            entity_id="UMBRA",
            fact_id="KF-PRIVATE",
            query="private disclosure",
        )
        self.assertEqual(packet.state, KnowledgeState.UNRESOLVED)
        self.assertFalse(packet.deterministically_resolved)
        self.assertIsNotNone(packet.exact_evidence)
        self.assertTrue(packet.exact_evidence.exact_source_verified)


if __name__ == "__main__":
    unittest.main()
