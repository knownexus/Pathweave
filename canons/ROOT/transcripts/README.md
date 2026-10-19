# ROOT Transcript Packages

This directory is the canonical machine-readable organization layer for ROOT transcript evidence.

- `packages.yaml` is the package registry and chronological routing table.
- `sessions/YYYY-MM-DD/TX-.../manifest.yaml` gives each imported transcript source a stable identity independent of its physical filenames.
- Package payloads are immutable retrieval shards, normally targeting about **100 retained visible messages** each. Shards never split a user/assistant exchange and may drift from the target to preserve a durable control boundary or source/context boundary.
- Each shard is an exact byte slice of the source recorded by `legacy_path`, `legacy_byte_start`, and `legacy_byte_end`. Concatenating all shards for one source reproduces that source byte-for-byte.
- `live/manifest.yaml` is the small mutable boundary/fingerprint manifest for new live capture.
- `live/captures/CAP-*.md` contains immutable exact `/transcript` capture chunks. New capture writes go here under `control/00g_Transcript_Capture_Architecture.md`.
- The registry's older `active` spool is retained as **legacy frozen** evidence after cutover. It is not a writable live-capture destination and may be sealed into a normal `TX-*` package by the importer.
- ASCENDANT may inherit applicable pre-fork ROOT transcript evidence, but the source remains physically owned by ROOT.

## Stable IDs

Imported/indexed sources use `TX-ROOT-YYYYMMDD-NNN`. Live safety-net captures use `CAP-ROOT-YYYYMMDD-NNNNNN`; the historical spool route retains `TX-ROOT-LIVE-001` only as a compatibility identity.

Package IDs do not change when a source is repartitioned. Resolve a package ID through `packages.yaml`, then use its `manifest.yaml` to select the smallest shard covering the required message range.

## Live capture policy

`/transcript` creates one immutable `CAP-*` file plus one bounded-manifest update in a single verified atomic commit. Independent reads, hashing, Git-blob creation and post-commit verification may run in parallel; the repository ref transition remains serial and uses an expected-head lease. Deduplicate only proven contiguous role+SHA overlap. See `control/00g_Transcript_Capture_Architecture.md`.

## Shard policy

The retrieval policy remains:

- target: approximately 100 retained visible messages;
- preferred range: 75–125 messages when the source structure permits it;
- hard maximum: 130 messages;
- never split a paired user/assistant exchange;
- prefer durable control or existing source boundaries when they fall near a useful cut;
- preserve exact text and order; sharding is storage/retrieval structure only.

## Compatibility

Legacy source/spool paths remain present as forensic evidence while existing indexes and historical receipts still cite them. New capture must use the registered `capture_manifest` / `capture_root`; never append the frozen compatibility spool. New indexing and search work should route indexed evidence through stable `TX-*` IDs and package shards rather than reopening large legacy monoliths by default.
