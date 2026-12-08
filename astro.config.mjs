// @ts-check
/**
 * Configuración de Astro para dondigital.es
 *
 * Dos destinos de compilación:
 *  - Producción (por defecto): https://dondigital.es, se sube /dist a public_html de LucusHost.
 *  - Vista previa en GitHub Pages: DESTINO=pages → https://somos-dondigital.github.io/dondigital-web/
 *    con noindex (ver src/layouts/Base.astro y public/robots.txt generado en la compilación).
 */
import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

const esPages = process.env.DESTINO === 'pages';
// Vista previa como artefacto de Claude: como Pages (noindex, sin terceros) pero servida en la raíz
const esPrevia = esPages || process.env.DESTINO === 'previa';

export default defineConfig({
  site: esPages ? 'https://somos-dondigital.github.io' : 'https://dondigital.es',
  base: esPages ? '/dondigital-web/' : '/',
  trailingSlash: 'always',          // mismas URL que WordPress: /servicio/ con barra final
  build: { format: 'directory', inlineStylesheets: 'auto' },
  compressHTML: true,
  // El sitemap solo se genera para producción; la vista previa no debe indexarse.
  integrations: esPrevia ? [] : [sitemap({ filter: (u) => !u.endsWith('/404/') })],
  vite: {
    define: { 'import.meta.env.ES_PAGES': JSON.stringify(esPrevia) },
    // Todos los scripts como archivo externo: la CSP no permite JS en línea.
    build: { assetsInlineLimit: 0 },
  },
});
