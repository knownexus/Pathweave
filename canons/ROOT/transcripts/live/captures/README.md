# Immutable live transcript captures

Files in this directory are exact, immutable `/transcript` capture chunks created under `control/00g_Transcript_Capture_Architecture.md`.

- Never edit an existing `CAP-*.md` after its verified commit.
- Each file contains only exact visible `### USER` / `### ASSISTANT` message blocks plus capture metadata.
- Missing text is represented by a structured GAP/receipt elsewhere; never reconstruct it here.
- `../manifest.yaml` is the small mutable boundary/fingerprint manifest used to prove contiguous overlap.
- `.github/workflows/import_transcripts.yml` asynchronously registers unprocessed captures as stable `TX-*` packages for retrieval/indexing. Packaging does not replace or rewrite the source capture.
