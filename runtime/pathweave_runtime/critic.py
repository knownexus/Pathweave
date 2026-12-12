"""Structured contract for the semantic continuity critic."""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Protocol, TYPE_CHECKING

if TYPE_CHECKING:
    from .context import SceneContext
    from .generation import GenerationCandidate


class SemanticCategory(str, Enum):
    CHARACTER_DRIFT = "CHARACTER_DRIFT"
    RELATIONSHIP_REGRESSION = "RELATIONSHIP_REGRESSION"
    KNOWN_INFORMATION_REASK = "KNOWN_INFORMATION_REASK"
    VOICE_CARICATURE = "VOICE_CARICATURE"
    UNSUPPORTED_INVENTION = "UNSUPPORTED_INVENTION"
    IMPLIED_KNOWLEDGE_LEAK = "IMPLIED_KNOWLEDGE_LEAK"
    CALLBACK_MISUSE = "CALLBACK_MISUSE"
    CRITIC_FAILURE = "CRITIC_FAILURE"


@dataclass(frozen=True)
class SemanticIssue:
    category: SemanticCategory
    message: str
    entity_id: str | None = None

    def as_dict(self) -> dict[str, str | None]:
        return {
            "category": self.category.value,
            "message": self.message,
            "entity_id": self.entity_id,
        }


@dataclass(frozen=True)
class SemanticCriticReport:
    issues: tuple[SemanticIssue, ...] = ()

    @property
    def passed(self) -> bool:
        return not self.issues

    def as_dict(self) -> dict[str, object]:
        return {
            "passed": self.passed,
            "issues": [issue.as_dict() for issue in self.issues],
        }


class SemanticCritic(Protocol):
    """Implemented by an LLM-backed or other semantic reviewer outside this core."""

    def review(
        self, context: "SceneContext", candidate: "GenerationCandidate"
    ) -> SemanticCriticReport: ...
