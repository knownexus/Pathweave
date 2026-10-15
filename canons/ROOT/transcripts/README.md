# ROOT Transcript Packages

This directory is the canonical machine-readable organization layer for ROOT transcript evidence.

- `packages.yaml` is the package registry and chronological routing table.
- `sessions/YYYY-MM-DD/TX-.../manifest.yaml` gives each imported transcript source a stable identity independent of its filename.
- Payload files inside a package are immutable evidence aliases. During migration they intentionally reuse the exact Git blob objects from the legacy `transcript_archive` paths, so the bytes are identical.
- The active live spool remains the path routed by `control/branch_registry.yaml`; it is mutable append state, not an immutable imported package.
- ASCENDANT may inherit applicable pre-fork ROOT transcript evidence, but the source remains physically owned by ROOT.

## Stable IDs

Imported sources use `TX-ROOT-YYYYMMDD-NNN`. The active spool uses `TX-ROOT-LIVE-001` until routing is deliberately rotated.

## Compatibility

Legacy source paths remain present while existing indexes and historical receipts still cite them. New tooling should resolve package IDs through `packages.yaml` and each package's `manifest.yaml`.
