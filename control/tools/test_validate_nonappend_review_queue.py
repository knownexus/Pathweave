#!/usr/bin/env python3
"""Integrity and non-promotion regressions for nonappend semantic triage."""
from __future__ import annotations
import json
from pathlib import Path
import shutil
import tempfile
import unittest

from validate_nonappend_delta_preview import BASE, EXPECTED, ROOT
from validate_nonappend_review_queue import QUEUE_PATH, ReviewQueueError, audit


class ReviewQueueTests(unittest.TestCase):
    def test_all_26_cases_stay_open_and_anchored(self):
        receipt = audit(ROOT)
        self.assertEqual(receipt["status"], "PASS")
        self.assertEqual(receipt["review_cases"], 26)
        self.assertEqual(receipt["open_cases"], 26)
        self.assertEqual(receipt["cutover_status"], "BLOCKED")
        self.assertEqual(receipt["by_domain"], {
            "current_state": 7, "phill_stats": 5, "live_ledger": 14,
        })

    def _fixture(self, dst: Path) -> Path:
        shutil.copytree(ROOT / BASE, dst / BASE)
        for info in EXPECTED.values():
            path = "canons/ASCENDANT/" + info["filename"]
            (dst / path).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / path, dst / path)
        return dst / QUEUE_PATH

    def test_removed_review_case_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            queue_path = self._fixture(Path(tmp))
            data = json.loads(queue_path.read_text(encoding="utf-8"))
            data["items"].pop()
            queue_path.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaises(ReviewQueueError):
                audit(Path(tmp))

    def test_forged_activation_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            queue_path = self._fixture(Path(tmp))
            data = json.loads(queue_path.read_text(encoding="utf-8"))
            data["items"][0]["can_activate_without_review"] = True
            queue_path.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaises(ReviewQueueError):
                audit(Path(tmp))


if __name__ == "__main__":
    unittest.main()
