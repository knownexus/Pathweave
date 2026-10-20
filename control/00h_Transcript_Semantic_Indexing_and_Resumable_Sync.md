# Pathweave — Transcript Semantic Indexing and Resumable Sync

**Status:** mandatory maintenance companion to `control/00b_Project_Instructions_and_Session_Rules.md` for transcript semantic indexing and `[[sync]]`. This file refines the execution of `00b` §12 so routine synchronization remains bounded and resumable. Where the older §12 step requiring every `semantic_index: pending` package to be indexed during one sync conflicts with this file, **this file controls that maintenance step**. It does not change story canon or canon authority tiers.

## 1. Separation of responsibilities

Pathweave transcript maintenance is deliberately split into three jobs:

- `/transcript` preserves exact visible evidence as one immutable `CAP-*` file under `00g`.
- `/index-transcripts` understands already-packaged transcript evidence: callback indexing, GAP resolution where proven, and discovery of canon-significant PENDING deltas.
- `[[sync]]` promotes already-known safe PENDING canon deltas into their authoritative long-term files.

Transcript capture must stay cheap. Semantic indexing must not be on the critical path of capture. A backlog of semantic indexing must not by itself prevent a canon sync from completing the safe work it currently knows about.

## 2. `/index-transcripts`

`/index-transcripts` is an OOC maintenance command. It may be run from a separate Pathweave chat. It never advances the story and never promotes discovered facts directly into long-term canon authority.

On invocation:

1. Read live `main:control/00_README_INDEX.md` first, resolve and pin current `main`, read `control/branch_registry.yaml`, this file, and the selected canon's `transcripts/packages.yaml`.
2. Resolve the selected canon from the registry (`primary` unless Phill explicitly selected another registered canon).
3. Select the **oldest** entries whose `semantic_index` is `pending`, in package order.
4. Process a bounded batch: **at most 5 packages per invocation by default**. If fewer than five remain, process all remaining. Phill may explicitly request a smaller batch. Do not silently enlarge the batch to clear the backlog.
5. Read only each selected package's manifest and the minimum shard(s) required. Never scan unrelated historical transcripts or already-indexed packages merely to gain confidence.
6. For each package:
   - add or extend the appropriate callback-index chunk using stable `TX-*` IDs and source locators;
   - resolve a GAP only when the exact package evidence actually fills it, recording `resolved_by`;
   - record newly discovered canon-significant facts as PENDING ledger deltas with precise source provenance and affected-target hints;
   - do **not** promote those facts into stat sheets, Character Bible, Relationship Map, timeline, mechanics, mirrors or other long-term authority;
   - set that package's `semantic_index` to `done` only after its indexing outputs and any required ledger/GAP changes are verified.
7. Land the batch as one coherent maintenance transaction on `main` under `00b` §10. Use one pinned write base and expected-head semantics; reconcile rather than blind-retry if `main` moved.
8. Reread `packages.yaml` and every changed callback/GAP/ledger target from the resulting commit before reporting success.
9. Report packages completed and the number still pending. A partially completed batch is not represented as complete; already verified earlier packages remain done and the next invocation resumes from the oldest remaining pending package.

### Idempotence and resumability

- `semantic_index: done` is the durable completion marker for a package. Never redo a done package during normal indexing unless Phill explicitly requests an audit/repair.
- If an invocation fails before its coherent transaction lands, no selected package is considered completed by that attempt.
- If only some work was durably committed by an older/legacy attempt, re-ground from live `main` and continue from the durable markers; do not restart the entire backlog.
- Source-incomplete or uncertain material remains explicitly PENDING/uncertain. Do not manufacture a clean result.

## 3. Revised `[[sync]]` behavior

`[[sync]]` remains the command that merges safe known PENDING canon changes into long-term authority, but it **does not drain the transcript semantic-index backlog as a prerequisite**.

For `[[sync]]`:

1. Checkpoint unsaved live changes first, including the normal immutable transcript capture where required.
2. Re-ground from current `main` and load the known PENDING/PARTIAL ledger work and affected authority targets.
3. Do **not** iterate every `semantic_index: pending` package. Outstanding transcript packages mean that additional undiscovered deltas may exist; they do not invalidate or block promotion of already-known, adequately sourced safe deltas.
4. If a particular pending package is directly required to verify a canon delta being promoted, `[[sync]]` may index **that specific package only** using the rules above. It must not turn this exception into a general backlog drain.
5. Promote safe known deltas higher-authority-first, then mirrors, with source-scoped verification exactly as required by `00b`.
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
