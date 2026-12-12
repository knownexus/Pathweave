from __future__ import annotations

from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))

from pathweave_runtime.canon import CanonAccess
from pathweave_runtime.retrieval import RetrievalRouter


REGISTRY = """project: Pathweave
primary: ASCENDANT
branches:
  ASCENDANT:
    path: canons/ASCENDANT
"""

REVERSE = """# Reverse

| Topic / retrieval key | Present authority to check first | Callback | Exact source route | Knowledge / caution |
|---|---|---|---|---|
| Jake potion wiggle clip | relationships/knowledge boundaries | [017] | TX-ASC-EXAMPLE shard 1 | Artemis-only private media; boundary travels with callback. |
| Garden gnome joke | timeline | [000] | TX-ROOT-EXAMPLE shard 2 | Low-risk scene callback. |
"""

CALLBACKS = """# Callback index

| Chunk | Source coverage | Focus | Status |
|---|---|---|---|
| [000](000.md) | TX-ROOT-EXAMPLE | garden gnome joke, early banter | indexed |
| [017](017.md) | TX-ASC-EXAMPLE | Jake potion wiggle clip, private Artemis sharing | indexed |

| [025](025.md) | TX-ASC-LATER | later callback after a blank separator | indexed |

## End
"""

GUARDS = """# Guards

| Callback | Guard |
|---|---|
| Jake potion wiggle clip — [017] | Private media. Jake consented to Artemis-only delivery; do not generalize distribution. |
| Something else — [025] | Scene-scoped only. |
"""


class FakeSnapshot:
    def __init__(self, files: dict[str, str]):
        self.files = files
        self.sha = "b" * 40

    def read_text(self, path: str) -> str:
        try:
            return self.files[path]
        except KeyError as exc:
            raise FileNotFoundError(path) from exc


def router() -> RetrievalRouter:
    files = {
        "control/branch_registry.yaml": REGISTRY,
        "canons/ASCENDANT/reference/00_REVERSE_PROVENANCE_MAP.md": REVERSE,
        "canons/ASCENDANT/reference/transcript_callback_index/00_TRANSCRIPT_CALLBACK_INDEX.md": CALLBACKS,
        "canons/ASCENDANT/reference/00_CALLBACK_KNOWLEDGE_BOUNDARIES.md": GUARDS,
    }
    return RetrievalRouter(CanonAccess.resolve(FakeSnapshot(files)))


class RetrievalTests(unittest.TestCase):
    def test_sensitive_route_carries_chunk_guard_and_exact_source_requirement(self):
        result = router().route("Jake potion wiggle clip")
        self.assertEqual(result.provenance_routes[0].callback_refs, ("017",))
        self.assertTrue(result.exact_source_required)
        self.assertIn("017", {chunk.chunk_id for chunk in result.callback_chunks})
        self.assertTrue(
            any("Artemis-only" in guard.guard for guard in result.knowledge_guards)
        )
        payload = result.as_dict()
        self.assertEqual(payload["provenance_routes"][0]["authority"], "router_only")
        self.assertEqual(payload["knowledge_guards"][0]["authority"], "guard_only")

    def test_callback_manifest_survives_blank_visual_separator(self):
        ids = {chunk.chunk_id for chunk in router().callback_chunks()}
        self.assertEqual(ids, {"000", "017", "025"})

    def test_direct_callback_search_does_not_require_reverse_route(self):
        result = router().route("garden gnome")
        self.assertIn("000", {chunk.chunk_id for chunk in result.callback_chunks})
        self.assertTrue(
            any(route.topic == "Garden gnome joke" for route in result.provenance_routes)
        )


if __name__ == "__main__":
    unittest.main()
