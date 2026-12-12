# Merge and deployment readiness

[Discovery index](../../DISCOVERY.md) · [Managed operation](08_OPERATIONS.md)

## Release baseline (2026-11-22)

Readiness audit of development commit `567b4663d4338f6278b3d62ec8d5add47770d79d` against main `43891efbd878c587e43acc92c405956541cf3ae4`. This is an audit baseline, not a claim that future changes have passed CI. PR #123 remains draft pending owner authorization.

- CI run [44974364368](https://github.com/knownexus/Pathweave/actions/runs/44974364368): validator and Python 3.11/3.12 jobs passed; 209 tests; full private corpus and management lifecycle smoke; Chromium smoke passed.
- Recursive tree comparison (not truncated): 113 changed files, 112 added, none removed, confined to `.github/`, `runtime/`, and `tests/`. No changes to either canon tree or control files.
- Full-corpus CI baseline: 1,187 sources, 27,221 records, 449 indexed events, 617 temporal nodes, 27 reviewed validity intervals, 21 reviewed knowledge transitions. Coverage is intentionally incomplete; counts are indexed evidence, not all history.
- Lexical development evaluation @10: 1/11 known anchors retrieved; MRR 0.04545. Fast deterministic exact-term lookup is not a reliable open-ended question-answering system. No real embedding or live generation model run has been verified by this work.

## Scope of a first release

Local owner-facing lexical Codex and the underlying discovery/continuity tooling. Optional semantic and model-assisted pipelines are implemented but remain opt-in, with fixture tests rather than empirical model-quality assurance. The discovery endpoint is local loopback only; there is no hosted Codex, public API, or automatic GitHub synchronization. The existing roleplay runtime and live authority gate remain distinct.

## Before merging

1. Re-read the live main control index, branch registry and main/head SHAs. Reconcile any new changes rather than replacing canon with an earlier snapshot. Verify the intended tree against current main and check that the PR includes only authorized code, tests and documentation changes.
2. Confirm every required workflow succeeds **on the final head** (or its tested merge candidate). The audit baseline does not authenticate the new head's checks. Confirm source-bound historical annotations and evaluation anchors still validate. For changed evidence, explicitly review the source rather than bypassing validation.
3. Review the private data boundary: only code and deliberately reviewed small metadata/quotes are tracked; no databases, complete private packets, embedding weights, credentials, traces or logs. Confirm CI does not upload private artifacts.
4. Owner explicitly authorizes the merge. Do not infer merge approval from a request to continue implementation. Record actual resulting main SHA and run validation on it.

## After merging, before local use

1. Obtain the intended verified SHA in a trusted local checkout. Use the compatible runtime, private workspace (0700) and random environment bearer token. Follow the managed operation guide.
2. Run refresh, doctor with integrity and explicit backup. Test lexical search, exact source inspection, canon changes and historical knowledge independently. Stop the server before managing its index. If a source-bound pilot becomes stale, correct reviewed metadata or use the last validated pinned revision; never silently skip the source guard.
3. To enable semantic search, acquire authentic model files and a trusted dependency environment separately. Populate the selected scope; review truncation, throughput, complete coverage and retrieval evaluation. No semantic quality or cost target is a release achievement until measured.

## Outstanding, separate gates

- **Live model quality:** real full-coverage E5 semantic/hybrid comparison, independent held-out queries and real latency/truncation metrics; review before choosing a default ranked mode.
- **Historical coverage:** independent annotation review, explicit owner approval, isolated staging and validation; no unattended canon promotion.
- **Hosted delivery:** separately designed authenticated deployment, identity and access model, HTTPS, private storage, secrets, resource limits, provider privacy, update/rollback lifecycle and security testing. A loopback development server is not an Internet-facing production service.

No automated integration or deployment is claimed. Do not expose the loopback port via an unaudited proxy or tunnel.
