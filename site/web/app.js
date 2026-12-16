import {search, filterRows, escape as e, nameLinker, safeDecode, groupPrices, skillDetail} from './query.mjs';

const main = document.getElementById('m'), input = document.getElementById('q');
const meta = await load('meta.json', {cache: 'no-store'});
const get = name => load(`${name}.json?v=${encodeURIComponent(meta.commit)}`);
async function load(file, options) {
  const res = await fetch(`data/${file}`, options);
  if (!res.ok) { main.textContent = "Couldn't load the data. Check your connection and reload."; throw new Error(`${file}: ${res.status}`); }
  return res.json();
}
const names = ['prices', 'posts', 'staff', 'skills', 'titles', 'timetables', 'characters', 'relationships', 'money', 'order', 'references'];
const D = Object.fromEntries(await Promise.all(names.map(async n => [n, await get(n)])));
const lazy = {};
const need = async n => (lazy[n] ??= get(n));

// ---------- names ----------
const people = D.characters.filter(c => c.kind === 'character');
const known = new Set([...people.map(c => c.name), ...D.staff.map(s => s.name)]);
const pairs = [...people.flatMap(c => [c.name, ...c.aliases].map(t => [t, c.name])), ...D.staff.filter(s => !s.name.includes(',')).map(s => [s.name, s.name])];
const link = nameLinker(pairs);
const resolve = text => pairs.find(([t]) => t === text)?.[1] ?? (known.has(text) ? text : null);
const TIMETABLE_NAME = {'Caleb Thayne': 'Caleb'};

// ---------- pieces ----------
const src = s => `<a class="dim" href="#/sheet/${s.file}">Source: ${e(s.heading)}</a>`;
const sheetLink = (file, text) => `<a class="card" href="#/sheet/${file}">${e(text)}</a>`;
const cards = list => `<div class="cards">${list.join('')}</div>`;
const fold = (title, body, open = true) => `<details class="fold"${open ? ' open' : ''}><summary><h2>${e(title)}</h2></summary>${body}</details>`;
const section = (title, list) => list.length ? fold(title, cards(list)) : '';
const foldAll = '<button type="button" data-fold>Expand or collapse all</button>';
const modsButton = '<button type="button" data-mods>Grade and rarity modifiers</button>';
// The limit comes first: these factors are easy to apply where they do not belong.
const modifiers = () => '<p class="warn">Rarity and configuration factors apply to standard storage only. There is no universal grade multiplier: each grade has its own base price.</p>' + D.references.modifiers.map(m => `<h3>${e(m.heading)}</h3><div class="sheet">${m.body}</div>${src(m.source)}`).join('');
const row = (label, value) => `<div class="row"><span class="dim">${e(label)}</span><span>${value}</span></div>`;
const gradeClass = g => g ? `grade g-${String(g).match(/Divine|^[FEDCBAS]\b/)?.[0] ?? ''}` : '';
const who = name => `#/who/${encodeURIComponent(name)}`;

const STATUS = {verified: ['ok', 'verified'], estimate: ['warn', 'estimate'], tbd: ['dim', 'to be decided'], unmarked: ['dim', 'status not stated']};
function priceCard(p) {
  const cost = p.cost == null ? '' : row('Direct cost', `${e(p.cost)} <span class="${STATUS[p.costStatus][0]}">(${STATUS[p.costStatus][1]})</span>`);
  return `<div class="card ${gradeClass(p.grade)}"><div class="row"><b>${e(p.name)}</b><span class="dim">${e([p.sku, p.grade && `grade ${p.grade}`, p.rarity].filter(Boolean).join(', '))}</span></div>
<p>${p.description ? e(p.description) : '<span class="dim">No description written.</span>'}</p>
${Object.entries(p.extra).map(([k, v]) => row(k, e(v))).join('')}${row(p.priceLabel, `<b>${e(p.price)}</b>`)}${cost}
${modsButton}<div class="dim">${e(p.section)}. ${src(p.source)}</div></div>`;
}
// Price lists are scanned and compared, so each item is one line that opens for the rest.
function priceLine(p) {
  const facts = [p.grade && `grade ${p.grade}`, p.rarity, ...Object.entries(p.extra).slice(0, 1).map(([k, v]) => `${k.toLowerCase()} ${v}`), p.sku].filter(Boolean).join(', ');
  const cost = p.cost == null ? '' : row('Direct cost', `${e(p.cost)} <span class="${STATUS[p.costStatus][0]}">(${STATUS[p.costStatus][1]})</span>`);
  return `<div class="item"><button type="button" class="line ${gradeClass(p.grade)}" data-open><span class="what"><b>${e(p.name)}</b><span class="dim">${e(facts)}</span></span><span class="cost"><b>${e(p.price)}</b><span class="dim">${e(p.priceLabel)}</span></span></button>${popup(p.name, `<p class="dim">${e(facts)}</p><p>${p.description ? e(p.description) : '<span class="dim">No description written.</span>'}</p>
${row(p.priceLabel, `<b>${e(p.price)}</b>`)}${Object.entries(p.extra).map(([k, v]) => row(k, e(v))).join('')}${cost}<p>${e(p.section)}. ${src(p.source)}</p>${modsButton}`)}</div>`;
}
// Sections start folded so the page reads as an index; a filter opens what it found.
const priceList = (rows, narrowed) => `<div class="tools">${modsButton}${foldAll}</div>${groupPrices(rows).map(g => fold(`${g.section} (${g.rows.length})`, `<div class="lines">${g.rows.map(priceLine).join('')}</div>`, narrowed)).join('')}`;
// Longer text opens over the page, so the list behind it keeps its shape.
const popup = (title, html) => `<template data-title="${e(title)}">${html}</template>`;
const skillCard = s => `<div class="card"><div class="row"><b>${e(s.name)}</b><span class="dim">${e([s.rarity, s.track, s.status === 'current' ? '' : s.status].filter(Boolean).join(', '))}</span></div>
<p>${e(s.summary ?? s.description ?? '')}</p>
<div><button type="button" data-open>Full description</button>${popup(s.name, `<p class="dim">${e([s.rarity, s.track, s.status === 'current' ? '' : s.status].filter(Boolean).join(', '))}</p>${skillDetail(s)}<p>${src(s.source)}</p>`)}</div>${src(s.source)}</div>`;
const titleCard = t => `<div class="card"><b>${e(t.name)}</b><p>${e(t.effect)}</p><div class="dim">${e(t.earned)}</div>${t.detail ? `<div><button type="button" data-open>Full text</button>${popup(t.name, `<div class="sheet">${t.detail}</div><p>${src(t.source)}</p>`)}</div>` : ''}${src(t.source)}</div>`;
const postCard = p => `<a class="card" href="#/post/${p.id}">${row(p.post, p.holder ? `<b>${e(p.holder)}</b>` : `<b class="warn">${p.offered ? 'Vacant, offer pending' : 'Vacant'}</b>`)}<div class="dim">${e(p.org)}</div></a>`;
const staffCard = s => `<a class="card" href="${who(resolve(s.name) ?? s.name)}"><div class="row"><b>${e(s.name)}</b><span class="dim">${e(s.org)}${s.provisional ? ', provisional name' : ''}</span></div><div>${e(s.post)}</div></a>`;
const personCard = c => `<a class="card ${gradeClass(c.grade)}" href="${who(c.name)}"><div class="row"><b>${e(c.name)}</b><span class="dim">${e([c.level && `level ${c.level}${c.levelInvented ? ' (invented)' : ''}`, c.grade].filter(Boolean).join(', '))}</span></div><div class="dim">${e(c.race ?? D.staff.find(s => resolve(s.name) === c.name)?.post ?? '')}</div></a>`;
const slotCard = (w, d, i) => `<a class="card" href="#/timetables?person=${encodeURIComponent(w.person)}&week=${w.week ?? w.block}"><div class="dim">${e(w.person)}, ${w.week ? `week ${w.week}` : 'block I'}, ${e(d.day)} ${e(w.periods[i])}</div>${e(d.cells[i])}</a>`;

// ---------- compact lists ----------
const day = iso => new Date(`${iso}T12:00:00Z`).toLocaleDateString('en-GB', {day: 'numeric', month: 'short', year: 'numeric', timeZone: 'UTC'});
const entryName = r => r.date ? `${day(r.date)}: ${r.title}` : r.title;
function entry(r, open) {
  const head = `<span class="what"><b>${e(r.title)}</b>${r.note ? `<span class="dim">${e(r.note)}</span>` : ''}</span>${r.date ? `<span class="cost dim">${day(r.date)}</span>` : ''}`;
  if (!r.body.trim()) return `<div class="line"><div class="head">${head}</div></div>`;
  return `<details class="line" ${open === r.heading ? 'open' : ''}><summary>${head}</summary><div class="more sheet">${r.body}${src(r.source)}</div></details>`;
}
function personLine(c) {
  const post = D.staff.find(s => resolve(s.name) === c.name)?.post;
  const held = D.posts.find(p => p.holder === c.name || c.aliases.includes(p.holder))?.post;
  const facts = [c.raceShort, c.summary ?? (held ? `${held}, Vex Inc` : post)].filter(Boolean).join('. ');
  return `<a class="line person ${gradeClass(c.grade)}" href="${who(c.name)}"><span class="what"><b>${e(c.name)}</b><span class="dim">${e(facts)}</span></span><span class="cost"><b>${e(c.level ? `Level ${c.level}` : c.grade === 'God' ? 'God' : '')}</b><span class="dim">${e([c.grade !== 'God' && c.grade && `grade ${c.grade}`, c.levelInvented && 'invented'].filter(Boolean).join(', '))}</span></span></a>`;
}
function personList(shown) {
  const group = (title, list) => list.length ? fold(`${title} (${list.length})`, `<div class="lines">${list.map(personLine).join('')}</div>`) : '';
  const gods = shown.filter(c => c.grade === 'God');
  return group('With level and stats', shown.filter(c => c.grade !== 'God' && c.attributes.length))
    + group('Gods', gods) + group('Everyone else', shown.filter(c => c.grade !== 'God' && !c.attributes.length));
}

// ---------- filtered lists ----------
function filtered(title, route, query, rows, keys, card, list = shown => cards(shown.map(card))) {
  const chosen = Object.fromEntries(keys.map(([k]) => [k, query.get(k) ?? '']));
  const selects = keys.map(([k, label]) => {
    const values = [...new Set(rows.map(r => r[k]).filter(Boolean))];
    return `<select data-route="${route}" data-key="${k}" aria-label="${label}"><option value="">${label}: all</option>${values.map(v => `<option value="${e(v)}"${v === chosen[k] ? ' selected' : ''}>${label}: ${e(v)}</option>`).join('')}</select>`;
  }).join('');
  const shown = filterRows(rows, chosen);
  return `<h1>${title}</h1><div class="filters">${selects}</div><p class="dim">${shown.length} shown</p>${shown.length ? list(shown, Object.values(chosen).some(Boolean)) : '<p>Nothing matches. Set a filter back to "all".</p>'}`;
}

// ---------- pages ----------
const tile = (href, text) => `<a class="card" href="${href}">${text}</a>`;
// Balance tables and journals differ in columns; the figure and its label are picked by header.
function moneyCard(headers, row) {
  const c = Object.fromEntries(headers.map((h, i) => [h, row[i] ?? '']));
  const balance = 'Balance' in c;
  const title = balance ? `<b>${e(c.Account)}</b> <span class="dim">${e(c.Denomination)}</span>` : `<b>${e(c.ID)}</b> <span class="dim">${e(c.Source)}</span>`;
  const note = balance ? c.Status : c.Description;
  const after = headers.find(h => / after$/.test(h));
  return `<div class="card"><div class="head"><span>${title}</span><span class="figure">${e(balance ? c.Balance : c.Amount)}</span></div>${
    after ? `<div class="dim">${e(after)}: ${e(c[after])}</div>` : ''}${
    !note ? '' : balance ? `<details><summary>How this balance was reached</summary><p>${e(note)}</p></details>` : `<p>${e(note)}</p>`}</div>`;
}

const pages = {
  '': () => {
    const open = D.posts.filter(p => !p.holder);
    return `<h1>Pathweave reference</h1><div class="cards tiles">${[['characters', 'Characters'], ['genesis', 'Genesis prices'], ['people', 'Vex Inc and staff'], ['timetables', 'Timetables'], ['skills', 'Skills and titles'], ['equipment', 'Equipment'], ['relationships', 'Relationships'], ['money', 'Money'], ['order', 'Order of the Malefic Viper'], ['references', 'Price references']].map(([r, t]) => tile(`#/${r}`, t)).join('')}</div>
${section('Open posts', open.map(postCard))}<p class="dim">ASCENDANT canon. Built ${e(meta.builtAt)} from commit ${e(meta.commit)}.</p>`;
  },
  genesis: q => filtered('Genesis prices', 'genesis', q, D.prices.filter(p => p.set === 'genesis'), [['family', 'Family'], ['grade', 'Grade'], ['costStatus', 'Cost status']], priceCard, priceList),
  equipment: q => {
    const type = {stock: 'Crafted stock', shop: 'D-grade shop', reference: 'Reference prices'};
    return filtered('Equipment', 'equipment', q, D.prices.filter(p => p.set !== 'genesis').map(p => ({...p, type: type[p.set]})), [['type', 'Type'], ['grade', 'Grade']], priceCard, priceList);
  },
  skills: q => filtered('Skills', 'skills', q, D.skills, [['rarity', 'Rarity'], ['track', 'Track'], ['status', 'Status']], skillCard)
    + fold(`Titles (${D.titles.length})`, cards(D.titles.map(titleCard))),
  people: q => filtered('Vex Inc and staff', 'people', q, [...D.posts.map(p => ({...p, group: p.org, card: postCard(p)})), ...D.staff.map(s => ({...s, group: s.org, card: staffCard(s)}))], [['group', 'Organisation']], x => x.card),
  characters: q => filtered('Characters', 'characters', q, people.map(c => ({...c, stats: c.attributes.length ? 'Has stats' : 'No stats'})), [['grade', 'Grade'], ['stats', 'Stats']], personCard, personList),
  post: (q, id) => {
    const p = D.posts.find(x => x.id === id);
    if (!p) return '<h1>Position not found</h1><p><a href="#/people">See all positions</a></p>';
    return `<h1>${e(p.post)}</h1><div class="dim">${e(p.org)}</div>
${p.holder ? cards([tile(who(resolve(p.holder) ?? p.holder), `Held by <b>${e(p.holder)}</b>`)]) : `<div class="card"><b class="warn">Vacant</b><p>${e(p.note)}</p></div>`}
${p.description ? `<p style="white-space:pre-wrap">${link(p.description)}</p>` : ''}
${p.responsibilities.length ? `<h2>Responsibilities</h2><div class="card"><ul>${p.responsibilities.map(r => `<li>${e(r)}</li>`).join('')}</ul></div>` : ''}
<h2>${p.offered ? 'Offered terms (not signed)' : 'Pay'}</h2><div class="card">${p.pay.map(x => row(x.label, e(x.value))).join('') || '<span class="dim">None recorded.</span>'}</div>
${section('Ongoing and open items', p.work.map(w => `<div class="card">${link(w.text)}<br>${src(w.source)}</div>`))}<p>${src(p.source)}</p>`;
  },
  who: (q, name) => {
    const c = people.find(x => x.name === name), staff = D.staff.filter(s => (resolve(s.name) ?? s.name) === name);
    if (!c && !staff.length) return `<h1>${e(name)}</h1><p>No profile. <a href="#/search?q=${encodeURIComponent(name)}">Search for them</a></p>`;
    const mine = new Set([name, ...(c?.aliases ?? [])]);
    let h = `<h1>${e(name)}</h1>`;
    if (c) {
      const facts = [['Level', c.level], ['Grade', c.grade], ['Race', c.race], ['Class', c.class], ['Profession', c.profession]].filter(f => f[1]);
      if (c.about) h += `<p>${link(c.about)}</p>`;
      if (facts.length) h += `<div class="card ${gradeClass(c.grade)}">${facts.map(([k, v]) => row(k, e(v))).join('')}</div>`;
      if (c.levelInvented) h += '<p class="warn">The level is an invented placeholder.</p>';
      if (c.statsNote) h += `<p class="dim">${e(c.statsNote)}</p>`;
      if (c.attributes.length) h += `<h2>Attributes</h2>${c.invented ? '<p class="warn">Invented placeholder values, and the resources worked out from them; later play may change them.</p>' : ''}<div class="card">${c.attributes.map(a => row(a.name, `<b>${e(a.value)}</b>`)).join('')}</div>`;
      if (c.resources.length || c.extra?.length) h += `<h2>Resources and other figures</h2><div class="card">${[...c.resources, ...(c.extra ?? [])].map(a => row(a.name, e(a.value))).join('')}</div>`;
      if (!facts.length && !c.statsNote) h += '<p class="dim">No level or attributes recorded.</p>';
    }
    h += section('Positions', D.posts.filter(p => mine.has(p.holder) || (p.offered && [...mine].some(n => p.note.includes(n)))).map(postCard));
    h += section('Staff role', staff.map(s => `<div class="card"><b>${e(s.post)}</b><p>${e(s.note)}</p>${src(s.source)}</div>`));
    const covers = D.characters.filter(x => x.kind === 'cover' && mine.has(x.of));
    const personas = D.order.personas.filter(p => [...mine].some(n => p.wornBy === n || p.wornBy.startsWith(`${n} `)));
    h += section('Other names', [...covers.map(x => sheetLink(x.file, `${x.name} (cover)`)), ...personas.map(p => tile('#/order', `${e(p.persona)} (at the Order)`))]);
    const tt = TIMETABLE_NAME[name] ?? name;
    if (D.timetables.some(w => w.person === tt)) h += section('Timetable', [tile(`#/timetables?person=${encodeURIComponent(tt)}`, 'Open timetable')]);
    const first = name.split(' ')[0];
    h += section('Relationships', D.relationships.filter(r => new RegExp(`(?<!\\p{L})${first.replace(/\W/g, '')}(?!\\p{L})`, 'u').test(r.heading))
      .filter(r => r.kind !== 'rules' && r.body.trim()).map(r => tile(`#/relationships?open=${encodeURIComponent(r.heading)}`, e(entryName(r)))));
    if (c) h += section('Sheets', [...new Set([c.file, c.profile].filter(Boolean))].map(f => sheetLink(f, f.includes('system_profiles') ? 'System profile' : 'Character sheet')));
    return h;
  },
  timetables: q => {
    const persons = [...new Set(D.timetables.map(w => w.person))];
    const person = q.get('person') || persons[0], mine = D.timetables.filter(w => w.person === person);
    const key = w => String(w.week ?? w.block);
    const week = mine.find(w => key(w) === q.get('week')) ?? mine[0];
    if (!week) return '<h1>Timetable</h1><p>No timetable for that person.</p>';
    const day = week.days.find(d => d.day === q.get('day')) ?? week.days[0];
    const select = (k, label, options, current) => `<select data-route="timetables" data-key="${k}" aria-label="${label}">${options.map(([v, t]) => `<option value="${e(v)}"${v === current ? ' selected' : ''}>${e(t)}</option>`).join('')}</select>`;
    return `<h1>${e(person)}'s timetable</h1><p class="dim">Attends as ${e(week.cover)}. ${e(week.title)}</p><div class="filters">
${select('person', 'Person', persons.map(p => [p, p]), person)}${select('week', 'Week', mine.map(w => [key(w), w.week ? `Week ${w.week}` : 'Block I']), key(week))}${select('day', 'Day', week.days.map(d => [d.day, d.day]), day.day)}</div>
${day.cells.map((c, i) => `<div class="slot"><span>${e(week.periods[i])}</span><div class="card">${link(c)}</div></div>`).join('')}<p>${src(week.source)}</p>`;
  },
  relationships: q => {
    const person = q.get('person') ?? '', open = q.get('open');
    const names = [...new Set(D.relationships.filter(r => r.kind === 'bond').flatMap(r => r.title.match(/\p{Lu}\p{L}+/gu) ?? []))].filter(n => resolve(n)).sort();
    const mine = D.relationships.filter(r => !person || r.kind === 'rules' || new RegExp(`(?<!\\p{L})${person.replace(/\W/g, '')}(?!\\p{L})`, 'u').test(`${r.heading} ${r.body}`));
    const of = kind => mine.filter(r => r.kind === kind && (r.body.trim() || !r.title.includes('&')));
    const list = (title, items, hint = '') => items.length ? fold(`${title} (${items.length})`, `${hint}<div class="lines">${items.map(r => entry(r, open)).join('')}</div>`) : '';
    const updates = of('update').reverse().sort((a, b) => b.date.localeCompare(a.date));
    return `<h1>Relationships</h1><div class="filters"><select data-route="relationships" data-key="person" aria-label="Person"><option value="">Everyone</option>${names.map(n => `<option value="${e(n)}"${n === person ? ' selected' : ''}>${e(n)}</option>`).join('')}</select></div>
${list('Bonds', of('bond'), '<p class="dim">Each profile is a snapshot. Anything newer is under History.</p>')}${list('History', updates, '<p class="dim">Newest first.</p>')}${list('Notes', of('rules'))}`;
  },
  references: () => `<h1>Price references</h1><div class="tools">${foldAll}</div>${fold('Grade and rarity modifiers', modifiers())}${
    D.references.references.map(r => `<h2>${e(r.title)}</h2>${r.sections.map(s => fold(s.heading, `<div class="sheet">${s.body}</div>`, false)).join('')}<a class="dim" href="#/sheet/${r.source.file}">Full sheet</a>`).join('')}`,
  money: () => `<h1>Money</h1>${D.money.map(t => fold(`${t.account}: ${t.heading}`, `<div class="money">${t.rows.map(r => moneyCard(t.headers, r)).join('')}</div>${src(t.source)}`)).join('')}`,
  order: () => {
    const o = D.order, place = id => o.locations.find(l => l.id === id)?.name;
    return `<h1>Order of the Malefic Viper</h1>${o.standards ? cards([sheetLink(o.standards, 'Academy standards and coursework')]) : ''}
${section('Names used at the Order', o.personas.map(p => `<div class="card">${row(p.persona, link(p.wornBy))}</div>`))}
${section('Places', o.locations.map(l => `<div class="card"><b>${e(l.name)}</b><div class="dim">${e([l.kind, l.status, place(l.parent) && `in ${place(l.parent)}`].filter(Boolean).join(', '))}</div><p>${e(l.note ?? '')}</p></div>`))}
${section('People whose sheets mention the Order', o.people.map(n => people.find(c => c.name === n)).filter(Boolean).map(personCard))}
${section('Terms', o.terms.map(t => `<div class="card"><b>${e(t.term)}</b><p>${link(t.text)}</p></div>`))}`;
  },
  search: async q => {
    const term = q.get('q') ?? '';
    const sheets = await need('search');
    const group = (title, items, text, card, limit = 12) => {
      const hits = search(items.map(x => ({x, ...text(x)})), term);
      return hits.length ? section(hits.length > limit ? `${title} (first ${limit} of ${hits.length})` : title, hits.slice(0, limit).map(h => card(h.x))) : '';
    };
    const slots = D.timetables.flatMap(w => w.days.flatMap(d => d.cells.map((cell, i) => ({w, d, i, cell}))));
    const out = group('Characters', people, c => ({heading: [c.name, ...c.aliases].join(' '), text: `${c.race ?? ''} ${c.class ?? ''} ${D.staff.filter(s => resolve(s.name) === c.name).map(s => `${s.post} ${s.note}`).join(' ')}`}), personCard)
      + group('Staff', D.staff.filter(s => !people.some(c => c.name === resolve(s.name))), s => ({heading: s.name, text: `${s.post} ${s.note}`}), staffCard)
      + group('Positions', D.posts, p => ({heading: p.post, text: `${p.holder ?? 'vacant'} ${p.org} ${p.description}`}), postCard)
      + group('Items and prices', D.prices, p => ({heading: `${p.name} ${p.sku ?? ''}`, text: `${p.description ?? ''} ${p.section} ${p.family}`}), priceCard)
      + group('Skills', D.skills, s => ({heading: s.name, text: `${s.summary ?? ''} ${s.description ?? ''} ${s.aspects.map(a => a.name).join(' ')}`}), skillCard)
      + group('Titles', D.titles, t => ({heading: t.name, text: `${t.effect} ${t.earned}`}), titleCard)
      + group('Timetable', slots, s => ({heading: s.cell, text: `${s.w.person} ${s.d.day}`}), s => slotCard(s.w, s.d, s.i), 8)
      + group('In the sheets', sheets, s => ({heading: s.heading, text: s.text}), s => `<a class="card" href="#/sheet/${s.file}?find=${encodeURIComponent(s.heading)}"><b>${e(s.heading)}</b><div class="dim">${e(s.file.split('/').pop())}</div><p>${e(s.text.slice(0, 140))}</p></a>`, 20);
    return `<h1>Results</h1>${out || '<p>Nothing found. Try fewer or shorter words.</p>'}`;
  },
  sheet: async (q, file) => {
    const sheets = await need('sheets');
    return Object.hasOwn(sheets, file) ? `<p class="dim">${e(file)}</p><article class="sheet">${sheets[file]}</article>` : '<h1>That sheet is not published</h1><p><a href="#/">Go home</a></p>';
  },
};

// ---------- modifiers and folding ----------
const mods = document.body.appendChild(document.createElement('dialog'));
const detail = document.body.appendChild(document.createElement('dialog'));
mods.innerHTML = `<form method="dialog"><button>Close</button></form><h2>Grade and rarity modifiers</h2>${modifiers()}`;
addEventListener('click', event => {
  const opener = event.target.closest('[data-open]');
  if (opener) {
    const source = opener.parentElement.querySelector('template');
    detail.innerHTML = `<form method="dialog"><button>Close</button></form><h2>${e(source.dataset.title)}</h2>${source.innerHTML}`;
    detail.showModal();
    detail.scrollTop = 0;
  }
  // A click on the dimmed surround closes the pop-up.
  else if (event.target.tagName === 'DIALOG') event.target.close();
  else if (event.target.closest('[data-mods]')) mods.showModal();
  else if (event.target.closest('[data-fold]')) {
    const all = [...main.querySelectorAll('details.fold')], open = all.some(d => !d.open);
    for (const d of all) d.open = open;
  }
  // A link inside the panel leads to another page, so the panel steps aside.
  else if (event.target.closest('dialog a')) for (const d of [mods, detail]) d.close();
});

// ---------- routing ----------
let turn = 0;
async function draw() {
  const [path, query = ''] = location.hash.replace(/^#\/?/, '').split('?');
  const [page, ...rest] = path.split('/');
  const mine = ++turn, q = new URLSearchParams(query);
  const html = await (pages[page] ?? pages[''])(q, safeDecode(rest.join('/')));
  if (mine !== turn) return;
  // Lists use the whole screen; pages meant to be read through stay narrow.
  document.body.classList.toggle('reading', ['sheet', 'post', 'who', 'timetables'].includes(page));
  main.innerHTML = html;
  if (page !== 'search') input.value = '';
  const find = q.get('find');
  if (find) [...main.querySelectorAll('h1,h2,h3,h4,h5,h6')].find(h => h.textContent.trim().replace(/\s+/g, ' ') === find)?.scrollIntoView();
}
let timer;
input.addEventListener('input', () => {
  clearTimeout(timer);
  timer = setTimeout(() => {
    const target = input.value.trim() ? `#/search?q=${encodeURIComponent(input.value)}` : '#/';
    if (location.hash.startsWith('#/search')) { history.replaceState(null, '', target); draw(); } else location.hash = target;
  }, 200);
});
document.getElementById('find').addEventListener('submit', ev => { ev.preventDefault(); input.blur(); });
main.addEventListener('change', ev => {
  const {route, key} = ev.target.dataset;
  if (!route) return;
  const q = new URLSearchParams(location.hash.split('?')[1] ?? '');
  q.set(key, ev.target.value);
  history.replaceState(null, '', `#/${route}?${q}`);
  draw();
});
addEventListener('hashchange', async () => { const sameSearch = location.hash.startsWith('#/search'); await draw(); if (!sameSearch && !location.hash.includes('find=')) scrollTo(0, 0); });
await draw();
