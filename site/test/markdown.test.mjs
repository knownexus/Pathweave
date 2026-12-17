import test from 'node:test';
import assert from 'node:assert/strict';
import {sections, tables, plain} from '../build/markdown.mjs';

const doc = '# A\r\n## B\r\n**Week 1 — X**\r\n\r\n| Day | Note |\r\n|---|---:|\r\n| Mon | a \\| b |\r\n';

test('tables: CRLF, escaped pipe, label, path', () => {
  const [t] = tables(doc);
  assert.deepEqual(t.headers, ['Day', 'Note']);
  assert.deepEqual(t.rows, [['Mon', 'a | b']]);
  assert.equal(t.label, 'Week 1 — X');
  assert.deepEqual(t.path, ['A', 'B']);
});
test('tables carry the prose directly under them', () => {
  const [t] = tables('## S\n| A |\n|---|\n| 1 |\n\nAll rings: bound.\n\n## T\nother\n');
  assert.equal(t.after, 'All rings: bound.');
});
test('plain', () => assert.equal(plain('**[\\[Name\\]](#x)** `y`'), '[Name] y'));
test('sections ignore # inside code fences', () =>
  assert.equal(sections('# A\n```\n# not\n```\n').length, 1));
