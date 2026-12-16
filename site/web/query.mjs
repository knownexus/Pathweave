export const normalise = s => String(s ?? '').normalize('NFKD').replace(/\p{M}/gu, '').replace(/[‘’]/g, "'").replace(/[“”]/g, '"').toLowerCase();

/** Every word must appear. Items whose heading has them all come first. No regex is built from input. */
export function search(index, query) {
  const words = normalise(query).split(/\s+/).filter(Boolean);
  if (!words.length) return [];
  const has = text => words.every(w => text.includes(w));
  const head = [], body = [];
  for (const item of index) {
    const heading = normalise(item.heading);
    if (has(heading)) head.push(item);
    else if (has(`${heading} ${normalise(item.text)}`)) body.push(item);
  }
  return [...head, ...body];
}

export const safeDecode = s => { try { return decodeURIComponent(s); } catch { return s; } };
export function groupPrices(rows) {
  const groups = new Map();
  for (const r of rows) {
    const key = `${r.source.file}|${r.section}`;
    if (!groups.has(key)) groups.set(key, {section: r.section, rows: []});
    groups.get(key).rows.push(r);
  }
  return [...groups.values()];
}

const sentence = s => s.charAt(0).toUpperCase() + s.slice(1);
const paragraphs = s => s.split(/\n+|(?<=\.)\s+(?=\[[^\]]+\]:)/).filter(Boolean).map(t => `<p>${escape(sentence(t))}</p>`).join('');

export function skillDetail(s) {
  const part = (label, text) => text ? `${label ? `<h3>${escape(label)}</h3>` : ''}${paragraphs(text)}` : '';
  const aspects = s.aspects.map(a => `<h3>${escape(a.name)}</h3>${a.tagline ? `<p class="dim">${escape(sentence(a.tagline))}</p>` : ''}${part('', a.description)}${a.limits ? `<p><b>Limits:</b> ${escape(sentence(a.limits))}</p>` : ''}`);
  const body = [part('', s.description), part('Limits', s.limits), part('Cost', s.cost), ...s.details.map(d => part(d.label, d.text)), ...aspects].join('');
  const lead = s.summary === s.description ? '' : part('', s.summary);
  return lead + body || '<p class="dim">No description written.</p>';
}

export const filterRows = (rows, filters) => rows.filter(r => Object.entries(filters).every(([k, v]) => !v || r[k] === v));

export const escape = s => String(s ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

/** pairs: [text as written, character name]. Returns escaped text with those names linked. */
export function nameLinker(pairs) {
  const target = new Map(pairs.map(([text, name]) => [escape(text), name]));
  const names = [...target.keys()].sort((a, b) => b.length - a.length);
  if (!names.length) return escape;
  const re = new RegExp(`(?<![\\p{L}\\p{N}])(${names.map(n => n.replace(/[.*+?^${}()|[\]\\/]/g, '\\$&')).join('|')})(?![\\p{L}\\p{N}])`, 'gu');
  return text => escape(text).replace(re, m => `<a href="#/who/${encodeURIComponent(target.get(m))}">${m}</a>`);
}
