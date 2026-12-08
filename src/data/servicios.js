/**
 * Servicios de DonDigital: nombre, descripción corta, URL (las mismas que en
 * WordPress) y área. Es la lista única que usan el menú y el pie.
 * Si se añade un servicio, se añade aquí y aparece en los dos sitios.
 */
export const AREAS = [
  {
    area: 'Diseño y web', u: '/servicios/diseno-web/',
    servicios: [
      { n: 'Diseño web', d: 'Webs a medida que traen clientes', u: '/servicios/diseno-web/' },
      { n: 'Diseño web WordPress', d: 'Fáciles de gestionar por tu equipo', u: '/diseno-web-wordpress/' },
      { n: 'Tiendas online', d: 'Listas para vender desde el primer día', u: '/diseno-tienda-online/' },
      { n: 'Ecommerce a medida', d: 'Para catálogos y procesos complejos', u: '/diseno-ecommerce/' },
      { n: 'Mantenimiento web', d: 'Actualizaciones, copias y seguridad', u: '/mantenimiento-web/' },
      { n: 'Mantenimiento WordPress', d: 'Plugins, rendimiento y soporte', u: '/mantenimiento-wordpress/' },
      { n: 'Branding y logotipo', d: 'Una identidad de marca coherente', u: '/branding-e-identidad-de-marca/' },
    ],
  },
  {
    area: 'Marketing digital', u: '/marketing-digital/',
    servicios: [
      { n: 'Posicionamiento SEO', d: 'Aparece en Google donde te buscan', u: '/posicionamiento-seo/' },
      { n: 'Redes sociales', d: 'Grabamos, editamos y publicamos', u: '/gestion-de-redes-sociales/' },
      { n: 'Google Ads y Meta Ads', d: 'Campañas medidas por resultados', u: '/gestion-de-campana/' },
      { n: 'Vídeos para redes', d: 'Reels y vídeo corto para tu marca', u: '/produccion-audiovisual/' },
    ],
  },
  {
    area: 'Informática y empresa', u: '/servicios-informaticos/',
    servicios: [
      { n: 'Mantenimiento informático', d: 'Soporte para equipos, redes y usuarios', u: '/servicios-informaticos/' },
      { n: 'Ciberseguridad', d: 'Protección de equipos, datos y copias', u: '/ciberseguridad-para-empresas/' },
      { n: 'Inteligencia artificial', d: 'Automatiza tareas con IA', u: '/inteligencia-artificial-para-empresas/' },
      { n: 'Digitalización de empresas', d: 'Procesos, CRM y automatización', u: '/digitalizacion-de-empresas/' },
      { n: 'Delegado de Protección de Datos', d: 'DPO certificado y cumplimiento del RGPD', u: '/delegado-proteccion-datos/' },
    ],
  },
];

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
