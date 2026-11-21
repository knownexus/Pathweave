# Continuity CI

The existing `Validate Pathweave` workflow contains a dedicated `continuity-tests` matrix job on Python 3.11 and 3.12. This keeps Pathweave's active GitHub Actions surface limited to the validator plus the permanent transcript importer while still giving the continuity runtime an executable CI gate.

The continuity job compiles the runtime, runs every `tests/continuity/test_*.py` regression, smoke-tests the pinned context CLI, and reports live context composition on Python 3.12. A committed continuity test is not treated as passing until this matrix succeeds.
