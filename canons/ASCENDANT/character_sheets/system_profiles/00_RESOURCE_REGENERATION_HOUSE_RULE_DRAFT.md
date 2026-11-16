**BRANCH GUARD:** ASCENDANT persistent canon only.

# Resource regeneration — house rule (DRAFT)

**Status: DRAFT, invented [I]. Not canon and not in use until Phill approves it.** Primal Hunter canon gives no regeneration formula; Jake wishes the System would send "a spreadsheet of how exactly stats worked" (1.42.51). This rule supplies the numbers while respecting everything canon does say. Citations are to `reference/Primal_Hunter_Canon/` paragraph numbers.

## What canon fixes [C]

- **Health:** Vitality raises Health and Health regeneration, but not one to one. Someone with 100 Vitality and 1,000 Health takes longer to recover from 1% than someone with 10 Vitality (1.42.49). Toughness makes healing slower (1.42.50). Regeneration slows as Health gets lower (2.68.3).
- **Mana:** Willpower is the stat that raises Mana regeneration (1.33.12, 1.67.34, 2.70.53, 7.44.6). Wisdom raises maximum Mana, not regeneration. Higher ambient mana density makes regeneration faster (3.23.50, 7.27.27).
- **Stamina:** Endurance sets the pool. Meditation restores Stamina and Mana (1.42.45, 1.42.48). Breathing ambient mana helps both slightly (3.30.27).
- **Modifiers** come from items, food, Pylons, potions and skills, mostly described in words ("large amount", "significantly") rather than numbers.

## Formulas [I]

**Health per hour** = 0.5 × Vitality^0.75 × Toughness factor × Health band × activity × (1 + bonuses)

- **Toughness factor** = 1.5 ÷ (1 + Toughness ÷ Vitality). It is 1.0 when Toughness is half of Vitality and falls as Toughness rises.
- **Health band:** ×1.0 above 50% Health; ×0.75 from 25% to 50%; ×0.4 below 25%.
- The 0.75 power makes regeneration grow more slowly than the pool, so the canon rule holds: more Vitality means more Health per hour but a smaller share of the pool.

**Mana per hour** = Willpower × activity × mana density × (1 + bonuses)

**Stamina per hour** = 1.5 × Endurance × activity × (1 + bonuses)

Divide by 60 for per-minute values. Regeneration never takes a pool above its maximum.

### Activity

| Activity | Health | Mana | Stamina |
|---|---:|---:|---:|
| Meditating | ×1.0 | ×1.0 | ×1.0 |
| Resting or sleeping | ×1.0 | ×0.5 | ×1.0 |
| Light activity (walking, talking, travel) | ×1.0 | ×0.5 | ×0.5 |
| Combat or hard exertion | ×0.5 | ×0.25 | ×0.1 |

Stamina barely recovers in combat, which keeps it the limiter Jake describes (2.32.57).

### Mana density (Mana only)

| Environment | Multiplier |
|---|---:|
| Mana-poor or hostile | ×0.5 |
| Normal | ×1.0 |
| High density (dense dungeon, mana-rich zone) | ×2 |
| Extreme (a monster's or god's prime territory) | ×4 |

### Turning canon wording into numbers

| Wording on an item, skill or food | Bonus |
|---|---:|
| minor, slight, small | +10% |
| notable, noticeable | +25% |
| significant, large, by a large amount | +50% |
| substantial, immense, vastly | +100% |

Bonuses add to each other (as canon stat percentages do, 1.33.41), then multiply the formula. Temporary bonuses, such as food for 24 hours or a potion for 60 minutes, apply only while they last.

## Known modifiers

| Holder | Source | Effect |
|---|---|---|
| Jake | Mask (Fallen King line; now Golden Forest King): "increasing mana recovery rate by a large amount" (2.40.80, 16.13.38) | +50% Mana |
| Jake | Blood of the Malefic One: natural regeneration raised "based on total health pool", by about 25% (8.42.34, 8.42.52) | +25% Health |
| Anyone | Own Pylon of Civilization inside its domain: "significantly increased" (2.58.3) | +50% Mana |
| Anyone | Regeneration food (3.63.55, 4.47.66) | usually +10% for 24 h |

**Not yet applied (needs a ruling):** meditation skills such as Jake's [Sage's Meditation of Enlightenment] (Sacred) and Mira's Grove-Heart Meditation, and any of Phill's own skills. A suggested default for a meditation skill is +25% to +100% to Mana and Stamina while meditating, scaled by rarity.

## Equipment that draws on its wearer [I]

No canon item in the reference corpus has a stated passive drain on its wearer's Mana. If a story item does, subtract its upkeep per hour from the regeneration above. None is defined yet.

## Calibration against canon

| Canon moment | Canon result | This rule |
|---|---|---|
| Jake, E-grade level 31 (Vitality 310, Toughness 157, Willpower 180, Endurance 104): a few hours of meditation (1.42.42–48) | Mana (432 missing) and Stamina (346 missing) fully restored; Health "managed to regenerate" (114 missing) | Over 3 hours: Mana 540, Stamina 468, Health about 110 |
| Jake, E-grade levels 73–76 (Vitality about 1,040, Toughness about 670, about 10,500 Health) (2.68.3) | Full natural Health refill takes "more than a week" | About 83 Health per hour; full refill about 7.7 days |

## Worked values (current profiles)

Health is per hour above 50% Health, with time from 0 to full including the slower bands. Mana is per hour while meditating in normal density. Stamina is per hour at rest. Phill uses his native stats, as his pools do; Jake includes his mask and blood. Like the pools, values based on invented attributes are invented too.

| Character | Health/h | Health 0→full | Mana/h | Mana 0→full | Stamina/h | Stamina 0→full |
|---|---:|---:|---:|---:|---:|---:|
| Phill | 1,548 | 23.2 days | 77,070 | 10.6 h | 95,493 | 7.7 h |
| Jake Thayne | 1,278 | 19.7 days | 61,260 | 11.4 h | 46,521 | 8.3 h |
| Caleb Thayne | 865 | 18.9 days | 58,400 | 8.8 h | 36,450 | 6.7 h |
| Miranda Wells | 918 | 18.1 days | 46,200 | 11.4 h | 32,850 | 6.7 h |
| Morenaga | 873 | 19.6 days | 42,300 | 9.9 h | 40,050 | 6.7 h |
| Billy | 952 | 20.2 days | 39,800 | 9.8 h | 44,700 | 6.7 h |
| Arnold | 702 | 21.4 days | 36,800 | 10.4 h | 39,150 | 6.7 h |
| Mira | 884 | 18.0 days | 30,200 | 12.2 h | 42,600 | 6.7 h |
| Art | 800 | 17.8 days | 27,900 | 12.2 h | 39,450 | 6.7 h |
| Blue | 711 | 17.8 days | 28,900 | 8.5 h | 33,150 | 6.7 h |

Example: Mira at half Health regains the rest naturally in about 6 days. That is why healing potions, healers and skills matter, as in canon (2.68.2).

## Tuning

- **Health speed:** the 0.75 power is the main control. The 0.5 coefficient is fitted to the calibration points, so change both together. For example, 0.85 with a coefficient of 0.25 keeps the E-grade results and makes C-grade natural healing about 40% faster; a lower power makes it slower.
- **Mana and Stamina speed:** the Willpower ×1 and Endurance ×1.5 rates give about 7 to 12 hours from empty to full at C-grade for every character. Change those two numbers to make all characters faster or slower.
