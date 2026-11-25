#!/usr/bin/env python3
"""Self-test for control/tools/scene_registry.py (skipped without PyYAML)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import scene_registry as sr

if sr.yaml is None:
    print("PyYAML missing; test skipped")
    sys.exit(0)
assert sr.norm("The Mirror Gallery.") == "mirror gallery"
assert sr.norm("Aeon’s study") == "aeon's study"
errs = sr.check()
assert not errs, errs
reg = sr.Registry()
assert reg.resolve_loc("Minaga's labyrinth (Mirror Gallery)") == {"LOC-mirror-gallery"}
assert reg.resolve_loc("Mirror Gallery (west wing)") == {"LOC-mirror-gallery"}
assert reg.resolve_char("Hilda") == {"CHR-hilda"}
assert reg.resolve_loc("a place that does not exist") == set()
print("scene registry tests passed")
