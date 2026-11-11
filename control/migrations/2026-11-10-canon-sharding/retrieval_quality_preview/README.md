# Phase 4g — pinned retrieval quality and provenance audit (NO-GO)

**Engineering verdict: NO-GO for runtime adoption.** Phase 4g found a real subject-mismatch in the already-pinned 20-question Phase 4c suite. All of the following are navigation and source-integrity tests only. No story answers, intimacy/consent decisions, character knowledge, mechanical facts, or relationship updates are authorized.

The live authoritative source remains GitHub `main` at the time of each RP lookup, routed by `control/branch_registry.yaml`. This report documents a historical snapshot of `15ee59d84228d381ba65e796758bf12a8d0b0df3`, not a continuously updated source.

## Independent connected GitHub checks

At that exact pinned commit we reread **all eight** unique line windows identified by the Phase 4c fixture. Every source path and Git blob SHA matched the numbered GitHub files. Across the eight responses, GitHub's line-range connector delivered **7,407 UTF-8 content bytes**, whereas the offline model counted **7,415 bytes** because it included the final newline in each of the eight local source slices.

**High-value correctness finding:** `mira_baking_section` was previously counted among eight uniquely located routes because a literal `baking` match appears in `01_Character_Bible.md`. Its heading, however, is **“Phill — cooking and baking history.”** It is **not** the source for the question about Mira's baking incidents. Exact Git lines plus correct Git hashes are insufficient to establish relevance or subject ownership.

The proper discovery path is the dedicated **`canons/ASCENDANT/reference/Mira_Baking_Incidents_and_Domestic_Kitchen_Callbacks.md`**, Git blob `8792d80d...`, which points to immutable transcript package **`TX-ASC-20261018-004`**, manifest `93dc1e9a...`, and `shard-001_messages-0001-0041.md`, blob `0a8ba164...`. We independently opened the relevant reference, package manifest and transcript-shard header via connected GitHub. The package manifest reports `status: immutable`, `canon_effect: evidence_only` and 41 message ordinals. **The current audit does not adjudicate the actual transcript messages, character permissions or knowledge**; these remain mandatory follow-up reads/checks.

## Corrected interpretation of the historical 20-case fixture

| Outcome after the Phase 4g quality check | Cases | Permission to answer |
|---|---:|---|
| Source window/Git blob exact; **semantic relevance still unreviewed** | **7** | None |
| Exact lexical hit but **wrong subject: reject and reroute** | **1** | None |
| Ambiguous literal matches | **5** | None |
| Deferred provenance/source searches or knowledge-boundary checks | **7** | None |
| **Total** | **20** | **0** |

These are **hand-authored, literal-anchor-and-source-domain-supplied fixtures**. There is **one confirmed error**, not a measured 12.5% production error rate; the other seven unique matches remain *unreviewed* for semantic correctness. The existing Phase 4c benchmark is retained as historical **lexical routing** evidence only; its eight “successes” must not be reinterpreted as eight relevant sources.

## Pinned source and policy receipts

`pinned_github_read_receipt.json` records:

- All eight observed line ranges, canonical paths, Git source blobs, connector-response UTF-8 content bytes and conservative `UNREVIEWED` / `REJECT_WRONG_SUBJECT` classifications.
- Twenty-two source path/blob SHA/size receipts from the **same main commit's Git tree**. The path set includes `control/00b`, `control/branch_registry.yaml`, current state, PENDING ledger, both stat sheets, Character Bible, relationships, `07` and `07a`, retcons, provenance, callback index, knowledge-boundary index, transcript index/packages and the dedicated Mira callback/package/shard.
- The correct paths for callback evidence are **`canons/ASCENDANT/reference/`**, not the unrelated repository-root `reference/` tree.
- Pinned file sizes are immutable Git-tree metadata. Other than the explicitly noted connected GitHub reads, **the policy source contents are not fetched, interpreted, or reviewed by the CI audit**.

The validator in `control/tools/audit_pinned_retrieval_quality.py` reconstructs and SHA-checks all seven numbered source texts from existing validated Phase 3 overlays, reruns the Phase 4c route fixture, verifies all eight source-window anchors/bytes, independently compares their exact source Git hashes, insists that the wrong-subject route stays rejected, and maps every required knowledge/mechanics/provenance condition to the correct pinned path. An unsupported or missing SHA/route, altered policy receipt, changed fixture or wrong `main` pin **fails closed**. It never returns source prose or an answer.

## Why the byte comparison matters

For the eight connected line windows:

| Retrieval representation | UTF-8 source content |
|---|---:|
| Eight targeted GitHub connector line reads — **observed** | **7,407 B** |
| Six distinct numbered Git blob files if fetched in full — **derived from pinned Git tree sizes, not fetched** | **722,961 B** |
| Full-blob-to-targeted-window size ratio | **97.60×** |
| Union of 22 policy/evidence blob sizes — **metadata only, not fetched** | **1,324,006 B** |

The first comparison is **source payload only**. It excludes eight response wrappers, the Git HEAD check, index and manifest discovery, hash/validation work, network latency, tokenizer overhead, tool calls to find a relevant topic, missed query fallback, the dedicated transcript read, and downstream privacy/knowledge reviews. Full Git blob retrieval is *one possible API implementation*, **not** a proven minimal safe fallback or a measured API transfer. Actual end-to-end savings are unproven and semantic correctness is demonstrably incomplete.

## Running the offline checks

```bash
python3 control/tools/test_audit_pinned_retrieval_quality.py
```

Do **not** pass the historical hardcoded SHA to the CLI and treat that as a freshly verified `main`. The tests deliberately audit a historical snapshot; real use must independently pin GitHub `main` and refuse a mismatch. Without a current SHA, the CLI blocks all routes:

```bash
python3 control/tools/audit_pinned_retrieval_quality.py --summary
```

The return code is 2 for a stale/unverified head. With an independently checked matching live GitHub SHA, it can produce a **historical preview receipt only**, still marked `actionable_routes: false`.

## Remaining gates

1. Produce independently judged **subject/relevance** labels for realistic unlabeled queries, not manually preselected source domains and literal anchors. Test false positives, synonyms, body-only mentions, cross-character attribution, retcons and source supersession.
2. Implement real end-to-end provenance navigation for all seven deferred cases: callback index → manifest → immutable package shard → actual messages and participant scope, never evidence by route alone.
3. Verify PENDING ledger/current-stat priority, 07a and character knowledge boundaries **on the exact current GitHub SHA**. Record failures and default unknown knowledge to unknown.
4. Obtain credentialed, non-mutating integration results for the standalone Python GitHub client in a protected runner, plus actual tool call counts, wall latency, bytes and model tokens with cold/warm cache.
5. Resolve the 26 nonappend semantic and 116 mixed-ownership review cases before any promotion. Physical numbered-canon sharding remains NO-GO for retrieval-payload savings.

**No main edits, branch-registry changes, RP scene advancement or authority cutover are part of this phase.**

## Phase 4h selected callback proof

The [Phase 4h transcript provenance verifier](../callback_evidence_preview/README.md) follows the known rejected “Mira baking” lexical route through the dedicated reference, reverse-provenance and callback index to immutable `TX-ASC-20261018-004` shard 001. It verifies Git SHA and SHA-256, actual 41-message boundaries and author roles, then checks nine hand-selected evidence anchors and five explicit non-inference restrictions. This is a **source-adjudicated** single-callback proof, not a blind query benchmark, and it never grants character knowledge or converts the original wrong-source match into a success.
