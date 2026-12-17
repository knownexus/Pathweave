import {sections, tables, plain} from './markdown.mjs';
import {extractSkills} from '../../control/tools/extract_skills.mjs';

const POSTS = 'vex_inc/03_EXECUTIVE_POSITIONS_AND_RESPONSIBILITIES.md', BOARD = 'vex_inc/02_BOARD_AND_GOVERNANCE.md';
const PAY = 'vex_inc/04_COMPENSATION_AND_OWNERSHIP.md', OPEN = 'vex_inc/08_OPEN_CORPORATE_ITEMS.md', VANGUARD = 'vex_inc/10_PROJECT_VANGUARD.md';
const CLASSES = 'court_of_shadows/03_Classes_and_Lecturers.md', OFFICIALS = 'court_of_shadows/04_Senior_Officials_and_Administration.md';
const TITLES = 'skill_sheets/Phill_Titles_Reference.md', SKILLS = 'skill_sheets/Phill_Skills_Reference.md';

export const INPUTS = [POSTS, BOARD, PAY, OPEN, VANGUARD, CLASSES, OFFICIALS, TITLES, SKILLS];

const bare = s => s.replace(/^\[(.*)\]$/, '$1');
export const slug = s => s.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const need = (list, file) => { if (!list.length) throw new Error(`${file}: nothing found`); return list; };
// Words that tie an open item to a post, besides the holder's name.
const WORK = {Finance: ['Finance Executive'], Operations: ['Operations executive'], People: ['rest area'],
  Commercial: ['Commercial', 'Nevermore partnership'], Marketing: ['Marketing'], 'Research & Development': ['R&D', 'Project One'],
  Production: ['Production', 'Vanguard'], 'Security & Risk': ['Security'], Strategy: ['Strategy']};

const bullets = body => body.split('\n').filter(l => /^\s*- /.test(l)).map(l => l.replace(/^\s*- /, ''));
const paragraphs = body => body.split(/\n\s*\n|\n(?=\s*- )/).map(p => p.replace(/^\s*- /, '').trim()).filter(Boolean);

function payFor(docs, name) {
  if (!name) return [];
  const re = new RegExp(`^${name.split('/')[0]}\\b`);
  const own = h => re.test(h) || (name === 'Phill' && /Founder Director compensation/i.test(h));
  return sections(docs.get(PAY) ?? '').filter(s => own(s.heading)).flatMap(s => [...status(s), ...bullets(s.body).flatMap(line => {
    if (!/\*\*.*\d.*\*\*/.test(line)) return [];
    const m = /^([^:*]{3,60}):\s*(.+)$/.exec(line);
    const value = text => plain(text).replace(/\.$/, '');
    if (m) return [{label: plain(m[1]), value: value(m[2])}];
    if (/budget/i.test(line)) return [{label: 'Company budget', value: value(/\*\*(.+?)\*\*/.exec(line)[1])}];
    return /^(Remaining|Twenty|Contractual|Vesting)/i.test(plain(line)) ? [{label: 'Vesting', value: value(line)}] : [];
  })]);
}

// Whether the terms above are signed, as far as the register says.
function status(s) {
  const value = /NOT signed/i.test(s.heading) ? 'Not signed'
    : /pending/i.test(s.heading) ? 'Agreed, documentation pending'
    : bullets(s.body).some(l => /^Signed( agreement)?\.$/i.test(l.trim())) ? 'Signed' : null;
  return value ? [{label: 'Status', value}] : [];
}

const word = words => new RegExp(`(?<![\\w])(${words.map(w => w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('|')})(?![\\w])`);

function workFor(docs, post, holder, everyone) {
  const key = Object.keys(WORK).find(k => post === k || post.startsWith(`${k} `));
  const words = [...(WORK[key] ?? []), ...(holder ? [holder.split('/')[0]] : [])];
  if (!words.length) return [];
  const re = word(words);
  // A paragraph naming most of the company is a company-wide note, not one post's work.
  const companyWide = p => everyone.filter(n => word([n]).test(p)).length >= 5;
  const out = sections(docs.get(OPEN) ?? '').flatMap(s => paragraphs(s.body)
    // A matching heading brings in its opening line; the rest must match on their own.
    .filter((p, i) => !companyWide(p) && (re.test(p) || (i === 0 && re.test(s.heading))))
    .map(p => ({text: `${s.heading}: ${plain(p)}`, source: {file: OPEN, heading: s.heading}})));
  if (key === 'Production') {
    const status = sections(docs.get(VANGUARD) ?? '').find(s => s.heading === 'Current status');
    if (status) out.unshift({text: `Project Vanguard: ${plain(status.body)}`, source: {file: VANGUARD, heading: status.heading}});
  }
  return out;
}

export function parsePosts(docs) {
  const out = [];
  const everyone = [...new Set([
    ...[...(docs.get(POSTS) ?? '').matchAll(/^\*\*Current (?:holder|dedicated executive):\*\*\s*([A-Z]\w+)/gm)].map(m => m[1]),
    ...[...(docs.get(BOARD) ?? '').matchAll(/^### .+ — ([A-Z]\w+)/gm)].map(m => m[1]),
  ])].filter(n => !/^vacant$/i.test(n));
  const add = (org, post, holder, status, note, rest, file, heading) => out.push({
    id: slug(`${org === 'Vex Inc board' ? 'board ' : ''}${post}`), org, post, holder, status, note,
    offered: status === 'offer pending', ...rest, source: {file, heading},
  });
  for (const s of sections(docs.get(POSTS) ?? '').filter(s => s.level === 2)) {
    const line = s.body.split('\n').find(l => /^\*\*Current (holder|dedicated executive):\*\*/.test(l));
    if (!line) {
      if (/\*\*Current[^*]*(holder|executive)/i.test(s.body)) throw new Error(`${POSTS}: cannot read the holder line under "${s.heading}"`);
      continue;
    }
    const after = plain(line.replace(/^\*\*[^*]+\*\*/, ''));
    const name = after.split(/ —|\.(?:\s|$)/)[0].trim();
    const vacant = /^vacant$/i.test(name), offered = vacant && /offer pending/i.test(line);
    const offeree = offered ? /Offer pending[^:]*:\s*([A-Z][\w/]+)/.exec(after)?.[1] : null;
    const lines = s.body.split('\n');
    const scope = lines.findIndex(l => /^Established.*(scope|authority).*:\s*$/i.test(l));
    const responsibilities = [];
    for (let i = scope + 1; scope >= 0 && i < lines.length; i++) {
      if (/^- /.test(lines[i])) responsibilities.push(plain(lines[i].slice(2)).replace(/[;.]$/, ''));
      else if (lines[i].trim()) break;
    }
    const description = paragraphs(s.body).filter(p => !/^\*\*Current|^Established/.test(p))
      .map(plain).filter(p => !responsibilities.includes(p.replace(/[;.]$/, ''))).join('\n\n');
    const holder = vacant ? null : name;
    add('Vex Inc executive', s.heading, holder, offered ? 'offer pending' : vacant ? 'vacant' : 'held', plain(line),
      {description, responsibilities, pay: payFor(docs, holder ?? offeree), work: workFor(docs, s.heading, holder ?? offeree, everyone)}, POSTS, s.heading);
  }
  const board = sections(docs.get(BOARD) ?? '').filter(s => s.level === 3 && s.path.includes('Five-seat board design'));
  for (const s of board) {
    const [post, name] = s.heading.split(' — ');
    if (!name) throw new Error(`${BOARD}: cannot read board seat "${s.heading}"`);
    const vacant = /^vacant$/i.test(name);
    add('Vex Inc board', post, vacant ? null : name, vacant ? 'vacant' : 'held', s.heading,
      {description: plain(s.body), responsibilities: [], pay: payFor(docs, vacant ? null : name), work: []}, BOARD, s.heading);
  }
  if (docs.has(POSTS)) need(out, POSTS);
  return out;
}

export function parseStaff(docs) {
  const out = [];
  for (const [org, file] of [['Academy', CLASSES], ['Court', OFFICIALS]]) {
    if (!docs.has(file)) continue;
    const before = out.length;
    for (const t of tables(docs.get(file))) {
      const at = names => t.headers.findIndex(h => names.includes(h));
      const name = at(['Name', 'Master', 'Provisional name']);
      const post = at(['Post', 'Discipline', 'Role', 'Role in play', 'Provisional portfolio']);
      if (name < 0 || post < 0) continue;
      for (const row of t.rows) {
        const [, who, aside] = /^(.*?)\s*(?:\((.*)\))?$/.exec(plain(row[name]));
        if (!who || /unnamed/i.test(plain(row[name]))) continue;
        const rest = t.headers.map((h, i) => i === name || i === post || !row[i] ? null : `${h}: ${plain(row[i])}`).filter(Boolean);
        const provisional = !/no longer provisional/i.test(row[name]) && (/PROVISIONAL-NAME/.test(t.heading) || t.headers[name] === 'Provisional name');
        out.push({org, name: who, post: plain(row[post]), note: [aside, ...rest].filter(Boolean).join('; '), provisional, source: {file, heading: t.heading}});
      }
    }
    if (out.length === before) throw new Error(`${file}: no staff found`);
  }
  return out;
}

export function parseTitles(docs) {
  if (!docs.has(TITLES)) return [];
  const text = docs.get(TITLES), bodies = new Map(sections(text).map(s => [bare(s.heading),
    s.body.replace(/<!--[\s\S]*?-->/g, '').replace(/<summary>[\s\S]*?<\/summary>/g, '').replace(/<\/?details[^>]*>/g, '').trim()]));
  const rows = need(tables(text).filter(t => t.headers[0] === 'Title' && t.headers[1] === 'Effect').flatMap(t => t.rows.map(r => ({
    name: plain(r[0]), effect: plain(r[1]), earned: plain(r[2] ?? ''), detail: bodies.get(bare(plain(r[0]))) || null,
    source: {file: TITLES, heading: t.heading},
  }))), TITLES);
  // The summary table comes first, so it wins over later repeats. An "Others" row is a pointer, not a title.
  const seen = new Map();
  for (const r of rows) if (!/^others?$/i.test(r.name) && !seen.has(r.name)) seen.set(r.name, r);
  return [...seen.values()];
}

export function parseSkills(docs) {
  if (!docs.has(SKILLS)) return [];
  return need(extractSkills(docs.get(SKILLS), SKILLS).skills, SKILLS)
    .map(s => ({...s, source: {file: SKILLS, heading: s.section}}));
}
