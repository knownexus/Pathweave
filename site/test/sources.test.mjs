import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import {stripPrivate, loadSources} from '../build/sources.mjs';
import {ROOT, MANIFEST} from './helpers.mjs';

const repo = files => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'pw-'));
  for (const [f, t] of Object.entries(files)) {
    const p = path.join(tmp, 'canons/ASCENDANT', f);
    fs.mkdirSync(path.dirname(p), {recursive: true});
    fs.writeFileSync(p, t);
  }
  return tmp;
};

test('removes private section and its children only', () => {
  const out = stripPrivate('## A\nk\n## Private preferences — 27 Oct\nsecret\n### child\nsecret2\n## B\nkeep\n');
  assert.ok(!out.includes('secret'));
  assert.match(out, /## B\nkeep/);
});
test('missing listed file names it', () =>
  assert.throws(() => loadSources(ROOT, {files: ['nope.md']}), /nope\.md/));
test('paths outside the canon are refused', () =>
  assert.throws(() => loadSources(ROOT, {files: ['../ROOT/x.md']}), /outside/));
test('a file left empty by stripping throws', () =>
  assert.throws(() => loadSources(repo({'a.md': '# Private notes\nx\n'}), {files: ['a.md']}), /a\.md/));
test('unlisted character sheet warns and is not loaded', () => {
  const tmp = repo({'character_sheets/current/New_Character_Sheet.md': '# N\n'});
  const {docs, warnings} = loadSources(tmp, {files: []});
  assert.equal(docs.size, 0);
  assert.match(warnings.join(), /New_Character_Sheet\.md/);
});
test('a root sheet with a current mirror is not reported', () => {
  const tmp = repo({'character_sheets/current/A_Character_Sheet.md': '# c\n', 'character_sheets/A_Character_Sheet.md': '# r\n'});
  assert.equal(loadSources(tmp, {files: ['character_sheets/current/A_Character_Sheet.md']}).warnings.length, 0);
});
test('cut removes the exact text and throws when it is missing', () => {
  const tmp = repo({'a.md': '# A\nkeep; hidden bit.\n'});
  const {docs} = loadSources(tmp, {files: ['a.md'], cut: [{file: 'a.md', text: '; hidden bit'}]});
  assert.equal(docs.get('a.md'), '# A\nkeep.\n');
  assert.throws(() => loadSources(tmp, {files: ['a.md'], cut: [{file: 'a.md', text: 'gone'}]}), /a\.md/);
});
test('only keeps the named sections', () => {
  const tmp = repo({'s.md': '# T\nno\n## Current stats\nyes\n### sub\nyes2\n## Other\nno\n'});
  const {docs} = loadSources(tmp, {files: ['s.md'], only: {'s.md': ['Current stats']}});
  assert.equal(docs.get('s.md'), '## Current stats\nyes\n### sub\nyes2\n');
  assert.throws(() => loadSources(tmp, {files: ['s.md'], only: {'s.md': ['Missing']}}), /Missing/);
});
test('real list: nothing forbidden, no private heading survives', () => {
  const {docs} = loadSources(ROOT, MANIFEST);
  for (const [f, text] of docs) {
    assert.doesNotMatch(f, /Primal_Hunter|ROOT|transcript|ledger|archive|Yes_No_Maybe|Journal|Character_Bible|^\.\./i);
    assert.doesNotMatch(text, /^#+ .*(private(?!-laborator)|preferences|intimacy|sexual)/im);
    assert.doesNotMatch(text, /private roleplay dynamic|deferential and submissive/i);
  }
  assert.doesNotMatch(docs.get('02_Phill_Stat_Sheet.md'), /conception/i);
});
