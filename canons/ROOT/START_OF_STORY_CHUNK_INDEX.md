# ROOT start-of-story transcript chunk index

Retrieval index for the two pre-fork ROOT source transcripts, re-sharded on 2026-11-02 into ~100–150 KB chunks cut only at message boundaries (preferring to cut just before a Phill/USER turn). Byte-exact slices of the legacy files; integrity (byte ranges, SHA-256, git blob) lives in each package `manifest.yaml` and is checked by `control/tools/check_transcript_packages.py`.

**Caveats:** shards are capped at 130 messages, so the first three Mira shards (short early messages) are 66–91 KB; a few end-of-legacy-part shards are 86–99 KB because shards never straddle legacy part files. Summaries are navigation aids written from Phill prompts and speaker counts — not canon; lines marked *(inferred)* had no Phill prompts and were summarised from speaker mix only. Verify against the shard text.

Speakers = most frequent labelled speakers in the chunk (Phill and narration excluded).

## Recovered Mira canon — `TX-ROOT-20261010-001`

**Start here.** Message 0001 is the true opening of the story.

Directory: `canons/ROOT/transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/`

| # | Messages | KB | Speakers | Contents |
|---:|---|---:|---|---|
| 001 | [0001–0130](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-001_messages-0001-0130.md) | 89 | Mira | Opening. Phill hands over the Master Bible + Roleplay Bible; first meeting with Mira (the coin). Early hunting with Mira, the spined beast / "life-infused arrows", the "Phill is just that awesome" bloodline joke, scouting 86 monsters per km² via shadows. |
| 002 | [0131–0260](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-002_messages-0131-0260.md) | 90 | Mira | Blightroot Devourer hunt (FIGHT-ASC-0001, msg 0155). Life-infused arrow tests, skill synergy + class/race level-ups, discussion of public levels, Phill's pre-integration self and first bloodline awareness, bat hunt. |
| 003 | [0261–0390](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-003_messages-0261-0390.md) | 65 | Mira, Leonard | Leonard (the shadow pet / "security hat"), armour with shared taste, shadow-escape mechanics, Titles acquired, training montage. |
| 004 | [0391–0444](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-004_messages-0391-0444.md) | 100 | Mira | Combat-cognition journaling begins (Observation / Interpretation / Prediction / Action / Result format). System transcription of fights; Phill vs Mira sparring round one (FIGHT-ASC-0002, msg 0431); the "fuck" entry. |
| 005 | [0445–0482](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-005_messages-0445-0482.md) | 101 | Mira | Continued Phill vs Mira spars and adaptation logs; Phill admits exploiting Mira's instinct-trust uncertainty; "you didn't hit me once". |
| 006 | [0483–0534](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-006_messages-0483-0534.md) | 101 | Mira, Blue | Debrief — the fake flowchart, Phill's hidden note about Mira, the model Mira broke. Blue introduced (Phill-built construct who wrote the journals; "she's you"); soul-space fight setup. |
| 007 | [0535–0574](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-007_messages-0535-0574.md) | 102 | Mira, Blue | The 2v1 proposition: Mira + Blue vs Phill; Phill watching from above the forest. |
| 008 | [0575–0662](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-008_messages-0575-0662.md) | 100 | Mira, Blue | Post-fight "reward" (intimate scene: Phill, Mira, Blue). |
| 009 | [0663–0716](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-009_messages-0663-0716.md) | 104 | Mira, Blue | Free-reign aftermath; Bruce spared (reality warp); soul-space tricks; offer of six months of Phill's memories. |
| 010 | [0717–0792](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-010_messages-0717-0792.md) | 95 | Mira, Blue | Phill as teacher; Mira's upbringing; the reality-changing dangerous skill; skill gifted to Blue; mirror; "fuck warding". |
| 011 | [0793–0862](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-011_messages-0793-0862.md) | 96 | Mira, Artemis | Swearing-filter joke curse; Artemis introduced; Phill vs Artemis — lesson on adapting to miscalculation, "retreat instead of self-destruct". |
| 012 | [0863–0890](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-012_messages-0863-0890.md) | 102 | Artemis, Mira, Jake | Artemis debrief; Phill asks to fight Jake; Jake intro and fight begins. |
| 013 | [0891–0930](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-013_messages-0891-0930.md) | 100 | Jake, Mira, Artemis | Phill vs Jake fight concludes (phases); sphere-of-perception talk; bloodline confidentiality contract; folded note to Jake; drinks invite. |
| 014 | [0931–0976](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-014_messages-0931-0976.md) | 100 | Villy, Mira, Jake, Artemis | Villy (Malefic Viper) arrives; Phill vs Villy punch-up terms and the "final 5 seconds" penalty; the red token. |
| 015 | [0977–1013](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-015_messages-0977-1013.md) | 100 | Villy, Mira, Jake, Artemis | Villy Q&A (when he gained rational thought, snake communication); Prey Seeker's helm; path equipment; new bow for Jake; Jake–Villy relationship. |
| 016 | [1014–1041](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-016_messages-1014-1041.md) | 107 | Villy, Jake, Mira, Artemis | Path-equipment crafting result and warnings (mostly Villy/Jake narration). |
| 017 | [1042–1083](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-017_messages-1042-1083.md) | 101 | Villy, Jake, Mira, Artemis, Tiny Villy | "Silly snake" penalty; Phill vs Villy duel ("Ding", "your turn"); near-death/church joke; Tiny Villy. |
| 018 | [1084–1129](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-018_messages-1084-1129.md) | 102 | Villy, Billy, Jake, Mira, Artemis, Valdemar | Questions to Villy; Billy freed (Villy/Billy bond severed) and joins the group; blessing Billy; Valdemar referenced; plan: letter, then Nevermore. |
| 019 | [1130–1161](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-019_messages-1130-1161.md) | 102 | Minaga, Jake, Billy, Mira, Wyrmgod, Villy | Nevermore: Minaga diplomacy, Wyrmgod, Attendant; Milton/Minaga split questions; the maze and Jake's spoiler censorship. |
| 020 | [1162–1195](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-020_messages-1162-1195.md) | 100 | Minaga, Jake, Billy, Mira, Collective Minaga | Nevermore town floor with Minaga / Collective Minaga. |
| 021 | [1196–1241](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-021_messages-1196-1241.md) | 131 | Manynaga, Jake, Billy, Morenaga, Collective Minaga, Mira | Spectating Morenaga's run; Manynaga/Morenaga naming; Minaga authority questions; Jake giggling. |
| 022 | [1242–1271](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-022_messages-1242-1271.md) | 107 | Manynaga, Jake, Mira, Morenaga, Billy, Control-Room Minaga | Manynaga/Morenaga run continues; Phill unhurt 3 levels, head-pat request. |
| 023 | [1272–1295](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-023_messages-1272-1295.md) | 102 | Jake, Morenaga, Villy, Control-Room Minaga, Manynaga, Mira | Morenaga run; "prove it" logic; Control-Room Minaga. |
| 024 | [1296–1317](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-024_messages-1296-1317.md) | 103 | Villy, Jake, Mira, Morenaga, Control-Room Minaga, Billy | Run continues — Villy commentary, Control-Room Minaga, Wyrmgod (no Phill prompts; inferred from speakers). |
| 025 | [1318–1341](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-025_messages-1318-1341.md) | 100 | Artemis, Villy, Mira, Morenaga, Control-Room Minaga, Jake | Artemis and Villy in the control room; Morenaga run (inferred). |
| 026 | [1342–1361](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-026_messages-1342-1361.md) | 103 | Morenaga, Mira, Manynaga, Jake, Villy, Billy | Morenaga/Manynaga outcome (inferred). |
| 027 | [1362–1383](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-027_messages-1362-1383.md) | 106 | Jake, Mira, Morenaga, Billy, Villy, Manynaga | Post-run; armour gift idea for Sylphie. |
| 028 | [1384–1409](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-028_messages-1384-1409.md) | 100 | Blue, Mira, Artemis, Jake, Billy, Morenaga | Choosing the next dungeon; language file; test; drawing the new house with Blue. |
| 029 | [1410–1427](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-029_messages-1410-1427.md) | 101 | Blue, Mira, Jake, Billy, Morenaga | No title/level after the run; bow-making for Jake under Nevermore time dilation; data-processing scope. |
| 030 | [1428–1449](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-030_messages-1428-1449.md) | 102 | Jake, Blue, Mira, Morenaga, Lessa, Battlemaster | Jake's bloodline and the bow; arena (Announcer, Opponent, Lessa); Primal Hunter book 11 PDF shared. |
| 031 | [1450–1473](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-031_messages-1450-1473.md) | 121 | Minaga, Blue, Villy, Wyrmgod, Artemis, Jake | House of the Architect begins — Minaga, Blue, Villy, Wyrmgod; a concept finally working. |
| 032 | [1474–1493](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-032_messages-1474-1493.md) | 104 | Minaga, Blue, Villy, Artemis, Wyrmgod, The Examiner | HotA continues; The Examiner; looking at Desolation. |
| 033 | [1494–1509](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-033_messages-1494-1509.md) | 101 | Mira, Wyrmgod, Minaga, Blue, Artemis, Villy | "A Beginner's Guide to Concepts" book idea; Mira and Wyrmgod. |
| 034 | [1510–1525](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-034_messages-1510-1525.md) | 106 | Mira, Blue, Wyrmgod, Artemis, Minaga | Concept lessons with Mira/Blue/Wyrmgod (inferred). |
| 035 | [1526–1545](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-035_messages-1526-1545.md) | 111 | Artemis, Minaga, Mira, Blue, Wyrmgod | Artemis fight/trial inside HotA ("good fight"). |
| 036 | [1546–1567](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-036_messages-1546-1567.md) | 109 | Artemis, Blue, Mira, Wyrmgod, Villy, Battlemaster | Artemis and Blue; Battlemaster (inferred). |
| 037 | [1568–1593](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-037_messages-1568-1593.md) | 107 | Artemis, Minaga, Blue, Villy, Wyrmgod, Lightning Monarch | Artemis heavy; Lightning Monarch; apology to Mira; thanks to Artemis and Wyrmgod. |
| 038 | [1594–1617](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-038_messages-1594-1617.md) | 109 | Artemis, Blue, Minaga, Umbra, Archmage, Villy | Artemis/Blue; Umbra, Archmage, Mistress of Shadows appear (inferred). |
| 039 | [1618–1633](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-039_messages-1618-1633.md) | 102 | Artemis, Blue, Wyrmgod, Minaga, Real Artemis, Valdemar | Request an item to store Artemis as dungeon reward; "Real Artemis" vs image; Valdemar. |
| 040 | [1634–1655](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-040_messages-1634-1655.md) | 98 | Artemis, Valdemar, Minaga, Villy, Blue, Wyrmgod | Valdemar fight/scene; book chapter on axes ("when to just hit the bastard"). |
| 041 | [1656–1671](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-041_messages-1656-1671.md) | 103 | Artemis, Blue, Minaga, Wyrmgod, Valdemar, Villy | Image Artemis endpoint (inferred). |
| 042 | [1672–1691](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-042_messages-1672-1691.md) | 109 | Artemis, Jake, Mira, Real Artemis, Blue, Morenaga | Exit — find Mira; two Artemises; where are Morenaga and Billy. |
| 043 | [1692–1705](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-043_messages-1692-1705.md) | 101 | Artemis, Jake, Mira, Blue, Morenaga, Billy | Reunion; HotA independent-entry question; lunch; "use the bow I made". |
| 044 | [1706–1733](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-044_messages-1706-1733.md) | 102 | Artemis, Jake, Real Artemis, Blue, Mira, Morenaga | Kisses tally; Jake as fourth; telemetry equipment for everyone. |
| 045 | [1734–1753](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-045_messages-1734-1753.md) | 112 | Jake, Goddess Artemis, Mira, Blue, Artemis, Billy | Telemetry business (Order of the Malefic Viper exclusivity); ERO system; Goddess Artemis. |
| 046 | [1754–1767](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-046_messages-1754-1767.md) | 95 | Artemis, Mira, Blue, Goddess Artemis, Jake, Young Artemis | Long individual trial; Young Artemis (inferred: Project Nibble Bones period). |
| 047 | [1768–1789](transcripts/sessions/2026-10-10/TX-ROOT-20261010-001/shard-047_messages-1768-1789.md) | 86 | Jake, Blue, Morenaga, Mira, Young Artemis, Billy | Comparing trials (Blue), recap of Phill's arc, export-completeness discussion ("nowhere near complete"). End of source. |

## New Canon literal export — `TX-ROOT-20260927-001`

Exact text, but begins mid-scene at source turn 4 (Aeon/Chosen arc). Ordinals below are retained-message ordinals, not turn numbers.

Directory: `canons/ROOT/transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/`

| # | Messages | KB | Speakers | Contents |
|---:|---|---:|---|---|
| 001 | [0001–0018](transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-001_messages-0001-0018.md) | 111 | Aeon, Jake, Eve, Blue, Mira, Villy | Phill decides to become Aeon's chosen; split-mind devil's advocate; Eve; protection/agency questions with Aeon. |
| 002 | [0019–0070](transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-002_messages-0019-0070.md) | 100 | Jake, Aeon, Villy, Minaga, Blue, Morenaga | Would Aeon help without blessing; "silly snake Jake"; asterisk/parenthesis RP rules; Shroud skill; "chosen of Cloky"; Vex-chat™ invites and profile pictures. |
| 003 | [0071–0138](transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-003_messages-0071-0138.md) | 103 | Jake, Artemis, Minaga, Eve, Aeon, Villy | Vex the fox: petting by Aeon/Artemis/Eve; Minaga cutaways. |
| 004 | [0139–0170](transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-004_messages-0139-0170.md) | 101 | Jake, Aeon, Artemis, Villy, Blue, Billy | Fox archery pranks (forehead thoks); connection-travel skill; Aeon's pettiness; flight-history reversal. |
| 005 | [0171–0206](transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-005_messages-0171-0206.md) | 101 | Jake, Aeon, Blue, Villy, Artemis, Billy | Fox vs Jake with time/connection tricks; Aeon calls Phill friend; connection directionality; sensation duplication. |
| 006 | [0207–0234](transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-006_messages-0207-0234.md) | 104 | Jake, Aeon, Villy, Artemis, Blue, Billy | Sensory-sharing pranks with Artemis; reverse-the-arrow tests; semantic armour concept; DING. |
| 007 | [0235–0268](transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-007_messages-0235-0268.md) | 102 | Jake, Artemis, Mira, Blue, Villy, Aeon | Phill vs Jake sword fight, clothes removal, Artemis flustered. |
| 008 | [0269–0314](transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-008_messages-0269-0314.md) | 100 | Mira, Aeon, Villy, Blue, Eve, Billy | Comforting Artemis; Eve; Mira love; soul-bound jars; Vex-chat signoff. |
| 009 | [0315–0380](transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-009_messages-0315-0380.md) | 102 | Valdemar, Minaga, Blue, Mira, Billy, Aeon | Vex-chat group; Minaga maze-hysteria chats; Valdemar. |
| 010 | [0381–0456](transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-010_messages-0381-0456.md) | 102 | Mira, Eve, Valdemar, Blue, Billy, Minaga | Consulting for Minaga; Eve; kiss-by-the-tree romance scene. |
| 011 | [0457–0535](transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-011_messages-0457-0535.md) | 103 | Mira, Art, Jake, Artemis, Eve | Bow analysis with Art; intimacy; return to Mira; finding Jake about the new relationship. |
| 012 | [0536–0587](transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-012_messages-0536-0587.md) | 106 | Jake, Artemis | "Anti-girlfriend alliance" / "bad choices were Chosen" chat; challenge to Aeon; Phill vs Jake all-out. |
| 013 | [0588–0635](transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-013_messages-0588-0635.md) | 104 | Jake, Mira, Villy, Artemis, Art | Sensory-overload attack on Jake; Mira and Artemis summoned; recovery; sleepover. |
| 014 | [0636–0703](transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-014_messages-0636-0703.md) | 102 | Mira, Jake, Art, Villy, Billy, Artemis | Who fights try-hard Jake next; liberated Villies; chocolate and wood-elf trait paper; Blue's ears. |
| 015 | [0704–0745](transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-015_messages-0704-0745.md) | 100 | Jake, Villy | Chocolate sample set; reaching Aeon via Clok; Billy's precognition. |
| 016 | [0746–0811](transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-016_messages-0746-0811.md) | 106 | Jake, Meira, Mira, Art, Eve, Blue | Causality is consensual; Villy's worry; group hug; Meira introduced (elves); Artemis–Jake status. |
| 017 | [0812–0865](transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-017_messages-0812-0865.md) | 89 | Meira, Jake, Villy, Eve, Billy, Mira | Meira study chat; Flutter butterfly race; "thok-agedon" montage; Nevermore napping. |
| 018 | [0866–0966](transcripts/sessions/2026-09-27/TX-ROOT-20260927-001/shard-018_messages-0866-0966.md) | 88 | Meira, Jake, Mira, Art, Billy, Villy | Meeting Meira in person as Vex; ear-sensitivity study; references joke. End of export (turn-90 USER, no reply). |

## Known gap

Neither source contains the `Flirt eve` → `FE2` stretch (Morenaga relational thread, Aeon conversation, Derek-A/1/I distinction). See `transcripts/gaps/GAP-ROOT-20261010-001.yaml`.
