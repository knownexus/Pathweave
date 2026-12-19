# Pathweave — Transcript Semantic Indexing and Resumable Sync

**Status:** mandatory maintenance companion to `control/00b_Project_Instructions_and_Session_Rules.md` for transcript semantic indexing and `[[sync]]`. This file refines the execution of `00b` §12 so routine synchronization remains bounded and resumable. Where the older §12 step requiring every `semantic_index: pending` package to be indexed during one sync conflicts with this file, **this file controls that maintenance step**. It does not change story canon or canon authority tiers.

## 1. Separation of responsibilities

Pathweave transcript maintenance is deliberately split into three jobs:

- `/transcript` preserves exact visible evidence as one immutable `CAP-*` file under `00g`.
- `/index-transcripts` understands already-packaged transcript evidence: callback indexing, GAP resolution where proven, and discovery of canon-significant PENDING deltas.
- `[[sync]]` promotes already-known safe PENDING canon deltas into their authoritative long-term files.

Transcript capture must stay cheap. Semantic indexing must not be on the critical path of capture. A backlog of semantic indexing must not by itself prevent a canon sync from completing the safe work it currently knows about.

## 2. `/index-transcripts`

`/index-transcripts` is an OOC **execution command**, not a planning, preview or batch-preparation command. It may be run from a separate Pathweave chat. It never advances the story and never promotes discovered facts directly into long-term canon authority.

### Hard completion contract

Once invoked, the command must continue through the selected batch's evidence read, derived changes, coherent GitHub write, and post-write verification in the **same invocation**. Merely selecting packages, reading manifests, counting messages, describing the proposed batch, or saying that the next step is to inspect shards is **not a valid stopping point**.

There are only two valid terminal outcomes:

1. **SUCCESS** — at least one selected pending package (or the next message range of a large one) was actually indexed, its required outputs were committed, the package was marked `semantic_index: done` (or its `indexed_through` advanced), and all changed targets were reread and verified from the resulting commit; or
2. **FAILURE** — a concrete blocker prevented a coherent verified transaction. Report that blocker and leave every package not durably verified as `pending`.

Do not return a preparation-only status. Do not ask Phill to issue a second command merely to continue work that this invocation was required to perform.

### Execution procedure

On invocation:

1. Read live `main:control/00_README_INDEX.md` first, resolve and pin current `main`, read `control/branch_registry.yaml`, this file, and the selected canon's `transcripts/packages.yaml`.
2. Resolve the selected canon from the registry (`primary` unless Phill explicitly selected another registered canon).
3. Select the **oldest** entries whose `semantic_index` is `pending`, in package order.
4. Process a batch bounded **by size**: the oldest pending packages until about **40 KB of shard text** has been read, always at least one package. A package larger than ~40 KB is indexed one shard or message range per run: add `indexed_through: <last indexed message>` under its `packages.yaml` entry and keep it `pending` until its final message is indexed, then replace the line with `semantic_index: done`. Phill may request a smaller batch. Do not enlarge the batch to clear the backlog: a run that commits one small slice is a success, a run that tries everything and commits nothing is not.
5. Immediately read each selected package's manifest and the minimum shard(s) required to understand its full semantic content. A manifest/message-count read is routing only and never satisfies indexing by itself. Never scan unrelated historical transcripts or already-indexed packages merely to gain confidence.
6. Complete the semantic work for the selected batch in this invocation. For each package:
   - add or extend the appropriate callback-index chunk using stable `TX-*` IDs and source locators;
   - add an entry to the repo-root `reference/FIGHT_INDEX.md` for every on-page fight in the package (duel, spar, battle, monster, trial, consenting combat test, ambush), with the next free `FIGHT-*` ID and exact start/end locators, per that file's header, and re-point any existing entry that cites the package's source spool by file and line to the new package (same ID). Edit only the index; CI rebuilds the browsing list `reference/FIGHT_LIST.md`. Phill never maintains either by hand;
   - likewise add an entry to the repo-root `reference/EXPERIMENT_INDEX.md` for every on-page experiment, ability or item test, demonstration, research thread, simulation, structured assessment and proposed experiment in the package (combat against an opponent stays in the fight index and is cross-linked under `Related:`), with the next free `EXP-*` ID and exact start/end locators per that file's header. Edit only the index; CI rebuilds `reference/EXPERIMENT_LIST.md`;
   - resolve a GAP only when the exact package evidence actually fills it, recording `resolved_by`;
   - record newly discovered canon-significant facts as PENDING ledger deltas with precise source provenance and affected-target hints;
   - do **not** promote those facts into stat sheets, Character Bible, Relationship Map, timeline, mechanics, mirrors or other long-term authority;
   - prepare that package's `semantic_index: done` transition only after all required derived outputs for that package are prepared.
7. Land the selected batch as one coherent maintenance transaction on `main` under `00b` §10. The transaction must include `packages.yaml` plus every callback/GAP/ledger/fight-index/experiment-index target changed by the batch. Use one pinned write base and expected-head semantics; reconcile rather than blind-retry if `main` moved.
8. Reread `packages.yaml` and every changed callback/GAP/ledger target from the resulting commit. Confirm each completed selected package is actually `semantic_index: done` and its required derived output is present.
9. Only after step 8 may the command report SUCCESS. Report packages completed and the number still pending, briefly.
10. If any blocker prevents steps 5–8 from completing, report FAILURE with the concrete blocker. Do not call manifest inspection, batch selection, analysis, preparation, or an uncommitted change set successful indexing.

### Output discipline

The command should spend its execution budget on the work rather than narrating preparation. Before the transaction completes, avoid package tables, message-count summaries, progress essays, or statements such as “batch preparation completed.” Routine selection/routing details are internal maintenance steps. The normal user-visible response should be a short final SUCCESS receipt or a short FAILURE receipt naming the blocker.

### Idempotence and resumability

- `semantic_index: done` is the durable completion marker for a package. Never redo a done package during normal indexing unless Phill explicitly requests an audit/repair.
- If an invocation fails before its coherent transaction lands, no selected package is considered completed by that attempt.
- If only some work was durably committed by an older/legacy attempt, re-ground from live `main` and continue from the durable markers; do not restart the entire backlog.
- Source-incomplete or uncertain material remains explicitly PENDING/uncertain. Do not manufacture a clean result.
- A package containing no new canon-significant facts can still be successfully indexed: write/verify its callback-index coverage as appropriate and mark it `done`; absence of a ledger delta is not a blocker.

## 3. Revised `[[sync]]` behavior

`[[sync]]` remains the command that merges safe known PENDING canon changes into long-term authority, but it **does not drain the transcript semantic-index backlog as a prerequisite**.

For `[[sync]]`:

1. Checkpoint unsaved live changes first, including the normal immutable transcript capture where required.
2. Re-ground from current `main` and load the known PENDING/PARTIAL ledger work and affected authority targets.
2a. `python3 control/tools/sync_status.py` (read-only) lists that work oldest first: checkpoints with facts still to merge, **relabel candidates** (PENDING checkpoints whose own status says every fact is already MERGED: label them MERGED in this sync's commit, `00b` §12 step 9, with no canon edit), PARTIAL sync records, packages after the saved endpoint and packages awaiting `/index-transcripts`. The plugin's `get_sync_status` returns the same for a hosted session.
3. Do **not** iterate every `semantic_index: pending` package. Outstanding transcript packages mean that additional undiscovered deltas may exist; they do not invalidate or block promotion of already-known, adequately sourced safe deltas.
4. If a particular pending package is directly required to verify a canon delta being promoted, `[[sync]]` may index **that specific package only** using the rules above. It must not turn this exception into a general backlog drain.
5. Promote safe known deltas higher-authority-first, then mirrors, with source-scoped verification exactly as required by `00b`. An entry is MERGED under `00b` §12 step 9: the new fact written in its canonical place in each named target and contradicting current-state lines found by search superseded. Never reread or rewrite a whole giant authority file to prove there is no stale text left anywhere. A delta that starts, changes or finishes one of Phill's crafting or writing projects also updates `<canon>/reference/phill/Phill_Crafting_Projects.md` in the same commit, after the authority files.
5a. Work whole entries, oldest first, as many as fit one run, landed as the sync's single commit. Unfinished entries stay PENDING untouched and are named in the report, so the next `[[sync]]` resumes from them.
6. Treat each ledger delta/target set as resumable work. A target already safely promoted and reread does not need to be rewritten merely because another unrelated item remains pending.
7. Keep unsupported, source-incomplete, failed or genuinely unresolved items PENDING/PARTIAL without preventing unrelated safe items from completing.
8. `[[sync]]` may report **COMPLETE FOR KNOWN SAFE CANON** while transcript semantic indexing remains queued, provided all currently known safe PENDING canon deltas intended for that sync were promoted and verified. The report must separately state the remaining transcript-index backlog and unresolved provenance/PENDING items; it must not imply that unindexed packages were semantically reviewed.

A later `/index-transcripts` run may discover new canon-significant deltas. Those become new PENDING work for a later `[[sync]]`; this does not retroactively invalidate an earlier sync that accurately completed all safe work known at that time.

## 4. Handoff

A handoff must preserve the current endpoint and all known safe canon as before, but it does not need to clear the entire transcript semantic-index backlog. It must report the backlog count/status so a separate maintenance chat can continue `/index-transcripts` later.

## 5. Safety invariants

- Never edit immutable `CAP-*` source files or immutable TX payload shards.
- Never reconstruct missing transcript wording from canon prose, summaries or memory.
- Callback indexes are retrieval aids, not canon authority.
- A semantic-index backlog is maintenance debt, not permission to discard evidence and not a reason to block unrelated safe canon promotion.
- `/index-transcripts` is maintenance only: no roleplay, no story advancement, no direct long-term canon promotion.
