// @ts-check
/**
 * Configuración de Astro para dondigital.es
 *
 * Destinos de compilación (variable DESTINO):
 *  - Producción (por defecto): https://dondigital.es. Se sube /dist a public_html de LucusHost.
 *  - pages:  vista previa en GitHub Pages (https://somos-dondigital.github.io/dondigital-web/).
 *  - previa: vista previa como artefacto de Claude, servida en la raíz.
 * Las dos vistas previas llevan noindex, no cargan terceros (Cookiebot, GTM) y no
 * generan sitemap, para no competir con dondigital.es en Google.
 */
import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';
import tailwindcss from '@tailwindcss/vite';

const esPages = process.env.DESTINO === 'pages';
const esPrevia = esPages || process.env.DESTINO === 'previa';

export default defineConfig({
  site: esPages ? 'https://somos-dondigital.github.io' : 'https://dondigital.es',
  base: esPages ? '/dondigital-web/' : '/',
  trailingSlash: 'always',          // mismas URL que WordPress: /servicio/ con barra final
  build: { format: 'directory', inlineStylesheets: 'auto' },
  compressHTML: true,
  // El sitemap solo se genera en producción
  integrations: esPrevia ? [] : [sitemap({ filter: (u) => !u.endsWith('/404/') })],
  vite: {
    // Tailwind CSS v4: lee las clases de los .astro y genera solo las que se usan
    plugins: [tailwindcss()],
    // import.meta.env.ES_PAGES = true en las vistas previas (noindex, sin terceros)
    define: { 'import.meta.env.ES_PAGES': JSON.stringify(esPrevia) },
    // Todos los scripts como archivo externo: la CSP no permite JS en línea
    build: { assetsInlineLimit: 0 },
  },
});
