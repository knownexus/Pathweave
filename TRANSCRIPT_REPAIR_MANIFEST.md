# Pathweave Literal Transcript Repair Manifest — 2026-10-10

## Purpose
This package restores actual retained visible-message bodies where the repository previously stored only provenance receipts. It does **not** turn summaries, chapters, or semantic checkpoint notes into fake transcripts.

## Fidelity rule
- Message bodies in `*_LITERAL.md` are copied exactly from retained source `text` fields.
- Added USER/ASSISTANT headings, message IDs, turn/sequence comments, separators, and file headers are transcript framing only.
- Source-cleaning removes only source-proven exact duplicate capture rows / exact overlap already present elsewhere.
- No missing dialogue is reconstructed.
- A genuinely unavailable span remains an explicit GAP.

## MAIN recoveries
`canons/MAIN/transcript_archive/source_exports/NEW_CANON_2026-09-27_PART1_LITERAL.md`
- 811 retained visible messages, turns 4–409.
- Derived from the order-verified cleaned source export, preserving message bodies exactly.

`canons/MAIN/transcript_archive/source_exports/NEW_CANON_2026-09-27_PART2_LITERAL.md`
- 155 unique visible messages after removing the exact two-message overlap with export 1.
- The later source contains the turn-90 USER message but no assistant reply afterward; the exact endpoint is therefore narrower than the older archive's “whole turn 90 missing” note.

Raw and cleaned JSON exports are retained beside them under `source_json/`.

## ALT recoveries
Under `canons/ALT/transcript_archive/source_imports/2026-10-07/`:

- `1_TRANSCRIPT_APPEND_READY.md` — original supplied exact prepared spool, 47 exchanges / 94 visible messages.
- `2_TRANSCRIPT_APPEND_READY_FULL.md` — original supplied full exact spool, 91 exchanges / 182 visible messages.
- `2_TRANSCRIPT_APPEND_READY_BRIDGE_ONLY.md` — original supplied exact bridge-only spool, 40 exchanges / 80 visible messages.
- `1_ordered_clean.json`, `2_ordered_clean.json` — machine-readable cleaned exact source.
- `ALT_PACKET2_BRIDGE_TURNS_10-49_LITERAL.md` — chronological unique bridge.
- `ALT_PACKET2_CP006_OVERLAP_TURNS_50-94_LITERAL.md` — exact visible CP006 body recovered from the later overlapping source.
- `ALT_PACKET2_CP005_TAIL_TURNS_4-9_LITERAL.md` — exact recovered tail of the preceding Alt1b source.
- `ALT_PACKET1_TURNS_0-46_LITERAL.md` — exact later continuation.

Canonical ALT source order for these packets remains:
**packet-2 unique bridge → existing CP006 span → packet-1 continuation**.
The packet-2 FULL file contains front/back overlap and must not be treated as duplicate story events.

## Still-unrecoverable / source-not-currently-available spans
The following are not filled by invention:
1. The documented historical `Flirt Eve → FE2` source gap. The archive itself says the original chat text was never captured.
2. Any pre-2026-10-01 MAIN material for which the original ~7.8 MB joined source / lossless `seg_###` files are not present in the currently accessible Project, Drive, Library, or GitHub sources. Chapters are not substituted for transcript.
3. ALT promoted-source bodies whose named original exports are currently absent (`NonCanon_2026-10-03T15-23-52-120Z.json`, `NonCanon_2026-10-03T20-00-46-186Z.json`, `Branch_Alt1_2026-10-05T20-42-52-989Z.json`, and the unrecovered portion of `Alt1b_2026-10-06T19-07-03-679Z.json`). Exact material recovered by packet-2 overlap is included above. **Update (6 Dec 2026):** the two `NonCanon_2026-10-03` sources are now held exactly as `TX-ASC-20261003-001` (the owner's 3 Oct 2026, 8:51 PM chat, re-exported 6 Dec 2026; 1,295 messages from `[[start]]` through the unanswered "mobile hubris mount" request, a superset of both). Indexed by callback chunk 455. The Branch_Alt1 and Alt1b items remain absent.
4. Later live ALT spans explicitly lost to context compaction (for example CP008→CP009 and CP010→CP011) remain GAPs unless an independent export is supplied.
5. MAIN's already-recorded GitHub-cutover instruction-editing GAP remains a GAP unless an exact independent chat export is supplied.

## Existing live transcript files
This repair package is additive. It does not overwrite the repo's existing MAIN or ALT live transcript spools. After upload, update each branch transcript index/registry so these exact source files form part of the read chain.
