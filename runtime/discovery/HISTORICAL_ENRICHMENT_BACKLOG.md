# Phase 11 — Evidence-first historical enrichment backlog

Status: read-only audit plan. No canon edits, annotation promotion, automated knowledge grants or production rollout.

## Measurement baseline

The CI-only `coverage` command reports aggregate counters for a selected commit. Copy the full 40-character output SHA alongside results before comparing revisions. Never compare unlike corpus scopes or schema versions; do not interpret small counts as missing historical facts. The primary goal is to identify **review queues**, not infer a denominator for story completeness.

## Prioritised review queues

| Priority | Queue | Trigger | Manual resolution / acceptance gate |
| --- | --- | --- | --- |
| P0 | Unresolved event participants | `unresolved_event_people > 0` | Inspect exact indexed event `Who` field, applicable identity and cover scope; resolve only when unique; retain ambiguity otherwise |
| P0 | Unresolved event transcript anchors | `unresolved_event_anchors > 0` | Check package, message locator, canon and SHA-verified transcript classification; do not convert summaries to exact evidence |
| P1 | Missing reviewed temporal detail | Temporal nodes/anchors vs reviewed milestones | Identify candidates *only* when unique canon-local evidence and explicit before/after semantics exist; never equate Git recording order to story order |
| P1 | Knowledge-history enrichment | Current assertions vs reviewed `knowledge_transition` | Require separate evidence for specific holder, fact, event, and acquisition/forgetting mode; co-presence, co-mention and reader knowledge never suffice |
| P2 | Relationship evidence fidelity | Existing `discovery_relationship` bundles | Verify source spans, PENDING overrides and scope before proposing descriptive links; relationships are not implied by proximity |
| P2 | Cross-index navigation | Text records not linked to an existing event or entity | Offer provenance-bearing candidate links only; preserve canon locality and do not generate a new event or ID without review |
| P3 | Retrieval convenience | Search/index coverage and known-anchor benchmark | Optimise presentation/ranking after higher-risk ambiguity queues; maintain lexical baseline and immutable source spans |

## Review standards

1. **Immutable inputs:** record source commit, canon ID, source path and blob, exact locator and span or a deliberately unresolved marker.
2. **Respect authority:** character sheets and canon overrides outrank transcripts, summaries and discovery mirrors; current-state/PENDING facts retain their special handling.
3. **Knowledge barriers:** individual knowledge transitions need explicit holder-specific evidence and story event; a historical mention does not grant another character knowledge.
4. **Time semantics:** event time, recorded commit and inferred chronology are different; absent ordering remains unresolved.
5. **Proposals only:** any future extraction output should be a review queue in private development storage. Never write derived observations into canon automatically.
6. **Acceptance tests:** use positive, ambiguous, cross-canon, stale-blob, wrong-scope and summary-only negative fixtures. No changes may expose private transcript text in CI logs by default.

## Decision gate for enrichment implementation

First capture a green full-corpus CI coverage report at a pinned SHA. If unresolved-count queues are empty, skip them rather than fabricate tasks. Drill into only nonzero queues using read-only SQLite queries in a private environment; record reviewed disposition (resolved / ambiguous / not supported / deferred). After this, design a proposal file format and test review gates. The Phase 10 offline environment is the only approved runtime for this work; hosted staging and production remain out of scope.

## Scope and security

This plan changes neither source canon nor transcripts. Its triggers are observed counts in a derived database and cannot override authoritative narrative. No developer build, plugin package, CI system or draft PR is an independent source of story truth.

## Phase 11.3 observed baseline and drill-down

From CI run 45039627759, pinned commit `2b723ed8df1ffbfbe8f9919a5af80df309ae40d6`: 1187 indexed sources, 27221 indexed records, 375 SHA-verified exact transcript sources, 28 shard-only sources. ASCENDANT: 449 structured events, 638 unresolved participant labels, 430 unresolved anchors and 380 resolved anchors; 26 entities, 24 relationship bundles, 6 knowledge assertions, 24 reviewed temporal milestones, 21 reviewed knowledge transitions. ROOT: 14 entities, 15 relationship bundles, zero structured events and reviewed transitions in this index. These are observed *index* counts, not missing-canon counts.

Use `staging_cli ... unresolved --canon ASCENDANT` for reason-grouped, aggregate-only queues. `--include-items --limit 20` is an explicit private operator action exposing bounded event/source locators but no names or quoted transcript text. Review source in a trusted local environment, and never auto-convert an unresolved route into a claim. CI should log only aggregates, never opt-in items. The unresolved report must reconcile reason groups with pinned coverage totals.

## Phase 11.4 filtered operator review

Private operators can request a stable bounded window after seeing aggregate reason codes: `unresolved --canon ASCENDANT --include-items --participant-reason unresolved --limit 20 --offset 0`, or `--anchor-reason REASON`. Reason filters are exact and must appear in the pinned index; invalid and absent values fail closed. Source content and participant labels remain withheld, even on opt-in item rows. Each page is sorted deterministically by event/ordinal or event/endpoint and is bound to one Git commit, not automatically promoted to canon. `--include-items` is required for item rows, and this mode must not be enabled in shared CI logs.

## Phase 11.5 — verified resolution-reason distribution

CI run 45040596187 at commit `492b00542e55fe8cc75156e9e41f446cb0b1979b` passed the two read-only `unresolved` aggregate queries (ASCENDANT and ROOT). For ASCENDANT, the 638 unresolved participant references separate into **592 `unresolved`** (no current graph match) and **46 `scope_ambiguous`** (context-dependent aliases). The 430 unresolved event anchors separate into **322 `locator_not_indexed`**, **54 `unmapped`**, **52 `nonexact_locator_unresolved`**, and **2 `cross_canon_locator_unresolved`**. ROOT has no unresolved entries in these two queues in this snapshot. These values are observed index diagnostics, not error rates or canon completeness.

Review order: first sample the `locator_not_indexed` group against package registry and exact shard availability, without promoting nonexact copies; next inspect recurring unresolvable participant labels, deduplicating repeated raw labels privately and checking canonical identity and scope. Retain `scope_ambiguous` and `cross_canon_locator_unresolved` as unresolved by default. The reviewed batch must retain source commit, event ID, original index path/line and reason; no guessed character knowledge, event chronology, or repaired source may be written automatically.

Reason-filtered opt-in batches are available through `unresolved --canon ASCENDANT --include-items --anchor-reason locator_not_indexed --limit 20 --offset 0` and the analogous `--participant-reason unresolved`. Do not enable item output in CI. These batches provide routing locators only; human inspection against exact source is still required.

## Phase 11.6 — unindexed locator diagnosis

The `anchor-causes --canon ASCENDANT` offline command audits only `locator_not_indexed` entries and produces aggregate reasons with zero raw citations or transcript text. The verified source/package/message lookup is reproduced exactly, with distinct diagnostics for absent package, absent shard path, path/package mismatch, unverified source, missing indexed message and unexpected lookup inconsistencies. These classifications are **diagnostic**, not conclusions that the original historical references are valid. The CI report should guide a subsequent bounded private source review; no repair, source registration or evidence upgrade happens automatically.

## Phase 11.7 — measured unindexed-anchor causes

CI run 45043055435 at commit `8774f1022abd451b1b55f17bd93bd59589840f7d` passed all three workflow jobs. Its read-only anchor diagnosis reconciled all **322** `locator_not_indexed` entries: **202 `message_not_indexed`**, where a hash-verified, package-matching shard path exists but the specified message number is absent from the indexed records; and **120 `package_not_indexed`**, where no indexed source has the cited package ID. No cases were classified as source-path mismatch, package/path mismatch, unverified source or unexpected lookup inconsistency. These are counts of referenced anchors, not distinct packages or message IDs.

### Repair hypothesis and review sequence (not approved canon changes)

1. Deduplicate the **202 message-not-indexed references** by package/path/message in a private operator report. Compare each against the package manifest's declared message range and the selected shard's actual indexed span. A stale citation number, non-exact/absent message, or numbering conversion may explain the mismatch; do not invent missing dialogue or silently renumber an authoritative transcript.
2. Deduplicate the **120 package-not-indexed references** by cited package ID. Compare against the selected canon's `transcripts/packages.yaml` and immutable manifests. Distinguish wrong canon, nonexistent IDs, legacy renamed identifiers, unregistered material and unavailable exact evidence. Do not register a synthetic package or import an unverified transcript to make a reference resolve.
3. For each sampled reference, record source commit, event ID, index path/line, endpoint, cited package/path/number, verified source status, and disposition `verified_fix_candidate` / `ambiguous` / `unavailable` / `not_an_error`. Treat a candidate as proposed until reviewed against authoritative exact source.
4. Keep all proposed corrections in private development review storage; canon, registered transcript evidence and timeline ordering are unchanged. Any eventual write must follow the separate canonical maintenance procedure and approval.

The next implementation should provide aggregate counts of **distinct** missing message keys and missing package IDs, plus bounded private locator-only review batches. Never print raw transcript text or newly guessed story facts in CI.

## Phase 11.8 — distinct missing reference keys

The owner-local `anchor-dedup --canon ASCENDANT` command groups the already diagnosed missing package references by package ID, and missing message references by the full (package ID, shard path, message number) tuple. It prints only total references, distinct key counts, duplicate reference counts and the largest group size; never package IDs, message numbers, shard paths or transcript excerpts. CI runs both ASCENDANT and ROOT. This is read-only index analysis, not a claim that duplicate citations represent duplicate historical events or that any missing material should be invented. The 202 and 120 baseline counts remain historical until a new pinned run measures them again.

## Phase 11.9 — deduplicated baseline and private review

Full-corpus CI 45044407762 at `3a7b58befd588b4c4d4eee6d52d0ae4cc83dd5f6`: **120 missing-package references correspond to 10 distinct package IDs** (110 repeats; largest group 48), while **202 missing-message references correspond to 122 distinct (package, shard path, message) keys** (80 repeats; largest group 10). ROOT reports zero in both categories. These are indexed reference counts, not established missing narrative content.

Private operator review may use `staging_cli ... anchor-review --kind package --include-identifiers --limit 10 --offset 0`, or `--kind message`. This explicitly prints private cited IDs and index source locators, with up to five reference locations per key. It is forbidden in shared CI logs, and does not write a registry, transcript or canon file. Each reference is diagnostic until checked against the authoritative registered manifests, original index source and appropriate canon scope. Begin with the largest missing-package group; no automatic import or aliasing.
