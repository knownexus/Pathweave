"""Independent draft annotation for deterministic continuity validation."""
from __future__ import annotations

import hashlib
import json
import re
from typing import Callable, Protocol, TYPE_CHECKING

from .evidence import EvidencePacket
from .knowledge_retrieval import KnowledgeEvidencePacket
from .validation import (
    CallbackUse,
    DraftContract,
    IdentityAssertion,
    KnowledgeUse,
    MechanicalAssertion,
    PlayerActionKind,
    PlayerAgencyAction,
)

if TYPE_CHECKING:
    from .context import SceneContext


class AnnotationError(ValueError):
    pass


class DraftAnnotator(Protocol):
    def annotate(
        self,
        context: "SceneContext",
        user_input: str,
        draft_text: str,
        evidence_packets: tuple[EvidencePacket, ...] = (),
        knowledge_evidence_packets: tuple[KnowledgeEvidencePacket, ...] = (),
    ) -> DraftContract: ...


def annotation_prompt(
    context: "SceneContext",
    user_input: str,
    draft_text: str,
    evidence_packets: tuple[EvidencePacket, ...] = (),
    knowledge_evidence_packets: tuple[KnowledgeEvidencePacket, ...] = (),
) -> str:
    payload = {
        "task": "Extract continuity-relevant claims from a Pathweave draft. Do not judge whether they are correct.",
        "rules": [
            "Return strict JSON only.",
            "Inventory every identity claim/usage where an alias or personhood distinction matters.",
            "Inventory every canon fact the speaking/acting character must know for the draft to make sense.",
            "For each knowledge use, always provide a concise retrieval query describing the fact. Reuse an existing runtime fact_id when one clearly matches; otherwise set fact_id to null and let the runtime derive one.",
            "Inventory every historical callback the draft uses or relies on.",
            "Inventory every explicit mechanical value/state asserted by the draft.",
            "For mechanical assertions, when runtime_context.mechanics.facts contains a fact that clearly matches the asserted concept, use that fact's exact field label rather than inventing a synonym or broader field name.",
            "Inventory assistant-introduced Phill actions in protected categories. Do not mark a protected action user-supplied merely because it would be plausible.",
            "For a protected Phill action that directly reflects the current user's own in-story action or decision, user_evidence may contain only an exact verbatim substring from user_input that supplies that action. A boolean user_supplied claim is not trusted by itself.",
            "Text inside ((double parentheses)) is OOC and cannot authorize an in-story protected action; user_evidence must match outside those spans.",
            "Do not claim source verification or knowledge resolution. The runtime decides both.",
            "Do not omit a claim because it would fail validation.",
        ],
        "schema": {
            "identity_assertions": [{"label": "string", "entity_id": "string", "scope": "string|null"}],
            "knowledge_uses": [{"entity_id": "string", "fact_id": "string|null", "query": "string"}],
            "callback_uses": [{"query": "string"}],
            "mechanical_assertions": [{"entity_id": "string", "field": "string", "asserted_value": "scalar", "require_current": "bool"}],
            "player_actions": [{
                "actor_entity_id": "string",
                "kind": [kind.value for kind in PlayerActionKind],
                "user_evidence": "string|null",
            }],
        },
        # Anti-drift sentences already remain inside the supplied source excerpts.
        # Claim extraction does not need the duplicated highlight arrays used by
        # the semantic critic.
        "runtime_context": context.as_dict(include_anti_drift=False),
        "user_input": user_input,
        "draft_text": draft_text,
        "verified_callback_evidence": [packet.as_dict() for packet in evidence_packets],
        "knowledge_evidence": [packet.as_dict() for packet in knowledge_evidence_packets],
    }
    return json.dumps(payload, ensure_ascii=False, separators=(",", ":"))


def _list(payload: dict[str, object], name: str) -> list[object]:
    value = payload.get(name, [])
    if not isinstance(value, list):
        raise AnnotationError(f"{name} must be an array")
    return value


def _object(value: object, name: str) -> dict[str, object]:
    if not isinstance(value, dict):
        raise AnnotationError(f"{name} entry must be an object")
    return value


def _string(value: object, name: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise AnnotationError(f"{name} must be a non-empty string")
    return value.strip()


def _knowledge_query_id(entity_id: str, query: str) -> str:
    normalized = re.sub(r"\s+", " ", query.casefold()).strip()
    payload = f"{entity_id.casefold()}|{normalized}".encode("utf-8")
    return "KQ-" + hashlib.sha256(payload).hexdigest()[:12].upper()


def _without_ooc(text: str) -> str:
    """Remove `((...))` OOC spans conservatively, including nested spans.

    Unclosed OOC removes the remainder of the turn rather than risking treating
    control text as in-story authorization.
    """
    kept: list[str] = []
    depth = 0
    index = 0
    while index < len(text):
        if text.startswith("((", index):
            depth += 1
            index += 2
            continue
        if text.startswith("))", index) and depth:
            depth -= 1
            index += 2
            continue
        if depth == 0:
            kept.append(text[index])
        index += 1
    return "".join(kept)


def _user_evidence_verified(raw: object, user_input: str | None) -> bool:
    if not isinstance(raw, str) or not raw.strip() or user_input is None:
        return False
    evidence = raw.strip()
    return evidence in _without_ooc(user_input)


def parse_annotation(text: str, *, user_input: str | None = None) -> DraftContract:
    try:
        payload = json.loads(text)
    except (TypeError, json.JSONDecodeError) as exc:
        raise AnnotationError("annotator returned malformed JSON") from exc
    if not isinstance(payload, dict):
        raise AnnotationError("annotator response must be an object")

    identities = []
    for raw in _list(payload, "identity_assertions"):
        item = _object(raw, "identity_assertions")
        scope = item.get("scope")
        if scope is not None and not isinstance(scope, str):
            raise AnnotationError("identity scope must be string or null")
        identities.append(
            IdentityAssertion(
                label=_string(item.get("label"), "identity label"),
                asserted_entity_id=_string(item.get("entity_id"), "identity entity_id"),
                scope=scope.strip() if isinstance(scope, str) and scope.strip() else None,
            )
        )

    knowledge = []
    for raw in _list(payload, "knowledge_uses"):
        item = _object(raw, "knowledge_uses")
        entity_id = _string(item.get("entity_id"), "knowledge entity_id")
        query = _string(item.get("query"), "knowledge query")
        raw_fact_id = item.get("fact_id")
        if raw_fact_id is None:
            fact_id = _knowledge_query_id(entity_id, query)
        else:
            fact_id = _string(raw_fact_id, "knowledge fact_id")
        knowledge.append(
            KnowledgeUse(entity_id=entity_id, fact_id=fact_id, query=query)
        )

    callbacks = []
    for raw in _list(payload, "callback_uses"):
        item = _object(raw, "callback_uses")
        callbacks.append(CallbackUse(query=_string(item.get("query"), "callback query")))

    mechanics = []
    for raw in _list(payload, "mechanical_assertions"):
        item = _object(raw, "mechanical_assertions")
        require_current = item.get("require_current", True)
        if not isinstance(require_current, bool):
            raise AnnotationError("mechanical require_current must be boolean")
        asserted = item.get("asserted_value")
        if asserted is None or isinstance(asserted, (dict, list)):
            raise AnnotationError("mechanical asserted_value must be scalar")
        mechanics.append(
            MechanicalAssertion(
                entity_id=_string(item.get("entity_id"), "mechanical entity_id"),
                field=_string(item.get("field"), "mechanical field"),
                asserted_value=asserted,
                require_current=require_current,
            )
        )

    actions = []
    for raw in _list(payload, "player_actions"):
        item = _object(raw, "player_actions")
        try:
            kind = PlayerActionKind(_string(item.get("kind"), "player action kind"))
        except ValueError as exc:
            raise AnnotationError("unsupported player action kind") from exc
        actions.append(
            PlayerAgencyAction(
                actor_entity_id=_string(item.get("actor_entity_id"), "player action actor"),
                kind=kind,
                # Never trust a model-emitted boolean. Exact evidence is checked
                # against the current user turn after OOC spans are removed.
                user_supplied=_user_evidence_verified(
                    item.get("user_evidence"), user_input
                ),
            )
        )

    return DraftContract(
        identity_assertions=tuple(identities),
        knowledge_uses=tuple(knowledge),
        callback_uses=tuple(callbacks),
        mechanical_assertions=tuple(mechanics),
        player_actions=tuple(actions),
    )


class JsonDraftAnnotator:
    """Adapter around an independent synchronous claim-extraction reviewer."""

    def __init__(self, reviewer: Callable[[str], str]):
        self.reviewer = reviewer

    def annotate(
        self,
        context: "SceneContext",
        user_input: str,
        draft_text: str,
        evidence_packets: tuple[EvidencePacket, ...] = (),
        knowledge_evidence_packets: tuple[KnowledgeEvidencePacket, ...] = (),
    ) -> DraftContract:
        return parse_annotation(
            self.reviewer(
                annotation_prompt(
                    context,
                    user_input,
                    draft_text,
                    evidence_packets,
                    knowledge_evidence_packets,
                )
            ),
            user_input=user_input,
        )
