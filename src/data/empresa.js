/**
 * Datos de la empresa: una sola fuente para cabecera, pie, JSON-LD y formularios.
 * Si cambia un teléfono, un horario o una red social, se cambia aquí y en ningún sitio más.
 */
export const EMPRESA = {
  nombre: 'DonDigital',
  razonSocial: 'DonDigital Sistemas, S.L.',
  cif: 'B27597251',
  registro: 'Registro Mercantil de Ceuta, hoja CE-3841, inscripción 1.ª',
  localidad: 'Ceuta',
  direccion: 'C/ Real, 72 (antes 76), bajo, 51001 Ceuta',
  web: 'https://dondigital.es/',
  telefono: '+34856308562',          // para enlaces tel: y JSON-LD
  telefonoVisible: '856 30 85 62',   // como se muestra en la web
  email: 'marketing@dondigital.es',
  whatsapp: 'https://wa.me/34856308562?text=Hola%2C%20os%20escribo%20desde%20la%20web%20de%20DonDigital.',
  // Horario publicado en la ficha de Google (JSON-LD y página de contacto)
  horario: [
    { dias: ['Monday', 'Tuesday', 'Wednesday', 'Thursday'], abre: '09:30', cierra: '18:00' },
    { dias: ['Friday'], abre: '09:30', cierra: '13:00' },
  ],
  horarioVisible: 'L–J 9:30–18:00 · V 9:30–13:00',
  // Valoración en Google (hero, opiniones y JSON-LD)
  resenas: { media: '5.0', mediaVisible: '5,0', total: 49 },
  // Perfiles oficiales (sameAs del JSON-LD)
  redes: [
    'https://www.facebook.com/somosdondigital/',
    // TODO: añadir Instagram y LinkedIn
  ],
  // Etiquetas de terceros: solo en producción y tras el consentimiento (ver Base.astro)
  gtm: 'GTM-KKR27QCP',
  cookiebot: '72a4ff37-96d4-4b17-845e-f4889e0155a9',
};
