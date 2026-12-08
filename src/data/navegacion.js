/**
 * Navegación de la cabecera: lo que va en cada desplegable además de los
 * servicios (que salen de data/servicios.js). Es la misma estructura que el
 * megamenú de la web en WordPress: Servicios, Proyectos, Kit Digital, Agencia,
 * Herramientas y Blog. Ya no hay página /servicios/ (301 a /#servicios):
 * todos los servicios están en el megamenú.
 */

/** Tarjetas que rotan en el megamenú de Servicios (titular, texto, botón y enlace) */
export const DESTACADOS = [
  { t: 'Una web que trae clientes.', d: 'A medida, rápida y preparada para Google.', b: 'Ver servicio', u: '/servicios/diseno-web/' },
  { t: 'Tu tienda, lista para vender.', d: 'WooCommerce con pagos, envíos y SEO desde el primer día.', b: 'Ver servicio', u: '/diseno-tienda-online/' },
  { t: 'Grabamos un día. Publicamos tres meses.', d: 'Grabamos en tu negocio, editamos y publicamos por ti.', b: 'Ver servicio', u: '/gestion-de-redes-sociales/' },
  { t: '¿Tu web no aparece en Google?', d: 'Vemos dónde estás y qué te falta para subir.', b: 'Ver servicio', u: '/posicionamiento-seo/' },
  { t: 'Tu web, siempre al día.', d: 'Actualizaciones, copias de seguridad y soporte cada mes.', b: 'Ver planes', u: '/mantenimiento-web/' },
  { t: 'Que la informática no frene a tu equipo.', d: 'Soporte y mantenimiento de equipos, redes y usuarios.', b: 'Ver servicio', u: '/servicios-informaticos/' },
  { t: '¿Tu empresa cumple el RGPD?', d: 'Delegado de Protección de Datos externo para tu empresa.', b: 'Ver servicio', u: '/delegado-proteccion-datos/' },
];

/** Dónde trabajamos (franja inferior del megamenú y desplegable de Agencia) */
export const ZONAS = [
  { n: 'Toda España', u: '/marketing-digital/' },
  { n: 'Ceuta', u: '/agencia-marketing-digital-ceuta/' },
  { n: 'Sevilla', u: '/agencia-marketing-digital-sevilla/' },
  { n: 'Málaga', u: '/agencia-marketing-digital-malaga/' },
  { n: 'Cádiz', u: '/agencia-marketing-digital-cadiz/' },
  { n: 'Estepona', u: '/agencia-marketing-digital-estepona/' },
  { n: 'Córdoba', u: '/servicios/diseno-web/cordoba/' },
  { n: 'Huelva', u: '/servicios/diseno-web/huelva/' },
  { n: 'Barbate', u: '/servicios/diseno-web/barbate/' },
];

/** Desplegables pequeños: n (nombre), d (descripción), u (enlace) */
export const DESPLEGABLES = [
  {
    t: 'Proyectos', cols: 2,
    items: [
      { n: 'Luciano Buscemi', d: 'Caso de éxito: web, SEO y blog', u: '/luciano-buscemi/' },
      { n: 'Greennap CBD', d: 'Branding, packaging y tienda online', u: '/greennap-cbd/' },
      { n: 'Joyería Natalia', d: 'Tienda online y SEO', u: '/joyeria-natalia/' },
      { n: 'Rentmacon', d: 'Naming, branding y web', u: '/rentmacon/' },
      { n: 'Obimasa', d: 'Web y producción audiovisual', u: '/obimasa/' },
      { n: 'Antimalwares', d: 'Web para empresa de ciberseguridad', u: '/antimalwares/' },
      { n: 'Dialectia', d: 'Naming y branding para academia de inglés', u: '/dialectia/' },
      { n: 'Lucía Hoyos', d: 'Página web para logopeda', u: '/lucia-hoyos/' },
    ],
  },
  {
    t: 'Kit Digital',
    items: [
      { n: 'Kit Digital 2026', d: 'Qué cubre la ayuda y cómo solicitarla', u: '/kit-digital/' },
      { n: 'Agente digitalizador', d: 'Gestionamos tu Kit Digital de principio a fin', u: '/agente-digitalizador/' },
    ],
  },
  {
    t: 'Agencia', zonas: true,
    items: [
      { n: 'Agencia de marketing digital', d: 'Qué hacemos y cómo trabajamos', u: '/marketing-digital/' },
      { n: 'Contacto', d: 'Formulario, teléfono y WhatsApp', u: '/contacto/' },
      { n: 'Soporte remoto', d: 'Área de clientes y asistencia', u: 'https://soporte.dondigital.es/' },
    ],
  },
  {
    t: 'Herramientas',
    items: [
      { n: '¿Cuál es mi IP?', d: 'Consulta tu IP pública, IPv4 e IPv6, al instante', u: 'https://ver-cual-es-mi-ip.com/' },
    ],
  },
];
