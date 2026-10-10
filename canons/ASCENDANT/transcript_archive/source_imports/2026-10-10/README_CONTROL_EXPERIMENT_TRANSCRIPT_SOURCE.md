# ASCENDANT source import — Control Experiment Setup / latest synced chat

**Branch:** ASCENDANT only (legacy pre-rename ID: `ALT`).  
**Coverage:** turns `0000–1184`, source records `0000–3554`, ending exactly at legacy checkpoint `ALT-CP-20261010-011` current scene endpoint.

## Exact supplied source files — VERIFIED IN GITHUB

The three cleaned Markdown transcript files are stored directly in this repository under this directory and were verified byte-for-byte against the original supplied Project files by matching Git blob IDs, byte sizes and SHA-256 hashes.

1. `Control_Experiment_Setup_Clean_Transcript_01_Turns_0000-0601.md`
   - size: `1,048,417` bytes
   - Git blob: `c5b2e64fc784da2dcfa1df4dd678d7442fadbe05`
   - SHA-256: `5ec04ee17c670b3fa31b2a610cc4228336bbcbdd13a2293e1c13e7ffb98229b6`
2. `Control_Experiment_Setup_Clean_Transcript_02_Turns_0602-1091.md`
   - size: `1,047,597` bytes
   - Git blob: `9ca05c6a3d322aced4d3ab3ebbf7788dda7c5f99`
   - SHA-256: `6896c3c17d5afa468be52ca0591233b48a91b6d9d81049ecaff00ccede3adf01`
3. `Control_Experiment_Setup_Clean_Transcript_03_Turns_1092-1184.md`
   - size: `173,590` bytes
   - Git blob: `7984bc3012df0c7b2d013fe1956c07c43945ccc3`
   - SHA-256: `2345676447d84503c78370c7703031c9b890803e9c9d8c7f6b43e68aeb52a0b1`

The supplied clean rendering states that each turn retains one exact user message and one exact assistant message while omitting the identical duplicate user capture present in the raw export. These exact files were used for the source/canon audit; their visible message text was not rewritten.

## Repository payload status

**COMPLETE / VERIFIED.** The exact three plaintext source files are repository-hosted literal sources under `canons/ASCENDANT/transcript_archive/source_imports/2026-10-10/`.

A previous attempt to mirror the same material as one compressed blob failed post-write integrity verification and that invalid object was deleted. It is not part of the transcript chain and must not be treated as evidence.

## Provenance / checkpoint mapping

Historical checkpoint/sync/coverage IDs retain their original `ALT-...` prefixes because those IDs predate the ROOT/ASCENDANT rename and are immutable audit identifiers.

### CP009 start boundary — exact match

`ALT-CP-20261007-009` ended with Phill and Aeon about to begin the temporal-rate/dilation suite: Aeon proposed normal control, Phill accelerated/event normal, event accelerated, event slowed, fast-event/slow-target, slow-event/fast-target, then selected movement variants. Phill answered **“Then let's go.”** No dilation run had begun.

The supplied transcript begins at turn 0000 with `[[start]]`, and the first resumed assistant line is Aeon: **“Control first.”** The suite then proceeds. Therefore the supplied export resumes exactly from the CP009 durable endpoint.

### CP010 boundary — captured literally

Turn 0928 is the visible `[[sync]]` whose assistant confirmation states safe canon is merged through `ALT-CP-20261009-010 / ALT-SYNC-20261009-008`, with the scene endpoint Phill asleep poolside in Mira/Art/Artemis's arms.

The source therefore supplies exact ordered visible transcript evidence from the CP009 saved endpoint through CP010 sync, resolving the provenance gap tracked as `ALT-COVERAGE-REPAIR-20261009-003`.

### CP011 boundary — captured literally

Turns 0929–1184 continue after that sync. Turn 1184 exactly matches `ALT-CP-20261010-011`: Phill and Minaga in the private Level-100 inn side room; Minaga agrees to meet the team; Phill privately messages Villy **“Can our new Independent director visit?”**; Minaga does not know the intended destination is Villy's Divine Realm/beach house/pool.

This resolves the provenance gap tracked as `ALT-COVERAGE-REPAIR-20261010-004`.

## What this source does NOT repair

It does **not** contain the earlier post-CP008 material that was already compacted before CP009: Coalition photo prank, completed consensual tickle play, early causal-combat/bell-challenge development, Stride-evolution lead-up, and the earlier portion of Aeon work summarized by CP009. Therefore:

- `ALT-COVERAGE-REPAIR-20261007-001` remains PENDING (CP007→CP008 source-boundary ambiguity).
- `ALT-COVERAGE-REPAIR-20261007-002` remains PENDING (CP008→CP009 compacted literal gap).

Do not reconstruct those spans from checkpoint summaries.

## Canon / correction handling

This source includes several `[[...]]` user corrections. Reconciliation distinguishes **deviation corrections restoring already-established rules/facts** from genuinely new rules/retcons. The following are treated as continuity restorations, not newly invented canon changes:

- `-name:` means Phill sends to that recipient; Vex DM/group visibility is participant-only unless shared.
- OOC/meta limitations must remain OOC rather than being spoken by characters.
- Art is female/she-her.
- Villy does not freely disclose protected Bloodline/private-memory information to uninformed characters.
- Jake is canonically an exceptional alchemist.
- Phill's Vex-chat icon is 🦊, not a bow.

See `canons/ASCENDANT/character_sheets/00_DEVIATION_SAFEGUARDS.md`.
