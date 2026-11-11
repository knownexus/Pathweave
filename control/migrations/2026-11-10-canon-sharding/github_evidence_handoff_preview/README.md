# Phase 4k — authenticated exact-source evidence handoff (review only)

**Engineering status: NON-AUTHORITATIVE. No automatic story answers, character knowledge, consent or runtime routing are enabled.**

## What Phase 4k actually verifies

The Phase 4j ranker produces up to five likely source locations, but a candidate's BM25 score is not evidence. `control/tools/handoff_canon_evidence.py` takes **one explicitly identified candidate** and uses the existing Phase 4e `GitHubReadClient` with an authenticated read-only GitHub REST token to perform a fresh, same-commit source check:

1. Resolve `refs/heads/main` to one pinned SHA and require that it **equals the candidate's expected commit**. A mismatch returns `BLOCKED_STALE_SOURCE_COMMIT` without attempting the source read.
2. From that immutable Git commit, recursively traverse exact non-truncated Git trees to resolve the candidate's `canons/ASCENDANT/<path>.md` source blob. This handles the actual dedicated `reference/` paths, not just the seven numbered source files. Reject missing, renamed, wrong-type, malformed or traversal paths; never follow a moving `main` contents URL.
3. At that **same commit SHA**, resolve and **read each of ten mandatory control/priority files**: `control/branch_registry.yaml`, current state, PENDING ledger, Phill and Mira stat sheets, Character Bible, Relationship Map, core rules, 07a knowledge invariants and retcons. Verify each Git blob SHA against the pinned Git tree and strict UTF-8 content. The registry must select `ASCENDANT` and contain its canonical path.
4. Require the candidate's source Git blob SHA to match the pinned tree. If it differs, return `BLOCKED_STALE_SOURCE_BLOB`. Fetch the **actual candidate source** by that SHA and revalidate its exact byte content. If a requested heading line is nonzero, it must still be an exact Markdown heading; whole-file dedicated references use line zero.
5. Inspect a **maximum of 12 source lines**, record verified line bounds and UTF-8 byte counts, and check `main` HEAD a second time before finishing. A head change fails closed.
6. Return a structured **evidence inventory only**: source path, content Git blob SHA, checked range, size, SHA-verified policy-file receipts and unresolved review obligations. No source text, story answer, semantic relevance approval, character knowledge grant, or consent assertion is returned.

The resulting success status is `EXACT_BYTES_VERIFIED_REVIEW_NOT_ADJUDICATED`, with `answer_authorized: false`, `character_knowledge_granted: false`, `consent_assumed: false`, `actionable_routes: false`. That status means **the candidate points to real bytes on a current point-in-time GitHub snapshot**, not that the evidence answers the user's question.

## Why the other checks remain mandatory

Git SHA equality cannot establish the correct subject (the earlier Mira/Phill baking failure), precedence among PENDING ledger entries and stat sheets, provenance of a historical promise, whether a character witnessed a conversation, permission to disclose private Vex messages, or whether a newer retcon supersedes the excerpt. A live `main` check is also **not a perpetual freshness lease**.

The ten policy files are **byte-verified, not semantically reconciled** by this tool. Their receipt records `interpretation: NOT_ADJUDICATED`. A later authorized reviewer must apply 00b's precedence, current/PENDING mechanics, relationship/knowledge and consent boundaries before answering. Even a mechanically correct historical callback remains subject to this separate review.

## Running a read-only live check

A secure runner must provide an authenticated read-only GitHub token with private repo access, either `GH_TOKEN` or `GITHUB_TOKEN`. Do not paste the token into this repository or a log. Do not pass untrusted source paths outside the selected canon.

Example candidate identity file (the SHAs are **placeholders**, not usable live proof):

```json
{
  "path": "canons/ASCENDANT/reference/Mira_Baking_Incidents_and_Domestic_Kitchen_Callbacks.md",
  "expected_main_sha": "REPLACE_WITH_LIVE_MAIN_GIT_COMMIT_SHA",
  "source_blob_sha": "REPLACE_WITH_SAME_COMMIT_GIT_BLOB_SHA",
  "heading_line": 0
}
```

```bash
python3 control/tools/handoff_canon_evidence.py \
  --candidate-json /secure/private/candidate.json

# Mocked GitHub Git-API test suite; no network or real token:
python3 control/tools/test_handoff_canon_evidence.py
```

For the real call, replace both placeholders only with identities obtained during a fresh, independently pinned `main` transaction. The CLI validates the JSON fields and performs its **own** live authenticated HEAD/tree/blob reads. A saved candidate from an earlier SHA is rejected. The result prints **metadata only**, not the source text. No GitHub write is performed.

## Regression gates

The mock suite covers valid dedicated-reference and numbered-heading reads; exact tree path resolution; ten policy receipts; missing PENDING/retcon/registry source; wrong `primary`; stale candidate SHA; modified candidate blob; corrupted base64 Git content; moving `main` after reading; invalid path, traversal and input-field rejection; and failure to grant answer or private-knowledge authority.

Unlike earlier offline replays, the transport path is the *actual authenticated client implementation*, but **injected with synthetic GitHub REST JSON**, so CI does **not** prove private-token access, internet latency, usage costs or network resilience. A credentialed read-only integration test remains a separate gate.

## Broader NO-GO status

This is not a general semantic relevance engine, production retriever, real character-knowledge adjudicator, transcript-message permission system, or an autonomous user-facing answerer. It handles **one candidate at a time**, and only the 10 mandatory control/priority sources plus the candidate itself. It does not automatically read arbitrary callbacks, manifests, shards, skill sheets or world context required to answer a particular RP question. All missing domain-specific evidence stays an explicit unresolved obligation.

Phase 4i had 20 manually source-labeled positives and 10 no-adjudicated-source-in-scope questions, with lexical source suggestions for all ten no-gold prompts. This phase does not try to fit an arbitrary BM25 threshold to that small dataset. Semantic-review backlogs (26 nonappend groups and 116 mixed-section groups) remain open; physical numbered-canon sharding solely for payload savings remains NO-GO.

**All changes belong to `work/canon-sharding-2026-11-10`. Live `main`, branch registry, session save-state, ledger, transcripts and authoritative canon are unchanged.**

## Phase 4l conditional-scope review extension

[Phase 4l's reconciliation preview](../reconciliation_preview/README.md) uses this exact-source handoff as a prerequisite and reopens the pinned candidate, PENDING ledger and retcon Git blobs for *literal* subject/anchor/overlap checks. It can reject the known Phill-heading/Mira-query mistake or put a possible PENDING/retcon overlap on hold, but can never approve an RP fact, grant private knowledge, clear an archived ledger item, or decide what a character witnessed. All conditions remain non-authoritative metadata.
