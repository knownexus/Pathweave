// Builds canons/ASCENDANT/data/skills.json from the skills reference. Text is copied, never reworded.
// Run: node control/tools/extract_skills.mjs
import {readFileSync, writeFileSync, mkdirSync} from 'node:fs';
import {pathToFileURL} from 'node:url';

const SOURCE = 'canons/ASCENDANT/skill_sheets/Phill_Skills_Reference.md';
const OUTPUT = 'canons/ASCENDANT/data/skills.json';

const clean = s => s.replace(/\[((?:\\.|[^\]\\])*)\]\([^)]*\)/g, '$1').replace(/\\([[\]])/g, '$1')
  .replace(/\*\*|`/g, '').replace(/(^|\W)\*(\S(?:.*?\S)?)\*(?=\W|$)/g, '$1$2').trim();

// "- **Label:** text" or "- **Label** (note): text"; a bullet without a bold label has no label.
function bullet(line) {
  const m = /^- \*\*(.+?)\*\*:?\s*(.*)$/.exec(line);
  if (m && (m[1].endsWith(':') || /^- \*\*.+?\*\*:/.test(line))) return {label: clean(m[1].replace(/:$/, '')), text: clean(m[2])};
  return {label: null, text: clean(line.slice(2))};
}

function record(name, heading, path, line, extra) {
  return {name, rarity: null, rarityNote: null, track: null, status: 'current', section: heading,
    summary: null, description: null, limits: null, cost: null, details: [], aspects: [], source: {path, line}, ...extra};
}

function addBullet(skill, line) {
  const {label, text} = bullet(line);
  const qualified = /^(Does|Limits) (\(.+\))$/.exec(label ?? '');
  if (qualified) {
    const key = qualified[1] === 'Does' ? 'description' : 'limits';
    skill[key] = [skill[key], qualified[2] + ' ' + text].filter(Boolean).join('\n');
    return;
  }
  const field = label === 'Does' ? 'description' : label === 'Limits' ? 'limits' : label === 'Cost' || label === 'Price' ? 'cost' : null;
  if (field && !skill[field]) skill[field] = text;
  else skill.details.push({label, text});
}

function aspect(line) {
  const m = /^- \*\*(.+?)\*\* \(\*(.+?)\*\):\s*(.*)$/.exec(line);
  if (!m) return null;
  const [description, limits] = m[3].split(/\s*\*\*Limits:\*\*\s*/);
  return {name: clean(m[1]), tagline: clean(m[2]), description: clean(description), limits: limits ? clean(limits) : null};
}

export function extractSkills(text, path) {
  const lines = text.replace(/\r/g, '').split('\n');
  const skills = [], replaced = [];
  let section = '', historical = false, skill = null;
  for (let i = 0; i < lines.length; i++) {
    const line = lines[i];
    const absolute = /^### \d+\. \[(.+?)\] — Absolute (\w+)/.exec(line);
    const former = /^#### Former skill: \[(.+?)\]/.exec(line);
    const heading = /^(#{2,3}) (.+)$/.exec(line);
    if (absolute) {
      skill = record(absolute[1], section, path, i + 1, {rarity: 'Absolute', track: absolute[2]});
      skills.push(skill);
    } else if (former) {
      skill = record(former[1], section, path, i + 1, {status: 'former'});
      skills.push(skill);
    } else if (heading) {
      skill = null;
      if (heading[1] === '##') { section = clean(heading[2]); historical = false; }
      // A heading is a skill when a skill block follows it before the next heading.
      let j = i + 1;
      while (j < lines.length && !/^#{2,4} /.test(lines[j]) && !lines[j].includes('<!--skill-fold-->')) j++;
      if (lines[j]?.includes('<!--skill-fold-->')) {
        skill = record(clean(heading[2]).replace(/^\[(.*)\]$/, '$1'), section, path, i + 1, {status: historical ? 'historical' : 'current'});
        skills.push(skill);
      }
    } else if (/^\*Historical lineage/.test(line)) historical = true;
    else if (skill) {
      const rarity = /\*\*Rarity:\*\*\s*(.+)$/.exec(line);
      const summary = /^\*(?!\*)(.+)\*$/.exec(line);
      if (rarity) {
        const [value, ...rest] = rarity[1].split(/\s+·\s+|\s+\(/);
        skill.rarity = clean(value);
        skill.rarityNote = rest.length ? clean(rarity[1]) : null;
      } else if (summary && !skill.summary) skill.summary = clean(summary[1]);
      else if (line.includes('<summary>')) {
        const folded = /<summary>(.+?) \(click/.exec(line)?.[1].split(' · ')[1];
        if (folded) skill.track = clean(folded.split(' (')[0]);
      } else if (skill.rarity === 'Absolute' && aspect(line)) skill.aspects.push(aspect(line));
      else if (line.startsWith('- ')) addBullet(skill, line);
      else if (line.startsWith('**Signature combinations:**')) skill.details.push({label: 'Signature combinations', text: clean(line.replace(/^\*\*.+?\*\*/, ''))});
    } else if (section === 'History of skill changes' && line.startsWith('|') && !/^\|[\s|:-]+$/.test(line)) {
      const [when, old, became, track] = line.split('|').slice(1, -1).map(clean);
      if (when !== 'When') replaced.push({when, old, became, track});
    }
  }
  return {skills, replaced};
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const data = extractSkills(readFileSync(SOURCE, 'utf8'), SOURCE);
  mkdirSync('canons/ASCENDANT/data', {recursive: true});
  writeFileSync(OUTPUT, JSON.stringify({schema: 'pathweave-skills/v1', canon: 'ASCENDANT', generatedBy: 'control/tools/extract_skills.mjs',
    source: SOURCE, note: 'Generated. Edit the source document, then regenerate. A null means the source states nothing.', ...data}, null, 2) + '\n');
  console.log(data.skills.length + ' skills, ' + data.replaced.length + ' replacements written to ' + OUTPUT);
}
