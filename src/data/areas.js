/**
 * Catálogo de servicios de DonDigital en 6 áreas. Lo usan el pie (todas las páginas)
 * y la página institucional. Cada área enlaza a su página; cada servicio, a la suya
 * o a la de su área si no tiene página propia. Solo servicios que existen en la web.
 */
export const AREAS = [
  { t: 'Soporte IT', h: '/servicios-informaticos/', s: [
    ['Soporte remoto', '/servicios-informaticos/'], ['Mantenimiento preventivo', '/servicios-informaticos/'], ['Copias de seguridad', '/servicios-informaticos/'],
    ['Servidores, NAS y redes', '/servicios-informaticos/'], ['Inteligencia artificial', '/inteligencia-artificial-para-empresas/'], ['Digitalización y CRM', '/digitalizacion-de-empresas/'],
  ] },
  { t: 'Ciberseguridad', h: '/ciberseguridad-para-empresas/', s: [
    ['Antivirus ThreatDown', '/threatdown/'], ['Protección de equipos y correo', '/ciberseguridad-para-empresas/'], ['Seguridad web', '/ciberseguridad-para-empresas/'],
    ['Delegado de Protección de Datos', '/delegado-proteccion-datos/'],
  ] },
  { t: 'Web', h: '/servicios/diseno-web/', s: [
    ['Diseño web', '/servicios/diseno-web/'], ['Tienda online', '/diseno-tienda-online/'], ['Web en WordPress', '/diseno-web-wordpress/'], ['Mantenimiento web', '/mantenimiento-web/'],
  ] },
  { t: 'Marketing', h: '/marketing-digital/', s: [
    ['Posicionamiento SEO', '/posicionamiento-seo/'], ['Google Ads y Meta Ads', '/gestion-de-campana/'], ['Redes sociales', '/gestion-de-redes-sociales/'],
  ] },
  { t: 'Marca', h: '/branding-e-identidad-de-marca/', s: [
    ['Naming', '/branding-e-identidad-de-marca/'], ['Logotipo', '/branding-e-identidad-de-marca/'], ['Identidad visual', '/branding-e-identidad-de-marca/'],
  ] },
  { t: 'Audiovisual', h: '/produccion-audiovisual/', s: [
    ['Reels y TikTok', '/produccion-audiovisual/'], ['Vídeo corporativo', '/produccion-audiovisual/'], ['Vídeo de producto', '/produccion-audiovisual/'], ['Eventos y fotografía', '/produccion-audiovisual/'],
  ] },
];
