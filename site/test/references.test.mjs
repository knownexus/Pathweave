import test from 'node:test';
import assert from 'node:assert/strict';
import {parseReferences} from '../build/references.mjs';
import {real} from './helpers.mjs';

test('grade and rarity modifiers are copied with the source wording on their scope', () => {
  const {modifiers} = parseReferences(real());
  const all = modifiers.map(m => `${m.heading}\n${m.body}`).join('\n');
  assert.match(all, /\| Rarity \| Capacity × \| Retail × \|/);
  assert.match(all, /\| Grade \| Ring Common capacity \|/);
  assert.match(all, /standard storage/i);
  assert.match(all, /Preservation 1\.10/);
  assert.match(all, /Rarity and complexity/);
});
test('every other price document contributes its price tables', () => {
  const {references} = parseReferences(real());
  assert.deepEqual(references.map(r => r.source.file.split('/').pop().slice(0, 2)), ['02', '03', '05', '06', '07', '11', '12', '06']);
  for (const r of references) assert.ok(r.sections.length && r.sections.every(s => s.body.includes('|')), r.source.file);
});
test('a missing modifier table stops the build', () => {
  const docs = new Map(real()).set('genesis/15_Genesis_Product_Quick_Reference.md', '# x\n## y\n');
  assert.throws(() => parseReferences(docs), /Storage lookup/);
});
test('every reference document has a title', () => {
  for (const r of parseReferences(real()).references) assert.ok(r.title.length > 5, r.source.file);
});
