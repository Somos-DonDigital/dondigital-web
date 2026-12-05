/* Carga de Google Tag Manager. El identificador llega en data-gtm desde Base.astro. */
(function (w, d) {
  var id = d.currentScript && d.currentScript.dataset.gtm;
  if (!id) return;
  w.dataLayer = w.dataLayer || [];
  w.dataLayer.push({ 'gtm.start': Date.now(), event: 'gtm.js' });
  var s = d.createElement('script');
  s.async = true;
  s.src = 'https://www.googletagmanager.com/gtm.js?id=' + encodeURIComponent(id);
  d.head.appendChild(s);
})(window, document);
