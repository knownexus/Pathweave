# Pathweave continuity runtime

This directory contains the executable continuity layer that sits between
Pathweave's GitHub canon and narrative generation.

The runtime does **not** create a second canon. Every resolved value must be
derived from a pinned repository snapshot, current conversation state, or an
explicit runtime input with provenance. Canon authority remains defined by
`control/00b_Project_Instructions_and_Session_Rules.md`.

## Current slice

The implementation currently provides:

- pinned Git snapshot reads and deterministic `branch_registry.yaml` resolution;
- an identity/personhood graph with scoped aliases derived from existing canon;
- PENDING-ledger classification that separates story deltas from coverage repairs
  and PARTIAL maintenance summaries;
- provenance-bearing current character bundles and explicit anti-drift constraints;
- relationship-specific bundles from `03_Relationship_Map.md`;
- conservative per-character knowledge assertions with `KNOWN`, `UNKNOWN`, and
  default `UNRESOLVED` states;
- callback/provenance routing over the reverse-provenance map, callback manifest
  and callback knowledge-boundary guard index;
- conservative current-mechanics extraction from the authoritative stat sheets,
  preserving the distinction between current values and explicitly stale/snapshot
  values rather than recalculating anything;
- a deterministic validation contract for identity assertions, explicit knowledge
  use, callback source requirements, mechanical assertions and player-agency locks;
- a compact scene-context compiler that deduplicates global authority excerpts;
- continuity regression tests.

## Safety model

Scoped aliases are deliberate. `Charlie`, for example, is an Academy cover for
Jake Thayne but is also used elsewhere in canon for unrelated entities. A cover
name therefore must not become a global alias. Scoped aliases alone are also not
strong enough to attribute a PENDING ledger fact to a real person when the alias
could collide with another entity.

Coverage-repair PENDING entries are evidence-state records, not story facts, and
are never emitted as story override candidates.

Knowledge extraction is intentionally conservative. Only explicit current-mirror
statements such as `Knows ...` or `does not know ...` become assertions. Anything
not explicitly resolved by the runtime remains `UNRESOLVED`; absence is never
silently promoted to knowledge.

Retrieval indexes are routers only. A callback hit can identify current authority
to check, a callback chunk, an exact-source route and a knowledge guard, but it
cannot itself establish present truth or grant that callback to a character.

Mechanics extraction follows the stat sheets' own temporal labels. Section 1
identity/progression values are current. Explicitly labelled historical snapshots
remain snapshots even if their numbers are exact. For example, Phill's retained
pre-timeskip attribute table cannot pass a claim that those values are his current
Floor-95 totals. The runtime never derives missing current stats from level gains.

The deterministic validator consumes a hidden structured sidecar produced beside
a draft. It can block objective contradictions (wrong identity, explicit knowledge
leakage, stale/wrong mechanics, assistant-invented protected Phill choices) or
return `RETRIEVE` when evidence is unresolved. It does not claim to semantically
inspect arbitrary prose; that remains the job of the later critic layer.

## Running the tests

From the repository root:

```bash
python -m unittest discover -s tests/continuity -p 'test_*.py'
```

The package is intentionally standard-library-only for this initial phase.

## Next slices

1. Expand the general entity graph beyond the current Academy-cover bootstrap so
   all recurring current characters can be compiled deterministically.
2. Semantic characterization/relationship critic contract.
3. Generation/regeneration orchestration and runtime receipts.
4. Evaluation harness over historical drift incidents.
