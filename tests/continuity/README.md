# Continuity regression tests

These tests turn observed Pathweave drift into permanent executable checks.

Coverage currently includes:

- recurring-character discovery from the maintained character-sheet index;
- global shorthand versus scene-scoped cover aliases (`Jake`/`Charlie` etc.);
- projection/personhood resolution;
- current-scene participant canonicalization outside as well as inside Academy scenes;
- PENDING story-delta classification versus coverage/maintenance state;
- provenance-bearing character bundles and anti-drift constraints;
- relationship routing using current identity labels;
- `KNOWN` / `UNKNOWN` / `UNRESOLVED` knowledge state;
- callback/provenance routing, exact-source requirements and knowledge guards;
- current-vs-snapshot stat-sheet mechanics;
- deterministic blocking of wrong identities, explicit knowledge leaks, stale/wrong mechanics and protected assistant-generated Phill choices;
- retrieval requests for unresolved knowledge or sensitive unverified callbacks.

Later regressions should cover semantic character caricature, relationship regression, repeated already-known questions, and the full generation/regeneration loop.
