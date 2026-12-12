from __future__ import annotations

import hashlib
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))

from pathweave_runtime.canon import CanonAccess
from pathweave_runtime.evidence import ExactEvidenceResolver
from pathweave_runtime.retrieval import RetrievalRouter


REGISTRY = """project: Pathweave
primary: ASCENDANT
branches:
  ASCENDANT:
    path: canons/ASCENDANT
"""

REVERSE = """| Topic / retrieval key | Present authority to check first | Callback | Exact source route | Knowledge / caution |
|---|---|---|---|---|
| Jake potion wiggle clip | Relationship Map | [017] | TX-ASC-20261020-012 | Private media consent; exact source required. |
"""

CALLBACK_INDEX = """| Chunk | Source coverage | Focus | Status |
|---|---|---|---|
| [017](017.md) | sealed spool | Jake potion wiggle clip | indexed |
"""

GUARDS = """| Callback | Guard |
|---|---|
| Jake potion wiggle clip — [017] | Artemis-only private sharing. |
"""

CALLBACK_017 = """# Callback 017
**Sealed package:** `TX-ASC-20261020-012` holds this spool byte-for-byte.
## Jake potion wiggle clip
Jake explicitly consented to Artemis-only private sharing.
"""

SHARD_1 = """USER:
Other unrelated conversation.

ASSISTANT:
Nothing about the clip here.
"""

SHARD_2 = """USER:
It loops well, and it is a prolonged wiggle. You had just made your potion stable.

ASSISTANT:
Jake: "Privately. Her. Nobody else."

USER:
You sure? I can not send it.

ASSISTANT:
Jake: "Yeah. I'm sure. To Artemis. Privately. Send it."
Art: "Fair. Consent boundaries."
"""

SHA_1 = hashlib.sha256(SHARD_1.encode("utf-8")).hexdigest()
SHA_2 = hashlib.sha256(SHARD_2.encode("utf-8")).hexdigest()

PACKAGES = """schema: pathweave-transcript-package-index/v1
packages:
  - order: 064
    id: TX-ASC-20261020-012
    date: 2026-10-20
    manifest: transcripts/sessions/2026-10-20/TX-ASC-20261020-012/manifest.yaml
"""

MANIFEST = f"""schema: pathweave-transcript-package/v1
transcript_id: TX-ASC-20261020-012
canon: ASCENDANT
status: immutable
canon_effect: evidence_only
parts:
  - sequence: 001
    file: shard-001.md
    git_blob: abc
    sha256: {SHA_1}
    messages_start: 0001
    messages_end: 0099
  - sequence: 002
    file: shard-002.md
    git_blob: def
    sha256: {SHA_2}
    messages_start: 0100
    messages_end: 0132
"""


class FakeSnapshot:
    def __init__(self, files: dict[str, str]):
        self.files = files
        self.sha = "f" * 40

    def read_text(self, path: str) -> str:
        try:
            return self.files[path]
        except KeyError as exc:
            raise FileNotFoundError(path) from exc


def files(manifest: str = MANIFEST, shard2: str = SHARD_2):
    return {
        "control/branch_registry.yaml": REGISTRY,
        "canons/ASCENDANT/reference/00_REVERSE_PROVENANCE_MAP.md": REVERSE,
        "canons/ASCENDANT/reference/transcript_callback_index/00_TRANSCRIPT_CALLBACK_INDEX.md": CALLBACK_INDEX,
        "canons/ASCENDANT/reference/00_CALLBACK_KNOWLEDGE_BOUNDARIES.md": GUARDS,
        "canons/ASCENDANT/reference/transcript_callback_index/017.md": CALLBACK_017,
        "canons/ASCENDANT/transcripts/packages.yaml": PACKAGES,
        "canons/ASCENDANT/transcripts/sessions/2026-10-20/TX-ASC-20261020-012/manifest.yaml": manifest,
        "canons/ASCENDANT/transcripts/sessions/2026-10-20/TX-ASC-20261020-012/shard-001.md": SHARD_1,
        "canons/ASCENDANT/transcripts/sessions/2026-10-20/TX-ASC-20261020-012/shard-002.md": shard2,
    }


class EvidenceResolverTests(unittest.TestCase):
    def test_sensitive_callback_resolves_to_hash_verified_matching_shard(self):
        canon = CanonAccess.resolve(FakeSnapshot(files()))
        packet = ExactEvidenceResolver(canon, RetrievalRouter(canon)).resolve(
            "Jake potion wiggle clip"
        )
        self.assertTrue(packet.exact_source_verified)
        self.assertEqual(packet.windows[0].package_id, "TX-ASC-20261020-012")
        self.assertTrue(packet.windows[0].hash_verified)
        self.assertTrue(packet.windows[0].shard_path.endswith("shard-002.md"))
        self.assertIn("To Artemis. Privately. Send it.", packet.windows[0].excerpt)
        self.assertIsNone(packet.unresolved_reason)

    def test_hash_mismatch_fails_closed(self):
        canon = CanonAccess.resolve(FakeSnapshot(files(shard2=SHARD_2 + "tampered")))
        packet = ExactEvidenceResolver(canon).resolve("Jake potion wiggle clip")
        self.assertFalse(packet.exact_source_verified)
        self.assertIn("hash", packet.unresolved_reason.casefold())

    def test_non_immutable_manifest_is_not_exact_evidence(self):
        manifest = MANIFEST.replace("status: immutable", "status: mutable")
        canon = CanonAccess.resolve(FakeSnapshot(files(manifest=manifest)))
        packet = ExactEvidenceResolver(canon).resolve("Jake potion wiggle clip")
        self.assertFalse(packet.exact_source_verified)
        self.assertIn("No transcript shard", packet.unresolved_reason)


if __name__ == "__main__":
    unittest.main()
