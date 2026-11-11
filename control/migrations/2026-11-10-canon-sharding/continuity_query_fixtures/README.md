# Phase 4c — continuity-query fixture gate (non-authoritative)

**Status: engineering-only. No change to live GitHub main, primary canon, active RP endpoint, sync logic, stats, ledger, or knowledge access.**

Observed pinned `main`: `15ee59d84228d381ba65e796758bf12a8d0b0df3`. This snapshot does **not** become authoritative if GitHub main advances; the CLI must be given a *freshly and independently checked* current main SHA. A mismatching or omitted SHA blocks **all** routes, including cached ones, and emits a regeneration checklist.

## Why this is different from a generic phrase search

`cases.json` contains 20 explicitly hand-authored **routing examples**, not actual production request traces or verified semantic ground truth. Every test provides its own literal anchor and numbered source domain; the code does not derive those from the prose question. The purpose is to test whether a **known** literal route is well-formed, bounded, source-exact and appropriately deferred for further review.

The expected outcomes are:

| Disposition | Cases | What it means |
|---|---:|---|
| Unique located source, **review still required** | 8 | Return canonical source path, blob SHA and at most 12 heading / 5 body lines as a proposed fetch |
| Ambiguous, **do not select a match** | 5 | Multiple literal hits; provide count and require disambiguation, no source fetch |
| Existing provenance / source / retcon fallback | 4 | No preview source route; use live authority or callback/transcript search |
| Private knowledge review first | 3 | No preview source route; check 07a, knowledge boundaries, provenance, participant access |

**None** of the 20 outcomes is an RP answer or proof a character has learned anything. The fixture labels are review/workflow expectations, not verified facts. It does not settle the 26 open nonappend edits, any of the 116 mixed sections, or other previously identified cutover blockers.

## Explicitly modeled retrieval pipeline

1. Read `main` HEAD externally, pin one SHA and resolve `PRIMARY` via live branch registry.
2. Reject if SHA differs from the pinned indexes; never use a stale cached route. **Rebuild is required**, not a silent rebase or an index-only authority swap.
3. Validate the pinned original and observed Git source blobs and both index types, then match the *fixture-author-supplied* literal against the specified domain.
4. One hit: propose a small **numbered-file** read from the same SHA (without copying any content into the index). Multiple hits: refuse first-hit ranking. Unsupported/semantic/private questions: defer to the proper live provenance and knowledge workflow.
5. After retrieving the actual source, apply current-state and PENDING ledger overrides, stat priority, 07a, character/relationship knowledge boundaries, retcon precedence and exact transcript evidence as appropriate.

This is a **test harness**; it does not authenticate to GitHub or invoke the live reading workflow. Future runtime integration must prove the head value is obtained from GitHub at the start of the same read transaction, and cannot let callers supply a cached SHA as if it were fresh.

## SHA-scoped cache model (content bytes only)

With the 20 questions in fixture order, eight successful unique routes, five ambiguous locator hits and seven deliberate deferrals:

| Assumption | Modeled index file fetches / UTF-8 bytes | Source-range fetches / UTF-8 bytes | Combined modeled content |
|---|---:|---:|---:|
| One pinned cold **session** with shared heading/body index caches | **6 / 49,972** | **8 / 7,415** | **57,387 bytes** |
| Immediately repeating all 20 queries with same-SHA index and exact-range caches | **0 / 0** | **0 / 0** | **0 incremental bytes** |
| All queries independently cold, no cache sharing | **13 / 153,961** | **8 / 7,415** | **161,376 bytes** |

Cache keys include the observed SHA; source-range keys additionally include the canonical path, blob SHA and start/end line. The warm zero only means the **same ranges** have already been counted within one toy cache; it is not evidence the RP can safely skip a re-grounding read.

**Excluded costs:** GitHub freshness verification and source-hash validation, manifest/index discovery, tool-wrapper/HTTP overhead, authoring or updating indexes, search/disambiguation, the **seven fallback workflows**, transcript package searches, privacy/consent/knowledge review, re-grounding, actual API tokens, network latency, billing and answer correctness. Index retrieval is modeled as fetching full index JSON files; no partial index reads. The actual efficiency of complete user-question handling remains **unmeasured**. The standalone Phase 3f source-payload experiment remains relevant for already-known line ranges.

## Usage

From the repository root, run the tests without any claim about current freshness:

```bash
python3 control/tools/test_evaluate_continuity_query_fixtures.py
```

For historical *offline* inspection, the following example refers to the explicitly frozen 2026-11-11 snapshot. It is actionable only when an independent live GitHub check shows `main` still equals that commit:

```bash
python3 control/tools/evaluate_continuity_query_fixtures.py \
  --live-main-sha 15ee59d84228d381ba65e796758bf12a8d0b0df3 --summary
```

Omitting `--live-main-sha` or providing a different SHA returns `BLOCKED_STALE_OR_UNVERIFIED_MAIN`, zero routes and a four-step rebuild checklist. The tool **never** automatically regenerates or updates live canon.

## Decision

The proven next implementation target is an **index-maintenance design**, not authority sharding: version-pinned, rebuildable source locators into canonical numbered files, with safe current-main freshness verification and existing provenance routing as fallback. Real evaluation still needs unlabeled live queries, objective answer relevance, character knowledge/consent tests, source freshness after ordinary syncs, cache-hit traces and end-to-end costs before any rollout.

Source: `control/tools/evaluate_continuity_query_fixtures.py`. Regression tests: `control/tools/test_evaluate_continuity_query_fixtures.py`.

## Phase 4g correction — source uniqueness is not relevance

The independent [Phase 4g GitHub-source audit](../retrieval_quality_preview/README.md) verified all eight unique line windows but detected a subject error: the old fixture `mira_baking_section` resolves to **Phill's cooking/baking history**, not Mira's incident. The original 8/5/7 split remains a record of **literal routing outcomes**, not evidence of eight suitable source locations. The new subject-quality view is **7 lexically unique and semantically unreviewed, 1 confirmed wrong-subject and rejected, 5 ambiguous, 7 deferred; zero answers authorized**. The safe fallback points to the dedicated Mira baking reference and exact transcript package, which must still be read and checked for participant scope. Do not infer a broad accuracy rate from one deliberately selected negative.
