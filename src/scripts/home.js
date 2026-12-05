/* Todo el JS de la home. Sin cookies, sin localStorage, sin librerías de terceros.
   Los menús son popovers nativos (no necesitan JS) y las animaciones son CSS. */
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

/* --- Carrusel accesible (pautas de Modern Web Guidance) ---
   - La pista es scroll nativo con scroll-snap: funciona con ratón, dedo y teclado.
   - Flechas y puntos solo mandan desplazar; el estado se calcula siempre
     desde la posición real del scroll.
   - Al terminar el desplazamiento se anuncia «N de M» a lectores de pantalla.
   - Navegación finita: con dos tarjetas a la vista, al llegar al final
     se desactiva la flecha y el foco pasa a la otra. */
function carrusel({ pista, prev, next, estado, puntos, etiqueta }) {
  const P = document.getElementById(pista);
  const A = document.getElementById(prev), B = document.getElementById(next);
  const S = document.getElementById(estado);
  const M = puntos ? document.getElementById(puntos) : null;
  const items = [...P.children];
  const total = items.length;
  let pendiente = null, ultimoAnunciado = null, raf = 0;

  const inicio = () => parseFloat(getComputedStyle(P).scrollPaddingInlineStart) || 0;
  const maxScroll = () => P.scrollWidth - P.clientWidth;
  const posDe = i => Math.min(items[i].offsetLeft - inicio(), maxScroll());
  const actual = () => {
    if (P.scrollLeft >= maxScroll() - 4) return total - 1; // al final, el último está a la vista
    let mejor = 0, d = Infinity;
    items.forEach((el, i) => { const x = Math.abs(posDe(i) - P.scrollLeft); if (x < d) { d = x; mejor = i; } });
    return mejor;
  };
  const ir = i => { i = Math.max(0, Math.min(total - 1, i)); pendiente = i; marcar(i); P.scrollTo({ left: posDe(i) }); };

  const botones = M ? items.map((el, i) => {
    const b = document.createElement('button');
    b.type = 'button';
    b.setAttribute('aria-label', `Ir a ${el.dataset.nombre}`);
    b.addEventListener('click', () => ir(i));
    M.append(b);
    return b;
  }) : [];
  function marcar(i) { botones.forEach((b, k) => k === i ? b.setAttribute('aria-current', 'true') : b.removeAttribute('aria-current')); }

  function asentar(anunciar) {
    pendiente = null;
    const i = actual();
    marcar(i);
    const enInicio = P.scrollLeft <= 4, enFinal = P.scrollLeft >= maxScroll() - 4;
    // Si se desactiva el botón que tiene el foco, el foco pasa al otro
    if (enInicio && document.activeElement === A) B.focus();
    if (enFinal && document.activeElement === B) A.focus();
    A.disabled = enInicio; B.disabled = enFinal;
    if (anunciar && i !== ultimoAnunciado) S.textContent = `${etiqueta} ${i + 1} de ${total}: ${items[i].dataset.nombre}`;
    ultimoAnunciado = i;
  }

  A.addEventListener('click', () => ir((pendiente ?? actual()) - 1));
  B.addEventListener('click', () => ir((pendiente ?? actual()) + 1));

  // Puntos al día mientras se desliza (una vez por fotograma)
  P.addEventListener('scroll', () => {
    if (pendiente !== null || raf) return;
    raf = requestAnimationFrame(() => { raf = 0; marcar(actual()); });
  }, { passive: true });

  // Fin del desplazamiento: scrollend o, si no existe, scroll con espera
  if ('onscrollend' in window) P.addEventListener('scrollend', () => asentar(true));
  else { let t; P.addEventListener('scroll', () => { clearTimeout(t); t = setTimeout(() => asentar(true), 120); }, { passive: true }); }

  new ResizeObserver(() => asentar(false)).observe(P);
  asentar(false);
}
carrusel({ pista: 'resenas', prev: 'r-prev', next: 'r-next', estado: 'r-estado', etiqueta: 'Opinión' });

/* --- Cabecera: transparente sobre el hero, azul al bajar --- */
const cab = document.querySelector('.top'), marco = document.querySelector('.marco');
new IntersectionObserver(([e]) => cab.classList.toggle('sobre', e.isIntersecting), { rootMargin: '-96px 0px 0px 0px', threshold: 0 })
  .observe(marco);

/* --- Cinta de logos: botón para pausar (WCAG 2.2.2) --- */
const mq = document.getElementById('marquee'), bp = document.querySelector('.logos .pausa');
bp.addEventListener('click', () => {
  const p = mq.classList.toggle('parada');
  bp.setAttribute('aria-pressed', p);
  bp.setAttribute('aria-label', p ? 'Reanudar la cinta de logos' : 'Pausar la cinta de logos');
});

/* --- Chat de WhatsApp que se escribe solo al entrar en pantalla --- */
const msgs = [...document.querySelectorAll('.msg')];
const io = new IntersectionObserver(es => es.forEach(e => {
  if (!e.isIntersecting) return;
  msgs.forEach((m, k) => setTimeout(() => m.classList.add('vis'), reduce ? 0 : 500 + k * 900));
  io.disconnect();
}), { threshold: .35 });
io.observe(document.querySelector('.chat'));
