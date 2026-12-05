# Pathweave discovery — guide index

The discovery engine provides a private, reproducible SQLite/FTS5 projection of a pinned Git revision. It is **not** canon, a substitute for the live startup gate, or a grant of character knowledge.

## Start here

For the local Codex, use the [managed operations guide](discovery/guides/08_OPERATIONS.md). The standard-library runtime needs Python 3.11+ and SQLite FTS5. Optional semantic search needs a separately acquired, trusted local model; it is not required for lexical search.

## Guides

- [Index building and current discovery](discovery/guides/01_INDEX_AND_SEARCH.md)
- [Chronology, intervals, knowledge and branch history](discovery/guides/02_TEMPORAL_HISTORY.md)
- [Annotation review and semantic extraction](discovery/guides/03_ANNOTATION_REVIEW.md)
- [Resumable batches and extraction evaluation](discovery/guides/04_EXTRACTION_EVALUATION.md)
- [Read-only API and browser Codex](discovery/guides/05_API_AND_CODEX.md)
- [Vector discovery and hybrid ranking](discovery/guides/06_VECTOR_AND_HYBRID.md)
- [Local embedding and retrieval evaluation](discovery/guides/07_LOCAL_EMBEDDING.md)
- [Managed local operations](discovery/guides/08_OPERATIONS.md)
- [Merge and deployment readiness](discovery/guides/09_RELEASE_READINESS.md)

The individual guides preserve the original phase documentation and examples. When a command references a repository path, run it from the repository root unless the guide explicitly says otherwise.

## Authority and readiness

Read the live [control index](../control/00_README_INDEX.md) before persistent roleplay. The selected indexed commit does not establish live main freshness, and retrieved source matches do not automatically resolve knowledge or contradictions. Historical annotations are reviewed, revision-bound discovery projections; current canon still follows the source priority and PENDING rules.

The Codex is a local owner-facing tool. Do not publish databases, transcripts, embeddings, query logs, model packets or bearer credentials. No public deployment or default model API is configured.
