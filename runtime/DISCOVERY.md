# Pathweave discovery index — phases 1–2

A local, read-only, reproducible SQLite/FTS5 projection over one pinned Git
commit. Existing `GitSnapshot`, `Registry` and transcript manifest readers
are reused. No database contents are canon.

## Quick start

From a verified local checkout, use Python 3.11+ with SQLite FTS5 enabled.
Keep the database outside tracked files, e.g. inside the checkout's .git
directory or in a private local cache directory. Do not publish the database.

```bash
PYTHONPATH=runtime python -m pathweave_runtime.discovery build \
  --repo . --ref HEAD --db .git/pathweave-discovery.sqlite
PYTHONPATH=runtime python -m pathweave_runtime.discovery search \
  --db .git/pathweave-discovery.sqlite Shadownet --kind message
PYTHONPATH=runtime python -m pathweave_runtime.discovery search \
  --db .git/pathweave-discovery.sqlite "Shadownet works" --phrase --role assistant
```

Pass `--ref <verified-main-sha>` to index current live canon from this
development checkout; the code does not fetch or write Git. Re-run build
after new commits. Source signatures include blob IDs and manifest
metadata; unchanged records are reused, deleted sources removed, and the
commit pointer changes only after a successful transaction. If a source
hash fails, the previous populated snapshot is retained. Use a new
database for a future incompatible schema version.

## What is searchable

- Each registered canon's current numbered documents and selected Markdown
  reference/dossier directories, split at headings.
- Registered active immutable transcript packages, checked against manifest
  hashes before indexing. Message ordinal, role, line/byte span, source blob
  and path are available on results. Unstructured shards are explicitly
  shard-only; no invented ordinals or speaker attribution.
- Shared chapters and fight/experiment index sections, excluded from a
  canon-only search unless `--include-shared` is explicitly supplied.

Query defaults to the pinned registry's primary canon. ROOT and ASCENDANT
are separately filterable; the search does not infer pre-fork inheritance
or consider all shared historical entries applicable to each canon.
Other flags: `--kind`, `--role`, `--package`, `--limit`, `--phrase`.
Phrase search matches token sequences, not byte-exact punctuation.
Output is JSON with the indexed commit and discovery-only evidence links
(path, line, and stable transcript locator).

## Boundaries

Lexical and structured discovery are not authoritative assertion resolution.
Search scores are relevance only. Markdown reference results are not
evidence authority. Source classification and hash verification are
separate: valid bytes don't establish canon truth. Reopen exact evidence
and consult current continuity resolution before asserting facts.
The index doesn't automatically grant characters knowledge.
The role field identifies the export author (user/assistant), not the
in-story speaker.

Excluded: unregistered live captures, retired/legacy packages,
raw archive copies, noncanon transcripts, gap payload reconstruction,
and semantically deduplicating overlapping exports. Identical historical
passages may appear in multiple different package IDs. Search results
are private user-facing discovery; not an authorization boundary for RP.
No embeddings, temporal assertion resolution, HTTP service or web frontend yet.

Tests run in the continuity CI matrix. The full corpus smoke test uses a
temporary runner-local database; no private database is uploaded.

## Structured discovery

The next build populates entities and contextual aliases using the existing
scene identity compiler, and event records from the maintained fight and
experiment indexes. Structured refresh is atomic with lexical refresh.

    PYTHONPATH=runtime python -m pathweave_runtime.discovery entities --db .git/pathweave-discovery.sqlite --name Umbra
    PYTHONPATH=runtime python -m pathweave_runtime.discovery events --db .git/pathweave-discovery.sqlite --family experiment --participant Phill
    PYTHONPATH=runtime python -m pathweave_runtime.discovery events --db .git/pathweave-discovery.sqlite --event-id EXP-ASC-0001

Entity lookups accept an explicit Academy scope. Event participant filtering
uses the index's literal Who labels or an explicit entity ID. Historical
labels that conflict with a scoped alias remain unresolved; a label match
is not proof of a witness or participation. ASC event IDs include both
ASCENDANT and pre-fork history; ROOT-only queries conservatively exclude
ASC IDs because their shared applicability has not been individually established.
Source spans link only when package, message, shard path and verified
source bytes match the indexed locator. This does not validate the quoted
event description. Unmapped references retain their original text.
