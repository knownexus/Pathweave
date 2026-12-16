import test from 'node:test';
import assert from 'node:assert/strict';
import {extractSkills} from './extract_skills.mjs';

const doc = `# Skills
## Quick index
| Skill | Rarity |
|---|---|
| [\\[Alpha Strike\\]](#alpha-strike) | Divine |

## The Seven Absolute skills (current)
### 1. [The Hunt] — Absolute Class
*Every fight.*

- **Cutting** (*cut anything*): Cuts relations. **Limits:** only what exists.
- **Finality** (*skip ahead*): Reaches endings.

**Signature combinations:** \`[Cutting + Finality]\`.

## Class skills
*Historical lineage since 12 Dec (incorporated above).*

### Alpha Strike

*Strike first.*

<!--skill-fold--><details><summary>Divine · Class (click to expand)</summary>

**Rarity:** Divine · Class Skill · *evolved 5 Dec*

- **Does:** hits **hard**. See [the sheet](x.md).
- **Limits:** once a day.
- **Cost:** 10 mana.
- **Empathy safeguard:** stays on.
- loose remark
</details><!--/skill-fold-->

#### Former skill: [Beta]

- **Does:** older thing.

## Sovereign

*Adapt.*

<!--skill-fold--><details><summary>Unique · Bloodline (click to expand)</summary>

**Bloodline** · **Rarity:** Unique

- **Does:** adapts.
</details><!--/skill-fold-->

## Not System skills
- **Threads:** not a skill.

## History of skill changes
| When | Old skill | Became | Track |
|---|---|---|---|
| 1 Nov | [Old] | [New] | Profession |
`;
const run = () => extractSkills(doc, 'p.md');
const byName = n => run().skills.find(s => s.name === n);

test('each skill is one record, and non-skills are left out', () => {
  assert.deepEqual(run().skills.map(s => s.name), ['The Hunt', 'Alpha Strike', 'Beta', 'Sovereign']);
});
test('a written entry keeps rarity, description, limits, cost and other labelled lines word for word', () => {
  const s = byName('Alpha Strike');
  assert.equal(s.rarity, 'Divine');
  assert.equal(s.track, 'Class');
  assert.equal(s.status, 'historical');
  assert.equal(s.summary, 'Strike first.');
  assert.equal(s.description, 'hits hard. See the sheet.');
  assert.equal(s.limits, 'once a day.');
  assert.equal(s.cost, '10 mana.');
  assert.deepEqual(s.details, [{label: 'Empathy safeguard', text: 'stays on.'}, {label: null, text: 'loose remark'}]);
  assert.match(s.rarityNote, /evolved 5 Dec/);
  assert.deepEqual(s.source, {path: 'p.md', line: doc.split('\n').indexOf('### Alpha Strike') + 1});
});
test('an absolute skill lists its aspects with their own limits', () => {
  const s = byName('The Hunt');
  assert.equal(s.rarity, 'Absolute');
  assert.equal(s.track, 'Class');
  assert.equal(s.status, 'current');
  assert.deepEqual(s.aspects, [
    {name: 'Cutting', tagline: 'cut anything', description: 'Cuts relations.', limits: 'only what exists.'},
    {name: 'Finality', tagline: 'skip ahead', description: 'Reaches endings.', limits: null},
  ]);
});
test('a former skill is its own record and does not leak into the one above it', () => {
  assert.equal(byName('Beta').status, 'former');
  assert.equal(byName('Beta').description, 'older thing.');
  assert.ok(!byName('Alpha Strike').description.includes('older'));
});
test('unknown values are null, never guessed', () => {
  const s = byName('Sovereign');
  assert.equal(s.cost, null);
  assert.equal(s.limits, null);
  assert.equal(s.rarity, 'Unique');
  assert.equal(s.status, 'current');
});
test('a qualified Does line still becomes the description, keeping its qualifier', () => {
  const s = extractSkills('## X\n\n### Y\n\n<!--skill-fold--><details>\n\n- **Does (source):** one.\n- **Does (evolved form; drafted):** two.\n- **Limits (source, 9):** three.\n', 'p.md').skills[0];
  assert.equal(s.description, '(source) one.\n(evolved form; drafted) two.');
  assert.equal(s.limits, '(source, 9) three.');
});
test('the change history is kept as old and new names', () => {
  assert.deepEqual(run().replaced, [{when: '1 Nov', old: '[Old]', became: '[New]', track: 'Profession'}]);
});
