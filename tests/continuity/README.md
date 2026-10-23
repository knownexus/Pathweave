# Continuity regression tests

These tests turn observed Pathweave drift into permanent executable checks.

Coverage currently includes identity/personhood and scoped aliases, PENDING classification, character/relationship bundles, conservative knowledge state, callback routing/guards, immutable transcript evidence with manifest-hash verification, current-vs-snapshot mechanics, deterministic player-agency and continuity validation, semantic rewrite hooks, and generation orchestration.

The generation suite specifically verifies that exact-source callback requirements can self-resolve: the first draft requests retrieval, a verified `EvidencePacket` is supplied to the next attempt, and the callback becomes deterministically verified without trusting the generator to merely claim it checked the source. Non-callback unresolved knowledge remains fail-closed and emits no draft.

Later regressions should use real historical drift cases for known-information re-asks, character caricature and relationship regression, then exercise specialized knowledge retrieval and the live model adapter.
