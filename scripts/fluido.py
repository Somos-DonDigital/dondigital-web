"""Convierte tamaños de letra clamp(Apx, Bvw, Cpx) a la forma recomendada
clamp(Arem, Xrem + Yvw, Crem): mismo valor a 375 px y a 1440 px de ancho,
pero con parte en rem para que crezca con el zoom (WCAG 1.4.4).
Si máximo/mínimo > 2,5 sube el mínimo."""
import re, sys, pathlib
def conv(a, b, c, sep):
    a, b, c = float(a), float(b), float(c)
    if c / a > 2.5: a = round(c / 2.5)
    v = min(max(b * 14.4, a), c)          # valor a 1440 px
    m = (v - a) / (1440 - 375)             # px por px de viewport
    vw = round(m * 100, 3); base = round((a - m * 375) / 16, 4)
    r = lambda x: f"{round(x/16,4):g}rem"
    sp = '_' if sep == 'tw' else ' '
    signo = '+' if base >= 0 else '-'
    return f"clamp({r(a)},{sp if sep!='tw' else ''}{abs(base):g}rem{sp}{signo}{sp}{vw:g}vw,{sp if sep!='tw' else ''}{r(c)})"
pat_css = re.compile(r"(font-size:\s*)clamp\(\s*([\d.]+)px\s*,\s*([\d.]+)vw\s*,\s*([\d.]+)px\s*\)")
pat_tw = re.compile(r"text-\[clamp\(([\d.]+)px,([\d.]+)vw,([\d.]+)px\)\]")
n = 0
for f in sys.argv[1:]:
    p = pathlib.Path(f); s = p.read_text(); o = s
    s = pat_css.sub(lambda m: m.group(1) + conv(m.group(2), m.group(3), m.group(4), 'css'), s)
    s = pat_tw.sub(lambda m: 'text-[' + conv(m.group(1), m.group(2), m.group(3), 'tw') + ']', s)
    if s != o: p.write_text(s); n += 1; print('cambiado', f)
print(n)
