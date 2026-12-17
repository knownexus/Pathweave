import fs from 'node:fs';
import {fileURLToPath} from 'node:url';
import {loadSources} from '../build/sources.mjs';

export const ROOT = fileURLToPath(new URL('../../', import.meta.url));
export const MANIFEST = JSON.parse(fs.readFileSync(new URL('../publish.json', import.meta.url), 'utf8'));
let cache;
export const real = () => (cache ??= loadSources(ROOT, MANIFEST).docs);
