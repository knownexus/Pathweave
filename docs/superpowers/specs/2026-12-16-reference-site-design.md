# Pathweave reference site: design

Date: 2026-12-16. Status: awaiting approval.

## Intent
One place, usable on a phone, to check reference information without opening several files:
Vex Inc positions, equipment, skill descriptions, Genesis items and prices, timetables, instructors,
characters, relationships, holdings and the Order of the Malefic Viper.

## Goals
- Search everything published from one box.
- Filter the things that are really tables.
- Stay current without hand-maintaining a second copy.

## Non-goals
- Editing from the site.
- Logins, a server or a database.
- ROOT canon, transcripts, ledgers, chapters and archives.

## Anti-goals
- Showing a wrong or silently incomplete answer.
- Publishing a file that was not approved.
- A broken site build blocking ordinary canon pushes.

## Approaches
| Option | Trade-off |
|---|---|
| Data files and a small custom site (chosen) | Light on a phone; each new table type needs a little code |
| SQLite in the browser | Free-form queries; bigger download, awkward typing on a phone |
| Documentation generator (MkDocs) | Very little code; no real filtering or dashboard |

The chosen option was picked by the owner.

## How it works
Markdown (only thing edited) -> build script -> JSON data -> static site on GitHub Pages.
- Code lives in `site/`. Node, matching `control/tools/extract_skills.mjs`.
- A separate GitHub Actions workflow builds and deploys on pushes to `main` that change
  published sources or `site/`. It is not part of the validation workflow.
- Skills are extracted fresh in each build, reusing the existing extractor, so a stale
  `data/skills.json` cannot reach the site.

## Pages
| Page | Shows | Filters |
|---|---|---|
| Home | Search box, section shortcuts, when the site was built and from which commit | |
| Search | Matches across all published sheets, with section headings | |
| Genesis | Items and prices | family, grade, price status |
| Equipment | Stock lots and shop items | grade, type |
| Skills and titles | Name, summary, full description | rarity, track, status |
| People | Vex Inc posts (holder, vacant, offer pending), instructors, Court officials | organisation |
| Timetables | A day or week for one person | person, block, week |
| Characters | Character sheets; the current mirror where one exists, otherwise the older sheet | name |
| Relationships | Relationship map by pairing; its current-interpretation section is shown first | person |
| Money | Treasury and Genesis holdings | |
| Order of the Malefic Viper | Academy standards, Order cover names, Order locations, Order people, glossary terms | |
| Sheet reader | Any published file, rendered | |

## Rules for accuracy
- Every record links to its source file and heading.
- Status words are kept as written: verified (V), estimate (~), TBD, approved, proposed,
  provisional. A price is never shown without its status where the source gives one.
- Values are copied, never recalculated or filled in.
- Where the source says one file overrides another, the site reads the winning file.
- Each table parser checks the columns it expects. A mismatch or an empty result fails the
  build, and the last good site stays up.

## What gets published (all under canons/ASCENDANT/)
Only these. Anything else, including new files, stays out until added to the list.
- `genesis/15_Genesis_Product_Quick_Reference.md`
- `genesis/16_D_Grade_Merchant_Shop_Reference.md`
- `finances/10_PERSONAL_COMMERCIAL_EQUIPMENT.md`
- `economy/04_Consumer_Prices_and_Services.md`
- `skill_sheets/Phill_Skills_Reference.md`
- `skill_sheets/Phill_Titles_Reference.md`
- `vex_inc/02_BOARD_AND_GOVERNANCE.md`
- `vex_inc/03_EXECUTIVE_POSITIONS_AND_RESPONSIBILITIES.md`
- `court_of_shadows/03_Classes_and_Lecturers.md`
- `court_of_shadows/04_Senior_Officials_and_Administration.md`
- `reference/academy/Court_of_Shadows_Training_Academy_Family_Intake_Timetables.md`
- `reference/academy/Court_of_Shadows_Training_Academy_Nessa_Timetable.md`
- `10_World_Glossary.md`
- `character_sheets/` including `current/` and `covers/` (not `system_profiles/`)
- `03_Relationship_Map.md`
- `finances/00_PERSONAL_TREASURY.md`
- `finances/11_GENESIS_HOLDINGS.md`
- `reference/academy/Order_Academy_Academic_Standards.md`
- `registry/locations.yaml` (Order of the Malefic Viper entries only)

For `character_sheets/` the list names each file, so a new sheet is added deliberately.

Left out on purpose: private preferences, journals, transcripts, ledgers, archives, the character
bible (the Order page takes its people from the character sheets) and all of ROOT.

Never published: `reference/Primal_Hunter_Canon/`, which holds the text of the novels.

### Private passages inside published files
The build removes any section whose heading mentions private, preferences, intimacy or sexual
(today: "Private preferences" in the Phill and Umbra current sheets). This also applies to the
sheet reader and search. A test fails the build if such a heading reaches the output.
It does not catch passing mentions in running text. The relationship map, several character
sheets, `vex_inc/02` and the glossary contain some, and those are published.

The timetables reveal out-of-character secrets (who is under which cover identity).

## Changes agreed after the clickable mockup (these override anything above)
- **Answers, not documents.** Search returns typed answer cards (person, position, item, skill,
  timetable slot). Sheet text is one tap further in.
- **Linked profiles.** Each character has one page joining identity, stats, Vex Inc post,
  timetable, relationships, cover names and sheet. Names are tappable everywhere.
- **Character pages** show level, grade, race, class, profession, affinities, attributes and
  resources. Invented placeholder values are labelled. Gods show that no stats are recorded.
- **Current stats only.** Phill's current figures come from a small "current stats" table to be
  added to `02_Phill_Stat_Sheet.md` (a canon edit, to be approved with this design). Older
  tables on that sheet are never read.
- **Position pages** show description, responsibilities, pay, equity, budget and ongoing work,
  with offered or unsigned terms marked.
- **Item descriptions.** Every item shows the description its sources give: effect or function
  text, shared notes under its table, and catalogue text matched by SKU. Where nothing is
  written it says so. The build never writes a description.
- **Added to the publish list:** `character_sheets/system_profiles/` (each file named),
  `02_Phill_Stat_Sheet.md`, `vex_inc/04_COMPENSATION_AND_OWNERSHIP.md`,
  `vex_inc/08_OPEN_CORPORATE_ITEMS.md`, `vex_inc/10_PROJECT_VANGUARD.md`,
  `genesis/04_Catalogue_GH-CAT-001.md` and `genesis/14_Genesis_Civilian_Expansion.md`
  (the last two for descriptions; prices still come from the quick reference).
- **Art's private roleplay detail is not published.** A character's older sheet is left out when a
  current one exists, and the clause is cut from the current Art sheet. The build fails if that
  clause cannot be found to cut, or if its wording appears anywhere in the output.

## Testing
Parser tests against the real files, including counts and known values; a test that nothing
outside the list reaches the build output; a check of the live site at phone width.

## Left to the builder
Visual design, Markdown and search libraries, JSON shapes, file layout inside `site/`.

## One-time setup needing the owner
Merging to `main` and enabling GitHub Pages (source: GitHub Actions). Both are confirmed
with the owner first.
