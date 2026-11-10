#!/usr/bin/env python3
"""Check additional Umbra historical review cases and the 61-section triage queue.

This is non-authoritative, *claim-level* review. Every containing source
section remains open for comprehensive semantic reconciliation.
"""
from __future__ import annotations

import json
from pathlib import Path
import re
import sys

from validate_umbra_history_review import (
    HISTORY, MIGRATION_ROOT, HistoricalReviewError, validate_history
)
from validate_umbra_passages import SUBDIR, UmbraPassageError, validate as validate_passages
from validate_canon_shard_previews import safe_path

ROOT = Path(__file__).resolve().parents[2]
PATH = MIGRATION_ROOT + "/normalization/pilots/umbra/FOLLOWUP_REVIEW.json"
DOMAINS = {
    "character_bible": "canons/ASCENDANT/01_Character_Bible.md",
    "relationship_map": "canons/ASCENDANT/03_Relationship_Map.md",
}
KNOWN_STATUSES = {
    "historical_portrayal_context", "prior_relationship_not_comparison",
    "current_portrayal_candidate", "independent_interests_guard",
    "professional_training_boundary", "strict_character_knowledge",
    "cover_identity_guard", "unimplemented_governance_plan",
    "item_and_companion_provenance", "audience_knowledge_guard",
    "secret_identity_guard", "disclosure_permission_guard",
    "planned_vs_built", "no_automatic_employment",
    "agency_without_invented_resolution",
}
PRIVATE = re.compile(
    r"private|secret|knowledge|consent|cover|identity|memory|restrict|"
    r"disclos|vex.dm|confidential", re.I
)
COMMITMENT = re.compile(
    r"promis|propos|trial|appoint|plan|want(?:s|ed)? to|offer|agreed|"
    r"permission|contract|court|authority", re.I
)


class FollowupReviewError(ValueError):
    pass


def _json(root: Path, relative: str) -> dict:
    obj = json.loads(safe_path(root, relative).read_text(encoding="utf-8"))
    if not isinstance(obj, dict):
        raise FollowupReviewError("JSON object required")
    return obj


def validate(root: Path = ROOT) -> dict:
    root = Path(root).resolve()
    try:
        old_receipt = validate_history(root)
        passage_receipt = validate_passages(root)
        old = _json(root, HISTORY)
        data = _json(root, PATH)
        if (data.get("schema") != 1
                or data.get("kind") != "NON_AUTHORITY_UMBRA_FOLLOWUP_HISTORY"
                or data.get("authority_mode") != "preview_only"
                or data.get("canon") != "ASCENDANT"
                or not re.fullmatch(r"[0-9a-f]{40}", data.get("source_ref", ""))
                or set(data.get("source_blobs", {})) != set(DOMAINS)):
            raise FollowupReviewError("follow-up is not a scoped, pinned preview")

        source = {}
        preview, passage = {}, {}
        for domain, path in DOMAINS.items():
            meta = data["source_blobs"][domain]
            preview[domain] = _json(
                root, f"{MIGRATION_ROOT}/{domain}_preview/manifest.json"
            )
            passage[domain] = _json(root, f"{SUBDIR}/{domain}/manifest.json")
            if (meta != {"path": path, "sha": preview[domain]["source_blob_sha"]}
                    or meta["sha"] != passage[domain]["source_blob_sha"]):
                raise FollowupReviewError(f"{domain}: source version changed")
            source[domain] = safe_path(root, path).read_text(encoding="utf-8")

        cases = data.get("cases")
        if (not isinstance(cases, list) or len(cases) != 15
                or [x.get("id") for x in cases]
                    != [f"UHR-{i:03d}" for i in range(11, 26)]):
            raise FollowupReviewError("missing/duplicate candidate cases")
        linked: dict[tuple[str, str], list[str]] = {}
        anchor_total = 0
        for item in cases:
            if (item.get("scope") != "individual_evidence_only"
                    or item.get("requires_review_before_activation") is not True
                    or item.get("provisional_disposition") not in KNOWN_STATUSES
                    or not item.get("interpretation")
                    or not item.get("title")
                    or len(item.get("evidence", [])) < 2):
                raise FollowupReviewError(f"unsafe status or missing evidence: {item.get('id')}")
            for e in item["evidence"]:
                domain, quote = e.get("domain"), e.get("exact_text")
                if domain not in DOMAINS or not isinstance(quote, str):
                    raise FollowupReviewError("evidence contains unknown domain")
                mf = preview[domain]
                section = next(
                    (r for r in mf["heading_routes"] if r["id"] == e.get("section_id")),
                    None
                )
                st, en = e.get("start_char"), e.get("end_char")
                if (section is None or type(st) is not int or type(en) is not int
                        or not section["source_start_char"] <= st < en
                            <= section["source_end_char"]
                        or e.get("source_path") != mf["source_path"]
                        or e.get("source_blob_sha") != mf["source_blob_sha"]
                        or source[domain][st:en] != quote):
                    raise FollowupReviewError("incorrect exact-source anchor or section")
                key = (domain, section["id"])
                linked.setdefault(key, [])
                if item["id"] not in linked[key]:
                    linked[key].append(item["id"])
                anchor_total += 1

        if anchor_total != 32:
            raise FollowupReviewError("expected 32 source anchors")
        old_unreviewed = [
            row for row in old["coverage"] if not row["transition_ids"]
        ]
        if len(old_unreviewed) != 61:
            raise FollowupReviewError("prior unresolved queue has changed")
        unresolved = data.get("unresolved_queue")
        if not isinstance(unresolved, list) or len(unresolved) != len(old_unreviewed):
            raise FollowupReviewError("incomplete follow-up triage")
        previously_reviewed_keys = {
            (r["domain"], r["source_section_id"])
            for r in old["coverage"] if r["transition_ids"]
        }
        # Reusing a previously reviewed section for a DIFFERENT fact is allowed;
        # only previously untargeted sections count toward new coverage.
        for actual, prior in zip(unresolved, old_unreviewed):
            domain = prior["domain"]
            key = (domain, prior["source_section_id"])
            paragraphs = [
                p for p in passage[domain]["paragraphs"]
                if p["section_id"] == prior["source_section_id"]
            ]
            span = source[domain][
                prior["source_start_char"]:prior["source_end_char"]
            ]
            priority = (
                "P1_identity_knowledge" if PRIVATE.search(span) else
                "P2_boundary_commitment" if COMMITMENT.search(span) else
                "P3_portrayal_incidental"
            )
            candidates = linked.get(key, [])
            expected = {
                "domain": domain,
                "source_section_id": prior["source_section_id"],
                "heading": prior["heading"],
                "source_start_char": prior["source_start_char"],
                "source_end_char": prior["source_end_char"],
                "source_blob_sha": preview[domain]["source_blob_sha"],
                "paragraph_ids": [p["id"] for p in paragraphs],
                "selected_paragraph_ids": [
                    p["id"] for p in paragraphs if p["selected"]
                ],
                "literal_umbra_mentions": prior["literal_umbra_mentions"],
                "priority": priority,
                "scope_status": ("targeted_evidence_added" if candidates
                                 else "not_yet_targeted"),
                "new_case_ids": candidates,
                "full_section_reconciliation": "still_pending",
                "notes": (
                    "Only quoted fact-level evidence reviewed; unrelated content remains open."
                    if candidates else
                    "Requires source-led semantic review; literal mention may be incidental and is not evidence of current status."
                )
            }
            if actual != expected:
                raise FollowupReviewError(
                    f"bad paragraph coverage, triage or status: {key}"
                )

        newly_touched = sum(bool(row["new_case_ids"]) for row in unresolved)
        if newly_touched != 19 or len(linked) != 20:
            raise FollowupReviewError("unexpected section evidence coverage")
        remaining = sum(not row["new_case_ids"] for row in unresolved)
        if remaining != 42:
            raise FollowupReviewError("uncited sections incorrectly closed")
        return {
            "status": "PASS", "authority_mode": "preview_only",
            "new_claim_level_cases": len(cases), "exact_anchors": anchor_total,
            "previously_untargeted_sections": 61,
            "newly_targeted_sections": newly_touched,
            "still_without_targeted_review": remaining,
            "all_full_section_reviews_pending": True,
            "original_canon_files_changed": False,
        }
    except FollowupReviewError:
        raise
    except (OSError, UnicodeError, ValueError, TypeError, KeyError,
            IndexError, json.JSONDecodeError, HistoricalReviewError,
            UmbraPassageError) as exc:
        raise FollowupReviewError(f"invalid follow-up casebook: {exc}") from exc


if __name__ == "__main__":
    try:
        print(json.dumps(validate(), indent=2))
    except FollowupReviewError as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}), file=sys.stderr)
        sys.exit(1)
