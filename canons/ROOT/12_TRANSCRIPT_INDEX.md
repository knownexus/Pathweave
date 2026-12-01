# ROOT Transcript Index

**Purpose:** human-readable chronology for ROOT transcript/source evidence. Machine routing and source identity live in `transcripts/packages.yaml`; each imported source has a stable `TX-*` package ID and its own `manifest.yaml`.

**Legacy naming note:** this canon was named `MAIN` before the ROOT/ASCENDANT rename. Historical checkpoint/sync IDs and source wording keep their original labels for audit continuity.

## Imported ROOT packages

| Order | Package ID | Date | Source | Coverage / note |
|---:|---|---|---|---|
| 001 | `TX-ROOT-20260927-001` | 2026-09-27 | New Canon literal export | two ordered literal parts; Part 2 is the unique continuation after the proven two-message overlap |
| 002 | `TX-ROOT-20261010-001` | 2026-10-10 | recovered Mira canon source | five message-boundary parts, messages 0001–1789 in normalized Markdown |
| 003 | `TX-ROOT-20261020-001` | 2026-10-20 | Sealed live spool 12_LIVE_RAW_TRANSCRIPT_PART1.md | 206 retained messages in 2 shard(s); sealed rotated live spool; GAP receipts inside are provenance only; semantic index done |
| 004 | `TX-ROOT-20261020-002` | 2026-10-20 | Sealed live spool 12_LIVE_RAW_TRANSCRIPT_PART2.md | 27 retained messages in 1 shard(s); sealed rotated live spool; GAP receipts inside are provenance only; semantic index done |
| 005 | `TX-ROOT-20261020-003` | 2026-10-20 | Sealed live spool 12_LIVE_RAW_TRANSCRIPT_PART3.md | 3 retained messages in 1 shard(s); sealed rotated live spool; GAP receipts inside are provenance only; semantic index done |
| 006 | `TX-ROOT-20261020-004` | 2026-10-20 | Sealed live spool 12_LIVE_RAW_TRANSCRIPT.md | 5 retained messages in 1 shard(s); sealed rotated live spool; GAP receipts inside are provenance only; semantic index done |
| 007 | `TX-ROOT-20261130-001` | 2026-11-30 | Branch Branch Roleplay as Mira (messages 1485-1732 of 1732) | 248 retained messages in 3 shard(s); auto-imported export; 0 immediate repeats removed; semantic index pending (`[[sync]]`) |
| 008 | `TX-ROOT-20261201-001` | 2026-12-01 | Flirt eve (messages 267-797 of 797) | 531 retained messages in 6 shard(s); auto-imported export; 0 immediate repeats removed; fills `GAP-ROOT-20261010-001`; semantic index pending (`[[sync]]`) |
| 009 | `TX-ROOT-20261201-002` | 2026-12-01 | Foxes and butterflies (messages 1159-1166 of 1166) | 8 retained messages in 1 shard(s); auto-imported export; 0 immediate repeats removed; semantic index pending (`[[sync]]`) |
| 010 | `TX-ROOT-20261201-003` | 2026-12-01 | New Canon (messages 1-448 of 1414) | 448 retained messages in 5 shard(s); auto-imported export; 0 immediate repeats removed; fills `GAP-ROOT-20261010-001`; semantic index done (callback chunks 000p–000t; messages 0121–0400 read in condensed form) |

Resolve each package through `transcripts/packages.yaml`, then read that package's `manifest.yaml`. The manifest is the source-of-truth for normalized payload filenames, original/legacy paths, ordering, byte sizes and integrity metadata.

The recovered Mira package reproduces the supplied normalization byte-for-byte with combined SHA-256 `5e3c5ac7f2566913b5a846c46b7da59bc936559c2a0acb3a505d3e84893f19a5`. This verifies fidelity to the supplied normalization, not original browser/UI formatting. ASCENDANT may inherit applicable pre-fork evidence from this ROOT-owned package without duplicating the payload.

## Legacy live spool chain — frozen at immutable-capture cutover

The historical spool chain remains exact transcript evidence, but it is no longer writable after the immutable live-capture cutover:

1. `transcript_archive/live_spools/12_LIVE_RAW_TRANSCRIPT_PART1.md` — original Drive-exported ROOT/legacy-MAIN spool through GitHub connection/setup.
2. `transcript_archive/12_TRANSCRIPT_REPAIR_2026-10-07.md` — chronology repair for omitted visible exchanges inside Part 1.
3. `transcript_archive/live_spools/12_LIVE_RAW_TRANSCRIPT_PART2.md` — continuation beginning with `do the migration`.
4. `transcript_archive/live_spools/12_LIVE_RAW_TRANSCRIPT_PART3.md` — continuation through migration cutover instructions.
5. `transcript_archive/live_spools/12_LIVE_RAW_TRANSCRIPT.md` — **legacy frozen ROOT spool**, retained under compatibility ID `TX-ROOT-LIVE-001`; it is archived/sealable evidence, not a new-write target.

Do **not** append to the compatibility spool. New exact live transcript evidence is captured through `transcripts/live/manifest.yaml` plus immutable files under `transcripts/live/captures/` according to `control/00g_Transcript_Capture_Architecture.md`.

## Immutable live capture stream

- Boundary manifest: `transcripts/live/manifest.yaml`.
- Capture root: `transcripts/live/captures/`.
- Capture IDs: `CAP-ROOT-YYYYMMDD-NNNNNN`.
- Each verified capture is immediate exact transcript evidence.
- `.github/workflows/import_transcripts.yml` asynchronously promotes unregistered captures into stable `TX-*` retrieval packages with `semantic_index: pending`; this does not rewrite the `CAP-*` source.

## Structured gaps

| Gap ID | Status | Meaning |
|---|---|---|
| `GAP-ROOT-20261010-001` | **resolved by `TX-ROOT-20261201-001`** | formerly missing Flirt Eve → FE2 transition: Aeon / Derek-A / Derek-1 / Derek-I material at `TX-ROOT-20261201-001` messages 502–531, FE2 opening at `TX-ROOT-20261201-003` messages 1–6 (boundary by FE2 recap; see gap record for limits) |

The frozen ROOT spool also retains its historical explicit GAP marker for the uncaptured OOC instruction-editing span at the migration boundary. Do not reconstruct that missing text from memory.

## Historical compatibility sources

Legacy source paths and the historical supplement remain in place while existing receipts/indexes cite them:

- `transcript_archive/HISTORICAL_SOURCE_TRANSCRIPT_INDEX.md`
- `transcript_archive/source_exports/NEW_CANON_2026-09-27_PART1_LITERAL.md`
- `transcript_archive/source_exports/NEW_CANON_2026-09-27_PART2_LITERAL.md`
- `transcript_archive/source_exports/Mira_canon_recovered/`

New tooling should cite `TX-ROOT-20260927-001` or `TX-ROOT-20261010-001` first and resolve physical paths through the package manifest.

## Evidence invariant

Where a provenance receipt and exact source both cover the same span, use exact source for message bodies and the receipt only for provenance/coverage metadata. Never substitute chapters, summaries, canon prose or generated memory for unavailable transcript text.

All transcript/source segments are archival evidence only and remain subordinate to current state, PENDING ledger deltas, authoritative canon files and explicit retcons/corrections.
