import {tables, plain} from './markdown.mjs';

const SOURCES = {
  genesis: 'genesis/15_Genesis_Product_Quick_Reference.md',
  stock: 'finances/10_PERSONAL_COMMERCIAL_EQUIPMENT.md',
  shop: 'genesis/16_D_Grade_Merchant_Shop_Reference.md',
  reference: 'economy/04_Consumer_Prices_and_Services.md',
};
// Catalogues are read for descriptions only, never for prices.
const CATALOGUES = ['genesis/04_Catalogue_GH-CAT-001.md', 'genesis/14_Genesis_Civilian_Expansion.md'];

export const INPUTS = [...Object.values(SOURCES), ...CATALOGUES];
const NAME = ['Product', 'Material', 'Ingredient', 'Package', 'Service', 'Construction service', 'Asset type', 'Item / service', 'Item', 'Model'];
const PRICE = ['Retail MC', 'Unit retail MC', 'Proposed retail/kg', 'MC/kg', 'MC/m²', 'Proposed price', 'Existing tariff',
  'Proposed annual rent', 'MC each', 'UC93 reference'];
const COST = ['Direct cost MC', 'Estimated direct cost MC'];
const DESCRIPTION = ['Function', 'Function / capacity', 'Effect / capacity', 'Properties', 'Intended application',
  'Included infrastructure', 'Capability / variants'];
// Tables in the price sources that are not price lists (compared on their first two headers).
const IGNORED = ['Grade|Ring Common capacity', 'Rarity|Capacity ×', 'Example|Volume', 'Category|Retail MC'];

const costStatus = c => c == null ? null : /\bTBD\b/i.test(c) ? 'tbd' : /\sV$/.test(c) ? 'verified' : c.startsWith('~') ? 'estimate' : 'unmarked';

function catalogue(docs) {
  const found = new Map();
  for (const file of CATALOGUES) {
    for (const t of tables(docs.get(file) ?? '')) {
      const sku = t.headers.indexOf('SKU'), fn = t.headers.indexOf('Function');
      const name = t.headers.findIndex(h => NAME.includes(h));
      if (sku < 0 && name < 0) continue;
      for (const row of t.rows) {
        const text = (fn >= 0 && plain(row[fn] ?? '')) || t.before || t.after;
        if (!text) continue;
        for (const i of [sku, name]) if (i >= 0 && plain(row[i] ?? '')) found.set(plain(row[i]).toLowerCase(), text);
      }
    }
  }
  return found;
}

export function parsePrices(docs) {
  const out = [], described = catalogue(docs);
  for (const [set, file] of Object.entries(SOURCES)) {
    if (!docs.has(file)) continue;
    const before = out.length;
    for (const t of tables(docs.get(file))) {
      const col = names => t.headers.findIndex(h => names.includes(h));
      const price = col(PRICE), name = col(NAME), sku = col(['SKU', 'Lot']);
      if (IGNORED.includes(t.headers.slice(0, 2).join('|'))) continue;
      if (price < 0 || (name < 0 && sku < 0))
        throw new Error(`${file}: unknown table under "${t.heading}" (${t.headers.join(' | ')}). Teach site/build/prices.mjs to read or ignore it.`);
      const cost = col(COST), desc = col(DESCRIPTION), grade = col(['Grade', 'Grade / rarity']), rarity = col(['Rarity']);
      const used = new Set([price, name, sku, cost, desc, grade, rarity]);
      for (const row of t.rows) {
        const cell = i => i < 0 ? null : plain(row[i] ?? '') || null;
        const label = cell(name) ?? cell(sku);
        if (!label || /^(sub)?total\b/i.test(cell(0) ?? '') || /^(sub)?total\b/i.test(label)) continue;
        const code = cell(sku);
        // The ring table has SKUs but no product column.
        const title = name >= 0 ? label : /^GS-[RE]\d/.test(code) ? 'Spatial storage ring' : `${t.heading} ${code}`;
        out.push({
          set, family: t.path[1] ?? t.path[0], section: t.heading, sku: code, name: title,
          grade: cell(grade), rarity: cell(rarity), priceLabel: t.headers[price], price: cell(price),
          cost: cell(cost), costStatus: costStatus(cell(cost)),
          // Reference price tables carry section-wide caveats, not item descriptions.
          description: set === 'reference' ? null : cell(desc) ?? t.after ?? described.get((code ?? title).toLowerCase()) ?? null,
          extra: Object.fromEntries(t.headers.map((h, i) => [h, i]).filter(([h, i]) => !used.has(i) && h !== '#' && cell(i)).map(([h, i]) => [h, cell(i)])),
          source: {file, heading: t.heading},
        });
      }
    }
    if (out.length === before) throw new Error(`${file}: no prices found`);
  }
  return out;
}
