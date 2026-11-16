#!/usr/bin/env python3
"""Regression fixtures for the bounded scene hotspot guard."""
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "control" / "tools"))
from scene_continuity_guard import review, validate_scene  # noqa: E402


class SceneGuardTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = ROOT / "control/runtime/examples/ascendant_training_hall_20261116.json"
        cls.scene = json.loads(path.read_text(encoding="utf-8"))

    def test_schema(self):
        validate_scene(self.scene)

    def test_rejects_fake_approval_severity(self):
        data = json.loads(json.dumps(self.scene))
        data["hotspots"][0]["severity"] = "PASS"
        with self.assertRaisesRegex(ValueError, "cannot issue"):
            validate_scene(data)

    def test_regression_valdemar_untouchable_shadows(self):
        # This is the actual flawed attempted correction, condensed.
        bad = ("Valdemar caught sight of Phill approaching just as one of "
               "the shadows came at him from behind.\n"
               "He ducked, caught its arm and drove it bodily into another.")
        self.assertIn("valdemar-contact", {x["id"] for x in review(self.scene, bad)})

    def test_direct_grab(self):
        self.assertIn("valdemar-contact",
                      {x["id"] for x in review(self.scene, "Valdemar grabbed a shadow and threw it aside.")})

    def test_valid_shadow_noncontact(self):
        good = "Valdemar ducked between the untouchable shadows, laughing, and resumed his footwork."
        self.assertEqual([], review(self.scene, good))

    def test_knowledge_leak_is_flagged(self):
        bad = "Jake: So Art is Nessa. I knew it all along!"
        self.assertIn("nessa-knowledge", {x["id"] for x in review(self.scene, bad)})

    def test_pending_best_man_flagged(self):
        bad = "Jake agreed to be Phill's best man after breakfast."
        self.assertIn("best-man-premature", {x["id"] for x in review(self.scene, bad)})

    def test_intention_not_acceptance(self):
        good = "Phill intends to ask Jake to be his best man, but hasn't done so yet."
        self.assertEqual([], review(self.scene, good))

    def test_no_semantic_guarantee(self):
        # This differently phrased contradiction can evade lexical guards;
        # the tool must never claim a semantic PASS.
        unseen_bad = "The shadow's wrist remained trapped between Valdemar's fingers."
        self.assertEqual([], review(self.scene, unseen_bad))


if __name__ == "__main__":
    unittest.main(verbosity=2)
