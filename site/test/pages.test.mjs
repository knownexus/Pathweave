import test from 'node:test';
import assert from 'node:assert/strict';
import {parseCharacters, parseRelationships} from '../build/records.mjs';
import {real} from './helpers.mjs';

test('source tags and provenance are left off character facts', () => {
  const c = parseCharacters(real()), by = n => c.find(x => x.name === n);
  assert.equal(by('Arnold').race, 'Human (C) — Level 349');
  assert.equal(by('Arnold').raceShort, 'Human (C)');
  assert.equal(by('Dina').raceShort, 'Dryad (C)');
  assert.equal(by('Morenaga').race, 'Minaga, Severed (C) — Level 349 (Unique Lifeform)');
  assert.equal(by('Phill').raceShort, '[Eidolon of Unbound Becoming]');
  assert.equal(by('Arnold').levelInvented, true);
  assert.doesNotMatch(c.map(x => `${x.race} ${x.about}`).join(' '), /\[(I|C|S)[\]\s,;-]|\(owner/);
});
test('the Who line gives each character a short summary', () => {
  const c = parseCharacters(real()), by = n => c.find(x => x.name === n);
  assert.equal(by('Maja').summary, "Caleb's wife and Adam's mother");
  assert.equal(by('Brynja').summary, "Valhal's Master of Production, oversees standardised equipment production and quality");
  assert.ok(c.filter(x => x.summary).length >= 45);
});
test('relationship entries are sorted into reading notes, bonds and dated updates', () => {
  const r = parseRelationships(new Map([['03_Relationship_Map.md', [
    '## CURRENT RELATIONSHIP INTERPRETATION AND IDENTITY LOCK', 'rules',
    '## Phill & Mira (Mirael Fen) — the central relationship', 'a',
    '## Current Phill ↔ Umbra — ALT-CANON-20261115-139 owner-promoted continuation', 'b',
    '## Currentization — (ALT-SYNC-20261112-115; sources TX-ASC-20261112-022 (CAP 000117), callbacks 210–216)', 'c',
    '## Currentization — ALT-SYNC-20261109-102: Phill and Umbra engaged', 'd',
  ].join('\n')]]));
  assert.deepEqual(r.map(x => [x.kind, x.title, x.note, x.date]), [
    ['rules', 'How to read this map', '', null],
    ['bond', 'Phill & Mira', 'the central relationship', null],
    ['bond', 'Phill ↔ Umbra', '', null],
    ['update', 'c', '', '2026-11-12'],
    ['update', 'Phill and Umbra engaged', '', '2026-11-09'],
  ]);
});
test('class and profession are untagged, and a summary does not repeat the name', () => {
  const c = parseCharacters(real()), by = n => c.find(x => x.name === n);
  assert.doesNotMatch(c.map(x => `${x.class} ${x.profession}`).join(' '), /\[(I|C|S)[\]\s,;-]/);
  assert.match(by('Arnold').summary, /^Head of R&D/);
  assert.match(by('Jake Thayne').summary, /^The Malefic Viper's Chosen/);
  assert.match(by('Mira').summary, /^Wood elf/);
});
test('a dated update takes its name from what it says', () => {
  const [a, b] = parseRelationships(new Map([['03_Relationship_Map.md', [
    '## Currentization — ALT-SYNC-20261201-172', '- **Phill & Mira:** shared a long quiet walk through the gardens and talked about the house they might build.',
    '## ASCENDANT family and introductions — ALT-SYNC-20261018-020', 'x',
  ].join('\n')]]));
  assert.match(a.title, /^Phill & Mira: shared a long quiet walk/);
  assert.ok(a.title.length <= 90 && a.title.endsWith('…'));
  assert.equal(b.title, 'family and introductions'.replace(/^f/, 'F'));
});
test('a summary does not start with "who is" once the name is gone', () => {
  assert.match(parseCharacters(real()).find(x => x.name === 'Eve').summary, /^Nevermore herself/);
});
