import YAML from 'yaml';
import {sections, tables, plain} from './markdown.mjs';

const STAT = '02_Phill_Stat_Sheet.md', MAP = '03_Relationship_Map.md', GLOSSARY = '10_World_Glossary.md';
const GODS = 'character_sheets/system_profiles/Gods_and_Entities_System_Profile.md';
const PERSONAS = 'character_sheets/covers/00_ORDER_PERSONAS.md';
const STANDARDS = 'reference/academy/Order_Academy_Academic_Standards.md';
const MONEY = [['Personal', 'finances/00_PERSONAL_TREASURY.md'], ['Genesis', 'finances/11_GENESIS_HOLDINGS.md']];
const ORDER = /Malefic (Viper|Order)|\bthe Order\b/;
export const INPUTS = [STAT, MAP, GLOSSARY, GODS, PERSONAS, STANDARDS, ...MONEY.map(m => m[1])];
const ROOT_LOCATION = 'LOC-order-of-the-malefic-viper';

const RENAME = {'Morenaga Manynaga': 'Morenaga', 'Nevermore Eve': 'Eve', 'Goddess Artemis': 'Artemis'};
const ALIASES = {'Jake Thayne': ['Jake'], 'Caleb Thayne': ['Caleb'], 'Aeon Clok': ['Aeon'], Eve: ['Eve/Nevermore', 'Nevermore'],
  Morenaga: ['Manynaga'], Villy: ['Vilastromoz'], Artemis: ['Goddess Artemis'], 'Miranda Wells': ['Miranda']};
const nameOf = file => {
  const n = file.split('/').pop().replace(/_(Character_Sheet|System_Profile)\.md$/, '').replace(/_/g, ' ');
  return RENAME[n] ?? n;
};

// Sheets carry source tags ([I], [C 9.72]) and "(owner ...)" notes that mean nothing to a reader.
const untag = s => s.replace(/\s*\[(?:I|C|S|V|A|B)(?=[\s;,\]-])[^\]]*\]/g, '').replace(/\s*\(owner\b[^)]*\)/g, '').replace(/\s+([).,;])/g, '$1').trim();

function about(text) {
  const line = text.split('\n').find(l => /^- \*\*Who:\*\*/.test(l));
  if (!line) return {about: null, summary: null};
  const full = untag(plain(line.replace(/^- \*\*Who:\*\*/, ''))).replace(/\s*Vex \p{Extended_Pictographic}\S*\.?/u, '');
  const first = full.split(/;\s|\.(?:\s|$)/)[0].replace(/\s*\((?:she|he|they)\/\w+\)/, '');
  return {about: full, summary: first.length > 110 ? `${first.slice(0, 107).replace(/\s+\S*$/, '')}…` : first};
}

// The line under a name should not start by saying the name again.
function withoutName(text, name) {
  const rest = text.replace(new RegExp(`^${name.replace(/[^\w ]/g, '')}(?:\\s*\\([^)]*\\))?,\\s*`), '');
  const said = rest.replace(/^who is /i, '');
  return said.charAt(0).toUpperCase() + said.slice(1);
}

const blank = () => ({level: null, grade: null, race: null, class: null, profession: null,
  attributes: [], resources: [], invented: false, levelInvented: false, statsNote: null});

function profileStats(text) {
  const out = blank();
  for (const t of tables(text)) {
    if (t.headers[0] === 'Field') {
      for (const [field, value] of t.rows.map(r => r.map(plain))) {
        if (field === 'Race') {
          out.race = value;
          out.level = /Level\s*\**\s*([\d,]+)/.exec(value)?.[1] ?? null;
          out.levelInvented = /\[I[\]\s,]/.test(value) || /Levels.*\[I\]/.test(t.heading);
          out.grade = /\(([A-GS])(?:-grade)?\)/.exec(value)?.[1] ?? null;
        }
        if (field === 'Class') out.class = value;
        if (field === 'Profession') out.profession = value;
      }
    } else if (t.headers[0] === 'Attribute') {
      const col = t.headers.findIndex(h => /Now|^Value/.test(plain(h)));
      if (col < 0) throw new Error(`cannot tell which column of "${t.heading}" is current`);
      out.attributes = t.rows.map(r => ({name: plain(r[0]), value: plain(r[col])})).filter(a => !/total|free points/i.test(a.name));
      if (/\[I\]/.test(t.heading)) out.invented = true;
    } else if (t.headers[1] === 'Health' && t.headers[2] === 'Mana') {
      const max = t.rows.find(r => /Maximum/.test(r[0]));
      if (max) out.resources = ['Health', 'Mana', 'Stamina'].map((name, i) => ({name, value: plain(max[i + 1])}));
    }
  }
  return out;
}

function phillStats(text) {
  const t = tables(text).find(t => t.heading === 'Current stats');
  if (!t) throw new Error(`${STAT}: no table under "Current stats"`);
  const out = blank(), attribute = /^(Strength|Agility|Endurance|Vitality|Toughness|Wisdom|Intelligence|Perception|Willpower)$/;
  out.extra = [];
  for (const [stat, value] of t.rows.map(r => r.map(plain))) {
    const key = stat.toLowerCase();
    if (['level', 'grade', 'race', 'class', 'profession'].includes(key)) out[key] = value;
    else if (attribute.test(stat)) out.attributes.push({name: stat, value});
    else if (stat === 'Health') out.resources.push({name: stat, value});
    else out.extra.push({name: stat, value});
  }
  return out;
}

export function parseCharacters(docs) {
  const people = new Map(), covers = [];
  const files = [...docs.keys()].filter(f => f.startsWith('character_sheets/'));
  const get = name => people.get(name) ?? people.set(name, {name, kind: 'character', file: null, profile: null, aliases: ALIASES[name] ?? [], ...blank()}).get(name);
  // Root sheets first, so a current mirror overrides them.
  for (const f of files.filter(f => f.endsWith('_Character_Sheet.md')).sort((a, b) => a.includes('/current/') - b.includes('/current/')))
    get(nameOf(f)).file = f;
  for (const f of files.filter(f => f.endsWith('_System_Profile.md') && f !== GODS)) {
    const c = get(nameOf(f));
    c.profile = f;
    c.file ??= f;
    Object.assign(c, profileStats(docs.get(f)));
  }
  for (const s of sections(docs.get(GODS) ?? '').filter(s => s.level === 2)) {
    const name = s.heading.replace(/\s*\(.*\)$/, ''), c = get(name);
    c.profile = GODS;
    c.file ??= GODS;
    c.grade = 'God';
    c.statsNote = 'No stats or levels recorded: gods get no invented numbers.';
  }
  if (docs.has(STAT) && people.has('Phill')) Object.assign(people.get('Phill'), phillStats(docs.get(STAT)));
  for (const c of people.values()) {
    Object.assign(c, about(c.file && c.file !== GODS ? docs.get(c.file) : ''));
    for (const k of ['race', 'class', 'profession']) c[k] &&= untag(c[k]);
    if (c.summary) c.summary = withoutName(c.summary, c.name);
    c.raceShort = c.race?.split(/\s+—\s|:\s|\.\s*Level/)[0] ?? null;
  }
  for (const f of files) {
    const m = /covers\/(\w+)_cover_of_(\w+)\.md$/.exec(f);
    if (m) covers.push({name: m[1], of: m[2].replace(/_/g, ' '), kind: 'cover', file: f});
  }
  return [...[...people.values()].sort((a, b) => a.name.localeCompare(b.name)), ...covers];
}

// An untitled log entry is named by the start of its first line.
function opening(body) {
  const line = body.split('\n').map(l => plain(l.replace(/^\s*(?:[-*>]|#+|\d+\.)\s+/, '')).trim()).find(l => l && !/^[|<-]/.test(l)) ?? '';
  return line.length > 90 ? `${line.slice(0, 89).replace(/\s+\S*$/, '')}…` : line;
}

// The map mixes standing profiles with dated sync logs; the page shows them apart.
function describe(heading, body) {
  if (/CURRENT RELATIONSHIP INTERPRETATION/i.test(heading)) return {kind: 'rules', title: 'How to read this map', note: '', date: null};
  const id = /(?:SYNC|CP|CANON)-(\d{4})(\d\d)(\d\d)-\d+/.exec(heading);
  if (!id || /^Current Phill/.test(heading)) {
    const [, name, aside, note] = /^(.*?)(?:\s+\(([^)]*)\)[^—]*)?(?:\s+—\s+(.*))?$/.exec(heading.replace(/^Current /, ''));
    return {kind: 'bond', title: name, note: id ? '' : note ?? aside ?? '', date: null};
  }
  const title = heading
    .replace(/\((?:[^()]|\([^()]*\))*(?:ALT-|TX-|CAP|callback)(?:[^()]|\([^()]*\))*\)/g, '')
    .replace(/(?:ALT-)?(?:SYNC|CP)-\d{8}-\d+/g, '')
    .replace(/^\s*(?:Currentization|(?:ASCENDANT |ALT |Live )?(?:Current )?Relationships?(?: (?:updates?|Continuation|Currentization|Sync|Merge|Architecture))?)\b/i, '')
    .replace(/^[\s—:,-]+|[\s—:,-]+$/g, '').replace(/^(?:ASCENDANT|ALT)\s+/, '').trim();
  const named = title && title.charAt(0).toUpperCase() + title.slice(1);
  return {kind: 'update', title: named || opening(body) || 'Update', note: '', date: `${id[1]}-${id[2]}-${id[3]}`};
}

export function parseRelationships(docs) {
  if (!docs.has(MAP)) return [];
  const out = [];
  let current = null;
  for (const s of sections(docs.get(MAP))) {
    if (s.level === 2) out.push(current = {heading: s.heading, body: s.body, pinned: /CURRENT RELATIONSHIP INTERPRETATION/i.test(s.heading), source: {file: MAP, heading: s.heading}});
    else if (s.level > 2 && current) current.body += `\n\n${'#'.repeat(s.level)} ${s.heading}\n${s.body}`;
    else current = null;
  }
  if (!out.length) throw new Error(`${MAP}: no relationship sections found`);
  for (const r of out) Object.assign(r, describe(r.heading, r.body));
  return out.sort((a, b) => b.pinned - a.pinned);
}

export function parseMoney(docs) {
  return MONEY.filter(([, file]) => docs.has(file)).flatMap(([account, file]) => {
    const found = tables(docs.get(file)).map(t => ({account, heading: t.heading, headers: t.headers.map(plain),
      rows: t.rows.map(r => r.map(plain)), source: {file, heading: t.heading}}));
    if (!found.length) throw new Error(`${file}: no account tables found`);
    return found;
  });
}

export function parseOrder(docs) {
  let locations = [];
  if (docs.has('registry/locations.yaml')) {
    const all = YAML.parse(docs.get('registry/locations.yaml')).locations;
    const inside = new Set([ROOT_LOCATION]);
    for (let grew = true; grew;) {
      grew = false;
      for (const l of all) if (inside.has(l.parent) && !inside.has(l.id)) { inside.add(l.id); grew = true; }
    }
    locations = all.filter(l => inside.has(l.id)).map(({id, name, parent, kind, status, note}) =>
      ({id, name, parent: parent ?? null, kind, status, note: note ?? null}));
    if (!locations.length) throw new Error('registry/locations.yaml: the Order has no locations');
  }
  const personas = tables(docs.get(PERSONAS) ?? '').filter(t => t.headers[0] === 'Persona')
    .flatMap(t => t.rows.map(r => ({persona: plain(r[0]), wornBy: plain(r[1])})));
  if (docs.has(PERSONAS) && !personas.length) throw new Error(`${PERSONAS}: no personas found`);
  const terms = (docs.get(GLOSSARY) ?? '').split('\n').flatMap(line => {
    const m = /^(?:[-*] )?\*\*(.+?)\*\*\s*(?:—|:)\s*(.+)$/.exec(line);
    return m && ORDER.test(line) ? [{term: plain(m[1]), text: plain(m[2])}] : [];
  });
  const people = parseCharacters(docs).filter(c => c.kind === 'character' && c.file && ORDER.test(docs.get(c.file)))
    .map(c => c.name);
  return {locations, personas, terms, people, standards: docs.has(STANDARDS) ? STANDARDS : null};
}
