/** Servicios y su URL (mismas URL que la web en WordPress). Lo usan menú, pie y home. */
export const URL_SERVICIO = {
  'Diseño web': '/servicios/diseno-web/',
  'Tiendas online': '/diseno-tienda-online/',
  'Ecommerce a medida': '/diseno-ecommerce/',
  'Mantenimiento web': '/mantenimiento-web/',
  'Branding y logotipo': '/branding-e-identidad-de-marca/',
  'Posicionamiento SEO': '/posicionamiento-seo/',
  'Google Ads y Meta Ads': '/gestion-de-campana/',
  'Vídeos y redes sociales': '/gestion-de-redes-sociales/',
  'Redes sociales': '/gestion-de-redes-sociales/',
  'Vídeos para redes': '/produccion-audiovisual/',
  'Marketing digital': '/marketing-digital/',
  'Informática y ciberseguridad': '/servicios-informaticos/',
  'Mantenimiento informático': '/servicios-informaticos/',
  'Ciberseguridad': '/ciberseguridad-para-empresas/',
  'Inteligencia artificial': '/inteligencia-artificial-para-empresas/',
  'Digitalización y Odoo': '/digitalizacion-de-empresas/',
  'Protección de datos': '/delegado-proteccion-datos/',
  'Protección de datos (DPO)': '/delegado-proteccion-datos/',
};
export const urlServicio = (n) => URL_SERVICIO[n] ?? '/servicios/';
