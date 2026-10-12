# ASCENDANT source import — Comedic Dialogue Scene

**Branch:** ASCENDANT only.  
**Import date:** 2026-10-12.  
**Source artifact:** `Comedic_Dialogue_Scene_2026-10-12T18-38-48-744Z.md`.  

## Deduplication receipt

- Supplied raw source: 711,382 bytes; SHA-256 `dc2c8af3ffe88bbb9ee6f4dbefed489d928e0824539cd7d2eb8f3488896246fc`.
- Raw source message blocks: 2,145.
- Cleaning operation: remove only byte-for-byte-identical **consecutive** message blocks.
- Removed duplicate blocks: 715.
- Retained message blocks: 1,430 (715 user + 715 assistant), in original relative order.
- Deduplicated UTF-8 transcript: 660,546 bytes; SHA-256 `d3a7b8a1bcbd808989fb40f806bd9275987a0f3a20bdc3ea46d145fb37163407`.
- The retained source header remains unchanged, including its original `Messages: 2145` declaration; that declaration describes the pre-cleaned export.

## Boundary

- Begins with the source `[[START]]` turn and Miranda continuing immediately after the CP013 Haven prank-scene endpoint.
- Ends with Scout asking whether the herbs helped and Liora learning/using his newly introduced question-mark tap.

## Storage

The exact deduplicated transcript bytes are stored as an XZ-compressed Base64 payload split into 12 ordered parts named:
`Comedic_Dialogue_Scene_2026-10-12_deduplicated.md.xz.b64.part01` through `part12`.

Reconstruction: concatenate parts 01→12 with no inserted separators/newlines, Base64-decode, then XZ-decompress. The reconstructed Markdown must hash to `d3a7b8a1bcbd808989fb40f806bd9275987a0f3a20bdc3ea46d145fb37163407`.

This is literal source evidence only. It does not checkpoint, sync, advance, or otherwise alter ASCENDANT canon.