"""End-to-end assembly of one pinned Pathweave continuity runtime session."""
from __future__ import annotations

from dataclasses import dataclass

from .canon import CanonAccess
from .context import SceneContext, SceneContextCompiler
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
    """A fully assembled, read-only generation runtime pinned to one canon snapshot."""

    canon: CanonAccess
    context: SceneContext
    identity_graph: IdentityGraph
    router: RetrievalRouter
    validator: DeterministicValidator
    orchestrator: GenerationOrchestrator

    @classmethod
    def build(
        cls,
        canon: CanonAccess,
        dispatcher: ModelDispatcher,
        *,
        max_attempts: int = 3,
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
        )

    def run(self, user_input: str) -> GenerationOutcome:
        return self.orchestrator.run(self.context, user_input)
