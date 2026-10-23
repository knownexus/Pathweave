"""Generation / validation orchestration without binding the runtime to one model API."""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
import hashlib
from typing import Protocol

from .annotation import AnnotationError, DraftAnnotator
from .context import SceneContext
from .critic import SemanticCritic, SemanticCriticReport
from .evidence import EvidencePacket, ExactEvidenceResolver
from .validation import (
    DeterministicValidator,
    DraftContract,
    ValidationDisposition,
    ValidationIssue,
    ValidationReport,
)


class GenerationStatus(str, Enum):
    EMIT = "EMIT"
    NEEDS_RETRIEVAL = "NEEDS_RETRIEVAL"
    BLOCKED = "BLOCKED"


@dataclass(frozen=True)
class GenerationCandidate:
    text: str
    contract: DraftContract = field(default_factory=DraftContract)


@dataclass(frozen=True)
class GenerationRequest:
    user_input: str
    context: SceneContext
    attempt: int
    feedback: tuple[str, ...] = ()
    evidence_packets: tuple[EvidencePacket, ...] = ()


class CandidateGenerator(Protocol):
    def generate(self, request: GenerationRequest) -> GenerationCandidate: ...


@dataclass(frozen=True)
class AttemptReceipt:
    attempt: int
    candidate_sha256: str
    deterministic_disposition: str
    deterministic_issue_codes: tuple[str, ...]
    semantic_issue_categories: tuple[str, ...]
    verified_callback_queries: tuple[str, ...] = ()

    def as_dict(self) -> dict[str, object]:
        return {
            "attempt": self.attempt,
            "candidate_sha256": self.candidate_sha256,
            "deterministic_disposition": self.deterministic_disposition,
            "deterministic_issue_codes": list(self.deterministic_issue_codes),
            "semantic_issue_categories": list(self.semantic_issue_categories),
            "verified_callback_queries": list(self.verified_callback_queries),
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
    evidence_packets: tuple[EvidencePacket, ...] = ()

    @property
    def emittable(self) -> bool:
        return self.status == GenerationStatus.EMIT and self.text is not None


def _candidate_hash(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _deterministic_feedback(report: ValidationReport) -> tuple[str, ...]:
    return tuple(f"{issue.code}: {issue.message}" for issue in report.issues)


def _semantic_feedback(report: SemanticCriticReport) -> tuple[str, ...]:
    return tuple(f"{issue.category.value}: {issue.message}" for issue in report.issues)


def _annotation_failure(message: str) -> ValidationReport:
    return ValidationReport(
        disposition=ValidationDisposition.BLOCK,
        issues=(
            ValidationIssue(
                code="ANNOTATION_FAILURE",
                disposition=ValidationDisposition.BLOCK,
                message=message,
                subject="draft-contract",
            ),
        ),
    )


class GenerationOrchestrator:
    """Generate, independently annotate, validate, retrieve evidence and rewrite."""

    def __init__(
        self,
        generator: CandidateGenerator,
        validator: DeterministicValidator,
        *,
        annotator: DraftAnnotator | None = None,
        critic: SemanticCritic | None = None,
        evidence_resolver: ExactEvidenceResolver | None = None,
        max_attempts: int = 3,
    ):
        if max_attempts < 1:
            raise ValueError("max_attempts must be >= 1")
        self.generator = generator
        self.validator = validator
        self.annotator = annotator
        self.critic = critic
        self.evidence_resolver = evidence_resolver
        self.max_attempts = max_attempts

    def _receipt(
        self,
        attempt: int,
        candidate: GenerationCandidate,
        validation: ValidationReport,
        semantic: SemanticCriticReport | None,
        verified: set[str],
    ) -> AttemptReceipt:
        return AttemptReceipt(
            attempt=attempt,
            candidate_sha256=_candidate_hash(candidate.text),
            deterministic_disposition=validation.disposition.value,
            deterministic_issue_codes=tuple(issue.code for issue in validation.issues),
            semantic_issue_categories=tuple(
                issue.category.value for issue in (semantic.issues if semantic else ())
            ),
            verified_callback_queries=tuple(sorted(verified)),
        )

    def _resolve_exact_callbacks(
        self,
        candidate: GenerationCandidate,
        validation: ValidationReport,
        verified: set[str],
        packets: list[EvidencePacket],
    ) -> tuple[bool, tuple[str, ...]]:
        codes = {issue.code for issue in validation.issues}
        if not codes or codes - {"EXACT_SOURCE_REQUIRED"}:
            return False, ()
        if self.evidence_resolver is None:
            return False, ()

        feedback: list[str] = []
        unresolved = False
        for use in candidate.contract.callback_uses:
            # Candidate/annotator source self-certification is never trusted.
            if use.query in verified:
                continue
            packet = self.evidence_resolver.resolve(use.query)
            packets.append(packet)
            if not packet.exact_source_verified:
                unresolved = True
                continue
            verified.add(use.query)
            evidence_paths = ", ".join(
                window.shard_path for window in packet.windows if window.hash_verified
            )
            feedback.append(
                f"EXACT_SOURCE_VERIFIED: {use.query} via {evidence_paths}. "
                "Use the supplied EvidencePacket; preserve all routed knowledge/consent guards."
            )
        return (not unresolved and bool(feedback)), tuple(feedback)

    def run(self, context: SceneContext, user_input: str) -> GenerationOutcome:
        feedback: tuple[str, ...] = ()
        receipts: list[AttemptReceipt] = []
        evidence_packets: list[EvidencePacket] = []
        verified_callback_queries: set[str] = set()
        last_validation: ValidationReport | None = None
        last_semantic: SemanticCriticReport | None = None

        for attempt in range(1, self.max_attempts + 1):
            candidate = self.generator.generate(
                GenerationRequest(
                    user_input=user_input,
                    context=context,
                    attempt=attempt,
                    feedback=feedback,
                    evidence_packets=tuple(evidence_packets),
                )
            )

            if self.annotator is not None:
                try:
                    independent_contract = self.annotator.annotate(
                        context,
                        user_input,
                        candidate.text,
                        tuple(evidence_packets),
                    )
                except (AnnotationError, ValueError, TypeError) as exc:
                    validation = _annotation_failure(
                        f"Independent draft annotation failed: {exc}"
                    )
                    last_validation = validation
                    receipts.append(
                        self._receipt(
                            attempt,
                            candidate,
                            validation,
                            None,
                            verified_callback_queries,
                        )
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
                        validation=validation,
                        evidence_packets=tuple(evidence_packets),
                    )
                candidate = GenerationCandidate(candidate.text, independent_contract)

            validation = self.validator.validate(
                candidate.contract,
                verified_callback_queries=verified_callback_queries,
            )
            last_validation = validation

            if validation.disposition == ValidationDisposition.RETRIEVE:
                receipts.append(
                    self._receipt(
                        attempt, candidate, validation, None, verified_callback_queries
                    )
                )
                resolved, retrieval_feedback = self._resolve_exact_callbacks(
                    candidate,
                    validation,
                    verified_callback_queries,
                    evidence_packets,
                )
                if resolved and attempt < self.max_attempts:
                    feedback = retrieval_feedback
                    continue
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
                    evidence_packets=tuple(evidence_packets),
                )

            if validation.disposition == ValidationDisposition.BLOCK:
                receipts.append(
                    self._receipt(
                        attempt, candidate, validation, None, verified_callback_queries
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
                self._receipt(
                    attempt, candidate, validation, semantic, verified_callback_queries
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
                evidence_packets=tuple(evidence_packets),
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
            evidence_packets=tuple(evidence_packets),
        )
