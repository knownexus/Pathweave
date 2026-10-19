# Pathweave — GitHub Transfer Manifest

**Purpose:** make the eventual Drive → GitHub migration mechanical and verifiable. This file is migration infrastructure only; it is not story canon and does not change branch authority.

**Project name:** Pathweave    
**Suggested repository name:** `pathweave`    
**Drive root folder:** `1rrhQa5ql10fBMiKc3MZf5tOuRh3cBUWa`    
**Current PRIMARY:** `MAIN` — always re-read live `00_CANON_BRANCHES.md` before cutover in case PRIMARY changes.  

## Cutover rule

Drive remains the authoritative writable store until a GitHub import has been completed, branch-by-branch verified, and Phill explicitly approves the authority switch. Do not run Drive and GitHub as co-equal writable canon stores. During migration, GitHub is a candidate mirror until verification passes.

## Intended repository layout

```text  
pathweave/  
├── control/  
│   ├── 00_README_INDEX.md  
│   ├── 00b_Project_Instructions_and_Session_Rules.md  
│   ├── 00c_Command_Reference.md  
│   ├── 00_CANON_BRANCHES.md  
│   ├── 00d_GitHub_Transfer_Manifest.md  
│   └── branch_registry.yaml  
├── canons/  
│   ├── MAIN/  
│   │   ├── 00_CURRENT_STATE.md  
│   │   ├── 01_Character_Bible.md  
│   │   ├── 02_Phill_Stat_Sheet.md  
│   │   ├── 02b_Mira_Stat_Sheet.md  
│   │   ├── 03_Relationship_Map.md  
│   │   ├── 04_Timeline.md  
│   │   ├── 05_Open_Threads_and_Unfinished_Business.md  
│   │   ├── 06_Resolved_Threads.md  
│   │   ├── 07_Rules_and_System_Mechanics.md  
│   │   ├── 08_Retcons_and_Corrections.md  
│   │   ├── 09_Open_Questions.md  
│   │   ├── 10_World_Glossary.md  
│   │   ├── 11_LIVE_SESSION_LEDGER.md  
│   │   ├── 12_LIVE_RAW_TRANSCRIPT.md  
│   │   └── character_sheets/  
│   └── ALT/  
│       └── same branch-local shape  
├── transcripts/  
│   └── 12b_NONCANON_RAW_TRANSCRIPT.md  
├── chapters/  
├── history/  
├── summaries/  
└── reference/  
    ├── _Audit_Report.md  
    └── Primal Hunter Canon/  
```

`branch_registry.yaml` should initially contain at least:

```yaml  
project: Pathweave  
primary: MAIN  
branches:  
  MAIN:  
    path: canons/MAIN  
  ALT:  
    path: canons/ALT  
```

Future `/branch create` operations add a new `canons/<BRANCH_ID>/` entry. `/branch promote <BRANCH_ID>` changes only `primary:` after verifying the destination branch.

## Shared control sources

These are project-wide control infrastructure and should live under `control/` in GitHub:

- `00_README_INDEX.md` — Drive ID `1n3inu504GVRjHpiAVSjS-WSM8eOguTg0F-_wc4Y8FZU`  
- `00b_Project_Instructions_and_Session_Rules.md` — `1DvRBVj9H0uMHPozQPZfXcoLSy2l9DHZ6KoDZ5lvHsCY`  
- `00c_Command_Reference.md` — `1offfMBzqDncrnooWrH7n5SSTbqvfqCWYKzSlvrZPrtg`  
- `00_CANON_BRANCHES.md` — `1ibACH2MsQc1XR5KjFtKmOciQ2FFak6jRY_FZmjNvOf0`  
- `00d_GitHub_Transfer_Manifest.md` — `1hh4pwFmAsiR4_FJXA7NYlzrX75HmrY2IkNIFf0Je21M`

Shared non-canon archival transcript:  
- `12b_NONCANON_RAW_TRANSCRIPT.md` — `1KVyJeJeQyVQyONcI2Yeqb--DAghYikFmuBZ5TzsKJdk` → `transcripts/12b_NONCANON_RAW_TRANSCRIPT.md`

## MAIN source map

MAIN currently lives directly in the Pathweave Drive root. GitHub destination is `canons/MAIN/`.

- `00_CURRENT_STATE.md` — `1Ij1RBHrk9djTB1nfnqqQoiKBL1-_-9Cwk_dDjE0gjsg`  
- `01_Character_Bible.md` — `1G_mzfwO6i3vlmz32VVSsNC1WLLOYOF61OVirJjwzER0`  
- `02_Phill_Stat_Sheet.md` — `1mk5IV7N7-cvGynvkYFiDM48bmkMZvPJ5B0a8ABoUMKA`  
- `02b_Mira_Stat_Sheet.md` — `1RHSJcoDKBDPWVwo09qg1taoJMaXb03YLons0zSyqjU8`  
- `03_Relationship_Map.md` — `1TvcxS1bunlBaoe9q-_Vt4EBwuti2eRMA-7W6_z75bLY`  
- `04_Timeline.md` — `11vCyy4bqXJOJpgQJmn0-fyT_M4fC1FPg9HXY_H8gLKw`  
- `05_Open_Threads_and_Unfinished_Business.md` — `1sLkliE3eiRo5wRViVqgQixwm_ZhzGr95uVxXotAaBLg`  
- `06_Resolved_Threads.md` — `1Egnrlo8s8k25wU3XRLyNEffThA0AlGHI747JvyWGUtQ`  
- `07_Rules_and_System_Mechanics.md` — `1IA1VtDBK7NqtqIP5SFI34edxgj1jyBKQSnruND5Br20`  
- `08_Retcons_and_Corrections.md` — `1SMn4L9xq1WNO541UrviYNJ5tAg30cXRFo4psMJrYeRk`  
- `09_Open_Questions.md` — `1VeSgfzkFNiejjeTGejf5iCKdApj7uVZByc-chsdNF30`  
- `10_World_Glossary.md` — `1_Ea_Qa-o5sOX7GvKg4ddeOKKCOkaOK1gIGX-q_SOmyo`  
- `11_LIVE_SESSION_LEDGER.md` — `1UET5vvD0sveLksm4sM6QkysOCZxRuzW5PJV6dUoctxo`  
- `12_LIVE_RAW_TRANSCRIPT.md` — `1e99ZDR7rJeHMoRkco-uv8a6UpNhNhtzgwKDCgHXPjyE`  
- `character_sheets/` folder — `10uEAYgPolboKT1YbTYO7QU_G7VRfx9md`

## ALT source map

Drive source folder: `canon_branches/ALT/` — `1ZtpY64i7GHa90rT48h896lBc-v0PTgp0`. GitHub destination is `canons/ALT/`.

- `00_CURRENT_STATE.md` — `1D6xx10hv6lQ7vFQrNgsCvpDTpdLpNNarl5l22Ewd77k`  
- `01_Character_Bible.md` — `1vUJ_rWJNs2uXmAahMA3xk7kYQvF10KurYL87v5cP8co`  
- `02_Phill_Stat_Sheet.md` — `1XnZyp9WKF2I0gzVkkX6t2oF6aBaaci-lzscQbPfg2b0`  
- `02b_Mira_Stat_Sheet.md` — `1zzEpkorADRcO9RhW67H-22t1bU7ASbiqV-zh8B5jbiU`  
- `03_Relationship_Map.md` — `1yTDc78QNYKkTbeFK2KEOJuGU-gmhlG-BkfRujGdX7cg`  
- `04_Timeline.md` — `1dqYa0fRtp71hLYTQWW3X0GIiDfB7xd5xB8LeUwizclc`  
- `05_Open_Threads_and_Unfinished_Business.md` — `1QTTB9u8aq02ILY4e6vjurK4e-Gy9pAOdkIxyQTxU6eg`  
- `06_Resolved_Threads.md` — `1_gNBLrozxReC51hi1LG4X7WxYhmAAs7WbVOR7oiNV2Q`  
- `07_Rules_and_System_Mechanics.md` — `1KlPKS8q3RnCLrpmj7klRtXthwBHUPR3M5nhGSOJCG70`  
- `08_Retcons_and_Corrections.md` — `1a1mKAyAp-2ArTJYkAuCgddPRYdw7b7dBKQ91TZOAKvo`  
- `09_Open_Questions.md` — `1Y1N6I1gqTaSybOPpnYGeuory-qN7EQy3RnyTDLM0hKk`  
- `10_World_Glossary.md` — `1VX6Q0pKwhEsKc51uDSaPRj2jipBW5Aid2mFcMKMCSSk`  
- `11_LIVE_SESSION_LEDGER.md` — `15X2QWV6fqyn2Td3xshUDGWo-qlrQa7hmNNE1p5_0-TA`  
- `12_LIVE_RAW_TRANSCRIPT.md` — `1WXw5haTOblaIJdzQaJEo9clMnVg-kOCGVJL5Fj53oSw`  
- `character_sheets/` folder — `1t4RtUUJ5u1V8RigIqGKsaqlMuTYws9qU`

## Shared archive/reference folders

These are not branch-local writable canon and should be copied once:

- `chapters/` — `1_6EmZUg37nw6MLcTbJPfRlH-mIon3eWQ` → `chapters/`  
- `history/` — `1rrCSgLTUqsVcVfC06ysIK2Pq44jY62r3` → `history/`  
- `summaries/` — `1xmYbfWrnTzFrOY34wWQReNJx3iKyXujL` → `summaries/`  
- `_Audit_Report.md` — `1Avcb29OfcRX0rLFwEZhE9fNTsrAs9v_T` → `reference/_Audit_Report.md`  
- `Primal Hunter Canon/` — `1pgvD_yoPghHrVEGQJv8bCXAvgRLikxMR` → `reference/Primal Hunter Canon/`

The chapter files are already stored as raw `text/markdown` in Drive and should be copied byte-for-byte rather than regenerated from rendered text.

## Export rules

1. Native Google Docs whose filenames end in `.md` must be exported as Markdown, preserving the visible text and Markdown syntax as faithfully as the Drive export permits.  
2. Existing raw `text/markdown` files must be copied as raw bytes; do not round-trip them through Google Docs.  
3. Branch transcripts are literal evidence. Do not normalize whitespace, punctuation, speaker labels, Markdown, or known GAP markers during migration.  
4. Preserve MAIN and ALT as independent trees. Never collapse same-named files across branches.  
5. Preserve the shared non-canon transcript outside all persistent canon trees.  
6. Do not infer missing transcript text from current state, ledger, summaries, or memory.  
7. Character-sheet folders are branch-local mirrors and must stay with their respective branches.  
8. After import, compare each migrated file against its Drive source. Any uncertain file remains migration-PENDING and Drive remains authoritative.

## Suggested Git migration sequence

1. Create a private repository named `pathweave`.  
2. Create the directory skeleton above.  
3. Import `control/` and shared archives/reference material.  
4. Import MAIN into `canons/MAIN/` and verify file-for-file.  
5. Import ALT into `canons/ALT/` and verify file-for-file.  
6. Import branch-local character sheets.  
7. Import all three transcript destinations and verify exact endpoint markers/content.  
8. Create `branch_registry.yaml` from the live branch router, not from cached chat memory.  
9. Make one initial migration commit representing the verified Drive snapshot.  
10. Re-read Drive after the commit; if Drive changed during migration, apply the delta as a second migration commit before cutover.  
11. Phill explicitly approves cutover.  
12. Update Pathweave operating rules so GitHub becomes authoritative and Drive becomes read-only backup/archive.

## Verification requirements before cutover

- Every registered persistent branch has its own complete canon tree.  
- PRIMARY in `branch_registry.yaml` matches live `00_CANON_BRANCHES.md` at cutover time.  
- Current-state checkpoint/sync IDs match their branch ledgers.  
- Every branch transcript has the expected append anchor and latest protected visible turn.  
- Known historical transcript gaps remain explicit gaps, not reconstructed text.  
- All raw chapter/history/summaries files expected in the repository are present.  
- A repository-wide diff from the migration snapshot shows no unexplained content loss.

## Post-cutover intent

Once GitHub is authoritative, normal Pathweave maintenance should use repository commits as durable save/audit units. How checkpoints and syncs land as commits is now defined in `00b` §10–§12 (capture commit, then one checkpoint or sync commit). Story-branch creation remains a Pathweave logical branch operation (`canons/<BRANCH_ID>/`) unless Phill explicitly chooses to redesign it around Git refs later.

Drive should remain untouched as a rollback/archive source until at least one fully verified GitHub session has completed.  
