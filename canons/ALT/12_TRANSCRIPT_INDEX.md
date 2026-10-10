# ALT Transcript Index

**Purpose:** chronological map of ALT transcript/source evidence. Read this index before treating any receipt or source file as a transcript segment.

## Common ancestry

ALT forked from MAIN at `CP-20261002-004 / SYNC-20261002-003`. Pre-fork visible chat belongs to MAIN's historical transcript/source chain and is common ancestry; do not duplicate post-fork MAIN chat into ALT.

The common-ancestry evidence now includes the recovered **Mira — Canon** source documented at `reference/source_recovery/MIRA_CANON_INGEST_2026-10-10.md`, with its detailed source map at `canons/MAIN/transcript_archive/source_exports/MIRA_CANON_INGEST_2026-10-10_SOURCE_MAP.md` and routing through `canons/MAIN/transcript_archive/HISTORICAL_SOURCE_TRANSCRIPT_INDEX.md`.

The recovered source metadata records **1,794 source messages** (900 user / 894 ChatGPT), including 31 recovered from an earlier export and 11 position-inferred (`⟡`). The normalized Markdown body has 1,789 numbered containers because those 11 inferred-position source messages are embedded across four normalized containers (0950, 0957, 0974, 0981); the net five-heading difference is accounted for and is **not missing data**.

It covers the story opening through the House of the Architect / Project Nibble Bones era and is lossless-content normalized rather than byte-for-byte UI formatting. It does **not** contain FE2 and does not close the later Flirt Eve → FE2 gap.

## ALT chronological source chain

1. `transcript_archive/12_LIVE_RAW_TRANSCRIPT_THROUGH_CP006.md`
   - Historical ALT spool/receipts through CP006.
   - Contains some literal live text and several provenance-only sections. A receipt is not a substitute for missing message bodies.

2. `transcript_archive/source_imports/2026-10-07/2_TRANSCRIPT_APPEND_READY_FULL.md`
   - Exact supplied source for Alt1b turns 4–94.
   - **Chronological use:** turns 4–9 recover the tail of the earlier Alt1b span; turns 10–49 are the unique historical bridge; turns 50–94 exactly recover the CP006 body.
   - Do not count overlaps as second story occurrences.
   - Convenience exact subsets are stored beside it:
     - `ALT_PACKET2_CP005_TAIL_TURNS_4-9_LITERAL.md`
     - `ALT_PACKET2_BRIDGE_TURNS_10-49_LITERAL.md`
     - `ALT_PACKET2_CP006_OVERLAP_TURNS_50-94_LITERAL.md`

3. `transcript_archive/source_imports/2026-10-07/1_TRANSCRIPT_APPEND_READY.md`
   - Exact supplied source for the later ALT continuation, turns 0–46.
   - Convenience exact rendering: `ALT_PACKET1_TURNS_0-46_LITERAL.md`.

4. `12_LIVE_RAW_TRANSCRIPT.md`
   - Later ALT literal live-chat segment plus historical receipts.
   - Where a source-import receipt now has an exact source file listed above, the exact source file supplies the message bodies; the receipt remains provenance only.

5. `12_LIVE_RAW_TRANSCRIPT_PART2.md`
   - Current active ALT transcript segment according to `control/branch_registry.yaml`.
   - Contains explicit context-compaction GAPs that must not be reconstructed.

## Known unresolved literal-text gaps

- The recovered Mira — Canon source substantially improves pre-fork evidence but does not contain the Flirt Eve → FE2 transition.
- Earlier promoted ALT sources CP001/CP002 and unrecovered portions of CP004/CP005 remain incomplete until their original exports are supplied.
- CP008→CP009 and CP010→CP011 live spans contain explicit unrecoverable-at-present GAPs.
- Never use checkpoint summaries, chapters, or canon prose as replacement transcript text.

## Invariant

When exact source is available, retain the exact visible user/assistant message body and order. Deduplicate only source-proven duplicate capture rows or byte/message-ID-identical overlap. When using the recovered Mira — Canon normalization, preserve its documented speaker/format normalization caveat rather than upgrading it to a byte-for-byte UI-literal claim. Never invent missing text.
