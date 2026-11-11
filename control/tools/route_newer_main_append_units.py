#!/usr/bin/env python3
"""Route the pinned, *non-authoritative* newer-main suffixes into exact small review units.

No rewrite of canon; no inference of identity, relationship, ownership, permission
or currentness. The existing overlay validator proves all input Git blob hashes.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys

from validate_main_delta_overlay import BASE, ROOT, MainOverlayError, validate as validate_overlay


class DeltaRouteError(ValueError):
    pass


def _part_routes(parts: list[dict], begin: int, end: int) -> list[dict]:
    """Map suffix-local Unicode positions onto the existing immutable preview parts."""
    result = []
    cursor = 0
    for part in parts:
        boundary = cursor + part["chars"]
        lo, hi = max(begin, cursor), min(end, boundary)
        if lo < hi:
            result.append({
                "path": part["path"],
                "start_char": lo - cursor,
                "end_char": hi - cursor,
            })
        cursor = boundary
    if sum(x["end_char"] - x["start_char"] for x in result) != end - begin:
        raise DeltaRouteError("fragment routes do not cover source unit")
    return result


def build_index(root: Path = ROOT) -> dict:
    """Validate the overlay first; return exact source offsets and review-only routes."""
    root = root.resolve()
    try:
        receipt = validate_overlay(root)
        manifest = json.loads((root / BASE / "manifest.json").read_text(encoding="utf-8"))
        routes = []
        source_stats = []

        for source in manifest["sources"]:
            domain = source["domain"]
            old_chars = source["old_chars"]
            suffix = "".join(
                (root / part["path"]).read_text(encoding="utf-8")
                for part in source["parts"]
            )
            headings = source["appended_headings"]
            boundaries = [0]
            for heading in headings:
                start = heading["source_start_char"] - old_chars
                end = heading["source_end_char"] - old_chars
                if not 0 <= start < end <= len(suffix) or boundaries[-1] > start:
                    raise DeltaRouteError("invalid appended heading boundaries")
                boundaries.extend([start, end])
            if not headings or headings[-1]["source_end_char"] != source["new_chars"]:
                raise DeltaRouteError("incomplete newest heading coverage")

            intervals = []
            first = headings[0]["source_start_char"] - old_chars
            if first:
                intervals.append((0, first, 0, 0, "append_prefix", None, None))

            for section_index, heading in enumerate(headings, 1):
                begin = heading["source_start_char"] - old_chars
                end = heading["source_end_char"] - old_chars
                body = suffix[begin:end]
                if not body.startswith(heading["heading"]):
                    raise DeltaRouteError("heading title does not match suffix")
                if section_index > 1 and begin != (headings[section_index - 2]["source_end_char"] - old_chars):
                    raise DeltaRouteError("gap or overlap between appended headings")

                starts = [m.start() for m in re.finditer(r"(?m)^- ", body)]
                cuts = [0, *starts, len(body)]
                for unit_index, (left, right) in enumerate(zip(cuts, cuts[1:])):
                    if left == right:
                        raise DeltaRouteError("empty source review unit")
                    sample = body[left:right]
                    label_match = re.match(r"^- \*\*([^*\n]+)\*\*", sample)
                    intervals.append((
                        begin + left, begin + right, section_index, unit_index,
                        "section_header" if unit_index == 0 else "top_level_bullet",
                        heading["heading"],
                        label_match.group(1) if label_match else None,
                    ))

            cursor = 0
            for begin, end, section, unit, kind, heading, label in intervals:
                if begin != cursor or end <= begin:
                    raise DeltaRouteError("source units have a gap, overlap or empty interval")
                segment = suffix[begin:end]
                routes.append({
                    "id": f"{domain}:h{section:02d}:u{unit:02d}",
                    "domain": domain,
                    "kind": kind,
                    "heading": heading,
                    "lead_label_literal": label,
                    "source_path": source["source_path"],
                    "source_start_char": old_chars + begin,
                    "source_end_char": old_chars + end,
                    "chars": len(segment),
                    "part_routes": _part_routes(source["parts"], begin, end),
                    "authority_mode": "preview_only",
                    "review_status": "requires_fact_level_reconciliation",
                    "can_activate_without_review": False,
                    "_exact_text": segment,
                })
                cursor = end
            if cursor != len(suffix):
                raise DeltaRouteError("trailing appended source content dropped")
            source_routes = [r for r in routes if r["domain"] == domain]
            if "".join(r["_exact_text"] for r in source_routes) != suffix:
                raise DeltaRouteError("source reconstruction mismatch")
            source_stats.append({
                "domain": domain,
                "appended_headings": len(headings),
                "review_units": len(source_routes),
                "suffix_codepoints": len(suffix),
                "largest_unit_codepoints": max(r["chars"] for r in source_routes),
            })

        if len(routes) != 103 or sum(s["appended_headings"] for s in source_stats) != 14:
            raise DeltaRouteError("pinned source-unit coverage changed unexpectedly")
        return {
            "status": "PASS",
            "authority_mode": "preview_only",
            "cutover_status": receipt["cutover_status"],
            "observed_main_sha": receipt["observed_main_sha"],
            "sources": source_stats,
            "routes": routes,
        }
    except (OSError, ValueError, TypeError, KeyError, IndexError, MainOverlayError) as exc:
        raise DeltaRouteError(f"unsafe, incomplete or stale newer-main review routing: {exc}") from exc


def public_route(route: dict) -> dict:
    return {key: value for key, value in route.items() if key != "_exact_text"}


def find_literal(index: dict, needle: str, domain: str | None = None) -> list[dict]:
    """Text matching only. Not a relationship/identity/knowledge/currentness search."""
    if not needle.strip():
        raise DeltaRouteError("search term must be nonempty")
    return [
        public_route(r) for r in index["routes"]
        if (domain is None or r["domain"] == domain)
        and needle.casefold() in r["_exact_text"].casefold()
    ]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("validate")
    sub.add_parser("stats")
    search = sub.add_parser("find")
    search.add_argument("literal")
    search.add_argument("--domain", choices=["character_bible", "relationship_map", "world_glossary", "mechanics_reference"])
    search.add_argument("--limit", type=int, default=20)
    args = parser.parse_args()
    try:
        index = build_index()
        if args.command == "validate":
            payload = {k: v for k, v in index.items() if k != "routes"}
            payload["review_units"] = len(index["routes"])
        elif args.command == "stats":
            payload = {"authority_mode": "preview_only", "sources": index["sources"]}
        else:
            if args.limit < 1 or args.limit > 100:
                raise DeltaRouteError("limit must be 1..100")
            results = find_literal(index, args.literal, args.domain)
            payload = {
                "authority_mode": "preview_only",
                "search_kind": "literal_only_not_current_canon",
                "matches": len(results),
                "results": results[:args.limit],
                "truncated": len(results) > args.limit,
            }
        print(json.dumps(payload, indent=2, ensure_ascii=False))
        return 0
    except DeltaRouteError as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
