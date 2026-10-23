# Continuity CI

The `Continuity Runtime` workflow executes the standard-library continuity engine on Python 3.11 and 3.12 for feature-branch pushes and relevant pull requests.

It compiles the runtime, runs every `tests/continuity/test_*.py` regression, and smoke-tests the pinned context CLI. This is the authoritative executable signal for the continuity-engine branch; committed tests alone are not treated as passing until this workflow succeeds.
