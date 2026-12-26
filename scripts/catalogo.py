#!/usr/bin/env python3
"""
Catálogo de servicios IT de DonDigital (fase 1, estructura inspirada en microsyscom.com,
con textos propios). Genera:
  - src/data/menu-it.json            áreas, grupos y servicios para el menú y el pie
  - src/data/paginas/<ruta>.json     una página de tipo «servicio» por servicio y por área

Las URLs que ya posicionan no cambian (/servicios-informaticos/, /ciberseguridad-para-empresas/,
/threatdown/, /delegado-proteccion-datos/); las nuevas van por carpetas.
Uso: python3 scripts/catalogo-it.py
"""
import json, os, re

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAG = os.path.join(RAIZ, 'src', 'data', 'paginas')

# ---------------------------------------------------------------- textos comunes
PORQUE = [
    {"t": "Todo con nosotros, sin terceros", "d": "Informática, ciberseguridad, web y protección de datos con el mismo equipo."},
    {"t": "Centro de soporte propio", "d": "Cada incidencia queda registrada en soporte.dondigital.es y sabes en qué punto está."},
    {"t": "Prevención antes que avería", "d": "Revisamos los equipos antes de que fallen, no cuando ya han parado el trabajo."},
    {"t": "Remoto y en persona", "d": "Casi todo se resuelve en remoto; vamos a tu empresa cuando hace falta."},
    {"t": "Partner oficial de ThreatDown", "d": "Protección de equipos gestionada por nosotros, con licencias oficiales."},
    {"t": "Propuesta clara", "d": "Te presentamos alcance, precio y plazos antes de empezar."},
]

PASOS = {
    'it': [
        {"t": "Videollamada de 15 minutos", "d": "Usuarios, sedes, equipos y qué problemas tenéis ahora."},
        {"t": "Evaluación IT", "d": "Revisamos equipos, red, copias y seguridad, y te decimos qué hay que mejorar."},
        {"t": "Puesta a punto", "d": "Instalamos acceso remoto, protección, copias y monitorización."},
        {"t": "Soporte continuo", "d": "Tickets, mantenimiento preventivo e informes de lo que se ha hecho."},
    ],
    'seg': [
        {"t": "Videollamada de 15 minutos", "d": "Qué datos manejáis, quién accede y qué os preocupa."},
        {"t": "Revisión de seguridad", "d": "Equipos, correo, contraseñas, copias y accesos."},
        {"t": "Plan de mejoras", "d": "Lo urgente primero, con prioridades y presupuesto claros."},
        {"t": "Protección continua", "d": "Vigilancia, actualizaciones y avisos cuando algo no cuadra."},
    ],
    'inf': [
        {"t": "Videollamada de 15 minutos", "d": "Qué tenéis, qué falla y hacia dónde queréis crecer."},
        {"t": "Estudio y propuesta", "d": "Equipos, marcas y configuración pensados para vuestro uso real."},
        {"t": "Instalación", "d": "Montamos, configuramos y migramos sin parar el trabajo diario."},
        {"t": "Mantenimiento", "d": "Seguimos cuidando lo instalado: actualizaciones, garantías y soporte."},
    ],
    'bak': [
        {"t": "Videollamada de 15 minutos", "d": "Qué datos son críticos y cuánto tiempo podéis estar sin ellos."},
        {"t": "Diseño de las copias", "d": "Qué se copia, cada cuánto, dónde y cuánto tiempo se guarda."},
        {"t": "Puesta en marcha", "d": "Configuramos las copias y hacemos la primera restauración de prueba."},
        {"t": "Vigilancia y pruebas", "d": "Revisamos que las copias terminan bien y probamos a recuperar."},
    ],
}

# ---------------------------------------------------------------- catálogo (scripts/catalogo/*.txt)
def leer_catalogo():
    base = {}
    txt = open(os.path.join(RAIZ, 'scripts', 'catalogo', '_base.txt')).read()
    for bloque in parsear_servicios(txt):
        base[bloque["u"]] = bloque
    areas = []
    for nombre in sorted(os.listdir(os.path.join(RAIZ, 'scripts', 'catalogo'))):
        if nombre.startswith('_') or not nombre.endswith('.txt'):
            continue
        area = None; grupo = None; serv = None; actual = None
        for linea in open(os.path.join(RAIZ, 'scripts', 'catalogo', nombre)).read().split('\n'):
            l = linea.rstrip()
            if not l or l.startswith('//'):
                continue
            k, _, v = l.partition(' ')
            if k == '#':
                id_, u, n = [x.strip() for x in v.split('|')]
                area = {"id": id_, "u": u, "area": n, "grupos": [], "hub": {}, "imgs": []}; areas.append(area); actual = area
            elif k in ('TA', 'MA', 'HA', 'LA'):
                area["hub"][{"TA": "t", "MA": "md", "HA": "h1", "LA": "lead"}[k]] = v
            elif k == 'EXISTE':
                area["existe"] = True
            elif k == '##':
                partes = [x.strip() for x in v.split('|')]
                grupo = {"u": partes[0], "g": partes[1], "lead": partes[2], "h1": partes[3] if len(partes) > 3 else None, "s": [], "imgs": []}; area["grupos"].append(grupo); actual = grupo
            elif k == '=':
                u, n, d = [x.strip() for x in v.split('|')]
                grupo["s"].append({"u": u, "n": n, "d": d, "existe": True}); actual = None
            elif k == '<':
                partes = [x.strip() for x in v.split('|')]
                viejo, nuevo = partes[0].split()
                sv = dict(base[viejo]); sv["u"] = nuevo; sv["imgs"] = []; actual = sv
                if len(partes) > 2:
                    sv["n"], sv["d"] = partes[1], partes[2]
                grupo["s"].append(sv)
            elif k == '@':
                u, n, d = [x.strip() for x in v.split('|')]
                serv = {"u": u, "n": n, "d": d, "inc": [], "para": [], "faq": [], "imgs": []}; grupo["s"].append(serv); actual = serv
            elif k == 'IMG':
                f, alt = [x.strip() for x in v.split('|')]
                actual["imgs"].append({"src": f"/img/servicios/{f}-1600.webp", "alt": alt})
            elif k in ('T', 'M', 'H', 'L'):
                serv[{"T": "t", "M": "md", "H": "h1", "L": "lead"}[k]] = v
            elif k in ('I', 'P', 'F'):
                t, d = [x.strip() for x in v.split('::')]
                serv[{"I": "inc", "P": "para", "F": "faq"}[k]].append([t, d])
            else:
                raise SystemExit(f'{nombre}: línea no reconocida: {l}')
    return areas

def parsear_servicios(txt):
    out = []; serv = None
    for l in txt.split('\n'):
        if not l.strip():
            continue
        k, _, v = l.partition(' ')
        if k == '@':
            u, n, d = [x.strip() for x in v.split('|')]
            serv = {"u": u, "n": n, "d": d, "inc": [], "para": [], "faq": []}; out.append(serv)
        elif k in ('T', 'M', 'H', 'L'):
            serv[{"T": "t", "M": "md", "H": "h1", "L": "lead"}[k]] = v
        elif k in ('I', 'P', 'F'):
            t, d = [x.strip() for x in v.split('::')]
            serv[{"I": "inc", "P": "para", "F": "faq"}[k]].append([t, d])
    return out

AREAS = leer_catalogo()

# Web y marketing: menú solo (las páginas ya existen)
WEB = {"id": "web", "area": "Web y marketing", "u": "/marketing-digital/", "grupos": [
  {"g": "Diseño y web", "s": [
    {"u": "/servicios/diseno-web/", "n": "Diseño web", "d": "Webs a medida que traen clientes"},
    {"u": "/diseno-web-wordpress/", "n": "Diseño web WordPress", "d": "Fáciles de gestionar por tu equipo"},
    {"u": "/diseno-tienda-online/", "n": "Tiendas online", "d": "Listas para vender desde el primer día"},
    {"u": "/diseno-ecommerce/", "n": "Ecommerce a medida", "d": "Catálogos y procesos complejos"},
    {"u": "/mantenimiento-web/", "n": "Mantenimiento web", "d": "Actualizaciones, copias y seguridad"},
    {"u": "/mantenimiento-wordpress/", "n": "Mantenimiento WordPress", "d": "Plugins, rendimiento y soporte"},
  ]},
  {"g": "Marketing digital", "s": [
    {"u": "/posicionamiento-seo/", "n": "Posicionamiento SEO", "d": "Aparece en Google donde te buscan"},
    {"u": "/gestion-de-campana/", "n": "Google Ads y Meta Ads", "d": "Campañas medidas por resultados"},
    {"u": "/gestion-de-redes-sociales/", "n": "Redes sociales", "d": "Grabamos, editamos y publicamos"},
  ]},
  {"g": "Marca y vídeo", "s": [
    {"u": "/branding-e-identidad-de-marca/", "n": "Branding y logotipo", "d": "Una identidad de marca coherente"},
    {"u": "/produccion-audiovisual/", "n": "Producción audiovisual", "d": "Vídeo corporativo, reels y foto"},
  ]},
  {"g": "IA y digitalización", "s": [
    {"u": "/inteligencia-artificial-para-empresas/", "n": "Inteligencia artificial", "d": "Automatiza tareas con IA"},
    {"u": "/digitalizacion-de-empresas/", "n": "Digitalización de empresas", "d": "Procesos, CRM y automatización"},
  ]},
]}

def ruta_a_archivo(u):
    return u.strip('/').replace('/', '__') + '.json'

def ld(u, nombre, desc, faq):
    url = 'https://dondigital.es' + u
    g = [{"@type": "Service", "@id": url + "#service", "name": nombre, "serviceType": nombre, "url": url, "description": desc,
          "provider": {"@id": "https://dondigital.es/#organization"}, "areaServed": {"@type": "Country", "name": "España"}}]
    if faq:
        g.append({"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
    return [json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False)]

def sin_html(t):
    return re.sub(r'<[^>]+>', '', t)

def hero_img(o):
    """Foto de la cabecera: la primera IMG del servicio, grupo o área; con sus burbujas de siempre"""
    i = (o.get("imgs") or [None])[0]
    if not i:
        return {"img": "", "alt": "", "chips": []}
    return {"img": i["src"], "alt": i["alt"], "chips": [
        {"tipo": "nota", "quien": "", "b": "5,0", "texto": "en Google", "pos": "top:6%;right:4%"}]}

def pagina_servicio(s, area, hermanos):
    rel = [{"t": h["n"], "h": h["u"]} for h in hermanos if h["u"] != s["u"]][:8]
    rel.insert(0, {"t": area["area"], "h": area["u"]})
    return {
        "u": s["u"], "tipo": "servicio",
        "seo": {"t": s["t"], "d": s["md"], "ogt": s["t"], "ogd": s["md"], "og": "", "ld": ld(s["u"], s["n"], s["md"], s["faq"])},
        "hero": {"h1": s["h1"], "lead": s["lead"], "botones": [{"t": "Te llamamos", "h": "#te-llamamos"}, {"t": "Qué incluye", "h": "#incluye"}], **hero_img(s)},
        "secciones": [
            {"fondo": "gris", "h2": "Qué incluye <em>el servicio.</em>", "intro": [],
             "bloques": [{"tipo": "checks", "items": [{"t": t, "d": d, "ia": False} for t, d in s["inc"]]}], "cta": "Pedir presupuesto", "id": "incluye"},
            {"fondo": "", "h2": "Para quién <em>es este servicio.</em>", "intro": [],
             "bloques": [{"tipo": "tipos", "items": [{"t": t, "d": d} for t, d in s["para"]]}] + [{"tipo": "imagen", "src": i["src"], "alt": i["alt"]} for i in s.get("imgs", [])[1:2]], "cta": "Te llamamos"},
            {"fondo": "azul", "h2": "Cómo trabajamos, <em>en cuatro pasos.</em>", "intro": [],
             "bloques": [{"tipo": "pasos", "items": PASOS.get(area["id"], PASOS["it"])}, {"tipo": "nota", "html": "Trabajamos en remoto y vamos a la empresa cuando hace falta."}], "cta": "Empezar ahora"},
            {"fondo": "", "h2": "Por qué <em>DonDigital.</em>", "intro": [],
             "bloques": [{"tipo": "porque", "items": PORQUE}], "cta": "Te llamamos"},
            {"fondo": "gris", "h2": "Lo que dicen <em>nuestros clientes.</em>", "intro": [], "bloques": [{"tipo": "opiniones"}], "cta": "Te llamamos"},
            {"fondo": "", "h2": "Preguntas frecuentes <em>sobre " + s["n"][0].lower() + s["n"][1:] + ".</em>", "intro": [],
             "bloques": [{"tipo": "faq", "items": [{"q": q, "a": [a]} for q, a in s["faq"]]}, {"tipo": "rel", "items": rel}], "cta": "Solicitar presupuesto"},
        ],
        "contacto": {"h2": "Cuéntanos qué necesitas <em>y te llamamos.</em>", "p": "Como parte de nuestro procedimiento, el primer paso es una videollamada de 15 minutos para conocer tu empresa."},
    }

def pagina_area(area):
    h = area["hub"]
    secs = []
    for i, g in enumerate(area["grupos"]):
        secs.append({"fondo": "gris" if i % 2 == 0 else "", "h2": g["g"] + ".", "intro": [g["lead"]] if g.get("lead") else [],
                     "bloques": [{"tipo": "servicios", "items": [{"t": s["n"], "d": s.get("lead") or s["d"], "href": s["u"]} for s in g["s"]]}],
                     "cta": "Te llamamos", **({"id": "servicios"} if i == 0 else {})})
    secs += [
        {"fondo": "azul", "h2": "Cómo trabajamos, <em>en cuatro pasos.</em>", "intro": [], "bloques": [{"tipo": "pasos", "items": PASOS.get(area["id"], PASOS["it"])}], "cta": "Empezar ahora"},
        {"fondo": "", "h2": "Por qué <em>DonDigital.</em>", "intro": [], "bloques": [{"tipo": "porque", "items": PORQUE}], "cta": "Te llamamos"},
        {"fondo": "gris", "h2": "Lo que dicen <em>nuestros clientes.</em>", "intro": [], "bloques": [{"tipo": "opiniones"}], "cta": "Te llamamos"},
    ]
    return {
        "u": area["u"], "tipo": "servicio",
        "seo": {"t": h["t"], "d": h["md"], "ogt": h["t"], "ogd": h["md"], "og": "", "ld": ld(area["u"], area["area"], h["md"], None)},
        "hero": {"h1": h["h1"], "lead": h["lead"], "botones": [{"t": "Te llamamos", "h": "#te-llamamos"}, {"t": "Ver servicios", "h": "#servicios"}], **hero_img(area)},
        "secciones": secs,
        "contacto": {"h2": "Cuéntanos qué necesitas <em>y te llamamos.</em>", "p": "Como parte de nuestro procedimiento, el primer paso es una videollamada de 15 minutos para conocer tu empresa."},
    }

def pagina_grupo(g, area):
    h1 = g["h1"] or (g["g"] + ", <em>para empresas.</em>")
    titulo = sin_html(h1).rstrip('.') + ' | DonDigital'
    return {
        "u": g["u"], "tipo": "servicio",
        "seo": {"t": titulo, "d": g["lead"], "ogt": titulo, "ogd": g["lead"], "og": "", "ld": ld(g["u"], g["g"], g["lead"], None)},
        "hero": {"h1": h1, "lead": g["lead"], "botones": [{"t": "Te llamamos", "h": "#te-llamamos"}, {"t": "Ver servicios", "h": "#servicios"}], **hero_img(g)},
        "secciones": [
            {"fondo": "gris", "h2": "Nuestros servicios de <em>" + g["g"][0].lower() + g["g"][1:] + ".</em>", "intro": [],
             "bloques": [{"tipo": "servicios", "items": [{"t": s["n"], "d": s.get("lead") or s["d"], "href": s["u"]} for s in g["s"]]}], "cta": "Te llamamos", "id": "servicios"},
            {"fondo": "azul", "h2": "Cómo trabajamos, <em>en cuatro pasos.</em>", "intro": [], "bloques": [{"tipo": "pasos", "items": PASOS.get(area["id"], PASOS["it"])}], "cta": "Empezar ahora"},
            {"fondo": "", "h2": "Por qué <em>DonDigital.</em>", "intro": [], "bloques": [{"tipo": "porque", "items": PORQUE}], "cta": "Te llamamos"},
            {"fondo": "gris", "h2": "Lo que dicen <em>nuestros clientes.</em>", "intro": [], "bloques": [{"tipo": "opiniones"}], "cta": "Te llamamos"},
            {"fondo": "", "h2": "Otras áreas de <em>" + area["area"].lower() + ".</em>", "intro": [], "bloques": [{"tipo": "rel", "items": [{"t": area["area"], "h": area["u"]}] + [{"t": x["g"], "h": x["u"]} for x in area["grupos"] if x["u"] != g["u"]]}], "cta": "Te llamamos"},
        ],
        "contacto": {"h2": "Cuéntanos qué necesitas <em>y te llamamos.</em>", "p": "Como parte de nuestro procedimiento, el primer paso es una videollamada de 15 minutos para conocer tu empresa."},
    }

# borra las páginas generadas antes (marcadas con "gen": true) para no dejar URLs huérfanas
for f in os.listdir(PAG):
    try:
        if json.load(open(os.path.join(PAG, f))).get("gen"):
            os.remove(os.path.join(PAG, f))
    except Exception:
        pass

def guardar(d):
    d["gen"] = True
    json.dump(d, open(os.path.join(PAG, ruta_a_archivo(d["u"])), 'w'), ensure_ascii=False, indent=1)

creadas = []
for area in AREAS:
    if not area.get("existe"):
        guardar(pagina_area(area)); creadas.append(area["u"])
    for g in area["grupos"]:
        if g["u"] != area["u"]:
            guardar(pagina_grupo(g, area)); creadas.append(g["u"])
        for s in g["s"]:
            if s.get("existe"):
                continue
            guardar(pagina_servicio(s, area, g["s"])); creadas.append(s["u"])

menu = [{"area": a["area"], "u": a["u"], "grupos": [{"g": g["g"], "u": g.get("u"), "s": [{"n": s["n"], "d": s["d"], "u": s["u"]} for s in g["s"]]} for g in a["grupos"]]} for a in AREAS + [WEB]]
json.dump(menu, open(os.path.join(RAIZ, 'src', 'data', 'menu-servicios.json'), 'w'), ensure_ascii=False, indent=1)
assert len(set(creadas)) == len(creadas), 'URLs repetidas'
print(len(creadas), 'páginas')
