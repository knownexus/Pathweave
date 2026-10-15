# ASCENDANT Transcript Packages

This directory is the canonical machine-readable organization layer for ASCENDANT transcript evidence.

- `packages.yaml` is the package registry and chronological routing table.
- `sessions/YYYY-MM-DD/TX-.../manifest.yaml` gives each imported transcript source a stable identity independent of its filename.
- Payload files inside a package are immutable evidence aliases. During migration they intentionally reuse the exact Git blob objects from the legacy `transcript_archive` paths, so the bytes are identical.
- `gaps/` contains explicit unresolved source-gap records. A gap record is provenance only and is never substitute transcript text.
- The active live spool remains the path routed by `control/branch_registry.yaml`; it is mutable append state, not an immutable imported package.
- `canons/ASCENDANT/reference/transcript_callback_index/` is a derived semantic retrieval layer, not transcript evidence and not canon authority.

## Stable IDs

Imported sources use `TX-ASC-YYYYMMDD-NNN`. Gaps use `GAP-ASC-YYYYMMDD-NNN`. The active spool uses `TX-ASC-LIVE-001` until routing is deliberately rotated.

## Compatibility

Legacy source paths remain present while existing indexes and historical receipts still cite them. New tooling should resolve package IDs through `packages.yaml` and each package's `manifest.yaml`. A future cleanup may retire redundant legacy aliases only after all derived indexes have been migrated.
