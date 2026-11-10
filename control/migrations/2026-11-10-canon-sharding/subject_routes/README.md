# Subject and relationship routes — NON-AUTHORITATIVE preview

The source of truth is still the numbered Character Bible and Relationship Map on live `main`, plus the established stat, retcon and PENDING-ledger precedence. These routes never grant character knowledge or establish a relationship.

## Registered subjects

| Subject | Bible section hits | Relationship Map section hits |
|---|---:|---:|
| Phill | 72 | 77 |
| Mira | 32 | 37 |
| Umbra | 39 | 37 |
| Art | 32 | 36 |
| Goddess Artemis | 37 | 42 |
| Jake Thayne (ambiguous alias) | 55 | 57 |
| Caleb Thayne | 26 | 24 |
| Eve / Nevermore | 23 | 31 |
| Villy | 34 | 23 |
| Blue | 15 | 13 |
| Sylphie | 7 | 6 |
| Morenaga | 8 | 3 |

## Relationship *co-mention* candidates

| Pair | Bible sections | Relationship Map sections |
|---|---:|---:|
| Phill / Umbra | 37 | 37 |
| Phill / Mira | 32 | 36 |
| Phill / Art | 31 | 35 |
| Phill / Eve | 22 | 30 |
| Phill / Jake | 52 | 55 |
| Jake / Villy | 25 | 21 |
| Mira / Art | 25 | 31 |
| Mira / Eve | 17 | 20 |

Counts are literal source-section matches, **not** confirmed current facts, chronological precedence, or distinct substantive events. A broad section may have incidental mentions. Co-mention checks require both aliases in the same blank-line-separated paragraph, which is still only a candidate.

## Usage

```bash
python3 control/tools/validate_subject_route_previews.py validate
python3 control/tools/validate_subject_route_previews.py subject umbra --limit 12
python3 control/tools/validate_subject_route_previews.py subject jake_thayne --limit 12
python3 control/tools/validate_subject_route_previews.py relationship phill_umbra --limit 12
python3 control/tools/test_validate_subject_route_previews.py
```

Every result includes the original numbered source, its blob SHA, source section ID/offsets, and the preview fragment paths needed to inspect the literal passage. Preview routing must not replace live GitHub authority validation.

## Crucial ambiguity safeguards

- `Jake` could mean the real Jake Thayne or Phill's Academy cover name.
- `Mira` must not match Meira Dawnleaf; `Art` must not match Artemis.
- `Vi` and `Nessa` are excluded Academy covers; do not infer real identity or visibility.
- Eve is Nevermore, but bare `Nevermore` may be an institution or location.
- Villy and Billy are not collapsed into one entity.
- PENDING ledger entries override only their exact changed facts; source paragraphs are not presumed current.

Machine files: [catalog.json](catalog.json), [character_bible.json](character_bible.json), [relationship_map.json](relationship_map.json). Original fragments are in the neighboring `*_preview/parts/` directories.
