**BRANCH GUARD:** ASCENDANT persistent canon only.

# System profiles — index

Mechanical profiles (levels, attributes, titles, skills, equipment) for the main group, created at the owner-requested review `ALT-SYNC-20261101-070`. Each file marks its sources: **[C]** Primal Hunter canon, **[S]** this story, **[I]** invented placeholder (C-grade characters only). Character personality, history and relationships stay in `../current/` and the main sheets. Phill's mechanics live in `../../02_Phill_Stat_Sheet.md`.

| Character | File | Basis |
|---|---|---|
| Jake Thayne | `Jake_Thayne_System_Profile.md` | Canon level-349 status + story changes |
| Caleb Thayne | `Caleb_Thayne_System_Profile.md` | Canon at matching time + invented gaps |
| Mira | `Mira_System_Profile.md` | Her full stat sheet (moved from `02b` on 4 Dec): story levels, skills and progression log + invented numbers |
| Art | `Art_System_Profile.md` | Invented, story-consistent |
| Blue | `Blue_System_Profile.md` | Story (class and profession unassigned) + invented numbers |
| Billy | `Billy_System_Profile.md` | Invented, story-consistent |
| Morenaga | `Morenaga_System_Profile.md` | Invented, story-consistent |
| Miranda Wells | `Miranda_Wells_System_Profile.md` | Canon at level 349 + invented numbers |
| Arnold | `Arnold_System_Profile.md` | Canon identity, held at peak C-grade + invented numbers |
| Dina | `Dina_System_Profile.md` | Canon identity and last level (311), advanced to 335 + invented numbers; no skill names invented |
| Villy, Artemis, Umbra, Eve | `Gods_and_Entities_System_Profile.md` | Canon and story facts only; no stats |

## Resource pools

Each profile with attributes lists maximum Health, Mana and Stamina. Primal Hunter canon method [C]:

- **Standard rate:** each point of Vitality gives 10 Health, each point of Wisdom 10 Mana, each point of Endurance 10 Stamina. Jake's Health and Stamina follow it exactly from level 0 (1.2.20) until Book 14. The 10-per-point rate is standard for the enlightened races, not universal; many beasts have racial skills that raise it (8.15.29).
- **Per-point changes:** a skill can replace the rate. Jake's [Anomalous Arcane Soul] (14.65.23) makes Wisdom, Vitality and Endurance give 12.5 each (its earlier Heretic-Chosen form, 8.15, did this for Wisdom only).
- **Percentage changes:** an item or skill can raise a maximum by a percentage, multiplied on top. Jake's mask gives +25% maximum mana (2.40.80), so his Mana is Wisdom × 12.5 × 1.25 = × 15.625.
- **Rounding:** status screens round down.
- **Inputs:** the attribute values in each profile. The profiles leave out equipment attributes, so equipment that adds Vitality, Wisdom or Endurance would raise the pools further.
- **Not covered:** regeneration rates, because canon gives no formula (the owner-approved house system for regeneration and costs is in `00_RESOURCE_SYSTEM_HOUSE_RULE.md`, with each character's values on their profile), and Phill, whose pools use his own rates in `../../02_Phill_Stat_Sheet.md`.

Every pool is calculated from that profile's attributes, so pools for invented attributes are invented too. Recalculate them whenever the attributes change. Blue and Morenaga are Unique Lifeforms with no established pool skill, so they use the standard rate as an assumption [I]. The gods and entities profile has no attributes and no pools.
