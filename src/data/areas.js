/**
 * Catálogo de servicios de DonDigital en 6 áreas. Lo usan el pie (todas las páginas)
 * y la página institucional. Cada área enlaza a su página; cada servicio, a la suya
 * o a la de su área si no tiene página propia. Solo servicios que existen en la web.
 */
export const AREAS = [
  { t: 'Servicios IT', h: '/servicios-it/', s: [
    ['Mantenimiento informático', '/servicios-informaticos/'], ['Soporte técnico', '/servicios-it/soporte-tecnico-informatico/'], ['Mantenimiento preventivo', '/servicios-it/mantenimiento-preventivo/'],
    ['Service Desk y CAU', '/servicios-it/service-desk/'], ['Gestión de sistemas', '/servicios-it/gestion-de-sistemas/'], ['Outsourcing IT', '/servicios-it/outsourcing-it/'],
  ] },
  { t: 'Ciberseguridad', h: '/ciberseguridad-para-empresas/', s: [
    ['Auditoría de seguridad', '/ciberseguridad-para-empresas/auditoria-de-seguridad-informatica/'], ['Antivirus ThreatDown', '/threatdown/'], ['Seguridad del correo', '/ciberseguridad-para-empresas/seguridad-del-correo/'],
    ['Protección frente al ransomware', '/ciberseguridad-para-empresas/proteccion-ransomware/'], ['Consultoría RGPD', '/ciberseguridad-para-empresas/consultoria-rgpd/'], ['Delegado de Protección de Datos', '/delegado-proteccion-datos/'],
  ] },
  { t: 'Infraestructura', h: '/infraestructura-it/', s: [
    ['Servidores para empresas', '/infraestructura-it/servidores-para-empresas/'], ['Cloud y migración', '/infraestructura-it/cloud-y-migracion/'], ['Hardware y renting', '/infraestructura-it/hardware-para-empresas/'],
    ['Redes y wifi', '/infraestructura-it/redes-y-wifi/'], ['Microsoft 365', '/infraestructura-it/microsoft-365-para-empresas/'], ['Videovigilancia', '/infraestructura-it/videovigilancia/'],
  ] },
  { t: 'Backup', h: '/backup-y-continuidad/', s: [
    ['Copias de seguridad', '/backup-y-continuidad/copias-de-seguridad-para-empresas/'], ['Recuperación ante desastres', '/backup-y-continuidad/recuperacion-ante-desastres/'],
    ['Plan de continuidad', '/backup-y-continuidad/plan-de-continuidad-de-negocio/'], ['Recuperación de datos', '/backup-y-continuidad/recuperacion-de-datos/'],
  ] },
  { t: 'Web', h: '/servicios/diseno-web/', s: [
    ['Diseño web', '/servicios/diseno-web/'], ['Tienda online', '/diseno-tienda-online/'], ['Web en WordPress', '/diseno-web-wordpress/'], ['Mantenimiento web', '/mantenimiento-web/'],
    ['Inteligencia artificial', '/inteligencia-artificial-para-empresas/'], ['Digitalización y CRM', '/digitalizacion-de-empresas/'],
  ] },
  { t: 'Marketing', h: '/marketing-digital/', s: [
    ['Posicionamiento SEO', '/posicionamiento-seo/'], ['Google Ads y Meta Ads', '/gestion-de-campana/'], ['Redes sociales', '/gestion-de-redes-sociales/'],
    ['Branding y logotipo', '/branding-e-identidad-de-marca/'], ['Producción audiovisual', '/produccion-audiovisual/'],
  ] },
];
