/** /llms.txt: guía para asistentes de IA (antes la generaba Rank Math). Se genera con el contenido actual. */
import { entradas, paginas } from '../lib/contenido.js';
export function GET() {
  const W = 'https://dondigital.es';
  const n = (t: string) => t.replace(/\s*\|\s*DonDigital$/, '');
  const txt = [
    '# DonDigital', '',
    '> Agencia de marketing digital e informática con base en Ceuta que trabaja en toda España: diseño web, tiendas online, SEO, redes sociales, publicidad, branding, informática, inteligencia artificial y Delegado de Protección de Datos.', '',
    '## Sitemaps', `- [XML Sitemap](${W}/sitemap-index.xml): todas las páginas indexables.`, '',
    '## Entradas', ...entradas().map((e) => `- [${e.h1}](${W}${e.url}): ${e.descripcion}`), '',
    '## Páginas', ...paginas().map((p: any) => `- [${n(p.seo.t)}](${W}${p.u}): ${p.seo.d}`), '',
  ].join('\n');
  return new Response(txt, { headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
}
