# Phase 4a: pinned numbered-canon heading locator — NOT CANON

**Engineering status:** Preview only. GitHub `main` is the live and only authoritative repository. The seven per-domain indexes are version-pinned **navigation data**, not character/relationship/mechanics knowledge or a substitute for PENDING ledger, stat priorities or active story state.

Observed `main`: `15ee59d84228d381ba65e796758bf12a8d0b0df3`; frozen source baseline: `8a014271b84085fb27a954bf012f9b9fc0f20807`. An updated `main` makes these line locators **stale**.

## What is indexed

| Numbered source | Literal Markdown headings | Compact index bytes | Full source bytes |
|---|---:|---:|---:|
| `00_CURRENT_STATE.md` | 9 | 815 | 15,093 |
| `01_Character_Bible.md` | 296 | 15,450 | 313,977 |
| `02_Phill_Stat_Sheet.md` | 86 | 5,791 | 118,736 |
| `03_Relationship_Map.md` | 150 | 9,789 | 205,435 |
| `07b_Mechanics_Reference.md` | 105 | 7,984 | 176,929 |
| `10_World_Glossary.md` | 36 | 2,668 | 84,571 |
| `11_LIVE_SESSION_LEDGER.md` | 25 | 2,377 | 13,655 |
| **Total** | **707** | **44,874** | **928,396** |

An additional 4,918-byte `manifest.json` pins the observed SHA, original Git blobs, index blobs, file paths, line counts, coverage and preview-only status. The indexes store exact Markdown headings as compact tuples:

`[source_line, heading_depth, literal_heading_title, scoped_section_end_line, parent_heading_index]`

The scoped section end is immediately before the next heading of equal or shallower depth, or EOF. Returned search results recommend an initial **12-line-or-shorter** read starting at the heading. This keeps the first retrieval bounded even for very long sections; expand later as needed. Indexes do not contain the canonical prose.

The validator reconstructs the pinned observed Git blob bytes from the already validated append-only and nonappend overlays, then compares every heading tuple, source blob, line count and index hash. A changed source, broken route, missing heading or attempted promotion is rejected. These checks are local to the frozen snapshot; **they do not check GitHub for new commits**.

## Using it safely

First independently fetch the latest live GitHub `main` HEAD. In the historical pinned example below it was `15ee59d8...`. If current `main` is different, **stop and rebuild**; don't pass the historical SHA simply to defeat the guard.

```bash
python3 control/tools/route_canon_heading_locator.py validate
python3 control/tools/route_canon_heading_locator.py stats
python3 control/tools/route_canon_heading_locator.py find "Mira" \
  --domain relationship_map --live-main-sha 15ee59d84228d381ba65e796758bf12a8d0b0df3
python3 control/tools/route_canon_heading_locator.py find "The Abyss That Remembers You" \
  --domain phill_stats --live-main-sha 15ee59d84228d381ba65e796758bf12a8d0b0df3
python3 control/tools/route_canon_heading_locator.py route phill_stats:h0049 \
  --live-main-sha 15ee59d84228d381ba65e796758bf12a8d0b0df3
python3 control/tools/test_route_canon_heading_locator.py
```

`find` searches only heading titles using literal case-insensitive substring matching; it is neither semantic search nor a full-text index. Results include canonical source path, pinned source SHA, section start/end, parent heading and a bounded initial line-range read suggestion. Perform that read **from the canonical numbered file** at the same pinned ref, not from a preview file. Then apply normal canon hierarchy and knowledge-boundary checks before using facts in RP.

The tool requires an externally verified same-`main` SHA for `find` and `route`. It cannot independently establish freshness, and a caller passing a guessed or cached SHA defeats the safety contract. `validate` and `stats` work offline as historical engineering checks.

## Noncoverage and decision

- **No body-only literal matches:** "Aven" has no Relationship Map heading in this source snapshot. That tells you nothing about whether that character appears in its prose or what any character knows.
- **No transcripts/chapters or all numbered files:** for prior events, jokes, promises, consent and hidden knowledge, use the live reverse-provenance map, callback index, package manifests and knowledge-boundary map according to `control/00d_Runtime_Fast_Path.md`.
- **No implicit authority or timing:** even an exact title may be an outdated section. Current state, PENDING ledger and stat sheets still decide present truth.
- **No full cost claim:** seven index files are smaller than seven full source files, but real cold-start discovery and search misses can cost requests/tokens. Benchmark those before any runtime integration.
- **No cutover:** no main, branch registry, current state, ledger, official source or runtime command was changed.

Follow-up should test index refresh on live `main`, add safe body-only literal locators if valuable, and measure real callback/query success against the existing source-targeted read flow. Do not replace higher-priority canon with this index.
