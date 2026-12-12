"""Fail-closed structural validation for compiled Pathweave scene context.

This layer validates runtime invariants, not story truth. It exists to ensure the
model never receives a context packet assembled from mixed Git snapshots, broken
participant routing, or internally inconsistent provenance.
"""
from __future__ import annotations

from dataclasses import dataclass

from .context import SceneContext
from .entities import IdentityGraph
from .ledger import LedgerEntry


@dataclass(frozen=True)
class ContextInvariantIssue:
    code: str
    message: str
    subject: str | None = None

    def as_dict(self) -> dict[str, str | None]:
        return {
            "code": self.code,
            "message": self.message,
            "subject": self.subject,
        }


@dataclass(frozen=True)
class ContextInvariantReport:
    issues: tuple[ContextInvariantIssue, ...] = ()

    @property
    def passed(self) -> bool:
        return not self.issues

    def as_dict(self) -> dict[str, object]:
        return {
            "passed": self.passed,
            "issues": [issue.as_dict() for issue in self.issues],
        }


def validate_scene_context(
    context: SceneContext,
    identity_graph: IdentityGraph,
) -> ContextInvariantReport:
    """Validate deterministic assembly/provenance invariants for one scene packet."""

    issues: list[ContextInvariantIssue] = []
    expected_sha = context.grounding_sha

    def issue(code: str, message: str, subject: str | None = None) -> None:
        issues.append(ContextInvariantIssue(code, message, subject))

    def check_sha(actual: str, subject: str) -> None:
        if not expected_sha or actual != expected_sha:
            issue(
                "MIXED_GROUNDING",
                (
                    f"{subject} is grounded at {actual or '<missing>'}, but the scene "
                    f"packet is grounded at {expected_sha or '<missing>'}."
                ),
                subject,
            )

    if not expected_sha:
        issue(
            "GROUNDING_SHA_MISSING",
            "Scene context has no pinned grounding SHA.",
            "grounding_sha",
        )

    expected_state_path = f"{context.canon_path}/00_CURRENT_STATE.md"
    state = context.current_state_source
    if state is None:
        issue(
            "CURRENT_STATE_MISSING",
            "Scene context is missing the pinned current save-state source.",
            "00_CURRENT_STATE.md",
        )
    else:
        check_sha(state.grounding_sha, state.path)
        if state.authority != "current_state":
            issue(
                "CURRENT_STATE_AUTHORITY_MISMATCH",
                "Current-state source does not carry current_state authority.",
                state.path,
            )
        if state.path != expected_state_path:
            issue(
                "CURRENT_STATE_PATH_MISMATCH",
                (
                    f"Current-state source path is {state.path}; expected "
                    f"{expected_state_path}."
                ),
                state.path,
            )

    if not isinstance(context.location, str) or not context.location.strip():
        issue(
            "SCENE_LOCATION_MISSING",
            "Compiled scene has no resolved **When/where:** value.",
            "scene.location",
        )
    if not isinstance(context.participants_raw, str) or not context.participants_raw.strip():
        issue(
            "PARTICIPANTS_FIELD_MISSING",
            "Compiled scene has no resolved **Who:** value.",
            "scene.participants_raw",
        )

    required_rules = {"project_session_rules", "core_roleplay_rules"}
    if context.canon_id == "ASCENDANT":
        required_rules.add("communication_knowledge_invariants")
    rule_authorities = {source.authority for source in context.runtime_rules.sources}
    if not context.runtime_rules.complete or not required_rules.issubset(rule_authorities):
        issue(
            "RUNTIME_RULES_INCOMPLETE",
            "Mandatory runtime-rule authorities are incomplete for the selected canon.",
            "runtime_rules",
        )
    seen_rule_authorities: set[str] = set()
    for source in context.runtime_rules.sources:
        check_sha(source.grounding_sha, source.path)
        if source.authority in seen_rule_authorities:
            issue(
                "DUPLICATE_RUNTIME_RULE_AUTHORITY",
                f"Runtime-rule authority {source.authority} appears more than once.",
                source.authority,
            )
        seen_rule_authorities.add(source.authority)

    for source in context.global_authority_excerpts:
        check_sha(source.grounding_sha, source.path)

    participant_ids = tuple(context.participant_entity_ids)
    participant_set = set(participant_ids)
    if not participant_set:
        issue(
            "NO_RESOLVED_PARTICIPANTS",
            "Compiled scene contains no resolved participant entities.",
            "participants",
        )
    if len(participant_ids) != len(participant_set):
        issue(
            "DUPLICATE_PARTICIPANT",
            "Scene context contains duplicate participant entity IDs.",
            "participants",
        )
    for entity_id in participant_ids:
        if entity_id not in identity_graph.records:
            issue(
                "UNKNOWN_PARTICIPANT",
                f"Participant {entity_id} is absent from the pinned identity graph.",
                entity_id,
            )

    bundle_ids: list[str] = []
    for bundle in context.character_bundles:
        bundle_ids.append(bundle.entity_id)
        record = identity_graph.records.get(bundle.entity_id)
        if record is not None and record.canonical_name != bundle.canonical_name:
            issue(
                "CHARACTER_NAME_MISMATCH",
                (
                    f"Character bundle {bundle.entity_id} says {bundle.canonical_name!r}; "
                    f"the identity graph says {record.canonical_name!r}."
                ),
                bundle.entity_id,
            )
        has_cover = False
        seen_source_authorities: set[str] = set()
        for source in bundle.source_excerpts:
            check_sha(source.grounding_sha, source.path)
            has_cover = has_cover or source.authority == "active_cover_record"
            if source.authority in seen_source_authorities:
                issue(
                    "DUPLICATE_CHARACTER_SOURCE_AUTHORITY",
                    (
                        f"Character {bundle.entity_id} has more than one "
                        f"{source.authority} source."
                    ),
                    bundle.entity_id,
                )
            seen_source_authorities.add(source.authority)
        if has_cover and not bundle.active_aliases:
            issue(
                "COVER_WITHOUT_ACTIVE_ALIAS",
                "An active-cover source is present but the character has no active alias.",
                bundle.entity_id,
            )

    bundle_set = set(bundle_ids)
    if len(bundle_ids) != len(bundle_set):
        issue(
            "DUPLICATE_CHARACTER_BUNDLE",
            "Scene context contains more than one character bundle for an entity.",
            "character_bundles",
        )
    for entity_id in sorted(participant_set - bundle_set):
        issue(
            "MISSING_CHARACTER_BUNDLE",
            f"Participant {entity_id} has no compiled character bundle.",
            entity_id,
        )
    for entity_id in sorted(bundle_set - participant_set):
        issue(
            "UNEXPECTED_CHARACTER_BUNDLE",
            f"Character bundle {entity_id} is not a current scene participant.",
            entity_id,
        )

    seen_relationships: set[tuple[str, str]] = set()
    for relationship in context.relationships:
        check_sha(relationship.grounding_sha, relationship.source_path)
        if relationship.left_id == relationship.right_id:
            issue(
                "SELF_RELATIONSHIP_BUNDLE",
                "Relationship bundle points both ends at the same entity.",
                relationship.left_id,
            )
        pair = tuple(sorted((relationship.left_id, relationship.right_id)))
        if pair in seen_relationships:
            issue(
                "DUPLICATE_RELATIONSHIP_BUNDLE",
                "Scene context contains a duplicate relationship pair.",
                "<->".join(pair),
            )
        seen_relationships.add(pair)
        for entity_id in pair:
            if entity_id not in participant_set:
                issue(
                    "RELATIONSHIP_OUTSIDE_SCENE",
                    f"Relationship endpoint {entity_id} is not a current participant.",
                    "<->".join(pair),
                )

    for assertion in context.knowledge.assertions:
        check_sha(assertion.grounding_sha, assertion.source_path)
        if assertion.entity_id not in participant_set:
            issue(
                "KNOWLEDGE_OUTSIDE_SCENE",
                (
                    "Knowledge assertion belongs to a non-participant; keep live "
                    "model context scoped to characters who can act/speak in this scene."
                ),
                f"{assertion.entity_id}:{assertion.fact_id}",
            )

    for fact in context.mechanics.facts:
        check_sha(fact.grounding_sha, fact.source_path)
        if fact.entity_id not in participant_set:
            issue(
                "MECHANIC_OUTSIDE_SCENE",
                f"Mechanical fact belongs to non-participant {fact.entity_id}.",
                f"{fact.entity_id}:{fact.field}",
            )

    expected_ledger_source = (
        f"{context.canon_path}/11_LIVE_SESSION_LEDGER.md@{expected_sha}"
    )
    seen_pending: dict[str, tuple[str, str, str, str, str | None]] = {}

    def check_pending(entry: LedgerEntry, location: str) -> None:
        if entry.source != expected_ledger_source:
            issue(
                "PENDING_PROVENANCE_MISMATCH",
                (
                    f"PENDING entry {entry.entry_id} at {location} is sourced from "
                    f"{entry.source or '<missing>'}; expected {expected_ledger_source}."
                ),
                entry.entry_id,
            )
        signature = (
            entry.title,
            entry.status,
            entry.kind,
            entry.body,
            entry.source,
        )
        previous = seen_pending.get(entry.entry_id)
        if previous is None:
            seen_pending[entry.entry_id] = signature
        elif previous != signature:
            issue(
                "PENDING_ENTRY_CONFLICT",
                (
                    f"PENDING entry {entry.entry_id} has inconsistent projections "
                    "inside the compiled scene packet."
                ),
                entry.entry_id,
            )

    for entry in context.pending_story_overrides:
        check_pending(entry, "pending_story_overrides")
    for bundle in context.character_bundles:
        for entry in bundle.pending_overrides:
            check_pending(entry, f"character:{bundle.entity_id}")
    for relationship in context.relationships:
        pair = f"{relationship.left_id}<->{relationship.right_id}"
        for entry in relationship.pending_overrides:
            check_pending(entry, f"relationship:{pair}")

    return ContextInvariantReport(tuple(issues))
