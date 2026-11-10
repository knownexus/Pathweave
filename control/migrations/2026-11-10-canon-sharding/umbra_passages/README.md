# Umbra source-exact paragraph excerpts — NOT CANON

**Non-authoritative engineering preview.** The original numbered ASCENDANT Character Bible (01) and Relationship Map (03) remain authoritative in their tiers on live GitHub main. These excerpts are not an independent character sheet or a replacement canon.

## Coverage and size

| Source domain | Umbra-matched sections | Paragraphs tracked | Exact paragraphs copied | Uncopied, source-locatable | Preview files | Largest file |
|---|---:|---:|---:|---:|---:|---:|
| [Character Bible](character_bible/manifest.json) | 39 | 149 | 64 | 85 | 8 | 11,794 code points |
| [Relationship Map](relationship_map/manifest.json) | 37 | 65 | 46 | 19 | 9 | 11,948 code points |
| **Total** | **76** | **214** | **110** | **104** | **17** | **under 12K** |

Selected passages total approximately **160,880 Unicode code points** (~40,220 estimated tokens across both sources). Each part is at most 12,000 code points (~3,000 estimated tokens). This reduces individual excerpt size, not total repository storage; benchmark against existing targeted GitHub retrieval before claiming API savings.

## Source-exact selection

The two manifests enumerate **every paragraph inside the 76 original sections with a literal Umbra subject hit**. Paragraph boundaries follow two-or-more newline separators. A paragraph is selected if it contains a literal Umbra or Mistress of Shadows alias, or its heading explicitly scopes the content to Umbra. Long paragraphs may be split into multiple source-exact runs.

Every record has the original numbered source, Git blob SHA, section ID, source code-point offsets and selection status. Selected excerpts have part paths and part-local offsets. **All 104 unselected paragraphs remain explicitly mapped to original source offsets**; no original source data is deleted or rewritten.

This intentionally cannot infer that Academy cover Vi, a pronoun, a private reference or an unstated participant means Umbra. Search results are non-exhaustive, non-authoritative candidates, not confirmations of current truth, shared knowledge, consent or relationship status.

## Commands

```bash
python3 control/tools/validate_umbra_passages.py validate
python3 control/tools/validate_umbra_passages.py find "Shadow Adviser" --domain relationship_map --limit 10
python3 control/tools/test_validate_umbra_passages.py
```

**Character Bible parts:** [000](character_bible/parts/part-000.md) · [001](character_bible/parts/part-001.md) · [002](character_bible/parts/part-002.md) · [003](character_bible/parts/part-003.md) · [004](character_bible/parts/part-004.md) · [005](character_bible/parts/part-005.md) · [006](character_bible/parts/part-006.md) · [007](character_bible/parts/part-007.md)

**Relationship Map parts:** [000](relationship_map/parts/part-000.md) · [001](relationship_map/parts/part-001.md) · [002](relationship_map/parts/part-002.md) · [003](relationship_map/parts/part-003.md) · [004](relationship_map/parts/part-004.md) · [005](relationship_map/parts/part-005.md) · [006](relationship_map/parts/part-006.md) · [007](relationship_map/parts/part-007.md) · [008](relationship_map/parts/part-008.md)

[Umbra source-anchored reconciliation pilot](../normalization/pilots/umbra/README.md) · [Section ownership queue](../normalization/README.md)

Original canon, current state, ledger, rules and story routing remain unchanged.
