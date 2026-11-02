# ROOT Historical Source-Transcript Supplement

**Legacy naming note:** ROOT was named `MAIN` before the canon rename. Historical source labels and IDs may retain `MAIN`/`ALT` where they describe original evidence.

This index supplements `canons/ROOT/12_TRANSCRIPT_INDEX.md` with surviving pre-live-spool source evidence.

**Start-of-story chunk index:** `canons/ROOT/START_OF_STORY_CHUNK_INDEX.md` — per-chunk message ranges, sizes, speakers and contents for `TX-ROOT-20261010-001` (47 shards) and `TX-ROOT-20260927-001` (18 shards), re-sharded 2026-11-02 to ~100–150 KB.

## Recovered Mira — Canon source

1. `reference/source_recovery/MIRA_CANON_INGEST_2026-10-10.md` — verified recovery receipt for the newly supplied `Mira_Transcript_Repository_Ingest.md` source.
2. `source_exports/MIRA_CANON_INGEST_2026-10-10_SOURCE_MAP.md` — companion provenance/coverage analysis, including the recovered-message accounting and canon cross-checks.
   - SHA-256 of supplied source: `5e3c5ac7f2566913b5a846c46b7da59bc936559c2a0acb3a505d3e84893f19a5`
   - Source metadata: **1,794 source messages** (900 user / 894 ChatGPT), with 31 recovered from an earlier export and 11 of those position-inferred (`⟡`).
   - Normalized body structure: **1,789 consecutive `## Message NNNN` containers**, `0001`–`1789` (896 Phill / 893 Narrator-Cast).
   - The apparent five-heading difference is accounted for: Messages 0950, 0957, 0974 and 0981 embed the 11 inferred-position source messages inline, creating a net +5 source-message count over container headings. **Do not treat this as missing data.**
   - Coverage: story opening through the House of the Architect / Project Nibble Bones period, followed by the incomplete-history export discussion.
   - This source is a **lossless-content normalization**, not byte-for-byte UI formatting.
   - The full 4.8 MB payload is now mirrored byte-for-byte in five message-boundary parts under `source_exports/Mira_canon_recovered/`; use `source_exports/Mira_canon_recovered/README_UPLOAD_ORDER.md` for chronological read order and part checksums.

For exact early-story forensic questions, prefer the recovered source evidence over chapter prose wherever the supplied source directly covers the event. Current higher-authority canon and explicit retcons still win for present-day truth.

## Surviving New Canon exports

3. `source_exports/NEW_CANON_2026-09-27_PART1_LITERAL.md` — exact retained visible message bodies from the first New Canon export.
4. `source_exports/NEW_CANON_2026-09-27_PART2_LITERAL.md` — unique continuation after the exact two-message overlap with part 1.
5. `source_exports/source_json/` — raw and cleaned JSON evidence for both exports.

The second export's last surviving record is the turn-90 USER message; no assistant response follows in the retained export.

## Remaining earlier-history limitation

The recovered Mira source does **not** contain the later `Flirt eve` → `FE2` boundary. The known gap containing the referenced Morenaga relational-thread material, Aeon conversation, and Derek-A/Derek-1/Derek-I distinction therefore remains explicit. Do not substitute narrative chapters for text that is still unavailable.

## Verified repository payload — 2026-10-10

The complete supplied normalization is stored in five chronological, message-boundary parts under `canons/ROOT/transcript_archive/source_exports/Mira_canon_recovered/`. Read `canons/ROOT/transcript_archive/source_exports/Mira_canon_recovered/README_UPLOAD_ORDER.md` first, then Parts 01–05. Coverage is 0001–0862, 0863–1241, 1242–1473, 1474–1671, and 1672–1789. Part 01 retains the original preamble; no transcript content was added, removed, or rewritten.

All five GitHub blob IDs and byte sizes were verified against the local split files. Together the parts contain 4,811,133 bytes and reproduce the supplied source byte-for-byte with SHA-256 `5e3c5ac7f2566913b5a846c46b7da59bc936559c2a0acb3a505d3e84893f19a5`. This verifies fidelity to the supplied normalization, not original browser/UI formatting. ROOT and ASCENDANT (legacy `MAIN`/`ALT`) both use this single common-ancestry source.
