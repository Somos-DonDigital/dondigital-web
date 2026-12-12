"""Renders de marca DonDigital: cintas de líneas de luz en azules, estilo 3D.
Uso: python3 gen.py  -> escribe PNG en /home/claude/renders/out/"""
import math, os, random
import cairocffi as cairo
import numpy as np, cv2

OUT = '/home/claude/renders/out'; os.makedirs(OUT, exist_ok=True)

def hex2(c): c = c.lstrip('#'); return tuple(int(c[i:i+2], 16) / 255 for i in (0, 2, 4))
AZUL, CIAN, BLANCO = hex2('#3771cb'), hex2('#8fd0ff'), (1, 1, 1)

def mezcla(a, b, t): return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))

def render(nombre, W, H, cintas, fondo=('#030817', '#0b1f45'), luz=(0.7, 0.35), semilla=1):
    random.seed(semilla)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    # fondo: degradado radial marino
    g = cairo.RadialGradient(W * luz[0], H * luz[1], 0, W * luz[0], H * luz[1], max(W, H) * 0.9)
    g.add_color_stop_rgb(0, *hex2(fondo[1])); g.add_color_stop_rgb(1, *hex2(fondo[0]))
    c.set_source(g); c.paint(); s.flush()
    fondo_img = np.ndarray((H, W, 4), np.uint8, buffer=s.get_data())[:, :, :3].copy()
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    c.set_source_rgb(0, 0, 0); c.paint()
    c.set_operator(cairo.OPERATOR_ADD); c.set_line_cap(cairo.LINE_CAP_BUTT)
    for cin in cintas:
        N = cin.get('n', 140)
        x0, x1 = cin['x']
        pasos = 600
        for i in range(N):
            u = i / (N - 1)                       # posición a lo ancho de la cinta
            pts, prof = [], []
            for k in range(pasos + 1):
                t = k / pasos
                x = x0 + (x1 - x0) * t
                cy = H * (cin['y'] + sum(a * math.sin(f * t * math.tau + p) for a, f, p in cin['ondas']) - cin.get('pend', 0) * (t - 0.5))
                w = H * cin['ancho'] * (0.35 + 0.65 * math.sin(math.pi * min(1, max(0, t * 1.1 - 0.05))) ** 0.6)
                fi = cin['giro'][0] + cin['giro'][1] * t * math.tau
                ang = fi + (u - 0.5) * math.pi * cin.get('abre', 0.9)
                y = cy + w * math.sin(ang)
                z = math.cos(ang)                 # >0 delante
                pts.append((x, y)); prof.append(z)
            # trazo por tramos con brillo según profundidad
            for k in range(0, pasos, 2):
                z = sum(prof[k:k + 3]) / len(prof[k:k + 3])
                b = 0.04 + 0.96 * max(0, z) ** 1.6
                col = mezcla(AZUL, CIAN, u ** 1.3) if z > 0 else AZUL
                if z > 0.92 and u > 0.6: col = mezcla(col, BLANCO, 0.6)
                c.set_source_rgba(*col, cin.get('alfa', 0.42) * b)
                c.set_line_width(cin.get('grosor', 1.3) * (0.6 + 0.8 * max(0, z)))
                c.move_to(*pts[k])
                for p in pts[k + 1:k + 3]: c.line_to(*p)
                c.stroke()
    s.flush()
    img = np.ndarray((H, W, 4), np.uint8, buffer=s.get_data())[:, :, :3].copy()
    # resplandor a un cuarto de tamaño
    peq = cv2.resize(img, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    bl = cv2.GaussianBlur(peq, (0, 0), W / 160)
    bl = cv2.resize(bl, (W, H), interpolation=cv2.INTER_LINEAR)
    img = cv2.addWeighted(img, 1.0, bl, 1.4, 0)
    img = cv2.add(fondo_img, img)
    # grano fino para que no parezca vectorial
    ruido = np.random.default_rng(semilla).integers(0, 7, (H, W, 1), dtype=np.uint8)
    img = cv2.add(img, np.repeat(ruido, 3, axis=2))
    cv2.imwrite(f'{OUT}/{nombre}.png', img)
    cv2.imwrite(f'{OUT}/{nombre}.webp', img, [cv2.IMWRITE_WEBP_QUALITY, 82])
    print(nombre, W, H)

if __name__ == '__main__':
    W, H = 2880, 1440
    render('hero', W, H, [
        dict(x=(-300, W + 300), y=0.6, pend=0.9, ondas=[(0.1, 0.7, 3.4), (0.04, 1.3, 1.2)], ancho=0.3, giro=(0.4, 1.1), n=200, abre=1.1),
        dict(x=(-300, W + 300), y=0.68, pend=0.8, ondas=[(0.08, 0.6, 3.0), (0.04, 1.9, 0.1)], ancho=0.1, giro=(2.1, 1.4), n=80, alfa=0.3),
    ], luz=(0.78, 0.45), semilla=3)
    A, B = 1440, 1600
    render('area-tecnologia', A, B, [dict(x=(-200, A + 200), y=0.5, pend=0.3, ondas=[(0.1, 0.5, 2.2)], ancho=0.28, giro=(-1.2, 0.5), n=190)], luz=(0.6, 0.45), semilla=4)
    render('area-seguridad', A, B, [dict(x=(-200, A + 200), y=0.52, ondas=[(0.05, 0.9, 0.0)], ancho=0.26, giro=(1.57, 1.6), abre=1.6, n=210, alfa=0.36)], luz=(0.5, 0.5), semilla=5)
    render('area-digitalizacion', A, B, [
        dict(x=(-200, A + 200), y=0.4, pend=-0.5, ondas=[(0.08, 0.7, 2.4)], ancho=0.13, giro=(0.3, 1.0), n=120),
        dict(x=(-200, A + 200), y=0.6, pend=0.5, ondas=[(0.08, 0.6, 0.6)], ancho=0.13, giro=(1.9, 0.9), n=120)], luz=(0.5, 0.5), semilla=6)
    render('area-marca', A, B, [dict(x=(-200, A + 200), y=0.5, pend=-0.6, ondas=[(0.12, 0.5, 3.6), (0.03, 2.2, 0)], ancho=0.2, giro=(0.9, 1.9), n=180, abre=1.2)], luz=(0.4, 0.55), semilla=7)
