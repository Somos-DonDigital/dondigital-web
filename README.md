# dondigital.es · Astro + Tailwind CSS

Web de **DonDigital** (dondigital.es) hecha con [Astro](https://astro.build) y [Tailwind CSS v4](https://tailwindcss.com): genera HTML estático que se sube a LucusHost. Sin WordPress, sin base de datos en la web y sin nada guardado en el navegador por nuestro código.

- **Producción:** https://dondigital.es (LucusHost, LiteSpeed).
- **Vista previa:** GitHub Pages o artefacto de Claude, siempre con `noindex` y sin terceros.

## Puesta en marcha

```bash
npm ci                 # instala dependencias exactas
npm run dev            # servidor local en http://localhost:4321
npm run build          # compila producción en dist/ (con sitemap)
npm run build:pages    # vista previa para GitHub Pages (base /dondigital-web/)
npm run build:previa   # vista previa servida en la raíz (artefacto de Claude)
```

Requiere Node 20 o superior.

## Estructura

| Ruta | Qué hay |
|---|---|
| `src/layouts/Base.astro` | `<head>` común: SEO, canonical, Open Graph, JSON-LD, Cookiebot y GTM con Consent Mode. Cabecera, contenido y pie. |
| `src/components/` | Piezas reutilizables: `Cabecera`, `Pie`, `Logo`, `Icono`, `Foto`, `Faq`, `Formulario`, `Opiniones`, y las plantillas `Entrada` (blog), `Caso` (proyectos), `Calculadora` y `Pagina` (páginas sueltas). |
| `src/components/servicio/` | Plantilla `Servicio` de las 51 páginas de servicio y ciudad, con un componente por tipo de bloque (`Hero`, `Checks`, `Planes`, `Pasos`, `Datos`, `Tarjetas`, `Lista`, `Caso`, `Otros`, `Proyectos`, `Kit`, `Relacionados`, `Contacto`). |
| `src/pages/` | Una página por archivo. La URL sale del nombre. `[...ruta].astro` genera todas las URL migradas de WordPress. |
| `src/content/blog/` | Entradas del blog en Markdown (migradas de WordPress). |
| `src/data/paginas/` | Páginas de servicio y ciudad (por bloques), casos y páginas sueltas, en JSON. Las de servicio las genera `migracion/servicios/convertir.py`. |
| `src/data/especiales/` | Datos de las páginas con plantilla propia (calculadoras, contacto, legal…). |
| `src/data/empresa.js` | Datos de la empresa (teléfono, horario, redes, IDs de GTM y Cookiebot). **Se cambian solo aquí.** |
| `src/data/servicios.js` | Lista única de servicios (nombre, descripción, URL y área) para el menú y el pie. |
| `src/data/opiniones.js` | Opiniones de Google que se muestran en la web. |
| `src/lib/contenido.js` | Lectura del contenido migrado y conversión de Markdown. |
| `src/styles/global.css` | Tokens de Tailwind (`@theme`) y componentes compartidos. |
| `src/scripts/` | `ui.js` (cabecera y menú), `animaciones.js` (GSAP + Lenis), `avisos.js` (modales y formularios). |
| `public/` | Imágenes propias, `js/` que va antes de pintar, `.htaccess`, `locations.kml`. |
| `migracion/` | Inventario de URL de WordPress y scripts que generaron el contenido. |
| `docs/` | Seguridad, despliegue, URLs y registro de cambios. |

## Estilos con Tailwind

- Los **tokens** (colores, radios, curvas, puntos de corte) están en `@theme` de `src/styles/global.css` y generan sus clases: `bg-azul`, `text-tinta-2`, `rounded-xl`, `ease-dd`…
- Lo que se repite en muchas páginas es un **componente** en `global.css`: `.btn`, `.h1`/`.h2`/`.h3`, `.wrap`, `.sec`, `.cabeza`, `.rejilla`, `.caja`, `.tarjeta`, `.campo`, `.faq`…
- Lo que solo usa un componente va con **clases de Tailwind** en su propio `.astro`.
- El diseño va de escritorio a móvil: se usan los prefijos `max-*` (`max-lg:` = menos de 900 px).
- El HTML que no escribimos nosotros (Markdown de los artículos y modales de SweetAlert2) se estiliza con `.prosa` y `.swal2-*`.

## Reglas de la casa

- Español de España en todos los textos.
- Nada de JS en línea (la CSP lo bloquea): los scripts van en archivo.
- Nada de cookies ni `localStorage` desde nuestro código.
- No se cambia ninguna URL sin su redirección 301 en `public/.htaccess` (ver `docs/URLS.md`).
- Cada cambio va con su línea en `docs/CAMBIOS.md`.
- Antes de publicar en producción, se revisa en la vista previa.

Más detalle en [`docs/`](docs/).
