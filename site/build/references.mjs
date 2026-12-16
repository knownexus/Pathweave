import {sections, tables, plain} from './markdown.mjs';

const QUICK = 'genesis/15_Genesis_Product_Quick_Reference.md', TIMES = 'economy/08_Conventional_Crafting_Times.md';
// Factor tables, copied as written: the prose around them says what they apply to.
const MODIFIERS = [[QUICK, 'Storage lookup'], [QUICK, 'Direct cost estimates (not verified)'], [TIMES, 'Rarity and complexity']];
const DOCS = ['economy/02_Canon_Economic_Anchors.md', 'economy/03_Salaries_Living_Costs_and_Tax.md', 'economy/05_High_Grade_Markets.md',
  'economy/06_Materials_Crafting_and_Repairs.md', 'economy/07_Research_and_Facility_Budgets.md',
  'genesis/11_Reality_Classes_Sizes_Pricing_Durability_and_Upgrades.md', 'genesis/12_Facility_Sizes_Proposal.md',
  'finances/06_PERSONAL_MATERIAL_CATALOG.md'];
const PRICED = /price|pricing|tariff|\bMC\b|UC93|cost|multiplier|value|appraisal|fee\b|credits|wage|expense|salary|range|treatment|recorded event/i;

export const INPUTS = [QUICK, TIMES, ...DOCS];

export function parseReferences(docs) {
  const modifiers = MODIFIERS.filter(([file]) => docs.has(file)).map(([file, heading]) => {
    const s = sections(docs.get(file)).find(s => s.heading === heading);
    if (!s) throw new Error(`${file}: no "${heading}" section`);
    return {heading: heading === 'Rarity and complexity' ? 'Crafting time by rarity (Rarity and complexity)' : heading, body: s.body, source: {file, heading}};
  });
  const references = DOCS.filter(file => docs.has(file)).map(file => {
    const all = sections(docs.get(file));
    const priced = all.filter(s => tables(`## ${s.heading}\n${s.body}`).some(t => PRICED.test(`${s.heading} ${t.headers.join(' ')}`)));
    if (!priced.length) throw new Error(`${file}: no price tables found`);
    const top = (all.find(s => s.level === 1 && s.heading) ?? all.find(s => s.heading)).heading;
    return {title: plain(top), source: {file, heading: top},
      sections: priced.map(s => ({heading: plain(s.heading), body: s.body}))};
  });
  return {modifiers, references};
}
