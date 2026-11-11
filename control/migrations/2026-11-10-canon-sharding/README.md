# Canon-sharding engineering preview — ASCENDANT

**Status: preview-only. No authoritative canon promotion.**

The live story still uses `main` and the existing numbered files. This directory contains exact source fragments, indexes and validation tools for a future, explicitly gated migration.

| Domain | Original source | Preview index | Exact sections | Fragments |
|---|---|---|---:|---:|
| Character Bible | `canons/ASCENDANT/01_Character_Bible.md` | [Character Bible](character_bible_preview/INDEX.md) | 75 | 38 |
| Relationship Map | `canons/ASCENDANT/03_Relationship_Map.md` | [Relationship Map](relationship_map_preview/INDEX.md) | 81 | 38 |
| World Glossary | `canons/ASCENDANT/10_World_Glossary.md` | [World Glossary](glossary_preview/INDEX.md) | 35 | 9 |

See the [Umbra portrayal/relationship source-anchored pilot](normalization/pilots/umbra/README.md), and [proposed per-section ownership and reconciliation queue](normalization/README.md) and [Subject and relationship candidate routes](subject_routes/README.md) for cross-document references.

See [PLAN.md](PLAN.md), [INVENTORY.md](INVENTORY.md), and [AUTHORITY_SHARD_PROTOCOL.md](AUTHORITY_SHARD_PROTOCOL.md).

Validation: `python3 control/tools/validate_canon_shard_previews.py validate` plus the glossary's `python3 control/tools/preview_shard_routes.py validate`.

**Preservation and authority:** All preview shards are copied *without changing any original bytes*. The original files remain the only canon authorities. The migration must rebase and reconcile later `main` changes before an eventual cutover. Private character knowledge and relationship boundaries are not inferred by a shared filename.

## Umbra paragraph-source preview

[17 small exact-text files with 214 original-paragraph routes](umbra_passages/README.md). This passage-excerpt layer includes 110 candidate paragraphs, with 104 original-source-only paragraphs still explicitly indexed. It is a non-authoritative engineering aid, not a replacement for the numbered canon.

## Historical reconciliation — follow-up

[Umbra's second fact-level historical review](normalization/pilots/umbra/FOLLOWUP_REVIEW.md) links 15 additional candidates to 32 exact source quotations and maintains the 61-section review queue. All candidate claims and full sections remain explicitly non-authoritative/pending review.

## Completed first-pass source triage

[Umbra first-pass triage](normalization/pilots/umbra/FIRST_PASS_TRIAGE.md) has exact-source scoped findings for all 76 literal-Umbra top-level source sections. None has been fully reconciled.

## Cross-document mixed-topic source routing

[Exact source-unit index of 116 review sections](normalization/owner_units/README.md): 1,667 units in 21 review-sized parts, 94 conservative ownership hints, every section still pending. [Live-main rebase blocker](normalization/owner_units/BASELINE_DRIFT.md).

## Newer-main append-only source overlay

[Five exact delta shards and versioned 154-path drift inventory](main_delta_overlay/README.md), pinned to the observed newer main revision. Reconstructs appended source text but does **not** reconcile stat, state, ledger or activate authority.

## Pinned newer-main review units (Phase 3c)

The [read-only newer-main append-unit router](../../tools/route_newer_main_append_units.py) originally derived **70 exact, contiguous review units** from 11 newly appended headings (three domains; 16,848 Unicode code points) already protected by `main_delta_overlay/manifest.json`. It adds no new source copies and introduces no active authority. Root-level bullets are simple text boundaries; labels are literal syntax, not identity, ownership, consent or knowledge claims. The prefix/header material is also routed, including text spanning two physical preview parts.

```bash
python3 control/tools/route_newer_main_append_units.py validate
python3 control/tools/route_newer_main_append_units.py stats
python3 control/tools/route_newer_main_append_units.py find "Uncle Jake" --domain relationship_map
python3 control/tools/test_route_newer_main_append_units.py
```

Each result carries its original numbered-source Unicode offsets, precise smaller-part offsets and a `preview_only`/reconciliation-required gate. Literal hits can include historical or superseded facts; live `main`, current state, higher authority and PENDING ledger still govern every story use. This routing step does **not** resolve the nonappend stat, state, or ledger blockers, and is not a freshness check for future `main` changes.

## Mechanics-source append expansion (Phase 3d)

The pinned `07b_Mechanics_Reference.md` change is now independently proven **strictly append-only**. Its 6,304 appended Unicode characters and three exact headings are retained as one source-exact, hash-verified preview part. The overlay now covers **23,152** characters across **four numbered files / 14 headings / five parts**; the literal review router covers **103 small units** (33 mechanics units). All routes remain non-authoritative and require fact-level reconciliation.

The observed main revision, source blob hashes and 154-path drift inventory are unchanged. Phill's stat sheet, current state and live ledger still contain nonappend changes, so cutover is blocked. Mechanically described uses must not be treated as general rules or current values merely because they were copied precisely.

## Phase 3e — nonappend change preservation (read-only)

[Source-exact changed-line overlay](nonappend_delta_preview/README.md) now reconstructs the observed newer Git blobs of Phill's stat sheet, current state and ledger using **26 small line-edit hunks** (16,521 inserted/replacement code points; 8,745 removed, net +7,776), without copying their entire newer versions. Each hunk retains original/new Unicode offsets, SHA-pinned source and patch, and an explicit reconciliation-only gate. No stat value, story endpoint or PENDING status was rewritten.

Run `python3 control/tools/validate_nonappend_delta_preview.py validate` and the corruption tests before relying on its forensic routes. This closes the **byte-preservation** gap for those three key internally edited files at observed main `15ee59d8`, **not** the fact/knowledge/currentness reconciliation or final authority migration. Live `main` remains the only canon.

## Phase 3f — open semantic triage and paired payload benchmark

[Exact 26-hunk review queue](nonappend_delta_preview/semantic_review_queue.json) categorizes the **7 current-state**, **5 Phill-stat**, and **14 ledger** edits by review question and risk priority. All remain **OPEN** and non-authoritative; neither a classifier nor the queue may grant character knowledge, settle mechanics or mark PENDING as MERGED.

`control/tools/validate_nonappend_review_queue.py` checks source offsets and pinned review text, and `control/tools/benchmark_canon_retrieval_payload.py` compares 129 exact routes against **both** whole-document and already-known targeted line-range retrieval. The benchmark measures UTF-8 source/payload bytes and cold route-known file-call counts only, **not** tokens, real API latency, model accuracy, actual billing or runtime authority. It deliberately does not imply that preview retrieval beats the existing targeted read fast path.

## Phase 3f benchmark decision

[Measured 129-route comparison](RETRIEVAL_BENCHMARK_2026-11-11.md): **39,879 bytes** via known exact line ranges versus **894,242 bytes** from entire preview parts/patches (**22.42×** as much preview data), or **23,361,990 bytes** from naive whole-file reads. Targeted ranges were smaller for all 129 units; 129 modeled range calls versus 130 preview-file calls, before any route discovery cost. These are historical source-payload measurements at pinned `15ee59d8`, **not** API pricing, latency, tokenization or production correctness.

**NO-GO for a physical authority shard cutover solely to save retrieval payload.** Keep the existing authoritative numbered files and prioritize version-pinned indexes to exact source lines. The semantic review queue stays OPEN, and active cutover remains blocked.

## Phase 4a — pinned canon-heading line locator (preview only)

[Source-locator documentation and workflow](source_locator_preview/README.md): **707 literal Markdown headings** from the seven byte-reconstructed numbered canon files, held in seven compact per-domain indexes (**44,874 UTF-8 bytes** total, versus **928,396** in their full observed sources). Routes provide exact heading lines, bounded initial read ranges, verified Git source blob SHAs, and `main` commit pins.

`python3 control/tools/route_canon_heading_locator.py validate` tests source reconstruction and all heading/parent/section boundaries. `find` and `route` **require an independently checked current main SHA matching the pinned observed revision** and fail closed on drift. Heading matches are lexical only; absence of a heading cannot prove a fact, a relationship, knowledge, or a mechanic is absent. Do not use this preview as an active router or alter canon. Callback and source-provenance indexes retain their existing roles.

## Phase 4b — curated body-text source locators, no semantic inference

The [new 15,750-byte literal body-line index](body_locator_preview/README.md) covers **26 explicitly pinned terms** and **3,380 matched source lines** across the same seven numbered sources. It returns version-checked, original-file line ranges, not duplicate prose or facts. Unsupported queries and stale `main` SHA checks **fail closed**; results are limited and paginated.

The controlled 26 × 7 file-term probe has 139 cases with literal body matches. The existing heading-substring search would miss **83** (59.7%), while a like-for-like whole-term heading check misses 86 (61.9%). These curated fixture percentages do **not** estimate semantic recall. A single cold body-index fetch is **15,750 UTF-8 bytes**, in addition to relevant line fetches and source/authority checks. A specific [byte and fanout benchmark](body_locator_preview/README.md#modeled-byte-and-request-overhead) documents cold versus warm index assumptions; it does not claim real API performance.

The 26 semantic and 116 mixed-section reconciliation items remain open; no physical authority cutover or active runtime router change is authorized.

## Phase 4c — 20 explicit continuity-route fixtures, cache and safety gate

[Continuity-query fixture tests](continuity_query_fixtures/README.md) cover eight exact, source-verified unique locators; five deliberately ambiguous search cases; four routed-to-existing-provenance/retcon/source fallbacks; and three knowledge-boundary-first questions. No query returns a story answer or treats lexical mention as a fact or character knowledge.

The payload model reports **57,387 UTF-8 content bytes** for a cold pinned 20-question session (6 index-file reads plus 8 source-range reads); **161,376 bytes** if each query is isolated and cold; and zero *incremental* content for an identical second pass in a toy same-SHA cache. Real freshness checks, validator costs, fallback searches, transcript and knowledge checks, network latency and actual model tokens are **not included**. A changed/missing current-`main` SHA blocks every route, even if a cache is populated. **This is not proof of end-to-end savings or correctness.**

## Phase 4d — source-SHA incremental locator rebuild (offline staging only)

[Incremental rebuild design and test contract](incremental_locator_preview/README.md) implements per-domain, content-addressed v2 heading/body JSON, with a separate snapshot manifest. For seven numbered sources there are 14 independent index blobs. In simulated one-file updates, **two blobs rebuild and 12 are reused**; an unrelated commit reuses all 14. **All live-route caches are invalidated whenever the claimed commit advances**, even if source blob hashes remain unchanged.

The builder rechecks candidate changed-source Git blob hashes against an externally supplied seven-source receipt, rejects missing/incorrect bytes, writes only into a NEW directory outside the repository and rereads every output. It **does not authenticate the candidate SHA against GitHub** and therefore marks every candidate `preview_only`, `freshness_verified_by_tool: false`, and `actionable_routes: false`. No live routing or canon migration is enabled.

## Phase 4e — GitHub-pinned read and atomic local preview

[Phase 4e implementation and limitations](github_pinned_locator_preview/README.md) adds a read-only authenticated GitHub Git-API client: `main` HEAD → immutable commit tree → `canons/ASCENDANT` tree → seven exact source blob SHAs → base64/size/Git-blob-verified **changed** Markdown bytes only. It rejects missing/deleted paths, wrong types, truncated/mismatched trees, source payload mismatches and a changed main HEAD during reads. The code checks head again during local staging, uses atomic rename plus an atomic historical preview pointer, and verifies saved files.

The GitHub tree response shape was checked through the connected GitHub tool, while the new Python HTTP client's branch/HEAD/race and corruption paths are tested with a deterministic fake JSON transport in CI. **The Python HTTP client has not been asserted live-auth tested.** No runtime routing or main write occurs; preview pointer is forever **non-actionable** and every subsequent lookup still requires a current main check. This is not a production caching/latency/quality claim.

## Phase 4f — durable multi-commit, local single-writer preview cache

[Phase 4f durable cache design, CLI and safety tests](durable_locator_preview/README.md) adds a private **outside-the-repository** Git-blob-keyed source store and a durable historical preview pointer. On each refresh the Phase 4e GitHub client pins `main`, validates all tracked tree blobs, and downloads **only files changed since the most recently cached verified snapshot**. The two-part indexes rebuild only for those domains. The source cache is validated against original Git blob bytes, and even a corrupted index or pointer fails closed.

A POSIX nonblocking `flock` holds an exclusive local writer lock across snapshot load, network read, rebuild and atomic pointer publication; concurrent refresh workers fail closed. Tests include actual **inter-process lock contention**, moving `main` mid-read or mid-publish, a crash-orphan snapshot recovery, SHA/integrity failures and restrictive private source-store permissions. Every manifest and pointer is **preview_only / actionable_routes: false**. The durable preview is not a lease or an RP authority source, and the Python HTTP client still has no credentialed integration proof.

## Phase 4g — subject relevance, provenance and policy evidence gate (NO-GO)

[Phase 4g verified-line audit](retrieval_quality_preview/README.md) rereads **eight source windows on connected GitHub `main`** at pinned SHA `15ee59d8`, totaling **7,407 UTF-8 source bytes** (the older model included eight trailing newlines for 7,415 B). A unique lexical hit for the “Mira baking” fixture actually points to **Phill — cooking and baking history**, so the new audit **rejects that route**, identifies the dedicated `REF-ASC-MIRA-BAKING-001` reference and verifies its package-manifest/shard hashes. The previous eight unique line routes were **not eight semantically correct sources**: seven remain unreviewed, one is confirmed wrong-subject, five are ambiguous and seven remain deferred.

The 22 correct pinned authority/provenance/knowledge/transcript file paths are checked by Git tree SHA/size receipts (not fetched or semantically interpreted in CI). Six distinct full source Git blobs would total **722,961 bytes** if fetched, versus 7,407 B of observed targeted window content (**97.60×**); this is a representation-size comparison, not observed latency, real cost or proof of end-to-end improvement. No answer or character-knowledge permission is granted; cutover stays **NO-GO**.

## Phase 4h — complete selected callback proof, with message/knowledge gates

[Phase 4h source-adjudicated provenance check](callback_evidence_preview/README.md) follows the known **wrong-subject** Mira baking heading to the dedicated `REF-ASC-MIRA-BAKING-001` callback, reverse-provenance and callback index, then verifies immutable `TX-ASC-20261018-004` manifest, full shard SHA-256/Git blob SHA, all **41 retained-visible message ordinals** and exact message roles. Nine manually labeled source phrase probes cover messages 16–24; five explicit constraints prohibit literal explosion, sentient flour/egg mechanics, invented date or unobserved causal steps. The retelling's audience is distinguished from eyewitnesses to the historical baking.

A complete offline verification covers **nine** pinned reference/package/knowledge files totaling **169,866 bytes** (reference+manifest+shard **33,142 bytes**), but this is **not** a live HTTP measurement or a statistically unbiased quality benchmark. Every output denies automatic RP answer/knowledge authorization; it does not settle PENDING/retcon/consent or prove that the generic locator now chooses the right source. No canon authority promotion.

## Phase 4i — source-adjudicated natural-language relevance baseline

[Phase 4i 30-query benchmark](relevance_benchmark/README.md) decouples input questions from gold route labels. A deterministic lexical BM25 baseline reads only the **natural-language question text** and **712 SHA-pinned candidate source sections/reference documents** (707 exact numbered-canon headings + five verified standalone references). Gold labels, opened only after ranking, contain **20 source-adjudicated relevant heading/reference paths** and **10 questions with no adjudicated admissible source in the *bounded* corpus**. Every positive gold anchor was independently reread at the pinned GitHub SHA and verified in its exact heading neighborhood or dedicated reference. The established Mira-vs-Phill baking subject trap is included as an explicit negative relevance confounder, not counted as a success by lexical uniqueness.

Metrics report top-1/top-5 recall and MRR@5, missed evidence, baseline nonempty suggestions on ten no-gold questions, and simplistic query-only knowledge-warning misses. **No results imply answer correctness, absence from canon, privacy permission or readiness to run RP.** Labels were author-composed and source-adjudicated, **not blinded by a separate independent reviewer**; no production query distribution, token/cost, or latency claim is justified. The Phase 4g/4h GitHub Actions runs were still queued at the time of this engineering change and must be rechecked before reporting CI success.

## Phase 4i follow-up — reproducible historical-source CI and preliminary scorer result

The first Phase 4i workflow run **failed** at the earlier Phase 4h test setup: newer canonical reference/transcript source files were on GitHub `main` but not in the older isolated work-branch checkout. It was a source-fixture availability defect, **not a reported success**. The revised test harness fetches the exact immutable observed `main` commit into the CI Git object database and uses `git show <pinned-SHA>:<exact-path>`, checking the expected content Git blob SHA. It never copies those files into the migration branch or falls back to moving `main`; negative fixture tests still verify tamper and symlink rejection. The package manifest's indented part fields are parsed exactly, avoiding another revealed failure.

Separately, an **independent JavaScript approximation** of the Phase 4i BM25 ranker over 712 connected-GitHub source candidates found relevant gold in **16/20 first positions** and **19/20 top-five positions**, but gave **10/10** no-adjudicated-source queries a nonempty top suggestion. This is **not Python CI**, not real user traffic, and not a safe answer/abstention rate. It directly motivates an explicit admissibility/abstention review before any live RP retrieval.

## Phase 4j — pre-answer evidence gate, not a runtime responder

[Phase 4j fail-closed abstention and evidence-review gate](abstention_gate_preview/README.md) separates a ranked source *lead* from factual and knowledge-admissible evidence. It adds unconditional same-SHA canonical-source, current/PENDING/stat, subject-identity, knowledge/consent/participant and retcon/provenance review obligations to every one of 30 source-search cases, with extra callback/private cues as **warnings only**. Unknown cues never bypass the mandatory checks. It refuses altered candidate SHA, source ID, score or input gate and returns **zero source-prose disclosures, zero automatic answers and zero character-knowledge grants**.

The result that **all ten** bounded no-adjudicated-source cases nonetheless have lexical top-source suggestions is retained as a baseline *risk example*, not a global false-positive rate or evidence that the indexed answer is present. A gate that holds **all thirty** pending review is a safe internal step, not a useful complete RP answering system; no real evidence-admission handoff or authenticated live-source user answer exists yet. Phase 4i's corrected CI has passed (run 43101211405); Phase 4j CI requires separate verification.

## Phase 4k — authenticated same-commit GitHub source handoff

[Phase 4k exact evidence inventory](github_evidence_handoff_preview/README.md) adds a read-only tool that accepts a single candidate path/line/source Git blob and its **expected** main commit. Using the actual authenticated GitHub Git REST client, it checks fresh `main`, traverses that immutable commit's trees (including dedicated reference paths), verifies **ten** mandatory policy/authority source blobs including registry, both stat sheets, PENDING ledger and 07a, verifies the candidate blob/heading against the same tree, and rechecks `main` at the end. Stale commit, moved main, changed blob, bad path, incomplete policy source, or incorrect primary **fail closed**. Metadata only: source line span/size and evidence hashes, **no source prose, answers or knowledge/consent grants**.

The new tests use synthetic GitHub JSON injected into the real GitHub HTTP-client API shape, not a live token. **No automated semantic reviewer or transcript permission evaluator is present**. This is a genuine authenticated-read implementation path with *mocked transport tests*, not a production deployment. Prior 26 nonappend and 116 mixed-section semantic gates remain OPEN.

## Phase 4l — scoped evidence reconciliation (NO-GO for answer approval)

[Phase 4l literal-scope and subject reconciliation preview](reconciliation_preview/README.md) consumes the Phase 4k **fresh authenticated same-SHA GitHub evidence handoff**, retrieves the exact same pinned candidate/PENDING ledger/retcon blob bytes, then rechecks GitHub `main`. A reviewer supplies the intended subject, a literal evidence anchor and up to six narrow scope phrases. The tool checks the anchor **within the selected heading section**, rejects an explicit wrong-subject heading (Mira question vs Phill's baking history), and flags possible ledger `PENDING`/`PARTIAL`/`MERGED` or retcon section overlaps for separate interpretation.

**All successful outcomes are still review holds**; source anchor, subject cue, absent keyword hit or reviewer claim never grants answer correctness, precedence, witness knowledge, consent or disclosure. Live ledger has open coverage repairs, PARTIAL syncs and rotated archives, so missing literal overlap must **never** mean “no PENDING overrides.” CLI GitHub transport is read-only and mocked in CI; real private-token integration, semantic arbitration and the outstanding 26 nonappend/116 mixed-owner reviews remain blocked.

## Phase 4m — multi-source claim dossier with strict scope separation

[Phase 4m source-backed claim collision review](claim_dossier_preview/README.md) builds on Phase 4k's read-only authenticated GitHub one-SHA handoff. Given 2–8 **reviewer-declared** claim cards with exact source blobs, citations, subject, predicate, context and time, it verifies every card against that same immutable commit, checks literal anchor/heading boundaries, and flags different value-label hashes only when their **declared scopes match exactly**. It classifies stat, Character Bible, current state, relationship, scoped PENDING/PARTIAL/MERGED, owner retcon and historical/reference sources for different required authority review. The final HEAD check fails closed on races.

**Crucially, no automatic winner is selected** even for conflicting stat/Bible or owner-retcon claims. PENDING may override stale text only at its actual changed fact scope; MERGED is never reactivated; unrelated events cannot override each other. Human/authorized-agent semantic scrutiny is still required to decide actual claim equivalence, precedence, audience/channel knowledge and consent. The metadata-only output hides source prose and value labels, with zero answer or knowledge authorization. Mocked GitHub source tests are not a private-token live integration or independent blind semantic benchmark. Review queues 26 nonappend + 116 mixed ownership remain open.


## 2026-11-11 decision: stop expanding the retrieval framework; measure actual RP

**Optimization pivot, not an authority migration:** [Connected-GitHub performance measurement and minimum-runtime decision](runtime_fast_path_decision/README.md) records eight actual targeted line reads versus seven distinct full-file reads from pinned live `main`: **9,318 B vs 729,918 B** of returned source text (**98.72% less**) with **5,366 ms vs 5,317 ms** summed one-run connector-call wall time (no demonstrated latency win). A separate [machine-readable receipt](runtime_fast_path_decision/MEASUREMENT_2026-11-11.json) pins paths, Git blobs, ranges and individual observations.

**GO:** follow existing live `control/00d_Runtime_Fast_Path.md` (same-SHA startup, one-pass scene-local reuse, targeted ranges, exact callback package, knowledge/PENDING checks). **NO-GO:** physical canon sharding or activating the work-branch Phase 4a–4m indexing/abstention pipeline. The next allowed engineering step is a **real 30–50-turn, consent-safe A/B grounding pilot**, measuring actual full tool counts, input tokens and latency while preserving continuity. Stop the project if the existing fast path already achieves the observed benefit. Semantic ownership review queues remain open but are **not prerequisites for using the existing targeted-read fast path**.


## 2026-11-11 connected-tool replay — 30 authored lookups, quality blocker found

The [30-query connected Pathweave continuity-lookup baseline](runtime_fast_path_decision/PILOT_BASELINE_AND_GATES.md) records actual connected-tool call timing and privacy-preserving payload metadata against one pinned live `main` SHA. **30 authored questions**, **71.434 s** combined lookup-call wall time, **1.782 s** median, **4.674 s** p95, **607,791 bytes** of returned JSON. The gold *document path* appeared among retrieved evidence for **12/20** author-labeled positive queries, while **8/10** bounded no-adjudicated-source prompts still returned `EVIDENCE_FOUND` (source retrieval is not answer approval).

**Critical correctness blocker:** `get_scene_context` selected a **superseded soul-space checkpoint** in its structured scene summary although the SHA-verified current state specifies **Jake Thayne's lab with Eve** as the latest endpoint. An exact latest-endpoint `continuity_lookup` returned `UNRESOLVED` despite that source being in current state. Fix scene selection and scoped source routing before interpreting larger tool packets as authoritative context. This is **not** a 30–50-turn naturally occurring A/B, not a model token/cost measurement, and not evidence for a runtime cutover.

**Decision unchanged:** follow existing `00d` one-SHA/targeted/scene-local reuse manually, leave Phases 4a–4m dormant, do not restructure authority canon. No further framework expansion until an honest natural-turn paired pilot passes the documented correctness and token/latency gates.
