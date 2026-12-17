import test from 'node:test';
import assert from 'node:assert/strict';
import {groupPrices} from '../web/query.mjs';

test('prices are grouped by section in source order, keeping equal section names in different files apart', () => {
  const r = (section, name, file = 'a.md') => ({section, name, source: {file}});
  const g = groupPrices([r('Rings', 'x'), r('Ores', 'y'), r('Rings', 'z'), r('Rings', 'w', 'b.md')]);
  assert.deepEqual(g.map(x => [x.section, x.rows.map(i => i.name)]), [['Rings', ['x', 'z']], ['Ores', ['y']], ['Rings', ['w']]]);
});
