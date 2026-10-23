# Continuity regression tests

These tests turn observed Pathweave drift into permanent executable checks.

Coverage currently includes identity/personhood and scoped aliases, PENDING classification, character/relationship bundles, conservative knowledge state, callback routing/guards, immutable transcript evidence with manifest-hash verification, current-vs-snapshot mechanics, deterministic player-agency and continuity validation, evidence-fed regeneration, semantic critic JSON parsing, and generation orchestration.

`cases/historical_drift.json` is the initial machine-readable regression corpus. It captures the failure families that motivated this runtime: known-information re-asks (including Phill's fox association), Academy cover/person substitution, Jake and Caleb caricature, Umbra relationship-familiarity regression, and private-knowledge leakage. These are evaluation specifications, not a new canon layer; their authority hints point back to live control/canon sources.

Later work should execute those cases against real candidate generator/critic configurations and record pass rates rather than merely validating the corpus schema.
