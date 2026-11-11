# Phase 4e — authenticated GitHub tree reads and atomic local preview

**This is a non-authoritative research tool, not an RP router.** Do not merge its generated indexes into active control files or canon. All canonical sources remain the original numbered `canons/ASCENDANT/` files on GitHub `main`.

The new `control/tools/github_pinned_locator_refresh.py` uses only GitHub's **read-only REST Git API** and an environment-supplied authentication token (`GH_TOKEN` preferred, otherwise `GITHUB_TOKEN`). Its HTTP code is standard-library Python and never sends the token to an arbitrary host. The repo/API host is fixed to `knownexus/Pathweave` at `https://api.github.com`.

## Commit-pinned read transaction

1. Resolve `refs/heads/main` to a SHA. Confirm the JSON ref is exactly `refs/heads/main`, not a lookalike branch.
2. Fetch the Git commit **by immutable SHA**, extract its root tree SHA.
3. Traverse **three non-recursive exact tree paths**: root → `canons` → `ASCENDANT`. Reject truncated, malformed or mismatched tree responses, unsafe path components, missing/duplicate entries or the wrong entry type.
4. Read seven exact Markdown-file Git blob SHAs from that **same commit tree**, without using moving `main` path URLs. Every tracked file must be a blob. Deletion, rename and source loss all fail closed.
5. Compare those seven blobs with the previous validated snapshot. Fetch **only changed blobs** from `/git/blobs/<sha>`. Decode GitHub's base64, validate declared byte size and recompute Git blob SHA from the *actual bytes* before accepting strict UTF-8 source. No source is reconstructed from a heading index or inferred from another ref.
6. Fetch `main` HEAD again and require the *same* SHA before building. If it moved, reject rather than silently mixing revisions.
7. Build the two changed-domain v2 locator indexes from the Phase 4d algorithm, reusing physical index byte strings of unchanged domains. **All seven commit-scoped live-route caches must still be invalidated** after a new commit.
8. For local publication only: stage and reread the 14 part files plus manifest in a **temporary directory outside the repository**, check `main` again after staging and immediately before pointer replacement, rename staging to a new immutable `snapshots/<sha>/` path, and atomically replace `last_built_preview.json`. Publication is blocked if either extra HEAD check sees a move. Indexes and pointer are **always** marked `preview_only`, `actionable_routes: false`.

The resulting pointer is historical state; **a HEAD check at publication is not a perpetual lease**. Any future lookup must check live GitHub `main` again before using a saved route. There remains a final check-to-publish race inherent to any remote mutable ref; therefore pointer state never licenses a route and cannot be treated as a lock. This work has no active route-serving API.

## Usage

Requires a repo checkout containing the **frozen preview** input files and an authenticated token with read access to the private repository:

```bash
export GH_TOKEN="YOUR_AUTHENTICATED_TOKEN"

# Inspect live GitHub main and its pinned source tree without saving files.
python3 control/tools/github_pinned_locator_refresh.py inspect

# Stage only if live main moved beyond the frozen observed SHA.
# Writes a new local directory OUTSIDE the checkout, not to GitHub.
python3 control/tools/github_pinned_locator_refresh.py stage \
  --cache-root /tmp/pathweave-locator-cache

# Optional fail-closed expected-head check:
python3 control/tools/github_pinned_locator_refresh.py inspect \
  --expected-main-sha 15ee59d84228d381ba65e796758bf12a8d0b0df3

# Run fake-transport race, tree and blob integrity tests (no real token):
python3 control/tools/test_github_pinned_locator_refresh.py
```

Avoid putting real tokens in shell history, logs or a document. Use an injected environment secret from a secure local runner. The CLI starts from the earlier frozen Phase 4 seed; it rebuilds **one hop** from that observed snapshot, and does not maintain an automatic durable multi-hop source cache. The `inspect` command can check actual head/tree without changes; a matching old head yields `ALREADY_PINNED` and `stage` does not publish anything.

## Verification coverage and measured boundaries

- The connector's live GitHub reads verified the actual observed commit/tree shape at `15ee59d84228d381ba65e796758bf12a8d0b0df3`: one Git commit and the root, `canons` and `ASCENDANT` trees; all seven required blob entries were present. This **checks API response shape**, not an end-to-end authenticated execution of the new Python HTTP client.
- The CI suite uses a deterministic fake transport at the HTTP JSON boundary and synthetic in-memory changed sources. It tests: unchanged main; unrelated main commit; a single changed stat blob; a heading shifting from line 426 → 427; main moving during blob retrieval; main moving after staging; missing/deleted/wrong-type paths; truncated trees; forged/corrupt Git blob content; missing token; output overwrite/repository-path refusal; immutable 15-file staging and atomic pointer readback.
- No actual production latency, network/call-cost, GitHub auth/permissions against the user's token, retries or intermittent outages are measured. Tests do not assert real HTTP integration ran in CI.
- Even with source SHA verification, current mechanics, PENDING ledger overrides, retcons, relationship knowledge and transcript provenance remain separate review gates.

## What remains before any deployment

A runner that persists cache across executions, authenticates and pins a **fresh current** GitHub head for *each* read transaction, handles concurrent refresh workers and remote ref races, and integrates fallback/provenance/knowledge gates in a real measured RP query. Also complete the outstanding 26 nonappend and 116 mixed-section semantic reviews. Physical authority sharding remains **NO-GO for retrieval savings** on the current benchmark evidence.

## Phase 4f durable overlay

[The durable cache wrapper](../durable_locator_preview/README.md) layers a private source-blob store and POSIX exclusive refresh lock over this phase's read-only pinned GitHub tree client. Unlike the Phase 4e one-shot `stage` command, repeated invocations can rebuild from the **most recently cached verified snapshot** and keep prior immutable preview bundles. Every cache pointer remains non-authoritative and requires fresh HEAD/authority checks before any future use; live HTTP credentials still have not been exercised by this branch's CI.
