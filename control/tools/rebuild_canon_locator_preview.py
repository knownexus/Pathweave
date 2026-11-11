#!/usr/bin/env python3
"""Incremental, source-blob-keyed canon locator rebuild *preview*.

Read-only with respect to Pathweave: source documents and active routing are
never edited. This is a staging utility, NOT a network-freshness verifier or
an authenticated GitHub updater. Its candidate SHA/receipt must come from an
external same-commit GitHub tree read; a user-provided SHA is never proof.
All outputs say preview_only / actionable_routes=false.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import json
from pathlib import Path
import re
import sys

from route_canon_heading_locator import (
    ROOT, OBSERVED_MAIN, SOURCE_ORDER, _blob_sha, _headers, _source_texts,
    validate as validate_heading,
)
from route_curated_canon_body_locator import (
    WORDS, _matcher, validate as validate_body,
)

SCHEMA = 1
HEX_SHA = re.compile(r"^[0-9a-f]{40}$")
KIND_HEADINGS = "SOURCE_BLOB_HEADING_INDEX_PREVIEW"
KIND_BODY = "SOURCE_BLOB_CURATED_BODY_INDEX_PREVIEW"
KIND_BUNDLE = "INCREMENTAL_CANON_LOCATOR_STAGING_ONLY"
SAFETY = "preview_only"
PREVIEW_SCOPE = "offline_non_authoritative_no_network_verification"


class IncrementalLocatorError(ValueError):
    pass


@dataclass(frozen=True)
class Segment:
    domain: str
    path: str
    source_sha: str
    text: str  # In-memory only; never saved as duplicated canon prose.
    headings: bytes
    body: bytes


@dataclass(frozen=True)
class Snapshot:
    claimed_main_sha: str
    segments: dict[str, Segment]


def _valid_sha(value: str) -> bool:
    return isinstance(value, str) and bool(HEX_SHA.fullmatch(value))


def _canonical_bytes(obj: dict) -> bytes:
    return (json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8")


def _lines(text: str) -> list[str]:
    return text.splitlines(keepends=True)


def _make_segment(domain: str, path: str, text: str, sha: str) -> Segment:
    if not _valid_sha(sha) or _blob_sha(text.encode("utf-8")) != sha:
        raise IncrementalLocatorError(f"{domain}: content does not match source Git blob SHA")
    if not path.startswith("canons/ASCENDANT/") or not path.endswith(".md"):
        raise IncrementalLocatorError(f"{domain}: unexpected canonical source path")
    headings, count = _headers(text)
    lines = _lines(text)
    if count != len(lines):
        raise IncrementalLocatorError("heading/line count mismatch")
    postings = []
    for term in WORDS:
        match = _matcher(term)
        hits = [i for i, line in enumerate(lines, start=1) if match.search(line.lower())]
        postings.append([term, hits])
    meta = {
        "schema": SCHEMA, "authority_mode": SAFETY, "actionable_routes": False,
        "domain": domain, "source_path": path, "source_blob_sha": sha,
        "source_lines": len(lines),
    }
    headings_bytes = _canonical_bytes({
        **meta, "kind": KIND_HEADINGS,
        "heading_fields": ["line", "depth", "literal_title", "section_end_line", "parent_heading_index"],
        "headings": headings,
    })
    body_bytes = _canonical_bytes({
        **meta, "kind": KIND_BODY,
        "matching_contract": "case_insensitive_ascii_word_boundaries_exact_whitelist",
        "terms": postings,
    })
    return Segment(domain, path, sha, text, headings_bytes, body_bytes)


def seed_snapshot(root: Path = ROOT) -> Snapshot:
    """Verify Phase 4a/4b, then transform original pinned source bytes to v2 parts."""
    heading = validate_heading(root)
    body = validate_body(root)
    if heading["observed_main_sha"] != OBSERVED_MAIN or body["observed_main_sha"] != OBSERVED_MAIN:
        raise IncrementalLocatorError("baseline index snapshots disagree")
    sources = _source_texts(root)
    if set(sources) != set(SOURCE_ORDER):
        raise IncrementalLocatorError("baseline source coverage changed")
    segments = {}
    for index, domain in enumerate(SOURCE_ORDER):
        path, text, sha = sources[domain]
        segment = _make_segment(domain, path, text, sha)
        # Check exact original heading and literal posting routes before seeding.
        original = heading["_indexes"][domain]
        rebuilt_headers = json.loads(segment.headings)["headings"]
        rebuilt_body = json.loads(segment.body)["terms"]
        if rebuilt_headers != original["headings"]:
            raise IncrementalLocatorError(f"{domain}: heading seed disagrees with Phase 4a")
        for term_index, (_, hits) in enumerate(rebuilt_body):
            original_post = dict(body["_terms"][term_index][1]).get(index, [])
            if hits != original_post:
                raise IncrementalLocatorError(f"{domain}: body seed disagrees with Phase 4b")
        segments[domain] = segment
    return Snapshot(OBSERVED_MAIN, segments)


def rebuild(
    previous: Snapshot, candidate_main_sha: str,
    source_blob_receipt: dict[str, str], changed_source_text: dict[str, str],
) -> tuple[Snapshot, dict]:
    """One incremental generation from an in-memory verified previous snapshot.

    The receipt is an *unverified externally supplied claim* about a newer
    GitHub commit's seven source blobs. Full-source proof requires an external
    GitHub tree check (not performed here); all outputs remain non-actionable.
    """
    if not _valid_sha(candidate_main_sha) or candidate_main_sha == previous.claimed_main_sha:
        raise IncrementalLocatorError("new 40-character candidate SHA required")
    if (
        type(source_blob_receipt) is not dict
        or set(source_blob_receipt) != set(SOURCE_ORDER)
        or not all(_valid_sha(x) for x in source_blob_receipt.values())
        or type(changed_source_text) is not dict
        or not set(changed_source_text).issubset(SOURCE_ORDER)
        or set(previous.segments) != set(SOURCE_ORDER)
    ):
        raise IncrementalLocatorError("incomplete candidate receipt / unknown source domain")
    replaced = {}
    changed = []
    reused = []
    for domain in SOURCE_ORDER:
        before = previous.segments[domain]
        claimed_source_sha = source_blob_receipt[domain]
        is_changed = before.source_sha != claimed_source_sha
        if is_changed:
            if domain not in changed_source_text or not isinstance(changed_source_text[domain], str):
                raise IncrementalLocatorError(f"{domain}: changed Git blob without its exact source bytes")
            candidate_text = changed_source_text[domain]
            segment = _make_segment(domain, before.path, candidate_text, claimed_source_sha)
            replaced[domain] = segment
            changed.append(domain)
        else:
            if domain in changed_source_text:
                raise IncrementalLocatorError(f"{domain}: redundant or mismatched changed bytes")
            # Reuse both old index blobs, with no re-tokenizing, parsing or post-processing.
            replaced[domain] = before
            reused.append(domain)
    return Snapshot(candidate_main_sha, replaced), {
        "status": "PREVIEW_BUILT_UNVERIFIED",
        "authority_mode": SAFETY,
        "actionable_routes": False,
        "external_same_commit_tree_verification_required": True,
        "old_claimed_main_sha": previous.claimed_main_sha,
        "new_claimed_main_sha": candidate_main_sha,
        "changed_source_domains": changed,
        "unchanged_source_domains": reused,
        "regenerated_physical_index_blobs": len(changed) * 2,
        "reused_physical_index_blobs": len(reused) * 2,
        "invalidated_live_route_cache_domains": list(SOURCE_ORDER),
        "invalidated_live_route_cache_reason": "commit_SHA_advanced_even_if_source_blob_unchanged",
    }


def preview_manifest(snapshot: Snapshot) -> dict:
    if not _valid_sha(snapshot.claimed_main_sha) or set(snapshot.segments) != set(SOURCE_ORDER):
        raise IncrementalLocatorError("incomplete snapshot")
    parts = []
    for domain in SOURCE_ORDER:
        s = snapshot.segments[domain]
        if (
            s.domain != domain
            or _blob_sha(s.text.encode("utf-8")) != s.source_sha
            or s.headings != _make_segment(domain, s.path, s.text, s.source_sha).headings
            or s.body != _make_segment(domain, s.path, s.text, s.source_sha).body
        ):
            raise IncrementalLocatorError(f"{domain}: invalid source/index pair")
        parts.append({
            "domain": domain, "source_path": s.path, "source_blob_sha": s.source_sha,
            "heading_path": f"headings/{domain}.json",
            "heading_blob_sha": _blob_sha(s.headings),
            "body_path": f"body/{domain}.json",
            "body_blob_sha": _blob_sha(s.body),
            "indexed_lines": len(_lines(s.text)),
        })
    return {
        "schema": SCHEMA, "kind": KIND_BUNDLE, "authority_mode": SAFETY,
        "canonical_ref": "main", "canon": "ASCENDANT",
        "claimed_main_sha": snapshot.claimed_main_sha,
        "freshness_verified_by_tool": False, "actionable_routes": False,
        "cutover_status": "BLOCKED",
        "scope": PREVIEW_SCOPE, "sources": parts,
        "limitations": [
            "No live GitHub SHA/tree check occurs in this offline tool; candidate SHA and source receipt can be forged.",
            "Reusing physical index bytes does not authorize reusing runtime route caches across Git commits.",
            "No file here replaces current state, PENDING ledger, stats, character knowledge or source-provenance checks.",
            "The builder emits no answerable source routes and never writes numbered canon.",
        ],
    }


def write_preview(snapshot: Snapshot, output_dir: Path) -> dict:
    """Write only outside the repository and verify all generated blobs by readback."""
    destination = output_dir.expanduser().resolve()
    root = ROOT.resolve()
    if destination == root or destination.is_relative_to(root):
        raise IncrementalLocatorError("output directory must be outside canonical repository")
    if destination.exists():
        raise IncrementalLocatorError("refusing to overwrite an existing directory")
    manifest = preview_manifest(snapshot)  # validate before touching disk
    destination.mkdir(parents=True, exist_ok=False)
    try:
        for row in manifest["sources"]:
            part = snapshot.segments[row["domain"]]
            for subpath, content, sha in (
                (row["heading_path"], part.headings, row["heading_blob_sha"]),
                (row["body_path"], part.body, row["body_blob_sha"]),
            ):
                out = destination / subpath
                out.parent.mkdir(parents=True, exist_ok=True)
                out.write_bytes(content)
                if _blob_sha(out.read_bytes()) != sha:
                    raise IncrementalLocatorError("failed index writeback verification")
        out_manifest = destination / "manifest.json"
        out_manifest.write_bytes(_canonical_bytes(manifest))
        if json.loads(out_manifest.read_text(encoding="utf-8")) != manifest:
            raise IncrementalLocatorError("failed manifest writeback verification")
    except Exception:
        # Leave any partial staging directory visible for forensic cleanup.
        raise
    return {
        "status": "STAGING_ONLY_NOT_LIVE_VERIFIED",
        "directory": str(destination),
        "files_written": 1 + len(SOURCE_ORDER) * 2,
        "index_sha_count": len(SOURCE_ORDER) * 2,
        "actionable_routes": False,
        "claimed_main_sha": snapshot.claimed_main_sha,
    }


def _cli() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    seed = sub.add_parser("seed", help="Write the historical baseline in a NEW directory")
    seed.add_argument("--output-dir", required=True)
    candidate = sub.add_parser("candidate", help="Stage one offline candidate from the pinned baseline")
    candidate.add_argument("--candidate-main-sha", required=True)
    candidate.add_argument("--receipt-json", required=True,
                           help="JSON object with all seven domain->Git blob SHA claims")
    candidate.add_argument("--changed-source-dir", required=True,
                           help="Directory with changed canonical paths relative to its root")
    candidate.add_argument("--output-dir", required=True)
    args = parser.parse_args()
    try:
        previous = seed_snapshot()
        if args.command == "seed":
            result = write_preview(previous, Path(args.output_dir))
        else:
            receipt = json.loads(Path(args.receipt_json).read_text(encoding="utf-8"))
            if not isinstance(receipt, dict) or set(receipt) != set(SOURCE_ORDER):
                raise IncrementalLocatorError("candidate receipt must list all seven source blob SHAs")
            changes = {}
            for domain in SOURCE_ORDER:
                if receipt[domain] != previous.segments[domain].source_sha:
                    src = previous.segments[domain].path
                    root = Path(args.changed_source_dir).resolve()
                    path = (root / src).resolve()
                    if not path.is_relative_to(root) or not path.is_file():
                        raise IncrementalLocatorError(f"{domain}: missing changed source content")
                    changes[domain] = path.read_text(encoding="utf-8")
            built, receipt_result = rebuild(
                previous, args.candidate_main_sha, receipt, changes
            )
            result = {**receipt_result, "write": write_preview(built, Path(args.output_dir))}
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 0
    except (IncrementalLocatorError, OSError, UnicodeError, ValueError, KeyError, TypeError) as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(_cli())
