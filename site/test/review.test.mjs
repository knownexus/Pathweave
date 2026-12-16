import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import {stripPrivate} from '../build/sources.mjs';
import {tables} from '../build/markdown.mjs';
import {parsePrices} from '../build/prices.mjs';
import {parsePosts} from '../build/people.mjs';
import {parseCharacters, parseOrder, parseMoney} from '../build/records.mjs';
import {sanitize, build} from '../build/build.mjs';
import {real, ROOT} from './helpers.mjs';

// Wording that only occurs in the private passages the owner wants kept off the site.
const PRIVATE_MARKERS = /ma['’]am\b|little[- ]elf|good girl|huntress\/trainee|private (nickname\/dynamic|affectionate dynamic|dynamic)|24\/7 agreement|sexual (preference|encounter|interest)|consensual preference for|captor\/prisoner|authority role-play|interest in consensual roleplay/i;

test('no private passage reaches the output', () => {
  const out = path.join(fs.mkdtempSync(path.join(os.tmpdir(), 'pw-')), 'dist');
  build({repoRoot: ROOT, outDir: out, commit: 'x', builtAt: 'y'});
  for (const f of fs.readdirSync(path.join(out, 'data')))
    assert.doesNotMatch(fs.readFileSync(path.join(out, 'data', f), 'utf8'), PRIVATE_MARKERS, f);
});
test('private blocks in other heading styles are removed', () => {
  for (const md of ['Private notes\n=====\nsecret\n# B\nkeep\n', '   ## Private x\nsecret\n## B\nkeep\n',
    '## A\n**Private preferences**\nsecret\n\n## B\nkeep\n', '## A\n<details><summary>Private bits</summary>\nsecret\n</details>\nkeep\n']) {
    const out = stripPrivate(md);
    assert.ok(!out.includes('secret'), md);
    assert.match(out, /keep/, md);
  }
});
test('html keeps only bare fold and emphasis tags', () => {
  assert.equal(sanitize('<details open ontoggle="x()"><b onmouseover="y()">t</b></details>'), '&lt;details open ontoggle="x()">&lt;b onmouseover="y()">t</b></details>');
  assert.equal(sanitize('<details open><summary>s</summary><br/></details>'), '<details open><summary>s</summary><br/></details>');
});
test('a blank line inside a table does not drop rows', () => {
  assert.equal(tables('| A |\n|---|\n| 1 |\n\n| 2 |\n')[0].rows.length, 2);
  assert.equal(tables('| A |\n|---|\n| 1 |\n\n| B |\n|---|\n| 3 |\n').length, 2);
  assert.ok(parseMoney(real()).some(t => t.rows.some(r => r[0] === 'PT-EQ')));
});
test('Current stats publishes the table and nothing after it', () => {
  const text = real().get('02_Phill_Stat_Sheet.md');
  assert.doesNotMatch(text, /39,682,228|396,822,280/);
  assert.match(text, /Convertible reserve/);
});
test('founder pay, vesting lines and signing status', () => {
  const p = parsePosts(real()), by = n => p.find(x => x.post === n);
  assert.ok(by('Founder Director').pay.some(x => /250,000/.test(x.value) && /compensation/i.test(x.label)));
  assert.ok(by('Operations & Risk Director').pay.some(x => /0\.80%/.test(x.value)));
  assert.ok(by('Operations & Risk Director').pay.some(x => x.label === 'Status' && /signed/i.test(x.value)));
  assert.ok(by('Founder Director').pay.some(x => x.label === 'Status' && /pending/i.test(x.value)));
});
test('catalogue notes describe items', () => {
  const r = parsePrices(real());
  assert.match(r.find(x => x.sku === 'GS-C01' && x.set === 'genesis').description, /permissioned access/);
});
test('glossary bullets reach the Order page', () => {
  const terms = parseOrder(new Map([['10_World_Glossary.md', '- **Team Team** — a party at the Order.\n**Token**: the Order hierarchy.\n']])).terms;
  assert.deepEqual(terms.map(t => t.term), ['Team Team', 'Token']);
});
test('invented levels are marked', () => {
  const c = parseCharacters(real());
  assert.equal(c.find(x => x.name === 'Morenaga').levelInvented, true);
  assert.equal(c.find(x => x.name === 'Jake Thayne').levelInvented, false);
});
