"""Conservative targeted retrieval for unresolved per-character knowledge."""
from __future__ import annotations

from dataclasses import dataclass
import re

from .context import SceneContext
from .evidence import EvidencePacket, ExactEvidenceResolver
from .knowledge import KnowledgeAssertion, KnowledgeState
from .retrieval import RetrievalResult, RetrievalRouter


_STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from", "has",
    "have", "in", "is", "it", "of", "on", "or", "that", "the", "to", "was",
    "what", "when", "where", "who", "with",
}


def _tokens(value: str) -> set[str]:
    return {
        token
        for token in re.findall(r"[a-z0-9]+", value.casefold())
        if len(token) > 1 and token not in _STOPWORDS
    }


def _score(query: str, text: str) -> int:
    query_folded = query.casefold().strip()
    text_folded = text.casefold()
    phrase = 8 if query_folded and query_folded in text_folded else 0
    return phrase + len(_tokens(query) & _tokens(text))


def _minimum_score(query: str) -> int:
    count = len(_tokens(query))
    if count <= 1:
        return 1
    return min(3, count)


def _clip(text: str, limit: int = 2400) -> str:
    text = text.strip()
    if len(text) <= limit:
        return text
    return text[: limit - 28].rstrip() + "\n[...runtime clipped...]"


@dataclass(frozen=True)
class KnowledgeSourceExcerpt:
    source_path: str
    authority: str
    text: str
    score: int

    def as_dict(self) -> dict[str, object]:
        return {
            "source_path": self.source_path,
            "authority": self.authority,
            "text": self.text,
            "score": self.score,
        }


@dataclass(frozen=True)
class KnowledgeEvidencePacket:
    entity_id: str
    fact_id: str
    query: str
    state: KnowledgeState
    grounding_sha: str
    matched_assertion: KnowledgeAssertion | None
    supporting_excerpts: tuple[KnowledgeSourceExcerpt, ...]
    retrieval: RetrievalResult | None = None
    exact_evidence: EvidencePacket | None = None

    @property
    def deterministically_resolved(self) -> bool:
        return (
            self.state != KnowledgeState.UNRESOLVED
            and self.matched_assertion is not None
        )

    def as_dict(self) -> dict[str, object]:
        return {
            "entity_id": self.entity_id,
            "fact_id": self.fact_id,
            "query": self.query,
            "state": self.state.value,
            "grounding_sha": self.grounding_sha,
            "deterministically_resolved": self.deterministically_resolved,
            "matched_assertion": (
                self.matched_assertion.as_dict() if self.matched_assertion else None
            ),
            "supporting_excerpts": [item.as_dict() for item in self.supporting_excerpts],
            "retrieval": self.retrieval.as_dict() if self.retrieval else None,
            "exact_evidence": self.exact_evidence.as_dict() if self.exact_evidence else None,
            "rule": (
                "Only an effective explicit KnowledgeAssertion may deterministically resolve state; "
                "other retrieved material is evidence for source-aware review, not an automatic knowledge grant."
            ),
        }


class KnowledgeEvidenceResolver:
    """Find effective explicit knowledge assertions first; attach broader evidence second."""

    def __init__(
        self,
        *,
        retrieval: RetrievalRouter | None = None,
        exact_evidence: ExactEvidenceResolver | None = None,
    ):
        self.retrieval = retrieval
        self.exact_evidence = exact_evidence

    @staticmethod
    def _effective_assertions(
        context: SceneContext, entity_id: str
    ) -> tuple[KnowledgeAssertion, ...]:
        grouped: dict[str, list[KnowledgeAssertion]] = {}
        for assertion in context.knowledge.assertions:
            if assertion.entity_id == entity_id:
                grouped.setdefault(assertion.fact_id, []).append(assertion)

        effective: list[KnowledgeAssertion] = []
        for fact_id, assertions in grouped.items():
            state = context.knowledge.state(entity_id, fact_id)
            precedence = context.knowledge.precedence(entity_id, fact_id)
            if state == KnowledgeState.UNRESOLVED or precedence is None:
                continue
            candidates = [
                assertion
                for assertion in assertions
                if assertion.precedence == precedence and assertion.state == state
            ]
            if not candidates:
                continue
            # Multiple same-state assertions at the winning authority level are
            # equivalent for resolution; keep the newest appended provenance item.
            effective.append(candidates[-1])
        return tuple(effective)

    @classmethod
    def _assertion_match(
        cls, context: SceneContext, entity_id: str, fact_id: str, query: str
    ) -> KnowledgeAssertion | None:
        effective = cls._effective_assertions(context, entity_id)
        direct = [
            assertion for assertion in effective if assertion.fact_id == fact_id
        ]
        if len(direct) == 1:
            return direct[0]

        candidates: list[tuple[int, KnowledgeAssertion]] = []
        minimum = _minimum_score(query)
        for assertion in effective:
            score = _score(query, assertion.statement)
            if score >= minimum:
                candidates.append((score, assertion))
        if not candidates:
            return None
        candidates.sort(
            key=lambda item: (item[0], item[1].precedence), reverse=True
        )
        top_score = candidates[0][0]
        top_precedence = candidates[0][1].precedence
        top = [
            assertion
            for score, assertion in candidates
            if score == top_score and assertion.precedence == top_precedence
        ]
        if len(top) != 1:
            return None
        return top[0]

    @staticmethod
    def _supporting_excerpts(
        context: SceneContext, entity_id: str, query: str, *, limit: int = 6
    ) -> tuple[KnowledgeSourceExcerpt, ...]:
        minimum = _minimum_score(query)
        items: list[KnowledgeSourceExcerpt] = []
        canonical_name: str | None = None

        for bundle in context.character_bundles:
            if bundle.entity_id != entity_id:
                continue
            canonical_name = bundle.canonical_name
            for source in bundle.source_excerpts:
                score = _score(query, source.text)
                if score >= minimum:
                    items.append(
                        KnowledgeSourceExcerpt(
                            source_path=source.path,
                            authority=source.authority,
                            text=_clip(source.text),
                            score=score,
                        )
                    )
            for entry in bundle.pending_overrides:
                score = _score(query, entry.body)
                if score >= minimum:
                    items.append(
                        KnowledgeSourceExcerpt(
                            source_path=entry.source or "live-ledger",
                            authority="pending_story_override",
                            text=_clip(entry.body),
                            score=score,
                        )
                    )

        for relationship in context.relationships:
            if entity_id not in {relationship.left_id, relationship.right_id}:
                continue
            for excerpt in relationship.excerpts:
                score = _score(query, excerpt)
                if score >= minimum:
                    items.append(
                        KnowledgeSourceExcerpt(
                            source_path=relationship.source_path,
                            authority="relationship_map",
                            text=_clip(excerpt),
                            score=score,
                        )
                    )
            for entry in relationship.pending_overrides:
                score = _score(query, entry.body)
                if score >= minimum:
                    items.append(
                        KnowledgeSourceExcerpt(
                            source_path=entry.source or "live-ledger",
                            authority="pending_relationship_override",
                            text=_clip(entry.body),
                            score=score,
                        )
                    )

        if canonical_name:
            label_pattern = re.compile(
                rf"(?<![\w]){re.escape(canonical_name)}(?![\w])",
                re.IGNORECASE,
            )
            for entry in context.pending_story_overrides:
                if not label_pattern.search(entry.body):
                    continue
                score = _score(query, entry.body)
                if score >= minimum:
                    items.append(
                        KnowledgeSourceExcerpt(
                            source_path=entry.source or "live-ledger",
                            authority="pending_story_override",
                            text=_clip(entry.body),
                            score=score,
                        )
                    )

        for source in context.global_authority_excerpts:
            score = _score(query, source.text)
            if score >= minimum:
                items.append(
                    KnowledgeSourceExcerpt(
                        source_path=source.path,
                        authority=source.authority,
                        text=_clip(source.text),
                        score=score,
                    )
                )

        items.sort(key=lambda item: item.score, reverse=True)
        unique: list[KnowledgeSourceExcerpt] = []
        seen: set[tuple[str, str]] = set()
        for item in items:
            key = (item.source_path, item.text)
            if key in seen:
                continue
            seen.add(key)
            unique.append(item)
            if len(unique) >= limit:
                break
        return tuple(unique)

    def resolve(
        self,
        context: SceneContext,
        *,
        entity_id: str,
        fact_id: str,
        query: str,
    ) -> KnowledgeEvidencePacket:
        query = query.strip()
        assertion = self._assertion_match(context, entity_id, fact_id, query)
        state = assertion.state if assertion is not None else KnowledgeState.UNRESOLVED
        supporting = self._supporting_excerpts(context, entity_id, query)

        routed = self.retrieval.route(query) if self.retrieval is not None else None
        exact = None
        if (
            routed is not None
            and routed.exact_source_required
            and self.exact_evidence is not None
        ):
            exact = self.exact_evidence.resolve(query)

        return KnowledgeEvidencePacket(
            entity_id=entity_id,
            fact_id=fact_id,
            query=query,
            state=state,
            grounding_sha=context.grounding_sha,
            matched_assertion=assertion,
            supporting_excerpts=supporting,
            retrieval=routed,
            exact_evidence=exact,
        )
