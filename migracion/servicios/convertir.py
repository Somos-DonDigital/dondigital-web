"""
Convierte la extracción por bloques de las páginas de servicio de WordPress
(migracion/servicios/extraccion.json, sacada del HTML en directo de dondigital.es)
en los datos que usa la plantilla components/Servicio.astro.

- Escribe src/data/paginas/<ruta>.json con tipo "servicio" (la ruta con «__» en vez de «/»).
- Conserva el SEO de cada URL (title, description, Open Graph y JSON-LD) que ya
  estaba en src/data/paginas/<ruta>.json.
- Las páginas sin foto en la cabecera toman la del servicio principal de su familia
  (p. ej. /servicios/diseno-web/malaga/ usa la de /servicios/diseno-web/).
- Da a cada sección el id al que apuntan los botones de la cabecera (#planes…).
- Enlaza los proyectos con su caso de éxito cuando existe.

Uso: python3 migracion/servicios/convertir.py
"""
import json, os, re

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATOS = os.path.join(RAIZ, 'src/data/paginas')
x = json.load(open(os.path.join(RAIZ, 'migracion/servicios/extraccion.json')))

# Página de la que toma la foto y las burbujas cada familia de URL
FAMILIA = [
    ('/servicios/diseno-web/', '/servicios/diseno-web/'),
    ('/diseno-web-wordpress/', '/servicios/diseno-web/'),
    ('/diseno-ecommerce/', '/diseno-tienda-online/'),
    ('/gestion-de-redes-sociales/', '/gestion-de-redes-sociales/'),
    ('/produccion-audiovisual/', '/gestion-de-redes-sociales/'),
    ('/posicionamiento-seo/', '/posicionamiento-seo/'),
    ('/mantenimiento-wordpress/', '/mantenimiento-web/'),
    ('/servicios-informaticos/', '/servicios-informaticos/'),
    ('/ciberseguridad-para-empresas/', '/servicios-informaticos/'),
    ('/agencia-publicidad-ceuta/', '/gestion-de-campana/'),
]

# Casos de éxito con página propia
CASOS = {'rentmacon': '/rentmacon/', 'greennap': '/greennap-cbd/', 'joyería natalia': '/joyeria-natalia/',
         'obimasa': '/obimasa/', 'antimalwares': '/antimalwares/', 'dialectia': '/dialectia/',
         'lucía hoyos': '/lucia-hoyos/', 'luciano buscemi': '/luciano-buscemi/', 'ricardo corzo': '/ricardo-corzo/'}

# Planes de mantenimiento que las páginas de diseño web y tienda online muestran
# al final (en WordPress con otro marcado, que la extracción dejaba vacío)
MANTENIMIENTO = [
    {'n': 'Esencial', 'badge': '', 'antes': '', 'precio': 'A medida', 'cuota': 'cuota mensual', 'd': 'Tu web al día y protegida.', 'lbl': '', 'para': '', 'boton': '', 'dest': False,
     'items': ['Actualización de WordPress, tema y plugins', 'Copia de seguridad', 'Firewall y antimalware (Imunify360)*', 'Monitoreo de seguridad y caídas', 'Informe mensual']},
    {'n': 'Crecimiento', 'badge': 'El más elegido', 'antes': '', 'precio': 'A medida', 'cuota': 'cuota mensual', 'd': 'Tu web rápida y en forma.', 'lbl': '', 'para': '', 'boton': '', 'dest': True,
     'items': ['Todo lo del Esencial', '1 hora de implementación al mes', 'Optimización de velocidad y base de datos', 'Revisión de malware y enlaces rotos', 'Soporte prioritario']},
    {'n': 'Avanzado', 'badge': '', 'antes': '', 'precio': 'A medida', 'cuota': 'cuota mensual', 'd': 'Tu web evoluciona y convierte.', 'lbl': '', 'para': '', 'boton': '', 'dest': False,
     'items': ['Todo lo del Crecimiento', 'Nuevas páginas o secciones (hasta 4 h/mes)', 'Pop-ups y email marketing', 'Pasarelas de pago (Stripe y PayPal)', 'Intermediación con hosting, tema y plugins']},
]

# Erratas que se corrigen al migrar (texto mal → texto bien), por URL
CORRECCIONES = {
    '/servicios/diseno-web/malaga/': [('Tu web en Barbate', 'Tu web en Málaga')],
    '/servicios/diseno-web/estepona/': [('Tu web en Barbate', 'Tu web en Estepona')],
}

# Motivos propios de la página de mantenimiento (los de la web anterior eran
# genéricos y no hablaban de mantenimiento)
PORQUE = {
    '/mantenimiento-web/': [
        {'t': 'Sabemos qué tocar', 'd': 'Diseñamos webs a diario: actualizamos sin romper el diseño ni la maquetación.'},
        {'t': 'Probamos antes de actualizar', 'd': 'Cada actualización de WordPress, tema y plugins se prueba antes de aplicarla.'},
        {'t': 'Copias fuera de tu servidor', 'd': 'Si algo falla, restauramos tu web desde la última copia sana.'},
        {'t': 'Informe cada mes', 'd': 'Sabes qué se ha hecho en tu web y en qué estado está.'},
        {'t': 'Sin permanencia', 'd': 'Es un servicio mensual: te quedas porque funciona.'},
        {'t': '5,0 en Google', 'd': '49 opiniones de clientes que ya han trabajado con nosotros.'},
    ],
}

# Ya no trabajamos con Odoo (dic. 2026): el motivo «Odoo en nuestro día a día»
# del bloque genérico se cambia por este
SIN_ODOO = {'t': 'Todo en el mismo equipo', 'd': 'Web, SEO, redes, publicidad, informática y protección de datos, sin cambiar de proveedor.'}

# Ids de sección fijos de la página de Black Friday (enlaces del propio texto)
IDS_BF = ['planes', 'tiendas', 'redes', 'mantenimiento', 'mas', 'condiciones']


def sin_mas(q):
    """Quita el «+» decorativo del summary de las preguntas."""
    return re.sub(r'<span>\+</span>$', '', q).strip()


def limpiar_chips(chips):
    return [c for c in chips if (c['texto'] or c['b'])]


def ids_secciones(p):
    """Pone id a las secciones a las que apuntan los botones de la cabecera."""
    secs = p['secciones']
    if p['u'] == '/black-friday/':
        for s, i in zip(secs, IDS_BF):
            s['id'] = i
        return
    destino = next((b['h'][1:] for b in p['hero']['botones'] if b['h'].startswith('#') and b['h'] != '#te-llamamos'), '')
    con_planes = [s for s in secs if any(b['tipo'] == 'planes' for b in s['bloques'])]
    if con_planes:
        con_planes[0]['id'] = destino if destino in ('precio',) else 'planes'
        if len(con_planes) > 1:
            con_planes[1]['id'] = 'mantenimiento'
    proy = next((s for s in secs if any(b['tipo'] == 'proyectos' for b in s['bloques'])), None)
    if proy and not proy.get('id'):
        proy['id'] = 'proyectos'
    # Si el botón apunta a algo que no existe, que lleve a la primera sección
    if destino and not any(s.get('id') == destino for s in secs) and not secs[0].get('id'):
        secs[0]['id'] = destino


for u, p in x.items():
    if u == '/servicios/':
        continue  # página eliminada: todos los servicios están en el megamenú (301 a /#servicios)
    archivo = os.path.join(DATOS, (u.strip('/').replace('/', '__') or 'inicio') + '.json')
    seo = json.load(open(archivo))['seo']

    hero = p['hero']
    hero['chips'] = limpiar_chips(hero['chips'])
    if not hero['img']:
        madre = next((m for pre, m in FAMILIA if u.startswith(pre)), None)
        if madre and x[madre]['hero']['img']:
            hero['img'], hero['alt'] = x[madre]['hero']['img'], x[madre]['hero']['alt']
            hero['chips'] = limpiar_chips(x[madre]['hero']['chips'])

    # Erratas de la web anterior: páginas de una ciudad con el nombre de otra
    for s in p['secciones']:
        for mal, bien in CORRECCIONES.get(u, []):
            s['h2'] = s['h2'].replace(mal, bien)

    ids_secciones(p)
    for s in p['secciones']:
        for b in s['bloques']:
            if b['tipo'] == 'planes' and not b['planes']:
                b['planes'] = MANTENIMIENTO
                s['ctaHref'] = '/mantenimiento-wordpress/' if 'wordpress' in u else '/mantenimiento-web/'
            if b['tipo'] == 'porque':
                if u in PORQUE:
                    b['items'] = PORQUE[u]
                b['items'] = [SIN_ODOO if 'Odoo' in i['t'] else i for i in b['items']]
            if b['tipo'] == 'faq':
                for f in b['items']:
                    f['q'] = sin_mas(f['q'])
            if b['tipo'] == 'caso' and not b['href']:
                b['href'] = next((h for n, h in CASOS.items() if b['t'].lower().startswith(n)), '')
            if b['tipo'] == 'proyectos':
                for it in b['items']:
                    if not it['href']:
                        it['href'] = next((h for n, h in CASOS.items() if it['c'].lower().startswith(n)), '')

    salida = {'u': u, 'tipo': 'servicio', 'seo': seo, 'hero': hero, 'secciones': p['secciones'], 'contacto': p['contacto']}
    json.dump(salida, open(archivo, 'w'), ensure_ascii=False, indent=1)

print(len(x), 'páginas de servicio escritas en', DATOS)
