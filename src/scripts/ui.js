/**
 * Comportamiento común: cabecera que se fija al hacer scroll, menú a pantalla
 * completa (diálogo accesible), carruseles y acciones de los modales.
 * Nada se guarda en el navegador.
 */
import { enlazarAcciones, enlazarFormularios } from './avisos.js';

/* Cabecera: transparente arriba; pasado el límite se fija en blanco entrando desde arriba */
function cabecera() {
  const cab = document.querySelector('[data-cab]');
  if (!cab) return;
  const limite = () => (innerWidth > 900 ? 260 : 160);
  let pendiente = false;
  const actualizar = () => {
    pendiente = false;
    const y = scrollY, fija = cab.classList.contains('cab--fija');
    if (!fija && y > limite()) {
      cab.classList.add('cab--sin-trans', 'cab--fija', 'cab--oculta');
      void cab.offsetHeight;
      cab.classList.remove('cab--sin-trans');
      requestAnimationFrame(() => cab.classList.remove('cab--oculta'));
    } else if (fija && y <= 4) cab.classList.remove('cab--fija', 'cab--oculta');
  };
  addEventListener('scroll', () => { if (!pendiente) { pendiente = true; requestAnimationFrame(actualizar); } }, { passive: true });
  actualizar();
}

/* Menú: Esc, foco atrapado y bloqueo de scroll */
function menu() {
  const m = document.getElementById('menu'), abrir = document.querySelector('[data-menu-abrir]');
  if (!m || !abrir) return;
  const focables = () => [...m.querySelectorAll('a, button')];
  const cerrar = () => { m.hidden = true; document.documentElement.style.overflow = ''; abrir.setAttribute('aria-expanded', 'false'); abrir.focus(); };
  abrir.addEventListener('click', () => { m.hidden = false; document.documentElement.style.overflow = 'hidden'; abrir.setAttribute('aria-expanded', 'true'); focables()[0]?.focus(); });
  m.querySelector('[data-menu-cerrar]')?.addEventListener('click', cerrar);
  m.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') cerrar();
    if (e.key !== 'Tab') return;
    const f = focables(), a = f[0], z = f[f.length - 1];
    if (e.shiftKey && document.activeElement === a) { e.preventDefault(); z.focus(); }
    else if (!e.shiftKey && document.activeElement === z) { e.preventDefault(); a.focus(); }
  });
  m.querySelectorAll('a, [data-accion]').forEach((a) => a.addEventListener('click', () => { if (!m.hidden) cerrar(); }));
}

/* Carruseles: scroll-snap nativo; las flechas solo avanzan */
function carruseles() {
  document.querySelectorAll('[data-carrusel]').forEach((c) => {
    const pista = c.querySelector('.carrusel__pista');
    const [prev, next] = c.querySelectorAll('.carrusel__btn');
    const paso = () => (pista.firstElementChild?.offsetWidth ?? 300) + 24;
    const estado = () => { prev.disabled = pista.scrollLeft < 8; next.disabled = pista.scrollLeft + pista.clientWidth > pista.scrollWidth - 8; };
    [prev, next].forEach((b) => b.addEventListener('click', () => pista.scrollBy({ left: paso() * Number(b.dataset.dir), behavior: 'smooth' })));
    pista.addEventListener('scroll', estado, { passive: true });
    estado();
  });
}

/* Pie: en móvil las columnas empiezan cerradas (acordeón) */
function acordeonesPie() {
  if (!matchMedia('(max-width: 700px)').matches) return;
  document.querySelectorAll('.pie__col').forEach((d) => (d.open = false));
}

export function iniciarUI() { cabecera(); menu(); carruseles(); acordeonesPie(); enlazarAcciones(); enlazarFormularios(); }
