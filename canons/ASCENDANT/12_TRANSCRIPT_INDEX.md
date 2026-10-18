# ASCENDANT Transcript Index

**Purpose:** human-readable chronology for ASCENDANT transcript/source evidence. Machine routing and source identity live in `transcripts/packages.yaml`; each imported source has a stable `TX-*` package ID and its own `manifest.yaml`.

**Legacy naming note:** this canon was named `ALT` before 2026-10-10. Historical checkpoint/sync/coverage IDs beginning `ALT-...` remain unchanged for audit continuity.

## Common ancestry

ASCENDANT forked from ROOT at `CP-20261002-004 / SYNC-20261002-003`. Applicable pre-fork evidence remains physically owned by ROOT and should be resolved through ROOT transcript packages rather than duplicated into ASCENDANT.

High-value common-ancestry package:

| Package | Source | Status |
|---|---|---|
| `TX-ROOT-20261010-001` | recovered Mira canon source | exact normalized evidence; five immutable parts |

## Imported ASCENDANT packages

| Order | Package ID | Date | Source | Coverage / note |
|---:|---|---|---|---|
| 001 | `TX-ASC-20261007-001` | 2026-10-07 | Alt1b recovery / bridge | turns 4–94; includes CP005 tail, unique bridge, CP006 recovery |
| 002 | `TX-ASC-20261007-002` | 2026-10-07 | later ASCENDANT continuation | turns 0–46 |
| 003 | `TX-ASC-20261010-001` | 2026-10-10 | Control Experiment Setup | turns 0000–1184; three ordered parts; CP009→CP011 exact source |
| 004 | `TX-ASC-20261011-001` | 2026-10-11 | Villy Meets Minaga | 1,180 retained message blocks |
| 005 | `TX-ASC-20261012-001` | 2026-10-12 | Comedic Dialogue Scene | 1,430 retained message blocks |
| 006 | `TX-ASC-20261012-002` | 2026-10-12 | Comedic Dialogue Scene continuation | 232 retained entries; eight ordered parts |
| 007 | `TX-ASC-20261015-001` | 2026-10-15 | Nevermore Floors 27–32 / Scout continuity session | 1,850 retained messages; 13 preserved editorial sources → 22 retrieval shards; repairs Floor 27–31 gap and continues through Floor-32 frictionless-spar / elf-ball sync |
| 008 | `TX-ASC-20261016-001` | 2026-10-16 | Cuddles, Authority, and Umbra second date | 935 retained messages; 14 context-coherent retrieval shards; exact CP016→CP017 source |
| 009 | `TX-ASC-20261018-002` | 2026-10-18 | Refresh_complete_2026-10-18T01-23-15-346Z | 549 retained visible messages after conservative removal of 263 immediately repeated byte-identical capture rows; seven shards; exact source for the overnight/morning, Saelis history, cognition/Novi work, and the active facility exercise; resolves `ALT-COVERAGE-REPAIR-20261017-009` as a source-availability gap |
| 010 | `TX-ASC-20261015-002` | 2026-10-15 | Sealed live spool 12_LIVE_RAW_TRANSCRIPT_PART4.md | 119 retained messages; semantic indexing complete in callback chunk 032; embedded GAP receipts remain provenance only |
| 011 | `TX-ASC-20261016-002` | 2026-10-16 | Sealed live spool 12_LIVE_RAW_TRANSCRIPT_PART5.md | 25 retained messages; semantic indexing complete in callback chunk 032 with focused routing through chunk 029 |
| 012 | `TX-ASC-20261017-001` | 2026-10-17 | Sealed live spool 12_LIVE_RAW_TRANSCRIPT_PART6.md | 96 retained messages; semantic indexing complete in callback chunk 032 with focused routing through chunk 030 |
| 013 | `TX-ASC-20261018-003` | 2026-10-18 | Sealed live spool 12_LIVE_RAW_TRANSCRIPT_PART7.md | 53 retained messages; semantic indexing complete in callback chunk 033; leading GAP receipt remains provenance only |
| 014 | `TX-ASC-20261018-004` | 2026-10-18 | Sealed live spool 12_LIVE_RAW_TRANSCRIPT_PART8.md | 41 retained messages; semantic indexing complete in callback chunk 033 |

Resolve each package through `transcripts/packages.yaml`, then read that package's `manifest.yaml`. The package manifest is the source-of-truth for normalized payload filenames, original/source paths, ordering, byte sizes and integrity metadata.

## Live spool chain

The immutable package layer does not replace the append-only live spool chain. ROOT and ASCENDANT remain separate transcript/canon lineages; applicable pre-fork ROOT evidence stays routed to ROOT.

1. `transcript_archive/12_LIVE_RAW_TRANSCRIPT_THROUGH_CP006.md` — historical legacy-ALT spool/receipts through CP006.
2. `12_LIVE_RAW_TRANSCRIPT.md` — historical ASCENDANT live-chat segment plus receipts.
3. `12_LIVE_RAW_TRANSCRIPT_PART2.md` — preserved historical segment with legacy headers/GAP markers.
4. `12_LIVE_RAW_TRANSCRIPT_PART3.md` — preserved prior active spool.
5. `12_LIVE_RAW_TRANSCRIPT_PART4.md` — preserved prior active spool; includes CP016 historical GAP receipts and later exact tail with a compacted-span GAP. Its former CP015→CP016 source gap is repaired by immutable package `TX-ASC-20261015-001`.
6. `12_LIVE_RAW_TRANSCRIPT_PART5.md` — preserved prior active spool, rotated on 2026-10-16; contains the exact retained simulated-Jake disclosure / Umbra support tail and ends with a `/transcript` request. Its initial Part-4→Part-5 GAP remains provenance.
7. `12_LIVE_RAW_TRANSCRIPT_PART6.md` — preserved prior active spool. It begins after an explicit post-`/transcript` GAP and contains several dated exact-tail captures, including the 2026-10-17 forest-infiltration receipt and the later dagger-lookup/`/transcript` tail. It also records the OOC transcript-integration request and preceding visible maintenance exchange verbatim. The historical forest-infiltration and arena-fight/tea GAP receipts remain provenance, but their formerly unavailable literal span is now source-repaired by `TX-ASC-20261018-002`.
8. `12_LIVE_RAW_TRANSCRIPT_PART7.md` — preserved prior active spool, rotated on 2026-10-18 and now sealed as `TX-ASC-20261018-003`. It begins with an explicit GAP for startup/resume text available only through compacted summary, then preserves the exact recoverable Nevermore family-gathering / Aeon-introduction tail beginning with `Yes sweetheart *i smile*`, through the `/transcript` request and visible capture-progress messages.
9. `12_LIVE_RAW_TRANSCRIPT_PART8.md` — preserved prior active spool, rotated on 2026-10-18 and now sealed as `TX-ASC-20261018-004`. It begins with the prior visible transcript-completion receipt and preserves the exact subsequent Nevermore family baking / sourdough conversation through the next `/transcript` request and first visible capture-progress message. No checkpoint, canon sync or story advancement is implied by that transcript-only rotation.
10. `12_LIVE_RAW_TRANSCRIPT_PART9.md` — **current active spool**, routed as `TX-ASC-LIVE-001` by `control/branch_registry.yaml`, rotated on 2026-10-18 during `/transcript` capture. It begins with an explicit GAP receipt for the compacted continuation unavailable to the current chat, then preserves the exact recoverable Court-academy undercover-recruit discussion beginning with `Umbra and I are going to get false identities...`, through the current `/transcript` request and visible capture-progress messages. No checkpoint, canon sync or story advancement is implied by this transcript-only rotation.

For semantic retrieval, use callback chunks `029_ASCENDANT_Live_Spool_Part5_Trauma_and_Umbra.md`, `030_ASCENDANT_Live_Spool_Part6_Current_Tail.md`, `031_ASCENDANT_20261018_Umbra_Overnight_Cognition_Facility.md`, `032_ASCENDANT_Sealed_Live_Spools_Parts4_to6.md`, and `033_ASCENDANT_Sealed_Live_Spools_Parts7_to8.md`. Package `TX-ASC-20261018-002` remains the exact source for the source-repaired 2026-10-17/18 span. Packages 010–014 are semantically indexed; Part 9 remains raw live-spool evidence pending any later sealed-package registration/indexing. Reopen the cited raw passage/package shard before relying on a callback.

Append only to the registry-designated active spool. Imported `TX-*` packages are immutable evidence.

## Structured gaps

| Gap ID | Status | Meaning |
|---|---|---|
| `GAP-ASC-20261007-001` | unresolved | `ALT-COVERAGE-REPAIR-20261007-001`: CP007→CP008 source-boundary overlap/adjacency ambiguity |
| `GAP-ASC-20261007-002` | unresolved | `ALT-COVERAGE-REPAIR-20261007-002`: CP008→CP009 compacted literal span |
| `GAP-ASC-20261007-003` | unresolved | incomplete early legacy-ALT CP001/CP002 and unrecovered CP004/CP005 literal coverage |
| `GAP-ASC-20261015-001` | **resolved by `TX-ASC-20261015-001`** | formerly missing CP015→CP016 / Floor 27–31 literal text; exact normalized source now available |
| `GAP-ASC-20261016-001` | **resolved by `TX-ASC-20261016-001`** | formerly missing CP016→CP017 compacted live-chat intervals; exact source now available |
| `GAP-ASC-20261018-001` | unresolved | `ALT-COVERAGE-REPAIR-20261018-011`: compacted continuation between the final captured Part-8 boundary and the first exact Part-9 message; Part 9 preserves the explicit source receipt |
| `GAP-ASC-20261018-002` | unresolved | `ALT-COVERAGE-REPAIR-20261018-012`: compacted continuation between the Part-6 `/transcript` boundary and first exact Part-7 message; Part 7 / `TX-ASC-20261018-003` preserves the explicit source receipt |
| `ALT-COVERAGE-REPAIR-20261017-009` | **source-resolved by `TX-ASC-20261018-002`** | formerly unavailable second-date/mindscape-training literal span; exact-normalized source is now available; historical GAP receipts remain audit provenance |

Gap records live under `transcripts/gaps/`. A gap record is provenance only and never substitute story text. Resolved records remain in place as audit history.

Former CP009→CP010 and CP010→CP011 GAP markers are repaired by `TX-ASC-20261010-001`; do not continue describing those spans as unknown. The former CP015→CP016 / Floor 27–31 gap is repaired by `TX-ASC-20261015-001`; historical receipts describing it as unavailable are superseded for source retrieval.

The former CP016→CP017 compacted intervals tracked by `ALT-COVERAGE-REPAIR-20261016-008` are repaired by `TX-ASC-20261016-001` / `GAP-ASC-20261016-001`. The later `ALT-COVERAGE-REPAIR-20261017-009` source-availability gap is repaired by exact-normalized package `TX-ASC-20261018-002`. Historical Parts 4–6 GAP receipts remain provenance evidence, but exact retrieval for those repaired spans now routes through their immutable packages.

`GAP-ASC-20261018-001` and `GAP-ASC-20261018-002` remain unresolved. They may be repaired only by exact sources/exports covering their respective missing spans; checkpoint summaries, canon prose and generated memory must not be used to reconstruct literal dialogue.

## Compatibility layer

Legacy archive paths remain in place so older receipts and derived callback-index chunks do not break while indexing is migrated to stable package IDs. New work should cite the package ID first and use the manifest for physical file paths.

Examples retained for compatibility:

- `transcript_archive/source_imports/2026-10-12/Comedic_Dialogue_Scene_Clean_Transcript.md`
- `transcript_archive/source_imports/2026-10-12/README_COMEDIC_DIALOGUE_SCENE_TRANSCRIPT_SOURCE.md`
- `transcript_archive/source_imports/2026-10-12/Comedic_Dialogue_Scene_2026-10-12T21-13-52-429Z_deduplicated_PART1.md` through `...PART8.md`

The canonical package routes for those sources are `TX-ASC-20261012-001` and `TX-ASC-20261012-002`.

## Evidence invariant

When exact source is available, retain exact visible user/assistant message bodies and source order. Deduplicate only source-proven duplicate capture rows or byte/message-ID-identical overlap. Never reconstruct missing literal text from checkpoint summaries, chapters, canon prose, generated memory or plausibility.

Transcript/source evidence is archival evidence, not a new canon authority tier.
