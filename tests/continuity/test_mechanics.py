from __future__ import annotations

from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))

from pathweave_runtime.canon import CanonAccess
from pathweave_runtime.entities import EntityRecord, IdentityGraph
from pathweave_runtime.knowledge import KnowledgeMatrix
from pathweave_runtime.mechanics import MechanicalStatus, MechanicsCompiler
from pathweave_runtime.validation import (
    DeterministicValidator,
    DraftContract,
    MechanicalAssertion,
    ValidationDisposition,
)


REGISTRY = """project: Pathweave
primary: ASCENDANT
branches:
  ASCENDANT:
    path: canons/ASCENDANT
"""

PHILL_STATS = """# Phill

## SECTION 1 — Current Mechanical State (live canon)

### 1.1 Identity and progression

| Field | Value |
|---|---|
| Race | Human (C) — Level 346 |
| Class | Relentless Hunter — B-grade — Level 350 |
| Profession | Crafter — Level 343 |

### 1.2 Attributes (last exact quantified pre-timeskip snapshot)

The values below remain the last exact pre-timeskip snapshot and must not be treated as current totals.

| Attribute | Current value |
|---|---:|
| Strength | 42,313 |
| Agility | 50,515 |

### 1.3 Transcendent abilities (confirmed count: 9 — examples)

- Confirmed Transcendences remain 9; stable demonstrated cognition remains 1,024 concurrent threads.

## SECTION 2 — Chronological Progression Log
Old history.
"""


class FakeSnapshot:
    def __init__(self, files: dict[str, str]):
        self.files = files
        self.sha = "c" * 40

    def read_text(self, path: str) -> str:
        try:
            return self.files[path]
        except KeyError as exc:
            raise FileNotFoundError(path) from exc


def registry():
    files = {
        "control/branch_registry.yaml": REGISTRY,
        "canons/ASCENDANT/02_Phill_Stat_Sheet.md": PHILL_STATS,
    }
    canon = CanonAccess.resolve(FakeSnapshot(files))
    return MechanicsCompiler(canon).compile(("PHILL",))


def identity_graph():
    graph = IdentityGraph()
    graph.add_entity(EntityRecord("PHILL", "Phill"))
    return graph


class MechanicsTests(unittest.TestCase):
    def test_current_identity_and_snapshot_attributes_are_distinguished(self):
        mechanics = registry()
        self.assertEqual(mechanics.fact("PHILL", "Race").status, MechanicalStatus.CURRENT)
        self.assertEqual(
            mechanics.fact("PHILL", "Strength").status, MechanicalStatus.SNAPSHOT
        )
        self.assertEqual(mechanics.fact("PHILL", "Transcendence count").value, "9")
        self.assertEqual(
            mechanics.fact("PHILL", "Stable demonstrated cognition threads").value,
            "1,024",
        )

    def test_current_mechanical_match_passes(self):
        report = DeterministicValidator(
            identity_graph(), KnowledgeMatrix(), mechanics=registry()
        ).validate(
            DraftContract(
                mechanical_assertions=(
                    MechanicalAssertion("PHILL", "Race", "Human (C) — Level 346"),
                )
            )
        )
        self.assertEqual(report.disposition, ValidationDisposition.PASS)

    def test_wrong_current_mechanical_value_blocks(self):
        report = DeterministicValidator(
            identity_graph(), KnowledgeMatrix(), mechanics=registry()
        ).validate(
            DraftContract(
                mechanical_assertions=(
                    MechanicalAssertion("PHILL", "Transcendence count", 8),
                )
            )
        )
        self.assertEqual(report.disposition, ValidationDisposition.BLOCK)
        self.assertEqual(report.issues[0].code, "MECHANIC_MISMATCH")

    def test_snapshot_cannot_be_presented_as_current(self):
        report = DeterministicValidator(
            identity_graph(), KnowledgeMatrix(), mechanics=registry()
        ).validate(
            DraftContract(
                mechanical_assertions=(
                    MechanicalAssertion("PHILL", "Strength", "42,313"),
                )
            )
        )
        self.assertEqual(report.disposition, ValidationDisposition.BLOCK)
        self.assertEqual(report.issues[0].code, "STALE_MECHANIC_USED_AS_CURRENT")

    def test_snapshot_can_be_referenced_explicitly_as_snapshot(self):
        report = DeterministicValidator(
            identity_graph(), KnowledgeMatrix(), mechanics=registry()
        ).validate(
            DraftContract(
                mechanical_assertions=(
                    MechanicalAssertion(
                        "PHILL", "Strength", "42,313", require_current=False
                    ),
                )
            )
        )
        self.assertEqual(report.disposition, ValidationDisposition.PASS)


if __name__ == "__main__":
    unittest.main()
