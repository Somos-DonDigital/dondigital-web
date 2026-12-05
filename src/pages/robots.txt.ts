/**
 * robots.txt generado en la compilación.
 * - Producción: todo indexable y enlace al sitemap.
 * - Vista previa (GitHub Pages): nada indexable, para no duplicar dondigital.es.
 */
import type { APIRoute } from 'astro';

export const GET: APIRoute = () => {
  const cuerpo = import.meta.env.ES_PAGES
    ? 'User-agent: *\nDisallow: /\n'
    : 'User-agent: *\nAllow: /\n\nSitemap: https://dondigital.es/sitemap-index.xml\n';
  return new Response(cuerpo, { headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
};
