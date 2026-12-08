/* Antes de pintar: activa los estados iniciales de las animaciones (ver src/scripts/animaciones.js).
   Archivo propio y no en línea por la CSP. Si las animaciones no arrancan en 4 s, se retira. */
(function () {
  var h = document.documentElement;
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  h.classList.add('anim');
  setTimeout(function () { if (!window.__anim) h.classList.remove('anim'); }, 4000);
})();
