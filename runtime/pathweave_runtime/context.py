"""Compile a compact scene packet from pinned canon state."""
from __future__ import annotations

from dataclasses import dataclass
import re

from .canon import CanonAccess
from .entities import IdentityGraph, UnknownIdentity, academy_cover_graph


@dataclass(frozen=True)
class SceneContext:
    grounding_sha: str
    canon_id: str
    canon_path: str
    location: str | None
    participants_raw: str | None
    participant_entity_ids: tuple[str, ...]
    active_scopes: tuple[str, ...]

    def as_dict(self) -> dict[str, object]:
        return {
            "grounding_sha": self.grounding_sha,
            "canon_id": self.canon_id,
            "canon_path": self.canon_path,
            "scene": {
                "location": self.location,
                "participants_raw": self.participants_raw,
                "participant_entity_ids": list(self.participant_entity_ids),
                "active_scopes": list(self.active_scopes),
            },
        }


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

    def _identity_graph(self) -> IdentityGraph:
        path = "character_sheets/covers/00_COVER_IDENTITIES.md"
        try:
            text = self.canon.read(path)
        except FileNotFoundError:
            return IdentityGraph()
        return academy_cover_graph(
            text, source=f"{self.canon.canon_path}/{path}@{self.canon.snapshot.sha}"
        )

    def compile(self) -> SceneContext:
        current_state = self.canon.current_state()
        location = _field(current_state, "When/where")
        participants_raw = _field(current_state, "Who")
        scopes = self._scopes(location)
        graph = self._identity_graph()

        participant_ids: set[str] = set()
        if participants_raw:
            # Canonical names are safe globally.
            for record in graph.records.values():
                if _contains_label(participants_raw, record.canonical_name):
                    participant_ids.add(record.entity_id)

            # Scoped aliases are only considered when the current scene activates
            # their scope. This prevents an Academy "Charlie" from globally
            # shadowing unrelated Charlies in canon.
            for scope in scopes:
                for binding in graph.aliases_for_scope(scope):
                    if _contains_label(participants_raw, binding.label):
                        try:
                            participant_ids.add(
                                graph.person_id(binding.label, scope=scope)
                            )
                        except UnknownIdentity:
                            continue

        return SceneContext(
            grounding_sha=self.canon.snapshot.sha,
            canon_id=self.canon.canon_id,
            canon_path=self.canon.canon_path,
            location=location,
            participants_raw=participants_raw,
            participant_entity_ids=tuple(sorted(participant_ids)),
            active_scopes=scopes,
        )
