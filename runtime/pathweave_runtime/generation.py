"""Generation / validation orchestration without binding the runtime to one model API."""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
import hashlib
from typing import Protocol

from .context import SceneContext
from .critic import SemanticCritic, SemanticCriticReport
from .validation import (
    DeterministicValidator,
    DraftContract,
    ValidationDisposition,
    ValidationReport,
)


class GenerationStatus(str, Enum):
    EMIT = "EMIT"
    NEEDS_RETRIEVAL = "NEEDS_RETRIEVAL"
    BLOCKED = "BLOCKED"


@dataclass(frozen=True)
class GenerationCandidate:
    text: str
    contract: DraftContract


@dataclass(frozen=True)
class GenerationRequest:
    user_input: str
    context: SceneContext
    attempt: int
    feedback: tuple[str, ...] = ()


class CandidateGenerator(Protocol):
    def generate(self, request: GenerationRequest) -> GenerationCandidate: ...


@dataclass(frozen=True)
class AttemptReceipt:
    attempt: int
    candidate_sha256: str
    deterministic_disposition: str
    deterministic_issue_codes: tuple[str, ...]
    semantic_issue_categories: tuple[str, ...]

    def as_dict(self) -> dict[str, object]:
        return {
            "attempt": self.attempt,
            "candidate_sha256": self.candidate_sha256,
            "deterministic_disposition": self.deterministic_disposition,
            "deterministic_issue_codes": list(self.deterministic_issue_codes),
            "semantic_issue_categories": list(self.semantic_issue_categories),
        }


@dataclass(frozen=True)
class RuntimeReceipt:
    grounding_sha: str
    canon_id: str
    status: GenerationStatus
    attempts: tuple[AttemptReceipt, ...]

    def as_dict(self) -> dict[str, object]:
        return {
            "grounding_sha": self.grounding_sha,
            "canon_id": self.canon_id,
            "status": self.status.value,
            "attempts": [attempt.as_dict() for attempt in self.attempts],
        }


@dataclass(frozen=True)
class GenerationOutcome:
    status: GenerationStatus
    text: str | None
    receipt: RuntimeReceipt
    validation: ValidationReport | None = None
    semantic: SemanticCriticReport | None = None

    @property
    def emittable(self) -> bool:
        return self.status == GenerationStatus.EMIT and self.text is not None


def _candidate_hash(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _deterministic_feedback(report: ValidationReport) -> tuple[str, ...]:
    return tuple(f"{issue.code}: {issue.message}" for issue in report.issues)


def _semantic_feedback(report: SemanticCriticReport) -> tuple[str, ...]:
    return tuple(f"{issue.category.value}: {issue.message}" for issue in report.issues)


class GenerationOrchestrator:
    """Generate, validate, and rewrite while refusing to emit unresolved state."""

    def __init__(
        self,
        generator: CandidateGenerator,
        validator: DeterministicValidator,
        *,
        critic: SemanticCritic | None = None,
        max_attempts: int = 3,
    ):
        if max_attempts < 1:
            raise ValueError("max_attempts must be >= 1")
        self.generator = generator
        self.validator = validator
        self.critic = critic
        self.max_attempts = max_attempts

    def run(self, context: SceneContext, user_input: str) -> GenerationOutcome:
        feedback: tuple[str, ...] = ()
        receipts: list[AttemptReceipt] = []
        last_validation: ValidationReport | None = None
        last_semantic: SemanticCriticReport | None = None

        for attempt in range(1, self.max_attempts + 1):
            candidate = self.generator.generate(
                GenerationRequest(
                    user_input=user_input,
                    context=context,
                    attempt=attempt,
                    feedback=feedback,
                )
            )
            validation = self.validator.validate(candidate.contract)
            last_validation = validation

            if validation.disposition == ValidationDisposition.RETRIEVE:
                receipts.append(
                    AttemptReceipt(
                        attempt=attempt,
                        candidate_sha256=_candidate_hash(candidate.text),
                        deterministic_disposition=validation.disposition.value,
                        deterministic_issue_codes=tuple(
                            issue.code for issue in validation.issues
                        ),
                        semantic_issue_categories=(),
                    )
                )
                receipt = RuntimeReceipt(
                    grounding_sha=context.grounding_sha,
                    canon_id=context.canon_id,
                    status=GenerationStatus.NEEDS_RETRIEVAL,
                    attempts=tuple(receipts),
                )
                return GenerationOutcome(
                    status=GenerationStatus.NEEDS_RETRIEVAL,
                    text=None,
                    receipt=receipt,
                    validation=validation,
                )

            if validation.disposition == ValidationDisposition.BLOCK:
                receipts.append(
                    AttemptReceipt(
                        attempt=attempt,
                        candidate_sha256=_candidate_hash(candidate.text),
                        deterministic_disposition=validation.disposition.value,
                        deterministic_issue_codes=tuple(
                            issue.code for issue in validation.issues
                        ),
                        semantic_issue_categories=(),
                    )
                )
                feedback = _deterministic_feedback(validation)
                continue

            semantic = (
                self.critic.review(context, candidate)
                if self.critic is not None
                else SemanticCriticReport()
            )
            last_semantic = semantic
            receipts.append(
                AttemptReceipt(
                    attempt=attempt,
                    candidate_sha256=_candidate_hash(candidate.text),
                    deterministic_disposition=validation.disposition.value,
                    deterministic_issue_codes=tuple(issue.code for issue in validation.issues),
                    semantic_issue_categories=tuple(
                        issue.category.value for issue in semantic.issues
                    ),
                )
            )

            if not semantic.passed:
                feedback = _semantic_feedback(semantic)
                continue

            receipt = RuntimeReceipt(
                grounding_sha=context.grounding_sha,
                canon_id=context.canon_id,
                status=GenerationStatus.EMIT,
                attempts=tuple(receipts),
            )
            return GenerationOutcome(
                status=GenerationStatus.EMIT,
                text=candidate.text,
                receipt=receipt,
                validation=validation,
                semantic=semantic,
            )

        receipt = RuntimeReceipt(
            grounding_sha=context.grounding_sha,
            canon_id=context.canon_id,
            status=GenerationStatus.BLOCKED,
            attempts=tuple(receipts),
        )
        return GenerationOutcome(
            status=GenerationStatus.BLOCKED,
            text=None,
            receipt=receipt,
            validation=last_validation,
            semantic=last_semantic,
        )
