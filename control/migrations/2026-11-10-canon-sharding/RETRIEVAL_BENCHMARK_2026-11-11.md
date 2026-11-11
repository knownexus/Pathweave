# Phase 3f retrieval payload benchmark — observed main 15ee59d8

**Decision: NO-GO for authoritative physical sharding solely to reduce retrieval payload or GitHub calls.** These exact, route-known cases favour the existing targeted line-range fast path. This is a non-authoritative engineering measurement, not a change to Pathweave canon or its runtime authority hierarchy.

## Scope and method

- Frozen authority baseline: `8a014271b84085fb27a954bf012f9bfc0f20807`.
- Observed live-`main` snapshot: `15ee59d84228d381ba65e796758bf12a8d0b0df3`.
- Migration feature branch benchmark implementation: `control/tools/benchmark_canon_retrieval_payload.py`.
- **129 exact, source-verified units**: 103 append-only parts across four numbered files, plus 26 changed-line review groups across current state, Phill stats and ledger.
- Counted UTF-8 **content bytes** returned by each modeled retrieval. For one known unit, compared:
  1. whole observed numbered file (one content fetch);
  2. smallest contiguous full-line slice of that observed file (one range fetch);
  3. whole relevant preview shard(s) or one whole nonappend patch JSON (one or more file fetches).
- Counts are summed over independent route-known, uncached lookups. No route-index discovery, manifest transfer, tool-wrapper/HTTP overhead, mandatory canon-startup set, cache reuse, tokenization, API latency, cost, or semantic judgment is included. Physical sharding may still have **maintenance** benefits; this benchmark tests retrieval payload only.

## Measured payloads

| Source domain | Units | Whole-file bytes | Targeted-line bytes | Preview-file bytes |
|---|---:|---:|---:|---:|
| Current State (00) | 7 | 105,651 | 3,395 | 54,544 |
| Phill Stat Sheet (02) | 5 | 593,680 | 6,968 | 51,355 |
| Live Ledger (11) | 14 | 191,170 | 6,232 | 204,372 |
| Character Bible (01) | 33 | 10,361,241 | 10,477 | 224,702 |
| Relationship Map (03) | 26 | 5,341,310 | 5,274 | 137,124 |
| World Glossary (10) | 11 | 930,281 | 1,202 | 13,222 |
| Mechanics Reference (07b) | 33 | 5,838,657 | 6,331 | 208,923 |
| **Total** | **129** | **23,361,990** | **39,879** | **894,242** |

The previews transferred **22.42×** the modeled targeted-line payload (894,242 / 39,879) across these cases, though they were much smaller than naive whole-file reads. Targeted reads used **129** modeled file calls; previews required **130** (one source unit spans two preview parts). In **129/129** cases, reading the entire relevant preview file transferred more bytes than the known line range. Median targeted-line payload: **178 bytes**; median preview-file payload: **6,331 bytes**.

Three live GitHub connector range-fetch spot checks at the same observed `main` SHA confirmed that range retrieval is available: stat-sheet lines 426–466 returned 5,506 UTF-8 bytes, ledger lines 141–143 returned 458, and current-state line 93 returned 359. These inclusive line selections are not exactly identical to the unit boundaries in the offline model. They verify support, not end-to-end latency or cost.

## Interpretation and rollout decision

- **Keep live numbered canon authority and existing source-targeted GitHub reads.** Do not promote the lossless preview fragments as authorities for an unproven performance claim.
- Improve the **locator layer** instead: version-pinned topic / section / source-line indexes that point directly into numbered canonical files. Retrieval should first reuse already-grounded facts, then fetch only relevant lines from the same grounded SHA; respect current state, PENDING entries, stat priority and per-character hidden knowledge.
- Source-index lookup itself has a cost. A production benchmark must include cache-miss lookup, cold fresh-chat startup, callback searches, knowledge-boundary validation, scene-completion quality, and long-session latency, not just target payload.
- A physical shard cutover could still be warranted for edit ownership, merge conflicts or authoring ergonomics, but those are different hypotheses requiring distinct benchmarks and atomic startup/sync routing changes.
- Nothing is semantically reconciled here. The **26 current-state/stat/ledger edit groups remain OPEN**, and the existing 116 mixed-section review queue is not resolved.

## Reproduce and verify

```bash
python3 control/tools/validate_nonappend_review_queue.py
python3 control/tools/benchmark_canon_retrieval_payload.py
python3 control/tools/test_benchmark_canon_retrieval_payload.py
```

The pinned benchmark regression tests verify the snapshot counts against the actual source and preview bytes. If any source changes, treat these totals as **historical measurements**, re-pin and re-measure before a later migration decision.
