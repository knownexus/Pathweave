# ASCENDANT Transcript Index

**Purpose:** chronological map of ASCENDANT transcript/source evidence. Read this index before treating any receipt or source file as a transcript segment.

**Legacy naming note:** this canon was named `ALT` before 2026-10-10. Historical checkpoint/sync/coverage IDs beginning `ALT-...` are preserved unchanged for audit continuity.

## Common ancestry

ASCENDANT (legacy `ALT`) forked from ROOT (legacy `MAIN`) at `CP-20261002-004 / SYNC-20261002-003`. Pre-fork visible chat belongs to ROOT's historical transcript/source chain and is common ancestry; do not duplicate post-fork ROOT chat into ASCENDANT.

The common-ancestry evidence includes the recovered **Mira — Canon** source documented at `reference/source_recovery/MIRA_CANON_INGEST_2026-10-10.md`, with its detailed source map at `canons/ROOT/transcript_archive/source_exports/MIRA_CANON_INGEST_2026-10-10_SOURCE_MAP.md` and routing through `canons/ROOT/transcript_archive/HISTORICAL_SOURCE_TRANSCRIPT_INDEX.md`.

## ASCENDANT chronological source chain

1. `transcript_archive/12_LIVE_RAW_TRANSCRIPT_THROUGH_CP006.md`
   - Historical ASCENDANT/legacy-ALT spool/receipts through CP006.
   - Contains some literal live text and several provenance-only sections. A receipt is not a substitute for missing message bodies.

2. `transcript_archive/source_imports/2026-10-07/2_TRANSCRIPT_APPEND_READY_FULL.md`
   - Exact supplied source for Alt1b turns 4–94.
   - Chronological use: turns 4–9 recover the tail of the earlier Alt1b span; turns 10–49 are the unique historical bridge; turns 50–94 exactly recover the CP006 body.
   - Do not count overlaps as second story occurrences.

3. `transcript_archive/source_imports/2026-10-07/1_TRANSCRIPT_APPEND_READY.md`
   - Exact supplied source for the later ASCENDANT continuation, turns 0–46.

4. `12_LIVE_RAW_TRANSCRIPT.md`
   - Historical ASCENDANT literal live-chat segment plus receipts.
   - Where a source-import receipt has an exact source file listed above, the exact source file supplies the message bodies; the receipt remains provenance only.

5. `12_LIVE_RAW_TRANSCRIPT_PART2.md`
   - Preserved historical ASCENDANT live-spool segment and historical GAP markers.
   - This file retains its original legacy `ALT` header/body unchanged as transcript evidence.
   - Some old GAP markers are superseded by verified exact sources below; use the exact source/boundary proof rather than continuing to describe those repaired spans as unavailable.

6. `12_LIVE_RAW_TRANSCRIPT_PART3.md`
   - Preserved prior ASCENDANT live spool.
   - Created by routing rotation after the ROOT/ASCENDANT rename cleanup so later literal appends could use current canon labels without rewriting Part 2.
   - Preserved unchanged when CP016 rotated active routing to Part 4.

7. `12_LIVE_RAW_TRANSCRIPT_PART4.md`
   - **Current active ASCENDANT live spool.**
   - Created during `ALT-CP-20261015-016` checkpointing.
   - Begins with an explicit GAP/source receipt because the complete literal CP015→CP016 transcript and exact intervening Floor 27–31 sequence are unavailable in the current runtime. The GAP is provenance only and is not reconstructed story text.
   - Companion receipt: `transcript_archive/source_imports/2026-10-15/README_CP016_LIVE_SOURCE_GAP.md`.

8. Repository-hosted exact source for the control-experiment chat:
   - `transcript_archive/source_imports/2026-10-10/Control_Experiment_Setup_Clean_Transcript_01_Turns_0000-0601.md`
   - `transcript_archive/source_imports/2026-10-10/Control_Experiment_Setup_Clean_Transcript_02_Turns_0602-1091.md`
   - `transcript_archive/source_imports/2026-10-10/Control_Experiment_Setup_Clean_Transcript_03_Turns_1092-1184.md`
   - Manifest/integrity receipt: `transcript_archive/source_imports/2026-10-10/README_CONTROL_EXPERIMENT_TRANSCRIPT_SOURCE.md`
   - All three Git blobs were verified byte-for-byte against the original supplied Project files.
   - The source starts exactly from the legacy `ALT-CP-20261007-009` endpoint: after Phill says `Then let's go`, `[[start]]` resumes with Aeon beginning the control run.
   - Turn 0928 contains the visible sync through `ALT-CP-20261009-010 / ALT-SYNC-20261009-008`.
   - Turns 0929–1184 continue to the exact `ALT-CP-20261010-011` Minaga/Villy-DM endpoint.
   - Therefore this source resolves `ALT-COVERAGE-REPAIR-20261009-003` and `ALT-COVERAGE-REPAIR-20261010-004`.

9. Repository-hosted exact cleaned source — Villy Meets Minaga:
   - `transcript_archive/source_imports/2026-10-11/Villy_Meets_Minaga_2026-10-11_deduplicated.md`
   - Integrity/order manifest: `transcript_archive/source_imports/2026-10-11/README_VILLY_MEETS_MINAGA_TRANSCRIPT_SOURCE.md`
   - The raw export contained 1,771 message blocks. The supplied clean transcript retains 1,180 blocks in source order after removal of 591 byte-identical consecutive duplicate blocks.
   - This source is standalone evidence imported after the 2026-10-10 control-experiment source; it does not assert a checkpoint boundary or modify canon.

10. Repository-hosted exact cleaned source — Comedic Dialogue Scene:
   - `transcript_archive/source_imports/2026-10-12/Comedic_Dialogue_Scene_Clean_Transcript.md`
   - Integrity/order manifest: `transcript_archive/source_imports/2026-10-12/README_COMEDIC_DIALOGUE_SCENE_TRANSCRIPT_SOURCE.md`
   - The supplied clean export retains 1,430 message blocks in source order after its stated removal of 715 duplicate user-capture blocks.
   - This is standalone literal evidence. It does not assert a checkpoint boundary or modify canon.

11. Repository-hosted cleaned continuation — Comedic Dialogue Scene, 22:13:52 export:
   - Ordered source parts: `transcript_archive/source_imports/2026-10-12/Comedic_Dialogue_Scene_2026-10-12T21-13-52-429Z_deduplicated_PART1.md` through `..._PART8.md`.
   - Integrity/order manifest: `transcript_archive/source_imports/2026-10-12/README_COMEDIC_DIALOGUE_SCENE_221352_TRANSCRIPT_SOURCE.md`.
   - The supplied export contained 347 transcript entries; 115 adjacent byte-identical duplicate entries were removed, leaving 232 retained entries in source order.
   - The cleaned source was split only at transcript-entry boundaries for repository storage. Read Parts 1–8 in numeric order as one source.
   - This is standalone transcript evidence. It does not assert a checkpoint boundary or modify canon.

## Active append rule

The active append target is whatever `control/branch_registry.yaml` designates under `branches.ASCENDANT.transcript.active`. At this index revision that target is `canons/ASCENDANT/12_LIVE_RAW_TRANSCRIPT_PART4.md`. Parts 1–3 and other archived spools are preserved evidence and are not the current append target.

## Known unresolved literal-text gaps

- The recovered Mira — Canon source substantially improves pre-fork evidence but does not contain the Flirt Eve → FE2 transition.
- Earlier promoted legacy-ALT sources CP001/CP002 and unrecovered portions of CP004/CP005 remain incomplete until their original exports are supplied.
- `ALT-COVERAGE-REPAIR-20261007-001` remains unresolved: CP007→CP008 source-boundary overlap/adjacency ambiguity.
- `ALT-COVERAGE-REPAIR-20261007-002` remains unresolved: the CP008→CP009 compacted span before the supplied Control Experiment transcript begins. The new source starts at CP009's exact saved endpoint and does not contain that prior missing material.
- Former CP009→CP010 and CP010→CP011 provenance GAP markers are repaired by exact ordered repository-hosted source; do not continue describing those spans as unknown.
- `ALT-COVERAGE-REPAIR-20261015-007` remains unresolved: the current runtime lacks a complete byte-verifiable literal CP015→CP016 source and the exact intervening Floor 27–31 sequence. Part 4 and its 2026-10-15 receipt preserve the gap without reconstructing missing text.
- Never use checkpoint summaries, chapters, canon prose, or generated memory as replacement transcript text for genuinely unresolved gaps.

## Invariant

When exact source is available, retain exact visible user/assistant message body and order. Deduplicate only source-proven duplicate capture rows or byte/message-ID-identical overlap. Never invent missing text.

The 2026-10-10 Control Experiment clean export explicitly documents that its raw source contained a duplicate user record in each turn; the supplied clean files retain one exact user message and one exact assistant message per turn. The audit used those supplied clean files without rewriting their visible message text.

## Verified repository payload — recovered Mira source

The complete supplied Mira normalization is stored in five chronological, message-boundary parts under `canons/ROOT/transcript_archive/source_exports/Mira_canon_recovered/`. Read `canons/ROOT/transcript_archive/source_exports/Mira_canon_recovered/README_UPLOAD_ORDER.md` first, then Parts 01–05.
