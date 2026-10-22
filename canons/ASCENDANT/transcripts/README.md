# ASCENDANT Transcript Packages

This directory is the canonical machine-readable organization layer for ASCENDANT transcript evidence.

- `packages.yaml` is the package registry and chronological routing table.
- `sessions/YYYY-MM-DD/TX-.../manifest.yaml` gives each imported transcript source a stable identity independent of its physical filenames.
- Package payloads are immutable retrieval shards, normally targeting about **100 retained visible messages** each. Shards never split a user/assistant exchange and may drift from the target to preserve a durable control boundary or source/context boundary.
- Each shard is an exact byte slice of the source recorded by `legacy_path`, `legacy_byte_start`, and `legacy_byte_end`. Concatenating all shards for one source reproduces that source byte-for-byte.
- `gaps/` contains explicit unresolved source-gap records. A gap record is provenance only and is never substitute transcript text.
- `live/manifest.yaml` is the small boundary manifest derived from the captures by CI; `/transcript` only reads it.
- `live/captures/CAP-*.md` contains immutable exact `/transcript` capture chunks. New capture writes go here under `control/00g_Transcript_Capture_Architecture.md`. Once packaged, a capture may be retired (deleted) on the owner's request; `live/retired.yaml` records it and its package shard becomes the exact source.
- `../transcript_archive/live_spools/` holds every legacy `12_LIVE_RAW_TRANSCRIPT*` spool (registry `spool_dir`); each is sealed as a `TX-*` package.
- The registry's older `active` spool is retained as **legacy frozen** evidence after cutover. It is not a writable live-capture destination. Once frozen/archived, `.github/workflows/import_transcripts.yml` may seal it into a normal `TX-*` package.
- `inbox/` receives complete chat exports; the same workflow packages them (see `inbox/README.md`). New packages carry `semantic_index: pending` until `[[sync]]` indexes them.
- The importer also packages new immutable `CAP-*` chunks asynchronously without rewriting the source capture.
- `canons/ASCENDANT/reference/transcript_callback_index/` is a derived semantic retrieval layer, not transcript evidence and not canon authority.

## Stable IDs

Imported/indexed sources use `TX-ASC-YYYYMMDD-NNN`. Gaps use `GAP-ASC-YYYYMMDD-NNN`. Live safety-net captures use `CAP-ASC-YYYYMMDD-NNNNNN` before/independent of asynchronous `TX-*` package registration. The historical spool route retains `TX-ASC-LIVE-001` only as a compatibility identity.

Package IDs do not change when a source is repartitioned. Resolve a package ID through `packages.yaml`, then use its `manifest.yaml` to select the smallest shard covering the required message/turn range.

## Live capture policy

`/transcript` cost should scale with the newly visible tail, not the historical transcript size. A capture transaction therefore:

- reads at most the small live manifest plus the current exact visible tail;
- creates one new immutable `CAP-*` source file with a single create-file call, typing the text once;
- rereads that file before success;
- leaves hashing, proven contiguous role+SHA overlap removal, the manifest and packaging to `.github/workflows/import_transcripts.yml`.

See `control/00g_Transcript_Capture_Architecture.md` for exact transaction semantics.

## Shard policy

The retrieval-package policy remains:

- target: approximately 100 retained visible messages;
- preferred range: 75–125 messages when the source structure permits it;
- hard maximum: 130 messages;
- never split a paired user/assistant exchange;
- prefer `[[sync]]`, `[[checkpoint]]`, `[[start]]`, and existing source boundaries when they fall near a useful cut;
- preserve exact text and order; sharding is storage/retrieval structure only.

Some already-small historical multipart imports remain below the preferred range rather than being recombined across their original source-part boundaries.

## Compatibility

Legacy source/spool paths remain present as forensic evidence while existing indexes and historical receipts still cite them. New live capture uses only the registered `capture_manifest` / `capture_root`; do not append the compatibility spool. New indexing and search work should route indexed history through stable `TX-*` IDs/package shards and unprocessed immediate live evidence through the exact `CAP-*` source when needed.
