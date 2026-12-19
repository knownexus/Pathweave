"""CLI for exporting blind eval prompts or scoring returned model responses."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

from .canon import CanonAccess, GitSnapshot
from .eval_exchange import (
    build_exchange_requests,
    parse_response_jsonl,
    render_request_jsonl,
    score_exchange_responses,
)
from .evals import parse_drift_cases


DEFAULT_CASES = "tests/continuity/cases/historical_drift.json"


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="python -m pathweave_runtime.eval_exchange_cli",
        description=(
            "Export blind Pathweave drift-eval prompts for any external model, "
            "or score returned JSONL responses against the same pinned canon."
        ),
    )
    parser.add_argument("--repo", required=True, help="Path to a local Pathweave Git checkout")
    parser.add_argument("--ref", default="HEAD", help="Git ref/commit to pin (default: HEAD)")
    parser.add_argument("--canon", help="Explicit registered story canon; defaults to registry primary")
    parser.add_argument("--cases", default=DEFAULT_CASES, help="Repo-relative pinned eval case file")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--export", help="Write blind JSONL request packets to this path")
    mode.add_argument("--responses", help="Score JSONL model responses from this path")
    parser.add_argument("--output", help="Optional scored JSON report path")
    parser.add_argument(
        "--require-strict",
        action="store_true",
        help="When scoring, exit 5 unless every bad/corrected pair passes strictly.",
    )
    return parser


def _pinned_inputs(args):
    repo = Path(args.repo)
    snapshot = GitSnapshot.from_ref(repo, args.ref)
    canon = CanonAccess.resolve(snapshot, args.canon)
    cases = parse_drift_cases(snapshot.read_text(args.cases))
    return canon, cases


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    try:
        canon, cases = _pinned_inputs(args)
    except (OSError, RuntimeError, ValueError) as exc:
        print(f"pathweave-eval-exchange: unable to pin inputs: {exc}", file=sys.stderr)
        return 2

    if args.export:
        requests = build_exchange_requests(canon, cases)
        rendered = render_request_jsonl(requests)
        try:
            Path(args.export).write_text(rendered, encoding="utf-8")
        except OSError as exc:
            print(f"pathweave-eval-exchange: unable to write export: {exc}", file=sys.stderr)
            return 2
        summary = {
            "grounding_sha": canon.snapshot.sha,
            "canon_id": canon.canon_id,
            "request_count": len(requests),
            "output": args.export,
        }
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        return 0

    try:
        response_text = Path(args.responses).read_text(encoding="utf-8")
        responses = parse_response_jsonl(response_text)
        report = score_exchange_responses(canon, cases, responses)
    except (OSError, RuntimeError, ValueError) as exc:
        print(f"pathweave-eval-exchange: scoring failed: {exc}", file=sys.stderr)
        return 2

    rendered = json.dumps(report.as_dict(), ensure_ascii=False, indent=2) + "\n"
    print(rendered, end="")
    if args.output:
        try:
            Path(args.output).write_text(rendered, encoding="utf-8")
        except OSError as exc:
            print(f"pathweave-eval-exchange: unable to write report: {exc}", file=sys.stderr)
            return 2

    if args.require_strict and report.strict_accuracy < 1.0:
        return 5
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
