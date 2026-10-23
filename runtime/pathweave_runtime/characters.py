"""Compile small, provenance-bearing character runtime bundles."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import PurePosixPath
import re
from typing import Iterable

from .canon import CanonAccess
from .entities import IdentityGraph
from .ledger import LedgerEntry, pending_story_entries


@dataclass(frozen=True)
class SourceExcerpt:
    path: str
    grounding_sha: str
    authority: str
    text: str

    def as_dict(self) -> dict[str, str]:
        return {
            "path": self.path,
            "grounding_sha": self.grounding_sha,
            "authority": self.authority,
            "text": self.text,
        }


@dataclass(frozen=True)
class CharacterBundle:
    entity_id: str
    canonical_name: str
    global_aliases: tuple[str, ...]
    active_aliases: tuple[str, ...]
    source_excerpts: tuple[SourceExcerpt, ...]
    anti_drift: tuple[str, ...]
    pending_overrides: tuple[LedgerEntry, ...]

    def as_dict(self) -> dict[str, object]:
        return {
            "entity_id": self.entity_id,
            "canonical_name": self.canonical_name,
            "global_aliases": list(self.global_aliases),
            "active_aliases": list(self.active_aliases),
            "source_excerpts": [source.as_dict() for source in self.source_excerpts],
            "anti_drift": list(self.anti_drift),
            "pending_overrides": [entry.as_dict() for entry in self.pending_overrides],
        }


def _markdown_section(text: str, heading_fragment: str) -> str | None:
    headings = list(re.finditer(r"^(#{2,4})\s+(.+?)\s*$", text, re.MULTILINE))
    fragment = heading_fragment.casefold()
    for index, heading in enumerate(headings):
        if fragment not in heading.group(2).casefold():
            continue
        level = len(heading.group(1))
        end = len(text)
        for later in headings[index + 1 :]:
            if len(later.group(1)) <= level:
                end = later.start()
                break
        return text[heading.start() : end].strip()
    return None


def _matching_sections(text: str, keywords: tuple[str, ...]) -> tuple[str, ...]:
    headings = list(re.finditer(r"^(#{2,4})\s+(.+?)\s*$", text, re.MULTILINE))
    selected: list[str] = []
    for index, heading in enumerate(headings):
        title = heading.group(2).casefold()
        if not any(keyword in title for keyword in keywords):
            continue
        level = len(heading.group(1))
        end = len(text)
        for later in headings[index + 1 :]:
            if len(later.group(1)) <= level:
                end = later.start()
                break
        block = text[heading.start() : end].strip()
        if block not in selected:
            selected.append(block)
    return tuple(selected)


def _compact_space(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def _currentize_cover_sections(
    current_status: str | None,
    sections: tuple[str, ...],
) -> tuple[str, ...]:
    """Suppress lower-section cover lines explicitly superseded by current status.

    Cover files intentionally retain historical/superseded material. Selection is
    already section-scoped, but a legacy line can still survive inside an otherwise
    useful bleedover/presentation section. Current status wins only for the exact
    facts it explicitly changes; unrelated guards remain untouched.
    """
    if not current_status:
        return sections

    status = _compact_space(current_status).casefold()
    knows_real_identities = bool(
        re.search(r"\bwearer knows (?:his|her|their) real name\b", status)
        and "real identities" in status
    )
    narration_uses_real_name = "narration may now use" in status
    private_real_names = bool(
        re.search(r"\bin private (?:they|we) use real names\b", status)
    )
    if not knows_real_identities and not narration_uses_real_name and not private_real_names:
        return sections

    filtered_sections: list[str] = []
    for section in sections:
        if re.match(r"^#{2,4}\s+Current status\b", section, re.IGNORECASE):
            filtered_sections.append(section)
            continue

        kept: list[str] = []
        for raw_line in section.splitlines():
            folded = _compact_space(raw_line).casefold()
            if knows_real_identities and (
                "never imply he knows real identities" in folded
                or "never imply she knows real identities" in folded
                or "never imply they know real identities" in folded
            ):
                continue
            if narration_uses_real_name and "narration in his presence uses" in folded:
                continue
            if narration_uses_real_name and "narration in her presence uses" in folded:
                continue
            if narration_uses_real_name and "narration in their presence uses" in folded:
                continue
            if (
                private_real_names
                and "none of these are spoken of as" in folded
                and "in front of" in folded
                and "retained continuity" in folded
            ):
                continue
            kept.append(raw_line)
        block = "\n".join(kept).strip()
        if block:
            filtered_sections.append(block)
    return tuple(filtered_sections)


def anti_drift_constraints(texts: Iterable[str]) -> tuple[str, ...]:
    markers = (
        "do not ", "don't ", "never ", "must not ", "not a second",
        "not constant", "not permanent", "without reducing",
        "rather than pure comic", "not automatically", "not a new courtship",
        "not a separate",
    )
    found: list[str] = []
    for text in texts:
        for raw_line in text.splitlines():
            line = raw_line.strip().lstrip("- ").strip()
            folded = line.casefold()
            if line and any(marker in folded for marker in markers) and line not in found:
                found.append(line)
    return tuple(found)


def _slug(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", value.casefold()).strip("_")


def _file_component(value: str) -> str:
    return re.sub(r"[^A-Za-z0-9]+", "_", value).strip("_")


class CharacterBundleCompiler:
    def __init__(
        self,
        canon: CanonAccess,
        graph: IdentityGraph,
        *,
        active_scopes: tuple[str, ...] = (),
    ):
        self.canon = canon
        self.graph = graph
        self.active_scopes = active_scopes

    def _active_aliases(self, entity_id: str) -> tuple[str, ...]:
        labels: set[str] = set()
        for scope in self.active_scopes:
            for binding in self.graph.aliases_for_scope(scope):
                if binding.entity_id == entity_id:
                    labels.add(binding.label)
        return tuple(sorted(labels, key=str.casefold))

    def _global_aliases(self, entity_id: str) -> tuple[str, ...]:
        canonical = self.graph.records[entity_id].canonical_name
        return tuple(
            label for label in self.graph.global_labels(entity_id) if label != canonical
        )

    def _read_optional(self, path: str) -> str | None:
        try:
            return self.canon.read(path)
        except FileNotFoundError:
            return None

    def _current_mirror(self, canonical_name: str) -> tuple[str, str] | None:
        direct = (
            "character_sheets/current/"
            f"{canonical_name.replace(' ', '_')}_Character_Sheet.md"
        )
        text = self._read_optional(direct)
        if text is not None:
            return direct, text

        index = self._read_optional("character_sheets/00_Character_Sheets_INDEX.md")
        if not index:
            return None
        target = _slug(canonical_name)
        candidates = re.findall(r"`(current/[^`]+_Character_Sheet\.md)`", index)
        for relative in candidates:
            stem = PurePosixPath(relative).stem.removesuffix("_Character_Sheet")
            if _slug(stem) != target:
                continue
            path = f"character_sheets/{relative}"
            text = self._read_optional(path)
            if text is not None:
                return path, text
        return None

    def _active_cover_record(
        self, entity_id: str, canonical_name: str
    ) -> tuple[str, str] | None:
        """Resolve only the current scene's explicit cover record.

        The cover is a layer on the real person, never a replacement character.
        We try the active aliases deterministically and only accept an existing
        dedicated cover file.
        """
        if "academy" not in {scope.casefold() for scope in self.active_scopes}:
            return None
        canonical_component = _file_component(canonical_name)
        for alias in self._active_aliases(entity_id):
            alias_component = _file_component(alias)
            path = (
                "character_sheets/covers/"
                f"{alias_component}_cover_of_{canonical_component}.md"
            )
            text = self._read_optional(path)
            if text is not None:
                return path, text
        return None

    def global_authority_sources(self) -> tuple[SourceExcerpt, ...]:
        sources: list[SourceExcerpt] = []
        definitions = (
            (
                "01_Character_Bible.md",
                "cross-character portrayal and relationship continuity safeguard",
                "character_bible",
            ),
            (
                "03_Relationship_Map.md",
                "current relationship interpretation and identity lock",
                "relationship_map",
            ),
        )
        for relative, heading, authority in definitions:
            text = self._read_optional(relative)
            excerpt = _markdown_section(text, heading) if text else None
            if excerpt:
                sources.append(
                    SourceExcerpt(
                        path=f"{self.canon.canon_path}/{relative}",
                        grounding_sha=self.canon.snapshot.sha,
                        authority=authority,
                        text=excerpt,
                    )
                )
        return tuple(sources)

    def global_anti_drift(self) -> tuple[str, ...]:
        return anti_drift_constraints(source.text for source in self.global_authority_sources())

    def compile(
        self, entity_id: str, *, include_global_authority: bool = True
    ) -> CharacterBundle:
        record = self.graph.records[entity_id]
        global_sources = self.global_authority_sources()
        sources = list(global_sources if include_global_authority else ())
        local_sources: list[SourceExcerpt] = []

        mirror = self._current_mirror(record.canonical_name)
        if mirror:
            path, text = mirror
            relevant = _matching_sections(
                text,
                (
                    "portrayal", "relationship", "knowledge", "boundary",
                    "identity / role", "skills / portrayal",
                    "cross-relationship continuity guard",
                ),
            )
            if relevant:
                source = SourceExcerpt(
                    path=f"{self.canon.canon_path}/{path}",
                    grounding_sha=self.canon.snapshot.sha,
                    authority="current_character_mirror",
                    text="\n\n".join(relevant),
                )
                sources.append(source)
                local_sources.append(source)

        cover = self._active_cover_record(entity_id, record.canonical_name)
        if cover:
            path, text = cover
            # Older cover files intentionally preserve historical/superseded
            # knowledge sections. Load only the current status plus local
            # presentation/relationship/bleedover constraints. Exact current
            # scene events still come from 00_CURRENT_STATE.md and session tail.
            current_status = _markdown_section(text, "current status")
            relevant = _matching_sections(
                text,
                (
                    "current status",
                    "cover presentation",
                    "cover-name relationships",
                    "bleedover guards",
                ),
            )
            relevant = _currentize_cover_sections(current_status, relevant)
            if relevant:
                source = SourceExcerpt(
                    path=f"{self.canon.canon_path}/{path}",
                    grounding_sha=self.canon.snapshot.sha,
                    authority="active_cover_record",
                    text="\n\n".join(relevant),
                )
                sources.append(source)
                local_sources.append(source)

        try:
            ledger_text = self.canon.live_ledger()
        except FileNotFoundError:
            ledger_text = ""
        overrides = tuple(
            entry
            for entry in pending_story_entries(
                ledger_text,
                source=(
                    f"{self.canon.canon_path}/11_LIVE_SESSION_LEDGER.md"
                    f"@{self.canon.snapshot.sha}"
                ),
            )
            if entry.mentions_any((record.canonical_name,))
        )

        constraint_sources = sources if include_global_authority else local_sources
        return CharacterBundle(
            entity_id=entity_id,
            canonical_name=record.canonical_name,
            global_aliases=self._global_aliases(entity_id),
            active_aliases=self._active_aliases(entity_id),
            source_excerpts=tuple(sources),
            anti_drift=anti_drift_constraints(source.text for source in constraint_sources),
            pending_overrides=overrides,
        )
