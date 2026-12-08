/**
 * Servicios y su URL (las mismas que en la web de WordPress).
 * Lo usan el menú, el pie y el índice de servicios de la home.
 * Varios nombres pueden llevar a la misma página (p. ej. «Redes sociales» y
 * «Vídeos y redes sociales»).
 */
export const URL_SERVICIO = {
  'Diseño web': '/servicios/diseno-web/',
  'Tiendas online': '/diseno-tienda-online/',
  'Mantenimiento web': '/mantenimiento-web/',
  'Branding y logotipo': '/branding-e-identidad-de-marca/',
  'Posicionamiento SEO': '/posicionamiento-seo/',
  'Google Ads y Meta Ads': '/gestion-de-campana/',
  'Vídeos y redes sociales': '/gestion-de-redes-sociales/',
  'Informática y ciberseguridad': '/servicios-informaticos/',
  'Inteligencia artificial': '/inteligencia-artificial-para-empresas/',
  'Digitalización y Odoo': '/digitalizacion-de-empresas/',
  'Protección de datos': '/delegado-proteccion-datos/',
  'Protección de datos (DPO)': '/delegado-proteccion-datos/',
};

/** URL de un servicio; si no está en la lista, la página general de servicios */
export const urlServicio = (n) => URL_SERVICIO[n] ?? '/servicios/';
