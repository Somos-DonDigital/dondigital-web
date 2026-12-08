/**
 * Ventanas modales (SweetAlert2) con la identidad de DonDigital y formularios.
 *
 *  - pedirPresupuesto(): formulario «Pide presupuesto» en un modal.
 *  - agendarReunion():   explica la videollamada de 15 minutos y ofrece dejar los datos.
 *  - enlazarFormularios(): validación accesible de los formularios de la página.
 *  - enlazarAcciones():  botones con data-accion="presupuesto|reunion".
 *
 * IMPORTANTE: mientras no esté conectado el envío a MADOS (endpoint PHP en
 * LucusHost, pendiente) se valida y se muestra el acuse SIN enviar ni guardar
 * nada: ni cookies ni localStorage (requisito ISO 27001 del proyecto).
 * Estilos de los modales en global.css (.swal2-*).
 */
import Swal from 'sweetalert2';
import { EMPRESA } from '../data/empresa.js';

/** Configuración común de todos los modales */
export const swal = Swal.mixin({ confirmButtonText: 'Entendido', cancelButtonText: 'Cancelar', showCloseButton: true, closeButtonAriaLabel: 'Cerrar' });

/** Opciones del desplegable «¿Qué necesitas?» */
const SERVICIOS = ['Diseño web', 'Tienda online', 'Mantenimiento web', 'Branding y logotipo', 'Posicionamiento SEO', 'Google Ads y Meta Ads', 'Vídeos y redes sociales', 'Informática y ciberseguridad', 'Inteligencia artificial', 'Digitalización de empresas', 'Protección de datos (DPO)', 'Kit Digital', 'Otro'];
const B = import.meta.env.BASE_URL;
/** Aviso que se muestra en el acuse mientras no se envía de verdad */
const AVISO_PREVIA = '<p style="margin-top:14px;font-size:13px">Vista previa: el envío real se activará al conectar el formulario con MADOS.</p>';
/** Quita los caracteres que podrían inyectar HTML en el acuse */
const limpiar = (t = '') => t.trim().replace(/[<>&"]/g, '');

/** HTML del formulario del modal; «elegido» preselecciona un servicio */
const plantilla = (elegido = '') => `
  <form class="form" id="f-presupuesto" novalidate>
    <div class="campo"><label for="p-nombre">Nombre y apellidos</label><input id="p-nombre" name="nombre" autocomplete="name" required></div>
    <div class="campo"><label for="p-empresa">Empresa (opcional)</label><input id="p-empresa" name="empresa" autocomplete="organization"></div>
    <div class="campo"><label for="p-email">Correo electrónico</label><input id="p-email" name="email" type="email" autocomplete="email" required></div>
    <div class="campo"><label for="p-tel">Teléfono</label><input id="p-tel" name="tel" type="tel" autocomplete="tel" required></div>
    <div class="campo ancho"><label for="p-serv">¿Qué necesitas?</label><select id="p-serv" name="servicio" required><option value="">Selecciona un servicio</option>${SERVICIOS.map((s) => `<option${s === elegido ? ' selected' : ''}>${s}</option>`).join('')}</select></div>
    <div class="campo ancho"><label for="p-msg">Cuéntanos tu proyecto</label><textarea id="p-msg" name="mensaje" required></textarea></div>
    <div class="trampa" aria-hidden="true"><label>Web <input name="web" tabindex="-1" autocomplete="off"></label></div>
    <label class="check ancho"><input type="checkbox" name="privacidad" required><span>He leído y acepto la <a href="${B}politica-de-privacidad-y-aviso-legal/" target="_blank" rel="noopener">política de privacidad</a>.</span></label>
  </form>`;

export async function pedirPresupuesto(servicio = '') {
  const r = await swal.fire({
    customClass: { popup: 'swal-ancho' },
    title: 'Pide presupuesto',
    html: `<p style="margin-bottom:22px">Sin compromiso. Cuéntanos qué necesitas y te llamamos.</p>${plantilla(servicio)}`,
    showCancelButton: true,
    confirmButtonText: 'Enviar solicitud',
    focusConfirm: false,
    // Valida antes de cerrar y dice qué falta en una sola frase
    preConfirm: () => {
      const f = document.getElementById('f-presupuesto');
      if (f.elements.web.value) return false; // antispam: campo trampa relleno
      const faltan = [];
      if (!f.elements.nombre.value.trim()) faltan.push('tu nombre');
      if (!f.elements.email.checkValidity() || !f.elements.email.value) faltan.push('un correo válido');
      if (!f.elements.tel.value.trim()) faltan.push('un teléfono');
      if (!f.elements.servicio.value) faltan.push('el servicio');
      if (!f.elements.mensaje.value.trim()) faltan.push('el mensaje');
      if (!f.elements.privacidad.checked) faltan.push('aceptar la política de privacidad');
      if (faltan.length) { Swal.showValidationMessage('Falta ' + faltan.join(', ') + '.'); return false; }
      return { nombre: f.elements.nombre.value };
    },
  });
  if (!r.isConfirmed || !r.value) return;
  // TODO MADOS: POST al endpoint PHP (lead nuevo). En la vista previa no se envía nada.
  await swal.fire({ icon: 'success', title: 'Solicitud recibida', html: `Gracias, ${limpiar(r.value.nombre)}. Un especialista te llamará para conocer tu proyecto.${AVISO_PREVIA}` });
}

export function agendarReunion() {
  swal.fire({
    title: 'Videollamada de 15 minutos',
    html: `Como parte de nuestro procedimiento, empezamos con una videollamada breve para conocer tu negocio.<br><br>Pide tu cita llamando al <a href="tel:${EMPRESA.telefono}"><b>${EMPRESA.telefonoVisible}</b></a> o déjanos tus datos y te la proponemos.`,
    showCancelButton: true, confirmButtonText: 'Dejar mis datos', cancelButtonText: 'Cerrar',
  }).then((r) => { if (r.isConfirmed) pedirPresupuesto(); });
}

/**
 * Formularios de la página (contacto y calculadoras, components/Formulario.astro):
 * marca en rojo los campos que faltan (aria-invalid), lleva el foco al primero y
 * muestra el acuse. TODO MADOS: aquí se hará el POST al endpoint PHP.
 */
export function enlazarFormularios() {
  document.querySelectorAll('form[data-formulario]').forEach((f) => {
    f.addEventListener('submit', async (e) => {
      e.preventDefault();
      if (f.elements.web?.value) return; // antispam
      let primero = null;
      f.querySelectorAll('[required]').forEach((c) => {
        const ok = c.type === 'checkbox' ? c.checked : c.checkValidity() && c.value.trim() !== '';
        c.setAttribute('aria-invalid', ok ? 'false' : 'true');
        if (!ok && !primero) primero = c;
      });
      if (primero) {
        await swal.fire({ icon: 'warning', title: 'Falta algún dato', text: 'Revisa los campos marcados en rojo.' });
        primero.focus();
        return;
      }
      await swal.fire({ icon: 'success', title: 'Solicitud recibida', html: `Gracias, ${limpiar(f.elements.nombre?.value)}. Revisamos tu caso y te llamamos para concretar la videollamada de 15 minutos.${AVISO_PREVIA}` });
      f.reset();
    });
  });
}

/** Botones y enlaces con data-accion="presupuesto|reunion" (data-servicio preselecciona el servicio) */
export function enlazarAcciones() {
  document.addEventListener('click', (e) => {
    const b = e.target.closest('[data-accion]');
    if (!b) return;
    e.preventDefault();
    if (b.dataset.accion === 'presupuesto') pedirPresupuesto(b.dataset.servicio || '');
    if (b.dataset.accion === 'reunion') agendarReunion();
  });
}
