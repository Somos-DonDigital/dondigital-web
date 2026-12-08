/**
 * Utilidades del contenido migrado desde WordPress.
 *
 *  - entradas():      entradas del blog (src/content/blog/*.md), de la más reciente a la más antigua
 *  - paginas():       páginas por secciones y casos (src/data/paginas/*.json)
 *  - especial(slug):  datos de las páginas con plantilla propia (src/data/especiales/*.json)
 *  - img(src):        URL de una imagen de /wp-content/uploads
 *  - md(texto):       Markdown → HTML
 *  - slug, indice, fechaLarga: ayudas para anclas, índice y fechas
 *
 * Las imágenes se quedan en /wp-content/uploads del mismo hosting: no se mueven,
 * así no se pierde ninguna URL de imagen indexada.
 */
import { marked } from 'marked';

/** true en las vistas previas: las imágenes se piden a dondigital.es */
const PREVIA = import.meta.env.ES_PAGES;
export const img = (src = '') => (PREVIA && src.startsWith('/wp-content') ? `https://dondigital.es${src}` : src);

/**
 * Lee la cabecera de un .md. Formato propio: una línea por campo con el valor
 * en JSON (clave: "valor"), para no depender de un lector de YAML.
 */
function frontmatter(raw) {
  const m = raw.match(/^---\n([\s\S]*?)\n---\n/);
  const datos = {};
  for (const l of m[1].split('\n')) {
    const i = l.indexOf(': ');
    if (i > 0) datos[l.slice(0, i)] = JSON.parse(l.slice(i + 2));
  }
  return { datos, cuerpo: raw.slice(m[0].length) };
}

/* Vite carga todos los archivos al compilar (eager) */
const crudos = import.meta.glob('../content/blog/*.md', { query: '?raw', import: 'default', eager: true });
const jsonPaginas = import.meta.glob('../data/paginas/*.json', { import: 'default', eager: true });
const jsonEspeciales = import.meta.glob('../data/especiales/*.json', { import: 'default', eager: true });

export function entradas() {
  return Object.values(crudos)
    .map((raw) => { const { datos, cuerpo } = frontmatter(raw); return { ...datos, cuerpo }; })
    .sort((a, b) => (b.fecha || '').localeCompare(a.fecha || ''));
}
export const paginas = () => Object.values(jsonPaginas);
export const especial = (slug) => jsonEspeciales[`../data/especiales/${slug}.json`];

/**
 * Markdown de las entradas y de los textos legales → HTML.
 *  - :::resumen … :::      → bloque «En 30 segundos»
 *  - ## Título {#id}        → h2 con el id original de WordPress
 *  - los demás h2           → id automático a partir del texto (para el índice)
 *  - imágenes de WordPress  → carga diferida
 *  - enlaces a otras webs   → pestaña nueva
 */
export function md(texto) {
  let t = texto
    .replace(/:::resumen\n([\s\S]*?)\n:::/g, (_, l) => `<aside class="resumen"><p class="resumen__t">En 30 segundos</p>\n\n${l}\n\n</aside>`)
    // ### Título pegado a su subtítulo (restos de Elementor: «Web nuevaDominio…») → título + subtítulo
    .replace(/^(###\s.*?[a-záéíóúñ0-9)])([A-ZÁÉÍÓÚÑ¿][^\n]*)$/gm, '$1\n\n*$2*');
  let html = marked.parse(t, { gfm: true });
  html = html.replace(/<h([23])>(.*?)\s*\{#([\w-]+)\}<\/h\1>/g, '<h$1 id="$3">$2</h$1>');
  html = html.replace(/<h2>(.*?)<\/h2>/g, (_, t) => `<h2 id="${slug(t)}">${t}</h2>`);
  html = html.replace(/src="(\/wp-content[^"]+)"/g, (_, s) => `src="${img(s)}" loading="lazy" decoding="async"`);
  html = html.replace(/<a href="(https?:\/\/(?!dondigital\.es)[^"]+)"/g, '<a href="$1" target="_blank" rel="noopener"');
  return html;
}

/** Texto → ancla: minúsculas, sin tildes ni etiquetas, palabras unidas con guion */
export const slug = (t) => t.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/<[^>]+>/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');

/** Índice de una entrada a partir de sus h2 (ya con id) */
export const indice = (html) => [...html.matchAll(/<h2 id="([^"]+)">(.*?)<\/h2>/g)].map((m) => ({ id: m[1], t: m[2].replace(/<[^>]+>/g, '') }));

/** 2026-11-27 → «27 de noviembre de 2026» */
export const fechaLarga = (f) => (f ? new Date(f).toLocaleDateString('es-ES', { day: 'numeric', month: 'long', year: 'numeric' }) : '');
