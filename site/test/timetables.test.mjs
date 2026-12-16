import test from 'node:test';
import assert from 'node:assert/strict';
import {parseTimetables} from '../build/timetables.mjs';
import {real} from './helpers.mjs';

test('real timetables: five weeks of six days for all five', () => {
  const tt = parseTimetables(real());
  for (const person of ['Phill', 'Jake Thayne', 'Caleb', 'Umbra', 'Art']) {
    const mine = tt.filter(w => w.person === person);
    assert.deepEqual(mine.map(w => w.week ?? w.block), [1, 2, 3, 4, 'I'], person);
    for (const w of mine) { assert.equal(w.days.length, 6); assert.equal(w.periods.length, 5); }
  }
});
test('an empty source throws', () =>
  assert.throws(() => parseTimetables(new Map([['reference/academy/Court_of_Shadows_Training_Academy_Nessa_Timetable.md', '# x\n']])), /Nessa/));
