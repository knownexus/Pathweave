#!/usr/bin/env python3
"""Run a previously exported Pathweave blind eval exchange via OpenAI.

This script sees only the portable request JSONL. It never reads the source case
files or expected labels. Each row is sent as an independent Responses API call.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
from typing import Any

from openai_responses_bridge import BridgeConfigError, invoke


def _requests(text: str) -> tuple[dict[str, str], ...]:
    rows: list[dict[str, str]] = []
    seen: set[str] = set()
    for line_number, raw in enumerate(text.splitlines(), start=1):
        if not raw.strip():
            continue
        try:
            item = json.loads(raw)
        except json.JSONDecodeError as exc:
            raise BridgeConfigError(
                f"request line {line_number} is malformed JSON"
            ) from exc
        if not isinstance(item, dict):
            raise BridgeConfigError(f"request line {line_number} must be an object")
        request_id = item.get("request_id")
        prompt_sha256 = item.get("prompt_sha256")
        prompt = item.get("prompt")
        if not isinstance(request_id, str) or not request_id.strip():
            raise BridgeConfigError(f"request line {line_number} has no request_id")
        request_id = request_id.strip()
        if request_id in seen:
            raise BridgeConfigError(f"duplicate request_id: {request_id}")
        if (
            not isinstance(prompt_sha256, str)
            or len(prompt_sha256.strip()) != 64
            or any(ch not in "0123456789abcdefABCDEF" for ch in prompt_sha256.strip())
        ):
            raise BridgeConfigError(
                f"request line {line_number} has no valid prompt_sha256"
            )
        if not isinstance(prompt, str) or not prompt.strip():
            raise BridgeConfigError(f"request line {line_number} has no prompt")
        seen.add(request_id)
        rows.append(
            {
                "request_id": request_id,
                "prompt_sha256": prompt_sha256.strip().lower(),
                "prompt": prompt,
            }
        )
    if not rows:
        raise BridgeConfigError("request bundle is empty")
    return tuple(rows)


def run_exchange(client: Any, request_text: str) -> str:
    responses: list[dict[str, str]] = []
    for row in _requests(request_text):
        # No previous_response_id or conversation object is supplied. Every
        # request therefore gets a fresh, independent model context.
        response = invoke(client, "critic", row["prompt"])
        responses.append(
            {
                "request_id": row["request_id"],
                "prompt_sha256": row["prompt_sha256"],
                "response": response,
            }
        )
    return "".join(
        json.dumps(item, ensure_ascii=False, separators=(",", ":")) + "\n"
        for item in responses
    )


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--requests", required=True, help="Exported blind request JSONL")
    parser.add_argument("--responses", required=True, help="Output response JSONL")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    try:
        try:
            from openai import OpenAI
        except ImportError as exc:
            raise BridgeConfigError(
                "OpenAI Python SDK is not installed; run `python -m pip install openai`"
            ) from exc
        request_text = Path(args.requests).read_text(encoding="utf-8")
        rendered = run_exchange(OpenAI(), request_text)
        # Write only after every request succeeds, so a failed run cannot be
        # mistaken for a complete response bundle.
        Path(args.responses).write_text(rendered, encoding="utf-8")
    except Exception as exc:
        print(f"pathweave-openai-exchange: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
