#!/usr/bin/env python3
"""Fail-closed validation for proposed (never active) canon-section ownership.

Each top-level section of the Character Bible and Relationship Map has one
proposed destination or an explicit reconciliation queue. No fact is promoted.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import re
import sys

from validate_canon_shard_previews import (
    DOMAINS, MIGRATION_ROOT, ShardPreviewError, safe_path, validate_domain
)

ROOT = Path(__file__).resolve().parents[2]
PATH = MIGRATION_ROOT + "/normalization/ownership.json"
DECISIONS = {"entrypoint_preserve", "exact_extraction_candidate", "reconciliation_required"}
EXPECTED_COUNTS = {
    "character_bible": {"entrypoint_preserve": 1, "exact_extraction_candidate": 20, "reconciliation_required": 54},
    "relationship_map": {"entrypoint_preserve": 1, "exact_extraction_candidate": 18, "reconciliation_required": 62},
}


def validate_ownership(root: Path) -> dict:
    root = Path(root).resolve()
    try:
        data = json.loads(safe_path(root, PATH).read_text(encoding="utf-8"))
        if (data.get("schema") != 1
                or data.get("kind") != "NON_AUTHORITY_CANDIDATE_OWNERSHIP"
                or data.get("canon") != "ASCENDANT"
                or data.get("authority_mode") != "preview_only"
                or data.get("status") != "proposal_not_promoted"
                or len(data.get("domains", [])) != len(DOMAINS)
                or set(d["domain"] for d in data["domains"]) != set(DOMAINS)):
            raise ShardPreviewError("ownership map is not a complete inactive preview")
        results = []
        for domain in data["domains"]:
            name = domain["domain"]
            validate_domain(root, name)
            manifest_file = f"{MIGRATION_ROOT}/{name}_preview/manifest.json"
            manifest = json.loads(safe_path(root, manifest_file).read_text(encoding="utf-8"))
            if (data["source_ref"] != manifest["source_ref"]
                    or domain["source_path"] != manifest["source_path"]
                    or domain["source_blob_sha"] != manifest["source_blob_sha"]
                    or domain["source_chars"] != manifest["source_chars"]
                    or domain["source_preview_manifest"] != manifest_file
                    or len(domain["sections"]) != len(manifest["heading_routes"])):
                raise ShardPreviewError(f"{name}: source/section coverage mismatch")
            counts = {key: 0 for key in DECISIONS}
            seen = set()
            cursor = 0
            used_owners = set()
            for index, (original, plan) in enumerate(zip(manifest["heading_routes"], domain["sections"])):
                status = plan.get("decision")
                owner = plan.get("candidate_owner")
                if (status not in DECISIONS or plan.get("can_activate_without_review") is not False
                        or plan["section_id"] in seen or plan["section_id"] != original["id"]
                        or plan["heading"] != original["heading"]
                        or plan["source_start_char"] != original["source_start_char"]
                        or plan["source_end_char"] != original["source_end_char"]
                        or plan["source_part_indices"] != original["part_indices"]
                        or plan["source_start_char"] != cursor
                        or not plan.get("review_reason")):
                    raise ShardPreviewError(f"{name}: invalid ownership at section {index}")
                seen.add(plan["section_id"])
                cursor = plan["source_end_char"]
                counts[status] += 1
                if status == "reconciliation_required":
                    if owner is not None:
                        raise ShardPreviewError(f"{name}: uncertain section assigned premature owner")
                else:
                    if (not isinstance(owner, str)
                            or not re.fullmatch(r"authority/" + re.escape(name)
                                                + r"/[a-z0-9_/]+", owner)
                            or ".." in owner or owner in used_owners):
                        raise ShardPreviewError(f"{name}: invalid or duplicate destination")
                    used_owners.add(owner)
                if status == "entrypoint_preserve" and index != 0:
                    raise ShardPreviewError(f"{name}: only preamble may be preserved entrypoint")
            if cursor != manifest["source_chars"] or counts != EXPECTED_COUNTS[name]:
                raise ShardPreviewError(f"{name}: wrong source coverage or disposition counts")
            results.append({
                "domain": name, "source_sections": len(seen),
                "exact_extraction_candidates": counts["exact_extraction_candidate"],
                "reconciliation_required": counts["reconciliation_required"],
                "entrypoint_sections": counts["entrypoint_preserve"],
                "source_codepoints": cursor,
                "authority_mode": "preview_only",
            })
        return {"status": "PASS", "authority_mode": "preview_only", "domains": results}
    except ShardPreviewError:
        raise
    except (OSError, UnicodeError, json.JSONDecodeError, KeyError, TypeError, IndexError) as exc:
        raise ShardPreviewError(f"malformed proposed ownership plan: {exc}") from exc


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    try:
        print(json.dumps(validate_ownership(args.root), indent=2))
        return 0
    except ShardPreviewError as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
