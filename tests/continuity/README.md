# Continuity regression tests

These tests turn observed Pathweave drift into permanent executable checks.

The suite currently covers deterministic identity handling, PENDING-state
classification, relationship routing, conservative knowledge state, callback
routing/guard propagation, current-vs-snapshot mechanics, player-agency locks,
deterministic draft validation, and compact character/scene runtime packets.

Current cases verify that:

- Academy cover names resolve to the same underlying people without becoming
  global aliases;
- alias display labels retain canonical capitalization and projections can resolve
  to their origin person;
- current-scene compilation deduplicates real names and cover names;
- canon selection comes from `branch_registry.yaml`;
- coverage-repair PENDING entries and PARTIAL sync summaries are not treated as
  story overrides;
- character bundles retain source provenance and explicit anti-drift constraints;
- ambiguous cover aliases cannot assign a PENDING fact to the wrong real person;
- global Character Bible / Relationship Map safeguards are emitted once per scene;
- relationship-specific map sections attach only to the relevant active pair;
- explicit knowledge statements produce `KNOWN` / `UNKNOWN`, with missing facts
  remaining `UNRESOLVED`;
- sensitive callback routing carries authority pointers, callback chunks,
  exact-source routes and knowledge-boundary guards together;
- callback indexes remain `router_only` / `guard_only`, and blank visual separators
  do not truncate the long callback manifest;
- wrong identity assertions, explicit knowledge leaks and wrong explicit mechanics
  are hard-blocked;
- unresolved knowledge and unverified sensitive callbacks request retrieval rather
  than being guessed;
- stat-sheet values explicitly labelled snapshots cannot be presented as current,
  although they may be referenced when the draft explicitly identifies them as
  snapshots;
- assistant-generated protected Phill actions (including consent) are hard-blocked,
  while low-stakes or explicitly user-supplied actions pass.

Later regressions should add general-entity compilation, semantic character
caricature, relationship regression, generated known-information repetition, and
full generation/regeneration behavior.
