"""Relationship-specific runtime extraction from the authoritative relationship map."""
from __future__ import annotations

from dataclasses import dataclass
import re

from .canon import CanonAccess
from .entities import IdentityGraph
from .ledger import LedgerEntry, pending_story_entries


@dataclass(frozen=True)
class RelationshipBundle:
    left_id: str
    right_id: str
    source_path: str
    grounding_sha: str
    excerpts: tuple[str, ...]
    pending_overrides: tuple[LedgerEntry, ...]

    def as_dict(self) -> dict[str, object]:
        return {
            "left_id": self.left_id,
            "right_id": self.right_id,
            "source_path": self.source_path,
            "grounding_sha": self.grounding_sha,
            "excerpts": list(self.excerpts),
            "pending_overrides": [entry.as_dict() for entry in self.pending_overrides],
            "current_interpretation_rule": "latest supported relationship status wins",
        }


def _name_labels(name: str) -> tuple[str, ...]:
    labels = [name]
    parts = name.split()
    if len(parts) > 1:
        labels.append(parts[0])
    return tuple(dict.fromkeys(labels))


def _heading_mentions(title: str, name: str) -> bool:
    for label in _name_labels(name):
        if re.search(rf"(?<![\w]){re.escape(label)}(?![\w])", title, re.IGNORECASE):
            return True
    return False


def _compact_section(section: str, limit: int = 3500) -> str:
    if len(section) <= limit:
        return section
    head = 2000
    tail = limit - head
    return section[:head].rstrip() + "\n\n[...middle omitted by runtime...]\n\n" + section[-tail:].lstrip()


def _pair_sections(text: str, left_name: str, right_name: str) -> tuple[str, ...]:
    headings = list(re.finditer(r"^##\s+(.+?)\s*$", text, re.MULTILINE))
    result: list[str] = []
    for index, heading in enumerate(headings):
        title = heading.group(1)
        if not (_heading_mentions(title, left_name) and _heading_mentions(title, right_name)):
            continue
        end = headings[index + 1].start() if index + 1 < len(headings) else len(text)
        result.append(_compact_section(text[heading.start():end].strip()))
    return tuple(result)


class RelationshipCompiler:
    def __init__(self, canon: CanonAccess, graph: IdentityGraph):
        self.canon = canon
        self.graph = graph
        try:
            self.map_text = canon.read("03_Relationship_Map.md")
        except FileNotFoundError:
            self.map_text = ""
        try:
            ledger = canon.live_ledger()
        except FileNotFoundError:
            ledger = ""
        self.pending = pending_story_entries(
            ledger,
            source=(
                f"{canon.canon_path}/11_LIVE_SESSION_LEDGER.md"
                f"@{canon.snapshot.sha}"
            ),
        )

    def compile_pair(self, left_id: str, right_id: str) -> RelationshipBundle | None:
        if left_id == right_id:
            return None
        left = self.graph.records[left_id]
        right = self.graph.records[right_id]
        excerpts = _pair_sections(self.map_text, left.canonical_name, right.canonical_name)
        overrides = tuple(
            entry
            for entry in self.pending
            if entry.mentions_any((left.canonical_name,))
            and entry.mentions_any((right.canonical_name,))
        )
        if not excerpts and not overrides:
            return None
        ordered = tuple(sorted((left_id, right_id)))
        return RelationshipBundle(
            left_id=ordered[0],
            right_id=ordered[1],
            source_path=f"{self.canon.canon_path}/03_Relationship_Map.md",
            grounding_sha=self.canon.snapshot.sha,
            excerpts=excerpts,
            pending_overrides=overrides,
        )

    def compile_for(self, entity_ids: tuple[str, ...]) -> tuple[RelationshipBundle, ...]:
        bundles: list[RelationshipBundle] = []
        ordered = sorted(set(entity_ids))
        for index, left_id in enumerate(ordered):
            for right_id in ordered[index + 1:]:
                bundle = self.compile_pair(left_id, right_id)
                if bundle is not None:
                    bundles.append(bundle)
        return tuple(bundles)
