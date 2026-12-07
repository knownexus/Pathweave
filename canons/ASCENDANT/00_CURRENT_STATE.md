# ASCENDANT — 00_CURRENT_STATE

**BRANCH GUARD:** ASCENDANT persistent canon only. Never use this state to update ROOT.


**Current checkpoint:** `ALT-CP-20261207-095` — the Order's party-combat training hall (the active scene): Day 111 afternoon, Team Team has passed Fundamentals of Party Combat and Phill has asked the instructor for a friendly duel.
**Latest sync attempt:** `ALT-SYNC-20261207-193` — PARTIAL: promoted the indexing-backlog deltas (Phill's ear measurements and who saw the pure Eidolon form on 21 Nov; no scene change); the indexing backlog is now empty. Earlier `ALT-SYNC-20261207-192` — PARTIAL: promoted the indexed `TX-ASC-20261206-001` deltas (callback 461; no scene change). Earlier `ALT-SYNC-20261207-191` — PARTIAL. Promoted the 7 Dec export `TX-ASC-20261207-001` (839 messages; callback 460): the Day 110 restoration class, Villi and Pockets, Day 111 morning and Make Make's first lecture, the hexagon experiments, Duskleaf learning Phill is a god, the Why seminar proposal, and Team Team's party-combat class. Older source gaps, the ten named coverage repairs and the indexing backlog remain.
**Last complete safe-canon sync:** `ALT-SYNC-20261022-033`.
**Saved endpoint:** `TX-ASC-20261207-001` msg 0839, **the Order's party-combat training hall**: after the sandwiches, the shield and wall demonstrations, the practice match and the eighteen shadow spears, Phill (Make Make) says "my speciality is mana manipulation, I just like being a healer" and asks the instructor (a warrior, defensive combat) for a duel; the instructor agrees to a friendly spar and asks the conditions ("equalised attributes and independent techniques, or something different?"). Phill is next.
**Provenance:** `TX-ASC-20261207-001` (the owner's 7 Dec 2026 export, 839 retained messages in 9 shards; callback 460; sixteen chunks re-joined in order). Message 0001 is the `[[start]]` card, 0003 a `[[refresh]]`, 0005 `[[start]]` resumes CP094 exactly. The Day 110 restoration class (0031–0122) is a flashback to the afternoon of the date; Day 111 begins at 0243. Source through CP094: `TX-ASC-20261206-002`; CP093: `TX-ASC-20261206-001`.
**Rotation note:** the exact previous state is `state_archive/00_CURRENT_STATE_THROUGH_ALT-CP-20261206-094.md` (Git blob `419eaf8416cbc68cb4eac818797114356b2de58e`; it holds the historical ALT-SYNC-20261205-186 resume block, its just-happened summary and the CP090 scene IDs); earlier: `state_archive/00_CURRENT_STATE_THROUGH_ALT-CP-20261204-089.md` (Git blob `52352e951cb43089689d2a763b0d37ca578eaa64`); earlier: `state_archive/00_CURRENT_STATE_THROUGH_ALT-CP-20261203-088.md` (blob `1396d1441acc769f580eac8df4734615edf99ae9`). **The only resume point is the current Resume instruction below.**

## Resume instruction — ALT-CP-20261207-095

**Location:** the Order's party-combat training hall.

The place is INFERRED (the chat names the class, not the hall). Willowmere is the household's residence at the Order; the lake there holds Villi.

**Time:** **93rd era, Year 18, Day 111, 14:00 MST** (confirmed by Phill, 7 Dec, after the sync). Context: the lecture was at 10:00; lunch followed; the class ran through sandwiches and a practice match; the instructor is invited to dinner at 19:00.

**Privacy:** family only; ordinary names. At the Order, strangers still know only the personas (`00_ORDER_PERSONAS.md`). The instructor, the opposing party and the students know only Make Make, Stab Stab, Pew Pew, Mix Mix, Bonk Bonk and Plan Plan (Team Team). Duskleaf now knows Phill is a god (Fourth Circle, two days) from the Day 111 lunch.

**Present:** Phill, Umbra, Jake, Villy, Valdemar and Gudrun.

In persona at the Order: Make Make, Stab Stab, Pew Pew, Mix Mix, Bonk Bonk and Plan Plan (Team Team), with the unnamed party-combat instructor beside them. Owner rule: the six are the real Team Team; each is a mid-D-grade avatar at the house, except Jake (B-grade, restricting himself).

Make Make keeps his nominal D-grade reserve of 100,000 mana at level 161 (about 92,000 left after the match); he used no skills in the class. Owner OOC corrections to keep: call him Jake, never Jacob; do not make Bonk shout constantly; Umbra's stealth startles Phill ("AH FUCK!") and a bell is a running joke.

**Scene IDs** (generated from `registry/bodies.yaml` by `control/tools/scene_registry.py --write`; edit the registry, not this block):

```yaml
scene:
  checkpoint: ALT-CP-20261207-095
  location_id: LOC-order-party-combat-training-hall
  focus_body: BODY-make-make
  present: [CHR-phill, CHR-umbra, CHR-jake, CHR-villy, CHR-valdemar, CHR-gudrun]
  endpoint: TX-ASC-20261207-001#0839
```

**Exact endpoint** `TX-ASC-20261207-001` msg 0839 (the Order's party-combat training hall): Phill asks the instructor, "i was wondering if you'd be interested in a duel". The instructor, a warrior of defensive combat and party coordination, is "pleasantly surprised", agrees to a friendly spar ("a dedicated mana specialist") and asks for the conditions. Stab offers to mind Phill's sandwich; Bonk asks to watch and the instructor says yes. Wait for Phill. The instructor is coming to dinner at 19:00 (pulled pork, fresh bread, roast vegetables, roast potatoes) at Willowmere and has Phill's contact token; he wants to run a combat-healing workshop for whole adventuring parties.

**Just happened (`04` 7 Dec; callback 460):** (Day 110 afternoon) the restoration class where Phill taught fourteen students free-form mana; kebabs; **Villi** (a purple river serpent, 800 MC, now in the Willowmere lake) and **Pockets** (a hoarding creature, 1,200 MC, a gift to Art); Villy introduced to "his cousin"; (Day 111) breakfast with Novi, who is trialling an apprenticeship with the Pantheon of Life warden; **Make Make's first lecture** (30 students, the foundation class at capacity), the hexagon fusion experiments with Villy, Jake, Umbra and Duskleaf, Duskleaf told that Phill is a god, a free "How and When to Ask 'Why'" seminar proposed (90 minutes, registration next week); **Team Team passed Fundamentals of Party Combat**.

**Earlier (6 Dec, `02` §1.37; `04` 6 Dec):** gifts and goodbyes at Tonken's table; local Jake and Artemis; Nevermore, the local Eve and the Wyrmgod; **Lydia** (the local System, now independent) and **19.839 sextillion MC** of Genesis contracts (credited, LIC-006); home; **DPA-000003** (+2,892) and **581tn RU** spent to reach **4,000 / 4,000 / 4,000, Fourth Circle** (about 125tn RU left; Reconciliation 10: effective 2,295,481,612); **Little Moon**; the local Umbra at the Court of Shadows; the local Gudrun at Valhal (two spars); **a first date with the local Umbra**; the family plushies (Willowmere, 094).

**Earlier (Day 110 morning and lunch, `02` §1.36):** DPA-000002, five titles, Unique Lifeform ×6.0, Reconciliation 9 (749,602,409), the Liberator title, the three System-native individuals, Clara's Path (preliminary), the soul magic lesson and Willow, Caleb told at lunch, then the observation chamber and the fork (CP093).

**Unresolved continuity (7 Dec additions first):** Open from Day 110–111: the duel with the party-combat instructor (conditions unset) and his 19:00 dinner at Willowmere; the combat-healing workshop for whole parties; Make Make's Day 111 afternoon and Day 112, 14:00–17:00 advanced lesson, with Duskleaf, Jake and others attending; the free "How and When to Ask 'Why'" seminar (registration next week); Villi's and Pockets' care (Art keeps Pockets; Phill promised to automate Villi); Duskleaf's ingredient-extraction collaboration; the two recipes for the beginner alchemy class (Phill's and Duskleaf's); multiverse 2: Umbra's picnic (she chooses the place; Phill brings food) and Valdemar's stone. The avatar's registered thread count is 1,024; Phill's divine body (Phill – Umbra) is at Willowmere. Attributes: Reconciliation 10 (`02` §1.2), effective 2,295,481,612. Open: liberation compensation (no amount stated); the two Eves meeting; the local Umbra's picnic; Gudrun's and Valdemar's spars at home (the home Gudrun's duel was planned for Day 110); Clara's Path; the three System-native individuals; wedding planning; Make Make's lessons (Day 111, 10:00–12:00; Day 112, 14:00–17:00); Caleb's remaining questions (`05`).

## Body roster and continuing context

**Body roster** (one Phill; labels and rules `07a` §27; at least 120 octillion comfortable threads since 5 Dec, of which the roster allocates 492,544; at least 4 per body; 414 bodies):

| Label | Threads | Bodies | Where | Time rate | With | Doing | Mode | Last message |
|---|---:|---:|---|---|---|---|---|---|
| Phill – Make Make | 1,024 | 1 | the Order's party-combat training hall | 1:1 | Umbra (Stab Stab), Jake (Pew Pew), Villy (Mix Mix), Valdemar (Bonk Bonk), Gudrun (Plan Plan), the instructor | Day 111 afternoon: Fundamentals of Party Combat, about to duel the instructor | focus | `TX-ASC-20261207-001 0839` |
| Phill – Umbra | 2,048 | 1 | Willowmere | 1:1 | — | divine body at the Order residence while the Make Make avatar is out | paused | `TX-ASC-20261205-050 0022` |
| Phill – Bill | 2,048 | 1 | Courtyard Twelve | 1:1 | Ingrid, Erik, Lyrien | at home with Team Anxiety after the tavern | independent | `TX-ASC-20261130-051 0034` |
| Phill – Valhal | 191,804 | 1 | the Academy training grounds | 1:1 | Valdemar, Gudrun, Villy, Jake, Artemis, Minaga | paused | paused | `TX-ASC-20261126-020 0062` |
| Phill – Halvard | 1,024 | 1 | Halvard's shop | 1:1 | Halvard | the equipment commission discussion in a proper workspace | automated | `TX-ASC-20261130-002 0006` |
| Phill – gate guards | 4,096 | 2 | the Great Gate | 1:1 | — | on duty at Valhal's gate for the day (glaives) | automated | `TX-ASC-20261130-018` 0003 |
| Phill – Duskleaf | 2,048 | 1 | Duskleaf's laboratory | 1:1 | Duskleaf | modular alchemy research | automated | `TX-ASC-20261126-017 0012` |
| Phill – temporal alchemy | 2,048 | 1 | Phill's alchemy lab | 1:1 | Aeon (manifestation) | potions that mature without time | automated | `TX-ASC-20261126-017 0032` |
| Phill – Minaga | 4 | 1 | Phill's alchemy lab | 1:1 | Aeon | still in the lab | automated | `TX-ASC-20261126-013 0020` |
| Phill – Caleb | 1,024 | 1 | the training hall | 300:1 | Caleb | Bloodline research | automated | `TX-ASC-20261126-012 0038` |
| Phill – Mira and Art | 4,096 | 1 | Mira's home | 1:1 | Mira, Art | engagement dresses | automated | `TX-ASC-20261125-038 0004` |
| Phill – Eve | 2,048 | 1 | reading with Eve | 1:1 | Eve | VASC development | automated | `TX-ASC-20261125-039 0004` |
| Phill – Library | 200,000 | 400 | the Library | 300:1 | — | alchemy research (Vanguard paused) | automated | `TX-ASC-20261203-011 0052` |
| Phill – Tonken and Wardens | 79,232 | 1 | The Hearth Between Worlds | 1:1 | Tonken, Novi | domain ecology | automated | `TX-ASC-20261125-037 0002` |

**Thread total:** 492,544 allocated to the roster above; his comfortable capacity is now **at least 120 octillion** (`EXP-ASC-0485`, `02` §1.34; ceiling not found), so the rest is unallocated. The D-grade avatar of Phill for the Make Make cover is `Phill – Make Make`, 1,024 threads (owner, 5 Dec 2026). The two gate bodies' 4,096 threads and the 1,024-thread Phill – Halvard body are taken from Phill – Valhal (inferred). Short-lived bodies (each girlfriend's cuddle, the hummingbird on Jake, Professor Squeaky, Phill – Nevermore on Derek) merged back; **the body with Umbra is the original** and stays unchanged. The miniature winged manifestation's threads are not stated. **Phill – Bill is a deliberately separate life**; he and Hilda are open to Team Anxiety.

**Knowledge:** the engagement is public across the multiverse. **Clara is the System** is known to Phill, Umbra, Villy, Aven, Jake, Valdemar, Gudrun, Minaga, **Mira, Art, Artemis, Eve, Novi, Saelira and Caleb** (Day 110); Viridia heard jokes implying it; Elara is not stated to know; Elian is known only to Phill and Clara. **Phill is a god** is known to everyone present, including **Caleb** (Day 110: title and moniker shown; he does not know how Phill ascended, his Circle, the Void or Oras) (Viridia by napkin; Elara and her party in Nevermore). The three System-native individuals (Candidates 01–03) know Phill and Clara; the Order instructor and Willow know only "Make". **The System auditor role** is known at the table (Viridia learned it at dinner). The Order's staff and students (Liora, the faculty) know only "Professor Squeaky", an unidentifiable divine "void pet" of Jake's; Duskleaf has asked Villy about "the Void god in the Order". **Minaga** now knows of the A-grade death match (replay). Taren, Lysa, Orin, the Valhal baker and the Order's receptionist and examiner know only "Make"; Art used the alias Aria at the bakery. Edric's investment is private; Hadrik's party know Phill (not Bill); Erik, Lyrien, Ingrid and Maera do not know Bill is Phill. Eryth, Othar, Vaelith and Serath know the restoration Transcendence. Keth does not know "Jake – the student" is Phill. "The Maker" is **not** an established public epithet (owner correction).

**Out-of-scene owner-approved mechanics:** Beneficial Authority changes to another willing person without active resistance are permitted. Vex-chat icons are individual (Umbra 🌑, Villy 🐍, Morenaga 🪙). **Bill's skills are not restricted; he restricts his use of them.** Eidolon physiology immune to conventional poisons. Authority [Sovereignty of Choice] (26 Nov); external authority over himself severed (27 Nov). **5 Dec:** the Void Gods stay in the Void (owner); Umbra loves him as an assassin (her hesitation was drift); "Jacob" is only Villy's nickname for Jake; Villy has no horns; everyone knowing code was drift.

**Continuing context:** **Phill is a god: Divine, "The Unbound", [God of Freedom and Unbound Potential]; Eidolon of Unbound Becoming 1,874 / Guardian of the Inviolable Choice 1,752 / Architect of Unbound Horizons 1,996 (Day 110; Unique Lifeform ×6.0); 14 Transcendences; effective attributes 749,602,409 at Reconciliation 9 (the Liberator title is not yet reconciled); at least 120 octillion threads** (`02` §1.36 wins); Chosen: Aven, Clara, Novi; Independent Record Reserve 300tn RU (unspent); Divine Blessing: Elara. Mira remains **349/349/349**. Outstanding: Gudrun's martial duel and Valdemar's spar (Clara's assessment, the Unique Lifeform review and the Oras report were played on Day 110, `02` §1.36); **completed 5 Dec evening** — Novi accepted both parents' True Blessings over tea at home; Eve's independence project talk; Vex staffing, Primordial-5, DMA kits and Terra; Professor Squeaky's lessons; Viridia's entrance test; a wedding in a custom reality; Clara's and Elian's Paths; the realm's naming, governance and admissions (`divine_realm/06`); Minaga's Blessing decision; Vex's review of GH-VEX-SP001; Jake's reality and alchemy lessons; the Valhal training reality; the earlier items (Duskleaf's dossier, Halvard's commission, Kael's budget, Edric's sessions, Altmar visit, the Vanguard field trial, VASC, the court break-in contest, the Dreamwalker bedding). Prior memory seals, relationships, covenants, known names and privacy remain unchanged. Make Make and Stab Stab pretend to be married; Phill and Umbra are engaged (`08`). Umbra says "darling"/"love" only to Phill; Villy is cunning Vilastromoz, Jake's patron; Valdemar is human; Jake means Jake Thayne.
