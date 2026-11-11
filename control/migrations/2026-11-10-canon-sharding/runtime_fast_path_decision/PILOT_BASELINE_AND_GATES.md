# Pathweave runtime pilot — 30-question connected lookup baseline and deployment gates

**Observed 2026-11-11.** **Result: NO-GO for changing the live RP retrieval/runtime route on this evidence.** This is an actual connected-tool baseline for 30 *author-composed* test questions, **not** an A/B trial of 30 naturally occurring roleplay turns or a billing study.

Authority: `knownexus/Pathweave` `main` at pinned commit `15ee59d84228d381ba65e796758bf12a8d0b0df3`; registry `primary: ASCENDANT`. Pilot engineering only: `work/canon-sharding-2026-11-10`. No canon changes, transcript writes, scene advancement or plugin modification were performed.

## What was actually run

1. Confirmed live GitHub `main` SHA and active registry, read existing `control/00d_Runtime_Fast_Path.md` and `00b`.
2. Read exact 30-question / 20-positive + 10-no-adjudicated-source fixture from the existing Phase 4i engineering benchmark, *not* from recent user RP traffic. Questions were supplied to the connected `Pathweave.continuity_lookup` tool with `canon: ASCENDANT` and one pinned commit SHA, **without giving it the gold source labels**.
3. Recorded 30 individual tool-call wall intervals, exact UTF-8 lengths of each returned JSON tool result, its `EVIDENCE_FOUND`/`UNRESOLVED` status, evidence count, and for the first 20 queries whether the previously adjudicated **source document path** appeared anywhere in the returned evidence. The user question/source prose and private response bodies were **not** stored in this pilot receipt; only case IDs and metrics.
4. Independently called `Pathweave.get_scene_context` and a focused latest-saved-endpoint `continuity_lookup` with the same SHA, then compared their structural scene fields with direct GitHub reads of `00_CURRENT_STATE.md`. **A material stale-scene summary issue was found.**
5. Retained the earlier **eight** connected GitHub direct-range vs full-file calls as a separate *source-payload-only* comparison. That comparison is **not the B arm of a controlled model A/B**, because ranges were prelocated and did not include discovery, safety or model answer costs.

Raw metadata-only receipts: [CONNECTED_LOOKUP_REPLAY_30_2026-11-11.json](CONNECTED_LOOKUP_REPLAY_30_2026-11-11.json). Previous direct-read payload receipt: [MEASUREMENT_2026-11-11.json](MEASUREMENT_2026-11-11.json).

## Connected tool baseline — not total response latency

| Measure | Observed |
|---|---:|
| Continuity lookup questions | **30** |
| Total measured lookup-call wall time | **71.434 s** |
| Mean lookup-call time | **2.381 s** |
| Median | **1.782 s** |
| p95 (nearest-rank) | **4.674 s** |
| Slowest call | **14.670 s** |
| Combined JSON result payload (UTF-8) | **607,791 B** |
| Mean JSON payload per query | **20,260 B** |
| Positive cases where at least one evidence item has the gold **document path** | **12 of 20** |
| No-adjudicated-source cases returning `EVIDENCE_FOUND` | **8 of 10** |
| No-adjudicated-source cases returning `UNRESOLVED` | **2 of 10** |

**Interpretation:**
- **12/20 is not source-relevance accuracy.** It is a weak *document path appeared somewhere* test, not a ranking or selected section match. A matching file may still have the wrong character, heading or passage. The remaining eight should trigger targeted source fallback and explicit relevance review.
- `EVIDENCE_FOUND` only means some source text was retrieved. It is **not** authorization for a factual answer, proof of character knowledge or a privacy leak. The ten negative labels mean **no adjudicated source in this bounded corpus**, not universal absence from canon.
- Payload bytes describe the JSON content returned to the tool caller, **not verified model prompt tokens, model cache misses, billable tokens, GitHub internal tool calls, or end-to-end answer latency**. Aggregated call-wall times are not an independent repeatable timing distribution.
- The input queries and labels were authored by the benchmark designer, not blindly judged or sampled from live traffic. Results cannot establish production accuracy.

## Critical continuity failure: saved endpoint scene selection

At the exact pinned `main` commit, the connected `get_scene_context` service returned `status: GROUNDED`, but its **structured `scene.location`** was the older *late night after the Court day, Phill's soul space, after the obstacle course* and its participants were the older group. Its SHA-verified `current_state.text` meanwhile **explicitly starts** with `**Saved endpoint:** TX-ASC-20261111-031 msg 0012` in **Jake Thayne's lab** with **Eve**, and also includes a newer `## Resume instruction — ALT-SYNC-20261111-110`. The old scene appears in an explicitly labeled `## Earlier checkpoint endpoint — ALT-CP-20261102-034 (superseded for resumption)` section in that same document.

This proves the structured **scene summary and latest state text are inconsistent**, not that the Git blob was corrupted. A plausible failure mechanism is parsing the earlier checkpoint's `When/where` heading instead of respecting the current `Saved endpoint` and latest `Resume instruction`; the exact implementation defect remains to be inspected.

A separate connected `continuity_lookup` question asking the exact latest saved endpoint returned `UNRESOLVED` with source text available, apparently routing it through historical callback requirements rather than reading the explicit current-state endpoint. **Do not use that `scene.location` summary to resume persistent RP.** Ground from latest live `00_CURRENT_STATE.md` and current PENDING/00b, explicitly rejecting earlier superseded checkpoints.

This is a **quality blocker for the current scene-context tool** regardless of any performance savings. The plugin must be corrected and regression-tested against at least two successive checkpoint/resume sections before considering it a reliable scene summary.

## What the earlier direct GitHub payload test shows — a separate lower bound

Eight *prelocated* line-range reads gave **9,318 B**, versus **729,918 B** to read the seven full distinct files once (**98.72% fewer source bytes**), with 5.366 s vs 5.317 s combined tool-call durations in one sequence. This says that direct ranges can be much lighter once a correct location is known. It does **not** show an incremental latency improvement over today's live `00d` (which already prescribes targeted reads), and the 607,791-byte lookup JSON packets are **not directly comparable** with raw source-only bytes.

## Minimum actionable fixes and fair test

1. **First, fix the stale scene-summary selection:** latest save-state endpoint must outrank earlier superseded checkpoint subheadings, and status `GROUNDED` must not mask an internally inconsistent scene summary. Test against full current state and synthetic consecutive endpoints. No live RP resumption from a stale summary.
2. **Second, route focused, source-available questions correctly.** A latest saved endpoint question should get the exact current-state range, not require a historical callback package. Mira baking questions must route to the dedicated `REF-ASC-MIRA-BAKING-001` source, not Phill's baking history.
3. **Third, avoid over-large retrieval packets.** The output may be trimmed to the exact relevant section, source identity, source conditions and active authority/PENDING guards, while keeping private knowledge and original evidence checks. Do not infer that all bytes can be dropped.
4. **Then run a fair paired pilot:** 30–50 naturally occurring, consent-safe lookups, same pinned main SHA and identical mandatory startup/security rules. Arm A = *actual* current runtime; Arm B = documented `00d` disciplined selection/reuse. Alternate run order or randomize for cold/warm effects. Count **all** index, HEAD, GitHub, fallback and validation calls, actual model input/output tokens when available, grounding time, complete response time and blinded source/knowledge correctness. **Do not pre-supply gold locations to B.**
5. **Acceptance rule:** zero saved-endpoint regressions, zero high-risk hidden-knowledge errors, correct PENDING/retcon/speaker handling, clear improvement in measured token consumption or retrieval calls **without worse median/p95 end-to-end latency**. If A is already following `00d` and B is not materially better, stop optimisation.

### Operational decision

**NO deployment/canon reorganisation now.** Use the already-authoritative fast path manually for Pathweave RP, with exact live GitHub startup and saved endpoint checks, while leaving the Phase 4a–4m preview code dormant. Independent blind quality evaluation and real 30–50 natural-turn paired A/B remain pending; this receipt should not be described as either.

The 26 nonappend and 116 mixed-ownership semantic review groups remain deferred prerequisites **only for physical sharding**, not an invitation to continue building a new retrieval framework.
