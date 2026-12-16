import test from 'node:test';
import assert from 'node:assert/strict';
import {parseCharacters, parseRelationships, parseMoney, parseOrder} from '../build/records.mjs';
import {real} from './helpers.mjs';

const STAT = '02_Phill_Stat_Sheet.md';
const sheet = ['character_sheets/current/Phill_Character_Sheet.md', '# Phill\n'];

test('Phill stats come only from the Current stats table', () => {
  const [c] = parseCharacters(new Map([sheet, [STAT, '## Old\n| Attribute | Value |\n|---|---|\n| Strength | 1 |\n## Current stats\n| Stat | Value |\n|---|---|\n| Level | 10,346 |\n| Strength | about 2 |\n']]));
  assert.equal(c.level, '10,346');
  assert.deepEqual(c.attributes, [{name: 'Strength', value: 'about 2'}]);
});
test('a missing Current stats table throws', () =>
  assert.throws(() => parseCharacters(new Map([sheet, [STAT, '## Old\ntext\n']])), /Current stats/));
test('current sheet replaces root sheet', () => {
  const c = parseCharacters(new Map([['character_sheets/Villy_Character_Sheet.md', '# r'], ['character_sheets/current/Villy_Character_Sheet.md', '# c']]));
  assert.equal(c.filter(x => x.name === 'Villy').length, 1);
  assert.match(c[0].file, /current\//);
});
test('real characters', () => {
  const c = parseCharacters(real()), by = n => c.find(x => x.name === n);
  assert.equal(by('Jake Thayne').level, '350');
  assert.equal(by('Jake Thayne').grade, 'B');
  assert.equal(by('Jake Thayne').attributes.length, 9);
  assert.equal(by('Mira').invented, true);
  assert.equal(by('Mira').resources.length, 3);
  assert.ok(by('Phill').attributes.length === 9 && by('Phill').level);
  assert.match(by('Umbra').statsNote, /No stats/);
  assert.equal(by('Umbra').attributes.length, 0);
  assert.ok(c.some(x => x.kind === 'cover' && x.of === 'Art'));
});
test('relationships: current interpretation first, subsections included', () => {
  const r = parseRelationships(new Map([['03_Relationship_Map.md', '# M\n## A & B\ntext\n### more\ndeep\n## CURRENT RELATIONSHIP INTERPRETATION\nlock\n']]));
  assert.equal(r[0].pinned, true);
  assert.match(r[1].body, /### more\s+deep/);
});
test('money', () => {
  const m = parseMoney(real());
  assert.ok(m.some(x => x.account === 'Personal') && m.some(x => x.account === 'Genesis'));
  assert.ok(m.find(x => x.account === 'Genesis').rows.length);
});
test('order: grandchildren included, unrelated places not', () => {
  const o = parseOrder(real()), ids = o.locations.map(l => l.id);
  for (const id of ['LOC-viridias-office', 'LOC-willowmere-kitchen']) assert.ok(ids.includes(id), id);
  assert.ok(!ids.includes('LOC-villys-divine-realm'));
  assert.ok(o.personas.length >= 5 && o.terms.length && o.people.length && o.standards);
});
