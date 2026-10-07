# Pathweave

Persistent canon repository for the Pathweave Primal Hunter multiverse roleplay project.

## Migration status

The Google Drive → GitHub import was structurally verified on 2026-10-07 against MAIN and ALT durable state markers, branch isolation, character-sheet sets, transcripts, chapter archive, reference corpus, and forensic/history material.

GitHub `main` is the prepared canonical repository snapshot. One product-level cutover step remains outside the repository: the ChatGPT Project Instructions must be changed from their old Drive-specific live-source clauses to the GitHub runtime rules in `control/00e_GitHub_Runtime_Override.md`. Until that setting is changed, Drive remains the runtime source required by the current Project instructions; do not run Drive and GitHub as co-equal writable authorities.

## Layout

- `control/` — shared operating/router documents and GitHub cutover rules
- `canons/MAIN/` — MAIN persistent canon
- `canons/ALT/` — ALT persistent canon
- `transcripts/` — shared non-canon transcript storage
- `chapters/` — historical chapter evidence
- `history/` — forensic/history material
- `reference/` — Primal Hunter reference corpus

`control/branch_registry.yaml` is the repository router and contains the movable `primary` pointer plus branch paths.

MAIN's large pre-cutover transcript is intentionally segmented rather than rewritten through the GitHub connector. Read `canons/MAIN/12_TRANSCRIPT_INDEX.md` for its complete chain.
