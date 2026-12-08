/**
 * Animaciones con GSAP + ScrollTrigger y desplazamiento suave con Lenis
 * (mismo sistema que la web del Puerto de Benalmádena).
 *
 * Se declaran en el HTML con atributos:
 *  data-a="linea"    cada línea del titular sube desde su máscara (.ln)
 *  data-a="aparece"  aparición escalonada al cargar la página
 *  data-r            aparece al entrar en pantalla (los que entran juntos, escalonados)
 *  data-a="foto"     la foto se descubre con una cortina y un leve zoom
 *  data-a="cinta"    cinta infinita (data-dur = segundos por vuelta)
 *  data-pie          el pie sube más despacio que la página
 *
 * Sin parpadeos: public/js/anim.js pone .anim en <html> antes de pintar (estados
 * iniciales en global.css); si este script no llega a ejecutarse, la clase se
 * retira sola a los 4 s. Con movimiento reducido no hay animaciones y todo se ve.
 */
import { gsap } from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
import Lenis from 'lenis';

/** Curvas: salida rápida y suave, y entrada-salida para las cortinas */
const SALIDA = 'expo.out';
const ENTRADA_SALIDA = 'expo.inOut';

/** Hueco que deja la cabecera fija al saltar a un ancla */
const desfase = () => -(document.querySelector('[data-cab]')?.offsetHeight ?? 76) - 24;

export function iniciarAnimaciones() {
  const html = document.documentElement;
  window.__anim = true; // avisa a anim.js de que las animaciones han arrancado
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) { html.classList.remove('anim'); return; }

  gsap.registerPlugin(ScrollTrigger);
  gsap.defaults({ ease: SALIDA });
  const $ = (s, raiz = document) => [...raiz.querySelectorAll(s)];

  /* --- Desplazamiento suave ------------------------------------------------ */
  // Los modales y el menú tienen su propio scroll, que Lenis no debe tocar
  const lenis = new Lenis({ lerp: 0.085, smoothWheel: true, anchors: false, allowNestedScroll: true,
    prevent: (n) => !!n.closest?.('.swal2-container, [data-lenis-prevent], .menu') });
  lenis.on('scroll', ScrollTrigger.update);
  gsap.ticker.add((t) => lenis.raf(t * 1000));
  gsap.ticker.lagSmoothing(0);

  const irA = (destino) =>
    lenis.scrollTo(destino, { offset: desfase(), duration: 1.4, easing: (x) => 1 - Math.pow(1 - x, 4) });

  // Anclas de la misma página: desplazamiento suave con el hueco de la cabecera
  document.addEventListener('click', (e) => {
    const a = e.target.closest('a[href*="#"]');
    if (!a || e.defaultPrevented || a.target === '_blank') return;
    const url = new URL(a.href, location.href);
    if (url.pathname !== location.pathname || !url.hash || url.hash === '#') return;
    const destino = document.getElementById(decodeURIComponent(url.hash.slice(1)));
    if (!destino) return;
    e.preventDefault();
    history.pushState(null, '', url.hash);
    irA(destino);
  });

  // Con el menú abierto (overflow hidden) o un modal visible, se detiene el desplazamiento
  const revisar = () => (html.style.overflow === 'hidden' || document.body.classList.contains('swal2-shown') ? lenis.stop() : lenis.start());
  new MutationObserver(revisar).observe(html, { attributes: true, attributeFilter: ['style'] });
  new MutationObserver(revisar).observe(document.body, { attributes: true, attributeFilter: ['class'] });

  /* --- Al cargar ------------------------------------------------------------ */
  gsap.to($('[data-a="linea"]'), { y: 0, duration: 1.3, stagger: 0.12, delay: 0.1 });
  gsap.to($('[data-a="aparece"]'), { y: 0, opacity: 1, duration: 1.2, stagger: 0.09, delay: 0.45 });

  /* --- Al entrar en pantalla, por lotes --------------------------------------- */
  ScrollTrigger.batch('[data-r]', { start: 'top 92%', once: true,
    onEnter: (lote) => gsap.to(lote, { y: 0, opacity: 1, duration: 1.1, stagger: 0.08, overwrite: true }) });

  /* --- Fotos con cortina ------------------------------------------------------ */
  $('[data-a="foto"]').forEach((el) => {
    const img = el.querySelector('img');
    const tl = gsap.timeline({ scrollTrigger: { trigger: el, start: 'top 90%', once: true } });
    tl.to(el, { clipPath: 'inset(0% 0% 0% 0% round 32px)', duration: 1.3, ease: ENTRADA_SALIDA });
    if (img) tl.fromTo(img, { scale: 1.22 }, { scale: 1, duration: 1.8 }, 0);
  });

  /* --- Cintas infinitas: solo se mueven mientras se ven ------------------------- */
  $('[data-a="cinta"]').forEach((el) => {
    // La lista va duplicada en el HTML: al recorrer la mitad, vuelve al inicio sin salto
    const tw = gsap.fromTo(el, { xPercent: 0 }, { xPercent: -50, duration: Number(el.dataset.dur || 34), ease: 'none', repeat: -1 });
    ScrollTrigger.create({ trigger: el, start: 'top bottom', end: 'bottom top', onToggle: (s) => (s.isActive ? tw.play() : tw.pause()) });
  });

  /* --- Pie por debajo del contenido: sube más despacio que la página ------------- */
  const pie = document.querySelector('[data-pie]');
  if (pie) gsap.fromTo(pie, { yPercent: -22 }, { yPercent: 0, ease: 'none', scrollTrigger: { trigger: pie, start: 'top bottom', end: 'bottom bottom', scrub: true, invalidateOnRefresh: true } });

  /* --- Medidas al día cuando cargan imágenes y fuentes ---------------------------- */
  let p = 0;
  const recalcular = () => { cancelAnimationFrame(p); p = requestAnimationFrame(() => ScrollTrigger.refresh()); };
  addEventListener('load', recalcular, { once: true });
  document.fonts?.ready.then(recalcular);
  $('img[loading="lazy"]').forEach((img) => { if (!img.complete) img.addEventListener('load', recalcular, { once: true }); });
  new ResizeObserver(recalcular).observe(document.body);
}
