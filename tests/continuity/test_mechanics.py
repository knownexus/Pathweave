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

**Floor 95 currentization:** the level progression is explicit, but the resulting native attribute totals, resource pools and unspent Free Points were not numerically reconciled in-scene. The values below remain the last exact pre-timeskip snapshot and must not be treated as current totals.

| Attribute | Current value |
|---|---:|
| Strength | 42,313 |
| Agility | 50,515 |

**Per-level progression used to reconcile this total:**

- Relentless Hunter of Desolation (+60 Per/+40 Agi, +50 Free Points/level) — *pre-B-grade Class; per-level bonuses of the B-grade `[Relentless Hunter of the Living Principle]` (CP024) are not established.*

### 1.3 Transcendent abilities (confirmed count: 9 — examples)

- Confirmed Transcendences remain 9; stable demonstrated cognition remains 1,024 concurrent threads.

## SECTION 2 — Chronological Progression Log
Old history.
"""

MIRA_STATS = """# Mira

## SECTION 1 — Current Mechanical State (live canon)

### 1.1 Identity and progression

| Field | Value |
|---|---|
| Race | [Wood Elf (C)] — Level 349 |
| Class | [Huntress of the Living Wilds] — Level 349 |
| Profession | [Naturalist Field Alchemist] — Level 349 |
| Bloodline | None |

**Current level status:** Race/Class/Profession **349/349/349** remains the last and current confirmed ASCENDANT state. Mira deliberately remained at the C-grade ceiling through Floors 81–94, and no B-grade evolution is established.

### 1.2 Path skills — [The Living Hunt]

| Skill | Rarity (as originally listed) | Function |
|---|---|---|
| [Living Trail] | Epic | Tracks living beings. |

## SECTION 2 — Chronological Progression Log
Old history.
"""

MIRA_STATS_WITHOUT_SHARED_GRADE = """# Mira

## SECTION 1 — Current Mechanical State (live canon)

### 1.1 Identity and progression

| Field | Value |
|---|---|
| Race | [Wood Elf (C)] — Level 349 |
| Class | [Huntress of the Living Wilds] — Level 349 |
| Profession | [Naturalist Field Alchemist] — Level 349 |

### 1.2 Path skills — [The Living Hunt]
No grade statement.

## SECTION 2 — Chronological Progression Log
Old history.
"""

MIRA_STATS_WITH_MISMATCHED_SHARED_GRADE = MIRA_STATS.replace(
    "Race/Class/Profession **349/349/349**",
    "Race/Class/Profession **348/349/349**",
)


class FakeSnapshot:
    def __init__(self, files: dict[str, str]):
        self.files = files
        self.sha = "c" * 40

    def read_text(self, path: str) -> str:
        try:
            return self.files[path]
        except KeyError as exc:
            raise FileNotFoundError(path) from exc


def registry(
    entity_ids: tuple[str, ...] = ("PHILL",),
    *,
    mira_stats: str = MIRA_STATS,
):
    files = {
        "control/branch_registry.yaml": REGISTRY,
        "canons/ASCENDANT/02_Phill_Stat_Sheet.md": PHILL_STATS,
        "canons/ASCENDANT/02b_Mira_Stat_Sheet.md": mira_stats,
    }
    canon = CanonAccess.resolve(FakeSnapshot(files))
    return MechanicsCompiler(canon).compile(entity_ids)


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

    def test_explicit_identity_rows_expose_exact_level_scalars_without_calculation(self):
        mechanics = registry(("PHILL", "MIRA"))
        self.assertEqual(mechanics.fact("PHILL", "Race level").value, "346")
        self.assertEqual(mechanics.fact("PHILL", "Class level").value, "350")
        self.assertEqual(mechanics.fact("PHILL", "Profession level").value, "343")
        self.assertEqual(mechanics.fact("MIRA", "Race level").value, "349")
        self.assertEqual(mechanics.fact("MIRA", "Class level").value, "349")
        self.assertEqual(mechanics.fact("MIRA", "Profession level").value, "349")
        self.assertEqual(
            mechanics.fact("MIRA", "Class level").status,
            MechanicalStatus.CURRENT,
        )

    def test_literal_or_explicit_shared_grade_markers_expose_narrow_grade_scalars(self):
        mechanics = registry(("PHILL", "MIRA"))
        self.assertEqual(mechanics.fact("PHILL", "Race grade").value, "C-grade")
        self.assertEqual(mechanics.fact("PHILL", "Class grade").value, "B-grade")
        self.assertEqual(mechanics.fact("MIRA", "Race grade").value, "C-grade")
        self.assertEqual(mechanics.fact("MIRA", "Class grade").value, "C-grade")
        self.assertEqual(mechanics.fact("MIRA", "Profession grade").value, "C-grade")
        self.assertIn(
            "no grade inference",
            mechanics.fact("MIRA", "Class grade").note,
        )

    def test_shared_grade_is_not_inferred_without_explicit_status_sentence(self):
        mechanics = registry(
            ("MIRA",), mira_stats=MIRA_STATS_WITHOUT_SHARED_GRADE
        )
        self.assertEqual(mechanics.fact("MIRA", "Race grade").value, "C-grade")
        self.assertIsNone(mechanics.fact("MIRA", "Class grade"))
        self.assertIsNone(mechanics.fact("MIRA", "Profession grade"))

    def test_stale_shared_grade_sentence_is_rejected_when_levels_do_not_match_table(self):
        mechanics = registry(
            ("MIRA",), mira_stats=MIRA_STATS_WITH_MISMATCHED_SHARED_GRADE
        )
        self.assertEqual(mechanics.fact("MIRA", "Race grade").value, "C-grade")
        self.assertIsNone(mechanics.fact("MIRA", "Class grade"))
        self.assertIsNone(mechanics.fact("MIRA", "Profession grade"))

    def test_explicit_current_uncertainty_states_are_first_class_facts(self):
        mechanics = registry()
        for field in (
            "Native attribute totals reconciliation state",
            "Resource pools reconciliation state",
            "Unspent Free Points reconciliation state",
        ):
            fact = mechanics.fact("PHILL", field)
            self.assertIsNotNone(fact)
            self.assertEqual(fact.status, MechanicalStatus.CURRENT)
            self.assertEqual(fact.value, "not numerically reconciled")
            self.assertIn("not a derived value", fact.note)

        bonuses = mechanics.fact("PHILL", "B-grade Class per-level bonuses state")
        self.assertIsNotNone(bonuses)
        self.assertEqual(bonuses.status, MechanicalStatus.CURRENT)
        self.assertEqual(bonuses.value, "not established")
        self.assertIn("no bonus values were inferred", bonuses.note)

    def test_uncertainty_state_can_be_validated_without_inventing_missing_value(self):
        report = DeterministicValidator(
            identity_graph(), KnowledgeMatrix(), mechanics=registry()
        ).validate(
            DraftContract(
                mechanical_assertions=(
                    MechanicalAssertion(
                        "PHILL",
                        "Resource pools reconciliation state",
                        "not numerically reconciled",
                    ),
                    MechanicalAssertion(
                        "PHILL",
                        "B-grade Class per-level bonuses state",
                        "not established",
                    ),
                )
            )
        )
        self.assertEqual(report.disposition, ValidationDisposition.PASS)

    def test_invented_current_resource_pool_still_fails_closed(self):
        report = DeterministicValidator(
            identity_graph(), KnowledgeMatrix(), mechanics=registry()
        ).validate(
            DraftContract(
                mechanical_assertions=(
                    MechanicalAssertion("PHILL", "Resource pools", "999,999"),
                )
            )
        )
        self.assertEqual(report.disposition, ValidationDisposition.RETRIEVE)
        self.assertEqual(report.issues[0].code, "MECHANIC_UNRESOLVED")

    def test_current_level_scalar_mechanical_match_passes(self):
        report = DeterministicValidator(
            identity_graph(), KnowledgeMatrix(), mechanics=registry()
        ).validate(
            DraftContract(
                mechanical_assertions=(
                    MechanicalAssertion("PHILL", "Class level", 350),
                )
            )
        )
        self.assertEqual(report.disposition, ValidationDisposition.PASS)

    def test_current_grade_scalar_mechanical_match_passes(self):
        report = DeterministicValidator(
            identity_graph(), KnowledgeMatrix(), mechanics=registry()
        ).validate(
            DraftContract(
                mechanical_assertions=(
                    MechanicalAssertion("PHILL", "Class grade", "B-grade"),
                )
            )
        )
        self.assertEqual(report.disposition, ValidationDisposition.PASS)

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
