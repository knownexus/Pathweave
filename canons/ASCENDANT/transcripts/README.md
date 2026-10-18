# ASCENDANT Transcript Packages

This directory is the canonical machine-readable organization layer for ASCENDANT transcript evidence.

- `packages.yaml` is the package registry and chronological routing table.
- `sessions/YYYY-MM-DD/TX-.../manifest.yaml` gives each imported transcript source a stable identity independent of its physical filenames.
- Package payloads are immutable retrieval shards, normally targeting about **100 retained visible messages** each. Shards never split a user/assistant exchange and may drift from the target to preserve a durable control boundary or source/context boundary.
- Each shard is an exact byte slice of the legacy archival source recorded by `legacy_path`, `legacy_byte_start`, and `legacy_byte_end`. Concatenating all shards for one legacy source reproduces that source byte-for-byte.
- `gaps/` contains explicit unresolved source-gap records. A gap record is provenance only and is never substitute transcript text.
- The active live spool remains the path routed by `control/branch_registry.yaml`; it is mutable append state, not an immutable imported package and is not automatically sharded while live. Once rotated into the registry `archive` list, `.github/workflows/import_transcripts.yml` seals it into its own `TX-*` package and the spool file becomes immutable.
- `inbox/` receives complete chat exports; the same workflow packages them (see `inbox/README.md`). New packages carry `semantic_index: pending` until `[[sync]]` indexes them.
- `canons/ASCENDANT/reference/transcript_callback_index/` is a derived semantic retrieval layer, not transcript evidence and not canon authority.

## Stable IDs

Imported sources use `TX-ASC-YYYYMMDD-NNN`. Gaps use `GAP-ASC-YYYYMMDD-NNN`. The active spool uses `TX-ASC-LIVE-001` until routing is deliberately rotated.

Package IDs do not change when a source is repartitioned. Resolve a package ID through `packages.yaml`, then use its `manifest.yaml` to select the smallest shard covering the required message/turn range.

## Shard policy

The current retrieval policy is:

- target: approximately 100 retained visible messages;
- preferred range: 75–125 messages when the source structure permits it;
- hard maximum: 130 messages;
- never split a paired user/assistant exchange;
- prefer `[[sync]]`, `[[checkpoint]]`, `[[start]]`, and existing source boundaries when they fall near a useful cut;
- preserve exact text and order; sharding is storage/retrieval structure only.

Some already-small historical multipart imports remain below the preferred range rather than being recombined across their original source-part boundaries.

## Compatibility

Legacy source paths remain present as forensic evidence while existing indexes and historical receipts still cite them. New indexing and search work should route through stable `TX-*` IDs and package shards rather than reopening the large legacy monoliths by default. A future cleanup may retire redundant compatibility routing only after all derived indexes have been migrated.
