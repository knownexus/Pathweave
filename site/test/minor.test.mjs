import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import {parseTitles, parsePosts} from '../build/people.mjs';
import {build} from '../build/build.mjs';
import {safeDecode} from '../web/query.mjs';
import {real, ROOT, MANIFEST} from './helpers.mjs';

test('each title appears once, and catch-all rows are not titles', () => {
  const t = parseTitles(real()), names = t.map(x => x.name);
  assert.equal(names.length, new Set(names).size);
  assert.ok(!names.includes('Others'));
  assert.ok(names.includes('[Godslayer]'));
});
test('open items are not spread across everyone a section or list mentions', () => {
  const posts = parsePosts(real()), work = n => posts.find(p => p.post === n).work.map(w => w.text);
  assert.ok(work('People').some(t => /Art leads/.test(t)));
  assert.ok(!work('People').some(t => /private rest spaces/.test(t)));
  for (const p of posts) assert.ok(!p.work.some(w => /signed contractual equity grants/.test(w.text)), p.post);
});
test('a file the pages read but publish.json does not list fails the build', () => {
  const gone = 'vex_inc/04_COMPENSATION_AND_OWNERSHIP.md';
  const manifest = {...MANIFEST, files: MANIFEST.files.filter(f => f !== gone),
    cut: MANIFEST.cut.filter(c => c.file !== gone)};
  const out = path.join(fs.mkdtempSync(path.join(os.tmpdir(), 'pw-')), 'dist');
  assert.throws(() => build({repoRoot: ROOT, outDir: out, commit: 'x', builtAt: 'y', manifest}), /04_COMPENSATION/);
  assert.ok(!fs.existsSync(out));
});
test('a malformed address does not throw', () => {
  assert.equal(safeDecode('Art%20x'), 'Art x');
  assert.equal(safeDecode('50%'), '50%');
});
test('a newer push does not cancel a deploy partway', () => {
  assert.match(fs.readFileSync(new URL('../../.github/workflows/site.yml', import.meta.url), 'utf8'), /cancel-in-progress: false/);
});
