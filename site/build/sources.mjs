import fs from 'node:fs';
import path from 'node:path';

export const PRIVATE = /private(?!-laborator)|preferences|intimacy|sexual/i;
const heading = line => /^ {0,3}(#{1,6})\s+(.*)$/.exec(line);

// Keeps or drops whole heading blocks: a block runs until the next heading of the same or higher level.
function blocks(text, matches, keep) {
  const out = [];
  let depth = 0, fenced = false;
  for (const line of text.split('\n')) {
    if (/^\s*```/.test(line)) fenced = !fenced;
    const m = !fenced && heading(line);
    if (m && depth && m[1].length <= depth) depth = 0;
    if (m && !depth && matches(m[2])) depth = m[1].length;
    if (keep === (depth > 0)) out.push(line);
  }
  return out.join('\n');
}

// Setext headings and bold lines used as headings are rewritten as # headings, so one rule covers them.
const headings = text => text
  .replace(/^(?![ \t]*[-|#>*])(.*\S.*)\n(=+|-{3,})[ \t]*$/gm, (m, title, rule) => `${rule[0] === '=' ? '#' : '##'} ${title.trim()}`)
  .replace(/^\*\*([^*\n]+)\*\*[ \t]*$/gm, (m, title) => (PRIVATE.test(title) ? `###### ${title}` : m));

export const stripPrivate = text => blocks(headings(text.replace(/\r\n?/g, '\n')), h => PRIVATE.test(h), false)
  .replace(/<details[^>]*>\s*<summary>(?:(?!<\/summary>).)*?(?:private|preferences|intimacy|sexual)[\s\S]*?<\/details>/gi, '');

function unlisted(base, listed) {
  const dir = d => fs.existsSync(path.join(base, d)) ? fs.readdirSync(path.join(base, d)).filter(f => f.endsWith('.md')) : [];
  const current = dir('character_sheets/current');
  return [
    ...current.map(f => `character_sheets/current/${f}`),
    ...dir('character_sheets').filter(f => !current.includes(f)).map(f => `character_sheets/${f}`),
    ...dir('character_sheets/covers').map(f => `character_sheets/covers/${f}`),
    ...dir('character_sheets/system_profiles').map(f => `character_sheets/system_profiles/${f}`),
  ].filter(f => /(_Character_Sheet|_System_Profile|_cover_of_[^/]*)\.md$/.test(f) && !listed.has(f));
}

export function loadSources(root, {files, only = {}, cut = [], dropLines = []}) {
  const drop = dropLines.map(p => new RegExp(p, 'i'));
  const base = path.resolve(root, 'canons/ASCENDANT');
  const docs = new Map();
  for (const file of files) {
    const full = path.resolve(base, file);
    if (!full.startsWith(base + path.sep)) throw new Error(`publish.json: ${file} is outside canons/ASCENDANT`);
    if (!fs.existsSync(full)) throw new Error(`publish.json: ${file} does not exist (renamed or deleted?)`);
    let text = fs.readFileSync(full, 'utf8').replace(/\r\n?/g, '\n');
    for (const c of cut.filter(c => c.file === file)) {
      if (!text.includes(c.text)) throw new Error(`publish.json: text to cut not found in ${file}; check the passage and update the cut`);
      text = text.split(c.text).join('');
    }
    if (only[file]) {
      for (const name of only[file])
        if (!text.split('\n').some(l => heading(l)?.[2].trim() === name)) throw new Error(`${file}: heading "${name}" not found`);
      // Only up to the end of the first table: older figures follow it under the same heading.
      text = blocks(text, h => only[file].includes(h.trim()), true).replace(/(\n\|[^\n]*)\n(?!\|)[\s\S]*$/, '$1').replace(/\n*$/, '\n');
    }
    if (file.endsWith('.md')) text = stripPrivate(text);
    if (drop.length) text = text.split('\n').filter(line => !drop.some(re => re.test(line))).join('\n');
    if (!text.trim()) throw new Error(`publish.json: nothing left of ${file} after removing private sections`);
    docs.set(file, text);
  }
  const warnings = unlisted(base, new Set(files)).map(f => `not published (not in publish.json): ${f}`);
  return {docs, warnings};
}
