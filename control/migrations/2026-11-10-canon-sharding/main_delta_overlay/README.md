# Newer-main append-only overlay — NOT CANON

The official live story remains on GitHub `main`. This is a **source-exact, read-only migration preview**, not a replacement for any numbered canon document.

Observed main: `15ee59d84228d381ba65e796758bf12a8d0b0df3`; frozen baseline: `8a014271b84085fb27a954bf012f9b9fc0f20807`. The snapshot comparison includes **11 commits and 154 changed paths**; it is not a live network freshness monitor.

| File | Appended Unicode characters | New headings | Small source parts |
|---|---:|---:|---:|
| Character Bible (01) | 10,439 | 5 | 2 |
| Relationship Map (03) | 5,232 | 5 | 1 |
| World Glossary (10) | 1,177 | 1 | 1 |
| Mechanics Reference (07b) | 6,304 | 3 | 1 |
| **Total** | **23,152** | **14** | **5** |

These four documents passed an **exact append-only** comparison. [The manifest](manifest.json) pins old and new Git blob SHA-1s, full lengths, part hashes and appended heading routes. The validator reconstructs the observed newer files by concatenating original UTF-8 bytes and the exact new bytes, then verifies the expected Git blob hashes. [Changed files](changed_files.json) inventories all 154 changed paths from the same comparison.

**Cutover is blocked.** Phill's stat sheet, current state and live ledger had internal changes. The 07b mechanics additions are preserved exactly but remain unreconciled; many other canon files also changed. The PENDING ledger, character knowledge, stats, historical supersessions, and current state must be reconciled on a then-current main revision before updating any authoritative owner or runtime router. Appended text is not an automatically current fact.

Local checks:

```bash
python3 control/tools/validate_main_delta_overlay.py
python3 control/tools/test_validate_main_delta_overlay.py
```

Any changes to the original frozen file, a delta part, the SHA pins, section routes or the non-authoritative gate cause validation to fail. No numbered canon, active branch registry or live session file was changed by this overlay.
