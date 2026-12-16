import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import {build} from '../build/build.mjs';
import {ROOT, MANIFEST} from './helpers.mjs';

const tmp = () => fs.mkdtempSync(path.join(os.tmpdir(), 'pw-'));
const readAll = dir => fs.readdirSync(dir, {recursive: true}).map(f => path.join(dir, f))
  .filter(f => fs.statSync(f).isFile()).map(f => fs.readFileSync(f, 'utf8')).join('\n');

test('build output', () => {
  const out = path.join(tmp(), 'dist');
  build({repoRoot: ROOT, outDir: out, commit: 'abc', builtAt: '2026-12-16'});
  const data = readAll(path.join(out, 'data'));
  assert.doesNotMatch(data, /<h\d[^>]*>[^<]*(Private preferences|private hopes)/i);
  assert.doesNotMatch(data, /private roleplay dynamic|deferential and submissive/i);
  assert.doesNotMatch(data, /It was just another boring Monday morning/);
  assert.doesNotMatch(data, /conception attempt: |LOC-villys-divine-realm"/);
  const sheets = JSON.parse(fs.readFileSync(path.join(out, 'data/sheets.json'), 'utf8'));
  assert.deepEqual(Object.keys(sheets).sort(), MANIFEST.files.filter(f => f.endsWith('.md')).sort());
  const html = Object.values(sheets).join('');
  assert.doesNotMatch(html, /href="(?!#\/sheet\/|https?:)/);
  assert.doesNotMatch(html, /<img/);
  assert.ok(fs.existsSync(path.join(out, 'index.html')));
});
test('a failing parser leaves no output', () => {
  const repo = tmp(), out = path.join(repo, 'dist');
  fs.mkdirSync(path.join(repo, 'canons/ASCENDANT/genesis'), {recursive: true});
  fs.writeFileSync(path.join(repo, 'canons/ASCENDANT/genesis/15_Genesis_Product_Quick_Reference.md'), '## Odd\n| A | B |\n|---|---|\n| 1 | 2 |\n');
  assert.throws(() => build({repoRoot: repo, outDir: out, commit: 'x', builtAt: 'y',
    manifest: {files: ['genesis/15_Genesis_Product_Quick_Reference.md']}}), /unknown table/);
  assert.ok(!fs.existsSync(out));
});
