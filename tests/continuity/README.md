# Continuity regression tests

These tests turn observed Pathweave drift into permanent executable checks.

The suite currently covers deterministic identity handling, PENDING-state
classification, relationship routing, conservative knowledge state, callback
routing/guard propagation, and construction of compact character/scene runtime
packets.

Current cases verify that:

- Academy cover names are the same people as their real identities;
- cover aliases are scoped rather than globally replacing unrelated names;
- alias display labels retain their canonical capitalization;
- a non-independent projection resolves to its origin person;
- current-scene compilation deduplicates real names and cover names;
- canon selection comes from `branch_registry.yaml`;
- coverage-repair PENDING entries are not treated as story overrides;
- PARTIAL sync summaries are not treated as direct story overrides;
- character bundles retain source provenance and explicit anti-drift constraints;
- an ambiguous cover alias alone cannot assign a PENDING fact to the wrong real
  person;
- global Character Bible / Relationship Map safeguards are emitted once per scene
  rather than duplicated in every character bundle;
- relationship-specific map sections are attached only to the relevant active
  pair;
- explicit `Knows ...` / `does not know ...` mirror statements produce `KNOWN`
  and `UNKNOWN`, while missing facts remain `UNRESOLVED`;
- sensitive callback routing carries its present-authority pointer, callback chunk,
  exact-source route and knowledge-boundary guard together;
- callback indexes remain explicitly marked `router_only` / `guard_only` and do
  not become character knowledge;
- blank visual separators inside the long callback manifest do not truncate later
  rows.

As later runtime layers land, add regressions for generated known-information
repetition, private-channel leakage, player agency, mechanics, unsupported
callbacks, and long-scene character caricature.
