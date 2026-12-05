# dondigital.es · Astro

Web de **DonDigital** (dondigital.es) hecha con [Astro](https://astro.build): genera HTML estático que se sube a LucusHost. Sin WordPress, sin base de datos en la web y sin nada guardado en el navegador por nuestro código.

- **Vista previa:** https://somos-dondigital.github.io/dondigital-web/ (con `noindex`, se publica sola en cada push a `main`).
- **Producción:** https://dondigital.es (LucusHost, LiteSpeed).

## Puesta en marcha

```bash
npm ci            # instala dependencias exactas
npm run dev       # servidor local en http://localhost:4321
npm run build     # compila producción en dist/
npm run build:pages   # compila la vista previa (base /dondigital-web/, noindex)
```

Requiere Node 20 o superior.

## Estructura

| Ruta | Qué hay |
|---|---|
| `src/layouts/Base.astro` | `<head>` común: SEO, canonical, Open Graph, JSON-LD, Cookiebot y GTM con Consent Mode. |
| `src/components/` | Cabecera, pie y una sección de la home por archivo (`Hero.astro`, `Proyectos.astro`…). |
| `src/pages/` | Una página por archivo. La URL sale del nombre (`servicios/diseno-web/index.astro` → `/servicios/diseno-web/`). |
| `src/styles/global.css` | Estilos de toda la web, por bloques numerados. Lienzo 1440 px, contenido 1296 px, medidas con `clamp()`. |
| `src/scripts/home.js` | Interacción de la home (cinta de logos, opiniones, chat, cabecera). |
| `src/data/empresa.js` | Datos de la empresa (teléfono, horario, redes, IDs de GTM y Cookiebot). **Se cambian solo aquí.** |
| `public/img/` | Imágenes (AVIF + WebP) y logos SVG. |
| `public/js/` | `consentimiento.js` (Consent Mode por defecto) y `gtm.js`. |
| `public/.htaccess` | HTTPS, cabeceras de seguridad (CSP, HSTS…), caché y redirecciones. |
| `docs/` | Seguridad, despliegue, URLs y registro de cambios. |

## Reglas de la casa

- Español de España en todos los textos.
- Nada de JS en línea (la CSP lo bloquea): los scripts van en archivo.
- Nada de cookies ni `localStorage` desde nuestro código.
- Cada cambio va con su línea en `docs/CAMBIOS.md`.
- Antes de publicar en producción, se revisa en la vista previa de GitHub Pages.

Más detalle en [`docs/`](docs/).
