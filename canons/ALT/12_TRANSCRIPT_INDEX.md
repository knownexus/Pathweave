# ALT Transcript Index

**Purpose:** chronological map of ALT transcript/source evidence. Read this index before treating any receipt or source file as a transcript segment.

## Common ancestry

ALT forked from MAIN at `CP-20261002-004 / SYNC-20261002-003`. Pre-fork visible chat belongs to MAIN's historical transcript/source chain and is common ancestry; do not duplicate post-fork MAIN chat into ALT.

The common-ancestry evidence includes the recovered **Mira — Canon** source documented at `reference/source_recovery/MIRA_CANON_INGEST_2026-10-10.md`, with its detailed source map at `canons/MAIN/transcript_archive/source_exports/MIRA_CANON_INGEST_2026-10-10_SOURCE_MAP.md` and routing through `canons/MAIN/transcript_archive/HISTORICAL_SOURCE_TRANSCRIPT_INDEX.md`.

## ALT chronological source chain

1. `transcript_archive/12_LIVE_RAW_TRANSCRIPT_THROUGH_CP006.md`
   - Historical ALT spool/receipts through CP006.
   - Contains some literal live text and several provenance-only sections. A receipt is not a substitute for missing message bodies.

2. `transcript_archive/source_imports/2026-10-07/2_TRANSCRIPT_APPEND_READY_FULL.md`
   - Exact supplied source for Alt1b turns 4–94.
   - Chronological use: turns 4–9 recover the tail of the earlier Alt1b span; turns 10–49 are the unique historical bridge; turns 50–94 exactly recover the CP006 body.
   - Do not count overlaps as second story occurrences.

3. `transcript_archive/source_imports/2026-10-07/1_TRANSCRIPT_APPEND_READY.md`
   - Exact supplied source for the later ALT continuation, turns 0–46.

4. `12_LIVE_RAW_TRANSCRIPT.md`
   - Later ALT literal live-chat segment plus historical receipts.
   - Where a source-import receipt has an exact source file listed above, the exact source file supplies the message bodies; the receipt remains provenance only.

5. `12_LIVE_RAW_TRANSCRIPT_PART2.md`
   - Later/current ALT live-spool segment and historical GAP markers.
   - Some old GAP markers are superseded by the verified 2026-10-10 exact supplied source described below; use the source receipt/boundary proof rather than continuing to describe those spans as unavailable.

6. `transcript_archive/source_imports/2026-10-10/README_CONTROL_EXPERIMENT_TRANSCRIPT_SOURCE.md`
   - Source receipt and exact hash/size map for the user-supplied clean transcript covering turns `0000–1184`.
   - Exact supplied files:
     - `Control_Experiment_Setup_Clean_Transcript_01_Turns_0000-0601.md`
     - `Control_Experiment_Setup_Clean_Transcript_02_Turns_0602-1091.md`
     - `Control_Experiment_Setup_Clean_Transcript_03_Turns_1092-1184.md`
   - These exact Project/conversation files were reviewed and hash-identified, but the complete 2.27 MB payload is **not currently mirrored inside GitHub**. A truncated binary-upload attempt failed integrity verification and was deleted rather than treated as a transcript.
   - The source starts exactly from the `ALT-CP-20261007-009` endpoint: after Phill says `Then let's go`, `[[start]]` resumes with Aeon beginning the control run.
   - Turn 0928 contains the visible sync through `ALT-CP-20261009-010 / ALT-SYNC-20261009-008`.
   - Turns 0929–1184 continue to the exact `ALT-CP-20261010-011` Minaga/Villy-DM endpoint.
   - Therefore this source **resolves the provenance gaps tracked as `ALT-COVERAGE-REPAIR-20261009-003` and `ALT-COVERAGE-REPAIR-20261010-004`**, while repository payload mirroring remains a separate storage task.

## Known unresolved literal-text gaps

- The recovered Mira — Canon source substantially improves pre-fork evidence but does not contain the Flirt Eve → FE2 transition.
- Earlier promoted ALT sources CP001/CP002 and unrecovered portions of CP004/CP005 remain incomplete until their original exports are supplied.
- `ALT-COVERAGE-REPAIR-20261007-001` remains unresolved: CP007→CP008 source-boundary overlap/adjacency ambiguity.
- `ALT-COVERAGE-REPAIR-20261007-002` remains unresolved: the CP008→CP009 compacted span before the supplied Control Experiment transcript begins. The new source starts at CP009's exact saved endpoint and does not contain that prior missing material.
- Former CP009→CP010 and CP010→CP011 provenance GAP markers are repaired by exact ordered supplied source; do not continue describing those spans as unknown.
- Never use checkpoint summaries, chapters, or canon prose as replacement transcript text for genuinely unresolved gaps.

## Invariant

When exact source is available, retain exact visible user/assistant message body and order. Deduplicate only source-proven duplicate capture rows or byte/message-ID-identical overlap. Never invent missing text.

The 2026-10-10 Control Experiment clean export explicitly documents that its raw source contained a duplicate user record in each turn; the supplied clean files retain one exact user message and one exact assistant message per turn. The audit used those supplied clean files without rewriting their visible message text.

## Verified repository payload — recovered Mira source

The complete supplied Mira normalization is stored in five chronological, message-boundary parts under `canons/MAIN/transcript_archive/source_exports/Mira_canon_recovered/`. Read `canons/MAIN/transcript_archive/source_exports/Mira_canon_recovered/README_UPLOAD_ORDER.md` first, then Parts 01–05.