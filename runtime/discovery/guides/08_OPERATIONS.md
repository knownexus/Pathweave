# Managed local operations

[Discovery index](../../DISCOVERY.md)

## Managed local operation (Phase 9a)

Recommended operational entry point on a trusted Linux/macOS host:
manage_discovery. Standard library for lexical operation; optional local
E5 dependencies only when a model directory is explicitly supplied.
This is an owner-only, local Codex management workflow, not a new canon
writer or a managed remote service.

First verify the desired live GitHub SHA yourself (or choose the explicit
development revision). Ensure that full commit is available in a local
checkout running the compatible development runtime. A local SHA does
not establish live main freshness; manager never fetches, checks out,
writes Git, or claims live verification. Use a private directory outside
the repository, on a local POSIX filesystem, with owner-only permissions.

    export PYTHONPATH=runtime
    export PW_SHA=<verified-full-sha>
    export PW_WORKSPACE="$HOME/.pathweave-codex"
    python -m pathweave_runtime.manage_discovery --sha "$PW_SHA" --workspace "$PW_WORKSPACE" refresh --vectors
    python -m pathweave_runtime.manage_discovery --sha "$PW_SHA" --workspace "$PW_WORKSPACE" doctor --integrity

refresh copies an existing database with SQLite backup into a private
temporary directory, performs incremental build (preserving archives and
embedding cache), optionally rebuilds vector mapping, verifies integrity,
foreign keys and API revision, then atomically replaces the closed index
on the same filesystem. Pre-publication failure preserves the old index.
Allow temporary disk space for the copy; do not run unmanaged direct
index commands against this workspace. Manager operations coordinate via
an advisory POSIX lock; serving holds the lock until shutdown. Stop
Codex to refresh, embed or restore. Sidecars are rejected instead of
automatically deleting potentially live SQLite recovery files. No
guarantee against incompatible external writers or power loss at the
publication boundary is implied. Doctor reports readiness, indexed vs
expected commit, counts, model cache and mapping state; it does not
validate the narrative or establish live GitHub freshness.

    python -m pathweave_runtime.manage_discovery --sha "$PW_SHA" --workspace "$PW_WORKSPACE" backup --name first.sqlite
    python -m pathweave_runtime.manage_discovery --sha "$PW_SHA" --workspace "$PW_WORKSPACE" restore --name first.sqlite

Backup is explicit, private and non-overwriting. Restore requires the
backup's exact expected SHA and successful staged checks; it replaces the
current index, so back up the current revision separately if needed.
Stopping the service before updating avoids ambiguous read snapshots.

    python -m pathweave_runtime.manage_discovery --sha "$PW_SHA" --workspace "$PW_WORKSPACE" embed --model-dir /private/e5-small-v2 --canon ASCENDANT --max-batches 10
    python -m pathweave_runtime.manage_discovery --sha "$PW_SHA" --workspace "$PW_WORKSPACE" evaluate --out lexical.json
    python -m pathweave_runtime.manage_discovery --sha "$PW_SHA" --workspace "$PW_WORKSPACE" evaluate --model-dir /private/e5-small-v2 --out hybrid.json

Embed remaps the pinned index and reuses imported vectors, then commits
bounded local batches. Repeat until completion; evaluation with a model
requires full selected-scope coverage. Retrieval benchmark source drift
requires explicit review; it is not a service readiness failure.

Configure a random bearer token of at least 32 ASCII characters via
PATHWEAVE_DISCOVERY_TOKEN in the host environment (avoid echoing or
committing the token). Start foreground service:

    python -m pathweave_runtime.manage_discovery --sha "$PW_SHA" --workspace "$PW_WORKSPACE" serve

Optional --model-dir enables the local compatible embedding cache; the
manager refuses a missing/stale configured cache rather than silently
switching search modes. Open the printed loopback Codex URL and unlock.
No remote port, service daemon, model download, scheduled job or automatic
deployment is installed. No writes to Git or authoritative canon.
