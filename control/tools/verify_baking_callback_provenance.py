#!/usr/bin/env python3
"""Phase 4h: source-adjudicated callback evidence and knowledge-scope regression.

Reads pinned repository sources, NOT live GitHub HEAD. Source terms are
human-authored probes selected after reading the transcript; this does NOT
measure general semantic recall or license story/character knowledge.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

from audit_pinned_retrieval_quality import (
    ROOT, OBSERVED_MAIN, BAKING_REFERENCE, BAKING_MANIFEST, BAKING_SHARD,
    MISMATCH_CASE, audit as quality_audit,
)
from route_canon_heading_locator import _blob_sha

BASE = "canons/ASCENDANT/"
SOURCES = {
    "reference": (BAKING_REFERENCE, "8792d80d77229d12498e00f9c638e90c4efe7497"),
    "manifest": (BAKING_MANIFEST, "93dc1e9ae8a11659b2964171d7bc943b9a71d593"),
    "shard": (BAKING_SHARD, "0a8ba1647e85bf73d78d59fd826540d2cbcf6788"),
    "packages": (BASE + "transcripts/packages.yaml", "cfff8f29c9d2da1f3c105ccc4f63727166b04844"),
    "provenance": (BASE + "reference/00_REVERSE_PROVENANCE_MAP.md", "17108e4c4eabe19beb4c9aee8b236bb762a1f37b"),
    "callback_index": (
        BASE + "reference/transcript_callback_index/00_TRANSCRIPT_CALLBACK_INDEX.md",
        "86a3e8e4e131358a9c829c0788f5711af86e333e",
    ),
    "callback_chunk": (
        BASE + "reference/transcript_callback_index/033_ASCENDANT_Sealed_Live_Spools_Parts7_to8.md",
        "e2a1dd58159102af8c9020e5ba61f6e9d7815d64",
    ),
    "boundaries": (BASE + "reference/00_CALLBACK_KNOWLEDGE_BOUNDARIES.md", "d5fc3b689b4192727a235381812f9e91cd8194ca"),
    "invariants": (BASE + "07a_Communication_and_Knowledge_Invariants.md", "f5d0010bdbab9d5854e9327582995bdf6ef2093a"),
}
PACKAGE_ID = "TX-ASC-20261018-004"
REFERENCE_ID = "REF-ASC-MIRA-BAKING-001"
SHARD_SHA256 = "2f1cd930f6c9638e981b7b2defb7e01f2de37d62daac2fe717e24bcf2c1b1c58"

# Each probe is manually labeled from source, not a model-produced judgement or
# a natural-language router. All probes end with "no answer authorization".
EVIDENCE_PROBES = (
    ("phill_reports_after_hunt", 16, "USER", "I came home from a hunt"),
    ("mira_is_good_cook_report", 16, "USER", "Mira is a great cook by the way."),
    ("mira_disputes_bomb_metaphor", 17, "ASSISTANT", "That is a deeply unfair description."),
    ("phill_absent_for_baking_itself", 18, "USER", "I unfortunately was out hunting dinner."),
    ("flour_and_eggs_secondhand", 18, "USER", "the flour attacked her and the eggs were being unreasonable"),
    ("mira_concedes_metaphor", 19, "ASSISTANT", "I hate that this is technically accurate."),
    ("mira_eggs_explanation", 19, "ASSISTANT", "They were not behaving the way eggs ought to behave."),
    ("ordinary_recipe_lava_cake", 20, "USER", "she once baked me a lovely lava cake"),
    ("cake_mix_bowl_callback", 24, "USER", "She once cleaned a bowl full of cake mix"),
)
NEGATIVE_GUARDS = (
    ("explosion_as_literal_event", "No actual explosion"),
    ("sentient_flour_as_mechanic", "sentient flour"),
    ("abnormal_egg_mechanics", "abnormal egg mechanics"),
    ("invented_exact_baking_date", "exact date"),
    ("invented_cause_of_mistake", "actual chain of mistakes"),
)
MANIFEST_REQUIRED = {
    "schema": "pathweave-transcript-package/v1",
    "transcript_id": PACKAGE_ID,
    "canon": "ASCENDANT",
    "status": "immutable",
    "canon_effect": "evidence_only",
    "source_sha256": SHARD_SHA256,
    "git_blob": SOURCES["shard"][1],
    "sha256": SHARD_SHA256,
    "messages_start": "0001",
    "messages_end": "0041",
    "message_count": "41",
    "bytes": "24959",
}
MARKER = re.compile(r"^### (USER|ASSISTANT)$", flags=re.MULTILINE)


class CallbackEvidenceError(ValueError):
    pass


def _read_verified(root: Path, kind: str) -> tuple[str, int]:
    relative, expected = SOURCES[kind]
    file = root / relative
    if file.is_symlink() or not file.is_file():
        raise CallbackEvidenceError(f"{kind}: missing/symlinked source")
    raw = file.read_bytes()
    if _blob_sha(raw) != expected:
        raise CallbackEvidenceError(f"{kind}: checked-in source Git blob SHA mismatch")
    try:
        return raw.decode("utf-8", errors="strict"), len(raw)
    except UnicodeError as exc:
        raise CallbackEvidenceError(f"{kind}: not strict UTF-8") from exc


def _field(text: str, name: str) -> str:
    matches = re.findall(r"^" + re.escape(name) + r":\s*(.*?)\s*$", text, re.MULTILINE)
    if len(matches) != 1:
        raise CallbackEvidenceError(f"manifest: missing/ambiguous {name}")
    return matches[0].strip()


def _messages(shard: str) -> dict[int, dict]:
    marks = list(MARKER.finditer(shard))
    if len(marks) != 41:
        raise CallbackEvidenceError("source transcript has wrong retained-visible message count")
    messages = {}
    for i, mark in enumerate(marks):
        next_start = marks[i + 1].start() if i + 1 < len(marks) else len(shard)
        body = shard[mark.end():next_start].strip()
        if not body:
            raise CallbackEvidenceError("empty transcript message")
        line = shard.count("\n", 0, mark.start()) + 1
        messages[i + 1] = {
            "role": mark.group(1),
            "header_line": line,
            "end_line": shard.count("\n", 0, next_start) + 1,
            "text": body,
        }
    if messages[1]["role"] != "ASSISTANT" or messages[41]["role"] != "ASSISTANT":
        raise CallbackEvidenceError("transcript package boundary or ordinal ordering changed")
    return messages


def verify(root: Path = ROOT, verified_main_sha: str | None = None) -> dict:
    if verified_main_sha != OBSERVED_MAIN:
        return {
            "status": "BLOCKED_STALE_OR_UNVERIFIED_MAIN",
            "authority_mode": "preview_only",
            "actionable_routes": False,
            "authorized_answers": 0,
            "transcript_messages_reviewed": 0,
        }
    # This is an immutable *historical snapshot* proof; only an external
    # caller's independently checked current SHA can satisfy this input,
    # and the result is still not live source authority.
    previous = quality_audit(ROOT, independently_verified_main_sha=OBSERVED_MAIN)
    if previous["status"] != "PASS_WITH_SEMANTIC_NO_GO":
        raise CallbackEvidenceError("prior pinned source-quality gate has not passed")
    if previous["lexically_unique_but_wrong_subject"] != 1:
        raise CallbackEvidenceError("known negative baking route no longer rejected")
    root = root.resolve()
    sources = {key: _read_verified(root, key) for key in SOURCES}
    docs = {key: value[0] for key, value in sources.items()}
    man = docs["manifest"]
    for name, expected in MANIFEST_REQUIRED.items():
        if _field(man, name) != expected:
            raise CallbackEvidenceError(f"manifest {name}: source/ordinal mismatch")
    raw_shard = (root / SOURCES["shard"][0]).read_bytes()
    if hashlib.sha256(raw_shard).hexdigest() != SHARD_SHA256:
        raise CallbackEvidenceError("transcript shard SHA-256 differs from package manifest")
    if len(raw_shard) != 24959:
        raise CallbackEvidenceError("transcript shard bytes differ from manifest")

    for key in ("reference", "provenance", "callback_index", "callback_chunk", "packages"):
        if PACKAGE_ID not in docs[key]:
            raise CallbackEvidenceError(f"{key}: missing exact transcript package reference")
    for key in ("reference", "provenance", "callback_index"):
        if REFERENCE_ID not in docs[key]:
            raise CallbackEvidenceError(f"{key}: focused callback reference ID missing")
    if "msgs **0016–0019**" not in docs["provenance"]:
        raise CallbackEvidenceError("reverse provenance msg ordinals missing")
    if "messages 0016–0019" not in docs["reference"]:
        raise CallbackEvidenceError("reference msg ordinals missing")
    if "REF-ASC-MIRA-BAKING-001" not in docs["callback_chunk"]:
        # The callback chunk pre-dates the focused reference but needs the
        # right topic and source package, not a fabricated reference.
        if "flour" not in docs["callback_chunk"].lower():
            raise CallbackEvidenceError("callback index shard omitted baking topic")

    # Distinguish the subsequent verbal retelling from historical witnesses.
    ref = docs["reference"]
    required_scope_guards = (
        "not witnessed by that whole group", "Do not give absent characters",
        "Phill witnessed the aftermath", "not its cause",
    )
    for statement in required_scope_guards:
        if statement not in ref:
            raise CallbackEvidenceError("missing audience/eyewitness scope guard")
    if "Relationship ≠ communication channel ≠ perception ≠ knowledge" not in docs["invariants"]:
        raise CallbackEvidenceError("communication/knowledge invariant lost")
    if "Known by / witnessed by" not in docs["boundaries"]:
        raise CallbackEvidenceError("callback boundary guard lost")

    messages = _messages(docs["shard"])
    positive = []
    for case_id, ordinal, role, anchor in EVIDENCE_PROBES:
        message = messages[ordinal]
        if message["role"] != role or anchor not in message["text"]:
            raise CallbackEvidenceError(f"{case_id}: wrong role/message or unsupported source anchor")
        positive.append({
            "id": case_id,
            "source_package": PACKAGE_ID,
            "source_blob_sha": SOURCES["shard"][1],
            "source_ordinal": ordinal,
            "archive_role": role,
            "source_header_line": message["header_line"],
            "evidence_class": "exact_message_text_exists_at_pinned_source",
            "answer_authorized": False,
            "not_a_character_knowledge_grant": True,
        })
    negatives = []
    for case_id, anchor in NEGATIVE_GUARDS:
        if anchor not in ref:
            raise CallbackEvidenceError(f"{case_id}: missing explicit non-inference guard")
        negatives.append({
            "id": case_id,
            "disposition": "BLOCK_UNESTABLISHED_LITERALIZATION_OR_CAUSAL_DETAIL",
            "scope_source": SOURCES["reference"][0],
            "character_knowledge_granted": False,
        })

    total_source_bytes = sum(size for _, size in sources.values())
    return {
        "status": "PASS_SOURCE_PROVENANCE_ONLY_NOT_SEMANTIC_DEPLOYMENT",
        "authority_mode": "preview_only",
        "actionable_routes": False,
        "observed_main_sha": OBSERVED_MAIN,
        "cutover_status": "BLOCKED",
        "wrong_subject_lexical_route_rejected": True,
        "correct_reference": SOURCES["reference"][0],
        "package_id": PACKAGE_ID,
        "manifest_blob_sha": SOURCES["manifest"][1],
        "source_shard_blob_sha": SOURCES["shard"][1],
        "source_shard_sha256": SHARD_SHA256,
        "source_messages_total": 41,
        "source_messages_authored_by_player": sum(m["role"] == "USER" for m in messages.values()),
        "source_messages_assistant_narration": sum(m["role"] == "ASSISTANT" for m in messages.values()),
        "verified_evidence_probe_count": len(positive),
        "explicit_non_inference_guard_count": len(negatives),
        "verified_source_files": len(sources),
        "all_verified_source_blob_bytes": total_source_bytes,
        "core_evidence_full_bytes": sum(sources[k][1] for k in ("reference", "manifest", "shard")),
        "historical_eyewitness_boundary": "Phill_observed_aftermath_not_baking_process",
        "historical_vs_retelling_audience": "distinguished_no_automatic_knowledge_transfer",
        "automatic_story_answers_authorized": 0,
        "automated_character_knowledge_grants": 0,
        "provenance_complete_for_selected_callback": True,
        "end_to_end_retrieval_latency_measured": False,
        "standalone_github_live_token_tested": False,
        "general_natural_language_relevance_measured": False,
        "evidence_probes": positive,
        "non_inference_guards": negatives,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live-main-sha")
    parser.add_argument("--summary", action="store_true")
    args = parser.parse_args()
    try:
        result = verify(verified_main_sha=args.live_main_sha)
        if args.summary:
            result.pop("evidence_probes", None)
            result.pop("non_inference_guards", None)
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 0 if result["status"].startswith("PASS_") else 2
    except (CallbackEvidenceError, OSError, ValueError, KeyError, TypeError) as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
