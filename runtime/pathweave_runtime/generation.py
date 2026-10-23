"""Generation / validation orchestration without binding the runtime to one model API."""
from __future__ import annotations

from dataclasses import dataclass, field, replace
from enum import Enum
import hashlib
import json
from typing import Protocol

from .annotation import AnnotationError, DraftAnnotator
from .context import SceneContext
from .critic import SemanticCritic, SemanticCriticReport
from .evidence import EvidencePacket, ExactEvidenceResolver
from .knowledge import KnowledgeAssertion, KnowledgeMatrix, KnowledgeState
from .knowledge_retrieval import KnowledgeEvidencePacket, KnowledgeEvidenceResolver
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
    knowledge_evidence_packets: tuple[KnowledgeEvidencePacket, ...] = ()


class CandidateGenerator(Protocol):
    def generate(self, request: GenerationRequest) -> GenerationCandidate: ...


@dataclass(frozen=True)
class AttemptReceipt:
    attempt: int
    context_sha256: str
    candidate_sha256: str
    deterministic_disposition: str
    deterministic_issue_codes: tuple[str, ...]
    semantic_issue_categories: tuple[str, ...]
    verified_callback_queries: tuple[str, ...] = ()
    resolved_knowledge_facts: tuple[str, ...] = ()

    def as_dict(self) -> dict[str, object]:
        return {
            "attempt": self.attempt,
            "context_sha256": self.context_sha256,
            "candidate_sha256": self.candidate_sha256,
            "deterministic_disposition": self.deterministic_disposition,
            "deterministic_issue_codes": list(self.deterministic_issue_codes),
            "semantic_issue_categories": list(self.semantic_issue_categories),
            "verified_callback_queries": list(self.verified_callback_queries),
            "resolved_knowledge_facts": list(self.resolved_knowledge_facts),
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
    knowledge_evidence_packets: tuple[KnowledgeEvidencePacket, ...] = ()

    @property
    def emittable(self) -> bool:
        return self.status == GenerationStatus.EMIT and self.text is not None


def _candidate_hash(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _context_hash(context: SceneContext) -> str:
    """Hash the exact creative/annotation context without storing its prose."""
    payload = json.dumps(
        context.as_dict(include_anti_drift=False),
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
    )
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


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

    _AUTO_RETRIEVE_CODES = frozenset(
        {"EXACT_SOURCE_REQUIRED", "KNOWLEDGE_UNRESOLVED"}
    )

    def __init__(
        self,
        generator: CandidateGenerator,
        validator: DeterministicValidator,
        *,
        annotator: DraftAnnotator | None = None,
        critic: SemanticCritic | None = None,
        evidence_resolver: ExactEvidenceResolver | None = None,
        knowledge_resolver: KnowledgeEvidenceResolver | None = None,
        max_attempts: int = 3,
    ):
        if max_attempts < 1:
            raise ValueError("max_attempts must be >= 1")
        self.generator = generator
        self.validator = validator
        self.annotator = annotator
        self.critic = critic
        self.evidence_resolver = evidence_resolver
        self.knowledge_resolver = knowledge_resolver
        self.max_attempts = max_attempts

    @staticmethod
    def _resolved_fact_labels(
        states: dict[tuple[str, str], KnowledgeState]
    ) -> tuple[str, ...]:
        return tuple(
            sorted(
                f"{entity_id}:{fact_id}={state.value}"
                for (entity_id, fact_id), state in states.items()
            )
        )

    def _receipt(
        self,
        attempt: int,
        runtime_context: SceneContext,
        candidate: GenerationCandidate,
        validation: ValidationReport,
        semantic: SemanticCriticReport | None,
        verified: set[str],
        knowledge_states: dict[tuple[str, str], KnowledgeState],
    ) -> AttemptReceipt:
        return AttemptReceipt(
            attempt=attempt,
            context_sha256=_context_hash(runtime_context),
            candidate_sha256=_candidate_hash(candidate.text),
            deterministic_disposition=validation.disposition.value,
            deterministic_issue_codes=tuple(issue.code for issue in validation.issues),
            semantic_issue_categories=tuple(
                issue.category.value for issue in (semantic.issues if semantic else ())
            ),
            verified_callback_queries=tuple(sorted(verified)),
            resolved_knowledge_facts=self._resolved_fact_labels(knowledge_states),
        )

    @staticmethod
    def _runtime_context(
        base: SceneContext,
        packets: list[KnowledgeEvidencePacket],
    ) -> SceneContext:
        """Expose only deterministically resolved knowledge to later runtime stages."""
        if not packets:
            return base
        assertions = list(base.knowledge.assertions)
        existing = {
            (item.entity_id, item.fact_id, item.state, item.statement)
            for item in assertions
        }
        for packet in packets:
            if not packet.deterministically_resolved or packet.matched_assertion is None:
                continue
            matched = packet.matched_assertion
            item = KnowledgeAssertion(
                fact_id=packet.fact_id,
                entity_id=packet.entity_id,
                state=packet.state,
                statement=packet.query,
                source_path=matched.source_path,
                grounding_sha=matched.grounding_sha,
                precedence=matched.precedence,
            )
            key = (item.entity_id, item.fact_id, item.state, item.statement)
            if key not in existing:
                assertions.append(item)
                existing.add(key)
        return replace(base, knowledge=KnowledgeMatrix(tuple(assertions)))

    def _resolve_exact_callbacks(
        self,
        candidate: GenerationCandidate,
        verified: set[str],
        packets: list[EvidencePacket],
    ) -> tuple[bool, tuple[str, ...]]:
        if self.evidence_resolver is None:
            return False, ()
        feedback: list[str] = []
        unresolved = False
        attempted = False
        for use in candidate.contract.callback_uses:
            if use.query in verified:
                continue
            routed = self.validator.retrieval.route(use.query) if self.validator.retrieval else None
            if routed is None or not routed.exact_source_required:
                continue
            attempted = True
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
        return (attempted and not unresolved), tuple(feedback)

    def _resolve_knowledge(
        self,
        context: SceneContext,
        candidate: GenerationCandidate,
        states: dict[tuple[str, str], KnowledgeState],
        packets: list[KnowledgeEvidencePacket],
    ) -> tuple[bool, tuple[str, ...]]:
        if self.knowledge_resolver is None:
            return False, ()
        feedback: list[str] = []
        unresolved = False
        attempted = False
        for use in candidate.contract.knowledge_uses:
            key = (use.entity_id, use.fact_id)
            if states.get(key, context.knowledge.state(*key)) != KnowledgeState.UNRESOLVED:
                continue
            if not use.query or not use.query.strip():
                unresolved = True
                continue
            attempted = True
            packet = self.knowledge_resolver.resolve(
                context,
                entity_id=use.entity_id,
                fact_id=use.fact_id,
                query=use.query,
            )
            packets.append(packet)
            if not packet.deterministically_resolved:
                unresolved = True
                continue
            states[key] = packet.state
            if packet.state == KnowledgeState.KNOWN:
                feedback.append(
                    f"KNOWLEDGE_RESOLVED_KNOWN: {use.entity_id} already knows "
                    f"{use.query}. Preserve familiarity; do not re-ask or rediscover it."
                )
            elif packet.state == KnowledgeState.UNKNOWN:
                feedback.append(
                    f"KNOWLEDGE_RESOLVED_UNKNOWN: {use.entity_id} does not know "
                    f"{use.query}. Remove the leaked use or establish disclosure in-story."
                )
        return (attempted and not unresolved), tuple(feedback)

    def run(self, context: SceneContext, user_input: str) -> GenerationOutcome:
        feedback: tuple[str, ...] = ()
        receipts: list[AttemptReceipt] = []
        evidence_packets: list[EvidencePacket] = []
        knowledge_evidence_packets: list[KnowledgeEvidencePacket] = []
        verified_callback_queries: set[str] = set()
        resolved_knowledge_states: dict[tuple[str, str], KnowledgeState] = {}
        last_validation: ValidationReport | None = None
        last_semantic: SemanticCriticReport | None = None

        for attempt in range(1, self.max_attempts + 1):
            runtime_context = self._runtime_context(context, knowledge_evidence_packets)
            candidate = self.generator.generate(
                GenerationRequest(
                    user_input=user_input,
                    context=runtime_context,
                    attempt=attempt,
                    feedback=feedback,
                    evidence_packets=tuple(evidence_packets),
                    knowledge_evidence_packets=tuple(knowledge_evidence_packets),
                )
            )

            if self.annotator is not None:
                try:
                    independent_contract = self.annotator.annotate(
                        runtime_context,
                        user_input,
                        candidate.text,
                        tuple(evidence_packets),
                        tuple(knowledge_evidence_packets),
                    )
                except (AnnotationError, ValueError, TypeError) as exc:
                    validation = _annotation_failure(
                        f"Independent draft annotation failed: {exc}"
                    )
                    last_validation = validation
                    receipts.append(
                        self._receipt(
                            attempt,
                            runtime_context,
                            candidate,
                            validation,
                            None,
                            verified_callback_queries,
                            resolved_knowledge_states,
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
                        knowledge_evidence_packets=tuple(knowledge_evidence_packets),
                    )
                candidate = GenerationCandidate(candidate.text, independent_contract)

            validation = self.validator.validate(
                candidate.contract,
                verified_callback_queries=verified_callback_queries,
                resolved_knowledge_states=resolved_knowledge_states,
            )
            last_validation = validation

            if validation.disposition == ValidationDisposition.RETRIEVE:
                receipts.append(
                    self._receipt(
                        attempt,
                        runtime_context,
                        candidate,
                        validation,
                        None,
                        verified_callback_queries,
                        resolved_knowledge_states,
                    )
                )
                codes = {issue.code for issue in validation.issues}
                unsupported = codes - self._AUTO_RETRIEVE_CODES
                retrieval_feedback: list[str] = []
                resolved = not unsupported

                if "EXACT_SOURCE_REQUIRED" in codes:
                    exact_ok, exact_feedback = self._resolve_exact_callbacks(
                        candidate, verified_callback_queries, evidence_packets
                    )
                    resolved = resolved and exact_ok
                    retrieval_feedback.extend(exact_feedback)

                if "KNOWLEDGE_UNRESOLVED" in codes:
                    knowledge_ok, knowledge_feedback = self._resolve_knowledge(
                        runtime_context,
                        candidate,
                        resolved_knowledge_states,
                        knowledge_evidence_packets,
                    )
                    resolved = resolved and knowledge_ok
                    retrieval_feedback.extend(knowledge_feedback)

                if resolved and retrieval_feedback and attempt < self.max_attempts:
                    feedback = tuple(retrieval_feedback)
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
                    knowledge_evidence_packets=tuple(knowledge_evidence_packets),
                )

            if validation.disposition == ValidationDisposition.BLOCK:
                receipts.append(
                    self._receipt(
                        attempt,
                        runtime_context,
                        candidate,
                        validation,
                        None,
                        verified_callback_queries,
                        resolved_knowledge_states,
                    )
                )
                feedback = _deterministic_feedback(validation)
                continue

            semantic = (
                self.critic.review(runtime_context, candidate)
                if self.critic is not None
                else SemanticCriticReport()
            )
            last_semantic = semantic
            receipts.append(
                self._receipt(
                    attempt,
                    runtime_context,
                    candidate,
                    validation,
                    semantic,
                    verified_callback_queries,
                    resolved_knowledge_states,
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
                knowledge_evidence_packets=tuple(knowledge_evidence_packets),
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
            knowledge_evidence_packets=tuple(knowledge_evidence_packets),
        )
