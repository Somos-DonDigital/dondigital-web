"""
Estructura las páginas con plantilla propia (calculadoras, presupuestos, contacto, legal)
a partir de src/data/especiales/*.json (texto extraído de WordPress).
Añade a cada JSON los campos que usan sus plantillas. Uso: python3 migracion/especiales.py
"""
import json, re, os, html
R = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src/data/especiales')
e = lambda s: html.escape(s.strip(), quote=False)


def faq(md):
    out = []
    for b in re.split(r'^#### ', md, flags=re.M)[1:]:
        ls = [l for l in b.split('\n') if l.strip()]
        q = ls[0].rstrip('+').strip()
        a = []
        for l in ls[1:]:
            if l.startswith(('#', '[BOTÓN', 'Hazte una idea', 'damos el siguiente', 'Puedes empezar por')): break
            a.append(e(l))
        out.append({'q': e(q), 'a': a})
    return out


def calculadora(slug):
    p = json.load(open(f'{R}/{slug}.json'))
    md = p['md']
    ls = [l.strip() for l in md.split('\n')]
    h1 = ' '.join(l[2:] if l.startswith('# ') else l for l in ls[:2]).strip()
    intro = next(l for l in ls[2:] if len(l) > 80)
    planes, i = [], 0
    while i < len(ls):
        if ls[i] == 'Desde' and i >= 2:
            pl = {'n': ls[i - 2], 'd': ls[i - 1], 'precio': ls[i + 1], 'incl': '', 'items': [], 'pie': '', 'destacado': False}
            j = i + 2
            if ls[j].startswith('Incluye'): pl['incl'] = ls[j]; j += 1
            while j < len(ls) and ls[j].startswith('- '): pl['items'].append(e(ls[j][2:])); j += 1
            while j < len(ls) and not ls[j]: j += 1
            if j < len(ls) and len(ls[j]) > 40: pl['pie'] = e(ls[j]); j += 1
            if j < len(ls) and 'más elegido' in ls[j]: pl['destacado'] = True
            planes.append(pl); i = j
        i += 1
    fm = md.split('## Preguntas frecuentes')[0]
    tras = [l for l in fm.split('\n') if l.strip()]
    k = next((n for n, l in enumerate(tras) if l.strip() == 'Formulario'), None)
    form_t = tras[k + 1:k + 4] if k is not None else []
    p.update({'h1': e(h1.capitalize() if h1.isupper() else h1), 'intro': e(intro), 'planes': planes, 'formTxt': [e(x) for x in form_t], 'faq': faq(md)})
    json.dump(p, open(f'{R}/{slug}.json', 'w'), ensure_ascii=False, indent=1)
    return len(planes)


for s in ['calculadora-diseno-web', 'presupuesto-de-tienda-online', 'presupuesto-gestion-redes-sociales']:
    print(s, calculadora(s))

# Presupuestos: servicios con enlace a su calculadora
p = json.load(open(f'{R}/presupuestos.json'))
md = p['md']
servs = []
for b in re.split(r'^## ', md, flags=re.M)[1:]:
    if b.startswith('Preguntas'): break
    ls = [l for l in b.split('\n') if l.strip()]
    href = (re.search(r'\]\(([^)#][^)]*)\)', b) or [None, ''])[1]
    servs.append({'t': e(ls[0]), 'd': [e(x) for x in ls[1:3]], 'href': href})
p.update({'servicios': servs, 'faq': faq(md)})
json.dump(p, open(f'{R}/presupuestos.json', 'w'), ensure_ascii=False, indent=1)
print('presupuestos', len(servs))

# Contacto
p = json.load(open(f'{R}/contacto.json'))
ls = [l.strip() for l in p['md'].split('\n') if l.strip()]
p['parrafos'] = [e(l) for l in ls if len(l) > 90]
json.dump(p, open(f'{R}/contacto.json', 'w'), ensure_ascii=False, indent=1)

# Legal: tabla de información básica + resto en Markdown
p = json.load(open(f'{R}/politica-de-privacidad-y-aviso-legal.json'))
md = p['md']
m = re.search(r'### Información básica sobre protección de datos\n([\s\S]*?)\n(Conforme)', md)
filas = [l for l in m.group(1).split('\n') if l.strip()]
tabla = '| | |\n|---|---|\n' + '\n'.join(f'| **{filas[i]}** | {filas[i + 1]} |' for i in range(0, len(filas) - 1, 2))
md = md.replace(m.group(1), tabla + '\n')
md = re.sub(r'^\[Política de privacidad\]\(#privacidad\).*$', '', md, flags=re.M)
md = re.sub(r'^# .*\n', '', md, count=1)
md = re.sub(r'\n(?!\n)(?=[^\n\-#|\d])', '\n\n', md)
p['cuerpo'] = md
json.dump(p, open(f'{R}/politica-de-privacidad-y-aviso-legal.json', 'w'), ensure_ascii=False, indent=1)
print('legal ok')
