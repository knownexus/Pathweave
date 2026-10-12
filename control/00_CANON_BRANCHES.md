# Pathweave — Legacy Canon Router Compatibility Note

**Status:** DEPRECATED ROUTER — retained only so old links and historical references resolve.

The sole live story-canon router is `control/branch_registry.yaml` on GitHub `main`.

- Repository: `knownexus/Pathweave`
- Canonical Git ref: `main`
- Current story-canon IDs: `ROOT` (legacy `MAIN`) and `ASCENDANT` (legacy `ALT`)
- The movable default is the registry's `primary` field. Do **not** maintain a second `PRIMARY` value here.
- Persistent canon storage is resolved from each registry entry's `path`, currently under `canons/<CANON_ID>/`.
- Historical checkpoint/sync/coverage identifiers beginning `MAIN-...` or `ALT-...` remain unchanged for audit continuity.
- Story canons are directories inside the repository. Git branches are repository-administration machinery and do not redefine story-canon identity.

For startup, refresh, branch selection, checkpoint, sync, transcript routing, or branch lifecycle operations, read `control/branch_registry.yaml` and `control/00b_Project_Instructions_and_Session_Rules.md`.

This file must never again be used as a writable router or PRIMARY pointer.
