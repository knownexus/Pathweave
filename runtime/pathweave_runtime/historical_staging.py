"""Owner-local historical critic exchange; no provider calls or live session state."""
import hashlib
import json
import os
from pathlib import Path
import re

from .canon import CanonAccess, GitSnapshot
from .environment import IsolationError
from .eval_exchange import (build_exchange_requests, parse_response_jsonl,
                            render_request_jsonl, score_exchange_responses)
from .evals import parse_drift_cases

SUITES = {"regression": "historical_drift.json", "heldout": "heldout_drift.json"}


def prepare(repo, sha, suite):
    if not isinstance(sha, str) or not re.fullmatch(r"[0-9a-f]{40}", sha):
        raise IsolationError("full canon commit required")
    if suite not in SUITES:
        raise IsolationError("unknown historical suite")
    snap = GitSnapshot.from_ref(repo, sha)
    if snap.sha != sha:
        raise IsolationError("canon commit mismatch")
    canon = CanonAccess.resolve(snap)
    cases = parse_drift_cases(snap.read_text("tests/continuity/cases/"+SUITES[suite]))
    requests = build_exchange_requests(canon, cases)
    if not cases or len(requests) != 2*len(cases):
        raise IsolationError("incomplete historical suite")
    return canon, cases, requests


def run_exchange(repo, sha, suite, *, export=None, responses=None, runtime_sha):
    if export is not None and responses is not None:
        raise IsolationError("choose export or scoring")
    canon, cases, requests = prepare(repo, sha, suite)
    rendered = render_request_jsonl(requests)
    result = {"suite_role": suite, "canon_sha": sha, "runtime_sha": runtime_sha,
              "canon_id": canon.canon_id, "case_count": len(cases),
              "request_count": len(requests),
              "request_digest": hashlib.sha256(rendered.encode("utf-8")).hexdigest(),
              "provider_called": False, "live_session_used": False}
    if export is not None:
        path = Path(export)
        # Explicit owner destination only; never overwrite, including symlinks.
        # Reject paths within the source checkout.
        root = Path(repo).resolve(strict=True)
        if path.resolve().is_relative_to(root):
            raise IsolationError("export must be outside source checkout")
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, "w", encoding="utf-8") as stream:
            stream.write(rendered)
        result["exported"] = True
    elif responses is not None:
        with Path(responses).open("rb") as stream:
            raw = stream.read(16*1024*1024+1)
        if len(raw) > 16*1024*1024:
            raise IsolationError("response file too large")
        report = score_exchange_responses(canon, cases, parse_response_jsonl(raw.decode("utf-8")))
        if report.grounding_sha != sha:
            raise IsolationError("score pin mismatch")
        result.update(strict_accuracy=report.strict_accuracy,
                      detection_rate=report.detection_rate,
                      corrected_clean_rate=report.corrected_clean_rate,
                      critic_failure_count=report.critic_failure_count)
    return result
