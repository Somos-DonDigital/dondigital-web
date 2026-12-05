/**
 * Datos de la empresa: una sola fuente para cabecera, pie, JSON-LD y formularios.
 * Si cambia un teléfono, un horario o una red social, se cambia aquí y en ningún sitio más.
 */
export const EMPRESA = {
  nombre: 'DonDigital',
  razonSocial: 'DonDigital Sistemas, S.L.',
  cif: 'B27597251',
  localidad: 'Ceuta',
  web: 'https://dondigital.es/',
  telefono: '+34856308562',
  telefonoVisible: '856 30 85 62',
  email: 'marketing@dondigital.es',
  // Horario publicado en la ficha de Google
  horario: [
    { dias: ['Monday', 'Tuesday', 'Wednesday', 'Thursday'], abre: '09:30', cierra: '18:00' },
    { dias: ['Friday'], abre: '09:30', cierra: '13:00' },
  ],
  resenas: { media: '5.0', total: 49 },
  redes: [
    'https://www.facebook.com/somosdondigital/',
    // TODO: añadir Instagram y LinkedIn
  ],
  // Etiquetas de terceros (solo se cargan tras el consentimiento, ver Base.astro)
  gtm: 'GTM-KKR27QCP',
  cookiebot: '72a4ff37-96d4-4b17-845e-f4889e0155a9',
};
