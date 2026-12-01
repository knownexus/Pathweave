# ROOT transcript tail ingest — 2026-12-01

Four segments were packaged from full chat exports supplied on 2026-11-30 / 2026-12-01 (Foxes and butterflies, Flirt eve, New Canon, Branch · Roleplay as Mira, plus a 757-message Canon export used only for comparison). Only text **not already held** by a ROOT package was packaged. Message bodies are exact; each segment file carries a small framing header written at ingest (title with range, `Segment:` / `Source export:` / `Segment note:` lines). Message numbers inside a package are that package's own retained-message ordinals; source-export ranges are in each title.

## New packages

| Package | Source segment | Role |
|---|---|---|
| `TX-ROOT-20261201-001` | Flirt eve msgs 267–797 | Main line after `TX-ROOT-20261010-001` (ends at its Message 1789): fox-name question onward, then the Flirt branch to the Aeon/Derek-A/Derek-1/Derek-I exchange (Flirt msgs 787–789). |
| `TX-ROOT-20261201-003` | New Canon msgs 1–448 | Opens "Can you access Flirt Eve?" and carries Flirt eve forward; precedes the text already held as `TX-ROOT-20260927-001`. |
| `TX-ROOT-20261201-002` | Foxes and butterflies msgs 1159–1166 | **Alternate fork.** Same text as Flirt eve up to Foxes 1158 / Flirt 556, then a different user message (melee, dungeon run) and an export/context-compaction exchange. Not the line New Canon continues. |
| `TX-ROOT-20261130-001` | Branch msgs 1485–1732 | **Alternate fork** from `TX-ROOT-20261010-001` at about its Message 1479 (Blue and the pajamas, then the Leonard corridor). Nothing else continues it. Msg 1485 (user) is shared with the main line and included only to open the first exchange. |

## Chain (as established by text overlap)

1. `TX-ROOT-20261010-001` (Mira source, to Message 1789)
2. Flirt eve msgs 1–266 overlap that source's Messages ~1521–1789 (not repackaged), then `TX-ROOT-20261201-001`
3. `TX-ROOT-20261201-003` (New Canon 1–448)
4. `TX-ROOT-20260927-001` (= New Canon msgs 449–1414, identical, 966 messages)

Forks: `TX-ROOT-20261201-002` (from Flirt eve ~556) and `TX-ROOT-20261130-001` (from the Mira source ~1479).

## Evidence, and what it does not show

- Overlap was measured by shared 6-word sequences after removing speaker labels, because the Mira source is normalized (`Name:` lines) and the exports are plain turns. It supports "same conversation text", not byte identity.
- The link Flirt eve → New Canon is New Canon's own opening reply naming Aeon / Derek-A / Derek-1 / Derek-I; those names do appear at Flirt msgs 787–789.
- `GAP-ROOT-20261010-001` (Flirt eve → FE2) is **not** closed here. The ingest note defining it does not define FE2; reading FE2 as the New Canon chat is an inference. Closing the gap, callback indexing and any canon promotion belong to `[[sync]]`. The gap file is unchanged.
- The exports record uncaptured replies ("a question is followed directly by another question"); gaps of that kind may exist inside any segment.
- Which fork is canonical is not decided here. Exports carry no timestamps, so order comes from content only.
- The four `TX-ROOT-20261020-*` live spools overlap none of these sources (compared, not read in full).
