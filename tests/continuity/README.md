# Continuity regression tests

These tests turn observed Pathweave drift into permanent executable checks.

Coverage currently includes:

- recurring-character discovery from the maintained character-sheet index;
- global shorthand versus scene-scoped cover aliases (`Jake`/`Charlie` etc.);
- projection/personhood resolution and current-scene participant canonicalization;
- PENDING story-delta classification versus coverage/maintenance state;
- provenance-bearing character bundles and anti-drift constraints;
- relationship routing using current identity labels;
- `KNOWN` / `UNKNOWN` / `UNRESOLVED` knowledge state;
- callback/provenance routing, exact-source requirements and knowledge guards;
- current-vs-snapshot stat-sheet mechanics;
- deterministic blocking of wrong identities, explicit knowledge leaks, stale/wrong mechanics and protected assistant-generated Phill choices;
- retrieval requests for unresolved knowledge or sensitive unverified callbacks;
- bounded regeneration after deterministic or semantic failures;
- fail-closed `NEEDS_RETRIEVAL` outcomes that never expose the draft;
- semantic critic rewrites for categories such as caricature/relationship drift;
- runtime receipts containing hashes and issue metadata rather than candidate prose.

Later regressions should use real historical drift cases for known-information re-asks, character caricature and relationship regression, then exercise the exact-evidence resolver and full live adapter.
