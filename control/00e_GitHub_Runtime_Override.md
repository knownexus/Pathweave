# GitHub Runtime Cutover Override — Retired Compatibility Note

**Status:** RETIRED AS AN OVERRIDE after Phase-0 runtime normalization.

The GitHub cutover rules formerly carried here are now integrated into `control/00b_Project_Instructions_and_Session_Rules.md`.

Live routing is defined by:

1. `control/00b_Project_Instructions_and_Session_Rules.md` — operating procedure, startup, write/checkpoint/sync semantics and backend precedence.
2. `control/branch_registry.yaml` — repository/ref, movable `primary`, registered story-canon paths, transcript routing and registered reference indexes.

Current storage remains GitHub repository `knownexus/Pathweave`, canonical ref `main`, with persistent story canons under registry-controlled `canons/<CANON_ID>/` paths. `ROOT` is legacy `MAIN`; `ASCENDANT` is legacy `ALT`. Historical `MAIN-*` / `ALT-*` identifiers remain unchanged for audit continuity.

Drive/Project snapshots remain rollback/archive evidence only unless Phill explicitly reactivates them. If live GitHub cannot be verified, persistent roleplay must not resume.

This file remains only so historical references to the cutover override resolve; it no longer defines a separate precedence layer.
