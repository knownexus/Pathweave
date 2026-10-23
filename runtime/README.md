# Pathweave continuity runtime

This directory contains the executable continuity layer that sits between
Pathweave's GitHub canon and narrative generation.

The runtime does **not** create a second canon. Every resolved value must be
derived from a pinned repository snapshot, current conversation state, or an
explicit runtime input with provenance. Canon authority remains defined by
`control/00b_Project_Instructions_and_Session_Rules.md`.

## Current slice

The implementation currently provides:

- pinned Git snapshot reads;
- deterministic `branch_registry.yaml` resolution;
- an identity/personhood graph with scoped aliases;
- extraction of the Academy cover identities from the existing cover index;
- PENDING-ledger parsing that separates story-delta candidates from coverage
  repairs and PARTIAL sync summaries;
- provenance-bearing character runtime bundles built from current authority
  safeguards and current character mirrors;
- explicit anti-drift constraints extracted only from canon text;
- a compact scene-context compiler that deduplicates global authority excerpts
  instead of repeating them once per active character;
- continuity regression tests.

Scoped aliases are deliberate. `Charlie`, for example, is an Academy cover for
Jake Thayne but is also used elsewhere in canon for unrelated entities. A cover
name therefore must not become a global alias. For the same reason, scoped
aliases alone are not strong enough to attribute a PENDING ledger fact to a real
person when the alias could collide with another entity.

Coverage-repair PENDING entries are evidence-state records, not story facts, and
are never emitted as story override candidates.

## Running the tests

From the repository root:

```bash
python -m unittest discover -s tests/continuity -p 'test_*.py'
```

The package is intentionally standard-library-only for this initial phase.

## Next slices

1. Relationship-specific runtime resolution beyond the global relationship lock.
2. Per-character knowledge states (`KNOWN`, `UNKNOWN`, `UNRESOLVED`).
3. Callback/provenance retrieval through existing Pathweave indexes.
4. Deterministic continuity validation.
5. Semantic characterization/relationship validation.
6. Generation/regeneration orchestration and runtime receipts.
