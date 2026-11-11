# Phase 4d — incremental source-locator rebuild (engineering staging only)

**Do not merge this onto live `main` as an authority router.** The existing numbered `canons/ASCENDANT/` files, PENDING ledger, current state, 07a knowledge rules, transcript callbacks, and GitHub `main` remain the source of truth. These are proposed *navigation indexes*, not facts, transcript evidence, approvals, or rights to disclose a secret.

## Why a new layout?

The Phase 4a heading indexes each contain the observed main commit. Phase 4b's 15,750-byte body index combines every domain into one file. Both therefore require whole-index rewrites when `main` advances, even when only one of seven numbered canon files changed.

The **v2 staging layout** separates the content from the commit ref: for each of seven domains, it constructs two compact Git-content-addressed JSON files, `headings/<domain>.json` and `body/<domain>.json`. Each records the exact source **Git blob SHA**, source path, line count, literal heading hierarchy or the 26 curated exact-term postings, and `preview_only` / `actionable_routes: false`. The manifest separately pins the *claimed* candidate commit SHA and every source/index blob SHA.

### Simulated-update results expected by the tests

| Change between two claimed main commits | Regenerated index blobs | Reused index blobs | Runtime route caches invalidated |
|---|---:|---:|---|
| Only Phill's stat sheet changes | 2 | 12 | All seven domains |
| Next, only current state changes | 2 | 12 | All seven domains |
| No tracked source changes (unrelated main commit) | 0 | 14 | All seven domains |

A regression inserts a **synthetic** heading before the current Divine racial-skill section and verifies that its canonical line number shifts from 426 to 427, with the relevant body postings refreshed. Other domains' two index byte strings are reused without editing. The second simulated commit changes another domain only. **No synthetic content is committed to numbered canon.**

The cache rule is deliberately stricter than blob reuse: a physically identical index may be reused as data, but an old `main`-scoped source route is never accepted after the commit changes without independently rechecking the new head and the source tree. A cached SHA is not a freshness check.

## Offline staging commands

`rebuild_canon_locator_preview.py` is a **pure local staging builder**, not a live GitHub client, registry modifier or source-file editor.

```bash
# Generate all fourteen initial v2 index blobs from the frozen, SHA-verified baseline:
python3 control/tools/rebuild_canon_locator_preview.py seed \
  --output-dir /tmp/pathweave-locator-baseline

# Example one-hop candidate staging: use an actual newly pinned GitHub main SHA.
# source-receipt.json MUST list all seven domain -> Git blob SHA values from
# the exact same GitHub commit tree. Supply changed source markdown files under
# /tmp/pathweave-candidate-source/canons/ASCENDANT/<filename>.
python3 control/tools/rebuild_canon_locator_preview.py candidate \
  --candidate-main-sha REPLACE_WITH_FRESH_COMMIT_SHA \
  --receipt-json /tmp/source-receipt.json \
  --changed-source-dir /tmp/pathweave-candidate-source \
  --output-dir /tmp/pathweave-locator-candidate

# Run the safety/byte-reuse and shifted-line fixture tests:
python3 control/tools/test_rebuild_canon_locator_preview.py
```

Receipt shape:

```json
{
  "current_state": "<git blob SHA>",
  "character_bible": "<git blob SHA>",
  "phill_stats": "<git blob SHA>",
  "relationship_map": "<git blob SHA>",
  "mechanics_reference": "<git blob SHA>",
  "world_glossary": "<git blob SHA>",
  "live_ledger": "<git blob SHA>"
}
```

For a real candidate, retrieve every source blob SHA **from one authenticated GitHub tree at the same pinned main SHA**, not a mixture of refs. For each changed blob, fetch its exact Markdown bytes; the staging builder recomputes the Git blob SHA and refuses mismatched bytes or missing changed files. An unchanged blob reuses the prior headings and body index bytes. The CLI currently starts from the frozen baseline and stages **one newer snapshot**; the Python `rebuild()` API can chain multiple snapshots in memory. Durable, unattended multi-commit refresh and authenticated head/tree fetching are **not yet implemented**.

Output writes are restricted to **new paths outside the Pathweave repository** and verified via immediate Git blob rereads. Existing output directories are refused. In-memory source text is not saved to the index bundle.

## Critical security/authority limitations

1. **The tool cannot authenticate the external commit claim.** A caller could pass an invented 40-hex-character SHA and matching fabricated receipt/source bytes. For that reason generated files always say `freshness_verified_by_tool: false`, `actionable_routes: false`, `cutover_status: BLOCKED`, and `preview_only`.
2. **No live route-serving API.** Never use output line ranges in RP without an independently verified current `main`, matched source blob/tree, current state/PENDING checks, stat/relationship knowledge priority, and relevant source/transcript evidence.
3. **No semantic reconciliation.** The 26 nonappend edit-group reviews, 116 mixed-section owner reviews, other main drift and hidden-knowledge checks remain unresolved.
4. **No measured production savings.** Only source-byte reuse and regeneration counts are proven. This tool does not benchmark network latency, auth retries, actual API costs/tokens, long-session cache lifetime or complete fallback paths.
5. **No story writes.** No source file, state/ledger, branch registry, transcript, active startup/sync command or reference mirror changes.

## Further gates

Connect the planner to a verified GitHub head/tree fetch and a durable source-content cache, make refreshed manifests atomically observable, and test one-SHA checkout/refresh races, deleted or renamed files, no-review approvals, source-level provenance, PENDING and character-knowledge requirements. Only after that should there be any question of adding a *non-authoritative* live locator to the regular fast path, and even then do not physically shard numbered authority for mere payload savings.

## Phase 4e verified-read staging extension

The separate [GitHub-pinned refresh implementation](../github_pinned_locator_preview/README.md) uses the Phase 4d v2 content-addressed parts behind authenticated GitHub tree and blob reads. It adds two HEAD checks during read and two during local staging, rejects moving main and malformed blobs, then atomically publishes **only a local preview pointer**. It still does not activate Pathweave runtime routing. The prior Phase 4d builder's externally supplied SHA limitation remains true for direct `candidate` invocation; use the new authenticated-read wrapper when a real source-tree receipt is required.
