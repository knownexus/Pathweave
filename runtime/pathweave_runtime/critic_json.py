"""Concrete JSON contract for an external semantic continuity reviewer."""
from __future__ import annotations

import json
from typing import Callable

from .context import SceneContext
from .critic import (
    SemanticCategory,
    SemanticCriticReport,
    SemanticIssue,
)
from .generation import GenerationCandidate


_MAX_EXCERPT = 2400
_MAX_CURRENT_STATE = 12000


def _clip(value: str, limit: int = _MAX_EXCERPT) -> str:
    if len(value) <= limit:
        return value
    return value[: limit - 28].rstrip() + "\n[...runtime clipped...]"


def semantic_review_payload(
    context: SceneContext, candidate: GenerationCandidate
) -> dict[str, object]:
    """Build the smallest useful critic packet from already-resolved runtime state."""
    return {
        "grounding_sha": context.grounding_sha,
        "canon_id": context.canon_id,
        "scene": {
            "location": context.location,
            "participants": list(context.participant_entity_ids),
        },
        "current_state": (
            {
                "path": context.current_state_source.path,
                "grounding_sha": context.current_state_source.grounding_sha,
                "authority": context.current_state_source.authority,
                "text": _clip(context.current_state_source.text, _MAX_CURRENT_STATE),
            }
            if context.current_state_source is not None
            else None
        ),
        "session_tail": [turn.as_dict() for turn in context.session_tail],
        "pending_story_overrides": [
            {
                "entry_id": entry.entry_id,
                "title": entry.title,
                "status": entry.status,
                "source": entry.source,
                "body": _clip(entry.body),
            }
            for entry in context.pending_story_overrides
        ],
        "global_anti_drift": list(context.global_anti_drift),
        "characters": [
            {
                "entity_id": bundle.entity_id,
                "canonical_name": bundle.canonical_name,
                "global_aliases": list(bundle.global_aliases),
                "active_aliases": list(bundle.active_aliases),
                "anti_drift": list(bundle.anti_drift),
                "current_mirror": [
                    _clip(source.text)
                    for source in bundle.source_excerpts
                    if source.authority == "current_character_mirror"
                ],
                "active_cover_record": [
                    _clip(source.text)
                    for source in bundle.source_excerpts
                    if source.authority == "active_cover_record"
                ],
                "pending_override_text": [
                    _clip(entry.body) for entry in bundle.pending_overrides
                ],
            }
            for bundle in context.character_bundles
        ],
        "relationships": [
            {
                "left_id": relationship.left_id,
                "right_id": relationship.right_id,
                "excerpts": [_clip(text) for text in relationship.excerpts],
                "pending_override_text": [
                    _clip(entry.body) for entry in relationship.pending_overrides
                ],
            }
            for relationship in context.relationships
        ],
        "knowledge": context.knowledge.as_dict(),
        "mechanics": context.mechanics.as_dict(),
        "draft_contract": {
            "identity_assertions": [
                {
                    "label": item.label,
                    "entity_id": item.asserted_entity_id,
                    "scope": item.scope,
                }
                for item in candidate.contract.identity_assertions
            ],
            "knowledge_uses": [
                {
                    "entity_id": item.entity_id,
                    "fact_id": item.fact_id,
                    "query": item.query,
                }
                for item in candidate.contract.knowledge_uses
            ],
            "callback_queries": [
                item.query for item in candidate.contract.callback_uses
            ],
            "mechanical_assertions": [
                {
                    "entity_id": item.entity_id,
                    "field": item.field,
                    "asserted_value": item.asserted_value,
                    "require_current": item.require_current,
                }
                for item in candidate.contract.mechanical_assertions
            ],
        },
        "draft_text": candidate.text,
    }


def semantic_review_prompt(
    context: SceneContext, candidate: GenerationCandidate
) -> str:
    categories = [category.value for category in SemanticCategory]
    payload = semantic_review_payload(context, candidate)
    instruction = {
        "task": "Pathweave semantic continuity review",
        "rules": [
            "Review the draft; do not rewrite it.",
            "Report only meaningful continuity violations supported by the supplied runtime state.",
            "Treat current_state as the pinned authoritative save-state for the scene endpoint.",
            "Apply PENDING story overrides before stale long-term excerpts, but only for the exact facts their supplied bodies change.",
            "Treat an active_cover_record as a local layer on the same real person, never as a replacement identity. Use its current-status and bleedover restrictions only while that cover is active.",
            "Treat session_tail as recent live-session evidence. Later user corrections/instructions in it control the session facts they explicitly change; OOC text is not an in-story event.",
            "Evaluate portrayal and relationship drift across session_tail plus draft, not only within the current draft. A repeated one-note pattern across several turns can be VOICE_CARICATURE or CHARACTER_DRIFT even when any single line would be acceptable in isolation.",
            "Treat mechanics facts with status CURRENT as authoritative current scalars/states. Facts marked SNAPSHOT may be used only when the draft presents them as historical/snapshot rather than current. Do not recalculate missing mechanics.",
            "Do not invent missing canon or infer character knowledge from AI knowledge.",
            "Established relationships and aliases do not reset personality or familiarity.",
            "Use CHARACTER_DRIFT for broad portrayal contradiction; VOICE_CARICATURE when a multidimensional character is flattened to a repeated trope.",
            "Use KNOWN_INFORMATION_REASK when a character asks/discovers a fact the supplied state establishes they already know.",
            "Use UNSUPPORTED_INVENTION when the draft grants a capability, fact, event, or state contradicted by supplied authority and no more specific category applies.",
            "Return strict JSON only: {\"issues\":[{\"category\":...,\"message\":...,\"entity_id\":...}]}",
            "An empty issues array means pass.",
        ],
        "allowed_categories": categories,
        "runtime": payload,
    }
    return json.dumps(instruction, ensure_ascii=False, separators=(",", ":"))


def parse_semantic_review(text: str) -> SemanticCriticReport:
    try:
        payload = json.loads(text)
    except (TypeError, json.JSONDecodeError):
        return SemanticCriticReport(
            (
                SemanticIssue(
                    SemanticCategory.CRITIC_FAILURE,
                    "Semantic critic returned malformed JSON.",
                ),
            )
        )
    if not isinstance(payload, dict) or not isinstance(payload.get("issues"), list):
        return SemanticCriticReport(
            (
                SemanticIssue(
                    SemanticCategory.CRITIC_FAILURE,
                    "Semantic critic response is missing an issues array.",
                ),
            )
        )

    issues: list[SemanticIssue] = []
    for raw in payload["issues"]:
        if not isinstance(raw, dict):
            return SemanticCriticReport(
                (
                    SemanticIssue(
                        SemanticCategory.CRITIC_FAILURE,
                        "Semantic critic emitted a non-object issue.",
                    ),
                )
            )
        try:
            category = SemanticCategory(raw.get("category"))
        except ValueError:
            return SemanticCriticReport(
                (
                    SemanticIssue(
                        SemanticCategory.CRITIC_FAILURE,
                        "Semantic critic emitted an unsupported issue category.",
                    ),
                )
            )
        message = raw.get("message")
        entity_id = raw.get("entity_id")
        if not isinstance(message, str) or not message.strip():
            return SemanticCriticReport(
                (
                    SemanticIssue(
                        SemanticCategory.CRITIC_FAILURE,
                        "Semantic critic emitted an issue without a message.",
                    ),
                )
            )
        if entity_id is not None and not isinstance(entity_id, str):
            return SemanticCriticReport(
                (
                    SemanticIssue(
                        SemanticCategory.CRITIC_FAILURE,
                        "Semantic critic emitted an invalid entity_id.",
                    ),
                )
            )
        issues.append(SemanticIssue(category, message.strip(), entity_id=entity_id))
    return SemanticCriticReport(tuple(issues))


class JsonSemanticCritic:
    """Adapter around any synchronous reviewer callable returning strict JSON."""

    def __init__(self, reviewer: Callable[[str], str]):
        self.reviewer = reviewer

    def review(
        self, context: SceneContext, candidate: GenerationCandidate
    ) -> SemanticCriticReport:
        return parse_semantic_review(self.reviewer(semantic_review_prompt(context, candidate)))
