# Primal Hunter — Character, Voice and Reference Documents

**Source:** `reference/Primal_Hunter_Canon/` (Books 1–16, 1,223 chapters, ~89,000 tagged paragraphs). Tags are `[Book.Chapter.Paragraph]` and can be found with Ctrl+F in the book files (e.g. `[14.48.63]`).

**Scope:** *source-novel* canon only. These documents deliberately do **not** use the roleplay canons under `canons/ROOT` or `canons/ASCENDANT`, which have their own character sheets and voice blocks and may diverge from the books. Where a roleplay file and these documents disagree, the roleplay project's own authority rules apply to roleplay; these documents describe the books.

## What each character folder contains
| File | Purpose |
|---|---|
| `Character.md` | Identity snapshot, role, personality, abilities, arc by book, open threads, explicit uncertainty |
| `Voice.md` | Measured speech profile (words per line, question/exclamation/ellipsis/profanity/contraction rates, distinctive vocabulary), register, rhythm, lexicon +/−, "never" locks, contrast pairs, shifts, dynamics with specific people, **verbatim exemplars with tags** |
| `Reference.md` | Quick facts, closest co-appearances, key-scene index with tags, remaining uncertainty |

## Cast (28 characters)
| # | Character | Notes |
|---|---|---|
| 01 | [Jake Thayne](01_Jake_Thayne/) | Protagonist; full progression table |
| 02 | [Villy / Vilastromoz](02_Villy_Vilastromoz/) | Patron; Primordial |
| 03 | [Sylphie](03_Sylphie/) | Non-verbal ("Ree") — voice doc documents conventions, not speech |
| 04 | [Miranda](04_Miranda/) | Haven's administrator |
| 05 | [Carmen](05_Carmen/) | Valhal Runemaiden |
| 06 | [Ell'Hakan](06_Ell_Hakan/) | Rival; dies B14 |
| 07 | [Minaga](07_Minaga/) | Nevermore dungeon master ("Many Minagas") |
| 08 | [Artemis](08_Artemis/) | Hunter goddess; B11+ only |
| 09 | [Meira](09_Meira/) | Elf; Duskleaf's Chosen |
| 10 | [Dina](10_Dina/) | Dryad druid |
| 11 | [Sandy](11_Sandy/) | Cosmic Genesis Worm |
| 12 | [Arnold](12_Arnold/) | Haven's tinkerer; Oras-blessed |
| 13 | [Caleb](13_Caleb/) | Jake's younger brother; Court of Shadows |
| 14 | [Casper](14_Casper/) | Risen friend |
| 15 | [William](15_William/) | Metal Savant; Eversmile's disciple |
| 16 | [Valdemar](16_Valdemar/) | Valhal Primordial |
| 17 | [Yip of Yore](17_Yip_of_Yore/) | Primordial antagonist; dies B14 |
| 18 | [Eversmile](18_Eversmile/) | Primordial of Karma |
| 19 | [Reika](19_Reika/) | Noboru alchemist |
| 20 | [Irin (Irinixis)](20_Irin/) | Succubus; Order administrator |
| 21 | [Draskil](21_Draskil/) | Malefic Dragonkin |
| 22 | [Duskleaf](22_Duskleaf/) | Elf demigod; Villy's disciple |
| 23 | [Eron](23_Eron/) | Healer seeking immortality |
| 24 | [Neil](24_Neil/) | Space mage; party leader |
| 25 | [The Sword Saint (Noboru Miyamoto)](25_Sword_Saint_Miyamoto/) | |
| 26 | [The Fallen King](26_Fallen_King/) | Forest King; revived ally |
| 27 | [Vesperia](27_Vesperia/) | Vespernat Hive Queen |
| 28 | [Scarlett](28_Scarlett/) | Order snake |

Selection rule: characters with several hundred paragraph mentions, or recurring across many books with their own arc. The ranking was computed from the corpus (see "Method"); the list is a judgement call, not a count threshold.

## Recurring characters **not** yet documented
Higher mention counts first (paragraph mentions): **Hawkie/Mystie** (383, B3–4; Jake's early hawks), **Sultan** (401, B4–6; merchant), **Richard** (341, B1; antagonist), **Bertram** (279; Jacob's friend), **Lillian** (277; Miranda's assistant), **Hank** (249; Mark and Louise's father), **Umbra** (225), **Viridia** (218; Hall Master/Order), **Maria** (183; archer), **Yggdrasil** (209), **Izil** (152), **Kindroth** (147), **Stormild** (139), **Gudrun** (128), **Matteo** (123), **Holstred** (117), **Priscilla** (83), plus the early Earth group (Jacob, Caroline, Nicholas, Joanna). Say the word and I'll extend the set.

## Method
1. Parsed all 16 book files into paragraph rows keyed by `[B.C.P]`.
2. Ranked candidate names by paragraph mentions per book to pick the cast.
3. Per character, extracted: first/last appearance; chapters of highest density per book; **attributed dialogue** (`"…" Name said` / `Name said: "…"` patterns); speech statistics and log-odds-distinctive vocabulary against all quoted speech; co-mention counts; and event-verb "beats" (paragraphs where the character is the grammatical subject of verbs like *died, evolved, chose, revealed*).
4. Read the extracted material and targeted chapter passages, then wrote each document. Claims carry a tag where they were confirmed against the text. Where I could not confirm something, the document's *Uncertainty* section says so.

## Limits (please read)
- **This is not a front-to-back read of 20 MB of text.** It is structured extraction plus targeted reading. Chapter-by-chapter arcs for the later books (esp. B10–B13, B15–B16) lean on chapter titles and spot reads.
- **Voice statistics only count lines with explicit attribution.** Characters with small samples (Scarlett 17, Eversmile 18, Draskil 26, Eron 33, Valdemar 37, Neil 40) should be treated as indicative. Lines in unattributed dialogue runs are not counted.
- **Alias collisions are possible.** E.g. "King" matches other kings in early books; "Saint" matches only "Sword Saint"/"Miyamoto" in context but wasn't individually checked in every paragraph.
- **Co-mention counts are paragraph-level regex counts**, not relationship strength.
- **Books 15–16 go beyond what I know from training;** statements about them come only from this repo's text.
- **Content note:** the corpus includes adult content (e.g. the Jake–Artemis relationship in B16). These documents record relationships at a non-explicit level.
