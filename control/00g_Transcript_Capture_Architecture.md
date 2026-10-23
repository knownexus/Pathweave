# Pathweave — Immutable Live Transcript Capture Architecture

**Purpose:** authoritative operating companion for `/transcript` storage and transaction behavior. This file specializes the transcript rules in `00b_Project_Instructions_and_Session_Rules.md`; it does not change story canon or the canon authority hierarchy.

## Fast path (the whole `/transcript` in four steps)

1. **Boundary.** Start right after this chat's last **coverage-verified** capture. If this chat has none, read the selected canon's small `transcript.capture_manifest` and verify its `last_message` against the visible chat by role and both retained text markers; a similar or ambiguous match is not proof. If the boundary cannot be verified, start at the earliest retained visible message (not a guessed later point), mark coverage before it `PARTIAL` or `UNKNOWN`, and retain/report the required GAP/receipt. Starting a few messages earlier is safe — CI drops only proven overlap.
2. **One write.** One create-file call (contents API, no `sha`) for a new `CAP-*` file in the §2 format under `transcript.capture_root`, on `main`, with commit message `<CANON> transcript: capture CAP <NNNNNN> <scene, few words>`. Nothing else is written: no manifest, hashes, tree/commit/ref steps or temporary branch. One file per run; split into consecutive files only if one call is rejected as too large. Any other refusal means nothing was captured: say so and leave the counter unreset.
3. **Verify.** Reread that file at the returned commit; confirm the capture ID and the first and last message bodies. A reread proves the file's exact span, not that its first message is the preceding coverage boundary. Reset the tail monitor only when that boundary was verified.
4. **Report.** One short result line. State `COMPLETE` only when the start boundary was verified; otherwise state `PARTIAL` or `UNKNOWN` coverage and identify the GAP/receipt. No progress messages before or during the capture.

The text is typed exactly once. Do not hash it, count it, stage it in Python, or retype it to verify — CI derives every integrity field from the committed bytes.

### Partial-capture recovery (mandatory)

Missing earlier exact turns are **not** a reason to abandon an otherwise possible capture. If context compaction, a missing boundary, or an inaccessible prior chat prevents complete coverage, save **every exact, currently retained visible turn** from the earliest accessible turn onward, in chronological order. Never synthesize unavailable turns from a summary, and never silently narrow the tail to the last few messages. Verify the new CAP file normally; report `PARTIAL` (known earlier missing span) or `UNKNOWN` (unproven boundary), identify the earliest captured message and the missing/uncertain preceding span, and retain a concrete GAP/receipt for later reconciliation with an original chat export. A GAP/receipt may be reported in the completion response and registered by the next appropriate maintenance transaction; do not add a second GitHub write to the one-file `/transcript` fast path. The tail monitor **must not reset** for unresolved coverage. If even the recoverable exact tail is inaccessible, report `NOT SAVED` and why; do not claim an archive exists.

## 1. Design goal

A fast safety-net capture of the exact visible tail whose cost scales only with the new tail; everything mechanical runs in `.github/workflows/import_transcripts.yml`.

Each registered story canon has:

- `transcript.capture_root` — a directory of immutable `CAP-*` files, the only thing `/transcript` writes;
- `transcript.capture_manifest` — a small boundary manifest **derived by CI** from the captures; `/transcript` only reads it;
- the former `transcript.active` live spool — retained only as a **legacy frozen compatibility source**.

New `/transcript`, checkpoint transcript coverage, sync transcript coverage and handoff transcript coverage write capture files. They never append to the frozen legacy spool.

## 2. Capture files

Path: `<capture_root>/CAP-<P>-YYYYMMDD-NNNNNN.md`, where `<P>` is `ASC` for ASCENDANT and `ROOT` for ROOT, the date is the capture's UTC date, and `NNNNNN` is the sequence number (§3). Exact format:

```text
# Pathweave Live Transcript Capture

schema: pathweave-live-capture/v2
canon: ASCENDANT
capture_id: CAP-ASC-20261019-000010
captured_at: 2026-10-19T18:00:00Z
source: exact-visible-chat-tail

## Exact visible messages

### USER

<exact visible user message>

### ASSISTANT

<exact visible assistant message>
```

Message blocks are the exact visible `### USER` / `### ASSISTANT` turns in source order, including visible OOC/maintenance messages. Hidden instructions, reasoning and tool internals are excluded. Do not add hash, count, sequence or previous-capture fields.

Once committed, a capture is immutable transcript evidence. Never edit, merge, rewrite or delete one from chat; CI rejects any change to an existing `CAP-*` file except an owner-requested **retirement**: a capture whose exact bytes are already held by its `TX-*` shard (or by a complete chat export the owner imports) may be deleted when it is recorded in `transcripts/live/retired.yaml`. Retired sequence numbers are never reused. Missing literal text is represented by a GAP/receipt, never reconstruction.

v1 captures stay valid; their header errors are in `transcripts/live/errata.yaml` (the bytes win).

## 3. Sequence numbers and concurrency

`NNNNNN` = the larger of the manifest's `next_sequence` and (this chat's last verified capture number + 1).

A create-file call without `sha` fails when the path already exists. That failure is the lock: another writer took the number, so take the next number and create again. Because every capture is a new path, no lease, merge or reconciliation is needed and a capture can never overwrite anything. Never pass a `sha` to "update" an existing capture.

## 4. Boundary manifest (CI-owned)

`transcripts/live/manifest.yaml` is rebuilt from the captures by `control/tools/import_live_transcript_captures.py`. It holds `next_sequence`, totals, the last capture's ID/path/SHA-256, and `last_message` — the last captured message's role plus its first and last 160 characters as plain text, for locating the boundary in the visible chat.

It may lag a just-pushed capture until the workflow runs. A lag is harmless for sequencing: the sequence rule in §3 and CI overlap removal cover it. It does not prove a chat's missing coverage boundary; verify the role and both text markers in the visible chat before relying on it for a `COMPLETE` report. Never edit the manifest from chat.

## 5. Overlap and deduplication

CI compares each capture's leading messages with the end of the previously captured message stream and treats only the longest **byte-identical contiguous role+SHA-256 overlap** as duplicate. The capture file is untouched; its package records `overlap_with_previous`, and indexing starts after it. Similar wording, semantic equivalence or model memory is never proof, so starting a little early is always safe and starting late is a gap.

If exact earlier visible turns have already been compacted and are unavailable, do not recreate them from summaries, checkpoint state, conversation memory or canon prose. Record/retain a GAP as required by `00b`.

## 6. Local-tool mode

`control/tools/live_transcript_capture.py --canon <ID> --input tail.md` writes the same v2 file from a serialized tail in a local checkout, dropping proven overlap against the committed captures first. It is a dry run by default; `--apply` writes the file, which the caller commits and pushes. It never reconstructs missing text and never updates story state or the ledger.

## 7. Asynchronous package promotion

A capture is immediate transcript evidence as soon as its commit is verified; it does not wait for packaging.

`.github/workflows/import_transcripts.yml` runs on every new capture. It:

- validates the captures and computes all hashes and overlap;
- rebuilds the boundary manifest;
- converts each unregistered capture into an immutable `TX-*` package that references the capture as its exact source, with `semantic_index: pending` in `transcripts/packages.yaml` and a row in `12_TRANSCRIPT_INDEX.md`.

The next `[[sync]]` performs callback indexing, GAP resolution and canon promotion as defined in `00b`. `[[sync]]` indexes packages that actually exist; it never invents a registration for a capture the workflow has not packaged yet.

## 8. Legacy spool cutover

Each canon's former active spool is frozen, archived and sealed into a `TX-*` package by the importer. `active_id` / `active` and `packages.yaml:active_spool` stay only so older receipts resolve (`legacy_frozen`); they are not writable routing.

## 9. Checkpoint, sync and handoff integration

- `/transcript`: the fast path above; no story-state or ledger changes.
- `[[checkpoint]]`, `[[sync]]`, `handoff`: capture first with the same write (its own commit), then one checkpoint or sync commit (`00b` §11–§12).

A failed, partial or unknown-coverage capture does not become successful because a checkpoint's story-state files were written. Report the provenance limitation and GAP/receipt, and keep the tail monitor conservative.

## 10. Invariants

Never:

- write the manifest, hashes or counts from chat;
- mutate, delete or overwrite an existing `CAP-*` file (retirement in §2 is owner-requested maintenance, not `/transcript`);
- deduplicate on semantic similarity;
- reconstruct unavailable text;
- claim capture success before rereading the committed file;
- call a successfully written `CAP-*` file complete-tail coverage without a verified start boundary;
- treat the asynchronous package workflow as a substitute for that reread.
