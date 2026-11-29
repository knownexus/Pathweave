**BRANCH GUARD:** ASCENDANT persistent canon only.

# Resource use and regeneration — house system

**Status: approved by Phill on 16 Nov 2026 as the ASCENDANT house system; in use.** It is a reference layer: higher-authority canon and later owner rulings win on conflict. Primal Hunter canon gives no formula for regeneration or costs; Jake wishes the System would send "a spreadsheet of how exactly stats worked" (1.42.51). This system keeps every canon fact found in `reference/Primal_Hunter_Canon/` and fills the gaps with invented numbers fitted to canon data points. **[C]** = stated in canon (paragraph cited); **[I]** = invented here. Section 8 lists the canon data used.

Each character's own values are on their System Profile; Phill's are in `../../02_Phill_Stat_Sheet.md` §1.2.

## 1. The three pools

- **Maximums** follow the pool method in `00_SYSTEM_PROFILES_INDEX.md`: 10 per point of Vitality, Wisdom and Endurance unless a skill or item changes it [C].
- **Health** is vital energy. It heals wounds, so serious injuries use up Health before the pool refills [C 2.12.57].
- **Mana** regenerates all the time [C 1.68.50]. How much a spell does depends on how much Mana is put into it [C 3.3.61, 3.53.49].
- **Stamina** is the body's fuel. It circulates constantly, and a stronger body burns more of it [C 2.28.28–30]. It is restored mainly by meditating or sleeping [C 1.68.50].
- The three energies can stand in for each other through skills (self-healing turns Mana or Stamina into Health), but the conversion is slow and unused converted energy disperses [C 4.2.36–38].

## 2. Units for costs [I]

Costs are written in units so one table works for every grade.

- **1 Mana unit (MU) = Wisdom ÷ 10.** This is 1% of an unmodified Mana pool.
- **1 Exertion unit (EU) = (Strength + Agility) ÷ 20.** This follows the canon rule that Stamina use rises with physical stats [C 2.28.29]. For a balanced build it is about 1% of the Stamina pool; a character with high Strength and Agility but low Endurance tires faster.
- **Health costs** are a percentage of maximum Health.

A character whose pool is larger than the unmodified one (Jake's 12.5 per point and +25% Mana, Phill's rates) gets more uses from the same costs, which is what those bonuses mean in canon [C 14.42.38].

## 3. Regeneration

### Mana
**Mana per hour = Willpower × state × mana density × (1 + bonuses)** [I, on C: Willpower drives Mana regeneration, 1.33.12, 7.44.6]

| State | Multiplier |
|---|---:|
| Any waking state, including combat | ×1 |
| Sleeping, or meditating with Meditate (Common or Uncommon) | ×3 |
| Meditation skill of Rare or Epic rarity | ×3.5 |
| Meditation skill of Ancient or Legendary rarity | ×4 |
| Meditation skill of Mythical rarity or higher | ×5 |

With Willpower equal to Wisdom, an empty pool refills in about 10 hours awake or 3.3 hours meditating.

### Stamina
**Stamina per hour = Endurance × state × (1 + bonuses)** [I]

| State | Multiplier |
|---|---:|
| Combat or hard exertion | ×0 (costs only) |
| Light activity (walking, talking, crafting) | ×0 (upkeep and recovery cancel out) |
| Resting awake, not meditating | ×1 |
| Sleeping or meditating | same multipliers as Mana (×3 to ×5) |

Below E-grade, simply living costs about 5 EU per waking hour, so a G-grade pool lasts roughly a day [C 2.28.30, 11.4.88]. From E-grade up this is negligible; a C-grade can go "months or years" on existence alone [C 11.4.88].

### Health
**Health per hour = 0.5 × Vitality^0.75 × Toughness factor × Health band × (1 + bonuses)** [I]

- **Toughness factor** = 1.5 ÷ (1 + Toughness ÷ Vitality). A tougher body heals more slowly [C 1.42.50].
- **Health band:** ×1.0 above 50% Health; ×0.75 from 25% to 50%; ×0.4 below 25%. Regeneration slows at low Health [C 2.68.3].
- The 0.75 power means more Vitality gives more Health per hour but a smaller share of the pool [C 1.42.49].
- Meditation and sleep do not speed up Health; meditation skills name only Stamina and Mana [C 2.31.41, 6.29.48]. Natural Health regeneration is "far slower than the other two" and takes days [C 1.68.51].

### Modifiers
- **Mana density (Mana only):** mana-poor ×0.5; normal ×1; high density ×2; extreme ×4 [I, on C 3.23.50, 7.27.27].
- **Grievous state** (below 25% Health, serious internal injury or poisoning, or the weakness after a boosting skill): Mana and Stamina recovery halved [I, on C 2.12.57, 13.67].
- **Bonus wording:** minor or slight +10%; notable +25%; significant or large +50%; substantial or immense +100%. Bonuses add together [I].
- **Known bonuses:** Jake's mask +50% Mana [C wording 2.40.80]; Jake's Blood of the Malefic One +25% Health [C 8.42.52]; own Pylon inside its domain +50% Mana [C wording 2.58.3]; regeneration food usually +10% for 24 hours [C 3.63.55, 4.47.66].

## 4. Costs

### One-off actions
| Tier | Cost | Canon examples |
|---|---:|---|
| Trivial | under 0.5 units | a short Shadow Vault; splitting an arrow in two; an ordinary mana bolt |
| Minor | 0.5 to 2 | a longer vault; splitting into four or five arrows |
| Standard | 2 to 6 | a full-distance vault; a basic special arrow (Stamina part) |
| Major | 8 to 25 | an overloaded Arcane Bolt (8 MU); charging an orb (18 MU); covering the torso in scales (21 MU); a summoned special arrow (9–23 MU plus 22 EU) |
| Signature | 25 to 40 | Jake's most expensive E-grade arrow (33 EU plus 19 MU); manifesting the Viper's eye (40 MU) |
| All-in | 60% to 95% of the pool | a pool-emptying stomp (two-thirds of Mana); a craft at the limit of the crafter's pool |

The owner of a skill chooses how much to put in; more units in means a stronger effect [C 3.53.49, 10.78.40]. Splitting or repeating an effect roughly doubles the cost each step (5, 10, 20, 35 Stamina for two to five arrows) [C 1.62.61].

### Sustained actions
| Activity | Cost |
|---|---:|
| Fighting without skills | 5 EU per hour [I, on C 2.28.30: at least 3.4] |
| Limit Break at +10% stats | all Stamina costs ×2 [C 2.33.26] |
| Limit Break at +20% stats | all Stamina costs ×4, then weakness [C 2.33.26] |
| Uncontrolled overdrive of Stamina circulation | about 1 EU per minute, plus Health damage [C 2.28.58–59] |
| Holding a combat domain or aura | 1 to 2 MU per minute [I, on C 15.59.34] |
| Health-fuelled boosts (Arcane Awakening) | Health every second, rising the longer it runs, then weakness [C 5.66.14, 15.62.3] |
| Equipment upkeep | none in canon; a story item may have its own battery (section 10) or, if it draws on the wearer, its upkeep is subtracted from regeneration [I] |

## 5. Potions and other recovery [C unless marked]

- **One potion per hour**, whatever it restores; health, mana and stamina potions share the cooldown, so fighters alternate (1.11.26, 16.55.41). Pills count as potions (7.1.28). Flasks: one per day (7.1.22).
- **Rarity by amount restored:** Inferior from 25; Common from 2,500; Uncommon from 100,000 (2.61.18–20, 9.30.7, 11.1.56).
- **Typical size:** a good potion of the drinker's own grade restores about 30% of the pool (25% to 40% across Jake's own potions: 2.61.37, 6.10.8, 9.30.7, 9.30.11). Weak 15%, exceptional 40% [I].
- **Overflow is lost:** a potion drunk at full disperses (4.2.38).
- **Restoration potions** restore an amount at once, then up to the same amount again over the next 60 minutes, faster when badly hurt (14.22.47–51).
- **Typical full recovery:** meditate and take a potion each hour. Canon: a little over 3 hours at E-grade after a hard fight (2.35.74); a few hours at D-grade (6.33.62); one to two hours at C-grade with a strong meditation skill (14.38.18, 15.50.11).

## 6. Limits on the pools

- **Maximum-pool percentages cap at +25%** from items and flasks; a second source does nothing (7.1.23) [C]. Per-point changes such as [Anomalous Arcane Soul] are separate.
- **Running low** [I, on C 4.7.22, 2.28.55–57, 5.45.3]: below 20% in a pool the character is strained; below 10% Stamina they can barely move; with Mana near zero they cannot use magic; at 0 Health they die unless something says otherwise.
- **Soul damage shrinks maximum pools.** Jake's maximum Mana was more than halved and Health and Stamina cut by about 20% (13.65.54). It recovers on its own only slowly, about 0.5% over the first several days, then faster (13.67.15) [C].
- **Never fully recovering for months** risks minor soul damage from overexertion (11.22.17) [C].
- **Sleep** is the best way to restore mental energy; the need for it falls with level and a C-grade does not need it (1.29.67, 11.4.89) [C]. Mental energy is not given numbers here.

## 7. Worked values (current profiles)

Each character's own sheet has these figures in one table. Phill uses his native stats, as his pools do. Values from invented attributes are invented too.

- **Meditation skill assumed:** Jake Sacred (×5), Mira Legendary (×4), everyone else Meditate (×3).
- **Jake** includes his mask (+50% Mana) and Blood of the Malefic One (+25% Health).
- **Mana and Stamina** times are from empty while meditating in normal mana density.
- **Health** time is from 0 to full across the slower bands.
- **Per second and per minute:** divide an hourly figure by 3,600 or by 60. Each character's sheet lists all three.

**Pool sizes and cost units**

| Character | Max Health | Max Mana | Max Stamina | 1 Mana unit | 1 Exertion unit |
|---|---:|---:|---:|---:|---:|
| Phill | 3,504,470 | 4,380,588 | 4,030,118 | 35,045 | 36,552 |
| Jake Thayne | 454,762 | 748,984 | 425,812 | 4,794 | 5,396 |
| Caleb Thayne | 269,000 | 512,000 | 243,000 | 5,120 | 2,820 |
| Miranda Wells | 274,000 | 526,000 | 219,000 | 5,260 | 1,720 |
| Morenaga | 281,000 | 418,000 | 267,000 | 4,180 | 2,680 |
| Billy | 316,000 | 389,000 | 298,000 | 3,890 | 4,265 |
| Arnold | 247,000 | 384,000 | 261,000 | 3,840 | 2,235 |
| Mira | 262,000 | 368,000 | 284,000 | 3,680 | 3,735 |
| Art | 234,000 | 339,000 | 263,000 | 3,390 | 3,695 |
| Blue | 208,000 | 246,000 | 221,000 | 2,460 | 2,565 |

**Mana and Stamina recovery per hour**

| Character | Meditation | Mana awake | Mana meditating | Mana empty to full | Stamina meditating | Stamina empty to full |
|---|---:|---:|---:|---:|---:|---:|
| Phill | ×3 | 359,139 | 1,077,417 | 4.1 h | 1,051,335 | 3.8 h |
| Jake Thayne | ×5 | 65,836 | 329,182 | 2.3 h | 170,325 | 2.5 h |
| Caleb Thayne | ×3 | 58,400 | 175,200 | 2.9 h | 72,900 | 3.3 h |
| Miranda Wells | ×3 | 46,200 | 138,600 | 3.8 h | 65,700 | 3.3 h |
| Morenaga | ×3 | 42,300 | 126,900 | 3.3 h | 80,100 | 3.3 h |
| Billy | ×3 | 39,800 | 119,400 | 3.3 h | 89,400 | 3.3 h |
| Arnold | ×3 | 36,800 | 110,400 | 3.5 h | 78,300 | 3.3 h |
| Mira | ×4 | 30,200 | 120,800 | 3.0 h | 113,600 | 2.5 h |
| Art | ×3 | 27,900 | 83,700 | 4.1 h | 78,900 | 3.3 h |
| Blue | ×3 | 28,900 | 86,700 | 2.8 h | 66,300 | 3.3 h |

**Health recovery**

| Character | Per hour above 50% | 25% to 50% | Below 25% | 0 to full |
|---|---:|---:|---:|---:|
| Phill | 1,548 | 1,161 | 619 | 23 days |
| Jake Thayne | 1,278 | 958 | 511 | 20 days |
| Caleb Thayne | 865 | 649 | 346 | 19 days |
| Miranda Wells | 918 | 688 | 367 | 18 days |
| Morenaga | 873 | 655 | 349 | 20 days |
| Billy | 952 | 714 | 381 | 20 days |
| Arnold | 702 | 526 | 281 | 21 days |
| Mira | 884 | 663 | 353 | 18 days |
| Art | 800 | 600 | 320 | 18 days |
| Blue | 711 | 533 | 284 | 18 days |

Example: Mira looses a Major arrow at 15 MU and 20 EU. That costs 55,200 Mana (15% of her pool) and 74,700 Stamina (26%). Awake, the Mana returns in under 2 hours; the Stamina needs about 40 minutes of meditation or a stamina potion.

## 8. Canon data points used

| Where | Canon fact | This system |
|---|---|---|
| 1.29.68 | G/F-grade: a couple of hours of sleep "more or less fully" restores Mana and Stamina | 3.3 h from empty |
| 1.42.42–48 | E-grade 31 (Willpower 180, Endurance 104, Vitality 310): a few hours of meditation restore 432 Mana and 346 Stamina; 114 Health returns passively | 540 Mana/h, 312 Stamina/h, 37 Health/h |
| 2.12.54–58 | E-grade 50, near death and poisoned: Mana "healthy" after half a day of meditation and potions | grievous state: about 10 h for the missing 4,346 |
| 2.30.4 | E-grade 58: after sleeping, Health has regained "a few hundred points" | about 300 in 8 h |
| 2.35.74 | E-grade 63: "a bit over three hours" of meditation and hourly potions to fill everything | 3,400 Mana and 4,400 Stamina in 3.2 h |
| 2.68.3 | E-grade 73–76: natural refill of 10,000+ Health takes "more than a week" | 7.7 days |
| 6.33.62, 14.38.18, 15.50.11 | D- and C-grade: a few hours, or one to two with a strong meditation skill | 2.3 to 4.1 h in section 7 |
| 2.28.30 | Level 1: 80 Stamina lasts a day awake. E-grade 58: 80 Stamina is at most half an hour of fighting without skills | 5 EU/h is 234 Stamina/h at those stats |
| 11.4.88 | G-grade 0: a day of ordinary activity takes Stamina from 160 to 32 | about 5 EU per waking hour |
| 2.28.57–59 | E-grade 58: overdriven circulation burns 3,000+ Stamina in a bit over an hour and halves Health | 64 EU/h |
| 1.45.16–18 | Shadow Vault costs 5, 30 or up to 78 Stamina | 0.4, 2.2, 5.8 EU |
| 1.62.61 | Splitting Arrow: 5, 10, 20, 35 Stamina | 0.2 to 1.7 EU |
| 3.20.43, 3.20.51, 3.21.13 | Summoned arrows: 2,000 Stamina + 1,000 Mana; 500 + 2,500; nearly 3,000 + 2,000 | 6 to 33 EU, 9 to 23 MU |
| 3.53.49 | Overloaded Arcane Bolt: 1,000+ Mana, about ten times his strongest before | 8 MU against 0.8 MU |
| 2.2.76 | Scales over the upper body: 1,000+ Mana | 21 MU |
| 4.27.42, 4.51.28 | Charging an orb: 3,800 Mana. Manifesting the eye: nearly 10,000 Mana at once | 18 MU, 40 MU |
| 10.78.40 | C-grade arrow: over 10% of Mana and just over 20% of Stamina | Major to Signature |
| 5.45.3, 11.16.54 | One effect draining 95% of Mana; a stomp using two-thirds of Mana | All-in |

## 9. Tuning

- **Mana and Stamina speed:** change the ×3 meditation multiplier. ×2 gives about 5 hours to full; ×4 gives 2.5.
- **Health speed:** the 0.75 power and 0.5 coefficient are fitted together. A power of 0.85 with a coefficient of 0.25 keeps the E-grade results and makes C-grade natural healing about 40% faster.
- **Fight length:** 5 EU per hour lets a balanced build fight without skills for most of a day; skills, Limit Break and wounds are what end fights sooner. Raise it for shorter fights.
- **Still needing a ruling:** which meditation skill each character has (only Jake's and Mira's are listed; everyone else is assumed to have Meditate); how Phill's own skills change his values; whether any story equipment has upkeep.

## 10. Equipment batteries (owner rulings, 16 Nov 2026) [I]

Some story equipment has its own Mana battery instead of drawing on the wearer.

- **Passive recharge while in use** = the battery's off rate ÷ 3 (awake versus meditating).
- **Recharge while off** = capacity ÷ the stated off time.
- **Draw at full power** = capacity ÷ the stated on time, plus the passive recharge, so the battery lasts exactly that long.
- **Runtime at a share of full power** = capacity ÷ (draw − passive recharge). Below (passive recharge ÷ full draw) the battery never runs down.

| Item | Battery | Full-power draw | On / off time | Where recorded |
|---|---:|---:|---|---|
| Aegis of the Unseen Horizon (Jake) | 1,000,000 | 185.2 a second | 2 h / 2 h | `Jake_Thayne_System_Profile.md` |
| Odyssey Suit (Phill) | 1,000,000 | 56.3 a second fully phased, 10 of it from Phill | indefinite while Phill supplies 10 a second | `02_Phill_Stat_Sheet.md` §1.2 |

Full tables: `../../reference/phill/Phill_Crafting_Projects.md` → "Aegis and Odyssey Suit — power and battery".
