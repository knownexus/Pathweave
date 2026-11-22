"""Provider-neutral prompt adapters for Pathweave generation, annotation and review."""
from __future__ import annotations

from dataclasses import dataclass
import json
from typing import Callable, Protocol

from .annotation import JsonDraftAnnotator
from .critic_json import JsonSemanticCritic
from .generation import GenerationCandidate, GenerationRequest
from .validation import DraftContract


class ModelAdapterError(RuntimeError):
    pass


class ModelDispatcher(Protocol):
    """External model bridge: purpose identifies the host-selected model role."""

    def __call__(self, purpose: str, prompt: str) -> str: ...


def _runtime_rules_ready(request: GenerationRequest) -> bool:
    bundle = request.context.runtime_rules
    authorities = {source.authority for source in bundle.sources}
    required = {"project_session_rules", "core_roleplay_rules"}
    if request.context.canon_id == "ASCENDANT":
        required.add("communication_knowledge_invariants")
    return bundle.complete and required.issubset(authorities)


def generation_payload(request: GenerationRequest) -> dict[str, object]:
    if not _runtime_rules_ready(request):
        raise ModelAdapterError(
            "refusing narrative generation because mandatory runtime rules are incomplete"
        )
    return {
        "task": "Continue the Pathweave roleplay from the exact supplied endpoint.",
        "rules": [
            "Return only the user-visible roleplay reply; no analysis, JSON, audit notes or source citations.",
            "Treat runtime_context as pinned authority for this generation attempt.",
            "When present, runtime_context.current_state is the full pinned current save-state. Preserve its exact endpoint, active objects/statuses, knowledge boundaries, open threads and resume instruction unless later session-tail input explicitly changes them.",
            "runtime_context.session_tail is the recent live conversation in chronological order. Later user corrections/instructions in that tail control the session facts they explicitly change; OOC text remains OOC and never becomes an in-story event.",
            "Follow runtime_context.runtime_rules exactly, including scripted dialogue, player agency, Vex/channel rendering and knowledge boundaries.",
            "Preserve established identity, relationship familiarity, personality, competence and known facts; do not re-ask or rediscover them without an in-story reason.",
            "Do not invent hidden knowledge, shared history, consent, permissions, mechanics or callbacks.",
            "Phill remains player-controlled for meaningful choices. Brief low-stakes connective Phill dialogue/actions are allowed only where the supplied rules allow them.",
            "Treat feedback as mandatory correction for this retry, not dialogue or story content.",
            "Verified callback evidence and knowledge evidence are retrieval support only; preserve their guards and uncertainty.",
            "If the scene reaches a meaningful Phill decision point, stop before deciding it for him.",
        ],
        # The full source excerpts already contain every anti-drift sentence. Do
        # not repeat those same negative lines in separate anti_drift arrays for
        # the creative model; the canonical/debug context and semantic critic
        # retain them as a highlighted review layer.
        "runtime_context": request.context.as_dict(include_anti_drift=False),
        "user_input": request.user_input,
        "attempt": request.attempt,
        "feedback": list(request.feedback),
        "verified_callback_evidence": [
            packet.as_dict() for packet in request.evidence_packets
        ],
        "knowledge_evidence": [
            packet.as_dict() for packet in request.knowledge_evidence_packets
        ],
    }


def generation_prompt(request: GenerationRequest) -> str:
    return json.dumps(
        generation_payload(request),
        ensure_ascii=False,
        separators=(",", ":"),
    )


class ModelCandidateGenerator:
    """Candidate generator backed by a purpose-aware external model dispatcher."""

    def __init__(self, dispatcher: ModelDispatcher):
        self.dispatcher = dispatcher

    def generate(self, request: GenerationRequest) -> GenerationCandidate:
        text = self.dispatcher("generate", generation_prompt(request))
        if not isinstance(text, str) or not text.strip():
            raise ModelAdapterError("generator model returned empty/non-text output")
        return GenerationCandidate(text=text.strip(), contract=DraftContract())


@dataclass(frozen=True)
class ModelRuntimeAdapter:
    """Compose all three model-facing roles around one injected dispatcher."""

    dispatcher: ModelDispatcher

    @property
    def generator(self) -> ModelCandidateGenerator:
        return ModelCandidateGenerator(self.dispatcher)

    @property
    def annotator(self) -> JsonDraftAnnotator:
        return JsonDraftAnnotator(
            lambda prompt: self.dispatcher("annotate", prompt)
        )

    @property
    def critic(self) -> JsonSemanticCritic:
        return JsonSemanticCritic(
            lambda prompt: self.dispatcher("critic", prompt)
        )


def callable_dispatcher(
    *,
    generate: Callable[[str], str],
    annotate: Callable[[str], str],
    critic: Callable[[str], str],
    extract_history: Callable[[str], str] | None = None,
    critique_history: Callable[[str], str] | None = None,
) -> ModelDispatcher:
    """Adapt three ordinary prompt->text callables to the purpose-aware protocol."""

    def dispatch(purpose: str, prompt: str) -> str:
        if purpose == "generate":
            return generate(prompt)
        if purpose == "annotate":
            return annotate(prompt)
        if purpose == "critic":
            return critic(prompt)
        if purpose == "extract_history" and extract_history is not None:
            return extract_history(prompt)
        if purpose == "critique_history" and critique_history is not None:
            return critique_history(prompt)
        raise ModelAdapterError(f"unsupported model purpose: {purpose}")

    return dispatch