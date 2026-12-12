**BRANCH GUARD:** ASCENDANT persistent canon only. Never use this file to update ROOT.

# Personal Transaction Ledger — Phill

**Authority:** Owner-established opening snapshot in 00. Append-only after opening; this is not Vex Inc's ledger. All balances and amounts are exact whole Credits in their original denomination. Material valuation is noncash. Use separate linked entries for two-currency exchange, fees, inventory movements and transfers, with one unique event ID/source.

## Opening postings

| ID | Effective reference | Body / owner | Account | Type | Delta / amount | Balance after | Status |
|---|---|---|---|---|---:|---:|---|
| OPEN-001 | Owner opening declaration, 28 Nov 2026 | Phill | PT-MC | Opening balance | +750,000,000,000 MC | 750,000,000,000 MC | POSTED |
| OPEN-002 | Same | Phill | PT-UC93 | Opening balance | +90,000,000,000 UC93 | 90,000,000,000 UC93 | POSTED |
| OPEN-003 | Same | Phill | PT-MAT | Opening provisional appraisal | +918,000,000,000 MC appraisal | 918,000,000,000 MC appraisal | POSTED NONCASH |

No historical income is implied by these postings. They replace the previous absence of a quantified balance. The owner-selected opening declaration is the accounting boundary, not an in-world calendar date or advancement of the active scene.

## Subsequent postings

Post-opening cash postings PAY-001 to PAY-003 (29 Nov, Valhal) are the first recorded since the opening. VAL-001 documents an owner-approved noncash revision of the existing material appraisal, not new income or a new stock acquisition.

| ID | Scene / source locator | Acting body | Account / denomination | Category | Signed delta | Balance after | Counterparty / linked ID | Status |
|---|---|---|---|---|---:|---:|---|---|
| VAL-001 | Owner OOC approval, 29 Nov 2026 | Phill, single owner | PT-MAT / MC appraisal | Noncash material inventory reappraisal | +274,502,000,000,000 MC appraisal | 275,420,000,000,000 MC appraisal | 02_MATERIAL_RESERVES.md / 06_PERSONAL_MATERIAL_CATALOG.md | POSTED NONCASH |
| PAY-001 | `TX-ASC-20261129-002` 0035 (Freya and Hakon's shop) | Phill – Umbra | PT-UC93 / UC93 | Personal material purchase | −5,000,000,000 UC93 | 85,000,000,000 UC93 | Freya; invoice 490bn MC (400bn textile collection + 90bn Dreamwalker Fleece) at 98 MC per UC93; MAT-001 | POSTED |
| MAT-001 | `TX-ASC-20261129-001`–`-002` | Phill – Umbra | PT-MAT / MC appraisal | Material purchase (inventory addition) | +501,000,000,000 MC appraisal | 275,921,000,000,000 MC appraisal | Freya's nine lots at her quoted values (411bn for the textile collection, of which 11bn was discounted at sale, plus 90bn fleece); MAT-B-013, MAT-A-013 to -015, MAT-S-010 to -014 | POSTED NONCASH |
| PAY-002 | `TX-ASC-20261129-006` 0005 | Phill – Umbra | PT-UC93 / UC93 | Equipment, clothing and family gifts | −24,900,000 UC93 | 84,975,100,000 UC93 | Freya; invoice 2,447,000,000 MC (professional loom 2.4bn; Phill's waistcoat 12m; Novi's jacket 8m; Art's two dresses and accessories 18m; Mira's outfit 9m), rounded down by the seller from 24,969,388 UC93 | POSTED |
| PAY-003 | `TX-ASC-20261129-007` 0025 (Halvard's shop) | Phill – Umbra | PT-UC93 / UC93 | Personal material purchase | −15,300,000,000 UC93 | 69,675,100,000 UC93 | Halvard; 1.5tn MC (2.004tn quoted less 25%) at 98 MC per UC93, rounded down by the seller from 15,306,122,449 UC93; MAT-002 | POSTED |
| MAT-002 | `TX-ASC-20261129-007` | Phill – Umbra | PT-MAT / MC appraisal | Material purchase (inventory addition) | +2,004,000,000,000 MC appraisal | 277,925,000,000,000 MC appraisal | Halvard's four S-grade lots at his quoted values (18 m², 12 m², 6 kg, 8 m²); MAT-S-015 to -018 | POSTED NONCASH |
| EXC-001 | `TX-ASC-20261129-010` 0015–0019 | Phill – Umbra | PT-MAT / MC appraisal | Material exchange (no cash) | −16,345,000,000 MC appraisal | 277,908,655,000,000 MC appraisal | Nine lots out at reference 336.345bn MC; 4 m² Hide of the Unexpressed Nature in at 320bn MC (80bn MC/m²); agreed at 320bn each way, so no balance owed; a spatially expanded box was also given to Halvard; MAT-S-019 | POSTED NONCASH |
| PEND-002 | `TX-ASC-20261201-026` 0022–0031 | Phill's avatar as Make | PT-MC / MC | Cover shopping budget (not posted) | 0 (not posted) | 514,000,000,000 MC | Cooperative, second-hand and household merchants; 19,580 MC spent of a 30,000 MC cover budget (10,420 left); the funding account is not stated, so nothing is deducted | PENDING |
| PEND-001 | `TX-ASC-20261129-007` 0035–0036 | Phill – Umbra | PT-MC / MC | Commission deposit (armour) | 0 (not paid) | 750,000,000,000 MC | Halvard; initial deposit 8bn MC; remaining craftsmanship 24–40bn MC; no payment shown | PENDING |
| PAY-004 | `TX-ASC-20261130-001` 0029–0030 (Halvard's shop) | Phill – Umbra | PT-MC / MC | Equipment purchase | −185,000,000,000 MC | 565,000,000,000 MC | Halvard; [Raiment of the Sovereign Thread] (A-grade, Sacred) at his stated price; ASSET-RAIMENT | POSTED |
| PAY-005 | `TX-ASC-20261130-004` 0005–0006 (Edric's workshop) | Phill – Umbra | PT-MC / MC | Gift / support capital (no equity) | −1,000,000,000 MC | 564,000,000,000 MC | Edric; 800m six-month stabilisation plus 200m working capital; sales and credit remain Edric's; private (Kael does not know) | POSTED |
| PAY-006 | `TX-ASC-20261130-008` 0015–0016 (the cooperative hall) | Phill – Umbra | PT-MC / MC | Donation (no equity) | −50,000,000,000 MC | 514,000,000,000 MC | Valhal cooperative via Gudrun; outright donation, no repayment or obligations; Gudrun to manage as the cooperative wishes | POSTED |
| BILL-001 | `TX-ASC-20261130-024` 0012–0014 | Phill – Bill | Bill's own funds (not established) | Instrument commission deposit | −20,500 MC | not established | Einar; 19,000 MC group deposit (20% of 95,000 MC for rebec, dulcimer, lute, flute) plus 1,500 MC for extra enchantments; the group repays Bill their shares later | POSTED |
| BILL-002 | `TX-ASC-20261130-027` 0024 | Phill – Bill | Bill's own funds (not established) | Personal purchase | −6,800 MC | not established | Music shop; bodhrán, case and two tippers | POSTED |
| BILL-003 | `TX-ASC-20261130-027` 0038 | Phill – Bill | Bill's own funds (not established) | Personal purchase and rental | −32,250 MC | not established | Music shop; advanced music folio 6,500, sheet music share 150, three-day rental of the four instruments 600, refundable group deposit 25,000 | POSTED |
| BILL-004 | `TX-ASC-20261130-028` 0016 | Phill – Bill | Bill's own funds (not established) | Sale | +100,000 MC | not established | Music shop; D-grade Spatial Storage Pouch, 25 m³ (burgundy) | POSTED |
| BILL-005 | `TX-ASC-20261130-040` 0015–0023 | Phill – Bill | Team Anxiety shared fund (not established) | Cake budget | 0 (agreed 10,001 MC; no payment shown) | not established | Erik as treasurer agrees a cake budget of 10,001 for four people; chocolate fudge cake chosen by vote; payment not shown | UNRESOLVED |
| AUD-001 | `TX-ASC-20261202-014` 0008 | Phill – Umbra | PT-MC / MC | Compensation (Independent System Auditor) | +250,000,000,000 MC | 764,000,000,000 MC | ISA-000001 (causal provenance: Eternal Hunger); "Multiversal Credits" credited by the System | POSTED |
| AUD-002 | `TX-ASC-20261202-015` 0014 | Phill – Umbra | PT-MC / MC | Compensation (Independent System Auditor) | +1,250,000,000,000 MC | 2,014,000,000,000 MC | ISA-000002 (technical skill descriptions) | POSTED |
| AUD-003 | `TX-ASC-20261202-017` 0002 | Phill – Umbra | PT-MC / MC | Compensation (Independent System Auditor) | +3,750,000,000,000 MC | 5,764,000,000,000 MC | ISA-000004 (identity and Record continuity) | POSTED |
| AUD-004 | `TX-ASC-20261202-018` 0010 | Phill – Umbra | PT-MC / MC | Compensation (Independent System Auditor) | +1,500,000,000,000 MC | 7,264,000,000,000 MC | ISA-000003 (informed progression choices); gross audit earnings 6.75tn MC | POSTED |
| AUD-005 | `TX-ASC-20261203-022` 0006 | Phill – Umbra | PT-MC / MC | Compensation (Independent System Auditor) | +250,000,000,000,000,000 MC | 250,007,263,999,987,519 MC (running, before LIC/SVC) | ISA-000005; accepted; cumulative audit remuneration 250.00675 quadrillion MC (includes AUD-001..004) | POSTED
| LIC-001 | `TX-ASC-20261203-026` 0008; summary `-038` 0004 | Phill – Umbra | PT-MC / MC | Licence income | +289,000,000,000,000,000,000 MC | — | Continuity Nexus agreement (19 + 240 + 15 + 15 Qn); shown as fully received in the `-038` summary | POSTED
| LIC-002 | `TX-ASC-20261203-034` 0002; summary `-038` 0004 | Phill – Umbra | PT-MC / MC | Licence income | +2,540,000,000,000,000,000,000 MC | — | Genesis Foundry: 140 Qn commission plus 2,400 Qn reproduction licence; 300 Qn activation outstanding | POSTED
| LIC-003 | `TX-ASC-20261203-038` 0002 | Phill – Umbra | PT-MC / MC | Licence income | +7,080,000,000,000,000,000,000 MC | — | Genesis-Continuity: 280 Qn commission plus 6,800 Qn licence; 680 Qn activation outstanding | POSTED
| SVC-001 | `TX-ASC-20261203-038` 0004 | Phill – Umbra | PT-MC / MC | Service income | +5,475,000,000,000 MC | — | Restoration validation services (0.000005475 Qn) | POSTED
| GH-001 | `TX-ASC-20261203-040` 0010 | Phill – Umbra | PT-MC to GH-MC | Founding equity contribution to Genesis Holdings | −1,000,000,000,000,000,000,000 MC | 8,909,250,012,738,999,987,519 MC | Company account in `11_GENESIS_HOLDINGS.md` | POSTED
| AUD-006 | `TX-ASC-20261203-058` | Phill – Umbra | PT-MC / MC | Audit remuneration | +80,000,000,000,000,000 MC | 8,909,330,012,738,999,987,519 MC | ISA-000006 Historical Consent Reconciliation; cumulative audit remuneration 330.00675 quadrillion MC | POSTED
| SVC-002 | `TX-ASC-20261203-057` | Phill – Umbra | PT-MC / MC | Commissioned research and service settlement | +13,560,000,000,000 MC | 8,909,330,026,298,999,987,519 MC | GC-V001 remuneration reconciliation; excludes licensing charges and participant compensation | POSTED
| PAY-007 | `TX-ASC-20261202-014` 0013 | Phill – Umbra | PT-MC / MC | Gift | −1 MC | 7,263,999,999,999 MC | One credit sent to Jake | POSTED |

| PAY-008 | `CAP-ASC-20261202-000181` 0045–0046 (Order tavern) | Phill – Umbra, as Make | PT-MC / MC | Group meal/drinks and gratuity | −12,480 MC | 7,263,999,987,519 MC | Tavern; 6,240 MC bill plus 100% tip (6,240 MC) | POSTED |
| LIC-004 | `TX-ASC-20261203-077` 0014 (`-077` 0013–0014) | Phill – Umbra | PT-MC / MC | Licence income | +400,000,000,000,000,000,000 MC | 9,309,330,026,298,999,987,519 MC | System licence for Genesis Crucible III and Genesis Artificer I (integration commission, 180 + 220 Qn) | POSTED |
| LIC-005 | `TX-ASC-20261203-078` 0006 (`-078` 0005–0006) | Phill – Umbra | PT-MC / MC | Licence income | +8,550,000,000,000,000,000,000 MC | 17,859,330,026,298,999,987,519 MC | Activation payments on validation of 12,288 instances (7.6 sx reproduction rights + 475 Qn first-year licences + 475 Qn priority partnership) | POSTED |
| PAY-009 | `TX-ASC-20261203-078` 0020 | Phill – Umbra | PT-MC / MC | Gift | −1 MC | 17,859,330,026,298,999,987,518 MC | A second single credit sent to Jake (a running joke, after PAY-007) | POSTED |
| PAY-010 | `TX-ASC-20261204-003` 0003 | Phill – Umbra | PT-MC / MC | Gift | −1,000,000 MC | 17,859,330,026,297,999,987,518 MC | "A million credits" sent to Elian (the independent System entity) for a café, a drink and a view; Elian: "rather excessive for a beverage" (assumed MC; played in `/noncanon`, promoted by the owner) | POSTED |

| PAY-011 | `TX-ASC-20261206-002` 0291–0292 | Phill (visiting the independent multiverse) | PT-MC / MC | Gratuity | −100,000 MC | 17,859,330,026,297,999,887,518 MC | Tip on booking a 19:15 table for two plus Little Moon at the restaurant (independent multiverse); no bill at booking | POSTED |
| PAY-012 | `TX-ASC-20261206-002` 0352 | Phill (independent multiverse) | PT-MC / MC | Clothing | −12,500 MC | 17,859,330,026,297,999,875,018 MC | Valhal tailor: bespoke charcoal jacket, ivory shirt, trousers, boots and crescent-moon cufflinks | POSTED |
| PAY-013 | `TX-ASC-20261206-002` 0355–0356 | Phill (independent multiverse) | PT-MC / MC | Gratuity | −50,000 MC | 17,859,330,026,297,999,825,018 MC | Tip to the same tailor | POSTED |
| PAY-014 | `TX-ASC-20261206-002` 0387 | Phill (independent multiverse) | PT-MC / MC | Dinner and tip | amount not stated | — | Paid the dinner bill for himself and the local Umbra "with a generous tip"; no figure | UNRESOLVED |
| CON-001 | `TX-ASC-20261206-002` 0189, 0197–0199 | Phill / Genesis | — | Contract commitment (no cash) | 19.839 sextillion MC committed; 1.225 sextillion MC/year guaranteed | — | Independent multiverse's System (Lydia): Genesis Restoration Services and Planetary Commissioning, equivalent to LIC-001..LIC-005 terms; ratified; settled by LIC-006 (owner ruling, 6 Dec); liberation compensation separate, no amount stated | MEMO |
| LIC-006 | `TX-ASC-20261206-002` 0189, 0197–0199, 0211–0213 | Phill / Genesis | PT-MC / MC | Licence income | +19,839,000,000,000,000,000,000 MC | 37,698,330,026,297,999,825,018 MC | Independent multiverse's System (Lydia): Continuity Nexus 0.289, Genesis Foundry 2.840, Genesis-Continuity 7.760, Crucible and Artificer 8.950 sextillion; owner ruling, 6 Dec 2026 OOC: the stated contract value counts as received. The 1.225 sextillion MC/year guarantee is recurring and posts when years elapse | POSTED |
| PAY-015 | `TX-ASC-20261207-001` 0155–0156 | Phill (Make Make avatar, beast market) | PT-MC / MC | Pet purchase | −800 MC | 37,698,330,026,297,999,824,218 MC | Captive-bred purple river serpent "Villi" with a week of feed, a transport container and a care booklet (Day 110; now in the Willowmere lake) | POSTED |
| PAY-016 | `TX-ASC-20261207-001` 0165–0170 | Phill (Make Make avatar, beast market) | PT-MC / MC | Pet purchase (gift) | −1,200 MC | 37,698,330,026,297,999,823,018 MC | "Pockets", a hoarding creature, with his pebble collection and care booklets; a gift to Art (Day 110) | POSTED |
| PAY-017 | `TX-ASC-20261209-001` 1168–1170 | Phill (Willowmere music lounge) | PT-MC / MC | Equipment purchase | −17,000,000 MC | 37,698,330,026,297,982,823,018 MC | Instrument shop (Elowen Reed's delivery staff): the music-lounge instruments, delivery and setup included, charged once; the chat says "Credits", posted as MC (the Order's currency); delivery awaits the music room (9 Dec export) | POSTED |
| PAY-018 | `TX-ASC-20261209-001` 1318 | Jake (not Phill) | — | Equipment purchase (not Phill's) | 0 (Jake paid) | 37,698,330,026,297,982,823,018 MC | Complete drum kit, 850,000 Credits, paid by Jake; no expense for Phill (9 Dec export) | NOT A PHILL POSTING |
| ACA-001 | `TX-ASC-20261209-001` 1462–1464 | Make Make (Phill's avatar) | PT-AC / AC (Academy Credits) | Teaching income (Foundation 7,680 + Advanced 38,400) | +46,080 AC | 70,070 AC | Academy teaching payments, withdrawn; last recorded balance 24,990 AC (2 Dec) | POSTED |
| ACA-002 | `TX-ASC-20261209-001` 1462–1464 | Make Make (Phill's avatar) | PT-AC / AC | Gift to Clara | −4,000 AC | 67,070 AC | Clara (Sis Sis), her Academy Credit account; balance **67,070 AC**; lesson and dinner spending between 2 Dec and 9 Dec is unitemised and treated as settled (owner, 12 Dec: "probably dinner, just pay it") | POSTED |

| EQ-OPEN-001 | Owner OOC approval, 30 Nov 2026 | Phill | PT-EQ / MC appraisal | Existing finished commercial inventory opening appraisal | +50,551,901,500,000 MC appraisal | 50,551,901,500,000 MC appraisal | 10_PERSONAL_COMMERCIAL_EQUIPMENT.md | POSTED NONCASH |

Use POSTED only for supported completed movement; PENDING for authorised but unsettled items; UNRESOLVED for missing amount, currency, ownership, date or execution; VOID/REVERSAL via a new linked entry, not deletion. A quote, promised gift or requested purchase is not a payment. If payment occurred but chronology relative to opening is uncertain, keep it unresolved rather than deducting twice. Corrections require source and reason; no invented opening transaction history. Balances in 00 must match posted entries, independently per currency. PT-MAT also reconciles the noncash VAL-001 valuation; OPEN-003 is retained unchanged. Appraisal is not cash, production cost or realised sale proceeds.

## Historical memoranda — no cash posting

| Matter | Known fact | Source / accounting treatment |
|---|---|---|
| Vex founder loan | 25,000,000 legacy Credits funded, zero interest, no fixed repayment date | Corporate register 04; existing receivable, not new deduction |
| Vanguard trial | Phill personally funded materials and costs for 200 sets (100 D and 100 C); exact cash vs inventory cost unstated | Vex dossier 10; pre-opening, no second deduction, not sales or repayment |
| Team Anxiety household fund | 6,000 MC from three contributions at time of shopping | Valhal 04 / TX-ASC-20261125-016; shared fund, not Phill's entire cash or current running balance |
| Other personal purchases / gifts | Prior events retained in their actual sources | Opening balance subsumes historical outflows; no invented backfill |

For Bill, record financial effects without disclosing true identity to his peers or granting automatic cross-body knowledge. Record private source detail in this private author-level ledger only.
