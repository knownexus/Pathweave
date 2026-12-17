import {tables, plain} from './markdown.mjs';

const FAMILY = 'reference/academy/Court_of_Shadows_Training_Academy_Family_Intake_Timetables.md';
const NESSA = 'reference/academy/Court_of_Shadows_Training_Academy_Nessa_Timetable.md';
export const INPUTS = [FAMILY, NESSA];
const COVERS = {Phill: 'Jake', 'Jake Thayne': 'Charlie', Caleb: 'Eli', Umbra: 'Vi', Art: 'Nessa'};

export function parseTimetables(docs) {
  const out = [];
  for (const file of [FAMILY, NESSA]) {
    if (!docs.has(file)) continue;
    const before = out.length;
    for (const t of tables(docs.get(file)).filter(t => t.headers[0] === 'Day')) {
      const section = t.path.map(h => h.replace(/^\d+\.\s*/, ''));
      const person = file === NESSA ? 'Art' : Object.keys(COVERS).find(p => section.some(h => h === p || (p === 'Caleb' && h === 'Caleb Thayne')));
      const block = /^Block I\b/.test(t.heading) ? 'I' : /^Block 0/.test(t.heading) ? '0' : null;
      const week = block === '0' ? Number(/^Week (\d+)/.exec(t.label ?? '')?.[1]) || null : null;
      if (!person || !block || (block === '0' && !week)) throw new Error(`${file}: cannot place the grid under "${t.path.join(' > ')}"`);
      out.push({person, cover: COVERS[person], block, week, title: block === 'I' ? t.heading : t.label,
        periods: t.headers.slice(1), days: t.rows.map(r => ({day: plain(r[0]), cells: r.slice(1).map(plain)})), source: {file, heading: t.heading}});
    }
    if (out.length === before) throw new Error(`${file}: no timetable grids found`);
  }
  return out;
}
