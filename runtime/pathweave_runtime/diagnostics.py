"""Measure scene-packet size and source composition without changing selection."""
from __future__ import annotations

from dataclasses import dataclass
import json

from .context import SceneContext


@dataclass(frozen=True)
class ContextContribution:
    family: str
    label: str
    chars: int
    path: str | None = None

    def as_dict(self) -> dict[str, object]:
        return {
            "family": self.family,
            "label": self.label,
            "chars": self.chars,
            "path": self.path,
        }


@dataclass(frozen=True)
class ContextDiagnostics:
    grounding_sha: str
    canon_id: str
    serialized_context_chars: int
    serialized_generation_context_chars: int
    participant_count: int
    session_turn_count: int
    character_bundle_count: int
    relationship_bundle_count: int
    pending_story_override_count: int
    knowledge_assertion_count: int
    mechanics_fact_count: int
    family_chars: tuple[tuple[str, int], ...]
    contributions: tuple[ContextContribution, ...]

    @property
    def largest_contributions(self) -> tuple[ContextContribution, ...]:
        return tuple(
            sorted(
                self.contributions,
                key=lambda item: (-item.chars, item.family, item.label),
            )
        )

    @property
    def generation_context_saved_chars(self) -> int:
        return self.serialized_context_chars - self.serialized_generation_context_chars

    def as_dict(self, *, largest_limit: int = 20) -> dict[str, object]:
        largest = self.largest_contributions
        if largest_limit >= 0:
            largest = largest[:largest_limit]
        return {
            "grounding_sha": self.grounding_sha,
            "canon_id": self.canon_id,
            "serialized_context_chars": self.serialized_context_chars,
            "serialized_generation_context_chars": self.serialized_generation_context_chars,
            "generation_context_saved_chars": self.generation_context_saved_chars,
            "counts": {
                "participants": self.participant_count,
                "session_turns": self.session_turn_count,
                "character_bundles": self.character_bundle_count,
                "relationship_bundles": self.relationship_bundle_count,
                "pending_story_overrides": self.pending_story_override_count,
                "knowledge_assertions": self.knowledge_assertion_count,
                "mechanics_facts": self.mechanics_fact_count,
            },
            "family_chars": dict(self.family_chars),
            "largest_contributions": [item.as_dict() for item in largest],
        }


def _text_chars(value: str | None) -> int:
    return len(value) if value else 0


def diagnose_context(context: SceneContext) -> ContextDiagnostics:
    """Return serialized sizes plus text-bearing source composition.

    `serialized_context_chars` is the compact JSON size of the full canonical/debug
    `SceneContext.as_dict()`. `serialized_generation_context_chars` is the compact
    JSON size actually sent inside generation/annotation prompts, where verbatim
    anti-drift highlight arrays are omitted because those lines already exist in
    the source excerpts. Family/source sizes remain lossless diagnostics of the
    full compiled context and intentionally are not tokenizer-specific tokens.
    """
    contributions: list[ContextContribution] = []

    def add(family: str, label: str, text: str | None, path: str | None = None) -> None:
        chars = _text_chars(text)
        if chars:
            contributions.append(
                ContextContribution(family=family, label=label, chars=chars, path=path)
            )

    if context.current_state_source is not None:
        add(
            "current_state",
            "00_CURRENT_STATE",
            context.current_state_source.text,
            context.current_state_source.path,
        )

    for source in context.runtime_rules.sources:
        add("runtime_rules", source.authority, source.text, source.path)

    for index, turn in enumerate(context.session_tail, start=1):
        add("session_tail", f"{index:03d}:{turn.role}", turn.text)

    for source in context.global_authority_excerpts:
        add("global_authority", source.authority, source.text, source.path)

    for index, line in enumerate(context.global_anti_drift, start=1):
        add("global_anti_drift", f"global:{index:03d}", line)

    for entry in context.pending_story_overrides:
        add("pending_story_overrides", entry.entry_id, entry.body, entry.source)

    for bundle in context.character_bundles:
        for index, source in enumerate(bundle.source_excerpts, start=1):
            add(
                "character_sources",
                f"{bundle.entity_id}:{source.authority}:{index:02d}",
                source.text,
                source.path,
            )
        for index, line in enumerate(bundle.anti_drift, start=1):
            add(
                "character_anti_drift",
                f"{bundle.entity_id}:{index:03d}",
                line,
            )
        for entry in bundle.pending_overrides:
            add(
                "character_pending_overrides",
                f"{bundle.entity_id}:{entry.entry_id}",
                entry.body,
                entry.source,
            )

    for relationship in context.relationships:
        pair = f"{relationship.left_id}<->{relationship.right_id}"
        for index, excerpt in enumerate(relationship.excerpts, start=1):
            add(
                "relationship_excerpts",
                f"{pair}:{index:02d}",
                excerpt,
                relationship.source_path,
            )
        for entry in relationship.pending_overrides:
            add(
                "relationship_pending_overrides",
                f"{pair}:{entry.entry_id}",
                entry.body,
                entry.source,
            )

    for assertion in context.knowledge.assertions:
        add(
            "knowledge_statements",
            f"{assertion.entity_id}:{assertion.fact_id}:{assertion.state.value}",
            assertion.statement,
            assertion.source_path,
        )

    for fact in context.mechanics.facts:
        text = f"{fact.field}: {fact.value}"
        if fact.note:
            text += f"\n{fact.note}"
        add(
            "mechanics_facts",
            f"{fact.entity_id}:{fact.field}",
            text,
            fact.source_path,
        )

    family_totals: dict[str, int] = {}
    for item in contributions:
        family_totals[item.family] = family_totals.get(item.family, 0) + item.chars

    compact = json.dumps(
        context.as_dict(), ensure_ascii=False, separators=(",", ":")
    )
    generation_compact = json.dumps(
        context.as_dict(include_anti_drift=False),
        ensure_ascii=False,
        separators=(",", ":"),
    )
    return ContextDiagnostics(
        grounding_sha=context.grounding_sha,
        canon_id=context.canon_id,
        serialized_context_chars=len(compact),
        serialized_generation_context_chars=len(generation_compact),
        participant_count=len(context.participant_entity_ids),
        session_turn_count=len(context.session_tail),
        character_bundle_count=len(context.character_bundles),
        relationship_bundle_count=len(context.relationships),
        pending_story_override_count=len(context.pending_story_overrides),
        knowledge_assertion_count=len(context.knowledge.assertions),
        mechanics_fact_count=len(context.mechanics.facts),
        family_chars=tuple(sorted(family_totals.items())),
        contributions=tuple(contributions),
    )
