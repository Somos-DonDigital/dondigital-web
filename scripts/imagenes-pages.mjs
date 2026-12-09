/**
 * Solo para la vista previa en GitHub Pages.
 * Descarga las imágenes de /wp-content/uploads que la compilación pide a
 * dondigital.es, las deja dentro de dist/ y reescribe las URL para servirlas
 * desde la propia vista previa (hay navegadores que bloquean las imágenes de
 * otro dominio). La web de producción no usa este script.
 */
import { readdir, readFile, writeFile, mkdir } from 'node:fs/promises';
import { join, dirname } from 'node:path';

const DIST = 'dist';
const BASE = '/dondigital-web';
const RE = /https:\/\/dondigital\.es(\/wp-content\/[^"'\s),]+)/g;

async function* html(dir) {
  for (const e of await readdir(dir, { withFileTypes: true })) {
    const p = join(dir, e.name);
    if (e.isDirectory()) yield* html(p);
    else if (p.endsWith('.html')) yield p;
  }
}

const rutas = new Set();
const ficheros = [];
for await (const f of html(DIST)) {
  const s = await readFile(f, 'utf8');
  for (const m of s.matchAll(RE)) rutas.add(m[1]);
  ficheros.push(f);
}

const bien = new Set();
await Promise.all([...rutas].map(async (r) => {
  try {
    const res = await fetch(`https://dondigital.es${r}`);
    if (!res.ok) return console.warn('No se pudo bajar', r, res.status);
    const destino = join(DIST, decodeURI(r));
    await mkdir(dirname(destino), { recursive: true });
    await writeFile(destino, Buffer.from(await res.arrayBuffer()));
    bien.add(r);
  } catch (e) { console.warn('Error', r, e.message); }
}));

for (const f of ficheros) {
  const s = await readFile(f, 'utf8');
  const n = s.replace(RE, (t, r) => (bien.has(r) ? BASE + r : t));
  if (n !== s) await writeFile(f, n);
}
console.log(`Imágenes copiadas: ${bien.size} de ${rutas.size}`);
