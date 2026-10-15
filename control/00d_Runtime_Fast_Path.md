# Pathweave — Runtime Fast Path

**Purpose:** reduce GitHub retrieval latency and continuity drift without weakening canon authority. This is an execution aid under `00b_Project_Instructions_and_Session_Rules.md`; if anything here conflicts with `00b`, `00b` wins.

## 1. One-SHA read transaction

For startup, refresh, callback grounding, and canon maintenance, resolve `main` once and pin that commit as the read transaction SHA. Read all mutable routing/state material from that exact SHA. Do not repeatedly resolve `main` between reads.

A normal ASCENDANT startup therefore uses one pinned SHA for:

1. `control/branch_registry.yaml`
2. `canons/ASCENDANT/00_CURRENT_STATE.md`
3. `canons/ASCENDANT/11_LIVE_SESSION_LEDGER.md`
4. `canons/ASCENDANT/07_Rules_and_System_Mechanics.md`
5. `canons/ASCENDANT/07a_Communication_and_Knowledge_Invariants.md`
6. only the relevant authority/mirror files needed by the opening scene

`control/00_README_INDEX.md` remains the entrypoint, but once its routing rules are known it does not need to be repeatedly reopened during the same pinned transaction.

## 2. Targeted retrieval instead of archive scanning

Do not scan large transcript files, chapter archives, or whole character/reference directories when a stable index can route directly to the needed evidence.

Preferred lookup order for an older callback:

1. current authority/PENDING ledger for present truth;
2. `reference/transcript_callback_index/00_TRANSCRIPT_CALLBACK_INDEX.md` for semantic routing;
3. stable `TX-*` package ID in `transcripts/packages.yaml`;
4. that package's `manifest.yaml`;
5. the smallest listed shard or adjacent shard set containing the callback;
6. legacy archive paths only when the package/index cannot answer the provenance question.

For current characters, use the relevant dedicated sheet as a fast locator, then check higher-authority files only for facts that matter to the reply. A mirror never overrides authority.

## 3. Read only what the scene can use

Fresh-session startup still obeys `00b`, but “relevant canon” is intentionally targeted. Do not eagerly load unrelated characters, historical chapters, corporate dossiers, old transcript packages, or resolved threads merely because they exist.

Expand retrieval when the scene introduces a callback, named entity, mechanical claim, relationship fact, hidden-knowledge question, or other continuity-sensitive detail.

This keeps startup small while preserving aggressive re-grounding exactly where it matters.

## 4. Immutable transcript packages are cache-safe

A transcript package marked `status: immutable` may be treated as content-addressed evidence for the life of the pinned commit. Use its manifest shard map and recorded blob/SHA-256 metadata instead of reopening every shard to rediscover boundaries.

Do not trust a filename alone. Stable identity is the package ID plus manifest entry. If package metadata and repository bytes disagree, stop and report the integrity conflict rather than silently using either version.

## 5. Callback index is a router, never evidence authority

The callback index exists to make retrieval fast. It may answer **where to look**, but not replace the cited transcript or current canon for a continuity-sensitive claim.

For ordinary low-risk banter, a callback-index hit plus current state may be enough to decide that a source check is unnecessary. Before exact quotes, promises, consent/boundary callbacks, hidden-knowledge claims, relationship changes, mechanics, equipment, or retcons, reopen the cited source/authority.

## 6. Write fast path with lease safety

Every persistent write still follows `00b` transaction rules:

1. resolve current `main` as `WRITE_BASE_SHA`;
2. if it differs from the last grounding/write base, reread every mutable target that will be changed;
3. prepare all independent file contents against that one base;
4. prefer one Git tree/commit transaction when multiple independent files belong to the same logical maintenance operation;
5. update `main` with an expected-head/lease check rather than force-moving it;
6. reread the changed routing/state/authority files after the commit and verify the intended content;
7. if the lease fails, do not retry blindly — fetch the new head, reconcile, rebuild, and verify.

Sequential contents-API commits remain acceptable when a single transaction is impractical, but each subsequent write must use the new verified head and current blob SHA.

## 7. Verification tiers

Use the lightest verification that is still safe:

- **Reference-only/index write:** reread the changed file and confirm route/coverage markers.
- **Transcript package import:** verify manifest, package registry/index routing, shard presence, and supplied/derived integrity metadata; preserve source bytes and gaps exactly.
- **Checkpoint:** verify current state, ledger PENDING entry, and transcript coverage/receipt.
- **Sync/authority merge:** verify every changed authority target before marking the corresponding ledger item MERGED; then verify affected mirrors.
- **Router/control change:** verify `branch_registry.yaml` or the changed control file and confirm `main` points at the resulting commit.

Never substitute a successful API response for content verification when `00b` requires rereading.

## 8. Gap repair behavior

When an exact source later repairs a GAP:

1. import it as immutable `TX-*` evidence;
2. mark the structured GAP record resolved with the repairing package ID and exact repaired scope;
3. update transcript routing/indexes and callback routing;
4. preserve the old GAP/receipt as historical provenance rather than deleting it;
5. do **not** automatically mark old PENDING canon work MERGED — reconciliation into authority files remains a separate sync step.

This prevents the common failure mode where source recovery is mistaken for completed canon synchronization.

## 9. Session-local reuse

Within one pinned grounding transaction, reuse already-read immutable manifests, rules, and unchanged authority passages instead of fetching them again. Re-read when:

- `main` deliberately changes for a write/refresh;
- the relevant file is mutable and may have changed;
- a contradiction appears;
- the scene crosses a major location/character/continuity boundary;
- the normal 15–20-exchange re-grounding cadence calls for it.

The goal is fewer redundant calls, not weaker grounding.

## 10. Failure defaults

If a fast route fails, fall back safely:

- missing callback hit → search the stable package/index layer;
- missing package route → inspect transcript index/legacy compatibility path;
- ambiguous source boundary → preserve uncertainty;
- moved `main` during write → reconcile from new head;
- integrity mismatch → stop and report it;
- unavailable live GitHub → do not resume or mutate persistent roleplay.

**Shorthand:** pin once, route narrowly, fetch the smallest authoritative source, write with a lease, verify what changed.