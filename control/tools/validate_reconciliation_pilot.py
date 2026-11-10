#!/usr/bin/env python3
"""Validate the non-authoritative Umbra reconciliation draft against exact Git sources."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
RELATIVE = (
    "control/migrations/2026-11-10-canon-sharding/"
    "normalization/pilots/umbra"
)
ALLOWED_SOURCE_PATHS = {
    "bible": "canons/ASCENDANT/01_Character_Bible.md",
    "relationships": "canons/ASCENDANT/03_Relationship_Map.md",
    "state": "canons/ASCENDANT/00_CURRENT_STATE.md",
    "ledger": "canons/ASCENDANT/11_LIVE_SESSION_LEDGER.md",
    "mirror": "canons/ASCENDANT/character_sheets/current/Umbra_Character_Sheet.md",
}
HIGH_AUTHORITY = {"bible", "relationships", "state", "ledger"}
DISPOSITIONS = {
    "candidate_current", "untested_capability", "identity_invariant",
    "knowledge_boundary", "resolved_boundary", "agency_invariant",
    "boundary", "item_distinction", "conditional_not_established",
    "professional_boundary", "personal_boundary", "open_disclosure",
}
EXPECTED_CLAIM_IDS = [f"UMB-{n:03d}" for n in range(1, 21)]


class ReconciliationValidationError(ValueError):
    pass


def git_blob_sha(content: bytes) -> str:
    return hashlib.sha1(
        b"blob " + str(len(content)).encode("ascii") + b"\0" + content
    ).hexdigest()


def validate(root: Path = ROOT) -> dict:
    root = Path(root).resolve()
    folder = (root / RELATIVE).resolve()
    if not folder.is_relative_to(root):
        raise ReconciliationValidationError("unsafe pilot directory")
    try:
        data = json.loads((folder / "claims.json").read_text(encoding="utf-8"))
        if (data.get("schema") != 1
                or data.get("kind") != "NON_AUTHORITY_FACT_RECONCILIATION_PILOT"
                or data.get("authority_mode") != "preview_only"
                or data.get("canon") != "ASCENDANT"
                or data.get("subject") != "umbra"
                or data.get("review_status") !=
                "provisional_source_crosschecked_not_activated"
                or not re.fullmatch(r"[0-9a-f]{40}", data.get("source_ref", ""))):
            raise ReconciliationValidationError("wrong pilot identity or activation status")
        if set(data.get("sources", {})) != set(ALLOWED_SOURCE_PATHS):
            raise ReconciliationValidationError("unexpected source files")
        originals: dict[str, str] = {}
        for key, allowed in ALLOWED_SOURCE_PATHS.items():
            meta = data["sources"][key]
            if meta.get("path") != allowed:
                raise ReconciliationValidationError(f"{key} was routed outside its allowed canon")
            original_path = (root / allowed).resolve()
            if not original_path.is_relative_to(root):
                raise ReconciliationValidationError("source path escapes repository")
            raw = original_path.read_bytes()
            if git_blob_sha(raw) != meta.get("blob_sha"):
                raise ReconciliationValidationError(f"source version is stale: {key}")
            originals[key] = raw.decode("utf-8")

        claims = data.get("claims")
        if not isinstance(claims, list) or [c.get("id") for c in claims] != EXPECTED_CLAIM_IDS:
            raise ReconciliationValidationError("pilot claim set has missing or duplicate IDs")
        evidence_count = 0
        for claim in claims:
            ident = claim["id"]
            if (claim.get("requires_human_review_before_activation") is not True
                    or claim.get("provisional_disposition") not in DISPOSITIONS
                    or not isinstance(claim.get("summary"), str)
                    or len(claim["summary"]) < 15):
                raise ReconciliationValidationError(f"invalid provisional claim {ident}")
            anchors = claim.get("evidence")
            if not isinstance(anchors, list) or not anchors:
                raise ReconciliationValidationError(f"no evidence for {ident}")
            if not any(a.get("source_key") in HIGH_AUTHORITY for a in anchors):
                raise ReconciliationValidationError(f"only a lower-tier mirror supports {ident}")
            for anchor in anchors:
                key = anchor.get("source_key")
                if key not in originals:
                    raise ReconciliationValidationError(f"unknown evidence source for {ident}")
                text = anchor.get("exact_text")
                begin, end = anchor.get("start_char"), anchor.get("end_char")
                if (not isinstance(text, str) or len(text) < 12
                        or not isinstance(begin, int) or isinstance(begin, bool)
                        or not isinstance(end, int) or isinstance(end, bool)
                        or not 0 <= begin < end <= len(originals[key])
                        or originals[key][begin:end] != text):
                    raise ReconciliationValidationError(f"tampered evidence offset/quote for {ident}")
                evidence_count += 1

        drafts = (
            (folder / "PERSONA_DRAFT.md").read_text(encoding="utf-8"),
            (folder / "RELATIONSHIP_DRAFT.md").read_text(encoding="utf-8"),
        )
        if any("NOT CANON" not in d.splitlines()[0] for d in drafts):
            raise ReconciliationValidationError("missing non-authoritative draft label")
        for ident in EXPECTED_CLAIM_IDS:
            if not any(f"[{ident}]" in d for d in drafts):
                raise ReconciliationValidationError(f"unreferenced claim {ident}")
        return {
            "status": "PASS", "authority_mode": "preview_only",
            "claims": len(claims), "source_anchors": evidence_count,
            "source_files": len(originals), "drafts": len(drafts),
            "all_claims_blocked_from_activation": True,
        }
    except ReconciliationValidationError:
        raise
    except (OSError, UnicodeError, json.JSONDecodeError, KeyError, TypeError) as exc:
        raise ReconciliationValidationError(f"invalid pilot: {exc}") from exc


if __name__ == "__main__":
    try:
        print(json.dumps(validate(), indent=2))
    except ReconciliationValidationError as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}), file=sys.stderr)
        sys.exit(1)
