import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import {skillDetail} from '../web/query.mjs';
import {build} from '../build/build.mjs';
import {ROOT} from './helpers.mjs';

test('a full skill description shows every part, labelled and escaped', () => {
  const html = skillDetail({summary: 'Short.', description: 'Cuts <things>.', limits: 'once only.', cost: null,
    details: [{label: 'Signature combinations', text: 'A + B'}, {label: null, text: 'Loose note'}],
    aspects: [{name: 'Desolation', tagline: 'cut any relationship', description: 'Severs.', limits: 'must be real.'}]});
  assert.match(html, /<p>Cuts &lt;things&gt;\.<\/p>/);
  assert.match(html, /<h3>Limits<\/h3><p>Once only\.<\/p>/);
  assert.match(html, /<h3>Signature combinations<\/h3><p>A \+ B<\/p>/);
  assert.match(html, /<h3>Desolation<\/h3><p class="dim">Cut any relationship<\/p><p>Severs\.<\/p><p><b>Limits:<\/b> Must be real\.<\/p>/);
  assert.doesNotMatch(html, /Cost/);
});
test('a skill with nothing but a summary still has a description', () => {
  assert.equal(skillDetail({summary: 'Only this.', description: null, limits: null, cost: null, details: [], aspects: []}), '<p>Only this.</p>');
});
test('title text is published as formatted HTML', () => {
  const out = path.join(fs.mkdtempSync(path.join(os.tmpdir(), 'pw-')), 'dist');
  build({repoRoot: ROOT, outDir: out, commit: 'x', builtAt: 'y'});
  const titles = JSON.parse(fs.readFileSync(path.join(out, 'data/titles.json'), 'utf8'));
  const t = titles.find(x => x.name === 'The One Who Freed the System');
  assert.match(t.detail, /<strong>Effect:<\/strong>/);
  assert.match(t.detail, /<em>/);
  assert.doesNotMatch(titles.map(x => x.detail ?? '').join(''), /\*\*/);
});
test('the summary leads, and each bracketed combination gets its own line', () => {
  const html = skillDetail({summary: 'Every fight.', description: null, limits: null, cost: null, aspects: [],
    details: [{label: 'Signature combinations', text: '[A + B]: cuts. [C + D]: ends. Then [E] applies.'}]});
  assert.equal(html, '<p>Every fight.</p><h3>Signature combinations</h3><p>[A + B]: cuts.</p><p>[C + D]: ends. Then [E] applies.</p>');
});
