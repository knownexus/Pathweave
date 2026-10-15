# ROOT Transcript Packages

This directory is the canonical machine-readable organization layer for ROOT transcript evidence.

- `packages.yaml` is the package registry and chronological routing table.
- `sessions/YYYY-MM-DD/TX-.../manifest.yaml` gives each imported transcript source a stable identity independent of its physical filenames.
- Package payloads are immutable retrieval shards, normally targeting about **100 retained visible messages** each. Shards never split a user/assistant exchange and may drift from the target to preserve a durable control boundary or source/context boundary.
- Each shard is an exact byte slice of the legacy archival source recorded by `legacy_path`, `legacy_byte_start`, and `legacy_byte_end`. Concatenating all shards for one legacy source reproduces that source byte-for-byte.
- The active live spool remains the path routed by `control/branch_registry.yaml`; it is mutable append state, not an immutable imported package and is not automatically sharded while live.
- ASCENDANT may inherit applicable pre-fork ROOT transcript evidence, but the source remains physically owned by ROOT.

## Stable IDs

Imported sources use `TX-ROOT-YYYYMMDD-NNN`. The active spool uses `TX-ROOT-LIVE-001` until routing is deliberately rotated.

Package IDs do not change when a source is repartitioned. Resolve a package ID through `packages.yaml`, then use its `manifest.yaml` to select the smallest shard covering the required message range.

## Shard policy

The current retrieval policy is:

- target: approximately 100 retained visible messages;
- preferred range: 75–125 messages when the source structure permits it;
- hard maximum: 130 messages;
- never split a paired user/assistant exchange;
- prefer durable control or existing source boundaries when they fall near a useful cut;
- preserve exact text and order; sharding is storage/retrieval structure only.

## Compatibility

Legacy source paths remain present as forensic evidence while existing indexes and historical receipts still cite them. New indexing and search work should route through stable `TX-*` IDs and package shards rather than reopening the large legacy monoliths by default.
