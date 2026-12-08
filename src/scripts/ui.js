/**
 * Comportamiento común de todas las páginas:
 *  - cabecera que se fija al hacer scroll
 *  - menú a pantalla completa (diálogo accesible)
 *  - columnas del pie en acordeón en móvil
 *  - botones que abren los modales y formularios de la página (scripts/avisos.js)
 * Nada se guarda en el navegador (ni cookies ni localStorage).
 */
import { enlazarAcciones, enlazarFormularios } from './avisos.js';

/**
 * Cabecera: transparente arriba. Pasado el límite se fija en blanco y entra
 * deslizándose desde arriba; al volver arriba del todo recupera su sitio.
 * Clases (estilos en global.css):
 *  .cab--fija      posición fija y fondo blanco
 *  .cab--oculta    fuera de la pantalla, para animar la entrada
 *  .cab--sin-trans quita la transición un instante para no animar el cambio de posición
 */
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
      void cab.offsetHeight; // fuerza el repintado antes de devolver la transición
      cab.classList.remove('cab--sin-trans');
      requestAnimationFrame(() => cab.classList.remove('cab--oculta'));
    } else if (fija && y <= 4) cab.classList.remove('cab--fija', 'cab--oculta');
  };
  // Un cálculo por fotograma como mucho
  addEventListener('scroll', () => { if (!pendiente) { pendiente = true; requestAnimationFrame(actualizar); } }, { passive: true });
  actualizar();
}

/** Menú a pantalla completa: se cierra con Esc, atrapa el foco y bloquea el scroll de la página */
function menu() {
  const m = document.getElementById('menu'), abrir = document.querySelector('[data-menu-abrir]');
  if (!m || !abrir) return;
  const focables = () => [...m.querySelectorAll('a, button, summary')];
  const cerrar = () => {
    m.hidden = true;
    document.documentElement.style.overflow = '';
    abrir.setAttribute('aria-expanded', 'false');
    abrir.focus();
  };
  abrir.addEventListener('click', () => {
    m.hidden = false;
    document.documentElement.style.overflow = 'hidden'; // animaciones.js detiene Lenis al verlo
    abrir.setAttribute('aria-expanded', 'true');
    focables()[0]?.focus();
  });
  m.querySelector('[data-menu-cerrar]')?.addEventListener('click', cerrar);
  m.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') cerrar();
    if (e.key !== 'Tab') return;
    // Al llegar al último elemento, el tabulador vuelve al primero (y al revés)
    const f = focables(), a = f[0], z = f[f.length - 1];
    if (e.shiftKey && document.activeElement === a) { e.preventDefault(); z.focus(); }
    else if (!e.shiftKey && document.activeElement === z) { e.preventDefault(); a.focus(); }
  });
  // Cualquier enlace o botón del menú lo cierra
  m.querySelectorAll('a, [data-accion]').forEach((a) => a.addEventListener('click', () => { if (!m.hidden) cerrar(); }));
}

/**
 * Desplegables de la cabecera (escritorio): se abren al pasar el ratón (con un
 * pequeño retardo al salir, para poder bajar al panel) o al pulsar el botón; se
 * cierran con Esc, pulsando fuera o al abrir otro. Con uno abierto, la cabecera
 * lleva .cab--dd (fondo blanco). Las tarjetas destacadas del megamenú rotan
 * mientras está abierto y se paran al pasar el ratón por encima.
 */
function desplegables() {
  const cab = document.querySelector('[data-cab]');
  const dds = [...document.querySelectorAll('[data-dd]')];
  if (!cab || !dds.length) return;
  const raton = matchMedia('(hover: hover)').matches;
  let abierto = null, temporizador = 0;

  const cerrar = (dd = abierto) => {
    if (!dd) return;
    dd.querySelector('button').setAttribute('aria-expanded', 'false');
    dd.querySelector('.dd').hidden = true;
    if (abierto === dd) abierto = null;
    if (!abierto) cab.classList.remove('cab--dd');
  };
  const abrir = (dd) => {
    clearTimeout(temporizador);
    if (abierto === dd) return;
    cerrar();
    dd.querySelector('button').setAttribute('aria-expanded', 'true');
    dd.querySelector('.dd').hidden = false;
    cab.classList.add('cab--dd');
    abierto = dd;
  };

  dds.forEach((dd) => {
    dd.querySelector('button').addEventListener('click', () => (abierto === dd ? cerrar(dd) : abrir(dd)));
    if (!raton) return;
    dd.addEventListener('mouseenter', () => abrir(dd));
    dd.addEventListener('mouseleave', () => { temporizador = setTimeout(() => cerrar(dd), 180); });
  });
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && abierto) { const b = abierto.querySelector('button'); cerrar(); b.focus(); }
  });
  document.addEventListener('click', (e) => { if (abierto && !abierto.contains(e.target)) cerrar(); });
  // Al salir con el tabulador del desplegable, se cierra
  document.addEventListener('focusin', (e) => { if (abierto && !abierto.contains(e.target)) cerrar(); });

  // Rotación de las tarjetas destacadas
  const caja = document.querySelector('[data-destacados]');
  if (!caja) return;
  const tarjetas = [...caja.querySelectorAll('.dd__dest')], puntos = [...caja.querySelectorAll('.dd__punto')];
  let i = 0, pausa = false;
  caja.addEventListener('mouseenter', () => (pausa = true));
  caja.addEventListener('mouseleave', () => (pausa = false));
  setInterval(() => {
    if (pausa || caja.closest('.dd').hidden || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    tarjetas[i].removeAttribute('data-activo'); tarjetas[i].tabIndex = -1; puntos[i]?.removeAttribute('data-activo');
    i = (i + 1) % tarjetas.length;
    tarjetas[i].setAttribute('data-activo', ''); tarjetas[i].removeAttribute('tabindex'); puntos[i]?.setAttribute('data-activo', '');
  }, 4000);
}

/** Pie: en móvil las columnas de servicios empiezan cerradas (acordeón) */
function acordeonesPie() {
  if (!matchMedia('(max-width: 700px)').matches) return;
  document.querySelectorAll('[data-pie-col]').forEach((d) => (d.open = false));
}

export function iniciarUI() {
  cabecera();
  menu();
  desplegables();
  acordeonesPie();
  enlazarAcciones();
  enlazarFormularios();
}
