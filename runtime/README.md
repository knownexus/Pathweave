# Pathweave continuity runtime

This directory contains the executable continuity layer that sits between
Pathweave's GitHub canon and narrative generation.

The runtime does **not** create a second canon. Every resolved value must be
derived from a pinned repository snapshot, current conversation state, or an
explicit runtime input with provenance. Canon authority remains defined by
`control/00b_Project_Instructions_and_Session_Rules.md`.

## Current slice

The first implementation provides:

- pinned Git snapshot reads;
- deterministic `branch_registry.yaml` resolution;
- an identity/personhood graph with scoped aliases;
- extraction of the Academy cover identities from the existing cover index;
- a minimal current-scene compiler;
- continuity regression tests.

Scoped aliases are deliberate. `Charlie`, for example, is an Academy cover for
Jake Thayne but is also used elsewhere in canon for unrelated entities. A cover
name therefore must not become a global alias.

## Running the tests

From the repository root:

```bash
python -m unittest discover -s tests/continuity -p 'test_*.py'
```

The package is intentionally standard-library-only for this initial slice.

## Next slices

1. PENDING-ledger override extraction.
2. Character runtime bundles with source locators and anti-drift rules.
3. Relationship and per-character knowledge resolution.
4. Callback/provenance retrieval.
5. Deterministic and semantic continuity validation.
6. Generation/regeneration orchestration.
