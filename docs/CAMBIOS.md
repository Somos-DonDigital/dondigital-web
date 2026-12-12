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

## 2026-12-08 · Páginas de servicio con la distribución de la web actual
- Las 51 páginas de servicio y ciudad se vuelven a extraer de dondigital.es por bloques (migracion/servicios/extraccion.json) y se montan con la plantilla components/servicio/Servicio.astro: cabecera con foto y burbujas, lo que incluye, planes con precio, pasos, cifras, tipos de proyecto, por qué DonDigital, proyectos, opiniones, preguntas frecuentes y formulario final (#te-llamamos).
- Las páginas sin foto propia usan la de su servicio principal (p. ej. las de diseño web por ciudad).
- Planes de mantenimiento al final de las páginas de diseño web y tienda online, que antes se perdían.
- Corregida la errata «Tu web en Barbate» en las páginas de diseño web de Málaga y Estepona.
- Menú y pie con los 16 servicios (antes faltaban Diseño web WordPress, Ecommerce a medida, Mantenimiento WordPress, Marketing digital, Ciberseguridad y Vídeos para redes), desde una lista única en src/data/servicios.js.
- El modal de presupuesto incluye Mantenimiento web y Digitalización y Odoo, y se abre con el servicio de la página ya elegido.
- Opiniones en un componente común (home y servicios).

## Fotos del hero y versión móvil de servicios
- Previa: las 9 fotos de cabecera de la web actual se sirven locales en el artefacto (su CSP bloquea imágenes remotas). En producción siguen en /wp-content del hosting.
- Móvil: el hero enseña la cifra y la ventaja sobre la foto (más pequeñas) y pasa a cuadrado en pantallas estrechas.
- Móvil: planes y opiniones se deslizan en horizontal (clase `.carril`) en vez de apilarse.
- Móvil: en los pasos, el número va junto al título para ahorrar alto.

## Megamenú y fuera la página /servicios/
- Cabecera de escritorio con la estructura de la web en WordPress: Servicios (megamenú con todos los servicios por áreas, tarjeta destacada que rota, teléfono, WhatsApp y «Dónde trabajamos»), Proyectos, Kit Digital, Agencia, Herramientas y Blog. Datos en src/data/navegacion.js.
- Móvil y tableta: menú a pantalla completa con los servicios en acordeones por área y el resto de secciones.
- La página /servicios/ desaparece: 301 a /#servicios en .htaccess. El convertidor de migración la salta.

## Bloques en azul más limpios, motivos de mantenimiento y fuera Odoo de «por qué»
- Bloques de motivos en azul: línea fina blanca, título en peso normal y texto más grande.
- /mantenimiento-web/: seis motivos propios del servicio (convertir.py, PORQUE).
- Ya no trabajamos con Odoo: el motivo «Odoo en nuestro día a día» pasa a «Todo en el mismo equipo» en las 10 páginas que lo tenían (convertir.py, SIN_ODOO). Quedan otras menciones a Odoo pendientes de decidir.

## Textos de servicios: sin Odoo, propuesta en directo y motivos por servicio
- migracion/servicios/ajustes.py: todos los ajustes de contenido (lo usa convertir.py; también se puede lanzar solo).
- Odoo fuera de toda la web: textos, SEO, JSON-LD, menú, formulario y blog. /digitalizacion-de-empresas/ reescrita (misma URL).
- «Te enviamos la propuesta por escrito» → «te presentamos la propuesta en directo».
- Fuera: «puedes venir a vernos» (no hay oficina), «sin sistemas de tickets» (tenemos centro de soporte), «precios desde publicados», «cuánto cuesta» donde no hay precio.
- Bloques «por qué»: seis motivos propios de cada servicio (y versión por ciudad); sin «5,0 en Google», que ya va en las opiniones.
- DPO: precio como «desde 475 € al año», nunca como precio cerrado (etiqueta «Desde» en la tarjeta).

## Áreas de servicios como en la web actual
- Diseño y web, Marketing digital, Informática y empresa (antes Web y marca, Marketing, Tecnología). Cada área enlaza a su página (data/servicios.js, campo u).
- Marketing digital deja de ser un servicio de la lista y pasa a ser el título de su área, como en WordPress. En el pie y en el menú móvil sale primero en su lista.

## Caso con nombre largo y cabecera fija
- Caso destacado: si el dato es un nombre (más de 6 letras) va más pequeño y no invade el texto. «ApascideCeuta» → «Apascide Ceuta».
- Cabecera fija casi opaca (96 %) para que no se transparente el contenido al hacer scroll.

## Tarjetas de planes más anchas y cabecera fija sólida
- Un solo plan (DPO, ecommerce a medida): tarjeta a todo el ancho en horizontal, con lo que incluye en dos columnas.
- Tres planes: por debajo de 1100 px pasan a carril deslizable (.carril--planes) en vez de encogerse.
- Cabecera fija en blanco sólido (sin transparencia).

## Burbujas de la cabecera propias de cada página
- ajustes.py (CHIPS y CHIPS_CIUDAD): pregunta del cliente, respuesta, ventaja y, solo con dato real, una cifra (N.º 1 Rentmacon, AEPD-DPD, partner ThreatDown y LastPass, agentes digitalizadores). Ya no hay dos páginas con las mismas.
- Pendiente: foto propia para cada página (ahora varias comparten foto o no tienen).

## Home: sección partner ThreatDown
- Nueva sección azul entre servicios y opiniones: partners de ThreatDown (y LastPass), con botón «Proteger mi empresa» a /ciberseguridad-para-empresas/ y «o llámanos».
- El logo oficial se pone dejando el archivo en public/img/partners/threatdown.svg; mientras no esté, sale el nombre en texto.
- Logo oficial de ThreatDown (de threatdown.com) en public/img/partners/threatdown.webp.
- Caja del logo de ThreatDown: logo recortado al contenido y textos pegados al logo (antes quedaba mucho aire).
- Sección ThreatDown sin LastPass (el tercer punto pasa a «Formación a tu equipo contra el phishing»).
- Menú: píldora «Partner oficial + logo ThreatDown» en la franja inferior del megamenú y bajo los servicios del menú móvil; enlaza a ciberseguridad.

## Página /threatdown/ y captación en la home
- Nueva página /threatdown/ (src/data/paginas/threatdown.json, plantilla de servicio): qué incluye, cuatro pasos, por qué con DonDigital, opiniones, preguntas y formulario de equipos. Schema Service + FAQPage.
- Formulario.astro: variante «equipos» (nombre, empresa, correo, teléfono, número de equipos en píldoras y mensaje opcional). Como el resto, aún no envía nada hasta conectar MADOS.
- Home: la sección de ThreatDown lleva el formulario a la derecha, la píldora con el logo y el enlace «Todo sobre ThreatDown».
- Menú (escritorio y móvil): la píldora de ThreatDown lleva a /threatdown/. Ciberseguridad e informática enlazan a ella en «relacionados».
- ThreatDown: «Partner oficial» más grande y en seminegrita para equilibrar con el logo (home y menú). Textos con palabras clave de búsqueda: «antivirus para empresas», «Malwarebytes para empresas», «ransomware», «Windows, Mac y servidores»; fuera copias y formación. Title y H1 de /threatdown/ por «antivirus para empresas ThreatDown».

## Home: sección DPO
- Entre ThreatDown y opiniones, fondo gris: texto con palabras clave (DPO externo, RGPD, AEPD) y tarjeta azul «Servicio DPO · Desde 475 € al año» con el sello AEPD-DPD, lo que incluye y el botón «Quiero contratar un DPO» (abre el modal con el servicio marcado) + «o llámanos». Enlace a /delegado-proteccion-datos/.
- Home DPO: copy de compra y SEO («Contrata tu DPO externo y cumple el RGPD desde el primer día», sanción de la AEPD, nombramiento en tu nombre, adaptación al RGPD), enlaces a «¿Es obligatorio el DPO?» y a la página del servicio, tarjeta «DPO externo para tu empresa» y botón «Contratar mi DPO».
- Home DPO simplificado: «¿Tu empresa cumple la ley de protección de datos? Si no, la AEPD puede sancionarte.», una frase, un enlace; tarjeta «Delegado de Protección de Datos» con 3 puntos. Sin «externo».
- Home DPO: composición centrada distinta a ThreatDown (sello AEPD-DPD grande en círculo azul, titular centrado y barra blanca horizontal con precio, 3 puntos y botón).
- Pie: solo los sellos (AEPD-DPD sin texto), en un grupo preparado para poner el distintivo ENS al lado. Home DPO: marca del Esquema original en naranja, sin fondo.
- Home servicios: tres categorías como la web actual (Web y marca, Marketing, Tecnología), 9 servicios con icono y enlace, sin mayúsculas, «Protección de datos (DPO)», efecto azul al pasar. Menú: DPO sin «externo».
- Pie: bloque «¿Hablamos? →» + «Si buscas un proveedor, hay muchos. Si buscas un socio digital, hablemos.» como la web actual; ambos abren el presupuesto.
- Pie rehecho con la estructura de la web actual (¿Hablamos?, texto, botones, 12 servicios numerados en 3 columnas, contacto/redes/legales, datos registrales y sello AEPD-DPD) y el logo DonDigital grande abajo. «Digitalización y Odoo» → «Digitalización de empresas». Añadidos LinkedIn y ¿Cuál es mi IP?.
- Formularios con campos rellenos en gris claro; el de antivirus con cabecera «Pide tu presupuesto de antivirus» y ejemplos en los campos. Caja del DPO en azul con texto blanco.
- Vista previa en GitHub Pages: las imágenes de /wp-content se descargan en la compilación y se sirven desde la propia previa (scripts/imagenes-pages.mjs).
- Páginas de servicio: aire bajo la imagen de cabecera antes de la siguiente sección.
- Política de privacidad: la marca AEPD-DPD a tamaño de sello (140 px).
- Ancho: contenido de 1160 px como el lienzo de 1440 px de Belén (antes hasta 1840 px); h1 máx. 90 px y h2 máx. 56 px; la bombilla del hero se ancla al contenido.
- Revisión general tras el ancho de 1160: h1 máx. 76 px; casos de proyecto con sus galerías de fotos (sacadas de la web actual); filas de proyectos con miniatura; sección «Proyectos» con fotos en la home (carril en móvil); dos secciones seguidas del mismo color pasan la segunda a blanco; formulario de contacto en blanco con borde cuando la sección anterior es gris; «por escrito» → «en directo» en calculadora, presupuesto de tienda y blog.
- Estilo «fino», como los documentos corporativos (mandato SEPA): títulos y botones en peso 500, campos de formulario con línea inferior en vez de caja gris, etiquetas en peso medio, píldoras con borde fino y esquinas más contenidas (8–20 px).

## 2026-12-12 · Institucional v3
- Anchos alternos al estilo Var Group: hero a pantalla completa, bloques 50/50 a sangre (áreas, empresa), casos de borde a borde con caja encima.
- Renders de marca propios en public/img/inst (generador en scripts/renders/gen.py).
- Ancho general a 1320 px de contenido (antes 1160).
- Institucional: servicios en rejilla sobre foto a sangre (estilo Var Group), casos con fotos de 1600 px, fuera la caja de datos mercantiles.
- Ancho fluido (estilo Astro + GSAP): margen lateral clamp(20px, 2.8vw, 56px) y tope de 1760 px de contenido.
- Tamaños de letra fluidos en rem + vw (guía de Google, WCAG 1.4.4): crecen con el zoom; script scripts/fluido.py.
