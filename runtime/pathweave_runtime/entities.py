"""Deterministic identity/personhood resolution."""
from __future__ import annotations

from dataclasses import dataclass, field
import re
from typing import Iterable


class IdentityResolutionError(ValueError):
    pass


class UnknownIdentity(IdentityResolutionError):
    pass


class AmbiguousIdentity(IdentityResolutionError):
    pass


def _key(value: str) -> str:
    return re.sub(r"\s+", " ", value.strip()).casefold()


def _entity_id(name: str) -> str:
    return re.sub(r"[^A-Z0-9]+", "_", name.upper()).strip("_")


@dataclass(frozen=True)
class EntityRecord:
    entity_id: str
    canonical_name: str
    independent_personhood: bool = True
    origin_id: str | None = None
    source: str | None = None


@dataclass(frozen=True)
class AliasBinding:
    label: str
    entity_id: str
    scope: str | None = None
    source: str | None = None


@dataclass
class IdentityGraph:
    records: dict[str, EntityRecord] = field(default_factory=dict)
    _canonical_labels: dict[str, str] = field(default_factory=dict)
    _aliases: dict[tuple[str | None, str], set[str]] = field(default_factory=dict)
    _alias_display: dict[tuple[str | None, str], str] = field(default_factory=dict)

    def add_entity(self, record: EntityRecord) -> None:
        existing = self.records.get(record.entity_id)
        if existing is not None:
            identity_shape = (
                existing.canonical_name,
                existing.independent_personhood,
                existing.origin_id,
            )
            new_shape = (
                record.canonical_name,
                record.independent_personhood,
                record.origin_id,
            )
            if identity_shape != new_shape:
                raise IdentityResolutionError(f"conflicting entity id: {record.entity_id}")
            return
        label = _key(record.canonical_name)
        previous = self._canonical_labels.get(label)
        if previous and previous != record.entity_id:
            raise IdentityResolutionError(
                f"canonical name {record.canonical_name!r} is already bound"
            )
        self.records[record.entity_id] = record
        self._canonical_labels[label] = record.entity_id

    def add_alias(
        self,
        label: str,
        entity_id: str,
        *,
        scope: str | None = None,
        source: str | None = None,
    ) -> None:
        if entity_id not in self.records:
            raise UnknownIdentity(f"cannot bind alias to unknown entity: {entity_id}")
        normalized_scope = _key(scope) if scope else None
        key = (normalized_scope, _key(label))
        self._aliases.setdefault(key, set()).add(entity_id)
        self._alias_display.setdefault(key, label.strip())

    def resolve(self, label: str, *, scope: str | None = None) -> EntityRecord:
        normalized = _key(label)
        canonical = self._canonical_labels.get(normalized)
        if canonical:
            return self.records[canonical]

        candidates: set[str] = set()
        if scope:
            candidates = set(self._aliases.get((_key(scope), normalized), set()))
        if not candidates:
            candidates = set(self._aliases.get((None, normalized), set()))

        if not candidates:
            raise UnknownIdentity(label)
        if len(candidates) != 1:
            raise AmbiguousIdentity(
                f"{label!r} resolves to {sorted(candidates)}"
                + (f" in scope {scope!r}" if scope else "")
            )
        return self.records[next(iter(candidates))]

    def person_id(self, label: str, *, scope: str | None = None) -> str:
        record = self.resolve(label, scope=scope)
        seen: set[str] = set()
        while not record.independent_personhood and record.origin_id:
            if record.entity_id in seen:
                raise IdentityResolutionError("personhood origin cycle")
            seen.add(record.entity_id)
            try:
                record = self.records[record.origin_id]
            except KeyError as exc:
                raise UnknownIdentity(record.origin_id) from exc
        return record.entity_id

    def same_person(
        self,
        left: str,
        right: str,
        *,
        left_scope: str | None = None,
        right_scope: str | None = None,
    ) -> bool:
        return self.person_id(left, scope=left_scope) == self.person_id(
            right, scope=right_scope
        )

    def aliases_for_scope(self, scope: str | None) -> Iterable[AliasBinding]:
        normalized_scope = _key(scope) if scope else None
        for (binding_scope, label), entity_ids in self._aliases.items():
            if binding_scope == normalized_scope:
                display = self._alias_display.get((binding_scope, label), label)
                for entity_id in entity_ids:
                    yield AliasBinding(label=display, entity_id=entity_id, scope=scope)

    def global_labels(self, entity_id: str) -> tuple[str, ...]:
        record = self.records[entity_id]
        labels = [record.canonical_name]
        for binding in self.aliases_for_scope(None):
            if binding.entity_id == entity_id and binding.label not in labels:
                labels.append(binding.label)
        return tuple(labels)


def _strip_md(value: str) -> str:
    return value.replace("**", "").replace("`", "").strip()


def _wearer_name(cell: str) -> str:
    value = _strip_md(cell)
    value = re.sub(r"\([^)]*\)", "", value)
    value = re.split(r"\s+[—-]\s+", value, maxsplit=1)[0]
    return re.sub(r"\s+", " ", value).strip()


def _sheet_names(index_text: str) -> tuple[str, ...]:
    paths = re.findall(
        r"(?:current/)?([A-Za-z0-9_]+)_Character_Sheet\.md", index_text
    )
    names: list[str] = []
    for stem in paths:
        name = stem.replace("_", " ")
        if name not in names:
            names.append(name)
    return tuple(names)


_HONORIFICS = {
    "goddess", "god", "lord", "lady", "king", "queen", "emperor", "empress",
}


def character_index_graph(index_text: str, *, source: str | None = None) -> IdentityGraph:
    """Build a base recurring-character graph from the maintained sheet index."""
    graph = IdentityGraph()
    names = _sheet_names(index_text)
    for name in names:
        graph.add_entity(
            EntityRecord(
                entity_id=_entity_id(name),
                canonical_name=name,
                source=source,
            )
        )

    candidates: dict[str, set[str]] = {}
    display: dict[str, str] = {}
    for record in graph.records.values():
        parts = record.canonical_name.split()
        if len(parts) <= 1:
            continue
        labels = [parts[-1]]
        if parts[0].casefold() not in _HONORIFICS:
            labels.append(parts[0])
        for label in labels:
            key = _key(label)
            candidates.setdefault(key, set()).add(record.entity_id)
            display.setdefault(key, label)
    for key, entity_ids in candidates.items():
        if len(entity_ids) == 1:
            entity_id = next(iter(entity_ids))
            canonical_owner = graph._canonical_labels.get(key)
            if canonical_owner is None or canonical_owner == entity_id:
                graph.add_alias(display[key], entity_id, source=source)
    return graph


def academy_cover_graph(
    index_text: str,
    *,
    source: str | None = None,
    base: IdentityGraph | None = None,
) -> IdentityGraph:
    """Layer scoped Academy aliases from the canonical cover-identity table."""
    graph = base if base is not None else IdentityGraph()
    rows = []
    for line in index_text.splitlines():
        if not line.startswith("|") or line.startswith("|---"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) < 2 or _strip_md(cells[0]).casefold() == "cover":
            continue
        cover_cell, wearer_cell = cells[0], cells[1]
        wearer = _wearer_name(wearer_cell)
        aliases = [_strip_md(part) for part in cover_cell.split("/") if _strip_md(part)]
        if not wearer or not aliases:
            continue
        rows.append((wearer, aliases))

    if not rows:
        raise IdentityResolutionError("no Academy cover rows found")

    for wearer, _ in rows:
        entity_id = _entity_id(wearer)
        if entity_id not in graph.records:
            graph.add_entity(
                EntityRecord(
                    entity_id=entity_id,
                    canonical_name=wearer,
                    source=source,
                )
            )

    for wearer, aliases in rows:
        entity_id = _entity_id(wearer)
        for alias in aliases:
            graph.add_alias(alias, entity_id, scope="academy", source=source)
    return graph


def apply_projection_invariants(
    graph: IdentityGraph,
    text: str,
    *,
    source: str | None = None,
) -> IdentityGraph:
    """Apply only explicit `X is Y's ... projection, not a separate person` facts.

    This intentionally does not infer personhood from looser avatar/projection wording.
    Conflicts with an existing identity binding fail closed.
    """
    pattern = re.compile(
        r"^(?P<label>[A-Z][A-Za-z0-9]*(?:\s+[A-Z]?[A-Za-z0-9]+){0,3})\s+"
        r"is\s+(?P<origin>[A-Z][A-Za-z0-9]*(?:\s+[A-Z]?[A-Za-z0-9]+){0,3})'s\s+"
        r"[^.]*\bprojection\b[^.]*\bnot\s+a\s+separate\s+person\b",
        re.IGNORECASE,
    )
    for raw_line in text.splitlines():
        plain = _strip_md(raw_line).lstrip("- ").strip()
        for sentence in re.split(r"(?<=[.!?])\s+", plain):
            match = pattern.match(sentence.strip())
            if not match:
                continue
            label = re.sub(r"\s+", " ", match.group("label")).strip()
            origin_label = re.sub(r"\s+", " ", match.group("origin")).strip()
            try:
                origin_id = graph.person_id(origin_label)
            except IdentityResolutionError as exc:
                raise IdentityResolutionError(
                    f"projection origin {origin_label!r} is unresolved"
                ) from exc

            try:
                existing_person = graph.person_id(label)
            except UnknownIdentity:
                existing_person = None
            if existing_person is not None:
                if existing_person != origin_id:
                    raise IdentityResolutionError(
                        f"explicit projection invariant for {label!r} conflicts with "
                        f"existing person {existing_person}"
                    )
                continue

            entity_id = _entity_id(label)
            if entity_id == origin_id:
                raise IdentityResolutionError(
                    f"projection invariant for {label!r} collapses onto its origin id"
                )
            graph.add_entity(
                EntityRecord(
                    entity_id=entity_id,
                    canonical_name=label,
                    independent_personhood=False,
                    origin_id=origin_id,
                    source=source,
                )
            )
    return graph
