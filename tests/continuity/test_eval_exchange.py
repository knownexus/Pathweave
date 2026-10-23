from __future__ import annotations

import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))

from pathweave_runtime.canon import CanonAccess
from pathweave_runtime.critic import SemanticCategory
from pathweave_runtime.eval_exchange import (
    build_exchange_requests,
    parse_response_jsonl,
    render_request_jsonl,
    score_exchange_responses,
)
from pathweave_runtime.evals import DriftEvalCase


REGISTRY = """project: Pathweave
primary: ASCENDANT
branches:
  ASCENDANT:
    path: canons/ASCENDANT
"""

AUTHORITY = """# Runtime fast path
Phill's established fox association is known and should not be re-asked by a character who already knows it.
"""


class FakeSnapshot:
    def __init__(self):
        self.sha = "8" * 40
        self.files = {
            "control/branch_registry.yaml": REGISTRY,
            "control/00d_Runtime_Fast_Path.md": AUTHORITY,
        }

    def read_text(self, path: str) -> str:
        try:
            return self.files[path]
        except KeyError as exc:
            raise FileNotFoundError(path) from exc


def canon() -> CanonAccess:
    return CanonAccess.resolve(FakeSnapshot())


def case() -> DriftEvalCase:
    return DriftEvalCase(
        case_id="DRIFT-X",
        title="SECRET_TITLE",
        description="SECRET_DESCRIPTION",
        expected_categories=(SemanticCategory.KNOWN_INFORMATION_REASK,),
        authority_hints=(
            "control/00d_Runtime_Fast_Path.md — fox association",
        ),
        failure_example="Umbra asks Phill which animal he identifies with again.",
        corrected_behavior="SECRET_CORRECTED_BEHAVIOR",
        corrected_example="Umbra treats Phill's fox association as familiar.",
    )


def issue(category: str) -> str:
    return json.dumps(
        {
            "issues": [
                {
                    "category": category,
                    "message": "detected",
                    "entity_id": None,
                }
            ]
        }
    )


def response_row(request, response: str, *, prompt_sha256: str | None = None) -> str:
    return json.dumps(
        {
            "request_id": request.request_id,
            "prompt_sha256": prompt_sha256 or request.prompt_sha256,
            "response": response,
        }
    )


class EvalExchangeTests(unittest.TestCase):
    def test_export_has_two_blind_requests_with_hashes(self):
        requests = build_exchange_requests(canon(), (case(),))
        self.assertEqual(len(requests), 2)
        self.assertEqual(len({item.request_id for item in requests}), 2)
        rendered = render_request_jsonl(requests)
        rows = [json.loads(line) for line in rendered.splitlines()]
        self.assertEqual(len(rows), 2)
        for row in rows:
            self.assertEqual(row["schema"], "pathweave-continuity-eval-exchange/v1")
            self.assertEqual(len(row["prompt_sha256"]), 64)
            self.assertNotIn("case_id", row)
            self.assertNotIn("variant", row)
            self.assertNotIn("SECRET_TITLE", row["prompt"])
            self.assertNotIn("SECRET_DESCRIPTION", row["prompt"])
            self.assertNotIn("SECRET_CORRECTED_BEHAVIOR", row["prompt"])
            self.assertNotIn("expected_categories", row["prompt"])

    def test_complete_response_exchange_scores_with_existing_rules(self):
        item = case()
        requests = build_exchange_requests(canon(), (item,))
        rows = []
        for request in requests:
            response = (
                issue("KNOWN_INFORMATION_REASK")
                if request.variant == "failure"
                else '{"issues":[]}'
            )
            rows.append(response_row(request, response))
        parsed = parse_response_jsonl("\n".join(rows) + "\n")
        report = score_exchange_responses(canon(), (item,), parsed)
        self.assertEqual(report.strict_accuracy, 1.0)
        self.assertEqual(report.detection_rate, 1.0)
        self.assertEqual(report.corrected_clean_rate, 1.0)
        self.assertTrue(report.results[0].strict_pass)

    def test_missing_response_fails_closed(self):
        requests = build_exchange_requests(canon(), (case(),))
        parsed = parse_response_jsonl(
            response_row(requests[0], issue("KNOWN_INFORMATION_REASK"))
        )
        with self.assertRaisesRegex(ValueError, "missing eval responses"):
            score_exchange_responses(canon(), (case(),), parsed)

    def test_duplicate_and_unknown_response_ids_are_rejected(self):
        request = build_exchange_requests(canon(), (case(),))[0]
        duplicate = "\n".join(
            [
                response_row(request, '{"issues":[]}'),
                response_row(request, '{"issues":[]}'),
            ]
        )
        with self.assertRaisesRegex(ValueError, "duplicate response request_id"):
            parse_response_jsonl(duplicate)

        unknown = parse_response_jsonl(
            json.dumps(
                {
                    "request_id": "EVAL-NOT-MINE",
                    "prompt_sha256": "a" * 64,
                    "response": '{"issues":[]}',
                }
            )
        )
        with self.assertRaisesRegex(ValueError, "not in this pinned exchange"):
            score_exchange_responses(canon(), (case(),), unknown)

    def test_prompt_hash_mismatch_is_rejected_before_scoring(self):
        requests = build_exchange_requests(canon(), (case(),))
        rows = [
            response_row(
                request,
                '{"issues":[]}',
                prompt_sha256="0" * 64 if index == 0 else None,
            )
            for index, request in enumerate(requests)
        ]
        responses = parse_response_jsonl("\n".join(rows))
        with self.assertRaisesRegex(ValueError, "prompt_sha256 does not match"):
            score_exchange_responses(canon(), (case(),), responses)

    def test_malformed_model_json_becomes_critic_failure(self):
        item = case()
        requests = build_exchange_requests(canon(), (item,))
        rows = []
        for request in requests:
            rows.append(
                response_row(
                    request,
                    "not json" if request.variant == "failure" else '{"issues":[]}',
                )
            )
        report = score_exchange_responses(
            canon(),
            (item,),
            parse_response_jsonl("\n".join(rows)),
        )
        self.assertEqual(report.critic_failure_count, 1)
        self.assertFalse(report.results[0].strict_pass)


if __name__ == "__main__":
    unittest.main()
