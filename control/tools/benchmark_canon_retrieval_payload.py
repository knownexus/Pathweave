#!/usr/bin/env python3
"""Reproducible *payload-size* benchmark of canonical vs preview retrieval.

This is NOT an HTTP/API latency, billing, tokenizer, or model-quality test.
All cases are exact-source anchored to the frozen and observed SHA. Assumes
the source locator is already known; cold discovery and any mandatory startup
authority reads are excluded. Comparison does not claim the experimental
preview is a valid canon replacement.
"""
from __future__ import annotations

import json
from pathlib import Path
import statistics
import sys

from route_newer_main_append_units import build_index
from validate_main_delta_overlay import BASE as APPEND_BASE
from validate_nonappend_delta_preview import (
    ROOT, BASE as PATCH_BASE, EXPECTED, _apply, validate as validate_nonappend
)
from validate_nonappend_review_queue import audit as validate_review


class BenchmarkError(ValueError):
    pass


def _size(s: str) -> int:
    return len(s.encode("utf-8"))


def _lines_covering(text: str, start: int, end: int) -> str:
    if not 0 <= start <= end <= len(text):
        raise BenchmarkError("invalid source offsets")
    left = text.rfind("\n", 0, start) + 1
    right = end if end > 0 and text[end - 1] == "\n" else (
        len(text) if text.find("\n", end) < 0 else text.find("\n", end) + 1
    )
    if right < end:
        raise BenchmarkError("line-covering range does not cover source text")
    return text[left:right]


def evaluate(root: Path = ROOT) -> dict:
    """Measure UTF-8 bytes for 129 routeable exact units, by retrieval strategy."""
    root = root.resolve()
    append = build_index(root)
    nonappend = validate_nonappend(root)
    validate_review(root)
    append_manifest = json.loads((root / APPEND_BASE / "manifest.json").read_text(encoding="utf-8"))
    sources = {}
    for source in append_manifest["sources"]:
        base_text = (root / source["source_path"]).read_text(encoding="utf-8")
        parts = {
            part["path"]: (root / part["path"]).read_text(encoding="utf-8")
            for part in source["parts"]
        }
        observed = base_text + "".join(parts[part["path"]] for part in source["parts"])
        if len(observed) != source["new_chars"]:
            raise BenchmarkError("append reconstruction size drift")
        sources[source["domain"]] = (observed, parts)

    patch_docs = {}
    for sid, spec in EXPECTED.items():
        text = (root / ("canons/ASCENDANT/" + spec["filename"])).read_text(encoding="utf-8")
        patch_path = f"{PATCH_BASE}/patches/{spec['patch_name']}"
        raw_patch = (root / patch_path).read_text(encoding="utf-8")
        patch = json.loads(raw_patch)
        observed, _ = _apply(text, patch["hunks"], sid)
        if len(observed) != spec["new_chars"]:
            raise BenchmarkError("nonappend reconstruction size drift")
        patch_docs[sid] = (observed, raw_patch)

    measurements = []
    for route in append["routes"]:
        domain = route["domain"]
        observed, part_text = sources[domain]
        a, b = route["source_start_char"], route["source_end_char"]
        exact = route["_exact_text"]
        if observed[a:b] != exact:
            raise BenchmarkError(f"append route changed: {route['id']}")
        paths = sorted(set(p["path"] for p in route["part_routes"]))
        preview_bytes = sum(_size(part_text[path]) for path in paths)
        line_bytes = _size(_lines_covering(observed, a, b))
        measurements.append({
            "id": route["id"], "domain": domain, "route_kind": "append_unit",
            "full_file_bytes": _size(observed), "targeted_line_bytes": line_bytes,
            "preview_file_bytes": preview_bytes, "preview_file_calls": len(paths),
            "exact_unit_bytes": _size(exact),
        })
    for route in nonappend["_routes"]:
        domain = route["source_id"]
        observed, patch = patch_docs[domain]
        a, b = route["new_start_char"], route["new_end_char"]
        exact = route["new_text"]
        if observed[a:b] != exact:
            raise BenchmarkError(f"nonappend route changed: {route['id']}")
        measurements.append({
            "id": route["id"], "domain": domain, "route_kind": "nonappend_hunk",
            "full_file_bytes": _size(observed),
            "targeted_line_bytes": _size(_lines_covering(observed, a, b)),
            "preview_file_bytes": _size(patch), "preview_file_calls": 1,
            "exact_unit_bytes": _size(exact),
        })

    if len(measurements) != 129 or len(set(r["id"] for r in measurements)) != 129:
        raise BenchmarkError("expected 103 append and 26 nonappend routes")
    grouped: dict[str, list] = {}
    for row in measurements:
        grouped.setdefault(row["domain"], []).append(row)

    def summary(items: list[dict]) -> dict:
        return {
            "routes": len(items),
            "full_file_bytes": sum(x["full_file_bytes"] for x in items),
            "targeted_line_bytes": sum(x["targeted_line_bytes"] for x in items),
            "preview_file_bytes": sum(x["preview_file_bytes"] for x in items),
            "exact_unit_bytes": sum(x["exact_unit_bytes"] for x in items),
            "targeted_one_call_per_route": len(items),
            "preview_calls_route_known_uncached": sum(x["preview_file_calls"] for x in items),
            "preview_larger_than_targeted_routes": sum(
                x["preview_file_bytes"] > x["targeted_line_bytes"] for x in items),
            "median_targeted_line_bytes": round(statistics.median(x["targeted_line_bytes"] for x in items)),
            "median_preview_file_bytes": round(statistics.median(x["preview_file_bytes"] for x in items)),
        }

    return {
        "status": "PASS",
        "measurement_type": "exact_UTF8_payload_bytes_not_network_latency_or_tokens",
        "authority_mode": "preview_only",
        "observed_main_sha": append["observed_main_sha"],
        "assumptions": [
            "Locator already known; no lookup/discovery costs included.",
            "One full canonical document or one exact line-range fetch per route for the baselines.",
            "Preview fetch reads the whole relevant part or whole patch JSON per route; no cross-query caching or manifest included.",
            "No HTTP/tool-wrapper overhead, remote request timing, tokenizer, semantic equivalence, or mandatory authority startup reads measured.",
            "Preview files are engineering artifacts, not active runtime or story authority.",
        ],
        "by_domain": {domain: summary(values) for domain, values in grouped.items()},
        "overall": summary(measurements),
        "_measurements": measurements,
    }


def main() -> int:
    try:
        result = evaluate()
        result.pop("_measurements")
        print(json.dumps(result, indent=2))
        return 0
    except (BenchmarkError, ValueError, OSError, KeyError, TypeError) as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
