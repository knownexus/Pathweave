import fs from 'node:fs';
import path from 'node:path';
import {execFileSync} from 'node:child_process';
import {fileURLToPath, pathToFileURL} from 'node:url';
import {Marked} from 'marked';
import {sections, plain} from './markdown.mjs';
import {loadSources} from './sources.mjs';
import {parseReferences, INPUTS as REFERENCE_INPUTS} from './references.mjs';
import {parsePrices, INPUTS as PRICE_INPUTS} from './prices.mjs';
import {parsePosts, parseStaff, parseTitles, parseSkills, INPUTS as PEOPLE_INPUTS} from './people.mjs';
import {parseTimetables, INPUTS as TIMETABLE_INPUTS} from './timetables.mjs';
import {parseCharacters, parseRelationships, parseMoney, parseOrder, INPUTS as RECORD_INPUTS} from './records.mjs';

const WEB = fileURLToPath(new URL('../web/', import.meta.url));
const escape = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;');

// Only bare folds and emphasis survive; a tag with any attribute but `open` is shown as text.
export const sanitize = html => html.replace(/<(?!(?:\/?(?:summary|b|i|br|sub|sup)|\/details|details(?: open)?)\s*\/?>|!--)/gi, '&lt;');

// Links to published files stay inside the site; anything else becomes plain text.
function renderer(docs, file) {
  const marked = new Marked();
  marked.use({renderer: {
    link({href, tokens}) {
      const text = this.parser.parseInline(tokens);
      if (/^https?:/.test(href)) return `<a href="${escape(href)}">${text}</a>`;
      const target = path.posix.normalize(path.posix.join(path.posix.dirname(file), href.split('#')[0]));
      return href.split('#')[0] && docs.has(target) && target.endsWith('.md') ? `<a href="#/sheet/${escape(target)}">${text}</a>` : text;
    },
    image({text}) { return escape(text ?? ''); },
    // The sheets use <details> folds; keep those, and escape any other raw HTML that could load or link.
    html({text}) { return sanitize(text); },
  }});
  return text => marked.parse(text.replace(/<!--[\s\S]*?-->/g, ''));
}

export function build({repoRoot, outDir, commit, builtAt, manifest}) {
  manifest ??= JSON.parse(fs.readFileSync(path.join(repoRoot, 'site/publish.json'), 'utf8'));
  const {docs, warnings} = loadSources(repoRoot, manifest);
  const markdown = [...docs.keys()].filter(f => f.endsWith('.md'));
  // Everything is parsed before anything is written, so a failure leaves the last good site alone.
  const data = {
    meta: {commit, builtAt},
    sheets: Object.fromEntries(markdown.map(f => [f, renderer(docs, f)(docs.get(f))])),
    search: markdown.flatMap(file => sections(docs.get(file))
      .map(s => ({file, heading: s.heading, text: plain(s.body.replace(/<[^>]*>/g, ' ')).replace(/[|\s-]{2,}/g, ' ')}))
      .filter(s => s.heading || s.text)),
    prices: parsePrices(docs),
    posts: parsePosts(docs),
    staff: parseStaff(docs),
    skills: parseSkills(docs),
    titles: parseTitles(docs).map(t => ({...t, detail: t.detail && renderer(docs, t.source.file)(t.detail)})),
    timetables: parseTimetables(docs),
    characters: parseCharacters(docs),
    relationships: parseRelationships(docs).map(r => ({...r, body: renderer(docs, r.source.file)(r.body)})),
    money: parseMoney(docs),
    references: (({modifiers, references}) => {
      const html = s => ({...s, body: renderer(docs, s.source.file)(s.body)});
      return {modifiers: modifiers.map(html), references: references.map(r => ({...r, sections: r.sections.map(s => ({...s, body: renderer(docs, r.source.file)(s.body)}))}))};
    })(parseReferences(docs)),
    order: parseOrder(docs),
  };
  // A renamed file would otherwise leave its section quietly empty.
  const missing = [...PRICE_INPUTS, ...PEOPLE_INPUTS, ...TIMETABLE_INPUTS, ...RECORD_INPUTS, ...REFERENCE_INPUTS].filter(f => !docs.has(f));
  if (missing.length) throw new Error(`publish.json does not list: ${missing.join(', ')}`);

  fs.rmSync(outDir, {recursive: true, force: true});
  fs.mkdirSync(path.join(outDir, 'data'), {recursive: true});
  fs.cpSync(WEB, outDir, {recursive: true});
  for (const [name, value] of Object.entries(data))
    fs.writeFileSync(path.join(outDir, 'data', `${name}.json`), JSON.stringify(value));
  return {warnings};
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const repoRoot = fileURLToPath(new URL('../../', import.meta.url));
  const commit = execFileSync('git', ['rev-parse', '--short', 'HEAD'], {cwd: repoRoot}).toString().trim();
  const {warnings} = build({repoRoot, outDir: path.join(repoRoot, 'site/dist'), commit, builtAt: new Date().toISOString().slice(0, 16).replace('T', ' ') + ' UTC'});
  for (const w of warnings) console.log(process.env.GITHUB_ACTIONS ? `::warning::${w}` : `warning: ${w}`);
  console.log('Built site/dist');
}
