"""End-to-end assembly of one pinned Pathweave continuity runtime session."""
from __future__ import annotations

from dataclasses import dataclass, field, replace

from .canon import CanonAccess
from .context import SceneContext, SceneContextCompiler, SessionTurn
from .entities import IdentityGraph
from .evidence import ExactEvidenceResolver
from .generation import GenerationOrchestrator, GenerationOutcome
from .knowledge_retrieval import KnowledgeEvidenceResolver
from .model_adapter import ModelDispatcher, ModelRuntimeAdapter
from .retrieval import RetrievalRouter
from .validation import DeterministicValidator


class RuntimeAssemblyError(RuntimeError):
    pass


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
