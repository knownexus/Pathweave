# Pathweave

Persistent canon repository for the Pathweave Primal Hunter multiverse roleplay project.

## Migration status

The Google Drive → GitHub import was structurally verified on 2026-10-07 against the durable story-canon state, branch isolation, character-sheet sets, transcripts, chapter archive, reference corpus, and forensic/history material.

GitHub `main` is the canonical repository branch. Story-canon identities are separate from the Git branch name.

## Story-canon naming

- `ROOT` — the original/root story canon. Legacy pre-rename ID: `MAIN`.
- `ASCENDANT` — the current primary ongoing story canon. Legacy pre-rename ID: `ALT`.
- Historical checkpoint/sync IDs such as `ALT-CP-...` and `MAIN-...` are preserved unchanged for audit continuity; they do not indicate the current canon names.

The live movable story-canon pointer is stored in `control/branch_registry.yaml`; currently `primary: ASCENDANT`.

## Layout

- `control/` — shared operating/router documents and GitHub runtime rules
- `canons/ROOT/` — ROOT persistent canon (legacy `MAIN`)
- `canons/ASCENDANT/` — ASCENDANT persistent canon (legacy `ALT`, current PRIMARY)
- `transcripts/` — shared non-canon transcript storage
- `chapters/` — historical chapter evidence
- `history/` — forensic/history material
- `reference/` — Primal Hunter reference corpus
  - `reference/Primal_Hunter_Characters/` — source-novel character, voice and reference documents for 65 book characters (`README.md` is the index; separate from the roleplay sheets)

`control/branch_registry.yaml` is the repository router and contains the movable `primary` pointer plus branch paths.

ROOT's large pre-cutover transcript is intentionally segmented rather than rewritten through the GitHub connector. Read `canons/ROOT/12_TRANSCRIPT_INDEX.md` for its complete chain.
