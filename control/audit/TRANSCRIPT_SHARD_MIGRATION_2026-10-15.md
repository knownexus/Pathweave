# Transcript shard migration — 2026-10-15

**Scope:** structural transcript-package maintenance only; no story/canon advancement.

Imported immutable package payloads were repartitioned without changing message text or order. Each shard is an exact byte slice of its recorded legacy source path. Package IDs remain unchanged.

**Policy:** target ~100 retained visible messages per shard; never split a user/assistant exchange; prefer `[[sync]]`, `[[checkpoint]]`, and `[[start]]` boundaries near the target; hard maximum 130 messages. Existing archival source paths remain untouched.

| Package | Messages | Old parts | New shards | Min | Max | Avg | Context-preferred cuts |
|---|---:|---:|---:|---:|---:|---:|---:|
| `TX-ROOT-20260927-001` | 966 | 2 | 10 | 77 | 102 | 96.6 | 0 |
| `TX-ROOT-20261010-001` | 1789 | 5 | 18 | 94 | 118 | 99.4 | 0 |
| `TX-ASC-20261007-001` | 182 | 1 | 2 | 90 | 92 | 91.0 | 0 |
| `TX-ASC-20261007-002` | 94 | 1 | 1 | 94 | 94 | 94.0 | 0 |
| `TX-ASC-20261010-001` | 2370 | 3 | 24 | 66 | 130 | 98.8 | 1 |
| `TX-ASC-20261011-001` | 1180 | 1 | 12 | 98 | 100 | 98.3 | 0 |
| `TX-ASC-20261012-001` | 1430 | 1 | 14 | 102 | 104 | 102.1 | 0 |
| `TX-ASC-20261012-002` | 232 | 8 | 8 | 18 | 58 | 29.0 | 0 |
