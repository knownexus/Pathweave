"""Deterministic continuity validation contracts.

This module validates structured sidecar claims produced alongside narrative text.
It intentionally does not pretend that regular expressions can fully understand
free-form prose; semantic draft inspection belongs to the later critic layer.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import AbstractSet, Mapping

from .entities import IdentityGraph, IdentityResolutionError
from .knowledge import KnowledgeMatrix, KnowledgeState
from .mechanics import MechanicalStatus, MechanicsRegistry, normalize_mechanical_value
from .retrieval import RetrievalRouter


class ValidationDisposition(str, Enum):
    PASS = "PASS"
    RETRIEVE = "RETRIEVE"
    BLOCK = "BLOCK"


class PlayerActionKind(str, Enum):
    LOW_STAKES_DIALOGUE = "LOW_STAKES_DIALOGUE"
    LOW_STAKES_ACTION = "LOW_STAKES_ACTION"
    INNER_THOUGHT = "INNER_THOUGHT"
    MEANINGFUL_DECISION = "MEANINGFUL_DECISION"
    STANCE_OR_BOUNDARY_CHANGE = "STANCE_OR_BOUNDARY_CHANGE"
    EMOTIONAL_DECLARATION = "EMOTIONAL_DECLARATION"
    CONSENT = "CONSENT"
    COMMITMENT = "COMMITMENT"
    SECRET_DISCLOSURE = "SECRET_DISCLOSURE"
    MAJOR_COMBAT_OR_RISK = "MAJOR_COMBAT_OR_RISK"
    IMPORTANT_MECHANICS_OR_EQUIPMENT = "IMPORTANT_MECHANICS_OR_EQUIPMENT"
    RETCON = "RETCON"


_PROTECTED_PLAYER_ACTIONS = frozenset(
    kind
    for kind in PlayerActionKind
    if kind not in {PlayerActionKind.LOW_STAKES_DIALOGUE, PlayerActionKind.LOW_STAKES_ACTION}
)


@dataclass(frozen=True)
class IdentityAssertion:
    label: str
    asserted_entity_id: str
    scope: str | None = None


@dataclass(frozen=True)
class KnowledgeUse:
    entity_id: str
    fact_id: str
    # Human-readable retrieval target used only when the fact id is unresolved.
    # This is a query, not a candidate-supplied claim about the answer.
    query: str | None = None


@dataclass(frozen=True)
class CallbackUse:
    query: str
    # Legacy compatibility only. Candidate-supplied verification is never trusted;
    # only runtime-registered verified_callback_queries can satisfy the validator.
    exact_source_verified: bool = False


@dataclass(frozen=True)
class MechanicalAssertion:
    entity_id: str
    field: str
    asserted_value: object
    require_current: bool = True


@dataclass(frozen=True)
class PlayerAgencyAction:
    actor_entity_id: str
    kind: PlayerActionKind
    user_supplied: bool = False


@dataclass(frozen=True)
class DraftContract:
    identity_assertions: tuple[IdentityAssertion, ...] = ()
    knowledge_uses: tuple[KnowledgeUse, ...] = ()
    callback_uses: tuple[CallbackUse, ...] = ()
    mechanical_assertions: tuple[MechanicalAssertion, ...] = ()
    player_actions: tuple[PlayerAgencyAction, ...] = ()


@dataclass(frozen=True)
class ValidationIssue:
    code: str
    disposition: ValidationDisposition
    message: str
    subject: str | None = None

    def as_dict(self) -> dict[str, str | None]:
        return {
            "code": self.code,
            "disposition": self.disposition.value,
            "message": self.message,
            "subject": self.subject,
        }


@dataclass(frozen=True)
class ValidationReport:
    disposition: ValidationDisposition
    issues: tuple[ValidationIssue, ...]

    @property
    def emittable(self) -> bool:
        return self.disposition == ValidationDisposition.PASS

    @property
    def requires_retrieval(self) -> bool:
        return self.disposition == ValidationDisposition.RETRIEVE

    def as_dict(self) -> dict[str, object]:
        return {
            "disposition": self.disposition.value,
            "emittable": self.emittable,
            "requires_retrieval": self.requires_retrieval,
            "issues": [issue.as_dict() for issue in self.issues],
        }


def _overall(issues: list[ValidationIssue]) -> ValidationDisposition:
    if any(issue.disposition == ValidationDisposition.BLOCK for issue in issues):
        return ValidationDisposition.BLOCK
    if any(issue.disposition == ValidationDisposition.RETRIEVE for issue in issues):
        return ValidationDisposition.RETRIEVE
    return ValidationDisposition.PASS


class DeterministicValidator:
    def __init__(
        self,
        identity_graph: IdentityGraph,
        knowledge: KnowledgeMatrix,
        retrieval: RetrievalRouter | None = None,
        mechanics: MechanicsRegistry | None = None,
        *,
        player_entity_id: str = "PHILL",
    ):
        self.identity_graph = identity_graph
        self.knowledge = knowledge
        self.retrieval = retrieval
        self.mechanics = mechanics
        self.player_entity_id = player_entity_id

    def _validate_identity(self, assertion: IdentityAssertion) -> ValidationIssue | None:
        try:
            resolved = self.identity_graph.person_id(assertion.label, scope=assertion.scope)
        except IdentityResolutionError:
            return ValidationIssue(
                code="IDENTITY_UNRESOLVED",
                disposition=ValidationDisposition.RETRIEVE,
                message=(
                    f"Identity label {assertion.label!r} cannot be resolved in the "
                    "declared scope; retrieve identity authority before emission."
                ),
                subject=assertion.label,
            )
        if resolved != assertion.asserted_entity_id:
            return ValidationIssue(
                code="IDENTITY_MISMATCH",
                disposition=ValidationDisposition.BLOCK,
                message=(
                    f"{assertion.label!r} resolves to {resolved}, not "
                    f"{assertion.asserted_entity_id}."
                ),
                subject=assertion.label,
            )
        return None

    def _validate_knowledge(
        self,
        use: KnowledgeUse,
        resolved_knowledge_states: Mapping[tuple[str, str], KnowledgeState],
    ) -> ValidationIssue | None:
        key = (use.entity_id, use.fact_id)
        state = resolved_knowledge_states.get(key, self.knowledge.state(*key))
        if state == KnowledgeState.KNOWN:
            return None
        if state == KnowledgeState.UNKNOWN:
            return ValidationIssue(
                code="KNOWLEDGE_LEAK",
                disposition=ValidationDisposition.BLOCK,
                message=f"{use.entity_id} is explicitly marked UNKNOWN for {use.fact_id}.",
                subject=f"{use.entity_id}:{use.fact_id}",
            )
        suffix = (
            f" Retrieval query: {use.query!r}." if use.query and use.query.strip() else ""
        )
        return ValidationIssue(
            code="KNOWLEDGE_UNRESOLVED",
            disposition=ValidationDisposition.RETRIEVE,
            message=(
                f"Knowledge state for {use.entity_id}:{use.fact_id} is unresolved; "
                "retrieve supporting disclosure/participant evidence before emission."
                + suffix
            ),
            subject=f"{use.entity_id}:{use.fact_id}",
        )

    def _validate_callback(
        self,
        use: CallbackUse,
        verified_callback_queries: AbstractSet[str],
    ) -> tuple[ValidationIssue, ...]:
        if self.retrieval is None:
            return (
                ValidationIssue(
                    code="CALLBACK_ROUTER_UNAVAILABLE",
                    disposition=ValidationDisposition.RETRIEVE,
                    message="Callback use requires a retrieval router before emission.",
                    subject=use.query,
                ),
            )
        result = self.retrieval.route(use.query)
        if not result.provenance_routes and not result.callback_chunks:
            return (
                ValidationIssue(
                    code="CALLBACK_UNROUTED",
                    disposition=ValidationDisposition.RETRIEVE,
                    message=(
                        "No callback/provenance route was found; do not invent the "
                        "historical event from model memory."
                    ),
                    subject=use.query,
                ),
            )
        verified = use.query in verified_callback_queries
        if result.exact_source_required and not verified:
            return (
                ValidationIssue(
                    code="EXACT_SOURCE_REQUIRED",
                    disposition=ValidationDisposition.RETRIEVE,
                    message=(
                        "The routed callback is privacy/consent/mechanics/relationship "
                        "sensitive and requires runtime-verified exact-source evidence."
                    ),
                    subject=use.query,
                ),
            )
        return ()

    def _validate_mechanics(self, assertion: MechanicalAssertion) -> ValidationIssue | None:
        subject = f"{assertion.entity_id}:{assertion.field}"
        if self.mechanics is None:
            return ValidationIssue(
                code="MECHANICS_UNAVAILABLE",
                disposition=ValidationDisposition.RETRIEVE,
                message="Mechanical assertions require the current stat-sheet registry.",
                subject=subject,
            )
        fact = self.mechanics.fact(assertion.entity_id, assertion.field)
        if fact is None or fact.status == MechanicalStatus.UNRESOLVED:
            return ValidationIssue(
                code="MECHANIC_UNRESOLVED",
                disposition=ValidationDisposition.RETRIEVE,
                message=(
                    f"No explicit resolved mechanical fact exists for {subject}; "
                    "do not calculate or invent one."
                ),
                subject=subject,
            )
        if assertion.require_current and fact.status == MechanicalStatus.SNAPSHOT:
            return ValidationIssue(
                code="STALE_MECHANIC_USED_AS_CURRENT",
                disposition=ValidationDisposition.BLOCK,
                message=(
                    f"{subject} is explicitly a historical/snapshot value and cannot "
                    "be presented as current."
                ),
                subject=subject,
            )
        if normalize_mechanical_value(assertion.asserted_value) != normalize_mechanical_value(fact.value):
            return ValidationIssue(
                code="MECHANIC_MISMATCH",
                disposition=ValidationDisposition.BLOCK,
                message=(
                    f"Mechanical assertion for {subject} does not match the explicit "
                    "authoritative value."
                ),
                subject=subject,
            )
        return None

    def _validate_player_action(self, action: PlayerAgencyAction) -> ValidationIssue | None:
        if action.actor_entity_id != self.player_entity_id:
            return None
        if action.kind not in _PROTECTED_PLAYER_ACTIONS or action.user_supplied:
            return None
        return ValidationIssue(
            code="PLAYER_AGENCY_VIOLATION",
            disposition=ValidationDisposition.BLOCK,
            message=(
                f"Generated {action.kind.value} for player-controlled "
                f"{self.player_entity_id}; this choice must come from the user."
            ),
            subject=f"{action.actor_entity_id}:{action.kind.value}",
        )

    def validate(
        self,
        contract: DraftContract,
        *,
        verified_callback_queries: AbstractSet[str] = frozenset(),
        resolved_knowledge_states: Mapping[
            tuple[str, str], KnowledgeState
        ] | None = None,
    ) -> ValidationReport:
        issues: list[ValidationIssue] = []
        knowledge_states = resolved_knowledge_states or {}
        for assertion in contract.identity_assertions:
            issue = self._validate_identity(assertion)
            if issue is not None:
                issues.append(issue)
        for use in contract.knowledge_uses:
            issue = self._validate_knowledge(use, knowledge_states)
            if issue is not None:
                issues.append(issue)
        for use in contract.callback_uses:
            issues.extend(self._validate_callback(use, verified_callback_queries))
        for assertion in contract.mechanical_assertions:
            issue = self._validate_mechanics(assertion)
            if issue is not None:
                issues.append(issue)
        for action in contract.player_actions:
            issue = self._validate_player_action(action)
            if issue is not None:
                issues.append(issue)
        return ValidationReport(disposition=_overall(issues), issues=tuple(issues))
