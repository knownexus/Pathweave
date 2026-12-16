import test from 'node:test';
import assert from 'node:assert/strict';
import {parsePrices} from '../build/prices.mjs';
import {real} from './helpers.mjs';

const Q = 'genesis/15_Genesis_Product_Quick_Reference.md';
const fixture = (md, extra = {}) => new Map(Object.entries({[Q]: md, ...extra}));
const table = rows => `# Title\n## 1. Fam\n### Sec\n| SKU | Product | Grade | Retail MC | Direct cost MC |\n|---|---|---|---|---|\n${rows}\n`;

test('unknown table throws with its heading', () =>
  assert.throws(() => parsePrices(fixture('## Odd\n| Foo | Bar |\n|---|---|\n| 1 | 2 |\n')), /Odd/));
test('cost status, values copied as written', () => {
  const recs = parsePrices(fixture(table(['48 V', '~4.8', 'TBD', '100'].map((c, i) => `| X-${i} | P | D | 2,250 | ${c} |`).join('\n'))));
  assert.deepEqual(recs.map(r => r.costStatus), ['verified', 'estimate', 'tbd', 'unmarked']);
  assert.deepEqual([recs[0].price, recs[0].cost, recs[0].priceLabel, recs[0].family], ['2,250', '48 V', 'Retail MC', '1. Fam']);
});
test('a source with no records throws', () => assert.throws(() => parsePrices(fixture('## Nothing\ntext\n')), /no prices/));
test('description: cell, notes under the table, catalogue by SKU, else null', () => {
  const cat = '## Cat\nAll bound.\n\n| SKU | Product | Function |\n|---|---|---|\n| X-2 | P | Household use |\n| X-3 | P |  |\n';
  const md = table('| X-2 | P | D | 1 | TBD |\n| X-3 | P | D | 1 | TBD |\n| X-4 | P | D | 1 | TBD |');
  const r = parsePrices(fixture(md, {'genesis/14_Genesis_Civilian_Expansion.md': cat}));
  assert.equal(r.length, 3, 'the catalogue supplies no prices');
  assert.deepEqual(r.map(x => x.description), ['Household use', 'All bound.', null]);
});
test('real files', () => {
  const r = parsePrices(real());
  const ring = r.find(x => x.sku === 'GS-R01');
  assert.equal(ring.grade, 'D'); assert.ok(ring.price); assert.ok(ring.costStatus);
  assert.ok(r.filter(x => x.set === 'genesis').length >= 200);
  assert.ok(r.filter(x => x.set === 'stock').length >= 45);
  assert.equal(r.find(x => x.sku === 'EQ-001').name, 'Spatial Storage Ring D');
  assert.ok(r.filter(x => x.set === 'reference').length >= 50);
  assert.ok(r.filter(x => x.set === 'shop').length >= 80);
  assert.match(r.find(x => x.sku === 'GS-E03' && x.set === 'genesis').description, /Student, traveller and trade storage/);
  assert.ok(r.every(x => x.name && x.price && !/subtotal|total/i.test(x.name)));
});
