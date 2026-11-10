# Umbra / Phill–Umbra normalization pilot

**Status:** `preview_only`; source-crosschecked draft, **not** active canon.

This pilot is the first human-readable, fact-level candidate consolidation, rather than just splitting a large file or indexing mentions. It groups established portrayal and relationship facts into small reading views without altering or deleting the original Character Bible, Relationship Map, current state, ledger or fast-reference character mirrors.

- [Portrayal draft](PERSONA_DRAFT.md)
- [Relationship draft](RELATIONSHIP_DRAFT.md)
- [20 candidate claims with 44 exact source anchors](claims.json)
- [Historical transition review](HISTORY_REVIEW.md) and [machine history/coverage record](HISTORY_TRANSITIONS.json): 10 scoped historical changes, 25 anchors, and all 76 Umbra-mentioned source sections indexed

## Source authority

Pinned source revision: `5d57ff247449733d1253ba2de7f66c3e5f62f25e` (engineering branch parent at pilot start; original source blobs match live `main` at that point). The `claims.json` envelope contains the exact blob SHA for each of the five consulted files. This branch is not a persistent story-canon branch.

A phrase inside a lower-tier character mirror can corroborate a higher-tier claim; it can **never** override the Character Bible, stat sheets, Relationship Map, latest relevant current state or PENDING ledger. Every claim requires human/canon reconciliation before activation.

## Validation

```bash
python3 control/tools/validate_reconciliation_pilot.py
python3 control/tools/test_validate_reconciliation_pilot.py
```

The validator checks pinned Git blob IDs, source paths confined to ASCENDANT, Unicode-codepoint source offsets, exact evidence strings, unique sequential IDs, all claims blocked from activation, and draft coverage of all claim IDs. Any stale source or tampered quote fails closed.

## Incomplete on purpose

The drafts cover twenty high-priority current/status, identity, relationship, boundaries, equipment and professional claims. They are **not** a complete extraction of the dozens of scattered Umbra mentions, nor a full adjudication of every historical `ALT-SYNC` record. The existing candidate ownership map still marks 116 multi-topic sections for review.

The next stage must continue reviewing all historically relevant passages individually: **only specific fact transitions** have provisional dispositions, and all 76 matched source sections still require full reconciliation. Compare any newer `main` changes before an eventual authority cutover.

## Optional exact-passage retrieval

The [Umbra paragraph excerpt preview](../../../umbra_passages/README.md) allows faster exact retrieval of literal Umbra-related paragraphs, with original offsets and files for every skipped paragraph. It is a source-reading convenience, **not** another confirmation of the 20 provisional claims or a way to infer hidden knowledge from Academy covers.

## Follow-up historical cases

[15 additional, source-anchored historical review candidates](FOLLOWUP_REVIEW.md) with [machine evidence and the 61-section review queue](FOLLOWUP_REVIEW.json). These add 19 previously untargeted source sections to the claim-level review, leaving 42 still untargeted; all 76 remain open for full-section reconciliation. The keyword priority labels are triage hints only.

## All 76 literal-Umbra sections now have scoped findings

See [first-pass triage](FIRST_PASS_TRIAGE.md). It adds 42 case cards after the existing 34 targeted sections. This is not complete semantic reconciliation and creates no authority.
