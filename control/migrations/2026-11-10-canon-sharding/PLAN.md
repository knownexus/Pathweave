# Canon sharding migration — development branch only

**Status:** Original previews remain non-authoritative. Newer-main append-only suffixes are now independently reconstructable for Character Bible, Relationship Map and World Glossary. Other authority and PENDING-ledger changes remain cutover blockers.

**Development branch:** `work/canon-sharding-2026-11-10` at original parent `8a014271b84085fb27a954bf012f9b9fc0f20807`.

## Non-negotiable invariants

1. Git branches are tooling/transaction workspaces, not new story-canon identities. Keep `ROOT` and `ASCENDANT` separate and leave `control/branch_registry.yaml` untouched until a deliberately reviewed routing change.
2. No migration preview can override `canons/ASCENDANT/10_World_Glossary.md`, numbered high-authority files, PENDING ledger, or live `main`.
3. Preserve **every original byte** of source content and all provenance identifiers in a lossless baseline. Superseded claims may be marked and routed, never silently erased.
4. When moving authority, update the numbered entrypoint, routing manual, startup checker, validator, sync target routing, mirrors and source links **together**, then verify that commit.
5. Do not alter the live session state, ledger, immutable captures, manifests, or package payloads as part of structural refactoring.

## Phases and acceptance gates

**0. Baseline and pilot (started).** Inventory sizes, capture source Git blob SHAs, create lossless glossary preview, and verify exact reconstruction. The preview is not canon.

**1. Authority manifest architecture.** Specify canonical ownership for `01`, `02`, `03`, `04`, `05`, `07b`, `10`; define a stable shard locator and redirect semantics. Extend `00b`, `00d`, `startup_check.py`, validator and sync instructions. Preserve numbered entrypoints.

**2. Glossary cutover.** Reconcile dated additions into topical files after resolving supersessions from higher-authority sources; keep exact archived original. Search for stale links and confirm `10_World_Glossary.md` index resolves all existing terms. No automatic promotion from this preview.

**3. Primary portrayal domains.** Character Bible and Relationship Map: global invariants in their numbered entrypoint plus authoritative per-character/per-relationship shards. Existing character sheets remain mirrors, never authoritative substitutes.

**4. Threads, mechanics, statistics and timeline.** Reorganise open-thread records with stable IDs, move detailed 07b mechanic domains, retain every explicit stat value in File 02/02b, and route chronology by event/arc.

**5. Regression and review.** Run startup gate + CI validator, exact token and GitHub-call benchmarks, provenance/knowledge tests, owner correction tests, ROOT isolation, checkpoint and sync simulations, and compare final branch against then-current `main` before merging.

## First-stage regression cases

- All glossary preview chunks reassemble into exactly the `10_World_Glossary.md` Git blob from the recorded baseline.
- Searching for a glossary heading returns at least one preview shard route and always reveals that preview is non-authoritative.
- `[[start]]`, `[[refresh]]`, `[[checkpoint]]` and `[[sync]]` continue to reference **live `main`**, not the development branch.
- Private knowledge/character relationships stay bound to higher-priority authority and newest PENDING changes.
- No canon or transcript content changes on the feature branch until the new routing and tests are complete.

## Intended benefit and measurement

Target single-topic reads of 2–6K tokens versus monolithic 20–90K token files where full-file reads were previously required. These are **per-lookup targets**, not measured overall reductions. Baseline performance against existing line-range retrieval and compare read latency, tokens, accuracy, and write amplification.

## Phase 1 large-domain preview evidence

| Source | Estimated original tokens | Fragments | Original `##` sections | Max fragment target |
|---|---:|---:|---:|---:|
| Character Bible (`01`) | ~75,445 | 38 | 75 | ≤4,000 estimated tokens |
| Relationship Map (`03`) | ~49,715 | 38 | 81 | ≤4,000 estimated tokens |
| World Glossary (`10`) | ~20,636 | 9 | 35 | ~3,205 estimated tokens |

These are *lossless excerpts*, not subject-normalized authority shards. Source-relative headings are discoverable, but dated updates still need reconciliation with higher-priority canon and PENDING ledger. The source files are unchanged; manifest source Git SHAs and code-point offsets are integrity gates. This milestone does not alter the roleplay runtime, startup script, `[[sync]]` procedure or `branch_registry.yaml`.

## Phase 1b: subject-oriented route candidates

A strictly non-authoritative subject catalog now routes **12 recurring characters** and **8 relationship pairs** across the original Character Bible and Relationship Map. Each section hit has an exact source ID, literal occurrence count and relevant lossless preview shard IDs. Relationship matches require both parties **within one original paragraph**, not merely somewhere in a multi-topic section.

Ambiguous aliases are intentionally constrained: Mira ≠ Meira, Art ≠ Artemis, Eve is Nevermore (but bare "Nevermore" also names places), Villy ≠ Billy, Academy covers must not imply identity or knowledge, and "Jake" alone may be a cover. The candidate index cannot declare current relationship state, knowledge or permission.

Run `python3 control/tools/validate_subject_route_previews.py validate`, or use `subject umbra` and `relationship phill_umbra` for exact source routes. These are static snapshots of source commit `8a014271` and fail validation if the numbered source changes.

**Still required for an authoritative cutover:** reconcile dated additions with the current PENDING ledger, choose one authoritative home per fact, implement active manifest and sync routing atomically with required safeguards and tests, and rebase against then-current main.

## Phase 1c: complete candidate-section ownership

`normalization/ownership.json` assigns **all 156 source sections** in Files 01 and 03 to one of three classifications:
- 38 single-topic sections that may be extracted exactly into a future authority shard (subject/relationship-specific, pending later-date reconciliation);
- 116 dated, ambiguous, multi-topic or unresolved sections requiring source-by-source reconciliation;
- two numbered entrypoint/preamble sections to preserve as indexes.

The 116 unresolved allocations are **not errors or missing facts**: they are explicit gates against silently rewriting append-only `ALT-SYNC` additions. Every section retains source offsets, the unchanged source blob SHA, the list of lossless fragments, and an explicit `can_activate_without_review: false` flag. The validator fails closed if any source section disappears, gets an unsafe premature owner, or becomes implicitly active.

File 01: 20 exact candidates, 54 review cases, 1 index. File 03: 18 exact candidates, 62 review cases, 1 index.

Next safe step: reconcile dated additions for one character/relationship at a time, preserve superseded/uncertain provenance and verify against stat sheets, character knowledge boundaries, relationship hierarchy and all PENDING ledger overrides. A future active-manifest cutover must update numbered entrypoints + startup/sync + validator atomically.

## Phase 2 pilot: Umbra / Phill–Umbra candidate normalization

The first small *reading-view* drafts are at `normalization/pilots/umbra/`: a portrayal profile and relationship summary. They consolidate **20 provisional claims** with **44 exact-source anchor references** across five pre-existing, SHA-pinned ASCENDANT files. Each fact has a stable ID, exact Unicode source offsets, literal evidence and a strict `requires_human_review_before_activation: true` gate. The validator rejects modified sources, altered quotes, missing claims, lower-tier-only evidence and silent activation.

This is a meaningful subject-level working draft, but NOT a canon ownership move: no original section is deleted, no previous ALT-SYNC assertion is silently superseded, no active manifest or sync engine is redirected, and the 116 unresolved mixed-topic section-review cases remain in the migration queue.

Further review must reconcile later `main` commits, fact priority and all PENDING entries; test confidentiality, independent agency and relationship identity before a transactional authority cutover. Baseline review and validation: `control/tools/validate_reconciliation_pilot.py`.

## Phase 2b: Umbra historical fact transitions (claim level)

The Umbra/Phill–Umbra pilot now records **10 source-grounded historical transitions** with **25 exact quote anchors** and an exhaustive, indexed map of **76 top-level source sections where Umbra appears** (39 from Character Bible, 37 from Relationship Map). Of those, **15** contain one or more anchored fact transitions, while **61** have not yet received a fact-level historical transition review.

Every one of the 76 sections retains `full_section_reconciliation: still_pending`; nothing is marked wholly resolved simply because a dating status, ring, Academy memory state, advisory role or Chosen condition has been clarified. The original **116 mixed-topic section review cases** in the broader ownership plan remain untouched.

See `normalization/pilots/umbra/HISTORY_REVIEW.md` and its `HISTORY_TRANSITIONS.json`; run `control/tools/validate_umbra_history_review.py`. CI verifies exact source anchors, all route coverage, correct identity/claim scope and blocked promotion. These automated checks protect integrity but do **not** certify semantic completeness or character-knowledge permissions.

**Next:** review the remaining historical mentions at paragraph/fact granularity, then introduce an explicit active-manifest cutover design only after coverage and source authority are fully reconciled.

## Phase 2c: Umbra paragraph-excerpt routing

The non-authoritative `umbra_passages/` preview indexes **every paragraph inside the 76 sections whose registered Umbra subject has a literal hit**: 149 Character Bible paragraphs plus 65 Relationship Map paragraphs, **214 in total**. It copies **110 exact candidate passages** (including explicitly Umbra-scoped heading context) into **17 preview files**, each with a hard ceiling of 12,000 Unicode code points (~3,000 estimated tokens). The **104 not copied** paragraphs remain mapped back to numbered sources by exact offsets and no source bytes are removed.

The manifests also track runs for oversized paragraphs, part-local spans, original Git blob versions and the rationale for literal extraction. A strict validator regenerates classifications from original source text and fails closed on changed/omitted paragraphs, altered excerpt bytes, unsafe paths and attempted promotion. All excerpts are **non-authoritative**. A candidate can contain multi-topic or historically superseded prose; do not infer character knowledge or a current fact from selection.

Selector limitations matter: cover `Vi`, pronouns and unspoken identities are **not** automatically collapsed into Umbra, and unmatched source sections lie outside the excerpt inventory. The existing **61 sections without targeted fact-transition reviews** and **116 broad mixed-topic section reconciliations** remain pending. This milestone builds an auditable, more efficient read route—not semantic clearance or measured API savings.

Local checks: `python3 control/tools/validate_umbra_passages.py validate` and `python3 control/tools/test_validate_umbra_passages.py`.

## Phase 2d: follow-up historical review and queued reconciliation

The follow-up casebook adds **15 provisional, source-anchored fact reviews** supported by **32 exact quotations** covering Umbra's early life, Court founding principles, personal autonomy, Saelis, training/contract boundaries, Tessa's hidden knowledge, Owlbra cover visibility, separate proposed governance, chosen marks/Sable, family audience restrictions, Academy Vex identities, scoped private disclosure, garden plans, and conditional assassin work.

The follow-up queue accounts for the **61 sections that had no fact-level historical review in Phase 2b**: 19 now contain cited new fact evidence, 42 remain untargeted. Together with the original 15 targeted sections, **34 of the 76** literal-Umbra source sections now contain at least one narrowly scoped claim review. **Every one of the 76 remains open for complete section reconciliation**. The broader 116-section ownership review queue is unchanged.

The machine labels `P1_identity_knowledge`/`P2_boundary_commitment`/`P3_portrayal_incidental` are *keyword-based review-priority suggestions*, not semantic accuracy, historical truth or authority. They direct manual attention, and may be wrong for specific passages. `FOLLOWUP_REVIEW.json` anchors candidate evidence to original SHA-pinned text and paragraph routes; the validator recomputes citations, queue coverage, scope and status, and forbids silent promotion.

Next: review remaining 42 untargeted source sections, verify exact transcript evidence for ambiguity-sensitive cases, reconcile mixed-topic ownership against the PENDING ledger and design an atomic authority cutover only after that work passes.

## Phase 2e: full first-pass triage, not full reconciliation

A source-exact casebook at normalization/pilots/umbra/REMAINING_SECTIONS_TRIAGE.json records 42 additional quote-anchored findings, one for each section still untargeted after Phase 2d. Together with the earlier 34 scoped-reviewed sections, first-pass findings now cover **76 out of 76 original top-level sections containing literal Umbra mentions** (39 Character Bible, 37 Relationship Map).

These are **scoped source findings, not 42 new current canon facts**. Findings include historical-status warnings, third-party material, private knowledge boundaries, literal transcript gaps, older memory states, proposals without appointment, and owner-corrected identity, visual or voice restrictions. The archived Gauntlet paragraph's "Not seen again" statement is explicitly classified as stale relative to later Umbra canon.

**All 76 full-section semantic reviews remain pending**, and the migration-wide 116 mixed-topic ownership review items are unchanged. The validator requires all 42 source-spans, exact Git blob quotation matches, candidate-only destination labels, and inactive review flags. No numbered authority, ledger, state or runtime router has changed.

Next: reconcile complete content and conflicting currentization for every affected fact and test with primary transcript evidence, current state and PENDING ledger before any active shard promotion.

## Phase 3a: complete mixed-topic source-unit review routes

The 116 source sections marked `reconciliation_required` are subdivided without loss into 1,667 exact Unicode-offset line/inline-bullet units (Character Bible: 863 in 54 sections/11 index parts; Relationship Map: 804 in 62 sections/10 parts). The original text is unchanged and every unit maps to its numbered document.

Of 415 units carrying explicit leading bold labels, 94 receive conservative *candidate-only* owner hints from a fixed mapping. The other 1,573 units remain **unassigned** because they are formatting, mixed context, uncertain labels or would require identity/knowledge inference. Every parent section still requires reconciliation; an owner hint grants no canon authority, new knowledge, consent or mechanics.

Source-unit validator recomputes all boundaries, source SHAs, labels, hints, keyword-risk flags and coverage. CI rejects missing/modified units and attempted authority activation.

**Blocking source drift:** after this project's original frozen baseline, live `main` advanced four commits, changing at least Character Bible, Phill stat sheet, current state and ledger. See `normalization/owner_units/BASELINE_DRIFT.md`; the new source versions must be integrated and all affected indexes rebuilt before any live cutover.

## Phase 3b — pinned newer-main source append overlay

At observed live `main` SHA `15ee59d84228d381ba65e796758bf12a8d0b0df3`, 11 commits and 154 changed paths separate the active canon from the frozen `8a014271` migration baseline. Character Bible (10,439 new Unicode characters/five headings), Relationship Map (5,232/five) and World Glossary (1,177/one) are **strict append-only extensions** of their frozen source blobs.

Four small delta parts (16,848 exact new characters total) can be concatenated with the original unchanged numbered files to reproduce *exactly* each observed new Git blob SHA. [Source manifest](main_delta_overlay/manifest.json) and [154-path drift inventory](main_delta_overlay/changed_files.json) are checked by `control/tools/validate_main_delta_overlay.py` and CI corruption tests.

**Not an authority cutover or complete rebase.** Phill's stat sheet, current state, and live ledger have nonappend edits; the mechanics reference and numerous other canon/mirror and transcript records also changed. Their fact/knowledge/precedence review remains outstanding, especially latest PENDING/PARTIAL entries. The overlay is frozen to one observed main SHA: later main changes must be checked again before merging. The active manifest and startup/sync router are not changed.

## Phase 3c — small source-exact newer-main review units

The observed `15ee59d8` append overlay now has a **generated, validated 70-unit literal review route**, spanning 11 new headings in 01/03/10. It is computed from the existing hash-pinned four physical delta parts (no duplicated source and no new authority files). Units split only on unindented root bullets, with exact Unicode offsets, original file paths and part-local offsets. All heading/prefix material is retained; cross-part units are tracked without losing characters. This adds an efficient route for inspecting particular new facts before reconciliation.

The CLI `control/tools/route_newer_main_append_units.py` supports `validate`, `stats`, and `find <literal> [--domain ...]`. Tests enforce exact coverage, blocked activation, cross-part routing and fail-closed source tampering. **No inferred subject, status, relationship, or private knowledge is promoted**; literal labels are not owner assignments.

**Next review gate:** reconcile the 70 units by domain against then-current stat sheets, PENDING ledger, Character Bible and Relationship Map; prioritize the internally edited state/ledger/stats/mechanics and verify newer main hasn't advanced before any authority cutover. Benchmark actual GitHub call count and context tokens against the existing targeted line-range fast path, rather than equating smaller files with guaranteed savings.

## Phase 3d — proven append-only mechanics deltas (non-authoritative)

Rechecked ASCENDANT's `07b_Mechanics_Reference.md` against the frozen `8a014271` base and observed `15ee59d8` main. It is a **strict append-only extension**: +6,304 Unicode characters, three `##` headings, old Git blob `02ea3b90…`, new Git blob `49a6d88b…`. The complete suffix is retained in one small, exact preview part, not rewritten into active mechanics canon.

The four-document overlay now reconstructs **23,152 appended Unicode characters** in five small parts across 14 headings. The literal review-unit CLI verifies **103 route units**, including 33 exact mechanics units and the prefix before the first heading. Existing integrity checks reject changed sources, part bytes, offsets and premature authority activation.

**Remaining hard blockers:** nonappend edits in `02_Phill_Stat_Sheet.md`, `00_CURRENT_STATE.md`, `11_LIVE_SESSION_LEDGER.md`; all 154 changed paths and older mixed-topic sections still require reconciliation. Exact-byte preservation establishes neither safe present-tense mechanics nor final owner routing. Reverify the latest `main` SHA before any cutover.

## Phase 3e — nonappend source-diff mapping, not reconciliation

New `nonappend_delta_preview/` patches reconstruct the three pinned newer-main blobs that could not be handled by the append-only overlay: `00_CURRENT_STATE.md` (7 line groups), `02_Phill_Stat_Sheet.md` (5), and `11_LIVE_SESSION_LEDGER.md` (14). The 26 changed-line groups preserve **16,521 inserted/replacement and 8,745 removed code points** with explicit old/new line and Unicode code-point locations.

The source and patch Git hashes and resulting observed-current blob hashes are independently pinned in the validator, so changing an edit, dropping it, changing the frozen numbered source or switching status to active fails closed. The patch storage is review evidence, not the new source of current stat values or the ledger.

**Next:** fact-level audit of each edit, especially the stat sheet's new skill section and the ledger's rotation/archival boundaries. Reconcile with then-live current state, PENDING entries, higher-priority authority and exact transcripts as needed, and explicitly measure GitHub calls/tokens for targeted retrieval. After this, an active-manifest cutover still needs atomic startup/sync changes and regression tests.

## Phase 3f — risk triage and realistic retrieval payload measurements

Exactly **26 nonappend edit groups** are now in `nonappend_delta_preview/semantic_review_queue.json`, each with its pinned source offset, a specific open review question, and a conservative P1/P2 triage priority. No group is marked reconciled. Priority is a reviewer hint, not authority. The stat-sheet skill definition, saved scene endpoint, and ledger rotation/partial statuses are explicitly flagged for source validation before cutover.

The offline benchmark `control/tools/benchmark_canon_retrieval_payload.py` evaluates all **103 append-only source units plus 26 nonappend changed-line units (129 total)** with three retrieval payload strategies: (1) whole observed numbered file, (2) targeted line range of the observed numbered file, and (3) entire preview shard or patch JSON needed for that unit. It verifies that each exact source unit is covered and calculates UTF-8 byte counts, not guessed token costs. It assumes the locator is already known, no part cache, and excludes manifest discovery, network latency, response wrappers, and mandatory current-authority reads. These are structural payload measurements **not an end-to-end production performance claim**.

The existing targeted line-range fast path is a first-class comparison; if it already wins, do not claim sharding saves calls or cost. Only a future real tool/provider experiment with cached and uncached traces, concrete recurring user queries, and quality/knowledge-boundary checks can justify authority cutover. Next gates: full fact/ledger reconciliation and one-SHA active routing+sync tests.

## Phase 3f measured decision — targeted retrieval wins these route-known cases

See [the reproducible benchmark report](RETRIEVAL_BENCHMARK_2026-11-11.md). For 129 exact source units on the pinned observed main snapshot, modeled content totals were **23,361,990 UTF-8 bytes** for full numbered-file reads, **39,879 bytes** for targeted line ranges, and **894,242 bytes** for whole preview shards/patches. Every preview payload was larger than its known line range; modeled file calls were 130 preview versus 129 targeted before discovery. This is not end-to-end API latency, token cost, or a quality benchmark.

**Decision: do not promote physical authority sharding for retrieval optimisation on this evidence.** Improve pinned topic/section/line locators into live numbered authority instead, then measure real query success, cold-start/discovery overhead, concurrency, writes and hidden-knowledge safety. Keep preview-only status and all 26 semantic review cases OPEN until independently reconciled.

## Phase 4a — safe route discovery without physical authority sharding

Generated a non-authoritative, **7-file / 707-heading** compact locator from exact canonical bytes reconstructed at observed main `15ee59d8`. The seven per-domain indexes total **44,874 UTF-8 bytes** against **928,396 bytes** for their full numbered source files (plus a 4,918-byte manifest). Every entry is only a literal heading and Markdown hierarchy with bounded source lines and a source blob SHA; no ownership, semantic indexing, or hidden-knowledge inference. The locators include current state, Phill stats, Character Bible, Relationship Map, Mechanics Reference, World Glossary and live ledger.

The CLI requires a freshly verified `main` SHA before exposing an actionable route; a different current SHA rejects all old line numbers. Follow returned routes with a **targeted line-range read of the numbered file at that exact SHA**, then check current state/PENDING/stat priority and knowledge rules. Missing heading hits require fallback to existing reverse-provenance/callback indexes or source search; this is **not** an exhaustive body-text retrieval method.

This is an index-size and correctness milestone, not a demonstrated end-to-end latency/API cost win. Benchmark cold discovery, cache hits, relevant body-only query misses, stale-index refresh cadence, and actual quality before any runtime adoption. The 26 fact-level review cases remain open and authority cutover blocked.

## Phase 4b — bounded literal body discovery, indexed misses and overhead

A pinned, **preview-only 26-term** line-postings index adds exact body-line discovery to the Phase 4a heading routes. It is **15,750 UTF-8 bytes** with 3,380 postings across seven canon source blobs, and its validator reconstructs source SHA-verified bytes from frozen canon and Phase 3 overlays before checking every locator. Searches require an independently verified matching live `main` SHA; unlisted terms yield an unsupported-query error, not a false fact absence.

Controlled fixture: of 182 file/term combinations, 139 had line hits; the existing substring-heading index would find heading matches in 56, leaving **83** body-positive pairs (59.7%) without that heading hit. An exact whole-term heading matcher finds 53, leaving **86** (61.9%). Phrase examples without any heading include `Price of Severance`, `Umbral Lotus`, `Filo` and `phasing`. Terms were **curated**, so none of these is a general semantic recall rate.

Source-byte overhead for **one earliest five-line window** of each of 139 positive cases: **177,540 bytes** with lines already known; **193,290 bytes** with one shared 15,750-byte index fetch; or **2,366,790 bytes** if separately cold on every positive case. The latter omits 43 zero-hit cases and all fallback costs. These are modeled content calls and UTF-8 bytes, not API latency, user tokens, quality or safe-knowledge verification. Broad names generate substantial fanout; no ranking by recency/character-knowledge is inferred.

**Next:** add live-main incrementality/refresh tests and representative end-to-end query fixtures including fallback, stale index, provenance and knowledge checks. No runtime cutover until the semantic review queue and all authority invariants pass.

## Phase 4c — authored RP-query routing fixtures and SHA-scoped cache model

New `continuity_query_fixtures/cases.json` pins 20 manually anchored routing prompts (not naturally inferred semantic queries): **8 unique source-locator previews, 5 ambiguous matches requiring human/source disambiguation, 4 existing callback/source/retcon fallbacks, 3 private-knowledge-first deferrals**. The evaluator calls the existing Phase 4a/4b validators before recommending only source-path/line-range reads, never yielding a source fact or a knowledge entitlement. Fail-closed freshness logic rejects missing or differing externally verified current `main` SHAs, regardless of any warm locator cache.

Modeled UTF-8 content bytes for the pinned 20-question batch: **49,972 index + 7,415 canonical source = 57,387** for shared cold caches; 0 incremental for an identical warm repeated batch at the same SHA; **153,961 index + 7,415 source = 161,376** independently cold. This *excludes* validation/head/manifest/HTTP costs, user-model tokens, fallback/read/search costs for seven deferred cases, and all semantic/knowledge checks. Physical shard promotion remains **NO-GO for retrieval savings** on current evidence.

**Next:** design correct incremental index rebuild for moving `main` with source-SHA diff detection; add a realistic end-to-end evaluation that prices fallback and verifies downstream knowledge/consent, not only successful literal matching. Do not make a runtime authority switch or mark semantic reconciliation complete from route fixtures.

## Phase 4d — incremental rebuild and commit-scoped invalidation

Introduced `control/tools/rebuild_canon_locator_preview.py` and its pinned regression suite, with a non-authoritative v2 index layout: **two content-addressed per-source index blobs** for each of seven numbered canon sources. The previous heading/body index validators seed exact baseline source text, then a new candidate source-blob receipt determines which domains have changed. Only changed domain index bytes are regenerated; unchanged source index bytes are reused verbatim. Simulation: 1 changed domain -> **2 rebuilt / 12 reused**, no tracked changed domains -> **0 rebuilt / 14 reused**.

**Safety:** even unchanged index content does NOT license old main-scoped cache routes after the commit SHA changes; invalidate all seven runtime source domains and require a fresh same-main SHA/tree proof before later serving any route. Candidate SHA/receipt are input claims, not authenticated by this tool. Generated bundle is forced to `preview_only`, `freshness_verified_by_tool: false`, `actionable_routes: false`; it cannot become live canon. All saved outputs go to a new directory outside the repository, with SHA reread verification. A synthetic extra heading verifies a shifted real section locator (426 -> 427) without editing story files.

**Still needed:** authenticated GitHub tree diff + multi-commit durable source cache and atomic index publishing, stale/mixed revision race tests, user-question relevance/quality verification and outstanding fact/knowledge reconciliation. Details in [Phase 4d design](incremental_locator_preview/README.md).

## Phase 4e — authenticated source-tree refresh, head race rejection, local preview publication

Added `control/tools/github_pinned_locator_refresh.py` with GitHub REST GET-only transport (`GH_TOKEN`/`GITHUB_TOKEN`), explicit `refs/heads/main` validation, one-commit three-step nonrecursive tree walk, exact seven-file blob receipt, and base64, byte-size and Git SHA checks for changed source payloads. A second live-head read blocks mixed revisions, and local publication rechecks head after index staging and immediately before atomically swapping `last_built_preview.json`. Ref drift, lost/renamed path, truncated/malformed tree and blob mismatches fail closed. Staged indexes are stored outside the repo, scoped by commit and remain `preview_only` / `actionable_routes: false`.

CI tests simulate both blob-read and pre-publish races using an injected fake GitHub JSON transport; selected API shapes were separately checked against live connected GitHub. There is **no proof yet of running the new Python client with actual private-repo credentials**, no remote GitHub write and no source/knowledge authority cutover. A local pointer is not a forever-fresh lease, and a consumer must reverify head each read transaction.

**Next:** durable multi-hop source cache with protected concurrent publisher, authenticated integration fixture in a secure runner, end-to-end callback/provenance/consent tests and actual token/latency measurements. The 26 nonappend semantic and 116 mixed-section reviews stay OPEN, and physical sharding remains unsupported as a retrieval-performance cutover.

## Phase 4f — persistent cross-commit verified source cache and POSIX single-writer publication

Implemented `control/tools/durable_github_locator_cache.py` with owner-only local content-addressed Git blob storage, a Git-SHA-scoped historical preview pointer and a nonblocking inter-process `flock` protecting the entire refresh transaction. On a later process invocation it rereads and validates previous saved source/index bytes and the pointer manifest, then uses Phase 4e's authenticated GitHub one-SHA tree reader to fetch **only changed canonical blobs compared to that last cached snapshot**. An initial frozen baseline can seed a new cache, but corrupted cached state cannot silently fall back to it.

Simulated multi-commit test plan: A changes Phill stats, B changes current state, C changes unrelated files, then C repeats. Expected per-update physical index rebuild/reuse **2/12, 2/12, 0/14, 0/14**; downloads for these steps **1, 1, 0, 0**, excluding the GitHub HEAD/tree metadata reads. An interrupted publish retains the old historical pointer; a complete orphaned snapshot can be read back, compared exactly and safely linked by a later successful preview-only publication. Local lock contention, including a separate process, must fail closed.

Source data remains private on local storage (root 0700, blobs 0600); backup, leakage and retention policy require separate review. GitHub REST client is read-only. **No runtime router, no live canon write, no perpetual freshness lease, no semantic approval**. Still required: credentialed integration and end-to-end query latency/knowledge/consent quality tests, remote cross-host coordination if used, cache cleanup design and the open 26 + 116 semantic review queues.

## Phase 4g — connected-source verification, one found false-positive, safe fallback receipts

At observed live GitHub `main` `15ee59d8`, verified all eight Phase 4c unique source line windows and their source Git blob SHAs using the connected GitHub tool. Actual range responses totaled **7,407 UTF-8 bytes**, compared with 7,415 B in the earlier local newline-inclusive model. **Quality regression identified:** `mira_baking_section` matches `01_Character_Bible.md` heading “Phill — cooking and baking history”, not Mira's baking incident. Its subject correctness is **REJECTED**. The dedicated Mira callback reference (`REF-ASC-MIRA-BAKING-001`) and its exact `TX-ASC-20261018-004` manifest/shard are verified as a safer **provenance route**, not interpreted as player-visible transcript knowledge or permission to answer.

New `retrieval_quality_preview/pinned_github_read_receipt.json` pins 8 observed source windows and 22 Git-tree path/blob SHA/source-size receipts from the proper `canons/ASCENDANT/reference/` and control trees. `audit_pinned_retrieval_quality.py` validates these against SHA-reconstructed source, conservatively rejects the known bad subject hit and records *required but unread* authority, stat, PENDING, 07a, relationship, callback and package evidence for each case. **20 cases: 7 lexically exact unreviewed, 1 rejected subject mismatch, 5 ambiguous, 7 deferred; 0 authorized answers.** Six distinct full source Git blob files would occupy **722,961 bytes** versus observed 7,407 B of connector targeted windows (**97.60×**), excluding envelope/lookup/latency/tokens/fallback and quality adjudication. **This is not an end-to-end win; the semantic error is an adoption blocker.**

**Next:** produce independently judged realistic relevance/knowledge fixtures and implement transcript/provenance/participant-scope review for deferred cases. Authenticated standalone Python live-token integration remains unproven. Prior semantic review queues (26 nonappend and 116 mixed-owner sections) stay open; authority sharding and runtime locator activation remain **NO-GO**.

## Phase 4h — selected immutable callback evidence chain + negative subject/knowledge controls

Added `control/tools/verify_baking_callback_provenance.py` and a synthetic-tamper regression suite. The observed failure `mira_baking_section` is still **REJECTED** as a subject mismatch; this new verifier follows the correct dedicated Mira callback (REF-ASC-MIRA-BAKING-001), reverse/callback indexes and `TX-ASC-20261018-004` package. It checks manifest `status: immutable`, `canon_effect: evidence_only`, shard Git blob and SHA-256, byte length and **41 ordinal boundaries** (20 USER, 21 ASSISTANT). Nine phrase probes are pinned to the actual retained messages 16–24, and five explicit non-inference guards reject literal bomb/magic-eggs/precise historical date/unwitnessed process claims. Source audience/eyewitness rules are validated against the reference and 07a/knowledge index. **All claims still require current authority checks; 0 story answers/knowledge permissions are granted.**

The byte count for the nine read-only source files checked in the engineering snapshot is **169,866 B**, with **33,142 B** for dedicated reference+manifest+full shard. This is local verification work, not observed API latency, current-use performance or a general relevance evaluation. The source probe labels are manually chosen and therefore not an independently blinded benchmark. **Next** test natural-language source selection with independently labeled relevant/irrelevant candidates, larger fallback samples, and secure live-token integration; preserve open 26 + 116 semantic review gates and runtime NO-GO.

## Phase 4i — natural-language relevance baseline with separate evidence labels

Created `relevance_benchmark/queries.json` with **30** user-like natural-language queries containing no source pointers; `labels.json` separately contains **20** source-adjudicated relevance anchors and **10** held-out no-admissible-source-in-scope scenarios. The source-selection program uses deterministic, clearly constrained BM25 on **712** content/heading candidates at pinned original GitHub SHA and **never reads labels until after ranking**. Positive gold labels were checked against current pinned GitHub content/heading lines. The q01/q19 contrast distinguishes **Mira's flour/eggs callback** from **Phill's baking history** rather than counting both as lexical hits. The output grades top-1/top-5 and MRR@5 and exposes false-looking hits for unadjudicated or private cases without automatically answering any of them.

**Annotation limitation:** Author of the queries also source-adjudicated labels, so this is **not** a blinded externally reviewed dataset. GitHub Actions for Phase 4g/4h were still queued without a runner and should not be described as passing. A production evaluation requires real, consent-safe user-query samples, independent judging, complete source corpus and exhaustive fallback/knowledge checks. No runtime cutover.

## Phase 4i corrective follow-up — pinned-object source access and scorer sanity check

Phase 4i's first scheduled CI job completed **failure** because Phase 4h requested post-fork main-only reference files from its old engineering branch checkout. The new helper `read_immutable_git_evidence.py` reads source bytes exclusively from `15ee59d8:<canonical_path>` using local Git after CI fetches that exact historical commit, rechecking each expected blob SHA; it does not use a moving ref or populate branch canon. Both Phase 4h and 4i now consume the same immutable read helper, with tamper-specific local fixture roots retained. The Phase 4h YAML part-field parser also now accepts exact indented keys.

The separate JavaScript baseline reproduction (not Python CI) scored **16/20 top-1**, **19/20 top-5**, **MRR@5 about 0.867**, and nonempty matches for **all ten** bounded no-adjudicated-source queries. The latter strongly illustrates the need for an evidence-admissibility gate rather than treating a top-ranked lexical match as answerable. Do not report those numbers as independently blind, production-grade or current-session measurements. Next adoption gate: run the corrected Python tests green and evaluate safe abstention against held-apart labels.

## Phase 4j — no automatic promotion from similarity scores to RP answers

Added `control/tools/evaluate_evidence_abstention_gate.py` and a fail-closed regression suite. The tool reads the 30 query-only BM25 rankings before opening any gold labels, cross-checks every candidate's path and source SHA against the pinned corpus, and emits **review-only** plans. Same-SHA live GitHub authority and registry, current state/PENDING/stat priority, subject relevance, privacy/consent/participant scope, later retcons and actual callback/transcript evidence stay mandatory. Topic/privacy regexes only add review obligations and **never** grant access or remove unconditional checks. Source content, story answers and knowledge grants are withheld.

Expected controlled evaluation: **20** author-adjudicated positive queries and **10** no-adjudicated-source-in-bounded-corpus queries, every query yields only a review plan, and the no-gold group still has ten nonempty lexical suggestions. This is not an empirically measured permission/abstention rate, nor proof the model can answer the 20 positives after safe review. Independent blind relevance labels, actual current-SHA evidence admission, external channel/knowledge adjudication and end-to-end latency remain TODO. No main write, authority cutover or semantic queue closure.

## Phase 4k — exact GitHub snapshot evidence handoff, explicitly non-authoritative

Introduced `control/tools/handoff_canon_evidence.py` and deterministic injected-GitHub-JSON regression tests. A candidate must specify exact path, heading line, expected commit SHA and source Git blob SHA. The handoff obtains fresh authenticated `main` HEAD, verifies it matches the expected commit, resolves all source locations from that commit's immutable Git trees, and reads SHA-validated bytes of **ten** required hierarchy/knowledge sources (registry, current state, PENDING ledger, both stat sheets, Character Bible, relationship, core rules, 07a and retcons). It then verifies candidate blob and heading line, measures up to 12 source lines and checks main again for drift. All policy reads are `NOT_ADJUDICATED`; output includes hashes/lengths/remaining obligations, **not prose, an answer, channel approval or semantic truth**.

This closes *blob/path provenance* at the handoff boundary but **not answer admissibility**. Tests cover stale ref, changed candidate, missing control/ledger/retcon, wrong registry primary, corruption, unsupported tree path, untrusted candidate fields and a moving ref. Network reads use the real GitHub client interface with synthetic JSON; private-token live integration, callback package proof and human/agent semantic reconciliation remain outstanding. Do not cut over runtime, mark PENDING resolved or shard numbered canon based on this.

## Phase 4l — bounded subject/evidence anchor check and potential PENDING/retcon overlap holds

Added `control/tools/evaluate_canon_evidence_reconciliation.py`, its mocked-GitHub regression suite and [phase design](reconciliation_preview/README.md). It starts with 4k's exact main/registry/ten-policy/candidate SHA check, then rereads the **same** immutable source, ledger and retcons blobs and checks `main` again. A narrow reviewer-requested literal source anchor must exist **within the selected heading section**. Explicit misattribution (a Mira baking query against a Phill baking heading) is rejected. It flags possible status-bearing PENDING/PARTIAL/MERGED ledger and retcon section overlaps but **never claims a fact is superseded or cleared** automatically. An empty match list cannot clear older archived PENDING items or unknown semantic scope. All source/provenance/consent/knowledge answers remain **review-only and blocked**.

Mocked API tests cover wrong-subject/heading boundary, statuses, missing anchor, moving HEAD, stale blob, malformed input, corrupted bytes and private/public reviewer-label non-entitlement. No independent blind judge, real GitHub-token integration, full authority adjudication, production performance data or runtime activation. Keep 26 nonappend and 116 mixed-section review queues OPEN.

## Phase 4m — source-hashed competing-claim dossier and no automatic fact selection

Added `control/tools/assemble_canon_claim_dossier.py` and `test_assemble_canon_claim_dossier.py` plus the [contract and examples](claim_dossier_preview/README.md). Multiple evidence cards must bind to the same expected GitHub `main` commit using Phase 4k's authenticated same-commit policy handoff and exact Git tree blob verification. Cards declare subject, predicate, event/context and time scope; the tool **does not assume those labels are semantically correct**. It validates bounded Markdown sections and anchors and rejects wrong-subject headings. Same-scope differing value labels flag potential collisions; path-derived authority classes distinguish explicit stats from Bible, current state, PENDING/PARTIAL/MERGED, retcons, transcripts and reference mirrors. It flags potential fact priority for a separate reviewer but **never resolves it by keyword, metadata, Git SHA or reviewer assertion**.

Mock cases exercise stat/Bible conflict; same/other-scope PENDING; MERGED non-override; owner-retcon review; misleading Phill/Mira headings; next-heading anchor exclusion; equal label non-approval; Vex/consent uncertainty; stale and moving main; corrupted blobs and untrusted approval claims. The output contains hashes/line bounds only, no source prose, literal value labels, story answers or automatic knowledge grants. Semantic adjudication, credentialed GitHub live-token end-to-end test, privacy-scoped annotations and real answerability remain open. **No RP cutover; previous 26 + 116 queues untouched.**


## 2026-11-11 decision: stop expanding the retrieval framework; measure actual RP

**Optimization pivot, not an authority migration:** [Connected-GitHub performance measurement and minimum-runtime decision](runtime_fast_path_decision/README.md) records eight actual targeted line reads versus seven distinct full-file reads from pinned live `main`: **9,318 B vs 729,918 B** of returned source text (**98.72% less**) with **5,366 ms vs 5,317 ms** summed one-run connector-call wall time (no demonstrated latency win). A separate [machine-readable receipt](runtime_fast_path_decision/MEASUREMENT_2026-11-11.json) pins paths, Git blobs, ranges and individual observations.

**GO:** follow existing live `control/00d_Runtime_Fast_Path.md` (same-SHA startup, one-pass scene-local reuse, targeted ranges, exact callback package, knowledge/PENDING checks). **NO-GO:** physical canon sharding or activating the work-branch Phase 4a–4m indexing/abstention pipeline. The next allowed engineering step is a **real 30–50-turn, consent-safe A/B grounding pilot**, measuring actual full tool counts, input tokens and latency while preserving continuity. Stop the project if the existing fast path already achieves the observed benefit. Semantic ownership review queues remain open but are **not prerequisites for using the existing targeted-read fast path**.


## 2026-11-11 connected-tool replay — 30 authored lookups, quality blocker found

The [30-query connected Pathweave continuity-lookup baseline](runtime_fast_path_decision/PILOT_BASELINE_AND_GATES.md) records actual connected-tool call timing and privacy-preserving payload metadata against one pinned live `main` SHA. **30 authored questions**, **71.434 s** combined lookup-call wall time, **1.782 s** median, **4.674 s** p95, **607,791 bytes** of returned JSON. The gold *document path* appeared among retrieved evidence for **12/20** author-labeled positive queries, while **8/10** bounded no-adjudicated-source prompts still returned `EVIDENCE_FOUND` (source retrieval is not answer approval).

**Critical correctness blocker:** `get_scene_context` selected a **superseded soul-space checkpoint** in its structured scene summary although the SHA-verified current state specifies **Jake Thayne's lab with Eve** as the latest endpoint. An exact latest-endpoint `continuity_lookup` returned `UNRESOLVED` despite that source being in current state. Fix scene selection and scoped source routing before interpreting larger tool packets as authoritative context. This is **not** a 30–50-turn naturally occurring A/B, not a model token/cost measurement, and not evidence for a runtime cutover.

**Decision unchanged:** follow existing `00d` one-SHA/targeted/scene-local reuse manually, leave Phases 4a–4m dormant, do not restructure authority canon. No further framework expansion until an honest natural-turn paired pilot passes the documented correctness and token/latency gates.
