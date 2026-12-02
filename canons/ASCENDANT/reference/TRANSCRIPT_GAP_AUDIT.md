# Pathweave Transcript GAP Audit

**Audit date:** 2026-10-15  
**Scope:** structured ROOT and ASCENDANT transcript GAP records currently registered in the repository.  
**Purpose:** distinguish true missing literal source from repaired, partial, superseded, or merely ambiguous coverage. This is provenance/reference only; it is not story canon.

## Status vocabulary

- **REPAIRED** — exact source now resolves the stated missing span.
- **PARTIALLY SUPPORTED** — some boundary/fact evidence exists, but the stated literal span is not fully recovered.
- **GENUINELY MISSING** — no exact source currently resolves the stated literal span.
- **SUPERSEDED** — the old gap marker/receipt remains historical, but a newer exact package/index route should be used for retrieval.
- **BOUNDARY AMBIGUITY** — source material exists around the boundary, but exact adjacency/overlap cannot be proven.

## ASCENDANT

| GAP | Classification | Current evidence | Retrieval rule |
|---|---|---|---|
| `GAP-ASC-20261007-001` | **BOUNDARY AMBIGUITY / PARTIALLY SUPPORTED** | Structured record remains `unresolved`: CP007→CP008 source-boundary overlap/adjacency ambiguity. Callback chunk 017 preserves the overlap/de-duplication warning and says not to treat duplicated/re-elaborated material as separate events. | Use available CP007/CP008 exact material for the events it literally contains, but do not invent exact adjacency or chronology across the ambiguous boundary. Exact boundary proof is required to close it. |
| `GAP-ASC-20261007-002` | **GENUINELY MISSING / PARTIALLY SUPPORTED BY RECEIPTS** | Structured record remains `unresolved`: CP008→CP009 compacted literal span before `TX-ASC-20261010-001`. Maintenance receipts preserve selected checkpoint facts, not the missing dialogue/narration. | Never promote checkpoint/safe-delta receipts to transcript prose. Close only if exact source for the compacted span is recovered. |
| `GAP-ASC-20261007-003` | **GENUINELY MISSING / INCOMPLETE LEGACY COVERAGE** | Structured record remains `unresolved`: promoted legacy ALT CP001/CP002 sources and unrecovered portions of CP004/CP005 are incomplete. | Existing promoted sources may support the portions they contain; missing literal portions remain unavailable. Exact source only can close. |
| `GAP-ASC-20261015-001` | **REPAIRED; historical receipt SUPERSEDED for retrieval** | Structured record is `resolved` by immutable exact-normalized package `TX-ASC-20261015-001`. Package repairs Floor 27–31 and continues through the Floor-32 CP016-era session. Callback chunks 021–024 route the recovered material. | Retrieve the exact package/shards. Preserve old Part-4 GAP/CP016 PARTIAL-sync receipts only as history of what was unavailable at the time. Source repair does **not** itself complete long-term canon sync. |

### ASCENDANT audit result

The October audit described one repaired and three unresolved records at that time; the structured gap directory has since grown and controls current statuses. **GAP-ASC-20261103-001**, added at ALT-SYNC-20261103-087, tracks the CAP090→CAP091 missing literal span and one non-verbatim assistant timetable message in CAP091. Repair requires an original exact conversation export; no unresolved record is fully repaired without exact source or boundary proof.

## ROOT

| GAP | Classification | Current evidence | Retrieval rule |
|---|---|---|---|
| `GAP-ROOT-20261010-001` | **GENUINELY MISSING** | Recovered Mira package does not contain the `Flirt Eve`→`FE2` transition. The structured record remains `unresolved`. | Do not substitute chapter prose, summaries, canon state, or inferred Morenaga/Aeon/Derek material for the missing literal transcript. Exact source only can close. |

## Former apparent gaps that are not current structured unresolved gaps

Some old live-spool receipts described spans as missing before immutable packages were imported. Where `12_TRANSCRIPT_INDEX.md`, `transcripts/packages.yaml`, or the callback index now routes to exact immutable source, use that exact package rather than perpetuating the older receipt as a live gap. Historical receipts remain useful for provenance but are not evidence that a gap is still unresolved.

## Audit procedure for future source recovery

When new transcript material arrives:

1. compare it against each unresolved GAP's exact stated boundaries;
2. require literal source or boundary proof, not similarity to canon summaries;
3. import verified source as a stable immutable `TX-*` package;
4. update the structured GAP record with `resolved_by`, exact repaired scope, and provenance;
5. update transcript/callback/reverse-provenance routing;
6. preserve the historical receipt;
7. reconcile recovered story facts into long-term authority separately through normal sync.

### GAP-ASC-20261202-001 — PARTIALLY SUPPORTED / GENUINELY MISSING LITERAL SPANS
`CAP-ASC-20261202-000180` ends with the user asking whether mana manipulation is harder drunk. `CAP-ASC-20261202-000181` begins with the gift discussion and contains retained user/plain assistant text; earlier compacted drinking-game turns and rich-card assistant replies within the recovered tail (risk and adventure reports, group review, bill and final bedtime response) are not verbatim archived there. This is not contiguous full coverage. Preserve available owner actions and known safe facts; repair only from an exact export. Closing owner action is source message 0061. No invented dialogue or claim that earlier gaps were resolved.
