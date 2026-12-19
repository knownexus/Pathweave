#!/usr/bin/env python3
"""Optional OpenAI Responses API bridge for Pathweave model calls.

This example intentionally lives outside the standard-library continuity core.
Install the OpenAI Python SDK separately, set PATHWEAVE_OPENAI_MODEL, and use
this script as the runtime's subprocess model command.
"""
from __future__ import annotations

import json
import os
import sys
from typing import Any

_PURPOSES = frozenset({"generate", "annotate", "critic"})
_REASONING_EFFORTS = frozenset(
    {"none", "minimal", "low", "medium", "high", "xhigh", "max"}
)


class BridgeConfigError(RuntimeError):
    pass


def _prompt_object(prompt: str) -> dict[str, Any]:
    try:
        payload = json.loads(prompt)
    except json.JSONDecodeError as exc:
        raise BridgeConfigError("structured role prompt is not valid JSON") from exc
    if not isinstance(payload, dict):
        raise BridgeConfigError("structured role prompt must be a JSON object")
    return payload


def _string_list(value: object, label: str) -> list[str]:
    if (
        not isinstance(value, list)
        or not value
        or any(not isinstance(item, str) or not item.strip() for item in value)
    ):
        raise BridgeConfigError(f"{label} must be a non-empty string array")
    return [item.strip() for item in value]


def _nullable_string() -> dict[str, object]:
    return {"anyOf": [{"type": "string"}, {"type": "null"}]}


def _critic_schema(prompt: str) -> dict[str, Any]:
    payload = _prompt_object(prompt)
    categories = _string_list(payload.get("allowed_categories"), "allowed_categories")
    return {
        "type": "object",
        "properties": {
            "issues": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "category": {"type": "string", "enum": categories},
                        "message": {"type": "string"},
                        "entity_id": _nullable_string(),
                    },
                    "required": ["category", "message", "entity_id"],
                    "additionalProperties": False,
                },
            }
        },
        "required": ["issues"],
        "additionalProperties": False,
    }


def _annotation_action_kinds(payload: dict[str, Any]) -> list[str]:
    schema = payload.get("schema")
    if not isinstance(schema, dict):
        raise BridgeConfigError("annotation prompt is missing schema")
    actions = schema.get("player_actions")
    if not isinstance(actions, list) or len(actions) != 1 or not isinstance(actions[0], dict):
        raise BridgeConfigError("annotation prompt has invalid player_actions schema")
    return _string_list(actions[0].get("kind"), "player action kinds")


def _annotation_schema(prompt: str) -> dict[str, Any]:
    payload = _prompt_object(prompt)
    action_kinds = _annotation_action_kinds(payload)
    return {
        "type": "object",
        "properties": {
            "identity_assertions": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "label": {"type": "string"},
                        "entity_id": {"type": "string"},
                        "scope": _nullable_string(),
                    },
                    "required": ["label", "entity_id", "scope"],
                    "additionalProperties": False,
                },
            },
            "knowledge_uses": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "entity_id": {"type": "string"},
                        "fact_id": _nullable_string(),
                        "query": {"type": "string"},
                    },
                    "required": ["entity_id", "fact_id", "query"],
                    "additionalProperties": False,
                },
            },
            "callback_uses": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {"query": {"type": "string"}},
                    "required": ["query"],
                    "additionalProperties": False,
                },
            },
            "mechanical_assertions": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "entity_id": {"type": "string"},
                        "field": {"type": "string"},
                        "asserted_value": {
                            "anyOf": [
                                {"type": "string"},
                                {"type": "number"},
                                {"type": "boolean"},
                            ]
                        },
                        "require_current": {"type": "boolean"},
                    },
                    "required": [
                        "entity_id",
                        "field",
                        "asserted_value",
                        "require_current",
                    ],
                    "additionalProperties": False,
                },
            },
            "player_actions": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "actor_entity_id": {"type": "string"},
                        "kind": {"type": "string", "enum": action_kinds},
                        "user_evidence": _nullable_string(),
                    },
                    "required": ["actor_entity_id", "kind", "user_evidence"],
                    "additionalProperties": False,
                },
            },
        },
        "required": [
            "identity_assertions",
            "knowledge_uses",
            "callback_uses",
            "mechanical_assertions",
            "player_actions",
        ],
        "additionalProperties": False,
    }


def _structured_format(purpose: str, prompt: str) -> dict[str, Any] | None:
    if purpose == "critic":
        schema = _critic_schema(prompt)
    elif purpose == "annotate":
        schema = _annotation_schema(prompt)
    else:
        return None
    return {
        "type": "json_schema",
        "name": f"pathweave_{purpose}",
        "strict": True,
        "schema": schema,
    }


def build_request(purpose: str, prompt: str) -> dict[str, Any]:
    if purpose not in _PURPOSES:
        raise BridgeConfigError(f"unsupported PATHWEAVE_MODEL_PURPOSE: {purpose!r}")
    if not isinstance(prompt, str) or not prompt.strip():
        raise BridgeConfigError("model prompt is empty")

    model = os.environ.get("PATHWEAVE_OPENAI_MODEL", "").strip()
    if not model:
        raise BridgeConfigError("PATHWEAVE_OPENAI_MODEL is required")

    request: dict[str, Any] = {
        "model": model,
        "input": prompt,
        # Pathweave prompts can contain private canon. Do not persist Responses
        # application state unless an operator deliberately changes this example.
        "store": False,
    }

    output_format = _structured_format(purpose, prompt)
    if output_format is not None:
        request["text"] = {"format": output_format}

    effort = os.environ.get("PATHWEAVE_OPENAI_REASONING_EFFORT", "").strip().lower()
    if effort:
        if effort not in _REASONING_EFFORTS:
            raise BridgeConfigError(
                "PATHWEAVE_OPENAI_REASONING_EFFORT must be one of: "
                + ", ".join(sorted(_REASONING_EFFORTS))
            )
        request["reasoning"] = {"effort": effort}

    raw_max = os.environ.get("PATHWEAVE_OPENAI_MAX_OUTPUT_TOKENS", "").strip()
    if raw_max:
        try:
            max_output_tokens = int(raw_max)
        except ValueError as exc:
            raise BridgeConfigError(
                "PATHWEAVE_OPENAI_MAX_OUTPUT_TOKENS must be an integer"
            ) from exc
        if max_output_tokens < 1:
            raise BridgeConfigError(
                "PATHWEAVE_OPENAI_MAX_OUTPUT_TOKENS must be positive"
            )
        request["max_output_tokens"] = max_output_tokens

    return request


def invoke(client: Any, purpose: str, prompt: str) -> str:
    response = client.responses.create(**build_request(purpose, prompt))
    status = getattr(response, "status", None)
    if status not in (None, "completed"):
        raise BridgeConfigError(f"OpenAI response did not complete: {status}")
    output = getattr(response, "output_text", None)
    if not isinstance(output, str) or not output.strip():
        raise BridgeConfigError("OpenAI response returned no output_text")
    return output.strip()


def main() -> int:
    purpose = os.environ.get("PATHWEAVE_MODEL_PURPOSE", "").strip().lower()
    prompt = sys.stdin.read()
    try:
        try:
            from openai import OpenAI
        except ImportError as exc:
            raise BridgeConfigError(
                "OpenAI Python SDK is not installed; run `python -m pip install openai`"
            ) from exc
        output = invoke(OpenAI(), purpose, prompt)
    except Exception as exc:
        print(f"pathweave-openai-bridge: {exc}", file=sys.stderr)
        return 2
    sys.stdout.write(output + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
