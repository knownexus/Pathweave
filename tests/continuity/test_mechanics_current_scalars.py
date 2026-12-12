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

### 1.2 Attributes (last exact quantified pre-timeskip snapshot)

The values below remain the last exact pre-timeskip snapshot and must not be treated as current totals.

| Attribute | Current value |
|---|---:|
| Strength | 42,313 |

Historical note only: Normal attributes ×9.99 was never a current active stack.

**Persistent equipment-derived attributes (last explicitly confirmed; not revoked during the timeskip):**

- Strength +8,462
- Agility +10,103
- Willpower +10,302 — **+60,217 total**, the current System equipment cap.

**Active percentage stack after the Aeon True Blessing:**

- Normal attributes ×1.55
- Vitality ×1.65
- Wisdom ×1.56
- Willpower ×1.56 (additive percentage modifiers expressed as final multipliers).

**Per-level progression used to reconcile this total:**

- Old progression text.

### 1.3 Transcendent abilities (confirmed count: 9 — examples)

## SECTION 2 — Chronological Progression Log
Old history.
"""


class FakeSnapshot:
    def __init__(self, files: dict[str, str]):
        self.files = files
        self.sha = "d" * 40

    def read_text(self, path: str) -> str:
        try:
            return self.files[path]
        except KeyError as exc:
            raise FileNotFoundError(path) from exc


def mechanics():
    canon = CanonAccess.resolve(
        FakeSnapshot(
            {
                "control/branch_registry.yaml": REGISTRY,
                "canons/ASCENDANT/02_Phill_Stat_Sheet.md": PHILL_STATS,
            }
        )
    )
    return MechanicsCompiler(canon).compile(("PHILL",))


def graph():
    result = IdentityGraph()
    result.add_entity(EntityRecord("PHILL", "Phill"))
    return result


class CurrentScalarMechanicsTests(unittest.TestCase):
    def test_explicit_current_equipment_cap_is_exposed_without_derived_math(self):
        fact = mechanics().fact("PHILL", "System equipment attribute cap")
        self.assertIsNotNone(fact)
        self.assertEqual(fact.status, MechanicalStatus.CURRENT)
        self.assertEqual(fact.value, "60,217")
        self.assertIn("no arithmetic", fact.note)

    def test_current_equipment_cap_can_be_validated(self):
        report = DeterministicValidator(
            graph(), KnowledgeMatrix(), mechanics=mechanics()
        ).validate(
            DraftContract(
                mechanical_assertions=(
                    MechanicalAssertion(
                        "PHILL", "System equipment attribute cap", "60,217"
                    ),
                )
            )
        )
        self.assertEqual(report.disposition, ValidationDisposition.PASS)

    def test_wrong_equipment_cap_blocks(self):
        report = DeterministicValidator(
            graph(), KnowledgeMatrix(), mechanics=mechanics()
        ).validate(
            DraftContract(
                mechanical_assertions=(
                    MechanicalAssertion(
                        "PHILL", "System equipment attribute cap", "60,000"
                    ),
                )
            )
        )
        self.assertEqual(report.disposition, ValidationDisposition.BLOCK)
        self.assertEqual(report.issues[0].code, "MECHANIC_MISMATCH")

    def test_explicit_active_percentage_stack_is_exposed_as_literal_current_multipliers(self):
        registry = mechanics()
        expected = {
            "Normal attribute multiplier": "1.55",
            "Vitality multiplier": "1.65",
            "Wisdom multiplier": "1.56",
            "Willpower multiplier": "1.56",
        }
        for field, value in expected.items():
            fact = registry.fact("PHILL", field)
            self.assertIsNotNone(fact)
            self.assertEqual(fact.status, MechanicalStatus.CURRENT)
            self.assertEqual(fact.value, value)
            self.assertIn("no percentage conversion", fact.note)

    def test_active_multiplier_parser_is_scoped_to_explicit_active_stack(self):
        fact = mechanics().fact("PHILL", "Normal attribute multiplier")
        self.assertEqual(fact.value, "1.55")
        self.assertNotEqual(fact.value, "9.99")

    def test_current_multiplier_can_be_validated(self):
        report = DeterministicValidator(
            graph(), KnowledgeMatrix(), mechanics=mechanics()
        ).validate(
            DraftContract(
                mechanical_assertions=(
                    MechanicalAssertion("PHILL", "Vitality multiplier", 1.65),
                )
            )
        )
        self.assertEqual(report.disposition, ValidationDisposition.PASS)


if __name__ == "__main__":
    unittest.main()
