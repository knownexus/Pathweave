#!/usr/bin/env python3
"""Route selected literal body terms into verified numbered-canon source lines.

Preview-only: this is NOT semantic search or evidence of character knowledge.
Only 26 pinned terms are supported; a missing match says nothing about canon.
All actionable searches require an independently verified matching live main SHA.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

from route_canon_heading_locator import (
    ROOT, SOURCE_ORDER, OBSERVED_MAIN,
    _source_texts, _blob_sha, _path,
)

BASE = "control/migrations/2026-11-10-canon-sharding/body_locator_preview"
INDEX = BASE + "/index.json"
INDEX_BLOB_SHA = "21c934cca9584f0185037a4f7f7bf39d981c251b"
WORDS = [
    "Aven", "Saelira", "Mira", "Umbra", "Jake", "Villy",
    "Viridia", "Aeon", "Odyssey", "Abyss", "Price of Severance",
    "Desolation", "soul space", "Umbral Lotus", "Uncle Jake",
    "causal", "baking", "Vex", "Filo", "Nevermore", "Eve",
    "memory", "Covenant", "phasing", "Artemis", "Novi",
]
MODE = "ascii_word_boundaries_case_insensitive_exact"
CONTEXT_RADIUS = 2
HEADING = re.compile(r"^#{1,6} ")


class BodyLocatorError(ValueError):
    pass


def _matcher(term: str) -> re.Pattern:
    # Deliberately ASCII word boundaries, unlike accidental substring hits:
    # e.g. 'Eve' must NOT match 'Nevermore'. Phrase spaces are literal.
    return re.compile(
        r"(?<![A-Za-z0-9_])" + re.escape(term.lower()) + r"(?![A-Za-z0-9_])"
    )


def _postings(term: str, lines_by_domain: list[list[str]]) -> list[list]:
    pattern = _matcher(term)
    result = []
    for index, lines in enumerate(lines_by_domain):
        hits = [
            lineno for lineno, line in enumerate(lines, start=1)
            if pattern.search(line.lower())
        ]
        if hits:
            result.append([index, hits])
    return result


def validate(root: Path = ROOT) -> dict:
    root = root.resolve()
    try:
        raw = _path(root, INDEX).read_bytes()
        if _blob_sha(raw) != INDEX_BLOB_SHA:
            raise BodyLocatorError("body-locator index does not match pinned Git blob")
        index = json.loads(raw.decode("utf-8"))
        if (
            index.get("schema") != 1
            or index.get("kind") != "CURATED_LITERAL_CANON_BODY_LINE_LOCATOR_PREVIEW"
            or index.get("authority_mode") != "preview_only"
            or index.get("observed_main_sha") != OBSERVED_MAIN
            or index.get("domain_order") != SOURCE_ORDER
            or index.get("match_mode") != MODE
            or not isinstance(index.get("terms"), list)
            or [entry[0] for entry in index["terms"]] != WORDS
        ):
            raise BodyLocatorError("invalid source coverage, query list or authority gate")

        source_texts = _source_texts(root)  # validates the frozen + delta source hashes
        if set(source_texts) != set(SOURCE_ORDER):
            raise BodyLocatorError("numbered-source coverage changed")
        lines_by_domain = []
        paths = []
        blob_shas = []
        for domain in SOURCE_ORDER:
            path, text, sha = source_texts[domain]
            paths.append(path)
            blob_shas.append(sha)
            lines_by_domain.append(text.splitlines(keepends=True))
        if (
            index.get("source_blobs") != blob_shas
            or index.get("line_counts") != [len(lines) for lines in lines_by_domain]
        ):
            raise BodyLocatorError("canonical source blob or line-count changed")

        total = 0
        for term, stored in index["terms"]:
            if stored != _postings(term, lines_by_domain):
                raise BodyLocatorError(f"stale or fabricated literal postings: {term}")
            total += sum(len(p[1]) for p in stored)
        if total != 3380 or len(index["terms"]) != 26:
            raise BodyLocatorError("pinned literal-route coverage unexpectedly changed")

        return {
            "status": "PASS",
            "authority_mode": "preview_only",
            "cutover_status": "BLOCKED",
            "observed_main_sha": OBSERVED_MAIN,
            "search_scope": "26_curated_exact_terms_only",
            "index_bytes": len(raw),
            "indexed_terms": len(WORDS),
            "indexed_domains": len(SOURCE_ORDER),
            "line_postings": total,
            "_terms": index["terms"],
            "_paths": paths,
            "_blobs": blob_shas,
            "_lines": lines_by_domain,
        }
    except BodyLocatorError:
        raise
    except (OSError, UnicodeError, ValueError, TypeError, KeyError, IndexError) as exc:
        raise BodyLocatorError(f"unverified or unsafe literal body locator: {exc}") from exc


def _require_live_main(sha: str | None) -> None:
    if sha is None:
        raise BodyLocatorError("independently verified live main SHA required before locating")
    if sha != OBSERVED_MAIN:
        raise BodyLocatorError("live main moved; these historical line routes are stale")


def _entry(receipt: dict, term: str, term_number: int, domain_index: int, line: int) -> dict:
    lines = receipt["_lines"][domain_index]
    return {
        "locator_id": f"t{term_number:02d}:s{domain_index:02d}:l{line:05d}",
        "literal_term": term,
        "domain": SOURCE_ORDER[domain_index],
        "source_path": receipt["_paths"][domain_index],
        "source_ref": OBSERVED_MAIN,
        "source_blob_sha": receipt["_blobs"][domain_index],
        "matched_line": line,
        "matched_line_is_heading": bool(HEADING.match(lines[line - 1])),
        "suggested_initial_start_line": max(1, line - CONTEXT_RADIUS),
        "suggested_initial_end_line": min(len(lines), line + CONTEXT_RADIUS),
        "authority_mode": "preview_only",
        "search_scope": "curated_literal_whole_term_only",
        "not_character_knowledge_or_fact": True,
    }


def find(
    receipt: dict, term: str, domain: str | None = None,
    verified_live_main_sha: str | None = None,
) -> list[dict]:
    _require_live_main(verified_live_main_sha)
    if not isinstance(term, str):
        raise BodyLocatorError("literal term must be a string")
    term_number = next(
        (i for i, name in enumerate(WORDS, 1) if name.casefold() == term.strip().casefold()),
        None,
    )
    if term_number is None:
        raise BodyLocatorError("term not indexed: fallback to live source search; no absence claim")
    if domain is not None and domain not in SOURCE_ORDER:
        raise BodyLocatorError("unindexed or invalid source domain")
    result = []
    stored = receipt["_terms"][term_number - 1][1]
    for domain_index, lines in stored:
        if domain is not None and domain != SOURCE_ORDER[domain_index]:
            continue
        result.extend(
            _entry(receipt, WORDS[term_number - 1], term_number, domain_index, line)
            for line in lines
        )
    return result


def audit(receipt: dict) -> dict:
    """Controlled 26-term x 7-file coverage probe; exact literal detection only."""
    pairs_with_body = 0
    pairs_with_heading_exact = 0
    pairs_with_heading_substring = 0
    body_only_lines = 0
    for term, records in receipt["_terms"]:
        pattern = _matcher(term)
        by_domain = {i: nums for i, nums in records}
        for domain_index, lines in enumerate(receipt["_lines"]):
            hits = by_domain.get(domain_index, [])
            if not hits:
                continue
            pairs_with_body += 1
            if any(HEADING.match(lines[line - 1]) for line in hits):
                pairs_with_heading_exact += 1
            elif any(not HEADING.match(lines[line - 1]) for line in hits):
                body_only_lines += 1
            if any(
                HEADING.match(line) and term.casefold() in line.casefold()
                for line in lines
            ):
                pairs_with_heading_substring += 1

    return {
        "status": "PASS",
        "authority_mode": "preview_only",
        "observed_main_sha": OBSERVED_MAIN,
        "scope": "pinned_26_terms_by_7_domains_not_semantic_recall",
        "term_domain_combinations": len(WORDS) * len(SOURCE_ORDER),
        "pairs_with_literal_line_hits": pairs_with_body,
        "pairs_with_exact_term_heading_hits": pairs_with_heading_exact,
        "pairs_with_existing_substring_heading_hits": pairs_with_heading_substring,
        "positive_pairs_missed_by_existing_heading_substring": pairs_with_body - pairs_with_heading_substring,
        "positive_pairs_without_exact_term_heading": body_only_lines,
        "index_utf8_bytes": receipt["index_bytes"],
        "total_line_postings": receipt["line_postings"],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("validate")
    sub.add_parser("stats")
    sub.add_parser("audit")
    query = sub.add_parser("find")
    query.add_argument("literal_term")
    query.add_argument("--domain", choices=SOURCE_ORDER)
    query.add_argument("--live-main-sha", required=True)
    query.add_argument("--offset", type=int, default=0)
    query.add_argument("--limit", type=int, default=20)
    args = parser.parse_args()
    try:
        receipt = validate()
        if args.command in {"validate", "stats"}:
            payload = {k: v for k, v in receipt.items() if not k.startswith("_")}
        elif args.command == "audit":
            payload = audit(receipt)
        else:
            if not 1 <= args.limit <= 100 or args.offset < 0:
                raise BodyLocatorError("limit must be 1..100, offset must be nonnegative")
            matches = find(
                receipt, args.literal_term, args.domain,
                verified_live_main_sha=args.live_main_sha,
            )
            payload = {
                "status": "PASS",
                "authority_mode": "preview_only",
                "cutover_status": "BLOCKED",
                "search_scope": "indexed_26_term_whitelist_only",
                "matches": len(matches),
                "offset": args.offset,
                "results": matches[args.offset:args.offset + args.limit],
                "truncated": args.offset + args.limit < len(matches),
            }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0
    except BodyLocatorError as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
