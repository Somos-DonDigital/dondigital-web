/**
 * Utilidades de contenido migrado desde WordPress.
 *  - entradas(): entradas del blog (src/content/blog/*.md con frontmatter en JSON por línea)
 *  - paginas(): páginas por secciones y casos (src/data/paginas/*.json)
 *  - especial(slug): datos de las páginas con plantilla propia (src/data/especiales)
 *  - img(): las imágenes siguen en /wp-content/uploads del mismo hosting (no se mueven,
 *    así no se pierde ninguna URL de imagen). En la vista previa se sirven desde dondigital.es.
 *  - md(): Markdown → HTML (marked) con anclas {#id}, bloque :::resumen e imágenes.
 */
import { marked } from 'marked';

const PREVIA = import.meta.env.ES_PAGES;
export const img = (src = '') => (PREVIA && src.startsWith('/wp-content') ? `https://dondigital.es${src}` : src);

function frontmatter(raw) {
  const m = raw.match(/^---\n([\s\S]*?)\n---\n/);
  const datos = {};
  for (const l of m[1].split('\n')) {
    const i = l.indexOf(': ');
    if (i > 0) datos[l.slice(0, i)] = JSON.parse(l.slice(i + 2));
  }
  return { datos, cuerpo: raw.slice(m[0].length) };
}

const crudos = import.meta.glob('../content/blog/*.md', { query: '?raw', import: 'default', eager: true });
export function entradas() {
  return Object.values(crudos)
    .map((raw) => { const { datos, cuerpo } = frontmatter(raw); return { ...datos, cuerpo }; })
    .sort((a, b) => (b.fecha || '').localeCompare(a.fecha || ''));
}

const jsonPaginas = import.meta.glob('../data/paginas/*.json', { import: 'default', eager: true });
export const paginas = () => Object.values(jsonPaginas);

const jsonEspeciales = import.meta.glob('../data/especiales/*.json', { import: 'default', eager: true });
export const especial = (slug) => jsonEspeciales[`../data/especiales/${slug}.json`];

/** Markdown de las entradas → HTML */
export function md(texto) {
  let t = texto
    // Bloque «En 30 segundos»
    .replace(/:::resumen\n([\s\S]*?)\n:::/g, (_, l) => `<aside class="resumen"><p class="resumen__t">En 30 segundos</p>\n\n${l}\n\n</aside>`)
    // ### Título pegado a su subtítulo (restos de Elementor): «Web nuevaDominio…»
    .replace(/^(###\s.*?[a-záéíóúñ0-9)])([A-ZÁÉÍÓÚÑ¿][^\n]*)$/gm, '$1\n\n*$2*');
  let html = marked.parse(t, { gfm: true });
  // Anclas originales: «## Título {#id}»
  html = html.replace(/<h([23])>(.*?)\s*\{#([\w-]+)\}<\/h\1>/g, '<h$1 id="$3">$2</h$1>');
  html = html.replace(/<h2>(.*?)<\/h2>/g, (_, t) => `<h2 id="${slug(t)}">${t}</h2>`);
  html = html.replace(/src="(\/wp-content[^"]+)"/g, (_, s) => `src="${img(s)}" loading="lazy" decoding="async"`);
  // Enlaces externos en pestaña nueva
  html = html.replace(/<a href="(https?:\/\/(?!dondigital\.es)[^"]+)"/g, '<a href="$1" target="_blank" rel="noopener"');
  return html;
}

export const slug = (t) => t.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/<[^>]+>/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');

/** Índice de la entrada a partir de sus h2 ya con id */
export const indice = (html) => [...html.matchAll(/<h2 id="([^"]+)">(.*?)<\/h2>/g)].map((m) => ({ id: m[1], t: m[2].replace(/<[^>]+>/g, '') }));

export const fechaLarga = (f) => (f ? new Date(f).toLocaleDateString('es-ES', { day: 'numeric', month: 'long', year: 'numeric' }) : '');
