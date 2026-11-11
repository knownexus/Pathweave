#!/usr/bin/env python3
"""Fail-closed reference resolver for Pathweave's saved scene endpoint.

This is a tested PORTING CONTRACT for the managed Pathweave Site backend,
not a deployed server patch. Only the current state's leading top-level
Saved endpoint and active Resume instruction are valid resume anchors.
Historical/superseded sections are never eligible to populate scene.location.

A location match is structural consistency only; it is NOT full roleplay
grounding, knowledge/consent review, or proof no unsaved chat turns exist.
"""
from __future__ import annotations

import re

SAVED = re.compile(r"^\*\*Saved endpoint:\*\*\s*(.+?)\s*$", re.M)
RESUME = re.compile(r"^## Resume instruction\b[^\n]*$", re.M)
EXACT = re.compile(
    r"\*\*Exact endpoint\*\*\s*\x60(TX-[A-Z]+-\d{8}-\d+)\x60\s*msg\s+(\d+)",
    re.I,
)
SAVED_REF = re.compile(
    r"\x60(TX-[A-Z]+-\d{8}-\d+)\x60\s*msg\s+(\d+)",
    re.I,
)
BOLD_LOCATION = re.compile(r"\x60TX-[A-Z]+-\d{8}-\d+\x60\s*msg\s+\d+\s*,\s*\*\*(.+?)\*\*", re.I)
OLDER = re.compile(r"^## Earlier checkpoint endpoint\b[^\n]*\bsuperseded\b[^\n]*$", re.I | re.M)
WHEN_WHERE = re.compile(r"^\*\*When/where:\*\*\s*(.*?)\s*$", re.M)
ACTIVE_LOCATION = re.compile(r"^\*\*Location:\*\*\s*([^\n]+)", re.M)


class EndpointSelectionError(ValueError):
    pass


def _norm(text: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[*\x60]", "", text)).strip().casefold().rstrip(".")


def inspect_saved_endpoint(current_state: str, candidate_scene_location: str | None) -> dict:
    """Return an integrity gate, never a story or character-knowledge answer."""
    if not isinstance(current_state, str) or not current_state.strip():
        raise EndpointSelectionError("missing canonical current state")
    if candidate_scene_location is not None and not isinstance(candidate_scene_location, str):
        raise EndpointSelectionError("bad candidate scene location")

    # The leading unsectioned state header is the current save. A later
    # historical subheading must never win by occurrence or recency.
    heading = re.search(r"^##\s", current_state, flags=re.M)
    preamble = current_state[:heading.start()] if heading else current_state
    saved_lines = SAVED.findall(preamble)
    if len(saved_lines) != 1:
        raise EndpointSelectionError("expected exactly one leading Saved endpoint")
    saved_line = saved_lines[0]
    refs = SAVED_REF.findall(saved_line)
    if len(refs) != 1:
        raise EndpointSelectionError("missing or ambiguous saved transcript/msg anchor")
    saved_tx, saved_msg = refs[0]
    match = BOLD_LOCATION.search(saved_line)
    if not match:
        raise EndpointSelectionError("current saved endpoint location lacks explicit marker")
    canonical_location = match.group(1).strip()
    if not canonical_location:
        raise EndpointSelectionError("empty current saved endpoint location")

    # A named active resume section can corroborate the header but cannot
    # silently supersede it. If both give different exact endpoints, block.
    resume_matches = list(RESUME.finditer(current_state))
    if resume_matches:
        latest = resume_matches[-1]
        section_tail = current_state[latest.end():]
        boundary = re.search(r"^##\s", section_tail, re.M)
        resume_body = section_tail[:boundary.start()] if boundary else section_tail
        exact = EXACT.findall(resume_body)
        if len(exact) != 1 or (exact[0][0].casefold(), int(exact[0][1])) != (
            saved_tx.casefold(), int(saved_msg)
        ):
            raise EndpointSelectionError("active Resume instruction contradicts Saved endpoint")
        loc = ACTIVE_LOCATION.findall(resume_body)
        if len(loc) != 1:
            raise EndpointSelectionError("active Resume instruction lacks one location")
        resume_location = _norm(loc[0])
        if _norm(canonical_location) not in resume_location:
            raise EndpointSelectionError("active Resume instruction location conflicts")

    old_locations = []
    for older in OLDER.finditer(current_state):
        remaining = current_state[older.end():]
        boundary = re.search(r"^##\s", remaining, re.M)
        section = remaining[:boundary.start()] if boundary else remaining
        old_locations.extend(_norm(x) for x in WHEN_WHERE.findall(section))
    candidate = _norm(candidate_scene_location or "")
    stale_match = bool(candidate and candidate in old_locations)

    if stale_match:
        status = "REJECT_SUPERSEDED_SCENE_SUMMARY"
    elif not candidate:
        status = "REVIEW_NO_SCENE_SUMMARY"
    elif _norm(canonical_location) in candidate:
        status = "LOCATION_STRUCTURALLY_CONSISTENT_NOT_STORY_APPROVED"
    else:
        status = "REVIEW_UNVERIFIED_SCENE_SUMMARY"

    return {
        "status": status,
        "current_source_is_required": True,
        "saved_transcript_id": saved_tx,
        "saved_message_number": int(saved_msg),
        "canonical_location": canonical_location,
        "active_resume_endpoint_crosschecked": bool(resume_matches),
        "superseded_scene_location_match": stale_match,
        "scene_summary_authorized_for_rp": False,
        "character_knowledge_granted": False,
        "unsaved_chat_events_checked": False,
        "must_use_original_current_state_and_pending": True,
    }
