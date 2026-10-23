"""Conservative per-character knowledge assertions and tri-state queries."""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
import hashlib
import re

from .characters import CharacterBundle
from .entities import IdentityGraph, IdentityResolutionError
from .ledger import LedgerEntry


class KnowledgeState(str, Enum):
    KNOWN = "KNOWN"
    UNKNOWN = "UNKNOWN"
    UNRESOLVED = "UNRESOLVED"


_MIRROR_PRECEDENCE = 10
_CURRENT_STATE_PRECEDENCE = 50
_PENDING_PRECEDENCE = 100


@dataclass(frozen=True)
class KnowledgeAssertion:
    fact_id: str
    entity_id: str
    state: KnowledgeState
    statement: str
    source_path: str
    grounding_sha: str
    precedence: int = 0

    def as_dict(self) -> dict[str, object]:
        return {
            "fact_id": self.fact_id,
            "entity_id": self.entity_id,
            "state": self.state.value,
            "statement": self.statement,
            "source_path": self.source_path,
            "grounding_sha": self.grounding_sha,
            "precedence": self.precedence,
        }


def _plain(line: str) -> str:
    value = line.strip().lstrip("- ").strip()
    value = value.replace("**", "").replace("`", "")
    return re.sub(r"\s+", " ", value).strip()


def _fact_id(statement: str) -> str:
    normalized = re.sub(r"\s+", " ", statement.casefold()).strip()
    return "KF-" + hashlib.sha256(normalized.encode("utf-8")).hexdigest()[:12].upper()


def _parse_line(entity_name: str, line: str) -> tuple[KnowledgeState, str] | None:
    """Parse knowledge bullets inside an already-attributed character mirror."""
    text = _plain(line)
    if not text or text.startswith("#"):
        return None
    folded = text.casefold()
    if folded.startswith("knows "):
        return KnowledgeState.KNOWN, text[len("Knows ") :].strip()
    if folded.startswith("does not know "):
        return KnowledgeState.UNKNOWN, text[len("Does not know ") :].strip()
    labels = (entity_name, entity_name.split()[0])
    for label in labels:
        prefix = f"{label.casefold()} does not know "
        if folded.startswith(prefix):
            return KnowledgeState.UNKNOWN, text[len(prefix) :].strip()
    return None


def _parse_active_cover_line(
    canonical_name: str, line: str
) -> tuple[KnowledgeState, str] | None:
    """Parse only explicitly wearer-attributed knowledge from an active cover record.

    Dedicated cover files can contain cross-character facts, so an arbitrary
    sentence mentioning knowledge is not enough. Accepted subjects are the full
    canonical wearer name, `Restricted <canonical name>`, or the explicit
    dedicated-record subject `the wearer`.
    """
    text = _plain(line)
    if not text or text.startswith("#"):
        return None
    folded = text.casefold()
    subjects = (
        canonical_name.casefold(),
        f"restricted {canonical_name.casefold()}",
        "the wearer",
        "wearer",
    )
    for subject in subjects:
        prefixes = (
            (f"{subject} now knows ", KnowledgeState.KNOWN),
            (f"{subject} knows ", KnowledgeState.KNOWN),
            (f"{subject} does not know ", KnowledgeState.UNKNOWN),
        )
        for prefix, state in prefixes:
            if folded.startswith(prefix):
                return state, text[len(prefix) :].strip()
    return None


def _parse_pending_line(
    canonical_name: str, line: str
) -> tuple[KnowledgeState, str] | None:
    """Parse only canonically attributed knowledge deltas from a PENDING entry.

    Cover aliases and shortened names are intentionally not accepted here: a live
    ledger line saying "Jake knows ..." is ambiguous during the Academy exercise,
    while "Jake Thayne knows ..." is not.
    """
    text = _plain(line)
    if not text or text.startswith("#"):
        return None
    folded = text.casefold()
    label = canonical_name.casefold()
    prefixes = (
        (f"{label} now knows ", KnowledgeState.KNOWN),
        (f"{label} knows ", KnowledgeState.KNOWN),
        (f"{label} does not know ", KnowledgeState.UNKNOWN),
    )
    for prefix, state in prefixes:
        if folded.startswith(prefix):
            return state, text[len(prefix) :].strip()
    return None


def _resolve_current_state_subjects(
    graph: IdentityGraph,
    subject_text: str,
    *,
    active_scope: str | None,
) -> tuple[str, ...]:
    """Resolve explicit current-state subjects, including one tightly defined group.

    `all/the four wearers` is accepted only when the active scope itself contains
    exactly four unique wearer persons. No other generic group phrase is expanded.
    """
    folded = subject_text.casefold().strip()
    if folded in {"all four wearers", "the four wearers"}:
        if not active_scope:
            return ()
        wearer_ids = {
            graph.person_id(binding.label, scope=active_scope)
            for binding in graph.aliases_for_scope(active_scope)
        }
        return tuple(sorted(wearer_ids)) if len(wearer_ids) == 4 else ()

    labels = [
        item.strip()
        for item in re.split(r"\s*,\s*|\s+and\s+", subject_text)
        if item.strip()
    ]
    if not labels:
        return ()
    resolved: list[str] = []
    for label in labels:
        try:
            entity_id = graph.person_id(label, scope=active_scope)
        except IdentityResolutionError:
            return ()
        if entity_id not in resolved:
            resolved.append(entity_id)
    return tuple(resolved)


def _current_state_knowledge(
    graph: IdentityGraph,
    text: str,
    *,
    active_scope: str | None = None,
) -> tuple[tuple[str, KnowledgeState, str], ...]:
    """Parse only explicitly attributed knowledge statements from current state.

    Every subject in the sentence must resolve through the active identity graph;
    otherwise the whole line is skipped. The only group expansion is the exact
    Academy `all/the four wearers` phrase when four unique wearers are registered.
    """
    found: list[tuple[str, KnowledgeState, str]] = []
    pattern = re.compile(
        r"^(?P<subjects>.+?)\s+(?P<verb>does not know|now knows|knows|know)(?:\.|\s+)\s*(?P<statement>.+)$",
        re.IGNORECASE,
    )
    for raw_line in text.splitlines():
        line = _plain(raw_line)
        if not line or line.startswith("#"):
            continue
        match = pattern.match(line)
        if not match:
            continue
        statement = match.group("statement").strip()
        if not statement:
            continue
        state = (
            KnowledgeState.UNKNOWN
            if match.group("verb").casefold() == "does not know"
            else KnowledgeState.KNOWN
        )
        resolved = _resolve_current_state_subjects(
            graph,
            match.group("subjects").strip(),
            active_scope=active_scope,
        )
        if not resolved:
            continue
        for entity_id in resolved:
            found.append((entity_id, state, statement))
    return tuple(found)


class KnowledgeMatrix:
    def __init__(self, assertions: tuple[KnowledgeAssertion, ...] = ()):
        self.assertions = assertions
        self._by_entity: dict[str, dict[str, tuple[KnowledgeState, int]]] = {}
        for assertion in assertions:
            states = self._by_entity.setdefault(assertion.entity_id, {})
            previous = states.get(assertion.fact_id)
            if previous is None:
                states[assertion.fact_id] = (assertion.state, assertion.precedence)
                continue
            previous_state, previous_precedence = previous
            if assertion.precedence > previous_precedence:
                states[assertion.fact_id] = (assertion.state, assertion.precedence)
            elif assertion.precedence < previous_precedence:
                continue
            elif previous_state != assertion.state:
                states[assertion.fact_id] = (
                    KnowledgeState.UNRESOLVED,
                    assertion.precedence,
                )

    def state(self, entity_id: str, fact_id: str) -> KnowledgeState:
        resolved = self._by_entity.get(entity_id, {}).get(fact_id)
        return resolved[0] if resolved is not None else KnowledgeState.UNRESOLVED

    def precedence(self, entity_id: str, fact_id: str) -> int | None:
        resolved = self._by_entity.get(entity_id, {}).get(fact_id)
        return resolved[1] if resolved is not None else None

    def effective(self) -> tuple[dict[str, object], ...]:
        """Expose the resolved state after precedence, without discarding provenance assertions."""
        result: list[dict[str, object]] = []
        for entity_id in sorted(self._by_entity):
            for fact_id in sorted(self._by_entity[entity_id]):
                state, precedence = self._by_entity[entity_id][fact_id]
                result.append(
                    {
                        "entity_id": entity_id,
                        "fact_id": fact_id,
                        "state": state.value,
                        "precedence": precedence,
                    }
                )
        return tuple(result)

    def as_dict(self) -> dict[str, object]:
        return {
            "assertions": [assertion.as_dict() for assertion in self.assertions],
            "effective": list(self.effective()),
            "default": KnowledgeState.UNRESOLVED.value,
        }


class KnowledgeCompiler:
    """Extract only high-confidence explicit knowledge lines from pinned sources."""

    def compile(
        self,
        bundles: tuple[CharacterBundle, ...],
        *,
        pending_story_overrides: tuple[LedgerEntry, ...] = (),
        grounding_sha: str | None = None,
        current_state_text: str | None = None,
        current_state_source: str | None = None,
        identity_graph: IdentityGraph | None = None,
        active_scope: str | None = None,
    ) -> KnowledgeMatrix:
        assertions: list[KnowledgeAssertion] = []
        seen: set[tuple[str, str, KnowledgeState, int, str]] = set()

        def append_assertion(
            *,
            entity_id: str,
            state: KnowledgeState,
            statement: str,
            source_path: str,
            sha: str,
            precedence: int,
        ) -> None:
            fact_id = _fact_id(statement)
            key = (entity_id, fact_id, state, precedence, source_path)
            if key in seen:
                return
            seen.add(key)
            assertions.append(
                KnowledgeAssertion(
                    fact_id=fact_id,
                    entity_id=entity_id,
                    state=state,
                    statement=statement,
                    source_path=source_path,
                    grounding_sha=sha,
                    precedence=precedence,
                )
            )

        for bundle in bundles:
            for source in bundle.source_excerpts:
                if source.authority == "current_character_mirror":
                    parser = _parse_line
                elif source.authority == "active_cover_record":
                    parser = _parse_active_cover_line
                else:
                    continue
                for line in source.text.splitlines():
                    parsed = parser(bundle.canonical_name, line)
                    if parsed is None:
                        continue
                    state, statement = parsed
                    append_assertion(
                        entity_id=bundle.entity_id,
                        state=state,
                        statement=statement,
                        source_path=source.path,
                        sha=source.grounding_sha,
                        precedence=_MIRROR_PRECEDENCE,
                    )

        if current_state_text and identity_graph is not None:
            state_source = current_state_source or "00_CURRENT_STATE.md"
            state_sha = grounding_sha or ""
            for entity_id, state, statement in _current_state_knowledge(
                identity_graph,
                current_state_text,
                active_scope=active_scope,
            ):
                append_assertion(
                    entity_id=entity_id,
                    state=state,
                    statement=statement,
                    source_path=state_source,
                    sha=state_sha,
                    precedence=_CURRENT_STATE_PRECEDENCE,
                )

        if pending_story_overrides:
            pending_sha = grounding_sha or ""
            for entry in pending_story_overrides:
                source_path = entry.source or "live-ledger"
                for bundle in bundles:
                    for line in entry.body.splitlines():
                        parsed = _parse_pending_line(bundle.canonical_name, line)
                        if parsed is None:
                            continue
                        state, statement = parsed
                        append_assertion(
                            entity_id=bundle.entity_id,
                            state=state,
                            statement=statement,
                            source_path=source_path,
                            sha=pending_sha,
                            precedence=_PENDING_PRECEDENCE,
                        )

        return KnowledgeMatrix(tuple(assertions))
