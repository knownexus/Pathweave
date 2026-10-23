# Continuity regression tests

These tests turn observed Pathweave drift into permanent executable checks.

Coverage currently includes identity/personhood and scoped aliases, PENDING classification, character/relationship bundles, conservative tri-state knowledge, targeted knowledge evidence, callback routing/guards, immutable transcript evidence with manifest-hash verification, current-vs-snapshot mechanics, independent draft annotation, deterministic player-agency and continuity validation, evidence-fed regeneration, semantic critic JSON parsing, and generation orchestration.

The independent-annotation regressions prove that a generator cannot bypass hard validation by omitting a dangerous claim from its own sidecar. Knowledge annotations must carry a human retrieval query; when no existing fact ID is known, the parser derives a stable synthetic `KQ-*` ID rather than trusting a model-invented identifier.

Knowledge-retrieval regressions enforce the key boundary: semantically equivalent queries may resolve through an already-explicit `KnowledgeAssertion`, explicit unknown remains unknown, unrelated facts stay unresolved, and even hash-verified transcript evidence cannot automatically grant character knowledge. Generation regressions verify that a resolved `KNOWN` fact is injected into the retry context, a resolved `UNKNOWN` fact becomes a deterministic leak block, and unresolved evidence emits no draft.

Callback regressions likewise prove that candidate/model output cannot self-certify exact-source verification; only runtime-registered, hash-verified evidence can satisfy the deterministic gate.

`cases/historical_drift.json` is the initial machine-readable regression corpus. It captures known-information re-asks (including Phill's fox association), Academy cover/person substitution, Jake and Caleb caricature, Umbra relationship-familiarity regression, and private-knowledge leakage. These are evaluation specifications, not a new canon layer.
