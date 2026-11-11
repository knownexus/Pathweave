# Phase 4l — scope-aware reconciliation of verified evidence (review-only)

**Status: NO-GO for automated source admission or runtime story answers.** Nothing here changes live story canon, resolves PENDING records, adjudicates knowledge, or modifies `main`. The experiment is isolated on `work/canon-sharding-2026-11-10`.

## Why this follows Phase 4k

Phase 4k can prove that a candidate source and ten policy/authority files were retrieved from **one GitHub `main` commit** and that their Git blob identities are correct. That proves bytes, **not** whether the source describes the correct subject, is superseded by PENDING/retcon material, or is known to a particular character.

The live ASCENDANT ledger at observed `main` `15ee59d84228d381ba65e796758bf12a8d0b0df3` explicitly contains open PENDING coverage repairs, a historical PENDING checkpoint, PARTIAL synchronization records and links to rotated archived ledgers. Therefore even **zero literal matches** in the *current* ledger cannot justify claiming all earlier PENDING material is reconciled. Dedicated `07a` communication and knowledge rules likewise prohibit assuming that proximity, affection, source-model knowledge, a bond, or a retelling grants somebody private information.

## Bounded reconciliation handoff

`control/tools/evaluate_canon_evidence_reconciliation.py` accepts one candidate identity (from Phase 4k) plus three reviewer-supplied *hypotheses*: the intended named subject, one literal claimed source anchor, and up to six narrow scope terms. `privacy_scope` can be `unspecified`, `possible_private`, or `established_public_by_reviewer`; **none of these labels grants disclosure**.

For each review request:

1. Call Phase 4k's **read-only authenticated GitHub client** and same-SHA handoff. This requires a fresh HEAD, exact branch registry and ten SHA-verified authority/knowledge source files, plus the candidate source. A stale source, source blob or ref fails closed.
2. Re-fetch only the exact same immutable candidate, ledger and retcons Git blobs, by their **already verified SHA identities**. Repeat the live `main` HEAD check after the added reads. No mixed-revision policy text is accepted.
3. Bound an indexed heading to its Markdown section up to the next same/higher-level heading. Dedicated reference candidates with `heading_line=0` are considered whole documents. Check whether the reviewer-supplied evidence anchor exists **within that scope**. A missing anchor is rejected as the selected source candidate, not treated as evidence of global canon absence.
4. Infer a **conservative explicit heading-subject cue** only when a heading begins with one of ten well-known names. An exact `## Phill — cooking and baking history` heading is rejected for a `Mira` subject request, even if baking terms and the Git blob SHA match. A matching subject or a heading with no recognized name is **not** semantic approval.
5. Check the reviewer-supplied scope terms as **literal substring overlaps** in Markdown ledger and retcon sections. For ledger sections, record explicit `PENDING`, `PARTIAL` and `MERGED` labels, if present. For retcon sections, record candidate section spans. Output only section line bounds, counts, Git-compatible hashes and review flags, not private source text or the query phrase.
6. If any potential PENDING or retcon overlap exists, return a **review hold**; do not automatically choose a winning fact. If no overlap is found, return **review hold** anyway, because rotated archives, lost transcript text, status meaning and semantic scope cannot be cleared by literal search.
7. Explicit subject mismatch or absent anchor yields a **rejection of that candidate route**, still without declaring the requested event false. All other outcomes retain unresolved authority, privacy/consent, witness/participant and source-context obligations.

### Outcomes

| Situation | Triage | Automatic answer/knowledge/consent grant |
|---|---|---|
| Heading says Phill; requested subject Mira | `REJECT_EXPLICIT_WRONG_SUBJECT` | 0 |
| Claimed literal evidence absent from heading section | `REJECT_ANCHOR_NOT_IN_CANDIDATE_SECTION` | 0 |
| Scope term found in PENDING/PARTIAL/MERGED ledger section or retcons | `HOLD_POSSIBLE_PENDING_OR_RETCON_OVERLAP` | 0 |
| Anchor present; no detected overlap | `HOLD_SUBJECT_AND_AUTHORITY_NOT_ADJUDICATED` | 0 |
| Stale commit/blob, moving HEAD, malformed or corrupted source | Fail closed | 0 |

**Never infer a clean PENDING state from an empty match list.** A literal `MERGED` section can still require reconciling other open records, and a keyword may be unrelated to the exact changed fact. No automatic PENDING winner is ever selected.

## Example local request

Requires a secure `GH_TOKEN` or `GITHUB_TOKEN` with **read-only** access to the private GitHub repository. The following SHAs are placeholders, not an authenticated receipt:

```json
{
  "candidate": {
    "path": "canons/ASCENDANT/reference/Mira_Baking_Incidents_and_Domestic_Kitchen_Callbacks.md",
    "expected_main_sha": "REPLACE_WITH_FRESH_MAIN_COMMIT_SHA",
    "source_blob_sha": "REPLACE_WITH_SAME_COMMIT_SOURCE_BLOB_SHA",
    "heading_line": 0
  },
  "subject": "Mira",
  "evidence_anchor": "Phill witnessed the aftermath",
  "scope_terms": ["Mira", "baking"],
  "privacy_scope": "possible_private"
}
```

```bash
python3 control/tools/evaluate_canon_evidence_reconciliation.py \
  --request-json /secure/private/reconciliation-case.json

# Entirely mocked, no private GitHub token:
python3 control/tools/test_evaluate_canon_evidence_reconciliation.py
```

The CLI performs its own live GitHub reads; a user-supplied SHA does not bypass that check. Reviewer-supplied labels are hypotheses, not verified judgements. No final source prose or private details are printed. It is **not** appropriate to copy raw private transcript/source content to unprotected fixtures or logs.

## Regression coverage

The GitHub REST JSON transport is injected with deterministic synthetic repository trees. Tests cover:

- Correct Git SHA and literal anchor *still held* for source/knowledge review.
- Wrong-subject baking heading rejection for Mira, and a separate in-scope Phill candidate.
- Heading-section scope (an anchor in the next section must not be treated as present in the selected one).
- `PENDING`, `PARTIAL` and `MERGED` statuses and literal retcon overlap hold, without inferring any resolution.
- The permanent archived-PENDING uncertainty flag even when no current ledger/retcon term is found.
- Private and purportedly-public reviewer scope both **denied automatic permission**.
- Stale head/blob, a moving `main` between the 4k handoff and 4l policy reads, malicious case fields, and corrupted Git source failure.

The source schema and tested GitHub flow are real; **the private-token network integration is not run by CI** and no wall-clock/network/token cost or semantic answer accuracy is measured.

## Still required

The actual downstream reviewer must read the relevant section **in context**, inspect matching PENDING/retcon sections and archived records, apply higher-priority stat and character sources, verify the exact callback package/shard and witnesses where necessary, and explicitly check audience/channel consent before composing a grounded story response. This work does **not** implement that full adjudication or promote a source to “answer ready.”

An independent, blind relevance/answerability dataset and end-to-end cost/latency measurement remain missing. The previous 26 nonappend and 116 mixed-section ownership reviews remain open, and the existing benchmark still rejects physical numbered-canon sharding solely for retrieval savings.

## Phase 4m multi-source claim comparison

[Phase 4m's claim dossier](../claim_dossier_preview/README.md) accepts two to eight independently located source cards, verifies exact Git blob/section/anchor identities against a single live `main` SHA, and builds conservative *same-declared-scope* possible-conflict reports. It separates stat, current-state, PENDING/PARTIAL/MERGED, retcon, original transcript and reference priorities without ever electing a winner. It refuses false character-knowledge or consent grants. The scope labels and value labels are reviewer hypotheses, not proven semantic equivalence.
