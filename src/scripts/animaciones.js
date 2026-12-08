/**
 * Animaciones con GSAP + ScrollTrigger y desplazamiento suave con Lenis
 * (mismo sistema que la web del Puerto de Benalmádena). Se declaran en el HTML:
 *  data-a="hero-img"  imagen del hero (zoom de entrada + parallax)
 *  data-a="linea"     líneas del titular (suben desde su máscara .ln)
 *  data-a="aparece"   aparición escalonada al cargar
 *  data-r             aparece al entrar en pantalla (los hermanos, escalonados)
 *  data-a="foto"      la foto se descubre con una cortina y un leve zoom
 *  data-a="cinta"     marquesina infinita (data-dur en segundos)
 *  data-cuenta="49"   contador animado (data-dec para decimales)
 * Sin parpadeos: Base.astro pone .anim en <html> antes de pintar; si este script
 * no llega a ejecutarse, la clase se retira sola a los 4 s.
 * Respeta prefers-reduced-motion: sin animaciones, todo visible.
 */
import { gsap } from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
import Lenis from 'lenis';

const SALIDA = 'expo.out';
const ENTRADA_SALIDA = 'expo.inOut';
const desfase = () => -(document.querySelector('[data-cab]')?.offsetHeight ?? 76) - 24;

export function iniciarAnimaciones() {
  const html = document.documentElement;
  window.__anim = true;
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) { html.classList.remove('anim'); return; }

  gsap.registerPlugin(ScrollTrigger);
  gsap.defaults({ ease: SALIDA });
  const $ = (s, raiz = document) => [...raiz.querySelectorAll(s)];

  /* Desplazamiento suave */
  const lenis = new Lenis({ lerp: 0.085, smoothWheel: true, anchors: false, allowNestedScroll: true,
    prevent: (n) => !!n.closest?.('.swal2-container, [data-lenis-prevent], .menu') });
  lenis.on('scroll', ScrollTrigger.update);
  gsap.ticker.add((t) => lenis.raf(t * 1000));
  gsap.ticker.lagSmoothing(0);

  const irA = (destino, inmediato = false) =>
    lenis.scrollTo(destino, { offset: desfase(), duration: inmediato ? 0 : 1.4, immediate: inmediato, easing: (x) => 1 - Math.pow(1 - x, 4) });

  // Anclas internas con el desfase de la cabecera fija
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

  // Menú a pantalla completa y modales paran el desplazamiento suave
  const revisar = () => (html.style.overflow === 'hidden' || document.body.classList.contains('swal2-shown') ? lenis.stop() : lenis.start());
  new MutationObserver(revisar).observe(html, { attributes: true, attributeFilter: ['style'] });
  new MutationObserver(revisar).observe(document.body, { attributes: true, attributeFilter: ['class'] });

  /* Hero */
  const heroImg = $('[data-a="hero-img"]');
  if (heroImg.length) {
    gsap.fromTo(heroImg, { scale: 1.12 }, { scale: 1, duration: 2.4 });
    gsap.to(heroImg, { yPercent: 8, ease: 'none', scrollTrigger: { trigger: heroImg[0].closest('section'), start: 'top top', end: 'bottom top', scrub: true } });
  }
  gsap.to($('[data-a="linea"]'), { y: 0, duration: 1.3, stagger: 0.12, delay: 0.1 });
  gsap.to($('[data-a="aparece"]'), { y: 0, opacity: 1, duration: 1.2, stagger: 0.09, delay: 0.45 });

  /* Apariciones por lotes */
  ScrollTrigger.batch('[data-r]', { start: 'top 92%', once: true,
    onEnter: (lote) => gsap.to(lote, { y: 0, opacity: 1, duration: 1.1, stagger: 0.08, overwrite: true }) });

  /* Fotos con cortina */
  $('[data-a="foto"]').forEach((el) => {
    const img = el.querySelector('img');
    const tl = gsap.timeline({ scrollTrigger: { trigger: el, start: 'top 90%', once: true } });
    tl.to(el, { clipPath: 'inset(0% 0% 0% 0% round 32px)', duration: 1.3, ease: ENTRADA_SALIDA });
    if (img) tl.fromTo(img, { scale: 1.22 }, { scale: 1, duration: 1.8 }, 0);
  });

  /* Contadores */
  $('[data-cuenta]').forEach((el) => {
    const n = Number(el.dataset.cuenta), dec = Number(el.dataset.dec || 0), o = { v: 0 };
    const fmt = (v) => v.toFixed(dec).replace('.', ',');
    el.textContent = fmt(0);
    gsap.to(o, { v: n, duration: 2.2, ease: 'power3.out', onUpdate: () => (el.textContent = fmt(o.v)), scrollTrigger: { trigger: el, start: 'top 92%', once: true } });
  });

  /* Marquesinas: solo se mueven mientras se ven */
  $('[data-a="cinta"]').forEach((el) => {
    const tw = gsap.fromTo(el, { xPercent: 0 }, { xPercent: -50, duration: Number(el.dataset.dur || 34), ease: 'none', repeat: -1 });
    ScrollTrigger.create({ trigger: el, start: 'top bottom', end: 'bottom top', onToggle: (s) => (s.isActive ? tw.play() : tw.pause()) });
  });

  /* Pie por debajo del contenido: sube más despacio que la página */
  const pie = document.querySelector('.pie');
  if (pie) gsap.fromTo(pie, { yPercent: -22 }, { yPercent: 0, ease: 'none', scrollTrigger: { trigger: pie, start: 'top bottom', end: 'bottom bottom', scrub: true, invalidateOnRefresh: true } });

  /* Medidas al día cuando cargan imágenes y fuentes */
  let p = 0;
  const recalcular = () => { cancelAnimationFrame(p); p = requestAnimationFrame(() => ScrollTrigger.refresh()); };
  addEventListener('load', recalcular, { once: true });
  document.fonts?.ready.then(recalcular);
  $('img[loading="lazy"]').forEach((img) => { if (!img.complete) img.addEventListener('load', recalcular, { once: true }); });
  new ResizeObserver(recalcular).observe(document.body);

  html.classList.add('anim-lista');
}
