# Environment isolation — Phase 10

Status: proposed contract, not deployed. No production promotion authorized.

## Observed baseline (2026-11-22)

- Canon authority: live main; observed SHA 43891efbd878c587e43acc92c405956541cf3ae4 (observation, not a permanent canon pin).
- Candidate runtime: PR 123, 7142a79a114194a64e6bee305f8be9e73e67ab6b; draft, unmerged.
- Installed plugin package: 1.1.7, release pluginrel_6afa73a72eac8191b5dfccc855a5d2b2.
- Hosted backend: pathweave.knownexus.chatgpt.site; executable build identity, deployment triggers and rollback mechanism unverified.
- Plugin grounding returned GitHub HTTP 401; direct GitHub connector succeeded. No credentials changed.
- Inspected validation workflow uses read-only contents permission, runner-local databases and no deployment steps. Other deployment mechanisms remain unverified.

## Environment contract

Production retains its existing endpoint, tool schemas, credentials and live canon routing. No change to active chats is implied by this document.

Staging must use a distinct backend/application identity, separate storage and signing material, a full immutable canon commit SHA, a separately pinned runtime build, and credentials unable to modify production canon. Offline development uses local snapshots or synthetic fixtures, with no production credentials. Never infer isolation solely from a branch name or a caller-provided environment label.

Nonproduction must expose no production capture/checkpoint/sync/write gateways. Enforce this at the service boundary and credential boundary, including direct invocation, retries, dry-run transitions and forged session metadata. Default-deny unknown environment, missing configuration, mismatched identities and unavailable verification. A read-only source checkout does not by itself constrain an external API client.

Use separate discovery databases, caches, journals, logs and backup namespaces. Never copy production signing keys, tokens or unsaved chat tails into staging. Treat historical corpus and derived indexes as private.

## Independent identities

Record runtime build SHA, deployment ID, tool-contract version, packet/receipt schema, environment identity and canon SHA separately. Canon refresh follows existing authority rules; it does not silently migrate the runtime. Existing production receipts must remain readable and verifiable by the original backend or an explicitly tested compatibility path. Do not introduce a new mandatory field into live tools until compatibility is proven.

## Gates before promotion

1. Establish executable production build provenance and independent staging deployment; inspect actual deployment triggers.
2. Demonstrate staging cannot write production, including direct API calls, misconfiguration and receipt replay against synthetic targets. Never probe a live write with a destructive operation.
3. Verify distinct storage, signing namespaces and read-only credential scopes.
4. Run pinned historical replay and existing regression suites; compare source provenance, PENDING handling and knowledge/agency gates.
5. Verify old session/receipt compatibility, explicit migration boundaries and rollback using fixtures; no live session migration in testing.
6. Verify a candidate merge cannot implicitly deploy production; require separate owner approval for merging and for production promotion.
7. Record exact candidate identities, test evidence, rollback target and unresolved gaps. Fail closed on any unverified gate.

Rollback restores software/configuration only; never rewind live main or discard transcript captures and checkpoints. Offline shadow evaluation precedes any live shadow traffic; experimental outputs cannot affect active roleplay.

## Development sequence

Implement and test a standalone configuration validator first, with synthetic environments. Integrate with a separate staging host only after its deployment controls and credential isolation are independently verified. Keep all work on work/environment-isolation until owner approval. PR 123 and production remain untouched.

## Standalone enforcement candidate

`environment.py` validates trusted configuration and compares canonical opaque resource identifiers. These are not URLs, filesystem paths or aliases: the host must resolve real resource identities before passing them. A different label does not prove a different resource.

`session_binding.py` issues and verifies domain-separated HMAC-SHA256 bindings for a host-assigned session ID, environment, application, runtime build, contract/schema and signing identity. Canon refresh does not alter the binding. A verified restart of the same build can retain bindings. Tokens are not encrypted, are not authorization, and do not establish freshness, replay prevention within the same session, or canonical truth. Legacy receipts are untouched. No production keys or tokens are needed for tests. Host key generation, secure storage, rotation, legacy compatibility and actual deployment enforcement remain outstanding.

Run synthetic tests from the repository root with PYTHONPATH=runtime python -m unittest discover -s tests/continuity -p 'test_*binding.py' and the full continuity suite. Do not install or deploy the candidate on production.

## Nonproduction dispatch boundary

`isolated_host.py` supplies a staging/development-only adapter with an explicit read/evaluate allowlist, authenticated session binding, strict query-only input, and configured-versus-loaded SHA checks. Refresh returns a new instance rather than mutating the previous adapter. Synthetic spy handlers verify denied operations never dispatch. The host must independently verify loaded code and snapshot identities, actual credential scopes, key separation and handler side effects; passing declared strings is not attestation. The adapter exposes no network server, production handler or credential. Do not wire it to live traffic yet. Production keys must stay outside the staging process; key separation must be verified by a trusted provisioning boundary.

## Offline lifecycle harness

`local_staging.py` runs the nonproduction adapter with synthetic corpus data, random per-instance keys and session identifiers, private temporary SQLite audit storage and atomic fixture refresh. It has no network server, GitHub credential, production key, real canon reader or arbitrary caller-provided destination. Fixture SHA values are content identifiers, not verified Git commits. Tests exercise separate instances, cross-session rejection, denied writes, refresh and cleanup. This is deliberately offline; the next integration gate is a local Git snapshot reader with verified commits and separate storage, followed by independent hosted staging provisioning. The harness is not suitable for live traffic.

## Local Git-backed discovery harness

`snapshot_staging.py` uses the existing GitSnapshot, discovery build and read-only query API. It accepts full local commit IDs only, creates a fresh private index for each refresh, and preserves the previous serving index on failure. Results remain discovery-only. The runtime SHA is a locally resolved build selection, not attestation of imported Python bytes. No remote fetch or hosted endpoint is provided. Run from a trusted checkout using PYTHONPATH=runtime and import snapshot_staging; supply an already obtained local repository and explicit canon/runtime commits. Fixture regression tests construct their own Git repository. The full actual-corpus CI smoke test is a separate next gate. Old indexes remain in the private temporary workspace until context exit. This harness is single-threaded and is not a production service.

## Runtime source verification and full-corpus smoke test

`runtime_identity.py` compares the on-disk Python package inventory and bytes against the selected Git commit, rejecting missing, additional, modified and symlinked sources. This is an explicit local preflight, not proof of in-memory execution, dependency identity, immutable deployment or remote authenticity. Run only in a trusted fresh checkout/process. The full-corpus CI smoke test calls this preflight, then opens two independent snapshot staging instances, checks provenance and cross-instance rejection, exercises refresh and cleanup, and checks Git status and HEAD remain unchanged. No credentials or private query output are printed. Hosted staging remains unprovisioned.

## Owner-local development CLI

From a trusted fresh checkout of the isolation branch, choose explicit locally available runtime and canon commits. The runtime source preflight runs before any index is created. For example:

```bash
RUNTIME_SHA=$(git rev-parse HEAD)
CANON_SHA=$RUNTIME_SHA
PYTHONPATH=runtime python -m pathweave_runtime.staging_cli --runtime-sha "$RUNTIME_SHA" --canon-sha "$CANON_SHA" doctor
PYTHONPATH=runtime python -m pathweave_runtime.staging_cli --runtime-sha "$RUNTIME_SHA" --canon-sha "$CANON_SHA" search Shadownet
PYTHONPATH=runtime python -m pathweave_runtime.staging_cli --runtime-sha "$RUNTIME_SHA" --canon-sha "$CANON_SHA" benchmark
```

Use a separately selected canon commit when it contains the required corpus and benchmark definitions; missing or drifted anchors fail closed. Search output is count-only by default; --include-results explicitly emits private source material, so do not use it in shared logs. Benchmark is the existing lexical known-anchor evaluation, not a blind test or historical narrative replay. Each invocation creates and removes a private temporary workspace. It never performs a remote fetch, writes canon or serves live traffic. The CLI reports on-disk source verification only, not process attestation.

## Offline historical critic evaluation

The staging CLI now supports `historical --suite regression` or `historical --suite heldout`. By default it prepares the existing pinned blind critic requests and prints only counts and a request digest. Optionally use `--export /private/path/requests.jsonl` to create a new mode-0600 file outside the repository, or `--responses /private/path/responses.jsonl` to score a supplied response set. Run in a trusted local workspace. Exports contain private canon excerpts; do not upload them to an unapproved service. No provider is called by the CLI. Scoring reuses the existing exact prompt-hash and request-ID checks and emits only aggregate metrics. Keep suite roles separate; this is historical critic evaluation, not end-to-end narrative replay. The canon pin must contain the relevant suite definitions. Runtime source checking precedes preparation; no discovery index is needed for this command.

## Phase 11 read-only historical coverage diagnostics

The `coverage` command uses the exact pinned discovery index from the offline CLI. It reports indexed transcript source/record counts, entity and relationship projections, current knowledge assertion counts, structured events, reviewed temporal milestones and knowledge transitions, and unresolved event people/anchors. All fields are counts, not inferred missing story events or completeness percentages. It never proposes or writes canon. Example from the verified isolation checkout: `PYTHONPATH=runtime python -m pathweave_runtime.staging_cli --runtime-sha "$RUNTIME_SHA" --canon-sha "$CANON_SHA" coverage`. Any proposed enrichment requires separately reviewed exact transcript evidence, authoritative precedence and knowledge/agency checks. Indexed source coverage is not a completeness claim.

## Phase 11.2 — full-corpus aggregate baseline

The Python 3.12 CI matrix runs the isolated CLI `coverage` command against the full checkout commit after source verification. Only aggregate integer counts and canonical commit identifiers appear in its log, not names, transcript text or individual claims. Unresolved participants are counted by a missing resolved entity ID, not by comparing against an invented generic resolution label; successful historical matches carry `current_graph_label_match`. Historical corpus counts are not denominators for completeness or automatic evidence promotion. The output is a snapshot-specific measurement; compare like-for-like corpus and schema before interpreting count changes.
