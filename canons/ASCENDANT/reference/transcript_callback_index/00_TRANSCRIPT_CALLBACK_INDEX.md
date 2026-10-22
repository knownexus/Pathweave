# ASCENDANT — Transcript Callback Index

**Purpose:** retrieval layer for memorable transcript events, running jokes, callback hooks, relationship moments, objects, nicknames, promises, unusual interactions and other details worth re-grounding before a later callback.

**Authority:** reference/index only. This file and its chunk files are **not canon authority** and never override the ASCENDANT authority hierarchy, PENDING ledger facts, explicit retcons, or exact transcript/source evidence. Before using a callback in roleplay, retrieve and check the cited source passage and current character-knowledge/continuity state.

## Indexing rules

- Build incrementally in source order; do not attempt to flatten the entire archive into one pass.
- ASCENDANT inherits applicable pre-fork ROOT history. Index common-ancestry ROOT source evidence first, in chronological source order, then continue through ASCENDANT post-fork evidence.
- Do **not** duplicate ROOT transcript payloads into ASCENDANT merely for indexing. Callback chunks may live here while pointing directly to the original ROOT evidence.
- Later retcons/current authority still control present truth; inherited ROOT evidence is historical evidence, not an override of newer ASCENDANT canon.
- Prefer exact repository-hosted transcript/source evidence. A receipt or summary is not a substitute for missing literal text.
- For new chunks, cite the stable transcript package ID (`TX-ROOT-*` / `TX-ASC-*`) first, then the manifest-resolved shard filename and message/turn locator. Use the smallest shard or adjacent shard set that contains the needed context instead of reopening a large legacy source by default.
- Existing chunk files that cite legacy archive paths remain valid because those archival paths are retained as forensic compatibility evidence.
- Record enough search terms to find an item from multiple directions: characters, joke phrase, object, place, relationship, scene type, etc.
- Preserve uncertainty. Do not promote inference into fact.
- A callback entry means **“this occurred in the cited evidence”**, not “every current character knows this,” “the relationship still has the same status,” or “the callback is always appropriate.”
- When an indexed event is superseded or retconned, annotate it rather than silently deleting the historical source pointer.

## Source-order plan

1. ROOT imported package `TX-ROOT-20260927-001` — New Canon literal export. **Callback coverage complete through retained visible message 0966.**
2. ROOT imported package `TX-ROOT-20261010-001` — recovered Mira source. **Callback coverage complete through message 1789.**
3. ROOT/common-ancestry live-spool chain — archived Parts 1–3, chronology repair, and current active ROOT spool. **Callback pass complete through the current captured endpoint; explicit uncaptured spans remain GAPs and were not reconstructed.**
4. ASCENDANT post-fork immutable packages, in `transcripts/packages.yaml` order. **Packages 001–008 now covered. Package 008 (`TX-ASC-20261016-001`) supplies exact CP016→CP017 source and is scene-level indexed through message 0934.**
5. ASCENDANT live-spool chain (now sealed: through-CP006 `TX-ASC-20261020-011`, original spool `-012`, Part 2 `-013`, Part 3 `-014`, Part 17 `-015`; ROOT Parts 1–3 and the frozen ROOT spool are `TX-ROOT-20261020-001`…`-004`). **Historical through-CP006 spool and Parts 1–6 have retrieval coverage at their retained endpoints. Parts 5 and 6 are indexed by chunks 029–030; Part 6 still contains explicit GAPs. Part-4's former CP015→CP016 GAP is retained only as historical provenance; exact recovered scene retrieval now routes through `TX-ASC-20261015-001`. Continue from the registry-designated active spool, and reopen raw sources before callbacks.**
6. ASCENDANT sealed live spools Parts 9–16 and immutable live captures CAP-000001–000020 (`TX-ASC-20261018-005` … `TX-ASC-20261020-001`). **Indexed 2026-10-20 by chunks 034–045.** Part 17 is sealed as `TX-ASC-20261020-015` and indexed by chunk 056.

## Chunk manifest

| Chunk | Source coverage | Focus | Status |
|---|---|---|---|
| [000](000_ROOT_Mira_Messages_0001-0016.md) | `TX-ROOT-20261010-001`, messages 0001–0016 | warning-sign ruin, Gaze Reaper Basilisk, petrification experiments, garden-gnome joke, early Phill/Mira dynamic | indexed |
| [000b](000b_ROOT_Mira_Messages_0017-0032.md) | `TX-ROOT-20261010-001`, messages 0017–0032 | Thornback Maw, monster-part arrows, combat “me-ness,” willow-bat outing, Perception/flexibility jokes, tracking | indexed |
| [000c](000c_ROOT_Mira_Messages_0033-0225.md) | `TX-ROOT-20261010-001`, messages 0033–0225 | willow-bat ecology, Blightroot Devourer, early Earth/System history, Bloodline-origin material | indexed |
| [000d](000d_ROOT_Mira_Messages_0226-0383.md) | `TX-ROOT-20261010-001`, messages 0226–0383 | Bloodline privacy, Leonard and Bruce, household/crafting jokes, editable System-interface discovery | indexed |
| [000e](000e_ROOT_Mira_Messages_0384-0862.md) | `TX-ROOT-20261010-001`, messages 0384–0862 | personal-interface memory tooling, spar journals, prediction/Blue, Shadow-medium development, Bruce, Mira armour/Fuck Warding | indexed |
| [000f](000f_ROOT_Mira_Messages_0863-1241.md) | `TX-ROOT-20261010-001`, messages 0863–1241 | Artemis incarnation hunt, compensation seams, Villy wager/silly-snake/nibble-bones, Billy, Nevermore and Minaga severance | indexed |
| [000g](000g_ROOT_Mira_Messages_1242-1789.md) | `TX-ROOT-20261010-001`, messages 1242–1789 | Morenaga labyrinth, evidence-driven Identify, Blue/Leonard pajamas, controlled perception research, old Artemis, persistent Artemis externalization | indexed; recovered Mira source complete |
| [000h](000h_ROOT_New_Canon_Messages_0001-0304.md) | `TX-ROOT-20260927-001`, messages 0001–0304 | Aeon Chosen adversarial review, Vex/Aeon fox callbacks, Artemis transformation agency, localized sensory routing | indexed |
| [000i](000i_ROOT_New_Canon_Messages_0305-0609.md) | `TX-ROOT-20260927-001`, messages 0305–0609 | Jake mental-hug/best-friend callbacks, Vex-chat group, MAZE/EZAM bureaucracy, Art/Mira relationship beats | indexed |
| [000j](000j_ROOT_New_Canon_Messages_0610-0966.md) | `TX-ROOT-20260927-001`, messages 0610–0966 | recovery jokes, Altmar/no-revolutions, time-travel proof protocol, Meira/Flutter/Vex study callbacks | indexed; New Canon package complete |
| [000k](000k_ROOT_Live_Spool_Part1.md) | `TX-ROOT-LIVE-001` historical chain, archived Part 1 | Covenant messaging controls, living-reference maintenance, gambling/favour resolution | indexed |
| [000l](000l_ROOT_Migration_and_Pathweave_Naming.md) | ROOT live chain: chronology repair + archived Parts 2–3 | Pathweave naming, GitHub migration, branch isolation, transcript-repair provenance | indexed |
| [000m](000m_ROOT_Live_Active_Gap_and_Cutover.md) | current ROOT active spool | explicit OOC GAP and GitHub-authority cutover endpoint | indexed to captured endpoint; GAP preserved |
| [001](001_Alt1b_Turns_004-011.md) | `TX-ASC-20261007-001`, opening turns 004–011 | Eve, Alice model, shed/menace jokes, parenthood possibility, save-state ethics | indexed |
| [002](002_ASCENDANT_Alt1b_Messages_0012-0182.md) | `TX-ASC-20261007-001`, remaining package through message 0182 | Alice read-only save, Derek/Not-Derek training, hostile furniture, tarp lesson, Vex movement-frame combat | indexed; package 001 complete |
| [003](003_ASCENDANT_Alchemy_Continuation_Messages_0001-0094.md) | `TX-ASC-20261007-002`, messages 0001–0094 | Villy alchemy lesson, appropriate ingredients, intelligently cheap potion, mechanism-first experimentation | indexed; package 002 complete |
| [004](004_ASCENDANT_Control_Experiment_Turns_0000-0250.md) | `TX-ASC-20261010-001`, turns 0000–0250 / messages 0001–0502 | Aeon time/causality tests, combat guide, cognition, extra-credit/threat-model jokes, Vex privacy correction, Artemis Realm shed/foundations | indexed |
| [005](005_ASCENDANT_Control_Experiment_Turns_0251-0501.md) | `TX-ASC-20261010-001`, turns 0251–0501 / messages 0503–1004 | lodge/landlady/home persistence, Bloodline Realm pulse, house tour, P-7 guy cave, fox pool, Jake game résumé, shuffleboard | indexed |
| [006](006_ASCENDANT_Control_Experiment_Turns_0502-0748.md) | `TX-ASC-20261010-001`, turns 0502–0748 / messages 1005–1498 | resisted precognition, kitchen-timer future sight, Villy/Aeon property pitches, hypersonic slides, coherent illusion test, false-release authentication, consent-scoped Villy Bloodline partition experiment | indexed |
| [007](007_ASCENDANT_Control_Experiment_Turns_0749-0993.md) | `TX-ASC-20261010-001`, turns 0749–0993 / messages 1499–1988 | Villy Bloodline router security, Token diplomacy, Order snack raid, Villy goes to school, alchemy-as-hunt, Jake expert correction, laboratory-family beats, sleep wiggles | indexed |
| [008](008_ASCENDANT_Control_Experiment_Turns_0994-1184.md) | `TX-ASC-20261010-001`, turns 0994–1184 / messages 1989–2370 | Vex Inc charter formation, Aeon governance/ethics, temporal wage theft, Eve compensation philosophy, Minaga Independent Director interview and parallel due diligence | indexed; package 003 complete |
| [009](009_ASCENDANT_Villy_Meets_Minaga_Messages_0001-0394.md) | `TX-ASC-20261011-001`, messages 0001–0394 | Minaga onboarding, Tiny Vex approval, Morenaga Finance interview, Vex Inc founding jokes, waterslide onboarding, authored sensory-labyrinth product tests | indexed |
| [010](010_ASCENDANT_Villy_Meets_Minaga_Messages_0395-0786.md) | `TX-ASC-20261011-001`, messages 0395–0786 | puzzle-control running bits, Project One spacecraft, Earth return framing, Court infiltration/security review, Umbra Divine-Realm breach test | indexed |
| [011](011_ASCENDANT_Villy_Meets_Minaga_Messages_0787-1180.md) | `TX-ASC-20261011-001`, messages 0787–1180 | Umbra rematch/date callbacks, airplane cake, Judge/token joke, banana contract, consent boundary, recursive Vex paperwork and grievance remedy | indexed; package 004 complete |
| [012](012_ASCENDANT_Comedic_Dialogue_Messages_0001-0408.md) | `TX-ASC-20261012-001`, messages 0001–0408 | Miranda/Vex prank aftermath, Jake/eels, Celerita Musa and Palimpsest formation, Rick/guardener, Eel Racing/Mr Wiggles governance, partner/Umbra communication, Glorious Leader Order mural | indexed |
| [013](013_ASCENDANT_Comedic_Dialogue_Messages_0409-0920.md) | `TX-ASC-20261012-001`, messages 0409–0920 | Order mural scholarship/source criticism, Wyrmgod book review, Founder compensation, judgment-snake ecosystem, Sid/SMS logistics, Eve/Nevermore 0.10% weave, wind/cricket/reconnaissance-mouse opening | indexed |
| [014](014_ASCENDANT_Comedic_Dialogue_Messages_0921-1430.md) | `TX-ASC-20261012-001`, messages 0921–1430 | Scout/Liora Floor-26 bond, Trailmouse Mantle, ordinary-party competence, burrower rescues, medicinal plants, Wayfinder Node, Morse/tapping communication | indexed; package 005 complete |
| [015](015_ASCENDANT_Comedic_Dialogue_Continuation_Messages_0001-0232.md) | `TX-ASC-20261012-002`, messages 0001–0232 | Scout/Liora choice-to-stay, Tavian/Stick Man, first-principles mana teaching, Vector Dominion evolution, Teaching Mouse duel, Eve private affection, Floor-26 completion and explicit party membership | indexed; package 006 complete |
| [016](016_ASCENDANT_Live_Spool_Through_CP006.md) | ASCENDANT historical live spool `12_LIVE_RAW_TRANSCRIPT_THROUGH_CP006.md` | Tiny Jake backlash-routing tests, ArtWarp consent joke, Sylphie delivery message, historical GAP/provenance repair, stale Alice branch correction, CP006 source endpoint | indexed; spool segment complete |
| [017](017_ASCENDANT_Live_Spool_CP007-CP008.md) | ASCENDANT live spool `12_LIVE_RAW_TRANSCRIPT.md`, imported receipts + exact visible batch before CP008 | cathartic one-thread combat, happy-Jake selfie, concussion jokes, alchemy concentration photos, Artemis-only wiggle clip, expanded cuddle, tickle-fight setup | indexed through CP008; boundary ambiguity preserved |
| [018](018_ASCENDANT_Live_Spool_Part2_Gaps_and_Routing.md) | ASCENDANT `12_LIVE_RAW_TRANSCRIPT_PART2.md`, CP008→CP013 maintenance/source-routing segment | explicit compacted GAPs, CP009 sync/Stride receipt, CP010 partial endpoint, CP011 exact-source supersession, CP012→CP013 Miranda/Vex GAP | indexed; no missing prose reconstructed |
| [019](019_ASCENDANT_Live_Spool_Part3_CP015_Tail.md) | ASCENDANT `12_LIVE_RAW_TRANSCRIPT_PART3.md`, exact CP015 tail after package 006 | party-membership celebration, dignified/fearsome-adventurer joke, Tavian outlevel warning, unanswered Floor 27 question | indexed; short exact tail complete |
| [020](020_ASCENDANT_Live_Spool_Part4_CP016_Gap_and_Sync.md) | `TX-ASC-LIVE-001` / `12_LIVE_RAW_TRANSCRIPT_PART4.md` | historical CP015→CP016 GAP receipt, Floor-32 conservative safe delta, PARTIAL sync history | indexed; GAP now source-repaired by package 007 |
| [021](021_ASCENDANT_20261015_Floors27-30.md) | `TX-ASC-20261015-001`, messages 0001–0174 | Floor 27 Flooded Steps, Gerald, Norman, Floors 28–30, Siegeborn Colossus, Squeakmancer | indexed; package 007 scene map |
| [022](022_ASCENDANT_20261015_Minaga_Labyrinth.md) | `TX-ASC-20261015-001`, messages 0175–0708 | Minaga labyrinth, guidebook, Archmage escalation, weaponized squeaking, final boss, private reveal | indexed; package 007 scene map |
| [023](023_ASCENDANT_20261015_Floor32_Scout_Relationships_Crafting.md) | `TX-ASC-20261015-001`, messages 0709–1553 | bowyer/archer mouse, Scout continuity experiment, Phill meets Scout, relationships/cheese, magic/crafting callbacks | indexed; package 007 scene map |
| [024](024_ASCENDANT_20261015_Races_Frictionless_Spar.md) | `TX-ASC-20261015-001`, messages 1554–1850 | prey/races, team pursuit, frictionless spar, recovery, elf-ball/cuddle endpoint | indexed; package 007 scene map complete |

| [025](025_ASCENDANT_20261016_Cuddles_Archery_Cheese_Authority.md) | `TX-ASC-20261016-001`, messages 0001–0202 | remote archery, cheese, Wyrmgod Authority discovery | indexed |
| [026](026_ASCENDANT_20261016_Authority_Eggbert_and_Principle.md) | `TX-ASC-20261016-001`, messages 0203–0416 | Eggbert/breakfast, Authority contests, Principle-Bound recognition | indexed |
| [027](027_ASCENDANT_20261016_Umbra_Date_Crystallised_Intent.md) | `TX-ASC-20261016-001`, messages 0417–0706 | second date, gardens/reading, crystallised intent | indexed |
| [028](028_ASCENDANT_20261016_Umbra_Partnership_Court_Protocols.md) | `TX-ASC-20261016-001`, messages 0707–0935 | containment, partnership, Court protocols, simulated Jake | indexed; package 008 complete |
| [029](029_ASCENDANT_Live_Spool_Part5_Trauma_and_Umbra.md) | historical live spool `12_LIVE_RAW_TRANSCRIPT_PART5.md` | exact retained trauma disclosure, fear of Phill's capabilities, Umbra's support and safety boundaries; initial GAP retained | indexed; spool chronology partial |
| [030](030_ASCENDANT_Live_Spool_Part6_Current_Tail.md) | active live spool `12_LIVE_RAW_TRANSCRIPT_PART6.md` / `TX-ASC-LIVE-001` | current exact tail, explicit GAP receipts, gifted-dagger source lookup, OOC transcript integration request, book-source cross-links | indexed; scene outcome/location unresolved |
| [031](031_ASCENDANT_20261018_Umbra_Overnight_Cognition_Facility.md) | `TX-ASC-20261018-002`, messages 0001–0549 | Umbra overnight, cognition partitioning, Novi training, mindscape facility | indexed |
| [032](032_ASCENDANT_Sealed_Live_Spools_Parts4_to6.md) | `TX-ASC-20261015-002`, `TX-ASC-20261016-002`, `TX-ASC-20261017-001` | sealed live spools Parts 4–6 | indexed |
| [033](033_ASCENDANT_Sealed_Live_Spools_Parts7_to8.md) | `TX-ASC-20261018-003`, `TX-ASC-20261018-004` | sealed live spools Parts 7–8: Aeon meets Novi, family gathering | indexed |
| [034](034_ASCENDANT_Sealed_Live_Spools_Parts9_to10.md) | `TX-ASC-20261018-005`, `TX-ASC-20261018-006` | undercover Academy recruit exercise, false identities, Caleb safeguards, security abort, family outing, baby combat Jake, Novi observer, Mythical glaive, Pretty neat pun | indexed |
| [035](035_ASCENDANT_Sealed_Live_Spools_Parts11_to12.md) | `TX-ASC-20261018-007`, `TX-ASC-20261018-008` | Artemis punctuation mark, Vex DM, Jake brother, cinnamon rolls, Caleb, Maja, Caleb's unnamed child, Phill taught Jake baking, happy by proxy | indexed |
| [036](036_ASCENDANT_Sealed_Live_Spool_Part13.md) | `TX-ASC-20261019-001` | Dominion catch-up/manual shadow, final C-grade selection (two option sets, OOC rewrite), The Hunt Has No Prescribed Form, homing spoon / no-homing-cutlery bit, forgotten level-320 selection, retained/threshold-locked selection, Greater Prey → The Hunt Proves Its Own Reach, friends' rankings | indexed |
| [037](037_ASCENDANT_Sealed_Live_Spool_Part14.md) | `TX-ASC-20261019-002` | persistent attack media, no-target loop, 30-second grace exit, sushi theft trial, Sushi God, Artemis secure delivery, airplane sushi, airplane-cake retelling, landing area | indexed |
| [038](038_ASCENDANT_Sealed_Live_Spool_Part15.md) | `TX-ASC-20261019-003` | second mountain race, spectator bubble, formation consequence-stop, Jake mountain crash, crash protection, Step in place, Phill bullshit, shared connection perception, attack-link suppression | indexed |
| [039](039_ASCENDANT_Sealed_Live_Spool_Part16.md) | `TX-ASC-20261019-004` | shared causal perception, connection suppression, peripheral-vision connection, seek-intent connection, anomaly-detection thread, intent query, Identify pulse, capture through connection, Court briefing hypothetical | indexed |
| [040](040_ASCENDANT_Live_Captures_CAP001_to_CAP005.md) | `TX-ASC-20261019-005`–`TX-ASC-20261019-009` | Nightmare Domain group test, Novi special setting, Uncle Jake teasing, Phill disembodied void voice, performance review, Umbra outside, Part 17 capture completion, GAP-ASC-20261019-005 not filled, Nightmare Domain percentages | indexed |
| [041](041_ASCENDANT_Live_Captures_CAP006_to_CAP010.md) | `TX-ASC-20261019-010`–`TX-ASC-20261019-014` | Nightmare Domain, Artemis 80% sight threshold, torture device, 90% all senses lost, would-I-use-it, domain hearing channel, Umbra second fight, Novi hot chocolate, Jake stopped talking joke | indexed |
| [042](042_ASCENDANT_Live_Captures_CAP011_to_CAP016.md) | `TX-ASC-20261019-015`–`TX-ASC-20261019-020` | Artemis, Nightmare Domain 85%, All of Me, Words Fail, Ben Platt, mask, self-hatred, abandonment, power contingency | indexed |
| [043](043_ASCENDANT_Live_Capture_CAP017.md) | `TX-ASC-20261019-021` | Beren and Lúthien, Tolkien, Silmarillion, Zelda Hylian, Puck, Jake preferred Elf, Phill sings, Sindarin reprise on one knee, Lu nickname boundary | indexed |
| [044](044_ASCENDANT_Live_Capture_CAP018.md) | `TX-ASC-20261019-022` | Villy first language, whatever the fuck language Villy uses, Abyssal exam, Draconic, Fus Ro Dah, Skyrim, comparative phonology, fangs to teeth, Draconic dialect | indexed |
| [045](045_ASCENDANT_Live_Captures_CAP019_to_CAP020.md) | `TX-ASC-20261019-023`, `TX-ASC-20261020-001` | Villy, Nightmare Domain, Phill's output percentage, first big step, 70 limit Jake/Mira/Art, 75 cliff, 80 blindness, 85, 90 total sensory loss | indexed |
| [046](046_ASCENDANT_Gap_Repair_CAP014_to_CAP015.md) | `TX-ASC-20261019-024` | gap repair GAP-ASC-20261019-007: Phill tells Artemis the weaker version was used on Umbra, full 100 only on himself | indexed |
| [047](047_ASCENDANT_Gap_Repair_CAP015_to_CAP016.md) | `TX-ASC-20261019-025` | gap repair GAP-ASC-20261019-008: Artemis stops at 85, dome ends, anti-aggression barrier (no-Artemis zone), hot chocolate bet | indexed |
| [048](048_ASCENDANT_Gap_Repair_Part12_to_Part13.md) | `TX-ASC-20261019-026` | gap repair GAP-ASC-20261019-001: Academy disclosure to Mira, Art, Artemis and Eve and the cover-story design, shadow-armour reveal, Jake spar, durability and phasing tests, Phill vs. Artemis (she yields), dome playback, Dominion evolution and Class 350 | indexed |
| [049](049_ASCENDANT_Gap_Repair_Part16_to_Part17.md) | `TX-ASC-20261019-027` | gap repair GAP-ASC-20261019-005: Part 16 `/transcript` completion, Pebble Contract bedroom scenario and defender rules, Nightmare Domain offer and participants' limits, ~30% headroom above Artemis's level, Umbra's test to just below 80% | indexed |
| [050](050_ASCENDANT_20261020_Shadow_Armour_Replay_Artemis_Commentary.md) | `TX-ASC-20261020-002`–`TX-ASC-20261020-004` | shadow-armour fight replay, Artemis commentary, model-confirmation habit, rematch rivalry | indexed |
| [051](051_ASCENDANT_20261020_Mira_Circle_Foxes_Umbra_Baseline.md) | `TX-ASC-20261020-005`–`TX-ASC-20261020-007` | Mira circle challenge, Fen/Jen/Nora foxes, Caleb contract clause, Umbra pre-restriction baseline | indexed |
| [052](052_ASCENDANT_20261020_Cookie_Assassin_Inn_Evening.md) | `TX-ASC-20261020-008` | Cookie Assassin nickname, assassin-school discussion, inn evening | indexed |
| [053](053_ASCENDANT_20261020_Undercover_Academy_Intake.md) | `TX-ASC-20261020-009` | rolled-back arrival, cover identities, intake forms, observation assessment | indexed |
| [054](054_ASCENDANT_20261020_Academy_Assessment_Partial.md) | `TX-ASC-20261020-010` | observation/decision assessment, physical baseline, padded-knife test (Jake = Phill's cover) | indexed |
| [055](055_ASCENDANT_20261021_Academy_Placement_Residence_Kitchen_Plushes.md) | `TX-ASC-20261021-001`–`TX-ASC-20261021-006` | placement summaries, "do not mistake friendliness for lack of caution", residence rules, timetables, kitchen access, Room 214, shadow-fox/duck/axolotl plushes, Cookies and Connections, friendship bread | indexed |
| [056](056_ASCENDANT_Sealed_Live_Spool_Part17.md) | `TX-ASC-20261020-015` | Umbra's Nightmare Domain to Artemis's level, "End it", group domain setup, recovery lounge, tickling under review | indexed |

## Retrieval categories

These tags are intentionally broad and reusable across chunks:

`#joke` `#running-bit` `#nickname` `#quote-hook` `#relationship` `#promise` `#boundary` `#gift` `#object` `#place` `#first` `#experiment` `#combat` `#vex` `#covenant` `#family` `#knowledge-boundary` `#emotional` `#mechanics-adjacent` `#future-hook`

## Source routing

The authoritative transcript/source routing is `control/branch_registry.yaml` plus the applicable canon's `transcripts/packages.yaml` and `12_TRANSCRIPT_INDEX.md`. Package manifests map stable transcript IDs to ordered retrieval shards and retain exact source provenance. Chunk files should cite shard/message/turn locators so the exact evidence can be reopened with minimal retrieval overhead.
