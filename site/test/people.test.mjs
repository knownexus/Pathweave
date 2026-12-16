import test from 'node:test';
import assert from 'node:assert/strict';
import {parsePosts, parseStaff, parseTitles, parseSkills} from '../build/people.mjs';
import {real} from './helpers.mjs';

const V = 'vex_inc/', POSTS = V + '03_EXECUTIVE_POSITIONS_AND_RESPONSIBILITIES.md', PAY = V + '04_COMPENSATION_AND_OWNERSHIP.md';
const docs = new Map([
  [POSTS, '# X\n## People\n\n**Current holder:** Art — People Executive.\n\nEstablished scope:\n- recruitment;\n- welfare.\n\nArt leads rest.\n## Production\n**Current holder:** vacant.\n## Operations\n**Current dedicated executive:** vacant. **Offer pending: Umbra** was offered it.\n'],
  [PAY, '## Art — People Executive\n- Salary: **300,000 Credits/year**.\n- Signed.\n- **200,000 Credits/year People budget**.\n## Umbra — Head of Operations (offered; NOT signed)\n- Offer: **300,000 Credits/year**.\n'],
]);

test('post statuses, scope, pay and offers', () => {
  const p = parsePosts(docs);
  assert.deepEqual(p.map(x => [x.post, x.holder, x.status, x.offered]),
    [['People', 'Art', 'held', false], ['Production', null, 'vacant', false], ['Operations', null, 'offer pending', true]]);
  assert.deepEqual(p[0].responsibilities, ['recruitment', 'welfare']);
  assert.equal(p[0].description, 'Art leads rest.');
  assert.deepEqual(p[0].pay.map(x => [x.label, x.value]), [['Status', 'Signed'], ['Salary', '300,000 Credits/year'], ['Company budget', '200,000 Credits/year People budget']]);
  assert.equal(p[1].pay.length, 0);
  assert.deepEqual(p[2].pay.map(x => x.value), ['Not signed', '300,000 Credits/year']);
});
test('real posts', () => {
  const p = parsePosts(real());
  assert.equal(p.filter(x => x.org === 'Vex Inc board').length, 5);
  const exec = p.filter(x => x.org === 'Vex Inc executive');
  assert.ok(exec.length >= 10);
  assert.ok(exec.every(x => x.id && x.description !== undefined && x.responsibilities.length));
  assert.ok(exec.find(x => x.post === 'People').pay.some(x => /Salary/.test(x.label)));
  assert.ok(exec.find(x => x.post === 'Research & Development').work.length);
  assert.match(exec.find(x => x.post.startsWith('Production')).work[0].text, /Project Vanguard/);
  assert.ok(!p.find(x => x.post === 'Founder Director').pay.some(x => /99\.80/.test(x.value)));
});
test('real staff', () => {
  const staff = parseStaff(real());
  assert.equal(staff.find(s => s.name === 'Keth Varun').org, 'Academy');
  assert.ok(staff.length >= 25);
  assert.ok(staff.every(s => !/unnamed/i.test(s.name)));
  assert.ok(staff.some(s => s.provisional));
});
test('real skills and titles', () => {
  assert.ok(parseSkills(real()).length >= 100);
  const titles = parseTitles(real());
  assert.ok(titles.some(t => t.name.includes('The Liberator of Unrecognised Existence')));
  assert.ok(titles.find(t => t.name === 'The One Who Freed the System').detail.includes('**Effect:**'));
});
