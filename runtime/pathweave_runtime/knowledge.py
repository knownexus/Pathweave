"""Conservative per-character knowledge assertions and tri-state queries."""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
import hashlib
import re

from .characters import CharacterBundle


class KnowledgeState(str, Enum):
    KNOWN = "KNOWN"
    UNKNOWN = "UNKNOWN"
    UNRESOLVED = "UNRESOLVED"


@dataclass(frozen=True)
class KnowledgeAssertion:
    fact_id: str
    entity_id: str
    state: KnowledgeState
    statement: str
    source_path: str
    grounding_sha: str

    def as_dict(self) -> dict[str, str]:
        return {
            "fact_id": self.fact_id,
            "entity_id": self.entity_id,
            "state": self.state.value,
            "statement": self.statement,
            "source_path": self.source_path,
            "grounding_sha": self.grounding_sha,
        }


def _plain(line: str) -> str:
    value = line.strip().lstrip("- ").strip()
    value = value.replace("**", "").replace("`", "")
    return re.sub(r"\s+", " ", value).strip()


def _fact_id(statement: str) -> str:
    normalized = re.sub(r"\s+", " ", statement.casefold()).strip()
    return "KF-" + hashlib.sha256(normalized.encode("utf-8")).hexdigest()[:12].upper()


def _parse_line(entity_name: str, line: str) -> tuple[KnowledgeState, str] | None:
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


class KnowledgeMatrix:
    def __init__(self, assertions: tuple[KnowledgeAssertion, ...] = ()):
        self.assertions = assertions
        self._by_entity: dict[str, dict[str, KnowledgeState]] = {}
        for assertion in assertions:
            states = self._by_entity.setdefault(assertion.entity_id, {})
            previous = states.get(assertion.fact_id)
            if previous is not None and previous != assertion.state:
                states[assertion.fact_id] = KnowledgeState.UNRESOLVED
            else:
                states[assertion.fact_id] = assertion.state

    def state(self, entity_id: str, fact_id: str) -> KnowledgeState:
        return self._by_entity.get(entity_id, {}).get(
            fact_id, KnowledgeState.UNRESOLVED
        )

    def as_dict(self) -> dict[str, object]:
        return {
            "assertions": [assertion.as_dict() for assertion in self.assertions],
            "default": KnowledgeState.UNRESOLVED.value,
        }


class KnowledgeCompiler:
    """Extract only high-confidence explicit knowledge lines from current mirrors."""

    def compile(self, bundles: tuple[CharacterBundle, ...]) -> KnowledgeMatrix:
        assertions: list[KnowledgeAssertion] = []
        seen: set[tuple[str, str, KnowledgeState]] = set()
        for bundle in bundles:
            for source in bundle.source_excerpts:
                if source.authority != "current_character_mirror":
                    continue
                for line in source.text.splitlines():
                    parsed = _parse_line(bundle.canonical_name, line)
                    if parsed is None:
                        continue
                    state, statement = parsed
                    fact_id = _fact_id(statement)
                    key = (bundle.entity_id, fact_id, state)
                    if key in seen:
                        continue
                    seen.add(key)
                    assertions.append(
                        KnowledgeAssertion(
                            fact_id=fact_id,
                            entity_id=bundle.entity_id,
                            state=state,
                            statement=statement,
                            source_path=source.path,
                            grounding_sha=source.grounding_sha,
                        )
                    )
        return KnowledgeMatrix(tuple(assertions))
