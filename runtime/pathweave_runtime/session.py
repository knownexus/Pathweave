"""End-to-end assembly and grounding guards for Pathweave continuity sessions."""
from __future__ import annotations

from dataclasses import dataclass, field, replace

from .canon import CanonAccess
from .context import SceneContext, SceneContextCompiler, SessionTurn
from .context_invariants import validate_scene_context
from .entities import IdentityGraph
from .evidence import ExactEvidenceResolver
from .generation import GenerationOrchestrator, GenerationOutcome, GenerationStatus
from .knowledge_retrieval import KnowledgeEvidenceResolver
from .model_adapter import ModelDispatcher, ModelRuntimeAdapter
from .retrieval import RetrievalRouter
from .validation import DeterministicValidator


class RuntimeAssemblyError(RuntimeError):
    pass


class RegroundRequired(RuntimeError):
    """Raised before generation when the live session must rebuild its context."""


@dataclass
class PathweaveRuntime:
    """A pinned runtime plus a bounded recent live-conversation tail."""

    canon: CanonAccess
    context: SceneContext
    identity_graph: IdentityGraph
    router: RetrievalRouter
    validator: DeterministicValidator
    orchestrator: GenerationOrchestrator
    tail_messages: int = 40
    history: list[SessionTurn] = field(default_factory=list)

    def __post_init__(self) -> None:
        if self.tail_messages < 1:
            raise ValueError("tail_messages must be >= 1")

    @classmethod
    def build(
        cls,
        canon: CanonAccess,
        dispatcher: ModelDispatcher,
        *,
        max_attempts: int = 3,
        tail_messages: int = 40,
    ) -> "PathweaveRuntime":
        compiler = SceneContextCompiler(canon)
        context = compiler.compile()
        if not context.runtime_rules.complete:
            raise RuntimeAssemblyError(
                "mandatory runtime-rule bundle is incomplete at the pinned snapshot"
            )

        identity_graph = compiler.identity_graph()
        invariant_report = validate_scene_context(context, identity_graph)
        if not invariant_report.passed:
            summary = "; ".join(
                f"{item.code}: {item.message}" for item in invariant_report.issues
            )
            raise RuntimeAssemblyError(
                "compiled scene context failed structural invariants: " + summary
            )

        router = RetrievalRouter(canon)
        validator = DeterministicValidator(
            identity_graph,
            context.knowledge,
            retrieval=router,
            mechanics=context.mechanics,
        )
        exact_evidence = ExactEvidenceResolver(canon, router)
        knowledge_evidence = KnowledgeEvidenceResolver(
            retrieval=router,
            exact_evidence=exact_evidence,
        )
        adapter = ModelRuntimeAdapter(dispatcher)
        orchestrator = GenerationOrchestrator(
            adapter.generator,
            validator,
            annotator=adapter.annotator,
            critic=adapter.critic,
            evidence_resolver=exact_evidence,
            knowledge_resolver=knowledge_evidence,
            max_attempts=max_attempts,
        )
        return cls(
            canon=canon,
            context=context,
            identity_graph=identity_graph,
            router=router,
            validator=validator,
            orchestrator=orchestrator,
            tail_messages=tail_messages,
        )

    @property
    def recent_history(self) -> tuple[SessionTurn, ...]:
        return tuple(self.history[-self.tail_messages :])

    def clear_history(self) -> None:
        self.history.clear()

    def _context_for_turn(self, user_input: str) -> SceneContext:
        user_turn = SessionTurn("user", user_input)
        prior_limit = max(0, self.tail_messages - 1)
        prior = self.history[-prior_limit:] if prior_limit else []
        return replace(
            self.context,
            session_tail=tuple((*prior, user_turn)),
        )

    def _record_outcome(self, user_input: str, outcome: GenerationOutcome) -> None:
        self.history.append(SessionTurn("user", user_input))
        if outcome.emittable and outcome.text is not None:
            self.history.append(SessionTurn("assistant", outcome.text))
        if len(self.history) > self.tail_messages:
            del self.history[: len(self.history) - self.tail_messages]

    def run(self, user_input: str) -> GenerationOutcome:
        if not isinstance(user_input, str) or not user_input.strip():
            raise ValueError("user input must be non-empty")
        turn_context = self._context_for_turn(user_input)
        outcome = self.orchestrator.run(turn_context, user_input)
        self._record_outcome(user_input, outcome)
        return outcome


@dataclass(frozen=True)
class SessionRefreshReceipt:
    old_sha: str
    new_sha: str
    changed_sha: bool
    reason: str
    old_location: str | None
    new_location: str | None
    preserved_turns: int

    def as_dict(self) -> dict[str, object]:
        return {
            "old_sha": self.old_sha,
            "new_sha": self.new_sha,
            "changed_sha": self.changed_sha,
            "reason": self.reason,
            "old_location": self.old_location,
            "new_location": self.new_location,
            "preserved_turns": self.preserved_turns,
        }


@dataclass
class PathweaveSession:
    """Multi-turn guard that requires periodic and boundary-triggered re-grounding.

    Live-GitHub verification remains a host responsibility. `refresh` accepts an
    already-verified CanonAccess, atomically rebuilds the pinned runtime, and keeps
    the bounded live conversation tail so unsynced local turns are not discarded.
    A same-SHA refresh is valid when the purpose is to re-read relevant authority.
    """

    dispatcher: ModelDispatcher
    runtime: PathweaveRuntime
    max_attempts: int = 3
    reground_interval: int = 16
    turns_since_grounding: int = 0
    boundary_reason: str | None = None

    def __post_init__(self) -> None:
        if self.reground_interval < 1:
            raise ValueError("reground_interval must be >= 1")

    @classmethod
    def build(
        cls,
        canon: CanonAccess,
        dispatcher: ModelDispatcher,
        *,
        max_attempts: int = 3,
        tail_messages: int = 40,
        reground_interval: int = 16,
    ) -> "PathweaveSession":
        return cls(
            dispatcher=dispatcher,
            runtime=PathweaveRuntime.build(
                canon,
                dispatcher,
                max_attempts=max_attempts,
                tail_messages=tail_messages,
            ),
            max_attempts=max_attempts,
            reground_interval=reground_interval,
        )

    @property
    def grounding_sha(self) -> str:
        return self.runtime.context.grounding_sha

    @property
    def reground_due(self) -> bool:
        return (
            self.boundary_reason is not None
            or self.turns_since_grounding >= self.reground_interval
        )

    def mark_scene_boundary(self, reason: str = "major scene/location boundary") -> None:
        if not isinstance(reason, str):
            raise ValueError("scene-boundary reason must be a string")
        self.boundary_reason = reason.strip() or "major scene/location boundary"

    def refresh(
        self,
        canon: CanonAccess,
        *,
        reason: str = "periodic re-ground",
        preserve_history: bool = True,
    ) -> SessionRefreshReceipt:
        old_runtime = self.runtime
        old_history = old_runtime.recent_history

        # Build first. If authority/rules are incomplete, the last known-good
        # runtime remains untouched and no live turn is lost.
        new_runtime = PathweaveRuntime.build(
            canon,
            self.dispatcher,
            max_attempts=self.max_attempts,
            tail_messages=old_runtime.tail_messages,
        )
        if preserve_history:
            new_runtime.history.extend(old_history[-new_runtime.tail_messages :])

        self.runtime = new_runtime
        self.turns_since_grounding = 0
        self.boundary_reason = None
        return SessionRefreshReceipt(
            old_sha=old_runtime.context.grounding_sha,
            new_sha=new_runtime.context.grounding_sha,
            changed_sha=(
                old_runtime.context.grounding_sha != new_runtime.context.grounding_sha
            ),
            reason=reason,
            old_location=old_runtime.context.location,
            new_location=new_runtime.context.location,
            preserved_turns=len(new_runtime.recent_history),
        )

    def run(self, user_input: str) -> GenerationOutcome:
        if self.reground_due:
            reason = self.boundary_reason or (
                f"periodic re-ground required after {self.turns_since_grounding} emitted turns"
            )
            raise RegroundRequired(reason)
        outcome = self.runtime.run(user_input)
        if outcome.status == GenerationStatus.EMIT:
            self.turns_since_grounding += 1
        return outcome
