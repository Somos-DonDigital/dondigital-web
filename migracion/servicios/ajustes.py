"""
Ajustes de contenido sobre las páginas de servicio que vienen de WordPress
(dic. 2026). Los usa convertir.py al generar los datos y se pueden aplicar
sobre los JSON ya generados:

    python3 migracion/servicios/ajustes.py

Qué cambia:
  1. Ya no trabajamos con Odoo: fuera de títulos, textos, SEO y preguntas.
  2. La propuesta no se «envía por escrito»: se presenta en directo por
     videollamada (así se vende en DonDigital).
  3. Fuera frases que no son verdad o no aportan: «puedes venir a vernos»
     (no hay oficina), «sin sistemas de tickets» (tenemos centro de soporte),
     «precios desde publicados» (en la web no hay precios).
  4. Bloques «por qué»: motivos propios de cada servicio, que dicen qué recibe
     el cliente, en vez del bloque genérico repetido en todas las páginas.
     Sin «5,0 en Google»: todas las páginas llevan justo después las opiniones.
  5. La página /digitalizacion-de-empresas/ se reescribe sin Odoo.
  6. DPO: el precio va como «desde 475 € al año», no como precio cerrado.
  7. Burbujas de la cabecera propias de cada página (también por ciudad).
"""
import json, os, re, glob

# ---------------------------------------------------------------------------
# 1-3. Reemplazos de texto (expresión regular → texto). Se aplican en orden a
# todas las cadenas de la página, SEO y JSON-LD incluidos.
# ---------------------------------------------------------------------------
REEMPLAZOS = [
    # Propuesta en directo, no por escrito
    (r'[Tt]e enviamos (la|una) propuesta por escrito', lambda m: ('Te' if m.group(0)[0] == 'T' else 'te') + ' presentamos la propuesta en directo'),
    (r'[Tt]e enviamos (la propuesta|el plan)', lambda m: ('Te' if m.group(0)[0] == 'T' else 'te') + ' presentamos ' + m.group(1)),
    (r'Te presentamos la propuesta con precio cerrado tras la videollamada', 'Tras la videollamada te presentamos la propuesta con precio cerrado'),
    (r'Elige un servicio para ver qué incluye y cuánto cuesta\.', 'Elige un servicio para ver qué incluye.'),
    (r'Una imagen vale más que mil palabras, pero un vídeo bien hecho vale más que mil imágenes\. ', 'Vídeos para tus redes, tu web y tus anuncios. '),
    (r'Propuesta cerrada por escrito', 'Propuesta con precio cerrado'),
    (r'Presupuesto cerrado por escrito', 'Presupuesto cerrado'),
    (r'Precio cerrado por escrito', 'Precio cerrado'),
    (r'Propuesta por escrito', 'Propuesta en directo'),
    (r'Análisis y propuesta técnica por escrito', 'Análisis y propuesta técnica'),
    (r'Qué haremos, en qué plazo y cuánto cuesta\. Por escrito\.', 'Qué haremos, en qué plazo y cuánto cuesta, antes de empezar.'),
    (r'Precios desde publicados y propuesta por escrito\.', 'Precio y plazo cerrados antes de empezar.'),
    (r'y te lo dejamos por escrito', 'y lo dejamos cerrado antes de empezar'),
    (r'Te lo presupuestamos por escrito', 'Te lo presupuestamos'),
    (r'y te lo damos por escrito', 'y te lo presentamos en una videollamada'),
    (r'[Tt]e damos el plazo por escrito con la propuesta', lambda m: m.group(0)[0] + 'e damos el plazo con la propuesta'),
    (r'te lo damos por escrito con la propuesta', 'te lo damos con la propuesta'),
    (r'termina con una propuesta por escrito:', 'termina con una propuesta que te presentamos en directo:'),
    (r'que te damos por escrito', 'que acordamos antes de empezar'),
    # Cosas que no son verdad o no aportan
    # DPO: el precio va como «desde», nunca como precio cerrado
    (r'Nuestro servicio cuesta 475 € al año', 'Nuestro servicio cuesta desde 475 € al año'),
    (r'^475 € al año$', 'Desde 475 € al año'),
    (r'Un precio cerrado al año, sin sorpresas\.', 'Un precio al año, sin sorpresas.'),
    (r'Precio cerrado al año y plazos', 'Precio al año y plazos'),
    (r'DPO externo: <em>475 € al año', 'DPO externo: <em>desde 475 € al año'),
    (r'Hablas con personas, no con departamentos ni sistemas de tickets interminables\.', 'Siempre el mismo equipo, por teléfono, WhatsApp o videollamada.'),
    (r'Somos de Ceuta: puedes venir a vernos o lo hablamos por videollamada\.', 'Hablamos por teléfono, WhatsApp o videollamada, cuando te venga bien.'),
    # Nombres de clientes bien escritos
    (r'^ApascideCeuta$', 'Apascide Ceuta'),
    # Odoo
    (r'Digitalización y Odoo', 'Digitalización de empresas'),
    (r'Digitalización con Odoo', 'Digitalización de empresas'),
    (r'Odoo y digitalización', 'Digitalización'),
    (r'digitalización con Odoo', 'digitalización de procesos'),
    (r'Web, Odoo, informática y marketing conectados', 'Web, informática y marketing conectados'),
    (r'correo, CRM, Odoo, hojas de cálculo', 'correo, CRM, programa de gestión, hojas de cálculo'),
    (r'entre tu tienda y Odoo u otro programa de gestión', 'entre tu tienda y tu programa de gestión'),
    (r'\s*También implantamos <a[^>]*>Odoo</a> si aún no lo usas\.?', ''),
    (r'\s*También implantamos Odoo si aún no lo usas\.?', ''),
    (r'Trabajamos con Odoo y podemos conectar', 'Podemos conectar'),
    (r'conectado con Odoo o tu programa de gestión', 'conectado con tu programa de gestión'),
    (r'conectado con Odoo o tu ERP', 'conectado con tu ERP'),
    (r'Cada contacto entra en Odoo con la campaña que lo trajo', 'Cada contacto entra en tu CRM con la campaña que lo trajo'),
    (r'Cada contacto entra solo en Odoo o en tu programa de gestión', 'Cada contacto entra solo en tu CRM o tu programa de gestión'),
    (r'Conexión con Odoo o tu programa de gestión', 'Conexión con tu programa de gestión'),
    (r'Conexión con Odoo u otro programa de gestión', 'Conexión con tu programa de gestión'),
    (r'Conexión con Odoo', 'Conexión con tu programa de gestión'),
    (r'Formularios y WhatsApp entran solos en Odoo con su origen', 'Formularios y WhatsApp entran solos en tu CRM con su origen'),
    (r'Integraciones con tu ERP o Odoo', 'Integraciones con tu ERP'),
    (r'Integramos tu ecommerce con Odoo y tus sistemas', 'Integramos tu ecommerce con tus sistemas'),
    (r'con libertad para conectarla con Odoo o tu ERP', 'con libertad para conectarla con tu ERP'),
    (r'en Odoo u otro programa de gestión', 'en un programa de gestión'),
    (r' \(como Odoo\)', ''),
    (r'conectados con Odoo y con lo que ya usáis', 'conectados con lo que ya usáis'),
    (r'con Odoo o mi programa de gestión', 'con mi programa de gestión'),
    (r'Electrodomésticos Barbate · Odoo y facturación', 'Electrodomésticos Barbate · Facturación y equipos'),
    (r'Electrodomésticos Barbate · Odoo y equipos', 'Electrodomésticos Barbate · Facturación y equipos'),
]


def reemplazar(texto):
    for patron, nuevo in REEMPLAZOS:
        texto = re.sub(patron, nuevo, texto)
    return texto


def recorrer(x):
    """Aplica los reemplazos a todas las cadenas (también dentro del JSON-LD)."""
    if isinstance(x, dict):
        return {k: recorrer(v) for k, v in x.items()}
    if isinstance(x, list):
        return [recorrer(v) for v in x]
    if isinstance(x, str):
        return reemplazar(x)
    return x


# ---------------------------------------------------------------------------
# 4. Motivos «por qué» de cada servicio: qué recibe el cliente.
# ---------------------------------------------------------------------------
def m(t, d):
    return {'t': t, 'd': d}

PRESUPUESTO = m('Presupuesto cerrado', 'Te presentamos la propuesta en directo, con precio y plazo, antes de empezar.')
MISMO_EQUIPO = m('Todo en el mismo equipo', 'Web, SEO, redes, publicidad, informática y protección de datos, sin cambiar de proveedor.')
TRATO = m('Trato directo', 'Siempre el mismo equipo, por teléfono, WhatsApp o videollamada.')
SEGUIMOS = m('Seguimos después', 'Mantenimiento mensual para que siga rápida, segura y al día.')
DATOS = m('Datos protegidos', 'Delegado de Protección de Datos certificado y partners de ThreatDown y LastPass.')

DISENO_WEB = [
    PRESUPUESTO,
    m('Es tuya', 'Sin cuotas de plataforma: la web y los contenidos son de tu empresa.'),
    m('Pensada para que te contacten', 'Llamada, WhatsApp y formulario a mano en cada página, también en el móvil.'),
    m('Preparada para Google', 'Títulos, velocidad y estructura listos para posicionar desde que se publica.'),
    m('La gestionas tú', 'Cambias textos, fotos y entradas del blog desde un panel sencillo.'),
    SEGUIMOS,
]
TIENDA = [
    PRESUPUESTO,
    m('Pensada para vender', 'Cada categoría y ficha de producto está pensada para convertir visitas en pedidos.'),
    m('Sin comisiones por venta', 'La tienda es tuya: la plataforma no se queda con un porcentaje de cada pedido.'),
    m('Pagos y envíos listos', 'Pasarela de pago, envíos y SEO configurados desde el primer día.'),
    m('Ecommerce y marketing juntos', 'Tu tienda nace preparada para Google, Meta Ads y Google Ads.'),
    m('Seguimos después', 'Mantenimiento mensual, válido para WooCommerce.'),
]
ECOMMERCE = [
    PRESUPUESTO,
    m('Pensado para vender', 'Cada categoría y ficha de producto está pensada para convertir visitas en pedidos.'),
    m('Conectado con tu negocio', 'Stock, pedidos y facturas al día entre la tienda y tu programa de gestión.'),
    m('Programamos lo que falte', 'Si tu catálogo o tu forma de vender necesita algo que no existe, lo desarrollamos.'),
    m('Ecommerce y marketing juntos', 'Tu ecommerce nace preparado para Google, Meta Ads y Google Ads.'),
    m('Seguimos después', 'Mantenimiento mensual, válido para WooCommerce.'),
]
SEO = [
    PRESUPUESTO,
    m('Palabras clave reales', 'Las búsquedas que hacen tus clientes, no las que suenan bien.'),
    m('También en la IA', 'Trabajamos para que ChatGPT, Gemini y las respuestas de Google te citen.'),
    m('SEO con medición', 'Sabes cuántos contactos te llegan desde Google cada mes.'),
    m('Web y SEO juntos', 'Aplicamos los cambios en tu web sin esperar a otro proveedor.'),
    m('Sin atajos', 'Nada de técnicas que hoy suben y mañana penalizan.'),
]
REDES = [
    PRESUPUESTO,
    m('Contenido con objetivo', 'Cada publicación busca algo: que te conozcan, te escriban o te compren.'),
    m('Vídeo propio', 'Grabamos en tu negocio, editamos y publicamos por ti.'),
    m('Redes y publicidad juntas', 'Conectamos tus redes con campañas en Meta Ads y Google Ads.'),
    m('Sin permanencias enrevesadas', 'Eliges el volumen de contenido y las redes que quieres.'),
    TRATO,
]
CAMPANAS = [
    m('Cuota de gestión cerrada', 'Sabes lo que pagas por la gestión antes de empezar.'),
    m('Tu inversión es tuya', 'Pagas los anuncios directamente a Google o Meta, sin recargos ocultos.'),
    m('Medición desde el primer día', 'Formularios, llamadas y WhatsApp medidos en Google y Meta.'),
    m('Revisión cada semana', 'Ajustamos pujas, anuncios y públicos según los resultados.'),
    m('Web y anuncios en el mismo equipo', 'Si la página no convierte, la mejoramos nosotros.'),
    m('Vídeo propio', 'Grabamos y editamos las piezas de tus campañas.'),
]
BRANDING = [
    PRESUPUESTO,
    m('Una marca completa', 'Logotipo, colores, tipografías y manual para usarla bien.'),
    m('Pensada para pantalla y papel', 'Versiones del logo que funcionan en la web, en redes y en un cartel.'),
    m('Con nombre y dominio', 'Si empiezas de cero, buscamos un nombre con dominio disponible.'),
    m('Aplicada desde el primer día', 'Web, redes, plantillas y firmas de correo con la misma identidad.'),
    m('Rediseño con cabeza', 'Si ya tienes marca, la renovamos respetando lo que conocen tus clientes.'),
]
INFORMATICA = [
    PRESUPUESTO,
    m('Centro de soporte propio', 'Cada incidencia queda registrada y sabes en qué punto está.'),
    m('Prevención antes que avería', 'Una revisión mensual de cada equipo para que no falle.'),
    m('Copias que funcionan', 'Copias fuera de la oficina y pruebas de que se pueden recuperar.'),
    m('Ciberseguridad de verdad', 'Antivirus ThreatDown gestionado y contraseñas con LastPass.'),
    m('Remoto y en persona', 'Casi todo se resuelve en remoto; vamos a tu empresa cuando hace falta.'),
]
CIBERSEGURIDAD = [
    PRESUPUESTO,
    m('Partners de ThreatDown y LastPass', 'Protección de equipos y contraseñas con fabricantes de referencia.'),
    m('Gestión centralizada', 'Antivirus ThreatDown gestionado desde un mismo panel en todos tus equipos.'),
    m('Copias que funcionan', 'Comprobamos que tus datos se pueden recuperar.'),
    m('RGPD incluido', 'Seguridad y protección de datos van de la mano, con nuestro DPD certificado.'),
    TRATO,
]
DPO = [
    m('DPD certificado', 'Certificación del Esquema AEPD-DPD: un delegado acreditado para tu empresa.'),
    m('Nombramiento ante la AEPD', 'Nos encargamos de comunicar el nombramiento.'),
    m('Documentación al día', 'Registro de actividades, contratos, cláusulas y textos legales de la web.'),
    m('Formación para tu equipo', 'Qué hacer y qué no con los datos, también con la IA.'),
    m('Te acompañamos', 'Ante la AEPD y ante las personas que ejercen sus derechos.'),
    m('Informática y web en el mismo equipo', 'Lo que pide el RGPD lo aplicamos también en tus equipos y tu web.'),
]
IA = [
    m('Primero el proceso', 'Automatizamos lo que ya funciona; la IA no arregla un proceso desordenado.'),
    m('Conectado con lo que ya usáis', 'Correo, CRM, programa de gestión, hojas de cálculo o tu web.'),
    m('Programamos lo que no existe', 'Si no hay una herramienta que encaje, la desarrollamos a medida.'),
    m('Tu equipo, formado', 'Aprendéis a usar la IA con casos reales de vuestro trabajo.'),
    DATOS,
    PRESUPUESTO,
]
DIGITALIZACION = [
    PRESUPUESTO,
    m('Primero el proceso', 'Herramientas que se adaptan a cómo trabajas, no al revés.'),
    m('Programamos lo que no existe', 'Si no hay una herramienta que encaje, la desarrollamos a medida.'),
    m('Tus datos, migrados', 'Pasamos clientes, productos y facturas al sistema nuevo.'),
    m('Tu equipo, formado', 'Formación desde el primer día: si nadie usa la herramienta, no sirve.'),
    DATOS,
]
MARKETING = [
    PRESUPUESTO,
    m('Estrategia para tu negocio', 'Cada plan se diseña para tu sector y tus clientes, sin fórmulas genéricas.'),
    m('Medición real', 'Sabes qué canal te trae clientes y cuánto te cuesta cada uno.'),
    m('Informes claros', 'Qué ha funcionado, qué cambiamos y por qué.'),
    m('Vídeo propio', 'Grabamos y editamos el contenido de tus redes y tus anuncios.'),
    MISMO_EQUIPO,
]
KIT = [
    m('Agentes digitalizadores', 'Adheridos al programa Kit Digital del Gobierno.'),
    m('Justificación incluida', 'Nos encargamos del papeleo y de justificar la ayuda.'),
    m('Te avisamos', 'Si no hay convocatoria abierta, te avisamos cuando la haya.'),
    m('Soluciones que sirven', 'Web, tienda, redes o ciberseguridad pensadas para tu negocio, no para cumplir.'),
    PRESUPUESTO,
    MISMO_EQUIPO,
]
VIDEO = [
    PRESUPUESTO,
    m('Vídeo con estrategia', 'Cada vídeo tiene un objetivo y un lugar donde publicarse.'),
    m('Grabamos en tu negocio', 'Con el equipo necesario para que el resultado sea profesional.'),
    m('Formatos para cada red', 'Montaje, subtítulos y música adaptados a Instagram, TikTok o YouTube.'),
    m('Redes y anuncios en el mismo equipo', 'Publicamos y promocionamos tus vídeos en Meta Ads y Google Ads.'),
    TRATO,
]
MANT_WORDPRESS = [
    PRESUPUESTO,
    m('WordPress y WooCommerce', 'Todos los planes sirven para webs y tiendas online en WordPress.'),
    m('Probamos antes de actualizar', 'Cada actualización de WordPress, tema y plugins se prueba antes de aplicarla.'),
    m('Informe cada mes', 'Sabes qué se ha hecho en tu web y en qué estado está.'),
    m('Un único proveedor', 'Hosting, web y mantenimiento en las mismas manos.'),
    m('Sin permanencia', 'Es un servicio mensual: te quedas porque funciona.'),
]
MANT_WEB = [
    m('Sabemos qué tocar', 'Diseñamos webs a diario: actualizamos sin romper el diseño ni la maquetación.'),
    m('Probamos antes de actualizar', 'Cada actualización de WordPress, tema y plugins se prueba antes de aplicarla.'),
    m('Copias fuera de tu servidor', 'Si algo falla, restauramos tu web desde la última copia sana.'),
    m('Informe cada mes', 'Sabes qué se ha hecho en tu web y en qué estado está.'),
    m('Sin permanencia', 'Es un servicio mensual: te quedas porque funciona.'),
    m('Aviso si se cae', 'La vigilancia automática nos avisa antes que a ti.'),
]


def ciudad_de(u):
    """Nombre de la ciudad en las páginas locales (/x/malaga/ o agencia-…-malaga)."""
    nombres = {'ceuta': 'Ceuta', 'cadiz': 'Cádiz', 'sevilla': 'Sevilla', 'malaga': 'Málaga', 'estepona': 'Estepona',
               'cordoba': 'Córdoba', 'huelva': 'Huelva', 'barbate': 'Barbate'}
    for k, v in nombres.items():
        if u.rstrip('/').endswith(k):
            return v
    return None


def local(lista, c):
    """Versión local: cambia el cuarto motivo por uno de búsquedas en la ciudad."""
    if not c:
        return lista
    return lista[:3] + [m(f'Visible en {c}', f'Preparado para salir cuando te buscan en {c} y en Google Maps.')] + lista[4:]


def porque_de(u):
    """Motivos «por qué» de una URL, o None para dejar los que hay."""
    c = ciudad_de(u)
    if u.startswith('/servicios/diseno-web/'): return local(DISENO_WEB, c)
    if u == '/diseno-tienda-online/': return TIENDA
    if u.startswith('/diseno-ecommerce/'): return local(ECOMMERCE, c)
    if u.startswith('/posicionamiento-seo/'): return local(SEO, c)
    if u.startswith('/gestion-de-redes-sociales/'): return local(REDES, c)
    if u in ('/gestion-de-campana/', '/agencia-publicidad-ceuta/'): return local(CAMPANAS, c)
    if u == '/branding-e-identidad-de-marca/': return BRANDING
    if u.startswith('/servicios-informaticos/'): return local(INFORMATICA, c)
    if u == '/ciberseguridad-para-empresas/': return CIBERSEGURIDAD
    if u == '/delegado-proteccion-datos/': return DPO
    if u == '/inteligencia-artificial-para-empresas/': return IA
    if u == '/digitalizacion-de-empresas/': return DIGITALIZACION
    if u == '/marketing-digital/' or u.startswith('/agencia-marketing-digital-'): return local(MARKETING, c)
    if u in ('/kit-digital/', '/agente-digitalizador/'): return KIT
    if u == '/produccion-audiovisual/': return VIDEO
    if u == '/mantenimiento-wordpress/': return MANT_WORDPRESS
    if u == '/mantenimiento-web/': return MANT_WEB
    return None  # p. ej. diseño web WordPress o Black Friday: se quedan como están


# ---------------------------------------------------------------------------
# 5. /digitalizacion-de-empresas/ sin Odoo
# ---------------------------------------------------------------------------
DIGI_T = 'Digitalización de empresas: procesos, automatización y software a medida | DonDigital'
DIGI_D = 'Digitalizamos los procesos de tu empresa: CRM, facturación, documentos en la nube, automatización y programas a medida, con formación para tu equipo.'
DIGI_CHECKS = [
    {'t': 'Análisis de procesos', 'd': 'Vemos cómo trabajáis y empezamos por lo que más tiempo os quita.', 'ia': False},
    {'t': 'Herramientas que encajan', 'd': 'CRM, facturación, inventario o reservas con el programa que mejor se adapta a tu empresa.', 'ia': False},
    {'t': 'Programación a medida', 'd': 'Si la herramienta que necesitas no existe, la desarrollamos.', 'ia': False},
    {'t': 'Automatización', 'd': 'Avisos, correos, documentos y tareas repetitivas que se hacen solos.', 'ia': True},
    {'t': 'Documentos en la nube', 'd': 'Archivos ordenados, compartidos y con copia de seguridad.', 'ia': False},
    {'t': 'Formación y soporte', 'd': 'Tu equipo aprende a usarlo y seguimos contigo para ajustar lo que haga falta.', 'ia': False},
]
DIGI_FAQ_ODOO = {
    'q': '¿Con qué programas trabajáis?',
    'a': ['Con el que mejor encaje con tu empresa y con lo que ya usáis. Si no existe uno que encaje, lo programamos a medida.'],
}


def digitalizacion(p):
    seo = p['seo']
    seo['t'] = seo['ogt'] = DIGI_T
    seo['d'] = seo['ogd'] = DIGI_D
    ld = []
    for bloque in seo.get('ld', []):
        g = json.loads(bloque)
        for nodo in g.get('@graph', []):
            if nodo.get('@type') == 'Service':
                nodo['description'] = 'Análisis de procesos, herramientas de gestión, automatización, programación a medida y formación para empresas.'
            if nodo.get('@type') == 'FAQPage':
                for q in nodo['mainEntity']:
                    if 'Odoo' in q['name']:
                        q['name'] = DIGI_FAQ_ODOO['q']
                        q['acceptedAnswer']['text'] = DIGI_FAQ_ODOO['a'][0]
        ld.append(json.dumps(g, ensure_ascii=False, separators=(',', ':')))
    seo['ld'] = ld
    p['hero']['h1'] = 'Digitalización de empresas: menos papeles y más tiempo para vender.'
    p['hero']['lead'] = 'Vemos cómo trabaja tu empresa, elegimos la herramienta que encaja o la programamos a medida, y formamos a tu equipo para que la use desde el primer día.'
    for s in p['secciones']:
        for b in s['bloques']:
            if b['tipo'] == 'checks':
                b['items'] = DIGI_CHECKS
            if b['tipo'] == 'faq':
                b['items'] = [DIGI_FAQ_ODOO if 'Odoo' in f['q'] else f for f in b['items']]
            if b['tipo'] == 'pasos':
                for it in b['items']:
                    if it['t'].startswith('Diagnóstico'):
                        it['d'] = 'Te presentamos en directo qué digitalizar, con qué herramienta, en qué plazo y por cuánto.'


# ---------------------------------------------------------------------------
# 7. Burbujas de la cabecera (chips) propias de cada página: la pregunta de un
# cliente de ese servicio, nuestra respuesta, una ventaja y, solo si hay un
# dato real que dar, una cifra. Antes muchas páginas compartían las mismas.
# ---------------------------------------------------------------------------
def chips(cliente, respuesta, check, nota=None):
    c = [
        {'tipo': 'cliente', 'quien': 'Cliente', 'b': '', 'texto': cliente, 'pos': 'top:12%;left:4%'},
        {'tipo': 'respuesta', 'quien': 'DonDigital', 'b': '', 'texto': respuesta, 'pos': 'top:44%;left:10%'},
    ]
    if nota:
        c.append({'tipo': 'nota', 'quien': '', 'b': nota[0], 'texto': nota[1], 'pos': 'top:9%;right:4%'})
    c.append({'tipo': 'check', 'quien': '', 'b': '', 'texto': check, 'pos': 'bottom:10%;right:5%'})
    return c

RENTMACON = ('N.º 1', 'Rentmacon en Google')

CHIPS = {
    '/servicios/diseno-web/': chips('Tengo web, pero no me entra ningún contacto.', 'La rehacemos para que te llamen y te escriban.', 'Llamada y WhatsApp en cada página'),
    '/diseno-web-wordpress/': chips('Quiero poder cambiar los textos yo mismo.', 'En WordPress lo haces desde un panel sencillo.', 'Formación para gestionarla'),
    '/diseno-tienda-online/': chips('¿Puedo cobrar con tarjeta y Bizum?', 'Sí. Pagos y envíos listos desde el primer día.', 'Sin comisiones por venta'),
    '/diseno-ecommerce/': chips('Mi tienda no se entiende con mi programa de gestión.', 'Las conectamos para que stock y pedidos vayan solos.', 'Desarrollo a medida'),
    '/mantenimiento-web/': chips('Mi web va lenta y no sé si está actualizada.', 'La revisamos y te mandamos un informe cada mes.', 'Copias de seguridad periódicas'),
    '/mantenimiento-wordpress/': chips('Me da miedo actualizar los plugins.', 'Lo probamos antes para que no se rompa nada.', 'WordPress y WooCommerce'),
    '/branding-e-identidad-de-marca/': chips('Mi logo no se parece a lo que hacemos hoy.', 'Lo replanteamos y te damos un manual para usarlo bien.', 'Manual de marca incluido'),
    '/posicionamiento-seo/': chips('¿Me recomendará ChatGPT si le preguntan por mi sector?', 'Trabajamos para que te cite. Lo medimos cada mes.', 'Informe mensual con datos reales', RENTMACON),
    '/gestion-de-redes-sociales/': chips('No tengo tiempo para grabar ni para publicar.', 'Grabamos un día y publicamos durante semanas.', 'Grabación en tu negocio'),
    '/produccion-audiovisual/': chips('Necesito un vídeo para presentar mi empresa.', 'Guion, grabación y edición. Tú solo apruebas.', 'Formatos para cada red'),
    '/gestion-de-campana/': chips('Invierto en anuncios y no sé si funcionan.', 'Medimos cada contacto y te lo enseñamos en un informe.', 'La cuenta es tuya'),
    '/agencia-publicidad-ceuta/': chips('Quiero que me conozcan en Ceuta.', 'Anuncios en Google e Instagram para tu zona.', 'Medimos cada llamada'),
    '/marketing-digital/': chips('Hago de todo y no sé qué me trae clientes.', 'Medimos cada canal y te lo explicamos claro.', 'Un plan para tu negocio'),
    '/servicios-informaticos/': chips('Se nos ha caído el correo y no podemos trabajar.', 'Nos conectamos en remoto y lo resolvemos.', 'Soporte por teléfono y ticket'),
    '/servicios-informaticos/ceuta/': chips('Necesito un informático en Ceuta para mi empresa.', 'Te atendemos en remoto y vamos cuando hace falta.', 'Mantenimiento preventivo mensual'),
    '/ciberseguridad-para-empresas/': chips('Nos ha llegado un correo raro pidiendo la contraseña.', 'No lo abras. Lo revisamos y protegemos tu correo.', 'Formación contra el phishing', ('Partner', 'ThreatDown y LastPass')),
    '/delegado-proteccion-datos/': chips('¿Estoy obligado a tener un DPO?', 'Te lo decimos en la primera llamada, con la norma delante.', 'Desde 475 € al año', ('AEPD-DPD', 'Delegado certificado')),
    '/inteligencia-artificial-para-empresas/': chips('Perdemos horas contestando siempre lo mismo.', 'Un asistente con IA lo responde por vosotros.', 'Conectado con lo que ya usáis'),
    '/digitalizacion-de-empresas/': chips('Seguimos con papeles y hojas de Excel.', 'Lo pasamos a una herramienta que encaje contigo.', 'Formación para tu equipo'),
    '/kit-digital/': chips('¿Me corresponde el Kit Digital?', 'Lo revisamos y, si hay convocatoria, lo tramitamos.', 'Justificación incluida', ('Agentes', 'digitalizadores adheridos')),
    '/agente-digitalizador/': chips('Tengo el bono y no sé en qué usarlo.', 'Te proponemos la solución que más te sirve.', 'Nos ocupamos del papeleo'),
}

# Páginas por ciudad: plantillas que se alternan para que dos ciudades
# seguidas no digan lo mismo
CHIPS_CIUDAD = {
    '/servicios/diseno-web/': [
        lambda c: chips(f'Busco quien me haga la web en {c}.', 'Te la diseñamos desde cero y la ves antes de publicarla.', f'Preparada para salir en {c}'),
        lambda c: chips(f'En {c} me buscan en Google y no salgo.', 'Hacemos tu web pensando en lo que busca tu cliente.', f'SEO local en {c}'),
        lambda c: chips(f'Mi web se ve mal en el móvil y en {c} todos me miran ahí.', 'La diseñamos primero para el móvil.', 'Rápida y clara en el móvil'),
    ],
    '/diseno-ecommerce/': [
        lambda c: chips(f'Vendo en {c} y quiero vender en toda España.', 'Preparamos tu ecommerce para crecer.', 'Envíos e impuestos configurados'),
        lambda c: chips(f'Mi tienda de {c} no se entiende con mi almacén.', 'Conectamos stock, pedidos y facturas.', 'Desarrollo a medida'),
    ],
    '/posicionamiento-seo/': [
        lambda c: chips(f'Quiero salir el primero cuando buscan en {c}.', f'Trabajamos tu web y tu ficha de Google en {c}.', f'SEO local en {c}', RENTMACON),
        lambda c: chips(f'Mi competencia en {c} sale antes que yo.', 'Vemos qué hacen bien y lo superamos.', 'Informe mensual con datos reales', RENTMACON),
    ],
    '/gestion-de-redes-sociales/': [
        lambda c: chips(f'En {c} me conocen, pero mis redes no lo reflejan.', 'Grabamos en tu negocio y publicamos por ti.', 'Calendario de publicaciones'),
        lambda c: chips('Publico cuando me acuerdo y no funciona.', f'Te llevamos las redes con un plan para {c}.', 'Grabación en tu negocio'),
    ],
    '/agencia-marketing-digital-': [
        lambda c: chips(f'Busco una agencia de marketing en {c}.', 'Web, SEO, redes y publicidad con un solo equipo.', 'Medimos cada contacto'),
        lambda c: chips(f'Quiero más clientes en {c} sin tirar el dinero.', 'Empezamos por lo que más te va a traer.', 'Un plan para tu negocio'),
    ],
}


def chips_de(u):
    """Burbujas de una URL, o None para dejar las que tiene."""
    if u in CHIPS:
        return CHIPS[u]
    c = ciudad_de(u)
    for pre, plantillas in CHIPS_CIUDAD.items():
        if u.startswith(pre) and c:
            orden = ['ceuta', 'cadiz', 'sevilla', 'malaga', 'estepona', 'cordoba', 'huelva', 'barbate']
            clave = u.rstrip('/').split('/')[-1].split('-')[-1]
            i = orden.index(clave) if clave in orden else 0
            return plantillas[i % len(plantillas)](c)
    return None


# ---------------------------------------------------------------------------
def ajustar(u, p):
    """Aplica todos los ajustes a una página (dict con seo, hero, secciones…)."""
    if u == '/digitalizacion-de-empresas/':
        digitalizacion(p)
    if u == '/delegado-proteccion-datos/':
        for s in p['secciones']:
            for b in s['bloques']:
                if b['tipo'] == 'planes':
                    for x in b['planes']:
                        x['desde'], x['cuota'] = True, 'al año'
    # Enlace interno a la página de ThreatDown desde ciberseguridad e informática
    if u in ('/ciberseguridad-para-empresas/', '/servicios-informaticos/'):
        for s in p['secciones']:
            for b in s['bloques']:
                if b['tipo'] == 'rel' and not any(i['h'] == '/threatdown/' for i in b['items']):
                    b['items'].insert(0, {'t': 'Antivirus ThreatDown', 'h': '/threatdown/'})
    ch = chips_de(u)
    if ch:
        p['hero']['chips'] = ch
    nuevo = porque_de(u)
    for s in p['secciones']:
        for b in s['bloques']:
            if b['tipo'] == 'porque' and nuevo:
                b['items'] = [dict(i) for i in nuevo]
    return recorrer(p)


if __name__ == '__main__':
    raiz = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    for f in sorted(glob.glob(os.path.join(raiz, 'src/data/paginas/*.json'))):
        p = json.load(open(f))
        if p.get('tipo') != 'servicio':
            continue
        q = ajustar(p['u'], json.loads(json.dumps(p)))
        if q != p:
            json.dump(q, open(f, 'w'), ensure_ascii=False, indent=1)
            print('ajustada', p['u'])
