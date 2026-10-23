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
        if record.entity_id in self.records and self.records[record.entity_id] != record:
            raise IdentityResolutionError(f"conflicting entity id: {record.entity_id}")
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
            candidates |= self._aliases.get((_key(scope), normalized), set())
        candidates |= self._aliases.get((None, normalized), set())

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


def _strip_md(value: str) -> str:
    return value.replace("**", "").replace("`", "").strip()


def _wearer_name(cell: str) -> str:
    value = _strip_md(cell)
    value = re.sub(r"\([^)]*\)", "", value)
    value = re.split(r"\s+[—-]\s+", value, maxsplit=1)[0]
    return re.sub(r"\s+", " ", value).strip()


def academy_cover_graph(index_text: str, *, source: str | None = None) -> IdentityGraph:
    """Build scoped Academy aliases from the canonical cover-identity table.

    This intentionally derives the mapping from canon rather than hardcoding
    Jake/Vi/Charlie/Eli inside generation logic.
    """
    graph = IdentityGraph()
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
