# Phase 4h — one complete immutable callback proof, not live RP authority

**Status: NON-AUTHORITATIVE / NO-GO for a general runtime router.**

This milestone does not physically shard any numbered canon or write to live `main`. It stress-tests a concrete false-positive exposed by Phase 4g: the 4c lexical lookup for “Mira baking” resolved to **Phill's** personal cooking/baking history. For the actual Mira baking callback, the canonical evidence router is `REF-ASC-MIRA-BAKING-001` under `canons/ASCENDANT/reference/`, which leads to a specific immutable transcript package.

## Provenance path validated by source bytes

At observed `main` SHA `15ee59d84228d381ba65e796758bf12a8d0b0df3`:

1. Focused reference `Mira_Baking_Incidents_and_Domestic_Kitchen_Callbacks.md`, Git blob `8792d80d...`, labels itself a callback/provenance router, not new canon authority. It explicitly names `TX-ASC-20261018-004` and retained-visible message ordinals **0016–0019**.
2. ASCENDANT reverse-provenance map, top-level transcript callback index, and chunk **033** all route to the same indexed incident and source package. The package registry contains the same TX ID.
3. Package manifest `TX-ASC-20261018-004/manifest.yaml`, Git blob `93dc1e9a...`, states `status: immutable`, `canon_effect: evidence_only`, one shard with **41** retained-visible messages (0001–0041), Git blob `0a8ba164...`, **24,959 bytes**, SHA-256 `2f1cd930f6c9638e981b7b2defb7e01f2de37d62daac2fe717e24bcf2c1b1c58`.
4. The full shard source is read from the checked-out repo, checked against both its exact Git blob SHA and the manifest's SHA-256 and parsed at `### USER` / `### ASSISTANT` boundaries to establish **41 message ordinals** (20 USER, 21 ASSISTANT), with no reconstruction of missing text.
5. Nine selected source assertions locate phrasing in messages 16–24. **USER** lines identify Phill's statements about the aftermath and being away hunting; **ASSISTANT** lines contain the later in-scene Mira reaction and egg exchange. The source is evidence of the retained exchange, not a claim that every narrated participant remembers all the source or that the incident's causal steps are known.
6. Five negative precision guards require the dedicated reference's explicit non-inference language: no literal explosion, no sentient flour or abnormal egg mechanics, no invented date, and no invented causal sequence of mistakes.
7. Knowledge boundaries require the pinned `07a` invariant and the ASCENDANT callback-knowledge index. The story was recounted in a later gathering, which is different from **witnessing the original baking**; Phill explicitly says he saw the aftermath, not the baking process. **No character outside an established audience is assigned knowledge**, and no consent is inferred.

`control/tools/verify_baking_callback_provenance.py` executes those assertions, while `control/tools/test_verify_baking_callback_provenance.py` guards the stored message roles, source ordinals, subject distinction and fail-closed behavior under source/manifest tampering and changed Git ref.

## Narrow scorecard

| Evidence gate | Expected result |
|---|---|
| Wrong-subject literal baking heading | Rejected |
| Correct dedicated reference + source package chain | 9 SHA-verified source files, including callback/knowledge indexes |
| Immutable package messages | 41 ordinals; 20 player, 21 assistant |
| Source-specific positive phrase probes | 9 anchors across message ordinals 16–24 |
| Unsupported literal/causal claims | 5 explicitly blocked |
| Automated story answers or knowledge grants | **0** |
| Full core source bytes, reference + manifest + shard | **33,142 B** |
| All nine source-file bytes in this offline evidence verification | **169,866 B** |

This complete source validation costs much more than the **520-byte** wrong-source excerpt, which is precisely the point: tiny retrieval is not useful when it retrieves the wrong subject. A production implementation might instead use an immutable manifest's content digest and then fetch the relevant smaller line range; the cost and correctness of that optimization have **not** been benchmarked. These bytes are local checked-in source sizes, **not API transfer measurements**.

## Limitations

This is **one purposefully selected real callback**, not independent blinded relevance annotation of hundreds of naturally phrased RP queries, not a statistically meaningful ranking evaluation, and not a proof of end-to-end search accuracy. The nine phrase probes are source-adjudicated and manually selected. Even an exact utterance in a transcript remains subject to current authority, PENDING changes, retcons, speaker/source distinction, participant access, later knowledge changes and downstream system instructions.

No standalone Python GitHub token was tested. The source blobs were identified with the **connected GitHub tool** and revalidated against the checked-in immutable source bytes by tests; the CLI itself cannot prove that a caller supplied the latest live HEAD, so it always says `preview_only` and `actionable_routes: false`.

## Verification

```bash
python3 control/tools/test_verify_baking_callback_provenance.py

# Blocks without a matching, externally verified live GitHub SHA:
python3 control/tools/verify_baking_callback_provenance.py --summary

# Historical snapshot inspection only; still never grants an RP answer:
python3 control/tools/verify_baking_callback_provenance.py \
  --live-main-sha 15ee59d84228d381ba65e796758bf12a8d0b0df3 --summary
```

For an actual story query, perform the fresh, same-SHA startup/read transaction and check current state, PENDING ledger, stat and relationship priority, 07a, exact participant context and any newer retcon. A historical successful test receipt must not bypass any of those checks.

## Next work / adoption gates

1. Obtain *blinded, external or independently adjudicated* relevant-source annotations on real user questions, including subject-swap negatives and open-world “none of the above” cases. Measure precision, recall, abandonment and search fallback bytes/calls.
2. Expand full provenance-and-witness/knowledge gate beyond this one callback, especially multi-package shared events, private exchanges, retcons and Vex channel visibility.
3. Test the Python read-only HTTP client with a protected live private-repo token and collect genuine network latency/calls/token usage under cold and warm caching.
4. Address still-open semantic queues (26 nonappend review groups, 116 mixed-section ownership groups) before any authority cutover. Physical sharding remains **NO-GO** as a mere payload optimization.

**Neither the live branch registry nor current state/ledger, transcripts, numbered canon or RP scene has been edited.**

## Phase 4i wider retrieval stress-test

A separate [30-question, 712-candidate source-relevance benchmark](../relevance_benchmark/README.md) now exposes the Mira/Phill baking source confusion alongside identity, stats, privacy, mechanics and open-world unknowns. Queries never contain heading/source hints and labels are not accessed until after lexical ranking, but **manual source adjudication by the benchmark author is not an independent blind annotation**. The selected provenance-chain proof above remains valid as a narrow source check, not evidence of general query-retrieval accuracy.

## CI source-fixture availability correction

The Phase 4h Python test initially failed because the isolated optimisation branch does not itself contain nine newer ASCENDANT reference/transcript files. This did **not** mean the canonical files were absent from `main`. The corrected harness reads these files from the **exact Git object database at the historical observed main commit**, after CI fetches that commit; every source is SHA verified. The transcript package's indented `parts` metadata is now parsed correctly as well. The new read helper never mutates numbered story canon or assumes a cached commit is a live freshness lease.
