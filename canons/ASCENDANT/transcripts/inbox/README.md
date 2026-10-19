# Transcript inbox

Upload a complete chat export here (Markdown with `**You**:` / `**ChatGPT**:` blocks).

On the next push to `main`, `.github/workflows/import_transcripts.yml` moves the raw file to this canon's source archive, removes only immediately repeated byte-identical message blocks, shards it into an immutable `TX-*` package, registers it in `../packages.yaml` with `semantic_index: pending`, and adds it to `12_TRANSCRIPT_INDEX.md`. The next `[[sync]]` does the callback indexing, GAP resolution and canon promotion.

Uploading the same export twice is harmless: the duplicate is removed. A file that is not an export fails the import and stays here so you can see it.

Exports remain the best complete record when available. Mid-chat `/transcript` safety-net captures now create immutable `../live/captures/CAP-*.md` chunks immediately; the same workflow asynchronously packages unregistered capture chunks as `TX-*` retrieval evidence without rewriting them. A verified `CAP-*` capture is durable even before that asynchronous package step finishes.
