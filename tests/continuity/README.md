# Continuity regression tests

These tests turn observed Pathweave drift into permanent executable checks.

The initial suite focuses on deterministic identity handling because alias and
personhood errors have repeatedly cascaded into relationship/personality drift.

Current cases verify that:

- Academy cover names are the same people as their real identities;
- cover aliases are scoped rather than globally replacing unrelated names;
- a non-independent projection resolves to its origin person;
- current-scene compilation deduplicates real names and cover names;
- canon selection comes from `branch_registry.yaml`.

As later runtime layers land, add regressions for known-information repetition,
knowledge leakage, relationship regression, player agency, mechanics, and
character caricature.
