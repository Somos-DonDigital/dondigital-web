/**
 * Nieve de temporada (1 dic – 7 ene), al estilo de la de Claude: copos diminutos, nítidos y escasos
 * que caen despacio. Va DETRÁS del contenido: cada sección lleva su propio lienzo al fondo
 * (z-index 0) y su contenido queda por encima. En fondos claros los copos son azul de marca muy
 * suave; en fondos oscuros o azules, blancos. No se ejecuta con «reducir movimiento» y solo anima
 * las secciones que están en pantalla.
 */
export function iniciarNieve(selector: string) {
  // Modo «fija»: un único lienzo fijo a pantalla completa detrás del contenido (mucho más ligero que uno por sección)
  if (selector === 'fija') return nieveFija();
  const hoy = new Date();
  const mes = hoy.getMonth();
  const enFechas = mes === 11 || (mes === 0 && hoy.getDate() <= 7);
  if (!enFechas || matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  type Copo = { x: number; y: number; r: number; v: number; d: number; a: number };
  type Capa = { el: HTMLElement; cv: HTMLCanvasElement; ctx: CanvasRenderingContext2D; an: number; al: number; copos: Copo[]; color: string; ver: boolean };
  const dpr = Math.min(devicePixelRatio || 1, 2);
  const capas: Capa[] = [];

  // ¿Fondo oscuro? Sube por los padres hasta encontrar un color de fondo opaco
  const esOscuro = (el: HTMLElement): boolean => {
    let n: HTMLElement | null = el;
    while (n) {
      const c = getComputedStyle(n).backgroundColor.match(/[\d.]+/g);
      if (c && (c.length < 4 || +c[3] > 0.5)) return 0.2126 * +c[0] + 0.7152 * +c[1] + 0.0722 * +c[2] < 150;
      n = n.parentElement;
    }
    return false;
  };
  const nuevo = (c: Capa, y?: number): Copo => ({
    x: Math.random() * c.an, y: y ?? Math.random() * c.al,
    r: 0.6 + Math.random() * 1.1, v: 0.18 + Math.random() * 0.42,
    d: Math.random() * Math.PI * 2, a: 0.35 + Math.random() * 0.65,
  });
  const medir = (c: Capa) => {
    c.an = c.el.clientWidth; c.al = c.el.clientHeight;
    c.cv.width = c.an * dpr; c.cv.height = c.al * dpr;
    c.ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    c.copos = Array.from({ length: Math.round(Math.min(160, (c.an * c.al) / 11000)) }, () => nuevo(c));
  };

  document.querySelectorAll<HTMLElement>(selector).forEach((el) => {
    const cv = document.createElement('canvas');
    cv.className = 'nieve';
    cv.setAttribute('aria-hidden', 'true');
    el.prepend(cv);
    el.classList.add('con-nieve');
    const c: Capa = { el, cv, ctx: cv.getContext('2d')!, an: 0, al: 0, copos: [], color: esOscuro(el) ? '255,255,255' : '55,113,203', ver: false };
    medir(c);
    capas.push(c);
  });
  if (!capas.length) return;

  const io = new IntersectionObserver((es) => es.forEach((e) => {
    const c = capas.find((k) => k.el === e.target);
    if (c) c.ver = e.isIntersecting;
  }));
  capas.forEach((c) => io.observe(c.el));
  addEventListener('resize', () => capas.forEach(medir));

  const claro = (c: Capa) => (c.color === '55,113,203' ? 0.32 : 0.85);
  const pinta = () => {
    for (const c of capas) {
      if (!c.ver) continue;
      const { ctx } = c;
      ctx.clearRect(0, 0, c.an, c.al);
      const k = claro(c);
      for (const p of c.copos) {
        p.y += p.v; p.d += 0.008; p.x += Math.sin(p.d) * 0.25;
        if (p.y > c.al + 3) Object.assign(p, nuevo(c, -3));
        ctx.beginPath();
        ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
        ctx.fillStyle = `rgba(${c.color},${(p.a * k).toFixed(3)})`;
        ctx.fill();
      }
    }
    requestAnimationFrame(pinta);
  };
  requestAnimationFrame(pinta);
}

function nieveFija() {
  const hoy = new Date();
  const mes = hoy.getMonth();
  if (!(mes === 11 || (mes === 0 && hoy.getDate() <= 7)) || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const cv = document.createElement('canvas');
  cv.className = 'nieve-fija';
  cv.setAttribute('aria-hidden', 'true');
  document.body.prepend(cv);
  const ctx = cv.getContext('2d')!;
  const dpr = Math.min(devicePixelRatio || 1, 1.5);
  let an = 0, al = 0;
  type Copo = { x: number; y: number; r: number; v: number; d: number; a: number };
  let copos: Copo[] = [];
  const nuevo = (y?: number): Copo => ({ x: Math.random() * an, y: y ?? Math.random() * al, r: 0.6 + Math.random() * 1.1, v: 0.18 + Math.random() * 0.42, d: Math.random() * Math.PI * 2, a: 0.35 + Math.random() * 0.65 });
  const medir = () => { an = innerWidth; al = innerHeight; cv.width = an * dpr; cv.height = al * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0); copos = Array.from({ length: Math.round(Math.min(110, (an * al) / 12000)) }, () => nuevo()); };
  medir();
  addEventListener('resize', medir);
  const pinta = () => {
    if (!document.hidden) {
      ctx.clearRect(0, 0, an, al);
      for (const p of copos) {
        p.y += p.v; p.d += 0.008; p.x += Math.sin(p.d) * 0.25;
        if (p.y > al + 3) Object.assign(p, nuevo(-3));
        ctx.beginPath(); ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
        ctx.fillStyle = `rgba(55,113,203,${(p.a * 0.32).toFixed(3)})`; ctx.fill();
      }
    }
    requestAnimationFrame(pinta);
  };
  requestAnimationFrame(pinta);
}
