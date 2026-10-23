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
- relationship-specific bundles routed from `03_Relationship_Map.md`, with
  pair excerpts bounded so large historical sections cannot flood a scene packet;
- conservative per-character knowledge assertions with explicit `KNOWN`,
  `UNKNOWN`, and default `UNRESOLVED` states;
- callback/provenance retrieval over the existing reverse-provenance map,
  callback manifest and callback knowledge-boundary guard index;
- propagation of private/consent/mechanics cautions and exact-source requirements
  without promoting any retrieval index to canon authority or character knowledge;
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

Knowledge extraction is intentionally conservative. Only explicit current-mirror
statements such as `Knows ...` or `does not know ...` become assertions. Anything
not explicitly resolved by the runtime remains `UNRESOLVED`; absence is never
silently promoted to knowledge.

Retrieval indexes are likewise routers only. A callback hit can identify current
authority to check, a callback chunk, an exact-source route and a knowledge guard,
but it cannot itself establish present truth or grant that callback to a character.

## Running the tests

From the repository root:

```bash
python -m unittest discover -s tests/continuity -p 'test_*.py'
```

The package is intentionally standard-library-only for this initial phase.

## Next slices

1. Deterministic continuity validation for identity, explicit knowledge and
   unsupported state transitions.
2. Player-agency and mechanics validation contracts.
3. Semantic characterization/relationship validation.
4. Generation/regeneration orchestration and runtime receipts.
