/**
 * Datos estructurados (JSON-LD) de la empresa y del sitio.
 * Una sola fuente para la home y la página institucional: si cambia algo de la
 * empresa, se cambia en data/empresa.js y aquí se recoge solo.
 */
import { EMPRESA } from './empresa.js';

export const LD_EMPRESA = {
  '@context': 'https://schema.org',
  '@type': ['ProfessionalService', 'Organization'],
  '@id': 'https://dondigital.es/#organization',
  name: EMPRESA.nombre,
  legalName: EMPRESA.razonSocial,
  taxID: EMPRESA.cif,
  description: 'DonDigital es una empresa de informática y marketing digital con sede en Ceuta que trabaja con empresas e instituciones de toda España: soporte IT y mantenimiento informático, ciberseguridad, Delegado de Protección de Datos, diseño web, SEO, campañas, branding y producción audiovisual, con un solo equipo.',
  url: EMPRESA.web,
  logo: 'https://dondigital.es/favicon.svg',
  telephone: EMPRESA.telefono,
  email: EMPRESA.email,
  address: {
    '@type': 'PostalAddress',
    streetAddress: 'C/ Real, 72, bajo',
    postalCode: '51001',
    addressLocality: EMPRESA.localidad,
    addressRegion: EMPRESA.localidad,
    addressCountry: 'ES',
  },
  areaServed: { '@type': 'Country', name: 'España' },
  knowsAbout: ['Soporte IT', 'Mantenimiento informático', 'Ciberseguridad', 'Esquema Nacional de Seguridad', 'Protección de datos', 'Delegado de Protección de Datos', 'Diseño web', 'Tiendas online', 'Posicionamiento SEO', 'Google Ads', 'Meta Ads', 'Gestión de redes sociales', 'Branding', 'Producción audiovisual', 'Inteligencia artificial', 'Automatización de procesos', 'Digitalización de empresas', 'Programación a medida', 'Kit Digital'],
  hasOfferCatalog: {
    '@type': 'OfferCatalog',
    name: 'Servicios de DonDigital',
    itemListElement: [
      'Soporte IT y mantenimiento informático', 'Ciberseguridad para empresas', 'Delegado de Protección de Datos (DPD/DPO)',
      'Diseño de páginas web y tiendas online', 'Posicionamiento SEO', 'Campañas en Google Ads y Meta Ads',
      'Gestión de redes sociales', 'Branding e identidad de marca', 'Producción audiovisual',
      'Inteligencia artificial para empresas', 'Digitalización de empresas',
    ].map((name) => ({ '@type': 'Offer', itemOffered: { '@type': 'Service', name } })),
  },
  openingHoursSpecification: EMPRESA.horario.map((h) => ({
    '@type': 'OpeningHoursSpecification', dayOfWeek: h.dias, opens: h.abre, closes: h.cierra,
  })),
  aggregateRating: { '@type': 'AggregateRating', ratingValue: EMPRESA.resenas.media, reviewCount: EMPRESA.resenas.total },
  sameAs: EMPRESA.redes,
};

export const LD_WEB = {
  '@context': 'https://schema.org',
  '@type': 'WebSite',
  '@id': 'https://dondigital.es/#website',
  url: EMPRESA.web,
  name: EMPRESA.nombre,
  inLanguage: 'es-ES',
  publisher: { '@id': 'https://dondigital.es/#organization' },
};
