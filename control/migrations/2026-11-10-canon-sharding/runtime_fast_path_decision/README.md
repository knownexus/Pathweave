# Pathweave optimisation — performance decision and minimal runtime pilot

**Decision date:** 2026-11-11. **Isolated branch:** `work/canon-sharding-2026-11-10`. **Live story authority:** GitHub `main`; `control/branch_registry.yaml` primary `ASCENDANT`. **Status:** recommendation and measurement only; no active runtime code or canon migration.

## Executive decision

**GO: use the already-authoritative `control/00d_Runtime_Fast_Path.md` consistently** — one pinned GitHub SHA, mandatory startup, minimum *relevant* source text after startup, session-local reuse, exact line-range retrieval for known headings, and callback manifest/shard routing for older events. **NO-GO: physical numbered-canon sharding, a new always-on lexical/semantic retrieval service, or activating the work-branch index/cache/approval prototypes.** Those add failure modes and engineering overhead without a demonstrated end-to-end improvement.

This is a deliberate **stop point** for Phases 4a–4m. Their correctness experiments are useful reference tools, but deeper automatic semantic adjudication is **not the next thing to build**. The next experiment must test actual Pathweave roleplay effort and latency, not invent another subsystem.

### Critical distinction

The full-file strategy below is an **inefficient comparison condition**, **not proof that normal Pathweave currently loads these full files each time**. Live `00d` already requires targeted reads and one-pass reuse. This experiment confirms the likely source-payload benefit of following it; it does not show that installing a new system beats today's actual runtime.

## Connected-GitHub measurement

Machine-readable, immutable-source-based call receipts: [MEASUREMENT_2026-11-11.json](MEASUREMENT_2026-11-11.json).

All reads used authoritative `main` commit `15ee59d84228d381ba65e796758bf12a8d0b0df3`; correct primary `ASCENDANT`. Eight real connector `fetch_file` line-range requests were compared with seven real whole-file `fetch_file` requests covering the **same seven unique source files** (two mechanics queries share one file). One known incorrect subject route was replaced with the correct dedicated Mira baking reference `REF-ASC-MIRA-BAKING-001` under `canons/ASCENDANT/reference/`.

| Measure | Whole-file comparison | Targeted-range comparison |
|---|---:|---:|
| GitHub connector requests | 7 | 8 |
| Returned UTF-8 source bytes | 729,918 | 9,318 |
| Aggregate observed connector-call wall time | 5,317 ms | 5,366 ms |
| Source bytes relative to whole-file condition | 100% | **1.28%** |

**Observed content reduction: 98.72%, or about 78.3× smaller.** This comparison counts the returned **source content only**, not JSON/tool envelopes, discovery/index reads, startup calls, model prompt tokens, sampling, or cost. The timing difference (49 ms) is negligible and **not evidence of an actual latency improvement**: it was a single sequential run without order randomization or repeated cold/warm trials. The eight line ranges were already known; finding the correct range was not timed. Mandatory startup/current-state/PENDING/knowledge reads are not optional and must not be removed to improve this measurement.

The previous Phase 4g audit found a **wrong-person** lexical match: a Mira baking query was pointed at `Phill — cooking and baking history`. The corrected reference was used here, but this does **not** independently certify all eight sample excerpt's semantic relevance. Source-size wins do not compensate for wrong context or hidden-knowledge leaks. A later 30-question author-labeled BM25 test produced nonempty candidate suggestions even for all ten no-adjudicated-source-in-scope prompts. **Do not expose or rely on work-branch candidate routing for story answers.**

## Minimal runtime behavior — apply existing rules, not another new engine

These are concrete examples of the active `00d` rules, **not new canon instructions**:

1. **Startup:** resolve live `main` HEAD, registry, `00b`, `00f`, selected `00_CURRENT_STATE`, `11_LIVE_SESSION_LEDGER`, `07`, `07a` and scene-relevant authority at the **same SHA**. Do not skip startup for apparent speed or substitute a cached preview.
2. **Ordinary continuation:** use the visible scene and already grounded same-SHA material. **Do not refetch GitHub** when a fact or action is already established in the current turn or recent visible continuation. Maintain the transcript-tail monitoring obligation.
3. **Known subject, mechanic or equipment:** locate the exact heading (or a maintained small reference index) then fetch a short **same-SHA line range** in the existing authoritative numbered file; inspect its heading and surrounding scope. Follow stat-sheet priority for mechanics and PENDING ledger for exact live changes. If the range excludes crucial context, expand it; small but wrong is not acceptable.
4. **Older callback, quote, relationship or promise:** route via the selected canon's reverse-provenance/callback index and stable TX package manifest, then fetch the exact relevant evidence shard/lines. **Do not use a guessed lexical hit** when the subject/participants are ambiguous.
5. **Protected information:** enforce `07a`, the actual participant/channel knowledge boundaries and speaker/witness distinction. Never infer private knowledge from a relationship, source-model access, or the mere existence of an archive.
6. **Fallback and stop:** if a short range or index is ambiguous, broaden to adjacent source or original evidence. If authority or character knowledge cannot be established, say it is unresolved; do not invent history. After establishing sufficient reliable evidence, **stop making extra lookup calls** for the same turn.

The runtime document already contains these principles. No promotion of preview indexes, caches, semantic filters or authority shards is needed to apply them.

## A real A/B pilot before changing runtime structure

**Smallest useful next experiment:** 30–50 naturally occurring, consent-safe Pathweave lookups divided across character portrayal, mechanics, relationships, older callbacks and protected/private knowledge. Compare two *grounding strategies* using **the same live commit and mandatory startup rules**, without leaking sensitive source prose into published results.

- **A (actual current behavior):** operate exactly as the present live `00d` instructions and tool affordances already do, logging tool reads and elapsed wall time.
- **B (disciplined fast path):** explicitly reuse scene-local facts, perform at most one grounding pass per turn, and start with a short exact source range when located. Escalate only when the first range is ambiguous, stale or semantically wrong. The only difference should be read selection and stopping, **not** reduced safety checks or narrower canon authority.

For each turn record: total GitHub calls (including index/HEAD/fallback), elapsed grounding wall time, returned tool/source bytes, billed or tokenizer-estimated input tokens **if actually available**, cache cold/warm status, correct first-source identification, whether PENDING/knowledge obligations were satisfied, and whether a fallback was necessary. Reuse a pinned live SHA only within its authorized transaction and rerun its freshness gate when required.

**Pilot acceptance:** zero known continuity or knowledge regressions, median and tail latency that are **not worse**, and a material reduction in **measured actual model input tokens** or repeated retrievals (not just raw document bytes). The source-size comparison above is encouraging but cannot substitute for that result. If A and B behave similarly because `00d` is already followed, **stop**; no migration has been justified. If the only measurable saving is context size, consider tightening tool output/excerpt routing; avoid authority-file sharding.

## What stays frozen

- Do not merge the Phase 4a–4m indexing, durable private cache, lexical BM25, evidence-authority gates or multi-source dossiers into the live RP loop solely because their mock CI tests passed.
- Do not change live `main`, the PRIMARY registry, current state/ledger, numbered canon, transcript packages or runtime fast-path rules based on this document.
- Do not claim API billing or response-time savings without end-to-end measurement.
- The **26 nonappend source-change** and **116 mixed-ownership** review queues remain open only as *prerequisites to a future physical canon migration*, which is now **deferred**, not a reason to keep building new retrieval phases.

## Bottom line

**Keep the existing canon. Use targeted reads, one commit pin and session-local reuse. Benchmark real turn latency/token usage before building anything else.** If the pilot does not show an improvement beyond what `00d` already provides, finish this optimisation project and return to roleplay.


## 2026-11-11 connected-tool replay — 30 authored lookups, quality blocker found

The [30-query connected Pathweave continuity-lookup baseline](runtime_fast_path_decision/PILOT_BASELINE_AND_GATES.md) records actual connected-tool call timing and privacy-preserving payload metadata against one pinned live `main` SHA. **30 authored questions**, **71.434 s** combined lookup-call wall time, **1.782 s** median, **4.674 s** p95, **607,791 bytes** of returned JSON. The gold *document path* appeared among retrieved evidence for **12/20** author-labeled positive queries, while **8/10** bounded no-adjudicated-source prompts still returned `EVIDENCE_FOUND` (source retrieval is not answer approval).

**Critical correctness blocker:** `get_scene_context` selected a **superseded soul-space checkpoint** in its structured scene summary although the SHA-verified current state specifies **Jake Thayne's lab with Eve** as the latest endpoint. An exact latest-endpoint `continuity_lookup` returned `UNRESOLVED` despite that source being in current state. Fix scene selection and scoped source routing before interpreting larger tool packets as authoritative context. This is **not** a 30–50-turn naturally occurring A/B, not a model token/cost measurement, and not evidence for a runtime cutover.

**Decision unchanged:** follow existing `00d` one-SHA/targeted/scene-local reuse manually, leave Phases 4a–4m dormant, do not restructure authority canon. No further framework expansion until an honest natural-turn paired pilot passes the documented correctness and token/latency gates.
