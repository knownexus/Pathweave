from pathlib import Path
R=Path('.')
cb=R/'canons/ASCENDANT/reference/transcript_callback_index'
chunks={
'025_ASCENDANT_20261016_Cuddles_Archery_Cheese_Authority.md': '''# Transcript Callback Index — ASCENDANT Chunk 025

**Source package:** `TX-ASC-20261016-001`
**Coverage:** shards 001–003, source-cleaned messages 0000–0201.
**Status:** retrieval reference; not canon authority.

## Remote archery / Art cuddle
Phill remains seated with Art voluntarily curled against him and turns the constraint into remote-archery practice. A mana thread operates the bow correctly while Phill solves displaced observer-to-bow geometry; Eve later randomizes bow and target positions independently.

## Jake, Scout and cheese
The remote setup becomes an archery comparison with Jake. Scout's prey-language continues as a running joke and enters extremely conditional dating advice. Phill deliberately selects cheeses for Villy, Aeon, Valdemar, Wyrmgod and Umbra.

## Wyrmgod / first Authority discovery
Discussion of movement and concepts turns toward causality and direct commands to reality. Phill distinguishes ordinary mana, intent, concepts and connection manipulation from personal Authority. Friction and gravity become early low-stakes tests. This is the discovery phase before final System recognition.

## Search keys
Art; cuddle; remote archery; mana-thread bow; Eve moving target; Jake; Scout prey; cheese; Primordials; Wyrmgod; causality; friction; gravity; Authority.
''',
'026_ASCENDANT_20261016_Authority_Eggbert_and_Principle.md': '''# Transcript Callback Index — ASCENDANT Chunk 026

**Source package:** `TX-ASC-20261016-001`
**Coverage:** shards 004–005, source-cleaned messages 0202–0415.
**Status:** retrieval reference; not canon authority.

## Eggbert / breakfast Authority experiments
Eggbert orbits Jake and becomes recurring anti-Jake comedy. Breakfast becomes a controlled Authority laboratory: broad semantic requests produce refined outcomes when reality has enough structure and Phill has enough understanding.

## Bow optimization / Authority tasting
Phill tests quality-oriented assertions on bows. This is not unrestricted item creation or omniscient optimization. Controlled comparisons with Wyrmgod, Aeon, Artemis and others distinguish magnitude from legitimacy and standing from a defensible basis.

## Artemis contest / smallest invariant
Phill learns to defend the smallest proposition an opponent must alter to win rather than contesting an entire outcome at maximum breadth.

## System recognition
The System recognizes **Nascent Personal Authority — Principle-Bound**, founded on **A Path Is Not Permission**. Capacity/standing do not automatically create entitlement; connection is not ownership; permission is scoped; consent to contest is not consent to defeat; defeat does not erase agency; power is not proof. Phill can contest assertions through Standing, Relevance, Scope, Premise and Choice. This is not universal anti-Authority, universal jurisdiction or immunity to superior Authority.

## Search keys
Eggbert; breakfast; ultimate grapes; sausages; bow optimization; Authority tasting club; Artemis; smallest invariant; Nascent Personal Authority; Principle-Bound; A Path Is Not Permission; Standing; Relevance; Scope; Premise; Choice.
''',
'027_ASCENDANT_20261016_Umbra_Date_Crystallised_Intent.md': '''# Transcript Callback Index — ASCENDANT Chunk 027

**Source package:** `TX-ASC-20261016-001`
**Coverage:** shards 006–009, source-cleaned messages 0416–0705.
**Status:** retrieval reference; not canon authority.

## Preparing for Umbra's second date
Phill commissions a tailored suit around Umbra's captured daggers, then happily loses several hours consulting at a bowyer's workshop.

## Dinner / gardens / ordinary compatibility
The second date emphasizes ordinary compatibility rather than combat/business. Dinner includes Authority-assisted food experiments, candid conversation, a direct request for a kiss and a gift involving legendary shadow daggers. Conversation later moves through Court politics and Vex bureaucracy into a quiet garden walk.

## Reading nook / journals
They spend quiet time reading in Umbra's private nook. Her journal remains private unless she chooses otherwise. Phill describes three thick journals of unfinished/abandoned projects; contents must not be invented without source.

## Crystallised intent
Phill demonstrates a years-in-development project called **crystallised intent**: pre-decided intent can be stored and later applied to a target. A `return` marble demonstrates it on a tossed book. Stored intent can fail if the action requires more than it can supply and is not freely rewritten after crystallisation. Arrows and throwing knives are plausible applications.

## Search keys
Umbra second date; suit; daggers; bowyer; dinner; kiss; gardens; Court; Vex Inc; memo snakes; reading nook; journal; abandoned projects; crystallised intent; return marble.
''',
'028_ASCENDANT_20261016_Umbra_Partnership_Court_Protocols.md': '''# Transcript Callback Index — ASCENDANT Chunk 028

**Source package:** `TX-ASC-20261016-001`
**Coverage:** shards 010–014, source-cleaned messages 0706–0934.
**Status:** retrieval reference; not canon authority. Exact-source counterpart to `ALT-CP-20261016-017`.

## Umbra in a box
Phill demonstrates triangular containment devices. A threshold removes a crossing knife's momentum; four in a square prevent Umbra's attempted escape methods, including a shadow/dark-realm transition she tries. Umbra consented and eventually conceded. This proves the tested setup against tried methods, not universal containment. Passphrase: `please`.

## Romance without riddles
Phill and Umbra discuss relationship direction, communication, sexuality and missed romantic signals. Both favor explicit communication. Attraction and interest in physical intimacy are established without blanket sexual consent.

## Chair / Valdemar favor
Phill recounts a durable-chair test involving Villy and a later wager where Valdemar failed to break the design by pure physical force. Phill spent the resulting favor on one-to-one martial training from Valdemar.

## Assassination training
Phill asks Umbra to teach actual assassination as a discipline. Umbra agrees. Training starts one-to-one and may later involve Court trainees; hunter competence is not assumed to equal assassin competence.

## Girlfriend / boyfriend / partner
Phill asks whether Umbra wants to consider herself his girlfriend. Umbra explicitly says yes and wants Phill as her boyfriend; Phill confirms. They also use **partner** reciprocally. Umbra wants to meet Phill's other partners officially. Relationship status does not create blanket permission or professional access.

## Court confidentiality / protected-circle contracts
Personal disclosures do not automatically become Court/company/partner knowledge. Neither may use intimacy to bypass professional refusal. Contracts against Phill's small pre-existing inner circle are exceptional conflicts. Umbra prefers refusal where possible; if extraordinary circumstances make that impossible, the negotiated warning excludes operational details. Phill asks not to receive a commissioning client's identity while grieving because he believes he would kill them.

## Simulated assassin-Jake disclosure
Phill describes fighting a System simulation of Jake on an assassin path. Phill had suppressed/sealed empathy and conscience while remaining internally aware, brutally killed the simulation, and collapsed emotionally after restoring them. The skill later evolved so he could not suppress empathy/conscience that way again. Do not invent an exact skill name.

## `mine` / Court origin
Umbra and Phill explicitly accept possessive romantic language including `mine` while distinguishing it from ownership or authority. Phill asks why Umbra founded the Court; her detailed personal founding history remains unestablished at this endpoint.

## Search keys
Umbra in a box; containment; please; romance; sexuality; consent; chair; Villy; Valdemar; assassination training; girlfriend; boyfriend; partner; Court confidentiality; protected inner circle; grief; simulated Jake; empathy; conscience; mine; Court founding.
'''}
for n,b in chunks.items(): (cb/n).write_text(b,encoding='utf-8')

p=cb/'00_TRANSCRIPT_CALLBACK_INDEX.md'; s=p.read_text()
s=s.replace('**Packages 001–007 now covered. Package 007 (`TX-ASC-20261015-001`) repairs the former Floor 27–31 gap and is scene-level indexed through message 1849.**','**Packages 001–008 now covered. Package 008 (`TX-ASC-20261016-001`) supplies exact CP016→CP017 source and is scene-level indexed through message 0934.**')
rows='| [025](025_ASCENDANT_20261016_Cuddles_Archery_Cheese_Authority.md) | `TX-ASC-20261016-001`, messages 0000–0201 | remote archery, cheese, Wyrmgod Authority discovery | indexed |\n| [026](026_ASCENDANT_20261016_Authority_Eggbert_and_Principle.md) | `TX-ASC-20261016-001`, messages 0202–0415 | Eggbert/breakfast, Authority contests, Principle-Bound recognition | indexed |\n| [027](027_ASCENDANT_20261016_Umbra_Date_Crystallised_Intent.md) | `TX-ASC-20261016-001`, messages 0416–0705 | second date, gardens/reading, crystallised intent | indexed |\n| [028](028_ASCENDANT_20261016_Umbra_Partnership_Court_Protocols.md) | `TX-ASC-20261016-001`, messages 0706–0934 | containment, partnership, Court protocols, simulated Jake | indexed; package 008 complete |\n'
if '[025]' not in s: s=s.replace('\n## Retrieval categories','\n'+rows+'\n## Retrieval categories')
p.write_text(s)

p=R/'canons/ASCENDANT/12_TRANSCRIPT_INDEX.md'; s=p.read_text()
anchor='| 007 | `TX-ASC-20261015-001` | 2026-10-15 | Nevermore Floors 27–32 / Scout continuity session | 1,850 retained messages; 13 source-preserved shards; repairs Floor 27–31 gap and continues through Floor-32 frictionless-spar / elf-ball sync |'
if 'TX-ASC-20261016-001' not in s: s=s.replace(anchor,anchor+'\n| 008 | `TX-ASC-20261016-001` | 2026-10-16 | Cuddles, Authority, and Umbra second date | 935 retained messages; 14 context-coherent source shards; exact CP016→CP017 source |')
gap='| `GAP-ASC-20261015-001` | **resolved by `TX-ASC-20261015-001`** | formerly missing CP015→CP016 / Floor 27–31 literal text; exact normalized source now available |'
if 'GAP-ASC-20261016-001' not in s: s=s.replace(gap,gap+'\n| `GAP-ASC-20261016-001` | **resolved by `TX-ASC-20261016-001`** | formerly missing CP016→CP017 compacted live-chat intervals; exact source now available |')
s=s.replace('The current CP016→CP017 live-spool compacted intervals are tracked by `ALT-COVERAGE-REPAIR-20261016-008` in `11_LIVE_SESSION_LEDGER.md`. They are not yet normalized into a structured `GAP-*` package record; Parts 4–6 carry explicit provenance receipts and must not be reconstructed from summary.','The former CP016→CP017 compacted intervals tracked by `ALT-COVERAGE-REPAIR-20261016-008` are repaired by `TX-ASC-20261016-001` / `GAP-ASC-20261016-001`. Historical Parts 4–6 GAP receipts remain provenance evidence, but exact retrieval now routes through package 008.')
p.write_text(s)

p=R/'canons/ASCENDANT/00_CURRENT_STATE.md'; s=p.read_text()
s=s.replace('- Pending coverage-repair items: **4** (`ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002`, `ALT-COVERAGE-REPAIR-20261011-005`, `ALT-COVERAGE-REPAIR-20261016-008`).','- Pending coverage-repair items: **3** (`ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002`, `ALT-COVERAGE-REPAIR-20261011-005`).')
s=s.replace('- The CP016→CP017 live span still contains **two literal transcript gaps** caused by runtime compaction: the Part-4 pre-tail gap and the Part-4→Part-5 gap. A continuity summary exists but is not literal transcript evidence.\n- `ALT-COVERAGE-REPAIR-20261016-008` tracks those missing literal spans. Do not reconstruct exact dialogue from summary.','- Exact package **`TX-ASC-20261016-001`** now covers CP016→CP017 (cleaned messages 0000–0934) and repairs the former compacted literal intervals.\n- `ALT-COVERAGE-REPAIR-20261016-008` is source-resolved by `TX-ASC-20261016-001` / `GAP-ASC-20261016-001`; historical GAP receipts remain audit evidence.')
p.write_text(s)

p=R/'canons/ASCENDANT/11_LIVE_SESSION_LEDGER.md'; s=p.read_text()
s=s.replace('- Pending coverage-repair items: `4`\n- Pending coverage repairs: `ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002`, `ALT-COVERAGE-REPAIR-20261011-005`, `ALT-COVERAGE-REPAIR-20261016-008`','- Pending coverage-repair items: `3`\n- Pending coverage repairs: `ALT-COVERAGE-REPAIR-20261007-001`, `ALT-COVERAGE-REPAIR-20261007-002`, `ALT-COVERAGE-REPAIR-20261011-005`')
s=s.replace('- Resolved since prior ledger metadata: `ALT-COVERAGE-REPAIR-20261015-007` via exact package `TX-ASC-20261015-001` / structured gap `GAP-ASC-20261015-001`.','- Resolved since prior ledger metadata: `ALT-COVERAGE-REPAIR-20261015-007` via `TX-ASC-20261015-001` / `GAP-ASC-20261015-001`; `ALT-COVERAGE-REPAIR-20261016-008` via `TX-ASC-20261016-001` / `GAP-ASC-20261016-001`.')
s=s.replace('### Source / continuity coverage\n- The CP016→CP017 active-chat span is **not source-complete**. Two literal live-spool gaps remain because earlier conversation context was compacted: the Part-4 pre-tail gap and the Part-4→Part-5 gap.\n- Exact available live text is preserved in Parts 4, 5 and the new Part 6 spool. Runtime continuity summary was used only to identify conservative durable facts for checkpointing and **not** to reconstruct missing literal dialogue.\n- `ALT-COVERAGE-REPAIR-20261016-008` tracks the missing literal spans. This checkpoint must not be called source-complete until exact source/export is supplied and boundary-verified.','### Source / continuity coverage — updated\n- Exact normalized package **`TX-ASC-20261016-001`** now supplies the complete CP016→CP017 source span as 14 context-coherent shards covering cleaned messages 0000–0934.\n- Historical live-spool GAP receipts remain provenance only. `ALT-COVERAGE-REPAIR-20261016-008` is resolved by `TX-ASC-20261016-001` / `GAP-ASC-20261016-001`.\n- CP017 remains PENDING because its long-term authority-file merge is still outstanding.')
start=s.index('## ALT-COVERAGE-REPAIR-20261016-008')
end=s.index('\n---',start)
replacement='''## ALT-COVERAGE-REPAIR-20261016-008 — CP016→CP017 compacted live-chat spans\n**Status:** `RESOLVED`  \n**Resolved by:** exact normalized package `TX-ASC-20261016-001`; structured audit record `GAP-ASC-20261016-001`.  \n**Coverage:** supplied de-duplicated source covers cleaned messages 0000–0934 across the CP016→CP017 session, including intervals unavailable to the runtime when Parts 4–6 were captured.  \n**Audit note:** historical spool GAP receipts remain valid evidence of the earlier runtime condition but are superseded for present exact-source retrieval.\n'''
s=s[:start]+replacement+s[end:]
s=s.replace('- CP017\'s source-chat span is not source-complete: the Part-4 pre-tail and Part-4→Part-5 literal intervals remain unavailable in the runtime.\n- The rules require a sync to remain PARTIAL when the covered source span cannot be checked for omitted durable changes.','- At the time of this sync, CP017 source was incomplete. That historical reason is now repaired by `TX-ASC-20261016-001`, but this sync attempt remains historical PARTIAL because it did not perform/verify the required long-term authority merges.')
s=s.replace('- `ALT-CP-20261016-017` — source coverage incomplete and authority-file merge outstanding.\n- `ALT-COVERAGE-REPAIR-20261016-008` plus historical repairs `001`, `002`, `005` remain PENDING.','- `ALT-CP-20261016-017` — source coverage repaired; authority-file merge still outstanding.\n- Historical repairs `001`, `002`, `005` remain PENDING; `ALT-COVERAGE-REPAIR-20261016-008` is RESOLVED.')
p.write_text(s)
