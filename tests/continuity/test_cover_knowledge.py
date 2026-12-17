from __future__ import annotations

from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))

from pathweave_runtime.characters import CharacterBundle, SourceExcerpt
from pathweave_runtime.context import SceneContext
from pathweave_runtime.knowledge import KnowledgeCompiler, KnowledgeState
from pathweave_runtime.knowledge_retrieval import KnowledgeEvidenceResolver


def cover_source(path: str, text: str) -> SourceExcerpt:
    return SourceExcerpt(
        path=path,
        grounding_sha="a" * 40,
        authority="active_cover_record",
        text=text,
    )


def bundle(entity_id: str, name: str, text: str) -> CharacterBundle:
    return CharacterBundle(
        entity_id=entity_id,
        canonical_name=name,
        global_aliases=(),
        active_aliases=(),
        source_excerpts=(cover_source(f"{entity_id}.md", text),),
        anti_drift=(),
        pending_overrides=(),
    )


class ActiveCoverKnowledgeTests(unittest.TestCase):
    def test_restricted_canonical_name_now_knows_is_explicit_known(self):
        phill = bundle(
            "PHILL",
            "Phill",
            "## Current status\n- Restricted Phill now knows Vi is Umbra and Charlie is Jake Thayne.",
        )
        matrix = KnowledgeCompiler().compile((phill,))
        self.assertEqual(len(matrix.assertions), 1)
        assertion = matrix.assertions[0]
        self.assertEqual(assertion.entity_id, "PHILL")
        self.assertEqual(assertion.state, KnowledgeState.KNOWN)
        self.assertIn("Vi is Umbra", assertion.statement)
        self.assertEqual(assertion.source_path, "PHILL.md")

        context = SceneContext(
            grounding_sha="a" * 40,
            canon_id="ASCENDANT",
            canon_path="canons/ASCENDANT",
            location="Academy",
            participants_raw="Phill",
            participant_entity_ids=("PHILL",),
            active_scopes=("academy",),
            character_bundles=(phill,),
            knowledge=matrix,
        )
        packet = KnowledgeEvidenceResolver().resolve(
            context,
            entity_id="PHILL",
            fact_id="KF-SYNTHETIC",
            query="Vi is Umbra",
        )
        self.assertTrue(packet.deterministically_resolved)
        self.assertEqual(packet.state, KnowledgeState.KNOWN)

    def test_the_wearer_is_safe_subject_inside_dedicated_cover_record(self):
        phill = bundle(
            "PHILL",
            "Phill",
            "## Current status\n- The wearer does not know the sealed combat sequence.",
        )
        matrix = KnowledgeCompiler().compile((phill,))
        self.assertEqual(len(matrix.assertions), 1)
        self.assertEqual(matrix.assertions[0].state, KnowledgeState.UNKNOWN)
        self.assertIn("sealed combat sequence", matrix.assertions[0].statement)

    def test_cross_character_statement_in_cover_file_is_not_misattributed_to_wearer(self):
        umbra = bundle(
            "UMBRA",
            "Umbra",
            "## Current status\n- Restricted Phill now knows Vi is Umbra.",
        )
        matrix = KnowledgeCompiler().compile((umbra,))
        self.assertEqual(matrix.assertions, ())

    def test_pronoun_only_knowledge_statement_is_not_promoted(self):
        phill = bundle(
            "PHILL",
            "Phill",
            "## Current status\n- He now knows Vi is Umbra.",
        )
        matrix = KnowledgeCompiler().compile((phill,))
        self.assertEqual(matrix.assertions, ())


if __name__ == "__main__":
    unittest.main()
