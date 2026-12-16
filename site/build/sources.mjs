import fs from 'node:fs';
import path from 'node:path';

export const PRIVATE = /private|preferences|intimacy|sexual/i;
const heading = line => /^(#{1,6})\s+(.*)$/.exec(line);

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

export const stripPrivate = text => blocks(text.replace(/\r\n?/g, '\n'), h => PRIVATE.test(h), false);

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

export function loadSources(root, {files, only = {}, cut = []}) {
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
      text = blocks(text, h => only[file].includes(h.trim()), true).replace(/\n*$/, '\n');
    }
    if (file.endsWith('.md')) text = stripPrivate(text);
    if (!text.trim()) throw new Error(`publish.json: nothing left of ${file} after removing private sections`);
    docs.set(file, text);
  }
  const warnings = unlisted(base, new Set(files)).map(f => `not published (not in publish.json): ${f}`);
  return {docs, warnings};
}
