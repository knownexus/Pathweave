\# 00\_CANON\_BRANCHES.md

\*\*Purpose:\*\* authoritative router for persistent Pathweave canon branches, including the global PRIMARY pointer and branch lifecycle operations.

\#\# Primary branch pointer  
\*\*PRIMARY:\*\* \`MAIN\`

\`PRIMARY\` is a movable alias, not a physical folder name and not a separate canon. Fresh chats with no explicit branch selection resolve \`PRIMARY\` from this file, then start that branch. \`/canon primary\` resolves the same pointer. Promoting another branch changes only this pointer; it does not merge, rename, delete, or rewrite either branch.

\#\# Hard isolation invariant

Every registered persistent branch is a \*\*separate writable canon\*\*.

\- No mutable canon file is shared between persistent branches.  
\- No checkpoint, sync, transcript append, retcon, relationship update, mechanical update, title/equipment change, knowledge change, timeline event, open-thread change, or character-sheet edit may write to both branches.  
\- A session must resolve exactly one persistent branch before roleplay or canon maintenance.  
\- Branch choice is session-local, never global.  
\- MAIN writes only to MAIN files.  
\- ALT writes only to files physically inside \`canon\_branches/ALT/\`.  
\- A source lookup from the wrong branch is not valid evidence for the active branch after the fork.  
\- No automatic merge, rebase, inheritance, or synchronization exists after the fork.  
\- If Phill explicitly asks to copy a fact from one branch to the other, treat it as a new explicit destination-branch canon change. Never create a shared mutable record.  
\- Pre-fork events are \*\*common ancestry only\*\*. They may be factually identical, but the writable canon records are independent after the fork.  
\- Shared \`chapters/\`, \`summaries/\`, \`history/\`, and external Primal Hunter source material are read-only historical/source evidence. They are never branch write targets.  
\- \`00\_README\_INDEX.md\`, \`00b\_Project\_Instructions\_and\_Session\_Rules.md\`, \`00c\_Command\_Reference.md\`, \`00\_CANON\_BRANCHES.md\`, and \`00d\_GitHub\_Transfer\_Manifest.md\` are shared \*\*control infrastructure only\*\*. They may define how branches work or how Pathweave is migrated, but they must never contain or receive branch-local story state as a substitute for the branch's own canon files. Shared \`12b\_NONCANON\_RAW\_TRANSCRIPT.md\` is archival transcript infrastructure only: it may contain literal sandbox chat, but it is never persistent-branch canon authority.

\#\# MAIN

\*\*Branch ID:\*\* \`MAIN\`    
\*\*Storage:\*\* existing Pathweave root canon.    
\*\*PRIMARY status:\*\* current primary at the time this registry entry was last updated. Fresh-chat default is determined by the \`PRIMARY\` pointer above, not permanently by this branch ID.

MAIN mutable/runtime files:  
\- \`00\_CURRENT\_STATE.md\` — \`1Ij1RBHrk9djTB1nfnqqQoiKBL1-\_-9Cwk\_dDjE0gjsg\`  
\- \`01\_Character\_Bible.md\` — \`1G\_mzfwO6i3vlmz32VVSsNC1WLLOYOF61OVirJjwzER0\`  
\- \`02\_Phill\_Stat\_Sheet.md\` — \`1mk5IV7N7-cvGynvkYFiDM48bmkMZvPJ5B0a8ABoUMKA\`  
\- \`02b\_Mira\_Stat\_Sheet.md\` — \`1RHSJcoDKBDPWVwo09qg1taoJMaXb03YLons0zSyqjU8\`  
\- \`03\_Relationship\_Map.md\` — \`1TvcxS1bunlBaoe9q-\_Vt4EBwuti2eRMA-7W6\_z75bLY\`  
\- \`04\_Timeline.md\` — \`11vCyy4bqXJOJpgQJmn0-fyT\_M4fC1FPg9HXY\_H8gLKw\`  
\- \`05\_Open\_Threads\_and\_Unfinished\_Business.md\` — \`1sLkliE3eiRo5wRViVqgQixwm\_ZhzGr95uVxXotAaBLg\`  
\- \`06\_Resolved\_Threads.md\` — \`1Egnrlo8s8k25wU3XRLyNEffThA0AlGHI747JvyWGUtQ\`  
\- \`07\_Rules\_and\_System\_Mechanics.md\` — \`1IA1VtDBK7NqtqIP5SFI34edxgj1jyBKQSnruND5Br20\`  
\- \`08\_Retcons\_and\_Corrections.md\` — \`1SMn4L9xq1WNO541UrviYNJ5tAg30cXRFo4psMJrYeRk\`  
\- \`09\_Open\_Questions.md\` — \`1VeSgfzkFNiejjeTGejf5iCKdApj7uVZByc-chsdNF30\`  
\- \`10\_World\_Glossary.md\` — \`1\_Ea\_Qa-o5sOX7GvKg4ddeOKKCOkaOK1gIGX-q\_SOmyo\`  
\- \`11\_LIVE\_SESSION\_LEDGER.md\` — \`1UET5vvD0sveLksm4sM6QkysOCZxRuzW5PJV6dUoctxo\`  
\- \`12\_LIVE\_RAW\_TRANSCRIPT.md\` — \`1e99ZDR7rJeHMoRkco-uv8a6UpNhNhtzgwKDCgHXPjyE\`  
\- \`character\_sheets/\` — folder \`10uEAYgPolboKT1YbTYO7QU\_G7VRfx9md\`

\#\# ALT

\*\*Branch ID:\*\* \`ALT\`    
\*\*Folder:\*\* \`canon\_branches/ALT\` — \`1ZtpY64i7GHa90rT48h896lBc-v0PTgp0\`    
\*\*Fork point:\*\* MAIN \`CP-20261002-004\` / \`SYNC-20261002-003\`, at the arrival/start of Nevermore Floor 95\.    
\*\*Fork date:\*\* 2026-10-03.    
\*\*Initial ALT baseline IDs:\*\* \`ALT-CP-20261003-000\` / \`ALT-SYNC-20261003-000\`.  
\*\*Current ALT durable pointer:\*\* resolve live from ALT \`00\_CURRENT\_STATE.md\`; this registry deliberately does not cache checkpoint/sync IDs, because branch state advances independently.

ALT mutable/runtime files:  
\- \`00\_CURRENT\_STATE.md\` — \`1D6xx10hv6lQ7vFQrNgsCvpDTpdLpNNarl5l22Ewd77k\`  
\- \`01\_Character\_Bible.md\` — \`1vUJ\_rWJNs2uXmAahMA3xk7kYQvF10KurYL87v5cP8co\`  
\- \`02\_Phill\_Stat\_Sheet.md\` — \`1XnZyp9WKF2I0gzVkkX6t2oF6aBaaci-lzscQbPfg2b0\`  
\- \`02b\_Mira\_Stat\_Sheet.md\` — \`1zzEpkorADRcO9RhW67H-22t1bU7ASbiqV-zh8B5jbiU\`  
\- \`03\_Relationship\_Map.md\` — \`1yTDc78QNYKkTbeFK2KEOJuGU-gmhlG-BkfRujGdX7cg\`  
\- \`04\_Timeline.md\` — \`1dqYa0fRtp71hLYTQWW3X0GIiDfB7xd5xB8LeUwizclc\`  
\- \`05\_Open\_Threads\_and\_Unfinished\_Business.md\` — \`1QTTB9u8aq02ILY4e6vjurK4e-Gy9pAOdkIxyQTxU6eg\`  
\- \`06\_Resolved\_Threads.md\` — \`1\_gNBLrozxReC51hi1LG4X7WxYhmAAs7WbVOR7oiNV2Q\`  
\- \`07\_Rules\_and\_System\_Mechanics.md\` — \`1KlPKS8q3RnCLrpmj7klRtXthwBHUPR3M5nhGSOJCG70\`  
\- \`08\_Retcons\_and\_Corrections.md\` — \`1a1mKAyAp-2ArTJYkAuCgddPRYdw7b7dBKQ91TZOAKvo\`  
\- \`09\_Open\_Questions.md\` — \`1Y1N6I1gqTaSybOPpnYGeuory-qN7EQy3RnyTDLM0hKk\`  
\- \`10\_World\_Glossary.md\` — \`1VX6Q0pKwhEsKc51uDSaPRj2jipBW5Aid2mFcMKMCSSk\`  
\- \`11\_LIVE\_SESSION\_LEDGER.md\` — \`15X2QWV6fqyn2Td3xshUDGWo-qlrQa7hmNNE1p5\_0-TA\`  
\- \`12\_LIVE\_RAW\_TRANSCRIPT.md\` — \`1WXw5haTOblaIJdzQaJEo9clMnVg-kOCGVJL5Fj53oSw\`  
\- \`character\_sheets/\` — folder \`1t4RtUUJ5u1V8RigIqGKsaqlMuTYws9qU\`

Every ALT canon/reference file and dedicated character sheet carries an explicit ALT branch guard.

\#\# Branch lifecycle controls

\#\#\# Create a persistent branch  
\- \`/branch create \<NEW\_ID\>\` — fork a new persistent branch from the current active persistent branch and select the new branch after successful verification.  
\- \`/branch create \<NEW\_ID\> from \<SOURCE\_ID\>\` — fork from a named registered source branch instead. If the source is not the active branch, use that source branch's latest verified durable Drive endpoint; do not silently include unsaved events from another chat/branch.  
\- Branch IDs are case-insensitive for commands, stored canonically in uppercase, and must be unique. \`PRIMARY\` is reserved as an alias and cannot be used as a branch ID.  
\- Branch creation is forbidden while \`/noncanon\` is active; end the sandbox first.

Creation procedure:  
1\. Resolve the source branch from this live registry and verify its current state, ledger, mutable file map, character-sheet folder, and raw transcript.  
2\. If the source is the active branch and has uncheckpointed story events, flush its transcript and checkpoint before forking. Never fork from an unrecorded local state.  
3\. Create \`canon\_branches/\<NEW\_ID\>/\` plus its own \`character\_sheets/\` folder.  
4\. Copy the complete source mutable/runtime file set into the new folder: current state, Character Bible, both stat sheets, Relationship Map, Timeline, Open/Resolved Threads, branch-local Rules, Retcons, Open Questions, Glossary, live ledger, raw transcript, and every dedicated character sheet. Shared control files and read-only archival evidence are not copied.  
5\. \*\*Transcript ancestry is literal:\*\* the new branch's \`12\_LIVE\_RAW\_TRANSCRIPT.md\` must begin as an exact copy of the source branch transcript through the fork boundary. Do not replace ancestry with a provenance summary. After the fork, append only new-branch visible turns to the new copy.  
6\. Update branch guards/current-state fork metadata in the copied mutable canon so they identify \`\<NEW\_ID\>\`, while leaving inherited raw transcript text untouched. Record parent branch, source checkpoint/sync, fork date, and exact fork endpoint.  
7\. Establish branch-local baseline IDs \`\<NEW\_ID\>-CP-YYYYMMDD-000\` and \`\<NEW\_ID\>-SYNC-YYYYMMDD-000\` (or an equivalent collision-free branch-prefixed form) that explicitly point back to the parent fork state. Preserve inherited ledger history as ancestry; append the new baseline rather than rewriting prior history.  
8\. Add a complete registry entry here with folder ID, fork provenance, every mutable file ID, transcript ID, and character-sheet folder ID.  
9\. Re-read the new branch's current state, ledger, transcript endpoint, branch guards, and registry entry. Only after verification may the command report success and select the new branch in the current chat.

\#\#\# Promote a branch to PRIMARY  
\- \`/branch promote \<BRANCH\_ID\>\` — make an existing registered persistent branch the global PRIMARY branch and select it in the current chat after success.  
\- Promotion is a \*\*pointer move only\*\*. It does not merge branches, copy canon, rename folders, rewrite branch IDs, or delete/demote the old primary's data. The former primary remains fully accessible by its own branch ID.  
\- Before promotion, verify the target's registry entry and live current-state/ledger/transcript targets. If the target is the active branch and has uncheckpointed story events, flush and checkpoint them first.  
\- Flush the current transcript before the branch-selection boundary, update only the \`PRIMARY\` line in this registry, reread it to verify the new pointer, then ground/select the promoted branch in the current chat.  
\- After promotion, fresh \`\[\[start\]\]\` and \`/canon primary\` resolve to the promoted branch. Explicit \`/canon main\`, \`/canon alt\`, or \`/canon \<ID\>\` continue to select those exact branch IDs regardless of which branch is PRIMARY.

\#\#\# Read-only branch commands  
\- \`/branch list\` — list registered branches and identify the current PRIMARY; no writes.  
\- \`/canon primary\` — select/start the branch currently named by \`PRIMARY\`.  
\- \`/canon \<BRANCH\_ID\>\` — select/start any registered persistent branch by ID.

\#\# Shared non-canon transcript archive  
\- \`12b\_NONCANON\_RAW\_TRANSCRIPT.md\` — \`1KVyJeJeQyVQyONcI2Yeqb--DAghYikFmuBZ5TzsKJdk\`  
\- Purpose: literal visible-chat archive for successful \`/noncanon\` sessions only.  
\- It is shared archival evidence, not a persistent canon branch and never a source of canon truth by itself.  
\- Transcript routing is exclusive: each persistent branch chat → that branch's own \`12\_LIVE\_RAW\_TRANSCRIPT.md\`; active \`/noncanon\` → this file.

\#\# Controls

\- \`/canon primary\` — select/start the current PRIMARY branch in this chat.  
\- \`/canon \<BRANCH\_ID\>\` — select/start any registered persistent branch, including \`main\` and \`alt\`.  
\- \`/branch create \<NEW\_ID\>\` — fork from the active branch; add \`from \<SOURCE\_ID\>\` to fork from another registered branch.  
\- \`/branch promote \<BRANCH\_ID\>\` — move the PRIMARY pointer to that branch and select it after verification.  
\- \`/branch list\` — report all registered branches plus PRIMARY; read-only.  
\- \`/canonstatus\` — report the active persistent branch plus whether it is PRIMARY, without writing.  
\- \`\[\[start\]\]\` — start/resume the session-local active branch; defaults to PRIMARY in a fresh chat.  
\- \`\[\[checkpoint\]\]\` — checkpoint only the active branch.  
\- \`\[\[sync\]\]\` — sync only the active branch.  
\- \`\[\[refresh\]\]\` — refresh only the active branch.  
\- \`/noncanon\` — temporary non-canon sandbox from the active persistent branch. Sandbox story state is not saved to MAIN/ALT canon, but the literal visible sandbox chat is archived in shared \`12b\_NONCANON\_RAW\_TRANSCRIPT.md\`.  
\- \`/endnoncanon\` — discard the sandbox as continuity, close its dedicated transcript span, and return to that same persistent branch.

\#\# Cross-branch safety check

Before any canon write:  
1\. Identify the session-local active branch.  
2\. Resolve the exact target file ID from this registry.  
3\. Reject the write if the target belongs to any branch other than the session-local active branch.  
4\. Re-read the written target and confirm its branch guard / location.  
5\. Never write the same durable change to multiple persistent branches in one maintenance operation unless Phill explicitly requests separate destination-branch changes.

\>  
