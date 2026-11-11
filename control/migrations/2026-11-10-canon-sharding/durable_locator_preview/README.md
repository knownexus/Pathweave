# Phase 4f — durable multi-hop GitHub locator preview cache

**Engineering-only. Never an authority source, RP route server, GitHub writer, or grant of character knowledge.** Live `main` and the selected canon's numbered documents retain their established priority. In particular, a cache entry cannot prove a relationship, a mechanical value, current state, PENDING ledger status, consent, identity or participant knowledge.

## What's new

`control/tools/durable_github_locator_cache.py` persists a validated prior snapshot across separate local invocations and uses the Phase 4e read-only authenticated GitHub client to update from **the last cached commit**, not the original Phase 4a baseline every time. It stores the exact source content for each of seven tracked numbered files in a **local, private, Git-blob-addressed source store**. These raw bytes are **not added to GitHub** or to the index JSON and are not a replacement for canon.

The cache directory lives **outside the Pathweave checkout**, is created with owner-only permissions (0700), and stores raw source blobs and pointer files with 0600 permissions. A permissive existing cache root is rejected. Consider the cached content sensitive: do not copy it into public build artifacts, browser storage or backups lacking appropriate access control.

Each refresh uses this sequence:

1. Obtain an exclusive nonblocking `flock` on a durable lock file for the entire load → read GitHub → rebuild → stage → publish transaction. A second local process fails closed with `PREVIEW_REFRESH_BUSY`, never publishing a competing pointer. **Only one cache root on one POSIX local filesystem is covered; there is no distributed lock.**
2. Read the historical local pointer if present, require `preview_only` and `actionable_routes: false`, and verify its manifest Git blob hash, seven source Git blob hashes, 14 index bytes and index-to-source correspondence. A corrupt cache fails closed rather than quietly resetting to the frozen baseline.
3. If no pointer exists, seed a snapshot from the exact previously validated historical baseline. Pin `main` via GitHub's `refs/heads/main` and traverse its immutable commit/source trees. Fetch only source Git blobs changed from the **loaded** snapshot, verifying Git base64, byte length, strict UTF-8 and Git blob hash.
4. Reject moving `main` during pinned reads; rebuild only two index blobs for each changed source and preserve physical index bytes for the rest. A new commit invalidates all commit-scoped live routes even when source bytes are identical.
5. Persist changed/new raw sources under their SHA names, using exclusive hard links to prevent silent overwrite. Read each saved blob back and check its SHA. **Only exact content-addressed bytes are reused**.
6. Write the new 14-index + manifest snapshot to a fresh staging directory; verify its files; then check live `main` before renaming it to a commit-SHA directory. Check head again before the atomic pointer replacement, and reread the resulting pointer. Snapshot directories are immutable. If an earlier process crashed after the snapshot directory appeared but before pointer replacement, reverify that orphaned snapshot **byte-for-byte** and allow recovery without overwriting it.
7. Keep the pointer labelled `DURABLE_LOCATOR_PREVIEW_NOT_AN_ACTIVE_ROUTER`, `actionable_routes: false`, and `freshness_verified_for_future_route_uses: false`. Every future *actual* retrieval still requires its own live GitHub SHA, registry and authority grounding.

**Point-in-time HEAD checks are not a permanent lease.** GitHub `main` can change immediately after a successful pointer write. This cache has no active source-locator query API; nothing stored here can be used to skip current-state/PENDING/stat/provenance/07a checks.

## Expected tested progression

| Synthetic local/remote sequence | Changed Git sources | New Git blob downloads | Regenerated index blobs | Reused index blobs |
|---|---:|---:|---:|---:|
| Frozen baseline → A (stat sheet changed) | 1 | 1 | 2 | 12 |
| Restart, A → B (current state changed) | 1 | 1 | 2 | 12 |
| B → unrelated C (no tracked files changed) | 0 | 0 | 0 | 14 |
| C → C (unchanged main head) | 0 | 0 | 0 | 14 |

The exact A/B/C commits in tests are **synthetic SHA fixtures**, not real GitHub transactions. Only the **seven current source blobs** are persisted when the first snapshot A is published; B contributes one new current-state blob, resulting in **8** private content-addressed source files. The historical frozen baseline is validated in memory but is not copied into the new source store. Both A and B's index snapshot bundles are preserved.

## CLI

Requires a secure, authenticated environment token with read access to `knownexus/Pathweave`, and a **persistent, private local directory** outside the repository:

```bash
# GH_TOKEN should be injected securely; do not print or commit it.
python3 control/tools/durable_github_locator_cache.py \
  --cache-root /path/outside/repo/pathweave-private-locator-cache

# Mocked GitHub tree/blob and staging tests (no real token needed):
python3 control/tools/test_durable_github_locator_cache.py
```

Repeated invocations use the locally persisted `durable_last_staged_preview.json` pointer to locate the previous preview. If the pointer is tampered with or its sources/indexes are missing or invalid, the refresh refuses to proceed. The tool never edits active numbered source Markdown or the live branch registry, and never sends a GitHub write request.

## Failure and concurrency tests

- Chain two simulated commits from different source domains and prove that the second rebuild compares against the first **durably cached** commit.
- Verify source and index SHA hashes, private filesystem permissions, exact original numbered-document paths and manifest non-authority status.
- Reject corrupted source blobs, altered index bytes, forged active pointers, changed/missing refs, permissive cache roots and output beneath the canonical repo.
- Reject two concurrent writers, including a second **process**, via a nonblocking POSIX file lock.
- A HEAD change during GitHub reads or after staging preserves the previous pointer. A partially staged *complete* snapshot can later be verified and promoted only to another **historical preview pointer**.
- Unchanged HEAD avoids new Git blobs/index writes; unrelated HEAD changes leave index data reusable but invalidate route caches.

## Remaining blockers

- The stand-alone Python network transport still needs a secure credentialed integration run. Mocked API tests and the connected GitHub tool's live tree inspection are distinct.
- There is **no production live RP integration**, no distributed multi-host lock, no source-store garbage collection, no tokenized full-cost profiling, and no verified answer relevance or cross-character disclosure test. Private cache lifecycle/backups must be reviewed before deployment.
- **26 nonappend semantic review groups and 116 mixed-section groups remain open.** No canon authority cutover, index activation or physical sharding is justified by this milestone.

**Next:** run authenticated non-mutating integration checks in a protected runner, add durable cache lifecycle and safe retention policy, and evaluate real callback/provenance/knowledge-boundary retrieval with full cold/hot end-to-end tracing rather than modeled content bytes alone.
