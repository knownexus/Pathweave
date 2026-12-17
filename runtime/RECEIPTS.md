# Runtime receipts and privacy-safe fingerprints

Pathweave runtime receipts are observability records for generation attempts. They are deliberately designed to support debugging and replay analysis **without storing draft prose or scene-context prose**.

## Runtime receipt

A `RuntimeReceipt` records:

- `grounding_sha` — the pinned Git commit used for canon/runtime reads;
- `canon_id` — the selected registered story canon;
- final runtime status (`EMIT`, `NEEDS_RETRIEVAL`, or `BLOCKED`);
- one `AttemptReceipt` per generation attempt.

The top-level grounding SHA proves which repository snapshot was used. It does not, by itself, identify the exact live model context, because the bounded session tail and deterministically resolved evidence can change while the Git SHA stays constant.

## Attempt receipt

Each `AttemptReceipt` records:

- `attempt` — one-based generation attempt number;
- `context_sha256` — SHA-256 of the exact de-duplicated `SceneContext` supplied to the creative/annotation roles for that attempt;
- `candidate_sha256` — SHA-256 of the generated candidate text;
- deterministic validation disposition and issue codes;
- semantic critic categories;
- verified callback query labels;
- deterministically resolved knowledge fact labels.

### `context_sha256` contract

`context_sha256` is computed from canonical compact JSON of:

```python
context.as_dict(include_anti_drift=False)
```

with sorted object keys. This is the same role-specific context shape used by generation and claim annotation: exact character/global source excerpts remain present, while duplicate anti-drift highlight arrays are omitted from those creative/annotation roles.

The hash therefore changes when the actual creative context changes, including when a later retry receives newly resolved deterministic knowledge. A rewrite caused only by validation/critic feedback against an otherwise unchanged context keeps the same context hash.

`context_sha256` is **not a full request hash**. In particular, it does not claim to include:

- the current feedback tuple;
- exact callback `EvidencePacket` payloads;
- `KnowledgeEvidencePacket` sidecars passed separately to the model adapter;
- the generated candidate text (which has its own `candidate_sha256`).

Those remain separate runtime/request metadata. Do not compare `context_sha256` as though it proves two complete model requests were byte-identical.

## Privacy boundary

Receipts contain hashes and structured issue/evidence labels, not the candidate prose or the serialized scene packet. Tests explicitly verify that context prose does not appear in receipt JSON.

A SHA-256 fingerprint is an integrity/debugging aid, not encryption. Hosts should still treat receipt metadata according to the privacy sensitivity of the project and should not use low-entropy secret values as standalone hash preimages outside this runtime design.

## Debugging use

When investigating a retry or block:

1. confirm `grounding_sha` and `canon_id`;
2. compare `context_sha256` between attempts;
3. if the context hash changed, inspect deterministic evidence resolution/session-state changes before blaming generation randomness;
4. if the context hash stayed the same, compare deterministic issue codes, semantic categories, feedback, and candidate hashes;
5. use transcript/canon evidence through the normal pinned retrieval paths rather than attempting to reconstruct private prose from a receipt.

This keeps observability useful without turning receipts into a second transcript or canon store.
