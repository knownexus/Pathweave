# Immutable live transcript captures

Files in this directory are exact, immutable `/transcript` capture chunks created under `control/00g_Transcript_Capture_Architecture.md`.

- Never edit an existing `CAP-*.md` after its verified commit; CI rejects any change other than adding a file or an owner-requested retirement recorded in `../retired.yaml` (the capture's bytes already held by its `TX-*` shard or an imported export; sequence numbers are never reused).
- Each file contains only exact visible `### USER` / `### ASSISTANT` message blocks plus the short v2 header in `00g` §2 (no hashes or counts).
- Missing text is represented by a structured GAP/receipt elsewhere; never reconstruct it here.
- `../manifest.yaml` is derived from these files by CI (hashes, proven overlap, `last_message` boundary); never edit it by hand.
- `.github/workflows/import_transcripts.yml` asynchronously registers unprocessed captures as stable `TX-*` packages for retrieval/indexing. Packaging does not replace or rewrite the source capture.
