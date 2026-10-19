# Pathweave — Immutable Live Transcript Capture Architecture

**Purpose:** authoritative operating companion for `/transcript` storage and transaction behavior. This file specializes the transcript rules in `00b_Project_Instructions_and_Session_Rules.md`; it does not change story canon or the canon authority hierarchy.

## 1. Design goal

`/transcript` must be a fast safety-net capture of the exact visible user/assistant tail without repeatedly rewriting an ever-growing Markdown spool. New live capture is therefore **immutable-chunk based**.

Each registered story canon has:

- `transcript.capture_manifest` — a small mutable rolling boundary manifest;
- `transcript.capture_root` — a directory of immutable `CAP-*` files;
- the former `transcript.active` live spool — retained only as a **legacy frozen compatibility source** after cutover.

New `/transcript`, checkpoint transcript coverage, sync transcript coverage and handoff transcript coverage write capture chunks. They do **not** append to the frozen legacy spool.

## 2. Capture files

A successful capture creates exactly one new file under the registered capture root:

`CAP-<CANON>-YYYYMMDD-NNNNNN.md`

The capture contains:

- schema/version;
- canon ID;
- monotonically increasing sequence;
- capture timestamp;
- previous capture ID;
- the count of proven overlap messages removed;
- message count;
- SHA-256 of the exact message payload;
- exact visible `### USER` / `### ASSISTANT` message blocks in source order.

Once committed, a capture file is immutable transcript evidence. Do not edit, merge, rewrite or delete an existing capture to tidy formatting or repair later knowledge. Missing literal text is represented by a GAP/receipt, never reconstruction.

## 3. Rolling boundary manifest

`transcripts/live/manifest.yaml` is intentionally small. It stores:

- next capture sequence;
- total capture/message counts;
- last capture ID/path/SHA-256/message count;
- a bounded suffix of recent per-message fingerprints.

The fingerprint window exists only to prove contiguous overlap between the already-captured suffix and a newly supplied visible-tail prefix. Deduplication is allowed only for that proven contiguous overlap. Similar wording, semantic equivalence, or model memory is not proof.

The manifest is mutable routing/boundary state, not story canon and not transcript text.

## 4. `/transcript` transaction

### 4.1 Pin one write base

Resolve live GitHub `main` and store the exact commit as `WRITE_BASE_SHA`. Read transcript routing and the capture manifest from that same revision. If the session's prior grounding/write base differs, reconcile before writing.

### 4.2 Parallel preparation

After `WRITE_BASE_SHA` is pinned, independent work may run in parallel:

- read `control/branch_registry.yaml` / resolve the selected canon;
- read the small registered capture manifest;
- serialize the currently available exact visible user/assistant tail locally;
- prepare hashes/fingerprints for the candidate tail.

Do not read mutable routing from different revisions and combine it into one transaction.

### 4.3 Prove overlap

Compare the candidate prefix against the manifest's recent captured suffix. Drop only the longest byte-stable contiguous sequence whose role and SHA-256 fingerprints match exactly.

If the entire candidate is proven already captured, `/transcript` is a verified no-op. Do not create an empty capture merely to advance a counter.

If exact earlier visible turns have already been compacted and are unavailable, do not recreate them from summaries, checkpoint state, conversation memory or canon prose. Record/retain a GAP as required by `00b`.

### 4.4 Prepare immutable objects in parallel

For a non-empty capture, prepare:

1. the new immutable capture blob; and
2. the next small manifest blob.

When the Git interface supports independent object creation, these two blobs may be created concurrently because neither mutates repository state.

### 4.5 One serial critical section

Create one tree/commit containing both the capture and manifest changes, then advance `main` with an expected-head lease against `WRITE_BASE_SHA`.

The branch-ref move is the serial critical section. Never let two independent writers blindly update transcript state from the same old manifest. If the lease fails because `main` moved:

1. fetch the new `main` HEAD;
2. reread the new capture manifest/routing;
3. recompute overlap and the proposed capture;
4. retry from the new base.

Never force-push `main` and never blindly replay the old proposed manifest.

### 4.6 Parallel verification

After the commit lands, the capture file and manifest may be reread/verified in parallel. Verify at minimum:

- capture bytes exist at the expected path;
- capture SHA-256 and message-payload SHA-256 match;
- manifest last-capture fields point to that exact capture;
- next sequence/counts advanced correctly;
- recent fingerprints equal the retained suffix;
- the committed revision descends from the intended write base.

Only after verification may the visible-tail monitor reset.

## 5. Connector-mode implementation

When operating through GitHub object APIs rather than a local checkout, prefer:

1. read live `main` HEAD;
2. fetch routing + manifest at that SHA;
3. build capture + manifest locally;
4. create both Git blobs independently/parallel;
5. create one tree using the base tree of `WRITE_BASE_SHA`;
6. create one commit with `WRITE_BASE_SHA` as parent;
7. move `main` with `expected_sha=WRITE_BASE_SHA` and `force=false`;
8. reread and verify both files at the resulting `main` commit.

This is the normal fast path for `/transcript`. A temporary PR is unnecessary for an ordinary two-file capture; broad transcript-architecture maintenance still follows the structural-maintenance PR rule in `00b`.

## 6. Local-tool mode

`control/tools/live_transcript_capture.py` implements capture planning/working-tree writes for local authenticated Git workflows.

Input format is exact visible chat as `### USER` / `### ASSISTANT` blocks. It is dry-run by default. `--apply` writes the new capture and manifest in the working tree; the caller must commit those two files atomically and verify the commit.

The helper is not permission to reconstruct missing text and does not itself update story state or the live canon ledger.

## 7. Asynchronous package promotion

Immutable live captures are immediate transcript evidence as soon as their Git commit is verified. They do not need to wait for semantic packaging to count as a successful `/transcript` capture.

`.github/workflows/import_transcripts.yml` watches new live capture files and converts each unregistered capture into the existing immutable `TX-*` package format. This packaging is asynchronous and retrieval-oriented:

- the original `CAP-*` file stays unchanged;
- the generated package references the capture as its legacy/exact source;
- `transcripts/packages.yaml` receives `semantic_index: pending`;
- the selected canon's `12_TRANSCRIPT_INDEX.md` receives the package row;
- the next `[[sync]]` performs callback indexing/GAP resolution/canon promotion as already defined in `00b`.

A delayed package workflow does not invalidate a successfully verified `CAP-*` capture. `[[sync]]` should index packages that actually exist; it must not invent package registration for a capture whose asynchronous importer has not run yet.

## 8. Legacy spool cutover

At the architecture cutover, the formerly active spool for each canon is frozen and added to that canon's archive list. It remains valid historical transcript evidence and may be sealed into a normal `TX-*` package by the importer.

Compatibility fields `active_id` / `active` and `packages.yaml:active_spool` may remain temporarily so older receipts and validators can resolve the old chain, but their status is `legacy_frozen`. They are not writable routing.

New live capture routing is exclusively `capture_manifest` + `capture_root`.

## 9. Checkpoint, sync and handoff integration

- `/transcript`: capture exact visible tail only; no story-state/ledger changes.
- `[[checkpoint]]`: save current state + PENDING ledger delta **and** use this same capture transaction for available exact visible text.
- `[[sync]]`: checkpoint first, therefore capture first; then merge safe PENDING canon and index any already-produced pending `TX-*` transcript packages.
- `handoff`: same durable capture requirement before declaring the handoff complete.

A failed/partial transcript capture does not become successful merely because the checkpoint's story-state files were written. Report the provenance limitation and keep the local tail monitor conservative.

## 10. Concurrency invariants

Parallelize **reads, hashing, blob creation and independent verification**. Serialize **the repository state transition**.

Never:

- write two manifests from the same old sequence and assume one will merge safely;
- mutate an existing `CAP-*` file;
- deduplicate semantic similarity;
- combine reads from different moving `main` revisions;
- claim capture success before rereading the committed result;
- use the asynchronous package workflow as a substitute for the immediate capture verification.

The performance objective is approximately constant-cost capture as chat history grows: work should scale with the newly visible tail and the bounded manifest, not with the entire historical transcript chain.
