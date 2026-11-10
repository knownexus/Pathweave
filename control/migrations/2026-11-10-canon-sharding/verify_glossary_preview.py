#!/usr/bin/env python3
"""Verify the non-authoritative glossary preview reconstructs its frozen source exactly."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MIGRATION = Path(__file__).resolve().parent
manifest = json.loads((MIGRATION / "glossary_preview/manifest.json").read_text(encoding="utf-8"))
source_bytes = (ROOT / manifest["source_path"]).read_bytes()
source = source_bytes.decode("utf-8")
blob_sha = hashlib.sha1(b"blob " + str(len(source_bytes)).encode() + b"\0" + source_bytes).hexdigest()
assert blob_sha == manifest["source_blob_sha"], ("Source changed", blob_sha)
chunks = []
pos = 0
for part in manifest["parts"]:
    p = MIGRATION / part["path"]
    chunk_bytes = p.read_bytes()
    chunk = chunk_bytes.decode("utf-8")
    assert part["start_char"] == pos, ("Gap or overlap", str(p), pos)
    assert part["end_char"] == pos + len(chunk), ("Wrong span", str(p))
    assert part["chars"] == len(chunk), ("Wrong length", str(p))
    chunks.append(chunk_bytes)
    pos += len(chunk)
assert b"".join(chunks) == source_bytes, "Preview files do not reconstruct source bytes"
assert pos == manifest["source_chars"] == len(source), "Source character count mismatch"
assert len(chunks) == manifest["part_count"], "Part count mismatch"
print(f"PASS: {len(chunks)} shards reproduce {len(source_bytes)} source bytes exactly; Git blob {blob_sha}")
