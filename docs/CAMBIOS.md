# Registro de cambios

## 2026-12-05
- Arranque del proyecto en Astro a partir de la vista previa v27 de la home.
- Home: hero azul, cinta de logos, 4 proyectos destacados, servicios, IA, proceso, Kit Digital, DPO y opiniones.
- SEO de la home igual que la web actual (title, description, OG, JSON-LD con CIF, horario y catálogo de servicios).
- Seguridad: CSP sin JS en línea, HSTS, Consent Mode v2, tipografía servida en local.
- Vista previa en GitHub Pages con noindex.

## 2026-12-07
- Proyectos: las cuatro portadas siguen el mismo sistema (color de la marca, logo arriba a la izquierda, paleta abajo y una pieza que sale del borde). Óptica Andalus y Ameller en vectorial; Rentmacon y Creaciones Arcoíris con capturas reales de su web en móviles.

## 2026-12-08 · Home con el sistema de la web del Puerto de Benalmádena
- Nuevo sistema de diseño (src/styles/global.css): ancho 1840 px, gris alterno #F5F5F7, botones en píldora de 56 px, titulares a dos tonos, radios 28–32 px. Acento: azul DonDigital.
- Animaciones con GSAP + ScrollTrigger y desplazamiento suave con Lenis (src/scripts/animaciones.js). Respeta prefers-reduced-motion.
- Modales con SweetAlert2 (src/scripts/avisos.js): «Pide presupuesto» y «Agendar videollamada». La vista previa no envía ni guarda nada; queda pendiente el envío a MADOS.
- Cabecera transparente que se fija al bajar y menú a pantalla completa en azul (src/scripts/ui.js).
- public/js/anim.js: estados iniciales de las animaciones antes de pintar (archivo propio por la CSP).
- Nuevo destino de compilación `npm run build:previa` (como Pages, servido en la raíz).

## 2026-12-08 · Migración del contenido
- Las 108 URL de WordPress (70 páginas y 38 entradas) se generan con la misma ruta, con su title, description, Open Graph y JSON-LD originales. Redirecciones 301 en public/.htaccess e inventario en docs/URLS.md.

## 2026-12-08 · Paso a Tailwind CSS v4 y limpieza
- Tailwind CSS v4 con @tailwindcss/vite. Los tokens de marca están en @theme (global.css); los estilos propios de cada componente pasan a clases de Tailwind en su .astro y desaparecen los bloques <style>.
- Componentes compartidos en @layer components (botones, titulares, rejillas, cajas, formularios, preguntas frecuentes). Nuevo componente Faq.astro, que sustituye tres copias del acordeón.
- Arreglos: el botón «Ver web» de los casos (Rentmacon y demás) mostraba la URL como título; las listas de los artículos vuelven a tener viñetas; el enlace a la política de privacidad del modal apuntaba a la URL antigua; las páginas sin imagen propia para compartir apuntaban a una imagen que no existía.
- Página 404 rehecha con el sistema actual (enlaces a inicio y mapa del sitio).
- Fuera lo que ya no se usaba: imágenes de proyectos, mockups y Kit Digital de diseños anteriores, herramientas/mockups, iconos y servicios sin uso, carruseles y contadores de animaciones.js, src/data/especiales/inicio.json.
- Todo el código comentado: cabecera en cada archivo y explicación de cada bloque.
- Unificado el tamaño del h1 de las páginas interiores (clase .h1-pagina).
