# Mixed-topic owner-unit routes — NOT CANON

This engineering preview covers **all 116 previously unowned source sections** in original ASCENDANT Character Bible and Relationship Map, at exact Unicode source offsets. No source file is edited. Every original source unit is accounted for.

| Source | Review sections | Source units | Leading bold labels | Candidate hints | Unassigned | Review files |
|---|---:|---:|---:|---:|---:|---:|
| Character Bible | 54 | 863 | 223 | 66 | 797 | 11 |
| Relationship Map | 62 | 804 | 192 | 28 | 776 | 10 |
| Total | 116 | 1,667 | 415 | 94 | 1,573 | 21 |

The splitting rule preserves text exactly: after physical newlines and at inline dash/bold-label boundaries. Some lines contain many characters, events and knowledge scopes; an apparent label does not resolve the line. Each unit records original numbered file/section, exact character span, explicit leading label where present, an optional *candidate-only* owner hint and keyword risk flags.

Only exact leading labels from a whitelist produce hints, not bare mentions. Academy Jake and Vi do **not** automatically imply Jake Thayne or Umbra. Risk flags are crude string searches, not claims about truth, consent or mechanical authority. Every unit remains non-authoritative, and every parent section remains \`reconciliation_required\`.

## Files and commands

- [Character Bible manifest](character_bible/manifest.json) and its 11 small review parts
- [Relationship Map manifest](relationship_map/manifest.json) and its 10 small review parts
- [Cutover blocker: frozen source versus newer main](BASELINE_DRIFT.md)

Run these locally from the repository:

    python3 control/tools/validate_mixed_owner_units.py validate
    python3 control/tools/validate_mixed_owner_units.py route --domain character_bible --hint characters/umbra
    python3 control/tools/validate_mixed_owner_units.py route --domain relationship_map --hint relationships/phill_umbra
    python3 control/tools/test_validate_mixed_owner_units.py

The CLI returns original source offsets and labels, not new canonical facts. A future owner decision requires direct source reconciliation with newer main, current state, stat sheets, Character Bible, Relationship Map, retcons and the exact PENDING ledger entries it affects.
