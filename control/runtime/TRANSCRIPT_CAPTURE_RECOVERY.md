# Transcript capture: 2026-11-16 observed boundary and recovery plan

**Development investigation only. No live capture or deletion performed here.**

At grounding SHA 5b6458f8212b17f63ad6cfca05a49c9c91467519 the ASCENDANT live manifest reports:
- Last CAP: CAP-ASC-20261116-000137 (21 message blocks).
- overlap_with_previous: **19 messages** (with CAP-ASC-20261116-000136). Importer already recognises overlap. The duplicate file remains immutable evidence and must not be deleted just to make the directory tidy.
- Last message role USER; starts and ends: "Oh gods... ANYWAY Art you wanted to see the training room".
- manifest.next_sequence: 138. Verify live manifest again before any fresh write, not this stale observation.

**Why later auto-checks were blocked:** the calling chat did not retain an opaque previous_capture_receipt, and previous replies repeatedly set retry_blocked=true to avoid an overlapping write. RETRY_BLOCKED counts supplied visible text but cannot save it. This is **not evidence of a broken import manifest** or a verified capture of newer story turns.

## Safe recovery in native ChatGPT (no backend cursor feature)

1. Determine the exact last captured message from the current manifest and capture file, and compare its role plus start/end markers to the actually visible conversation. If exact boundary messages are retained, pass them with boundary_capture_id to the **explicit** capture_visible_tail path. Never invent an opaque receipt, and never call a guessed boundary COMPLETE.
2. If an exact prior receipt was lost, use the documented fallback: capture every **exact retained visible turn** from the earliest available point, with coverage=unknown/partial and an explicit gap reason. Keep the monitor conservative. One immutable CAP file per capture; the importer dedupes only byte-identical contiguous overlap.
3. An uncertain write result must be investigated by file path and commit before attempting the same capture again. A verified CAPTURED notification is not a story checkpoint.
4. Once a new verified receipt is returned, retain that exact receipt and the last two captured messages for future advance_transcript checks. Do not leave retry_blocked=true forever after the failure condition has been positively resolved. Do not toggle it merely because another user turn arrived.
5. With the ChatGPT interface and current tool interface, there is **no true independent durable per-chat transcript cursor**. The plugin must receive the caller's messages and receipt. Never advertise automatic background capture if the model fails to invoke it.

## Test / acceptance criteria for later backend changes

- Same request_id retry cannot create another capture after a known success.
- Two adjacent captures with correct receipt are non-overlapping; unknown receipt is honestly labelled.
- Parallel chats use their own boundaries and cannot borrow receipts.
- An intentionally overlapping capture is deduped in the immutable-package index, preserving both original CAP files.
- Unknown capture outcome requires verification, never blind retry.
- After a known verified recovery, subsequent capture checks are no longer permanently RETRY_BLOCKED.

This file documents a recovery route; it is **not** proof that this chat's blocked cursor is repaired. A future user-authorised exact transcript capture is required to establish a fresh receipt.
