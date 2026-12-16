import test from 'node:test';
import assert from 'node:assert/strict';
import {normalise, search, filterRows, nameLinker} from '../web/query.mjs';

const idx = [{heading: 'Other', text: 'a ring of power'}, {heading: 'Rings', text: 'x'}, {heading: '[Gravebound] (x)', text: 'Tonken’s table'}];

test('literal punctuation and apostrophes', () => {
  assert.equal(search(idx, '[gravebound (').length, 1);
  assert.equal(search(idx, "tonken's").length, 1);
  assert.equal(normalise('Éire’s'), "eire's");
});
test('heading hits first', () => assert.equal(search(idx, 'ring')[0].heading, 'Rings'));
test('empty query returns nothing', () => assert.deepEqual(search(idx, '  '), []));
test('empty filter ignored', () => {
  assert.equal(filterRows([{grade: 'D'}], {grade: ''}).length, 1);
  assert.equal(filterRows([{grade: 'D'}], {grade: 'C'}).length, 0);
});
test('names become links once, longest first, markup escaped', () => {
  const link = nameLinker([['Jake Thayne', 'Jake Thayne'], ['Jake', 'Jake Thayne'], ['Art', 'Art']]);
  assert.equal(link('Jake Thayne & <Art>, Artemis'),
    '<a href="#/who/Jake%20Thayne">Jake Thayne</a> &amp; &lt;<a href="#/who/Art">Art</a>&gt;, Artemis');
});
