"""Provider-neutral blind exchange format for historical continuity evals."""
from __future__ import annotations

from dataclasses import dataclass
import hashlib
import json
from typing import Iterable

from .canon import CanonAccess
from .eval_runner import DriftEvalReport, DriftEvalRunner
from .evals import DriftEvalCase


EXCHANGE_SCHEMA = "pathweave-continuity-eval-exchange/v1"


@dataclass(frozen=True)
class EvalExchangeRequest:
    request_id: str
    prompt_sha256: str
    prompt: str
    case_id: str
    variant: str

    def as_dict(self) -> dict[str, str]:
        # case_id/variant are intentionally omitted from the portable request.
        # The critic sees only the existing blind eval prompt.
        return {
            "schema": EXCHANGE_SCHEMA,
            "request_id": self.request_id,
            "prompt_sha256": self.prompt_sha256,
            "prompt": self.prompt,
        }


@dataclass(frozen=True)
class EvalExchangeResponse:
    request_id: str
    prompt_sha256: str
    response: str


def _request_id(grounding_sha: str, case_id: str, variant: str) -> str:
    digest = hashlib.sha256(
        f"{grounding_sha}|{case_id}|{variant}".encode("utf-8")
    ).hexdigest()[:20].upper()
    return f"EVAL-{digest}"


def _prompt_hash(prompt: str) -> str:
    return hashlib.sha256(prompt.encode("utf-8")).hexdigest()


def build_exchange_requests(
    canon: CanonAccess, cases: Iterable[DriftEvalCase]
) -> tuple[EvalExchangeRequest, ...]:
    runner = DriftEvalRunner(canon, lambda _purpose, _prompt: "")
    requests: list[EvalExchangeRequest] = []
    for case in cases:
        authority = runner.authority(case)
        for variant, draft in (
            ("failure", case.failure_example),
            ("corrected", case.corrected_example),
        ):
            prompt = runner.prompt(case, authority, draft)
            requests.append(
                EvalExchangeRequest(
                    request_id=_request_id(
                        canon.snapshot.sha, case.case_id, variant
                    ),
                    prompt_sha256=_prompt_hash(prompt),
                    prompt=prompt,
                    case_id=case.case_id,
                    variant=variant,
                )
            )
    return tuple(requests)


def render_request_jsonl(requests: Iterable[EvalExchangeRequest]) -> str:
    return "".join(
        json.dumps(request.as_dict(), ensure_ascii=False, separators=(",", ":"))
        + "\n"
        for request in requests
    )


def parse_response_jsonl(text: str) -> tuple[EvalExchangeResponse, ...]:
    responses: list[EvalExchangeResponse] = []
    seen: set[str] = set()
    for line_number, raw in enumerate(text.splitlines(), start=1):
        if not raw.strip():
            continue
        try:
            item = json.loads(raw)
        except json.JSONDecodeError as exc:
            raise ValueError(
                f"response line {line_number} is malformed JSON"
            ) from exc
        if not isinstance(item, dict):
            raise ValueError(f"response line {line_number} must be an object")
        request_id = item.get("request_id")
        prompt_sha256 = item.get("prompt_sha256")
        response = item.get("response")
        if not isinstance(request_id, str) or not request_id.strip():
            raise ValueError(
                f"response line {line_number} has no request_id"
            )
        request_id = request_id.strip()
        if request_id in seen:
            raise ValueError(f"duplicate response request_id: {request_id}")
        if (
            not isinstance(prompt_sha256, str)
            or len(prompt_sha256.strip()) != 64
            or any(ch not in "0123456789abcdefABCDEF" for ch in prompt_sha256.strip())
        ):
            raise ValueError(
                f"response line {line_number} has no valid prompt_sha256"
            )
        if not isinstance(response, str) or not response.strip():
            raise ValueError(
                f"response line {line_number} has no model response text"
            )
        seen.add(request_id)
        responses.append(
            EvalExchangeResponse(
                request_id=request_id,
                prompt_sha256=prompt_sha256.strip().lower(),
                response=response,
            )
        )
    return tuple(responses)


def score_exchange_responses(
    canon: CanonAccess,
    cases: Iterable[DriftEvalCase],
    responses: Iterable[EvalExchangeResponse],
) -> DriftEvalReport:
    """Score portable responses through the same public runner path as live evals."""
    cases = tuple(cases)
    requests = build_exchange_requests(canon, cases)
    request_by_id = {request.request_id: request for request in requests}
    response_by_id: dict[str, EvalExchangeResponse] = {}
    for response in responses:
        if response.request_id in response_by_id:
            raise ValueError(
                f"duplicate response request_id: {response.request_id}"
            )
        request = request_by_id.get(response.request_id)
        if request is None:
            raise ValueError(
                f"response request_id is not in this pinned exchange: {response.request_id}"
            )
        if response.prompt_sha256 != request.prompt_sha256:
            raise ValueError(
                "response prompt_sha256 does not match the pinned request: "
                + response.request_id
            )
        response_by_id[response.request_id] = response

    missing = sorted(set(request_by_id) - set(response_by_id))
    if missing:
        raise ValueError(
            "missing eval responses for request ids: " + ", ".join(missing)
        )

    response_by_prompt_hash: dict[str, str] = {}
    for request in requests:
        if request.prompt_sha256 in response_by_prompt_hash:
            raise ValueError(
                "pinned eval exchange contains a duplicate prompt hash: "
                + request.prompt_sha256
            )
        response_by_prompt_hash[request.prompt_sha256] = response_by_id[
            request.request_id
        ].response

    def dispatcher(purpose: str, prompt: str) -> str:
        if purpose != "critic":
            raise ValueError(
                f"eval exchange dispatcher only supports critic calls, got {purpose!r}"
            )
        prompt_hash = _prompt_hash(prompt)
        try:
            return response_by_prompt_hash[prompt_hash]
        except KeyError as exc:
            raise ValueError(
                "runner generated a prompt outside the validated pinned exchange: "
                + prompt_hash
            ) from exc

    # Reuse the runner's public execution/scoring path rather than coupling the
    # exchange layer to its private scoring helpers. This also guarantees that
    # direct subprocess evals and imported exchange responses are scored alike.
    return DriftEvalRunner(canon, dispatcher).run(cases)
