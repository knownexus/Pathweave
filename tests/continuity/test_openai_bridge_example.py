from __future__ import annotations

import importlib.util
import json
import os
from pathlib import Path
import sys
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[2]
EXAMPLES = ROOT / "runtime" / "examples"


def _load(name: str, filename: str):
    spec = importlib.util.spec_from_file_location(name, EXAMPLES / filename)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"unable to load {filename}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


bridge = _load("openai_responses_bridge", "openai_responses_bridge.py")
exchange = _load("openai_eval_exchange", "openai_eval_exchange.py")


class _Response:
    status = "completed"

    def __init__(self, output_text: str):
        self.output_text = output_text


class _Responses:
    def __init__(self, outputs: list[str]):
        self.outputs = list(outputs)
        self.calls: list[dict[str, object]] = []

    def create(self, **kwargs):
        self.calls.append(kwargs)
        return _Response(self.outputs.pop(0))


class _Client:
    def __init__(self, outputs: list[str]):
        self.responses = _Responses(outputs)


class OpenAIResponsesBridgeTests(unittest.TestCase):
    def test_critic_request_is_stateless_private_and_schema_bound(self):
        prompt = json.dumps(
            {"allowed_categories": ["CHARACTER_DRIFT", "CALLBACK_MISUSE"]}
        )
        with patch.dict(
            os.environ,
            {
                "PATHWEAVE_OPENAI_MODEL": "candidate-model",
                "PATHWEAVE_OPENAI_REASONING_EFFORT": "high",
                "PATHWEAVE_OPENAI_MAX_OUTPUT_TOKENS": "1234",
            },
            clear=True,
        ):
            request = bridge.build_request("critic", prompt)

        self.assertEqual(request["model"], "candidate-model")
        self.assertFalse(request["store"])
        self.assertEqual(request["input"], prompt)
        self.assertEqual(request["reasoning"], {"effort": "high"})
        self.assertEqual(request["max_output_tokens"], 1234)
        self.assertNotIn("tools", request)
        self.assertNotIn("conversation", request)
        self.assertNotIn("previous_response_id", request)
        format_spec = request["text"]["format"]
        self.assertEqual(format_spec["type"], "json_schema")
        self.assertTrue(format_spec["strict"])
        category = format_spec["schema"]["properties"]["issues"]["items"][
            "properties"
        ]["category"]
        self.assertEqual(category["enum"], ["CHARACTER_DRIFT", "CALLBACK_MISUSE"])

    def test_annotation_schema_uses_action_kinds_from_prompt(self):
        prompt = json.dumps(
            {
                "schema": {
                    "player_actions": [
                        {"kind": ["LOW_STAKES_ACTION", "CONSENT"]}
                    ]
                }
            }
        )
        with patch.dict(
            os.environ,
            {"PATHWEAVE_OPENAI_MODEL": "candidate-model"},
            clear=True,
        ):
            request = bridge.build_request("annotate", prompt)

        schema = request["text"]["format"]["schema"]
        self.assertEqual(
            schema["required"],
            [
                "identity_assertions",
                "knowledge_uses",
                "callback_uses",
                "mechanical_assertions",
                "player_actions",
            ],
        )
        kinds = schema["properties"]["player_actions"]["items"]["properties"][
            "kind"
        ]["enum"]
        self.assertEqual(kinds, ["LOW_STAKES_ACTION", "CONSENT"])
        self.assertIn(
            {"type": "null"},
            schema["properties"]["player_actions"]["items"]["properties"][
                "user_evidence"
            ]["anyOf"],
        )

    def test_generate_remains_plain_text(self):
        with patch.dict(
            os.environ,
            {"PATHWEAVE_OPENAI_MODEL": "candidate-model"},
            clear=True,
        ):
            request = bridge.build_request("generate", "continue")
        self.assertNotIn("text", request)
        self.assertFalse(request["store"])

    def test_missing_model_fails_closed(self):
        with patch.dict(os.environ, {}, clear=True):
            with self.assertRaises(bridge.BridgeConfigError):
                bridge.build_request("critic", json.dumps({"allowed_categories": ["X"]}))

    def test_invoke_returns_only_output_text(self):
        client = _Client(['{"issues":[]}'])
        with patch.dict(
            os.environ,
            {"PATHWEAVE_OPENAI_MODEL": "candidate-model"},
            clear=True,
        ):
            output = bridge.invoke(
                client,
                "critic",
                json.dumps({"allowed_categories": ["CHARACTER_DRIFT"]}),
            )
        self.assertEqual(output, '{"issues":[]}')
        self.assertEqual(len(client.responses.calls), 1)

    def test_exchange_preserves_ids_hashes_and_uses_independent_calls(self):
        critic_prompt = json.dumps({"allowed_categories": ["CHARACTER_DRIFT"]})
        request_text = "\n".join(
            [
                json.dumps(
                    {
                        "schema": "pathweave-continuity-eval-exchange/v1",
                        "request_id": "EVAL-A",
                        "prompt_sha256": "a" * 64,
                        "prompt": critic_prompt,
                    }
                ),
                json.dumps(
                    {
                        "schema": "pathweave-continuity-eval-exchange/v1",
                        "request_id": "EVAL-B",
                        "prompt_sha256": "b" * 64,
                        "prompt": critic_prompt,
                    }
                ),
            ]
        )
        client = _Client(['{"issues":[]}', '{"issues":[]}'])
        with patch.dict(
            os.environ,
            {"PATHWEAVE_OPENAI_MODEL": "candidate-model"},
            clear=True,
        ):
            rendered = exchange.run_exchange(client, request_text)

        rows = [json.loads(line) for line in rendered.splitlines()]
        self.assertEqual([row["request_id"] for row in rows], ["EVAL-A", "EVAL-B"])
        self.assertEqual(rows[0]["prompt_sha256"], "a" * 64)
        self.assertEqual(rows[1]["prompt_sha256"], "b" * 64)
        self.assertEqual(len(client.responses.calls), 2)
        for call in client.responses.calls:
            self.assertFalse(call["store"])
            self.assertNotIn("conversation", call)
            self.assertNotIn("previous_response_id", call)


if __name__ == "__main__":
    unittest.main()
