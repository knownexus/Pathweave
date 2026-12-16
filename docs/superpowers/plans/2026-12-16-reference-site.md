# Pathweave Reference Site Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** A phone-friendly GitHub Pages site for searching and filtering approved ASCENDANT reference sheets.

**Architecture:** A Node build reads only the files named in `site/publish.json`, strips private sections, parses them into JSON, and copies a small static front end into `site/dist`. A separate GitHub Actions workflow tests, builds and deploys.

**Tech Stack:** Node 22 ES modules, `node:test`, `marked` (Markdown), `yaml` (locations), plain HTML/CSS/JS with no front-end framework.

**Spec:** `docs/superpowers/specs/2026-12-16-reference-site-design.md`

## Global Constraints

- Markdown stays the only thing edited. The build never writes under `canons/`.
- Only files named in `site/publish.json` reach `site/dist`. Never `reference/Primal_Hunter_Canon/`, `canons/ROOT/`, transcripts, ledgers, archives, private preferences, journals or the character bible.
- Sections whose heading matches `/private|preferences|intimacy|sexual/i` are removed, including their subsections.
- Values are copied as strings, never recalculated or filled in. Status words stay as written.
- Every record carries `source: {file, heading}` and links to the site's own sheet reader, not to GitHub.
- A parser that meets an unknown table or finds nothing throws, so the last good site stays up.
- The site workflow is separate from `validate_pathweave.yml`.
- Usable at 375 px width with no horizontal page scroll.
- Tests against real files assert **minimum** counts and stable records only, because canon changes daily. Exact values are tested with inline fixtures.

## Review Focus

1. A table cell containing `\|` must stay one cell (Task 1).
2. CRLF checkouts on Windows must parse the same as LF (Task 1).
3. Searching `[Gravebound`, `(` or a straight apostrophe against curly text must match, not crash (Task 6).
4. A listed file that was renamed or deleted must fail the build naming that file (Task 2).
5. A new, unlisted character sheet must stay unpublished and produce a build warning naming it (Task 2).

## Amendments after the mockup (override the tasks below where they differ)

- **Task 2:** `publish.json` gains `"cut": [{"file": string, "text": string}]` and the files added in the
  spec. Root character sheets with a `current/` mirror are not listed. Each `cut` removes exactly
  that text; a missing match throws. For Art: `; a private roleplay dynamic with Phill in which she
  is deferential and submissive, without changing her overall personality`. Test: no output file
  matches `/private roleplay dynamic|deferential and submissive/i`.
- **Task 3:** `PriceRecord` gains `description: string|null`, joined from the row's effect or function
  cell, prose directly under its table or section, then `genesis/04` and `genesis/14` by SKU.
  Those two files supply no prices. Test: `GS-E03` description includes
  `Student, traveller and trade storage`; an item with no source text is `null`.
- **Task 4:** `Post` gains `description:string`, `responsibilities:string[]`, `pay:{label,value}[]`,
  `offered:boolean`, `work:{text,source}[]` from `vex_inc/03`, `04`, `08`, `10`. Test: the Operations
  post has `offered === true`.
- **Task 5:** `Character` gains `level, grade, race, class, profession: string|null`,
  `attributes:{name,value}[]`, `resources:{name,value}[]`, `invented:boolean`, `statsNote:string|null`.
  Phill's come only from the table headed "Current stats" in `02_Phill_Stat_Sheet.md`; a missing
  table throws. First add that table (owner-approved) using the latest figures on the sheet, and
  run `validate_pathweave.py`. Test: an older attribute table in a fixture is ignored.
- **Task 6:** answer cards by record type, linked profile pages at `#/who/<name>`, position pages at
  `#/post/<id>`, item descriptions on every item card. The approved mockup sets the feel.

## File Structure

| File (under `site/`) | Responsibility |
|---|---|
| `publish.json` | `{"files": string[]}`, paths relative to `canons/ASCENDANT/` |
| `build/markdown.mjs` | Sections and tables from Markdown text |
| `build/sources.mjs` | Allowlist loading and private-section removal |
| `build/prices.mjs` | Genesis, equipment, shop and reference prices |
| `build/people.mjs` | Posts, instructors, officials, titles |
| `build/timetables.mjs` | Week grids |
| `build/records.mjs` | Characters, relationships, money, Order |
| `build/build.mjs` | Orchestration and output |
| `web/` | `index.html`, `app.js`, `query.mjs`, `style.css` |
| `test/` | One `*.test.mjs` per build module, plus `query` and `build` |

All commands run from `site/`. All commits end with the attribution line `Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>`. Work happens on branch `reference-site`.

---

### Task 1: Markdown reader

**Files:** Create `site/package.json` (`"type":"module"`, script `test: node --test "test/*.test.mjs"`, deps `marked`, `yaml`), `site/build/markdown.mjs`, `site/test/markdown.test.mjs`. Modify `.gitignore` (add `site/node_modules/`, `site/dist/`).

**Interfaces (Produces):**
- `sections(text: string): Section[]` where `Section = {level:number, heading:string, path:string[], body:string}`; `path` is the ancestor headings plus this one; `body` excludes subsections.
- `tables(text: string): Table[]` where `Table = {heading:string, path:string[], label:string|null, headers:string[], rows:string[][]}`; `label` is the nearest preceding line that is wholly bold, within the same section.
- `plain(cell: string): string` removes links, bold, backticks and backslash escapes.

- [ ] **Step 1: Write failing tests**

```js
const doc = '# A\r\n## B\r\n**Week 1 — X**\r\n\r\n| Day | Note |\r\n|---|---:|\r\n| Mon | a \\| b |\r\n';
test('tables: CRLF, escaped pipe, label, path', () => {
  const [t] = tables(doc);
  assert.deepEqual(t.headers, ['Day', 'Note']);
  assert.deepEqual(t.rows, [['Mon', 'a | b']]);
  assert.equal(t.label, 'Week 1 — X');
  assert.deepEqual(t.path, ['A', 'B']);
});
test('plain', () => assert.equal(plain('**[\\[Name\\]](#x)** `y`'), '[Name] y'));
test('sections ignore # inside code fences', () =>
  assert.equal(sections('# A\n```\n# not\n```\n').length, 1));
```

- [ ] **Step 2:** Run `npm install`, then `npm test`. Expected: FAIL, module not found.
- [ ] **Step 3:** Implement the three functions. Normalise `\r` first.
- [ ] **Step 4:** Run `npm test`. Expected: PASS.
- [ ] **Step 5:** Commit `feat(site): markdown reader`.

### Task 2: Allowlist and private-section removal

**Files:** Create `site/publish.json`, `site/build/sources.mjs`, `site/test/sources.test.mjs`.

**Interfaces:**
- Consumes: `sections`.
- Produces: `stripPrivate(text: string): string`; `loadSources(root: string, list: string[]): {docs: Map<string,string>, warnings: string[]}` with keys relative to `canons/ASCENDANT/` and values already stripped.

`publish.json` names every file in the spec's list, each path in full. For `character_sheets/`, name each file ending `_Character_Sheet.md` in the root and `current/`, each `*_cover_of_*.md`, and `covers/00_ORDER_PERSONAS.md`. Other `00_*` files are left out.

- [ ] **Step 1: Write failing tests**

```js
test('removes private section and its children only', () => {
  const out = stripPrivate('## A\nk\n## Private preferences — 27 Oct\nsecret\n### child\nsecret2\n## B\nkeep\n');
  assert.ok(!out.includes('secret'));
  assert.match(out, /## B\nkeep/);
});
test('missing listed file names it', () =>
  assert.throws(() => loadSources(ROOT, ['nope.md']), /nope\.md/));
test('unlisted character sheet warns and is not loaded', () => {
  // temp root containing character_sheets/current/New_Character_Sheet.md, empty list
  const {docs, warnings} = loadSources(tmp, []);
  assert.equal(docs.size, 0);
  assert.match(warnings.join(), /New_Character_Sheet\.md/);
});
test('real list: nothing forbidden, no private heading survives', () => {
  const {docs} = loadSources(ROOT, LIST);
  for (const [f, text] of docs) {
    assert.doesNotMatch(f, /Primal_Hunter|ROOT|transcript|ledger|archive|Yes_No_Maybe|Journal|Character_Bible|^\.\./i);
    assert.doesNotMatch(text, /^#+ .*(private|preferences|intimacy|sexual)/im);
  }
});
```

- [ ] **Step 2:** `npm test`. Expected: FAIL.
- [ ] **Step 3:** Implement. Reject any list entry that resolves outside `canons/ASCENDANT/`. A listed file with a private word in its **title** would lose everything, so throw if stripping leaves it empty.
- [ ] **Step 4:** `npm test`. Expected: PASS.
- [ ] **Step 5:** Commit `feat(site): publish allowlist`.

### Task 3: Prices and equipment

**Files:** Create `site/build/prices.mjs`, `site/test/prices.test.mjs`.

**Interfaces:**
- Consumes: `tables`, `plain`, the `docs` map.
- Produces: `parsePrices(docs): PriceRecord[]`, `PriceRecord = {set:'genesis'|'stock'|'shop'|'reference', family:string, section:string, sku:string|null, name:string, grade:string|null, rarity:string|null, priceLabel:string, price:string, cost:string|null, costStatus:'verified'|'estimate'|'tbd'|'unmarked'|null, extra:Record<string,string>, source}`.

Sources: `genesis/15` → `genesis`, `finances/10` → `stock`, `genesis/16` → `shop`, `economy/04` → `reference`. `priceLabel` is the price column header verbatim. `costStatus`: trailing `V` verified, leading `~` estimate, `TBD` tbd.

In `genesis/15` a product table has a name column (`Product`, `Material`, `Ingredient`, `Package`, `Service`, `Construction service`, `Asset type` or `SKU`) and a price column (`Retail MC`, `Proposed retail/kg`, `MC/kg`, `MC/m²`, `Proposed price`, `Existing tariff`, `Proposed annual rent`). Every other table must match an explicit `IGNORED` header list (storage lookup, rarity multipliers, worked examples, the shop's "At a glance", any calculator table), otherwise throw naming the file, heading and headers. Skip subtotal and total rows.

- [ ] **Step 1: Write failing tests**

```js
test('unknown table throws with its heading', () =>
  assert.throws(() => parsePrices(fixture('## Odd\n| Foo | Bar |\n|---|---|\n| 1 | 2 |\n')), /Odd/));
test('cost status', () => { /* fixture rows with '48 V', '~4.8', 'TBD', '100' */
  assert.deepEqual(recs.map(r => r.costStatus), ['verified','estimate','tbd','unmarked']); });
test('real files', () => {
  const r = parsePrices(real);
  const ring = r.find(x => x.sku === 'GS-R01');
  assert.equal(ring.grade, 'D'); assert.ok(ring.price); assert.ok(ring.costStatus);
  assert.ok(r.filter(x => x.set === 'genesis').length >= 200);
  assert.ok(r.filter(x => x.set === 'stock').length >= 45);
  assert.equal(r.find(x => x.sku === 'EQ-001').name, 'Spatial Storage Ring D');
  assert.ok(r.filter(x => x.set === 'reference').length >= 50);
});
```

`fixture(md)` returns a `Map` holding `md` under `genesis/15_Genesis_Product_Quick_Reference.md` and skips the non-empty check for the other three sources.

- [ ] **Step 2:** `npm test`. Expected: FAIL.
- [ ] **Step 3:** Implement. Throw if any source present in `docs` yields no records.
- [ ] **Step 4:** `npm test`. Expected: PASS.
- [ ] **Step 5:** Commit `feat(site): price records`.

### Task 4: People, titles, skills, timetables

**Files:** Create `site/build/people.mjs`, `site/build/timetables.mjs`, and their tests.

**Interfaces:**
- Consumes: `sections`, `tables`, `plain`; `extractSkills(text, path)` from `control/tools/extract_skills.mjs`.
- Produces:
  - `parsePosts(docs): {org:'Vex Inc board'|'Vex Inc executive', post, holder:string|null, status:'held'|'vacant'|'offer pending', note:string, source}[]`
  - `parseStaff(docs): {org:'Academy'|'Court', name, post, note:string, provisional:boolean, source}[]`
  - `parseTitles(docs): {name, effect, earned, detail:string|null, source}[]`
  - `parseSkills(docs): Skill[]` (the extractor's `skills`, with `source`)
  - `parseTimetables(docs): {person:'Phill'|'Jake Thayne'|'Caleb'|'Umbra'|'Art', cover:'Jake'|'Charlie'|'Eli'|'Vi'|'Nessa', block:'0'|'I', week:number|null, title:string, periods:string[], days:{day:string, cells:string[]}[], source}[]`

Executive posts are the `##` sections of `vex_inc/03` containing a line starting `**Current holder:**` or `**Current dedicated executive:**`; `vacant` plus `Offer pending` gives `offer pending`, with `holder` null. Keep the whole line as `note`. Board seats are the `###` sections under "Five-seat board design", as `Post — Holder`. `provisional` is true for tables under a `PROVISIONAL-NAME` heading or with a `Provisional name` column.

Week grids are tables whose headers start `Day`; the week number and title come from `label` (`**Week N — title**`), and Block I from the heading.

- [ ] **Step 1: Write failing tests**

```js
test('post statuses', () => { /* fixture: held, vacant, vacant + Offer pending */
  assert.deepEqual(p.map(x => [x.holder, x.status]),
    [['Art','held'], [null,'vacant'], [null,'offer pending']]); });
test('real posts', () => {
  assert.equal(p.filter(x => x.org === 'Vex Inc board').length, 5);
  assert.ok(p.filter(x => x.org === 'Vex Inc executive').length >= 10);
});
test('real staff', () => {
  assert.equal(staff.find(s => s.name === 'Keth Varun').org, 'Academy');
  assert.ok(staff.length >= 25);
});
test('real skills and titles', () => {
  assert.ok(skills.length >= 100);
  assert.ok(titles.some(t => t.name.includes('The Liberator of Unrecognised Existence')));
});
test('real timetables', () => {
  for (const person of ['Phill','Jake Thayne','Caleb','Umbra','Art']) {
    const mine = tt.filter(w => w.person === person);
    assert.equal(mine.length, 5);               // weeks 1–4 and Block I
    for (const w of mine) assert.equal(w.days.length, 6);
  }
});
```

- [ ] **Step 2:** `npm test`. Expected: FAIL.
- [ ] **Step 3:** Implement. Each parser throws when its source yields nothing. A post section whose holder line cannot be read throws.
- [ ] **Step 4:** `npm test`. Expected: PASS.
- [ ] **Step 5:** Commit `feat(site): people, skills and timetables`.

### Task 5: Characters, relationships, money, Order, and the build

**Files:** Create `site/build/records.mjs`, `site/build/build.mjs`, `site/test/records.test.mjs`, `site/test/build.test.mjs`.

**Interfaces:**
- Consumes: everything above.
- Produces:
  - `parseCharacters(docs): {name, kind:'character'|'cover', file}[]`: a `current/` file replaces the root file of the same filename.
  - `parseRelationships(docs): {heading, body, pinned:boolean, source}[]`: `##` sections including their subsections; `pinned` for "CURRENT RELATIONSHIP INTERPRETATION", sorted first.
  - `parseMoney(docs): {account:'Personal'|'Genesis', heading, headers, rows, source}[]`
  - `parseOrder(docs): {locations:{id,name,parent,kind,status,note}[], personas:{persona,wornBy}[], people:string[] /* character files */, terms:{term,text}[], standards:string /* file */}`
  - `build({repoRoot, outDir, commit, builtAt}): {warnings: string[]}` writes `data/*.json` (`meta, search, prices, posts, staff, skills, titles, timetables, characters, relationships, money, order, sheets`), copies `web/`, and vendors nothing else.

`sheets.json` maps file → rendered HTML (from the stripped text). Links to published files become `#/sheet/<file>`; other relative links and images become plain text. `search.json` is `{file, heading, text}[]`, one per section. Order locations are `LOC-order-of-the-malefic-viper` and all its descendants. Order people and terms are those whose text matches `/Malefic (Viper|Order)|\bthe Order\b/`. `npm run build` calls `build` with the current commit, prints warnings, and exits non-zero on any throw.

- [ ] **Step 1: Write failing tests**

```js
test('current sheet replaces root sheet', () => {
  assert.equal(c.filter(x => x.name === 'Villy').length, 1);
  assert.match(c.find(x => x.name === 'Villy').file, /current\//);
});
test('order locations include grandchildren', () => {
  const ids = order.locations.map(l => l.id);
  for (const id of ['LOC-viridias-office','LOC-willowmere-kitchen']) assert.ok(ids.includes(id));
  assert.ok(!ids.includes('LOC-villys-divine-realm'));
});
test('build output', () => {
  build({repoRoot, outDir: tmp, commit: 'abc', builtAt: '2026-12-16'});
  const all = readAllFiles(tmp);
  assert.doesNotMatch(all, /## Private preferences|<h\d[^>]*>[^<]*Private preferences/i);
  assert.doesNotMatch(all, /It was just another boring Monday morning/);
  const sheets = json(tmp, 'data/sheets.json');
  assert.deepEqual(Object.keys(sheets).sort(), [...LIST].sort().filter(f => f.endsWith('.md')));
});
test('a failing parser leaves no output', () => { /* broken fixture repo */
  assert.throws(() => build(broken)); assert.ok(!existsSync(broken.outDir)); });
```

`registry/locations.yaml` is listed in `publish.json` but only its Order entries are written out, never the whole file.

- [ ] **Step 2:** `npm test`. Expected: FAIL.
- [ ] **Step 3:** Implement. Parse everything first, write only after all parsers succeed. Add `web/index.html` as a stub.
- [ ] **Step 4:** `npm test && npm run build`. Expected: PASS and `site/dist/data/` populated.
- [ ] **Step 5:** Commit `feat(site): build`.

### Task 6: Front end

**Files:** Create `site/web/index.html`, `app.js`, `query.mjs`, `style.css`, `site/test/query.test.mjs`.

**Interfaces:**
- Consumes: the JSON files of Task 5.
- Produces: `normalise(s): string` (lower case, curly quotes to straight, diacritics removed); `search(index, q): hit[]` (every word must appear; heading matches first; no regular expressions built from input); `filterRows(rows, filters: Record<string,string>): rows` (empty value means no filter).

Hash routes, one per page in the spec: `#/`, `#/search?q=`, `#/genesis`, `#/equipment`, `#/skills`, `#/people`, `#/timetables`, `#/characters`, `#/relationships`, `#/money`, `#/order`, `#/sheet/<file>`. Filters are as in the spec's page table. Equipment shows the `stock`, `shop` and `reference` sets. Every price shows its `priceLabel` and `costStatus` beside it. Every record links to its sheet. Data fetches append `?v=<commit>` so a phone does not show stale data.

Use the frontend-design skill for the look. Tables become stacked cards below 600 px.

- [ ] **Step 1: Write failing tests**

```js
test('literal punctuation and apostrophes', () => {
  assert.equal(search([{file:'a',heading:'[Gravebound] (x)',text:'Tonken’s table'}], '[gravebound (').length, 1);
  assert.equal(search(idx, "tonken's").length, 1);
});
test('heading hits first', () => assert.equal(search(idx2, 'ring')[0].heading, 'Rings'));
test('empty query returns nothing', () => assert.deepEqual(search(idx, '  '), []));
test('empty filter ignored', () => assert.equal(filterRows([{grade:'D'}], {grade:''}).length, 1));
```

- [ ] **Step 2:** `npm test`. Expected: FAIL.
- [ ] **Step 3:** Implement `query.mjs`, then the pages.
- [ ] **Step 4:** `npm test && npm run build`, serve `dist/` locally, and check every route at 375 px and desktop width: no console errors, no sideways page scroll. Show the owner screenshots.
- [ ] **Step 5:** Commit `feat(site): pages`.

### Task 7: Deploy

**Files:** Create `.github/workflows/site.yml`, `site/README.md` (how to build locally, how to add a file to the list, what a failed build means). Modify `site/package.json` if needed; commit `package-lock.json`.

Workflow: on push to `main` for paths `canons/ASCENDANT/**`, `control/tools/extract_skills.mjs`, `site/**`, `.github/workflows/site.yml`, plus `workflow_dispatch`. Permissions `contents: read`, `pages: write`, `id-token: write`; `concurrency: {group: pages, cancel-in-progress: true}`. Steps: checkout, Node 22, `npm ci`, `npm test`, `npm run build`, `upload-pages-artifact` of `site/dist`, `deploy-pages`.

- [ ] **Step 1:** Write the workflow and README.
- [ ] **Step 2:** Run `npm ci && npm test && npm run build` from clean, and `python .github/scripts/validate_pathweave.py` from the repo root if Python is available. Expected: all pass.
- [ ] **Step 3:** Commit `ci(site): deploy to GitHub Pages`.
- [ ] **Step 4:** **Ask the owner** before pushing, merging to `main` or enabling Pages. Show the final published file list again.
- [ ] **Step 5:** After approval: enable Pages (source: GitHub Actions), confirm the run succeeds, and check the live URL at phone width.
