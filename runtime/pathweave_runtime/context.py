"""Compile a compact scene packet from pinned canon state."""
from __future__ import annotations

from dataclasses import dataclass, field
import re

from .canon import CanonAccess
from .characters import CharacterBundle, CharacterBundleCompiler, SourceExcerpt
from .entities import (
    IdentityGraph,
    UnknownIdentity,
    academy_cover_graph,
    apply_projection_invariants,
    character_index_graph,
)
from .knowledge import KnowledgeCompiler, KnowledgeMatrix
from .ledger import LedgerEntry, pending_story_entries
from .mechanics import MechanicsCompiler, MechanicsRegistry
from .relationships import RelationshipBundle, RelationshipCompiler
from .rules import RuntimeRulesBundle, RuntimeRulesCompiler


@dataclass(frozen=True)
class SessionTurn:
    role: str
    text: str

    def __post_init__(self) -> None:
        if self.role not in {"user", "assistant"}:
            raise ValueError("session turn role must be user or assistant")
        if not isinstance(self.text, str) or not self.text.strip():
            raise ValueError("session turn text must be non-empty")

    def as_dict(self) -> dict[str, str]:
        return {"role": self.role, "text": self.text}


@dataclass(frozen=True)
class SceneContext:
    grounding_sha: str
    canon_id: str
    canon_path: str
    location: str | None
    participants_raw: str | None
    participant_entity_ids: tuple[str, ...]
    active_scopes: tuple[str, ...]
    current_state_source: SourceExcerpt | None = None
    session_tail: tuple[SessionTurn, ...] = ()
    runtime_rules: RuntimeRulesBundle = field(default_factory=RuntimeRulesBundle)
    global_authority_excerpts: tuple[SourceExcerpt, ...] = ()
    global_anti_drift: tuple[str, ...] = ()
    pending_story_overrides: tuple[LedgerEntry, ...] = ()
    character_bundles: tuple[CharacterBundle, ...] = ()
    relationships: tuple[RelationshipBundle, ...] = ()
    knowledge: KnowledgeMatrix = field(default_factory=KnowledgeMatrix)
    mechanics: MechanicsRegistry = field(default_factory=MechanicsRegistry)

    def as_dict(self, *, include_anti_drift: bool = True) -> dict[str, object]:
        characters: list[dict[str, object]] = []
        for bundle in self.character_bundles:
            item = bundle.as_dict()
            if not include_anti_drift:
                item.pop("anti_drift", None)
            characters.append(item)

        payload: dict[str, object] = {
            "grounding_sha": self.grounding_sha,
            "canon_id": self.canon_id,
            "canon_path": self.canon_path,
            "scene": {
                "location": self.location,
                "participants_raw": self.participants_raw,
                "participant_entity_ids": list(self.participant_entity_ids),
                "active_scopes": list(self.active_scopes),
            },
            "current_state": (
                self.current_state_source.as_dict()
                if self.current_state_source is not None
                else None
            ),
            "session_tail": [turn.as_dict() for turn in self.session_tail],
            "runtime_rules": self.runtime_rules.as_dict(),
            "global_authority_excerpts": [
                source.as_dict() for source in self.global_authority_excerpts
            ],
            "pending_story_overrides": [
                entry.as_dict() for entry in self.pending_story_overrides
            ],
            "characters": characters,
            "relationships": [bundle.as_dict() for bundle in self.relationships],
            "knowledge": self.knowledge.as_dict(),
            "mechanics": self.mechanics.as_dict(),
        }
        if include_anti_drift:
            payload["global_anti_drift"] = list(self.global_anti_drift)
        return payload


def _field(text: str, label: str) -> str | None:
    match = re.search(
        rf"^\*\*{re.escape(label)}:\*\*\s*(.+?)\s*$",
        text,
        flags=re.MULTILINE,
    )
    return match.group(1).strip() if match else None


def _contains_label(text: str, label: str) -> bool:
    return bool(
        re.search(rf"(?<![\w]){re.escape(label)}(?![\w])", text, flags=re.IGNORECASE)
    )


class SceneContextCompiler:
    def __init__(self, canon: CanonAccess):
        self.canon = canon

    def _scopes(self, location: str | None) -> tuple[str, ...]:
        scopes: list[str] = []
        if location and "academy" in location.casefold():
            scopes.append("academy")
        return tuple(scopes)

    def identity_graph(self, current_state_text: str | None = None) -> IdentityGraph:
        """Build the pinned base entity registry, then layer explicit identity state."""
        index_path = "character_sheets/00_Character_Sheets_INDEX.md"
        try:
            index_text = self.canon.read(index_path)
            graph = character_index_graph(
                index_text,
                source=f"{self.canon.canon_path}/{index_path}@{self.canon.snapshot.sha}",
            )
        except FileNotFoundError:
            graph = IdentityGraph()

        cover_path = "character_sheets/covers/00_COVER_IDENTITIES.md"
        try:
            cover_text = self.canon.read(cover_path)
        except FileNotFoundError:
            cover_text = None
        if cover_text is not None:
            graph = academy_cover_graph(
                cover_text,
                source=f"{self.canon.canon_path}/{cover_path}@{self.canon.snapshot.sha}",
                base=graph,
            )

        if current_state_text is None:
            try:
                current_state_text = self.canon.current_state()
            except FileNotFoundError:
                current_state_text = None
        if current_state_text:
            graph = apply_projection_invariants(
                graph,
                current_state_text,
                source=(
                    f"{self.canon.canon_path}/00_CURRENT_STATE.md"
                    f"@{self.canon.snapshot.sha}"
                ),
            )
        return graph

    def compile(self) -> SceneContext:
        current_state = self.canon.current_state()
        current_state_source = SourceExcerpt(
            path=f"{self.canon.canon_path}/00_CURRENT_STATE.md",
            grounding_sha=self.canon.snapshot.sha,
            authority="current_state",
            text=current_state,
        )
        # The rotated live save uses Location/Present under Resume instruction.
        resume = re.search(r"^## Resume instruction\b[^\n]*\n(.*?)(?=^## |\Z)",
                           current_state, re.M | re.S)
        current = resume.group(1) if resume else current_state
        location = _field(current, "Location") or _field(current, "When/where")
        participants_raw = _field(current, "Present")
        if participants_raw:
            # Present is a roster; trailing prose is not a participant grant.
            participants_raw = participants_raw.split(". ",1)[0]
        else:
            participants_raw = _field(current, "Who")
        if location is None and resume:
            location = _field(current_state, "When/where")
        if participants_raw is None and resume:
            participants_raw = _field(current_state, "Who")
        scopes = self._scopes(location)
        active_scope = scopes[0] if len(scopes) == 1 else None
        graph = self.identity_graph(current_state)

        participant_ids: set[str] = set()
        if participants_raw:
            for record in graph.records.values():
                if _contains_label(participants_raw, record.canonical_name):
                    participant_ids.add(graph.person_id(record.canonical_name))

            alias_bindings = list(graph.aliases_for_scope(None))
            for scope in scopes:
                alias_bindings.extend(graph.aliases_for_scope(scope))
            seen_labels: set[str] = set()
            for binding in alias_bindings:
                key = binding.label.casefold()
                if key in seen_labels or not _contains_label(participants_raw, binding.label):
                    continue
                seen_labels.add(key)
                try:
                    participant_ids.add(
                        graph.person_id(binding.label, scope=active_scope)
                    )
                except UnknownIdentity:
                    continue

        try:
            ledger_text = self.canon.live_ledger()
        except FileNotFoundError:
            ledger_text = ""
        pending = pending_story_entries(
            ledger_text,
            source=(
                f"{self.canon.canon_path}/11_LIVE_SESSION_LEDGER.md"
                f"@{self.canon.snapshot.sha}"
            ),
        )

        ordered_ids = tuple(sorted(participant_ids))
        bundle_compiler = CharacterBundleCompiler(
            self.canon, graph, active_scopes=scopes
        )
        global_sources = bundle_compiler.global_authority_sources()
        bundles = tuple(
            bundle_compiler.compile(entity_id, include_global_authority=False)
            for entity_id in ordered_ids
        )
        relationships = RelationshipCompiler(self.canon, graph).compile_for(ordered_ids)
        knowledge = KnowledgeCompiler().compile(
            bundles,
            pending_story_overrides=pending,
            grounding_sha=self.canon.snapshot.sha,
            current_state_text=current_state,
            current_state_source=current_state_source.path,
            identity_graph=graph,
            active_scope=active_scope,
        )
        mechanics = MechanicsCompiler(self.canon).compile(
            ordered_ids,
            character_bundles=bundles,
        )
        runtime_rules = RuntimeRulesCompiler(self.canon).compile()

        return SceneContext(
            grounding_sha=self.canon.snapshot.sha,
            canon_id=self.canon.canon_id,
            canon_path=self.canon.canon_path,
            location=location,
            participants_raw=participants_raw,
            participant_entity_ids=ordered_ids,
            active_scopes=scopes,
            current_state_source=current_state_source,
            runtime_rules=runtime_rules,
            global_authority_excerpts=global_sources,
            global_anti_drift=bundle_compiler.global_anti_drift(),
            pending_story_overrides=pending,
            character_bundles=bundles,
            relationships=relationships,
            knowledge=knowledge,
            mechanics=mechanics,
        )
