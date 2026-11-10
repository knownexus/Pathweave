#!/usr/bin/env python3
"""Regression tests for the source-crosschecked Umbra draft."""
from __future__ import annotations

import json
from pathlib import Path
import shutil
import tempfile
import unittest

from validate_reconciliation_pilot import (
    ALLOWED_SOURCE_PATHS, RELATIVE,
    ReconciliationValidationError, validate,
)

ROOT = Path(__file__).resolve().parents[2]


class UmbraReconciliationTests(unittest.TestCase):
    def test_valid_grounded_pilot(self):
        result = validate(ROOT)
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["claims"], 20)
        self.assertEqual(result["source_anchors"], 44)
        self.assertEqual(result["authority_mode"], "preview_only")

    def fixture(self, root: Path) -> Path:
        for path in ALLOWED_SOURCE_PATHS.values():
            dest = root / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / path, dest)
        folder = root / RELATIVE
        folder.mkdir(parents=True, exist_ok=True)
        for name in ("claims.json", "PERSONA_DRAFT.md", "RELATIONSHIP_DRAFT.md"):
            shutil.copy2(ROOT / RELATIVE / name, folder / name)
        return folder / "claims.json"

    def test_quote_tampering_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = self.fixture(Path(tmp))
            data = json.loads(path.read_text(encoding="utf-8"))
            data["claims"][0]["evidence"][0]["exact_text"] += " invented"
            path.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaises(ReconciliationValidationError):
                validate(Path(tmp))

    def test_missing_claim_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = self.fixture(Path(tmp))
            data = json.loads(path.read_text(encoding="utf-8"))
            data["claims"].pop(4)
            path.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaises(ReconciliationValidationError):
                validate(Path(tmp))

    def test_premature_authority_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = self.fixture(Path(tmp))
            data = json.loads(path.read_text(encoding="utf-8"))
            data["authority_mode"] = "active"
            path.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaises(ReconciliationValidationError):
                validate(Path(tmp))

    def test_stale_higher_authority_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = self.fixture(Path(tmp))
            data = json.loads(path.read_text(encoding="utf-8"))
            source = Path(tmp) / data["sources"]["relationships"]["path"]
            source.write_bytes(source.read_bytes() + b"\n")
            with self.assertRaises(ReconciliationValidationError):
                validate(Path(tmp))


if __name__ == "__main__":
    unittest.main()
