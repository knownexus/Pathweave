# Mira — Canon Transcript: Upload Read Order

These files are byte-preserving chronological splits of `Mira_Transcript_Repository_Ingest.md`. Upload them in the listed order. Each split begins and ends on an original message boundary; only Part 01 contains the source preamble and metadata.

Source SHA-256: `5e3c5ac7f2566913b5a846c46b7da59bc936559c2a0acb3a505d3e84893f19a5`

| Order | File | Message coverage | Bytes | SHA-256 |
|---:|---|---|---:|---|
| 01 | `Mira_Canon_Transcript_01_Messages_0001-0862.md` | 0001–0862 | 1,049,386 | `20ae9c5007074fc6da1a73a23a5c0c23839ef0eae75721f01bdeb70b8d315937` |
| 02 | `Mira_Canon_Transcript_02_Messages_0863-1241.md` | 0863–1241 | 1,049,116 | `981bd09b65c6565a0d5a8d8805fe73decd00fb7adfb6cd7e711d4c82e5403532` |
| 03 | `Mira_Canon_Transcript_03_Messages_1242-1473.md` | 1242–1473 | 1,050,156 | `129f971b3ead26e4081f8bd483696b9c7c475f98ce9ef5e80ca583b8d2daa351` |
| 04 | `Mira_Canon_Transcript_04_Messages_1474-1671.md` | 1474–1671 | 1,054,097 | `f0aa88b5cd2640569af0145a27803b71c2eae3facc5da73b0a0f9f30fd974f36` |
| 05 | `Mira_Canon_Transcript_05_Messages_1672-1789.md` | 1672–1789 | 608,378 | `51f19adb03e8f74c906a432e798490b69a872951fa47cd2c0abc330286e79cc1` |

Verification: concatenating the parts in this order reproduces the original source byte-for-byte. The source transcript itself reports 1,794 messages, while its numbered message bodies run consecutively from 0001 through 1789; the parts preserve both counts and all embedded recovery markers. The source map explains the accounting: 11 inferred-position source messages are embedded across containers 0950, 0957, 0974 and 0981, accounting for the net five-heading difference. This is not a missing-five-message gap.

Repository verification (2026-10-10): all five uploaded GitHub blob IDs and byte sizes match the locally verified split files. The directory name is case-sensitive: `Mira_canon_recovered`.
