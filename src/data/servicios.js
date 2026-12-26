/**
 * Servicios de DonDigital: nombre, descripción corta, URL (las mismas que en
 * WordPress) y área. Es la lista única que usan el menú y el pie.
 * Si se añade un servicio, se añade aquí y aparece en los dos sitios.
 */
import MENU from './menu-servicios.json';

/**
 * Áreas del menú (tipo Microsyscom): cada área con sus grupos y servicios.
 * Se generan con scripts/catalogo-it.py (src/data/menu-servicios.json).
 */
export const MENU_AREAS = MENU;

/** Formato plano por área (n, d, u) para quien lo necesite */
export const AREAS = MENU.map((a) => ({ area: a.area, u: a.u, servicios: a.grupos.flatMap((g) => g.s) }));

/** Todos los servicios en una lista */
export const SERVICIOS = AREAS.flatMap((a) => a.servicios);

/** Nombres que usa el índice de la home y que no coinciden con los del menú */
const ALIAS = {
  'Vídeos y redes sociales': '/gestion-de-redes-sociales/',
  'Informática y ciberseguridad': '/servicios-informaticos/',
  'Protección de datos (DPO)': '/delegado-proteccion-datos/',
};

/** URL de un servicio por su nombre; si no existe, la sección de servicios de la home (ya no hay página /servicios/) */
export const urlServicio = (n) => SERVICIOS.find((s) => s.n === n)?.u ?? ALIAS[n] ?? '/#servicios';
