# Mockups de proyectos

Escenas en HTML/CSS que se renderizan a PNG con Playwright (2000 × 1500) y se exportan a WebP/AVIF 1600 × 1200 en `public/img/py-*.{webp,avif}`.

- `escena.html` — portátil + móvil con capturas reales de la web del cliente (`?d=captura-escritorio&m=captura-movil&bg=&bg2=`).
- `marca.html` — papelería (carta, sobre y dos tarjetas) con el logotipo (`?bg=&bg2=&c1=&c2=&l1=logo-sobre-c1&l2=logo-sobre-c2`).
- `render.js` — `node render.js escena.html salida.png "d=…&m=…&bg=%23…&bg2=%23…"`.

Capturas de escritorio: 1440 × 900 a escala 2 (1600 × 1000 cosidas). Móvil: 390 × 844 a DPR 2.
