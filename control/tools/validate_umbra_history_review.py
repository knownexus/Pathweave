#!/usr/bin/env python3
"""Fail-closed integrity checks for Umbra's fact-level historical review.

Verifies exact textual provenance and indexed coverage. Does NOT approve
canonical promotion or certify the truth of a semantic interpretation.
"""
from __future__ import annotations

import json
from pathlib import Path
import re
import sys

from validate_canon_shard_previews import MIGRATION_ROOT, safe_path
from validate_reconciliation_pilot import validate as validate_claims
from validate_subject_route_previews import validate_subject_routes

ROOT = Path(__file__).resolve().parents[2]
PILOT = MIGRATION_ROOT + "/normalization/pilots/umbra"
HISTORY = PILOT + "/HISTORY_TRANSITIONS.json"
SOURCE_PATHS = {
    "bible": "canons/ASCENDANT/01_Character_Bible.md",
    "relationships": "canons/ASCENDANT/03_Relationship_Map.md",
    "state": "canons/ASCENDANT/00_CURRENT_STATE.md",
}
EXPECTED_IDS = [f"REL-{i:03d}" for i in range(1, 11)]
REVIEW_TYPES = {
    "status_supersession", "later_addition_not_retroactive", "state_advancement",
    "bounded_professional_role", "unchanged_conditional", "personhood_transition",
    "proposal_progress", "continuity_invariant",
}
EXPECTED_DOMAINS = {"character_bible": 39, "relationship_map": 37}


class HistoricalReviewError(ValueError):
    pass


def _read_json(root: Path, relative: str) -> dict:
    data = json.loads(safe_path(root, relative).read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise HistoricalReviewError("JSON root is not an object")
    return data


def validate_history(root: Path = ROOT) -> dict:
    root = Path(root).resolve()
    try:
        validate_claims(root)
        validate_subject_routes(root)
        doc = _read_json(root, HISTORY)
        claims = _read_json(root, PILOT + "/claims.json")
        if (doc.get("schema") != 1
                or doc.get("kind") != "NON_AUTHORITY_UMBRA_HISTORY_REVIEW"
                or doc.get("authority_mode") != "preview_only"
                or doc.get("status") != "claim_level_review_only_not_promoted"
                or doc.get("canon") != "ASCENDANT"
                or not re.fullmatch(r"[0-9a-f]{40}", doc.get("source_ref", ""))):
            raise HistoricalReviewError("history not marked as an inactive preview")
        if set(doc.get("sources", {})) != set(SOURCE_PATHS):
            raise HistoricalReviewError("unexpected or missing original sources")

        text_sources = {}
        for key, path in SOURCE_PATHS.items():
            meta = doc["sources"][key]
            if meta.get("path") != path:
                raise HistoricalReviewError(f"wrong source path: {key}")
            # Original canonical files were already SHA validated by the
            # source-shard and claims validators above.
            text_sources[key] = safe_path(root, path).read_text(encoding="utf-8")
            if meta.get("blob_sha") != claims["sources"][key]["blob_sha"]:
                raise HistoricalReviewError(f"stale or replaced source {key}")

        transitions = doc.get("transitions")
        if (not isinstance(transitions, list)
                or [t.get("id") for t in transitions] != EXPECTED_IDS):
            raise HistoricalReviewError("missing, duplicate or reordered transitions")
        known_claims = {c["id"] for c in claims["claims"]}
        source_anchors: dict[str, set[str]] = {d: set() for d in EXPECTED_DOMAINS}
        anchors = 0
        for transition in transitions:
            name = transition["id"]
            if (transition.get("disposition") not in REVIEW_TYPES
                    or transition.get("scope") != "claim_only_not_whole_source_section"
                    or transition.get("requires_review_before_activation") is not True
                    or not transition.get("provisional_interpretation")
                    or not set(transition.get("related_claim_ids", [])) <= known_claims
                    or not transition.get("related_claim_ids")
                    or len(transition.get("evidence", [])) < 2):
                raise HistoricalReviewError(f"unsafe fact-level disposition {name}")
            for e in transition["evidence"]:
                key = e.get("source_key")
                if key not in SOURCE_PATHS:
                    raise HistoricalReviewError(f"{name}: unregistered evidence source")
                source = text_sources[key]
                st, en, quote = e.get("source_start_char"), e.get("source_end_char"), e.get("exact_text")
                if (type(st) is not int or type(en) is not int
                        or not isinstance(quote, str) or len(quote) < 12
                        or not 0 <= st < en <= len(source)
                        or source[st:en] != quote):
                    raise HistoricalReviewError(f"{name}: evidence offset or quotation changed")
                if key == "state":
                    if e.get("section_id") is not None:
                        raise HistoricalReviewError(f"{name}: invented state section route")
                else:
                    domain = "character_bible" if key == "bible" else "relationship_map"
                    manifest = _read_json(root, f"{MIGRATION_ROOT}/{domain}_preview/manifest.json")
                    section = next(
                        (r for r in manifest["heading_routes"] if r["id"] == e.get("section_id")), None
                    )
                    if (section is None or st < section["source_start_char"]
                            or en > section["source_end_char"]):
                        raise HistoricalReviewError(f"{name}: evidence outside declared source section")
                    source_anchors[domain].add(section["id"])
                anchors += 1

        coverage = doc.get("coverage")
        if not isinstance(coverage, list):
            raise HistoricalReviewError("missing section coverage")
        expected = []
        for domain, count in EXPECTED_DOMAINS.items():
            mf_name = f"{MIGRATION_ROOT}/{domain}_preview/manifest.json"
            index_name = f"{MIGRATION_ROOT}/subject_routes/{domain}.json"
            if (doc["original_route_manifests"].get(domain) != mf_name
                    or doc["route_index_paths"].get(domain) != index_name):
                raise HistoricalReviewError("incorrect route declarations")
            mf = _read_json(root, mf_name)
            idx = _read_json(root, index_name)
            subject_hits = idx["subject_routes"]["umbra"]
            if len(subject_hits) != count:
                raise HistoricalReviewError(f"{domain}: source hit set changed")
            for section_i, mentions, _heading_hit in subject_hits:
                sec = mf["heading_routes"][section_i]
                all_matches = [
                    t["id"] for t in transitions
                    if any(e.get("section_id") == sec["id"] for e in t["evidence"])
                ]
                expected.append({
                    "domain": domain, "source_section_id": sec["id"],
                    "source_start_char": sec["source_start_char"],
                    "source_end_char": sec["source_end_char"],
                    "heading": sec["heading"],
                    "preview_part_indices": sec["part_indices"],
                    "literal_umbra_mentions": mentions,
                    "transition_ids": all_matches,
                    "full_section_reconciliation": "still_pending",
                    "scope_note": (
                        "Only cited individual facts evaluated; mixed-topic section not closed."
                        if all_matches
                        else "Indexed Umbra mention only; may be incidental or historical."
                    ),
                })
        if coverage != expected:
            raise HistoricalReviewError("incomplete, tampered or prematurely closed source coverage")
        if len(coverage) != 76 or anchors != 25:
            raise HistoricalReviewError("unexpected review evidence totals")
        reviewed = sum(bool(r["transition_ids"]) for r in coverage)
        if reviewed != 15:
            raise HistoricalReviewError("unexpected claim-level section coverage")
        for file_name in ("HISTORY_REVIEW.md", "PERSONA_DRAFT.md", "RELATIONSHIP_DRAFT.md"):
            contents = safe_path(root, PILOT + "/" + file_name).read_text(encoding="utf-8")
            if "NOT CANON" not in contents.splitlines()[0]:
                raise HistoricalReviewError("review text appears to claim authority")
        return {
            "status": "PASS", "authority_mode": "preview_only",
            "fact_transitions": len(transitions), "exact_anchors": anchors,
            "source_sections_indexed": len(coverage),
            "sections_with_fact_level_reviews": reviewed,
            "sections_requiring_full_review": len(coverage),
            "original_sources_modified": False,
        }
    except HistoricalReviewError:
        raise
    except (OSError, UnicodeError, ValueError, TypeError, KeyError, IndexError, json.JSONDecodeError) as exc:
        raise HistoricalReviewError(f"invalid or stale history review: {exc}") from exc


if __name__ == "__main__":
    try:
        print(json.dumps(validate_history(), indent=2))
    except HistoricalReviewError as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}), file=sys.stderr)
        sys.exit(1)
