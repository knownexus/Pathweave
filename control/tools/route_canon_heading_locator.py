#!/usr/bin/env python3
"""Verify a pinned, compact Markdown-heading locator for numbered canon sources.

It is an exact-text navigation aid, NOT canon. No ownership, identity, knowledge,
permissions, current fact, or transcript callback can be inferred from a heading.
The command refuses actionable routes unless the caller supplies a freshly
verified live main SHA exactly matching the observed snapshot.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

from validate_main_delta_overlay import (
    BASE as APPEND_BASE,
    EXPECTED as APPEND_EXPECTED,
    validate as validate_append,
)
from validate_nonappend_delta_preview import (
    BASE as PATCH_BASE,
    EXPECTED as PATCH_EXPECTED,
    _apply as apply_nonappend,
    validate as validate_nonappend,
)

ROOT = Path(__file__).resolve().parents[2]
BASE = "control/migrations/2026-11-10-canon-sharding/source_locator_preview"
OBSERVED_MAIN = "15ee59d84228d381ba65e796758bf12a8d0b0df3"
SOURCE_ORDER = [
    "current_state", "character_bible", "phill_stats",
    "relationship_map", "mechanics_reference", "world_glossary",
    "live_ledger",
]
EXPECTED_HEADINGS = {
    "current_state": 9,
    "character_bible": 296,
    "phill_stats": 86,
    "relationship_map": 150,
    "mechanics_reference": 105,
    "world_glossary": 36,
    "live_ledger": 25,
}
HEADING_FIELDS = [
    "line", "depth", "literal_title", "section_end_line", "parent_heading_index",
]
LINE_WINDOW = 12
HEADING = re.compile(r"^(#{1,6}) (.+?)\s*$")


class SourceLocatorError(ValueError):
    pass


def _path(root: Path, relative: str) -> Path:
    if not isinstance(relative, str) or not relative:
        raise SourceLocatorError("missing path")
    root = root.resolve()
    result = (root / relative).resolve()
    if not result.is_relative_to(root) or result == root:
        raise SourceLocatorError("unsafe locator path")
    return result


def _blob_sha(raw: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()


def _json(root: Path, relative: str) -> dict:
    obj = json.loads(_path(root, relative).read_text(encoding="utf-8"))
    if not isinstance(obj, dict):
        raise SourceLocatorError("expected JSON object")
    return obj


def _source_texts(root: Path) -> dict[str, tuple[str, str, str]]:
    # Reconstruct only previously pinned and validated source snapshots.
    validate_append(root)
    validate_nonappend(root)
    append_manifest = _json(root, f"{APPEND_BASE}/manifest.json")
    texts = {}
    for source in append_manifest["sources"]:
        domain, path = source["domain"], source["source_path"]
        old = _path(root, path).read_text(encoding="utf-8")
        suffix = "".join(
            _path(root, part["path"]).read_text(encoding="utf-8")
            for part in source["parts"]
        )
        rebuilt = old + suffix
        if _blob_sha(rebuilt.encode("utf-8")) != APPEND_EXPECTED[domain]["new_sha"]:
            raise SourceLocatorError("append source reconstruction diverged")
        texts[domain] = (path, rebuilt, source["new_blob_sha"])

    for sid, spec in PATCH_EXPECTED.items():
        path = "canons/ASCENDANT/" + spec["filename"]
        old = _path(root, path).read_text(encoding="utf-8")
        patch = _json(root, f"{PATCH_BASE}/patches/{spec['patch_name']}")
        rebuilt, _ = apply_nonappend(old, patch["hunks"], sid)
        if _blob_sha(rebuilt.encode("utf-8")) != spec["new_sha"]:
            raise SourceLocatorError("nonappend source reconstruction diverged")
        texts[sid] = (path, rebuilt, spec["new_sha"])
    return texts


def _headers(text: str) -> tuple[list[list], int]:
    lines = text.splitlines(keepends=True)
    routes = []
    for line_number, raw in enumerate(lines, start=1):
        found = HEADING.match(raw.removesuffix("\n"))
        if found:
            routes.append([line_number, len(found.group(1)), found.group(2), 0, None])
    # Parent points to the nearest preceding shallower markdown heading.
    for i, route in enumerate(routes):
        for j in range(i - 1, -1, -1):
            if routes[j][1] < route[1]:
                route[4] = j
                break
        end = len(lines)
        for later in routes[i + 1:]:
            if later[1] <= route[1]:
                end = later[0] - 1
                break
        route[3] = end
    return routes, len(lines)


def validate(root: Path = ROOT) -> dict:
    root = root.resolve()
    try:
        manifest = _json(root, f"{BASE}/manifest.json")
        if (
            manifest.get("schema") != 1
            or manifest.get("kind") != "CANON_HEADING_SOURCE_LOCATOR_PREVIEW"
            or manifest.get("authority_mode") != "preview_only"
            or manifest.get("observed_main_sha") != OBSERVED_MAIN
            or manifest.get("canonical_ref") != "main"
            or manifest.get("canon") != "ASCENDANT"
            or manifest.get("cutover_status") != "BLOCKED"
            or manifest.get("search_scope") != "literal_heading_substring_only"
            or manifest.get("head_lines_per_initial_read") != LINE_WINDOW
            or not isinstance(manifest.get("limitations"), list)
            or len(manifest["limitations"]) < 4
        ):
            raise SourceLocatorError("unsafe snapshot or authority metadata")

        source_manifest = manifest.get("sources")
        if not isinstance(source_manifest, list) or [
            s.get("domain") for s in source_manifest
        ] != SOURCE_ORDER:
            raise SourceLocatorError("source files omitted or reordered")
        texts = _source_texts(root)
        if set(texts) != set(SOURCE_ORDER):
            raise SourceLocatorError("source reconstruction coverage mismatch")
        indexes = {}
        receipts = []
        for src in source_manifest:
            domain = src["domain"]
            source_path, actual_text, expected_blob = texts[domain]
            index_path = f"{BASE}/indexes/{domain}.json"
            raw_index = _path(root, index_path).read_bytes()
            if src.get("index_path") != index_path:
                raise SourceLocatorError("index path substitution")
            if _blob_sha(raw_index) != src.get("index_blob_sha"):
                raise SourceLocatorError(f"{domain}: index blob SHA mismatch")
            if (
                src.get("authority_mode") != "preview_only"
                or src.get("can_activate_without_review") is not False
                or src.get("source_path") != source_path
                or src.get("source_blob_sha") != expected_blob
                or src.get("index_utf8_bytes") != len(raw_index)
                or src.get("source_utf8_bytes") != len(actual_text.encode("utf-8"))
            ):
                raise SourceLocatorError(f"{domain}: source integrity/authority mismatch")
            index = json.loads(raw_index.decode("utf-8"))
            derived, total_lines = _headers(actual_text)
            if (
                index.get("schema") != 1
                or index.get("authority_mode") != "preview_only"
                or index.get("observed_main_sha") != OBSERVED_MAIN
                or index.get("domain") != domain
                or index.get("source_path") != source_path
                or index.get("source_blob_sha") != expected_blob
                or index.get("source_line_count") != total_lines
                or index.get("heading_fields") != HEADING_FIELDS
                or index.get("headings") != derived
                or src.get("source_line_count") != total_lines
                or src.get("heading_count") != len(derived)
                or len(derived) != EXPECTED_HEADINGS[domain]
            ):
                raise SourceLocatorError(f"{domain}: heading routes changed or stale")

            indexes[domain] = index
            receipts.append({
                "domain": domain, "source_path": source_path,
                "source_blob_sha": expected_blob,
                "index_blob_sha": src["index_blob_sha"],
                "heading_routes": len(derived),
                "source_bytes": src["source_utf8_bytes"],
                "index_bytes": src["index_utf8_bytes"],
                "authority_mode": "preview_only",
            })

        return {
            "status": "PASS",
            "authority_mode": "preview_only",
            "observed_main_sha": OBSERVED_MAIN,
            "cutover_status": "BLOCKED",
            "search_scope": "literal_heading_substring_only",
            "total_routes": sum(row["heading_routes"] for row in receipts),
            "total_index_bytes": sum(row["index_bytes"] for row in receipts),
            "total_source_bytes": sum(row["source_bytes"] for row in receipts),
            "sources": receipts,
            "_indexes": indexes,
        }
    except SourceLocatorError:
        raise
    except (OSError, TypeError, ValueError, UnicodeError, KeyError, IndexError) as exc:
        raise SourceLocatorError(f"invalid, stale, or unsafe locator: {exc}") from exc


def _require_fresh_sha(sha: str | None) -> None:
    if sha is None:
        raise SourceLocatorError(
            "An independently verified live main SHA is required for actionable source routes. "
            "The preview cannot check GitHub freshness."
        )
    if sha != OBSERVED_MAIN:
        raise SourceLocatorError("live main SHA differs from the pinned locator: do not use stale ranges")


def _result(domain: str, index: dict, ordinal: int) -> dict:
    line, depth, title, end, parent = index["headings"][ordinal]
    return {
        "locator_id": f"{domain}:h{ordinal+1:04d}",
        "domain": domain,
        "literal_heading": title,
        "heading_depth": depth,
        "parent_heading": index["headings"][parent][2] if parent is not None else None,
        "source_ref": OBSERVED_MAIN,
        "source_path": index["source_path"],
        "source_blob_sha": index["source_blob_sha"],
        "heading_line": line,
        "section_end_line": end,
        "suggested_initial_start_line": line,
        "suggested_initial_end_line": min(end, line + LINE_WINDOW - 1),
        "search_scope": "literal_heading_only",
        "authority_mode": "preview_only",
        "not_character_knowledge_or_fact": True,
    }


def find(
    receipt: dict, literal: str, domain: str | None = None,
    verified_live_main_sha: str | None = None,
) -> list[dict]:
    _require_fresh_sha(verified_live_main_sha)
    if not isinstance(literal, str) or not literal.strip():
        raise SourceLocatorError("non-empty literal heading query required")
    if domain is not None and domain not in SOURCE_ORDER:
        raise SourceLocatorError("unknown or unavailable source domain")
    indexes = receipt["_indexes"]
    result = []
    for current in SOURCE_ORDER:
        if domain is not None and domain != current:
            continue
        index = indexes[current]
        for i, (_, _, title, _, _) in enumerate(index["headings"]):
            if literal.casefold() in title.casefold():
                result.append(_result(current, index, i))
    return result


def resolve(
    receipt: dict, locator_id: str, verified_live_main_sha: str | None = None,
) -> dict:
    _require_fresh_sha(verified_live_main_sha)
    match = re.fullmatch(r"([a-z_]+):h(\d{4})", locator_id)
    if not match:
        raise SourceLocatorError("invalid locator id")
    domain, ordinal = match.group(1), int(match.group(2)) - 1
    index = receipt["_indexes"].get(domain)
    if index is None or not 0 <= ordinal < len(index["headings"]):
        raise SourceLocatorError("missing source heading locator")
    return _result(domain, index, ordinal)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="command", required=True)
    subs.add_parser("validate")
    subs.add_parser("stats")
    search = subs.add_parser("find")
    search.add_argument("literal")
    search.add_argument("--domain", choices=SOURCE_ORDER)
    search.add_argument("--live-main-sha", required=True,
                        help="SHA independently fetched from GitHub main before lookup")
    search.add_argument("--limit", type=int, default=20)
    target = subs.add_parser("route")
    target.add_argument("locator_id")
    target.add_argument("--live-main-sha", required=True)
    args = parser.parse_args()
    try:
        receipt = validate()
        if args.command in {"validate", "stats"}:
            receipt.pop("_indexes")
        elif args.command == "find":
            if not 1 <= args.limit <= 100:
                raise SourceLocatorError("limit must be 1..100")
            matches = find(
                receipt, args.literal, args.domain,
                verified_live_main_sha=args.live_main_sha,
            )
            receipt = {
                "status": "PASS", "authority_mode": "preview_only",
                "cutover_status": "BLOCKED",
                "observed_main_sha": OBSERVED_MAIN,
                "search_scope": "literal_heading_substring_only",
                "matches": len(matches), "results": matches[:args.limit],
                "truncated": len(matches) > args.limit,
            }
        else:
            receipt = resolve(receipt, args.locator_id,
                              verified_live_main_sha=args.live_main_sha)
        print(json.dumps(receipt, ensure_ascii=False, indent=2))
        return 0
    except SourceLocatorError as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
