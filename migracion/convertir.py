"""
Convierte el contenido extraído de la web en WordPress (migracion/paginas/*.json)
en contenido para Astro, sin perder ninguna URL:

  - Entradas del blog → src/content/blog/<slug>.md  (Markdown + frontmatter)
  - Páginas de servicio, locales y demás → src/data/paginas/<ruta>.json
    (modelo por secciones: hero, secciones con tarjetas, pasos, FAQ…)
  - Casos de cliente → mismo modelo, tipo «caso»

Se conservan tal cual: title, description, Open Graph y los JSON-LD de cada URL.
Se quitan los restos de maquetación de Elementor (botones repetidos, teléfonos,
reseñas y formularios), que en la web nueva salen de componentes comunes.
Uso: python3 migracion/convertir.py
"""
import json, re, glob, os, html

BASE = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(BASE)
inv = {o['u']: o for o in json.load(open(f'{BASE}/inventario.json'))}

BLOG_SITEMAP = set()  # se rellena con las URL de post-sitemap (se detectan por el JSON-LD BlogPosting)

RUIDO = {
    'Te llamamos', 'Te llamamos gratis', '5,0', '★★★★★', '49 opiniones en Google', '49 opiniones', 'Pedir presupuesto',
    'o llámanos al', '856 30 85 62', 'o escríbenos por', 'WhatsApp', 'Empezar ahora', 'o', 'te llamamos nosotros',
    'Solicitar presupuesto', 'Quiero aparecer en la IA', 'Ver todas en Google →', 'Leer opinión', 'Toca para leer',
    'Opinión en Google', 'Cliente', 'DonDigital', 'Qué incluye', 'Teléfono:', 'WhatsApp:', 'Email:', 'marketing@dondigital.es',
    '**¿Prefieres llamarnos tú?**', 'L–J 9:30–18:00 · V 9:30–13:00', 'Pide presupuesto', 'Contactar', 'Llámanos',
}
FUERA_H2 = ('te llamamos nosotros', 'y te llamamos', 'te llamamos.', 'lo que dicen', 'y te enviamos la propuesta', 'cuéntanos tu proyecto', 'pide tu presupuesto')


def limpia_em(s):
    """*texto* → <em>texto</em> (segunda parte del titular en gris) y **x** → <b>x</b>."""
    s = html.escape(s.strip(), quote=False)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'\*(.+?)\*', r'<em>\1</em>', s)
    return s


def md_inline(s):
    """Enlaces [t](u) a HTML y negritas; para párrafos."""
    s = limpia_em(s)
    s = re.sub(r'\[([^\]]+)\]\(([^)]*)\)', r'<a href="\2">\1</a>', s)
    return s


def es_ruido(l):
    l = l.strip()
    return (not l) or l in RUIDO or l.startswith('★★★★★') or re.fullmatch(r'0\d|/ 0\d', l) is not None \
        or l.endswith('→') or l.startswith('Este formulario está protegido por reCAPTCHA') or l.startswith('Horario:')


def separa_paso(texto):
    """'01.Videollamada de 15 minutosNos cuentas…' → (título, descripción)."""
    t = re.sub(r'^\d+\.\s*', '', texto)
    m = re.search(r'([a-záéíóúñ0-9)»])([A-ZÁÉÍÓÚÑ¿])', t)
    if m:
        return t[:m.start() + 1].strip(), t[m.start() + 1:].strip()
    return t, ''


def item(l):
    x = l[2:].strip()
    m = re.match(r'\*\*(.+?)\*\*\s*(.*)', x)
    if m:
        t = re.sub(r'\*([^*]+)\*$', '', m.group(1)).strip()
        return {'t': limpia_em(t), 'd': md_inline(m.group(2))}
    return {'t': '', 'd': md_inline(x)}


def pagina(p):
    lineas = p['md'].split('\n')
    hero = {'h1': '', 'lead': '', 'img': '', 'alt': ''}
    secciones, sec, sub, faq = [], None, None, None
    i = 0
    # --- Hero: hasta el primer ##
    while i < len(lineas) and not lineas[i].startswith('## '):
        l = lineas[i].strip()
        if l.startswith('# ') and not hero['h1']:
            hero['h1'] = limpia_em(l[2:])
        elif hero['h1'] and not hero['lead'] and len(l) > 60 and not l.startswith(('![', '[', '-', '#')):
            hero['lead'] = md_inline(l)
        elif l.startswith('![') and not hero['img']:
            m = re.match(r'!\[(.*?)\]\((.*?)\)', l)
            if m: hero['alt'], hero['img'] = m.group(1), m.group(2)
        i += 1
    # --- Secciones
    while i < len(lineas):
        l = lineas[i].rstrip()
        s = l.strip()
        nxt = lineas[i + 1].strip() if i + 1 < len(lineas) else ''
        if s.startswith('## '):
            sec = {'h2': limpia_em(s[3:]), 'intro': [], 'items': [], 'subs': [], 'pasos': [], 'faq': [], 'imgs': [], 'botones': [], 'fuera': any(k in s.lower() for k in FUERA_H2)}
            secciones.append(sec); sub = faq = None
        elif sec is None:
            pass
        elif nxt.startswith('## ') and len(s) < 45 and not s.startswith(('-', '#', '!', '[')):
            pass  # antetítulo: fuera
        elif s.startswith('#### '):
            faq = {'q': limpia_em(s[5:].rstrip('+').strip()), 'a': []}
            sec['faq'].append(faq); sub = None
        elif s.startswith('### '):
            sub = {'t': limpia_em(s[4:]), 'ps': []}
            sec['subs'].append(sub); faq = None
        elif re.match(r'^\d+\. \d+\.', s):
            t, d = separa_paso(s.split('. ', 1)[1])
            sec['pasos'].append({'t': limpia_em(t), 'd': md_inline(d)})
        elif s.startswith('- '):
            it = item(s)
            (sub['ps'].append('• ' + (it['t'] + ' ' if it['t'] else '') + it['d']) if sub else sec['items'].append(it))
        elif s.startswith('!['):
            m = re.match(r'!\[(.*?)\]\((.*?)\)', s)
            if m: sec['imgs'].append({'alt': m.group(1), 'src': m.group(2)})
        elif s.startswith('[BOTÓN:'):
            m = re.match(r'\[BOTÓN: (.*?)\]\((.*?)\)', s)
            if m and m.group(2) and not m.group(2).startswith('#'): sec['botones'].append({'t': m.group(1), 'h': m.group(2)})
        elif s.startswith('También te puede interesar'):
            sec['rel'] = []
            j = i + 1
            while j < len(lineas) and lineas[j].strip() and not es_ruido(lineas[j]) and len(lineas[j]) < 40:
                sec['rel'].append(lineas[j].strip()); j += 1
            i = j; continue
        elif es_ruido(s):
            pass
        elif faq is not None:
            faq['a'].append(md_inline(s))
        elif sub is not None:
            sub['ps'].append(md_inline(s))
        else:
            sec['intro'].append(md_inline(s))
        i += 1
    secciones = [s for s in secciones if not s['fuera']]
    for s in secciones: s.pop('fuera', None)
    return hero, secciones


def caso(p):
    """Casos antiguos de cliente: título, ficha y párrafos con sentido."""
    ls = [l.strip() for l in p['md'].split('\n')]
    h1 = next((l[2:] for l in ls if l.startswith('# ') and len(l) > 3), '')
    h1 = re.sub(r'^\d+\.\s*', '', h1)
    i = ls.index(next(l for l in ls if l.startswith('# ') and len(l) > 3)) + 1
    ficha = [l for l in ls[i:i + 4] if l and not l.startswith('#') and len(l) < 80][:3]
    cuerpo, fase = [], None
    for k, l in enumerate(ls[i + 3:], start=i + 3):
        if l == 'Fase' and k + 2 < len(ls):
            fase = f"{ls[k + 1]} {ls[k + 2]}"
            cuerpo.append({'h': fase}); continue
        if l.startswith('[BOTÓN:'):
            m = re.match(r'\[BOTÓN: (.*?)\]\((.*?)\)', l)
            if m and m.group(2).startswith('http') and 'antimalwares.es' not in m.group(2) or (m and 'antimalwares' in h1.lower()):
                cuerpo.append({'b': m.group(1), 'h': m.group(2)})
            continue
        if len(l) > 55 and not l.startswith(('Aa', '#', '![')):
            if cuerpo and cuerpo[-1].get('h') and ls[k - 1].startswith(('0', 'Fase')): pass
            cuerpo.append({'p': md_inline(l)})
        if l.startswith('!['):
            m = re.match(r'!\[(.*?)\]\((.*?)\)', l)
            if m: cuerpo.append({'img': m.group(2), 'alt': m.group(1)})
    # quita títulos de fase repetidos con su propio texto
    return {'h1': html.escape(h1), 'ficha': [html.escape(x) for x in ficha], 'cuerpo': cuerpo}


def entrada(p, slug):
    """Entrada del blog → Markdown limpio."""
    md = p['md']
    md = md.split('![DonDigital](/wp-content/uploads/2026/07/cropped-Isotipo')[0]
    # Índices duplicados («En este artículo» y «Índice del artículo +»): se regeneran en la plantilla
    ids = dict(re.findall(r'\[([^\]]+)\]\(#([^)]+)\)', md))
    md = re.sub(r'En este artículo\n(?:\d+\. \[.*?\]\(#.*?\)\n)+', '', md)
    md = re.sub(r'#### Índice del artículo \+\n(?:\d+\. \[.*?\]\(#.*?\)\n)+', '', md)
    md = re.sub(r'^(#### .*?)\+$', r'\1', md, flags=re.M)
    lineas = md.strip().split('\n')
    img = alt = ''
    if lineas and lineas[0].startswith('!['):
        m = re.match(r'!\[(.*?)\]\((.*?)\)', lineas[0]); alt, img = m.group(1), m.group(2); lineas = lineas[1:]
    # «En 30 segundos» → bloque destacado
    cuerpo = '\n'.join(lineas).strip()
    cuerpo = re.sub(r'^En 30 segundos\n((?:- .*\n?)+)', lambda m: ':::resumen\n' + m.group(1).strip() + '\n:::\n', cuerpo, flags=re.M)
    # ids de los h2 para que los anclas antiguas sigan funcionando
    def h2(m):
        t = m.group(1).strip()
        return f'## {t} {{#{ids[t]}}}' if t in ids else m.group(0)
    cuerpo = re.sub(r'^## (.+)$', h2, cuerpo, flags=re.M)
    # Párrafos separados por línea en blanco
    cuerpo = re.sub(r'\n(?!\n)(?=[^\n\-#|\d:])', '\n\n', cuerpo)
    cuerpo = re.sub(r'\n{3,}', '\n\n', cuerpo)
    return img, alt, cuerpo


def ld_tipo(p):
    tipos = []
    for x in p['ld']:
        try:
            d = json.loads(x)
        except Exception:
            continue
        for n in (d.get('@graph') or [d]):
            t = n.get('@type'); tipos += t if isinstance(t, list) else [t]
    return tipos


def fecha_pub(p):
    for x in p['ld']:
        for f in re.findall(r'"datePublished":"([^"]+)"', x): return f
    return p.get('pub') or p.get('mod') or ''


def yaml(s): return json.dumps(s, ensure_ascii=False)


CASOS = {'/luciano-buscemi/', '/rentmacon/', '/obimasa/', '/lucia-hoyos/', '/joyeria-natalia/', '/greennap-cbd/', '/dialectia/', '/antimalwares/', '/ricardo-corzo/'}
ESPECIALES = {'/', '/blog/', '/blog/page/2/', '/contacto/', '/presupuestos/', '/calculadora-diseno-web/', '/presupuesto-de-tienda-online/',
              '/presupuesto-gestion-redes-sociales/', '/mapa-del-sitio/', '/politica-de-privacidad-y-aviso-legal/'}

os.makedirs(f'{RAIZ}/src/content/blog', exist_ok=True)
os.makedirs(f'{RAIZ}/src/data/paginas', exist_ok=True)
os.makedirs(f'{RAIZ}/src/data/especiales', exist_ok=True)
n = {'blog': 0, 'pagina': 0, 'caso': 0, 'especial': 0}
for f in sorted(glob.glob(f'{BASE}/paginas/*.json')):
    p = json.load(open(f))
    u = p['u']
    slug = u.strip('/').replace('/', '__') or 'inicio'
    seo = {'t': p['t'], 'd': p['d'], 'ogt': p['ogt'], 'ogd': p['ogd'], 'og': p['og'], 'ld': p['ld']}
    tipos = ld_tipo(p)
    if u in ESPECIALES:
        json.dump({'u': u, 'seo': seo, 'md': p['md']}, open(f'{RAIZ}/src/data/especiales/{slug}.json', 'w'), ensure_ascii=False, indent=1)
        n['especial'] += 1
    elif 'BlogPosting' in tipos or 'Article' in tipos and u not in CASOS and not u.startswith('/servicios') and p['md'].count('\n## ') >= 2 and 'cropped-Isotipo' in p['md']:
        img, alt, cuerpo = entrada(p, slug)
        h1 = next((l[2:] for l in p['md'].split('\n') if l.startswith('# ')), inv[u]['h1'])
        fm = {'url': u, 'titulo': p['t'], 'descripcion': p['d'], 'ogTitulo': p['ogt'], 'ogDescripcion': p['ogd'], 'imagenOg': p['og'],
              'h1': inv[u]['h1'], 'fecha': fecha_pub(p)[:10], 'modificado': (p.get('mod') or '')[:10], 'imagen': img, 'alt': alt}
        with open(f'{RAIZ}/src/content/blog/{slug}.md', 'w') as o:
            o.write('---\n' + ''.join(f'{k}: {yaml(v)}\n' for k, v in fm.items()) + f'ld: {yaml(p["ld"])}\n---\n\n' + cuerpo + '\n')
        n['blog'] += 1
    elif u in CASOS:
        json.dump({'u': u, 'tipo': 'caso', 'seo': seo, **caso(p)}, open(f'{RAIZ}/src/data/paginas/{slug}.json', 'w'), ensure_ascii=False, indent=1)
        n['caso'] += 1
    else:
        hero, secs = pagina(p)
        json.dump({'u': u, 'tipo': 'pagina', 'seo': seo, 'hero': hero, 'secciones': secs}, open(f'{RAIZ}/src/data/paginas/{slug}.json', 'w'), ensure_ascii=False, indent=1)
        n['pagina'] += 1
print(n, sum(n.values()))
