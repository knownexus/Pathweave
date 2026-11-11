# Phase 4b — curated literal body-line locator (preview, not canon)

**Decision:** retain numbered GitHub `main` authority. This index is a read-only navigation aid for explicitly selected literal terms. It does not replace `control/00d_Runtime_Fast_Path.md`, reverse-provenance/callback routing, stat priorities, current state, PENDING ledger or character-knowledge rules.

Observed `main` commit: `15ee59d84228d381ba65e796758bf12a8d0b0df3`. Frozen migration source: `8a014271b84085fb27a954bf012f9b9fc0f20807`. The validator first recreates and checks all seven exact numbered-source blobs using the Phase 3 append and nonappend overlays, then checks `index.json` against its own independent pinned Git blob SHA and every source line.

## How it differs from Phase 4a

Phase 4a indexes 707 Markdown headings in **44,874 UTF-8 bytes** (plus a small manifest). That helps find titled sections, but not topics mentioned solely within prose.

Phase 4b adds a **15,750-byte** single-file index of **26 explicitly whitelisted literal terms** with **3,380 line-number postings** across the same seven canon sources, without copying canonical text. The index includes names and source phrases such as `Aven`, `Mira`, `Jake`, `Umbral Lotus`, `Price of Severance`, `Filo`, `phasing`, `soul space`, `The Abyss` (indexed as `Abyss`), and `Odyssey`.

**Matching contract:** case-insensitive literal substring with *ASCII word boundaries*, not fuzzy matching, stemming, synonyms, inferred people or true semantic indexing. `Eve` is not allowed to match inside `Nevermore`. Multiword terms require their exact spaces. Unlisted terms produce a **fail-closed unsupported-query error** rather than an unsound “not in canon” conclusion. A miss in a particular file likewise does not prove the concept or character is absent.

Results return pinned original source paths and Git blob SHAs, exact line numbers, and a bounded **up-to-five-line** recommended range (two lines either side). Hits are sorted by physical source and line number, **not relevance, recency or currentness**. Large result sets are paginated/capped with full match count; direct line-fetch uses GitHub `main` at the *same independently checked SHA*, never preview text.

## Controlled lookup/miss test

The term list was deliberately curated to illustrate realistic roleplay lookups; **it is not a random or representative query sample**. Across 26 terms × 7 source files:

| Measure | Count |
|---|---:|
| Positive file/term cases with exact literal line matches | 139 of 182 |
| Cases where the *same whole-term pattern* appears in a heading | 53 |
| Positive cases discoverable by Phase 4a's existing **substring** heading match | 56 |
| Positive cases missed by that existing heading search | **83** (59.7% of 139) |
| Positive cases lacking a heading with the same whole-term pattern | **86** (61.9% of 139) |
| Literal matching line references | 3,380 |
| Body-only terms with no matching headings | `Price of Severance` (3 lines), `Umbral Lotus` (6), `Filo` (12), `phasing` (7) |

The two heading figures differ because Phase 4a matches substrings, whereas Phase 4b tests word boundaries. Neither percentage is semantic recall or a comparison to all possible user queries.

## Modeled byte and request overhead

`benchmark_curated_body_locator.py` tests the earliest candidate's **up-to-five-line** source context for each of the 139 positive file/term cases, without treating the earliest match as the most relevant one.

| Model (139 positive lookups) | UTF-8 content bytes | Modeled content fetches |
|---|---:|---:|
| Known exact line range already available | 177,540 | 139 |
| One shared cold body-index fetch, then 139 line reads | **193,290** | **140** |
| Separately cold index on every positive lookup, then line read | 2,366,790 | 278 |

The median first-hit source window is 1,083 bytes; median candidate lines per positive file/term case is 8, but the maximum is 235, showing why result caps and relevance checks matter. There are **43 zero-hit cases** requiring fallback; their subsequent search costs are *not* included in the table. The separately-cold model also excludes zero-hit lookup costs, which would make it larger.

These are **offline UTF-8 payload calculations and modeled content calls**, not observed network latency, tool-wrapper bytes, memory/context tokens, model answer quality, real GitHub API billing, index discovery, freshness-check calls, validation, or performance under realistic caching. Source/index verification may require extra work. No claim of production performance gain follows from these numbers.

## Commands (historical SHA shown only as an example)

Before actionable lookup, independently fetch live GitHub `main` HEAD. Use the SHA returned by that fresh check; **never pass the historical example if main has advanced**.

```bash
python3 control/tools/route_curated_canon_body_locator.py validate
python3 control/tools/route_curated_canon_body_locator.py audit
python3 control/tools/route_curated_canon_body_locator.py find "Price of Severance" \
  --domain phill_stats --live-main-sha 15ee59d84228d381ba65e796758bf12a8d0b0df3
python3 control/tools/route_curated_canon_body_locator.py find "Mira" \
  --live-main-sha 15ee59d84228d381ba65e796758bf12a8d0b0df3 --limit 20 --offset 20
python3 control/tools/benchmark_curated_body_locator.py
python3 control/tools/test_route_curated_canon_body_locator.py
python3 control/tools/test_benchmark_curated_body_locator.py
```

If `main` SHA differs, `find` fails; regenerate the index from the changed source rather than guessing offsets. For historical forensic audit, `validate` and `audit` do not require network freshness checks and must never be treated as evidence that these locators are currently safe.

## Safety and next decision gate

- **No active cutover.** This branch has not changed numbered canon, current state, ledger, branch registry, runtime startup, user preferences, character sheets or transcript sources.
- A location is not permission or proof of knowledge. Check higher-priority stats, saved state and PENDING ledger, then the 07a knowledge invariants, relationship/character canon, and exact transcript evidence where relevant.
- The 26 nonappend semantic review cases and 116 mixed-section review cases remain **OPEN**.
- Low-frequency literal anchors offer useful targeted discovery, but recurring names have many candidates without an owner or recency ranking. The existing reverse-provenance and callback routing may still be a better first entrypoint for older events.
- **Next:** evaluate a cold-cache and warm-cache mix on actual roleplay query fixtures, refresh the index after `main` moves, and build **safe** query-to-source relevance tests that reject cross-character knowledge leakage. Do not infer current truth or switch runtime routing based on this whitelist alone.
