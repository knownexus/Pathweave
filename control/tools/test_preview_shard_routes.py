#!/usr/bin/env python3
"""Regression tests for preview-only, fail-closed routing."""
from __future__ import annotations

import json
from pathlib import Path
import shutil
import tempfile
import unittest

from preview_shard_routes import (
    DEFAULT_MANIFEST,
    PreviewRouteError,
    lookup,
    validate_preview,
)

REAL_ROOT = Path(__file__).resolve().parents[2]


class PreviewShardRoutesTests(unittest.TestCase):
    def test_source_exact_and_preview_only(self):
        result = validate_preview(REAL_ROOT)
        self.assertEqual(result["authority_mode"], "preview_only")
        self.assertEqual(result["part_count"], 9)
        self.assertEqual(result["heading_routes"], 35)

    def test_heading_lookup(self):
        hits = lookup(REAL_ROOT, "Places")
        self.assertTrue(any(r["heading"] == "## Places" for r in hits))
        self.assertTrue(all(r["authority_mode"] == "preview_only" for r in hits))
        self.assertTrue(all(r["source_path"].startswith("canons/ASCENDANT/") for r in hits))

    def _copy_pilot(self, target: Path) -> Path:
        original = REAL_ROOT / DEFAULT_MANIFEST
        new_mf = target / DEFAULT_MANIFEST
        new_mf.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(original, new_mf)
        data = json.loads(new_mf.read_text(encoding="utf-8"))
        src = REAL_ROOT / data["source_path"]
        new_src = target / data["source_path"]
        new_src.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, new_src)
        for part in data["parts"]:
            path = original.parent.parent / part["path"]
            copy = new_mf.parent.parent / part["path"]
            copy.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, copy)
        return new_mf

    def test_mutated_shard_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            mf = self._copy_pilot(root)
            data = json.loads(mf.read_text(encoding="utf-8"))
            part = mf.parent.parent / data["parts"][1]["path"]
            part.write_text(part.read_text(encoding="utf-8") + "x", encoding="utf-8")
            with self.assertRaises(PreviewRouteError):
                validate_preview(root)

    def test_stale_source_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            mf = self._copy_pilot(root)
            data = json.loads(mf.read_text(encoding="utf-8"))
            source = root / data["source_path"]
            source.write_text(source.read_text(encoding="utf-8") + "\n", encoding="utf-8")
            with self.assertRaises(PreviewRouteError):
                validate_preview(root)

    def test_non_authoritative_mode_enforced(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            mf = self._copy_pilot(root)
            data = json.loads(mf.read_text(encoding="utf-8"))
            data["authority_mode"] = "active"
            mf.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaises(PreviewRouteError):
                validate_preview(root)

    def test_path_traversal_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            mf = self._copy_pilot(root)
            data = json.loads(mf.read_text(encoding="utf-8"))
            data["parts"][0]["path"] = "../../outside.md"
            mf.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaises(PreviewRouteError):
                validate_preview(root)

    def test_missing_route_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            mf = self._copy_pilot(root)
            data = json.loads(mf.read_text(encoding="utf-8"))
            del data["heading_routes"][4]
            mf.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaises(PreviewRouteError):
                validate_preview(root)


if __name__ == "__main__":
    unittest.main()
