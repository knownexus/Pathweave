const lines = text => text.replace(/\r\n?/g, '\n').split('\n');

export const plain = cell => cell
  .replace(/!?\[((?:\\.|[^\]\\])*)\]\([^)]*\)/g, '$1')
  .replace(/\\([[\]|*_`])/g, '$1')
  .replace(/\*\*|`/g, '')
  .replace(/(^|\W)\*(\S(?:.*?\S)?)\*(?=\W|$)/g, '$1$2')
  .trim();

/** Every heading with its own text (subsections excluded). Text before the first heading is level 0. */
export function sections(text) {
  const out = [], stack = [];
  let current = {level: 0, heading: '', path: [], body: []}, fenced = false;
  for (const line of lines(text)) {
    if (/^\s*```/.test(line)) fenced = !fenced;
    const m = !fenced && /^(#{1,6})\s+(.*?)\s*#*\s*$/.exec(line);
    if (!m) { current.body.push(line); continue; }
    out.push(current);
    const level = m[1].length, heading = plain(m[2]);
    while (stack.length && stack.at(-1).level >= level) stack.pop();
    stack.push({level, heading});
    current = {level, heading, path: stack.map(s => s.heading), body: []};
  }
  out.push(current);
  return out.map(s => ({...s, body: s.body.join('\n')}))
    .filter(s => s.level > 0 || s.body.trim());
}

const splitRow = line => line.trim().replace(/^\|/, '').replace(/(?<!\\)\|$/, '')
  .split(/(?<!\\)\|/).map(c => c.trim().replace(/\\\|/g, '|'));

export function tables(text) {
  const out = [];
  for (const s of sections(text)) {
    const body = s.body.split('\n');
    let label = null;
    for (let i = 0; i < body.length; i++) {
      const line = body[i];
      const bold = /^\*\*([^*]+)\*\*\s*$/.exec(line);
      if (bold) label = plain(bold[1]);
      if (!line.startsWith('|') || !/^\|[\s:|-]+\|\s*$/.test(body[i + 1] ?? '')) continue;
      let k = i - 1;
      while (k >= 0 && !body[k].trim()) k--;
      const above = [];
      while (k >= 0 && body[k].trim() && !/^(\||\*|<|-{3})/.test(body[k])) above.unshift(body[k--]);
      const headers = splitRow(line), rows = [];
      const isRule = l => /^\|[\s:|-]+\|\s*$/.test(l ?? '');
      for (i += 2; i < body.length; i++) {
        if (body[i].startsWith('|')) { rows.push(splitRow(body[i])); continue; }
        // A stray blank line does not end a table, unless a new header follows it.
        let j = i;
        while (j < body.length && !body[j].trim()) j++;
        if (j === i || !body[j]?.startsWith('|') || isRule(body[j + 1])) break;
        i = j - 1;
      }
      let j = i;
      while (j < body.length && !body[j].trim()) j++;
      const prose = [];
      while (j < body.length && body[j].trim() && !/^(\||\*\*[^*]+\*\*\s*$|<|-{3})/.test(body[j])) prose.push(body[j++]);
      out.push({heading: s.heading, path: s.path, label, headers, rows, before: above.length ? plain(above.join(' ')) : null, after: prose.length ? plain(prose.join(' ')) : null});
      i--;
    }
  }
  return out;
}
