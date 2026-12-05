# Despliegue

## Vista previa (GitHub Pages)
Automática en cada push a `main` (`.github/workflows/pages.yml`). Lleva `noindex` y `robots.txt` con `Disallow: /`, y el canonical apunta a dondigital.es.

Primera vez: en el repositorio, *Settings → Pages → Source: GitHub Actions*.

## Producción (LucusHost)
1. `npm ci && npm run build`
2. Subir **el contenido** de `dist/` a `public_html/` (incluye `.htaccess`).
3. Comprobar: home, 404, `robots.txt`, `sitemap-index.xml`, cabeceras (securityheaders.com) y consola sin errores de CSP.
4. Search Console: enviar el sitemap y vigilar cobertura las semanas siguientes.

Antes del primer paso a producción hay que tener todas las URL actuales migradas o redirigidas (ver `docs/URLS.md`).
