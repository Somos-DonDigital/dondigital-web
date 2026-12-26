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

# ---------------------------------------------------------------- catálogo
# Cada servicio: u, n (menú), d (menú), t (title), md (meta description), h1, lead,
# inc (qué incluye: 6 [t, d]), para (para quién: 4 [t, d]), faq (4 [q, a]), area
AREAS = [
  {
    "id": "it", "area": "Servicios IT", "u": "/servicios-it/",
    "hub": {
      "t": "Servicios IT para empresas: soporte y mantenimiento | DonDigital",
      "md": "Servicios IT para empresas: mantenimiento informático, soporte técnico, atención al usuario, gestión de sistemas y outsourcing IT. Remoto y presencial.",
      "h1": "Servicios IT para empresas, <em>tu departamento de informática.</em>",
      "lead": "Mantenimiento, soporte a usuarios, gestión de sistemas y outsourcing IT para empresas que dependen de sus equipos y no quieren un departamento propio.",
    },
    "grupos": [
      {"g": "Mantenimiento y soporte", "s": [
        {"u": "/servicios-informaticos/", "n": "Mantenimiento informático", "d": "Equipos, redes y usuarios al día", "existe": True, "lead": "Ordenadores, servidores, redes y copias cuidados cada mes, con soporte por teléfono y ticket."},
        {"u": "/servicios-it/soporte-tecnico-informatico/", "n": "Soporte técnico", "d": "Remoto en el momento o presencial",
         "t": "Soporte técnico informático para empresas | DonDigital",
         "md": "Soporte técnico informático para empresas: asistencia remota en el momento, visitas presenciales y centro de soporte con tickets.",
         "h1": "Soporte técnico informático, <em>cuando lo necesitas.</em>",
         "lead": "Cuando un equipo, el correo o la impresora fallan, nos conectamos en remoto y lo resolvemos. Si hace falta, vamos a tu empresa.",
         "inc": [["Asistencia remota", "Nos conectamos al equipo con tu permiso y lo resolvemos en el momento."], ["Visitas presenciales", "Para averías de hardware, instalaciones o cuando el remoto no basta."], ["Centro de soporte con tickets", "Cada incidencia queda registrada y ves en qué punto está."], ["Correo y accesos", "Contraseñas, cuentas, buzones y permisos que dejan de funcionar."], ["Impresoras y periféricos", "Drivers, escáneres, impresoras de red y TPV."], ["Programas de gestión", "Instalación y problemas con el software que usáis cada día."]],
         "para": [["Oficinas y despachos", "Equipos que no pueden parar en plena jornada."], ["Clínicas", "Programas de citas, historias y recepción siempre en marcha."], ["Comercios", "TPV, impresoras de tickets y conexión."], ["Equipos en remoto", "Usuarios que teletrabajan desde casa."]],
         "faq": [["¿Cuánto tardáis en atender una incidencia?", "Depende del plan contratado y de la urgencia. Las incidencias que paran el trabajo se atienden primero."], ["¿Tengo que estar delante del ordenador?", "Solo para dar permiso de conexión. Después puedes seguir con otra cosa."], ["¿Atendéis empresas sin contrato?", "Sí, con bonos de horas. Si la informática os da guerra a menudo, sale mejor un plan de mantenimiento."], ["¿Trabajáis con Mac y Windows?", "Sí, con los dos, y con servidores, NAS y móviles de empresa."]]},
        {"u": "/servicios-it/mantenimiento-preventivo/", "n": "Mantenimiento preventivo", "d": "Revisiones para que nada falle",
         "t": "Mantenimiento informático preventivo para empresas | DonDigital",
         "md": "Mantenimiento preventivo de ordenadores, servidores y redes: actualizaciones, revisión de copias, antivirus y estado del hardware cada mes.",
         "h1": "Mantenimiento preventivo, <em>para que no haya averías.</em>",
         "lead": "Revisamos tus equipos cada mes: actualizaciones, discos, copias y protección. Así los problemas se arreglan antes de parar el trabajo.",
         "inc": [["Actualizaciones", "Sistema operativo y programas al día, en horarios que no molestan."], ["Estado del hardware", "Discos, memoria y temperaturas antes de que avisen con una avería."], ["Copias de seguridad", "Comprobamos que terminan bien y que se pueden recuperar."], ["Antivirus", "Protección activa en todos los equipos y amenazas revisadas."], ["Limpieza y rendimiento", "Arranque, espacio en disco y programas que sobran."], ["Informe mensual", "Qué se ha revisado, qué se ha corregido y qué conviene renovar."]],
         "para": [["Empresas sin informático", "Alguien que vigile los equipos por vosotros."], ["Despachos y asesorías", "Datos de clientes que no se pueden perder."], ["Clínicas", "Equipos de recepción y consulta siempre listos."], ["Asociaciones", "Ordenadores compartidos y un NAS común."]],
         "faq": [["¿Cada cuánto hacéis la revisión?", "Una vez al mes como norma, y antes si la monitorización detecta algo."], ["¿Se para el trabajo mientras revisáis?", "No. La mayoría de tareas se hacen en remoto y fuera de horas punta."], ["¿Qué pasa si encontráis un problema?", "Si está incluido en el plan, lo corregimos. Si hay que cambiar una pieza, te lo proponemos antes."], ["¿Sirve para equipos antiguos?", "Sí, y te diremos cuáles compensa renovar y cuáles aguantan."]]},
        {"u": "/servicios-it/despliegues-y-puesta-en-marcha/", "n": "Despliegues y puesta en marcha", "d": "Equipos y sistemas nuevos sin parar",
         "t": "Despliegues IT y puesta en marcha de equipos | DonDigital",
         "md": "Despliegue de ordenadores, sistemas y servicios en empresas: preparación, migración de datos e instalación sin parar el trabajo diario.",
         "h1": "Despliegues IT, <em>sin parar tu empresa.</em>",
         "lead": "Equipos nuevos, cambio de servidor, mudanza de oficina o una sede más. Lo planificamos y lo instalamos en el orden y el horario que menos os afecte.",
         "inc": [["Planificación", "Calendario, ventanas de trabajo y qué se hace en cada paso."], ["Preparación de equipos", "Sistema, programas, usuarios y seguridad listos antes de llegar."], ["Migración de datos", "Archivos, correo y configuraciones del equipo viejo al nuevo."], ["Instalación en la oficina", "Montaje, cableado y pruebas en cada puesto."], ["Nuevas sedes", "Red, equipos y accesos para abrir una oficina más."], ["Retirada de equipos viejos", "Con borrado seguro de los datos antes de reciclarlos."]],
         "para": [["Renovación de equipos", "Cambiar varios ordenadores a la vez."], ["Mudanzas de oficina", "Que el lunes todo funcione en la nueva."], ["Empresas que crecen", "Nuevos puestos y nuevas sedes."], ["Cambio de servidor", "Pasar a un servidor nuevo o a la nube."]],
         "faq": [["¿Podéis trabajar fuera de horario?", "Sí. Los cambios que afectan a todos se hacen por la tarde o en fin de semana si hace falta."], ["¿Os encargáis de comprar los equipos?", "Sí, podemos suministrarlos o preparar los que ya tengáis."], ["¿Se pierde algo al migrar?", "Hacemos copia antes de empezar y comprobamos que todo está en su sitio al terminar."], ["¿Qué hacéis con los equipos viejos?", "Borramos los datos de forma segura y os ayudamos a reciclarlos o reutilizarlos."]]},
      ]},
      {"g": "Atención al usuario", "s": [
        {"u": "/servicios-it/service-desk/", "n": "Service Desk y CAU", "d": "Un punto único para las incidencias",
         "t": "Service Desk y CAU para empresas | DonDigital",
         "md": "Service Desk y Centro de Atención al Usuario para empresas: un punto único para incidencias y peticiones, con tickets, prioridades e informes.",
         "h1": "Service Desk y CAU, <em>un solo sitio para pedir ayuda.</em>",
         "lead": "Tu equipo abre la incidencia por teléfono, correo o en nuestro centro de soporte. Nosotros la clasificamos, la resolvemos y os informamos.",
         "inc": [["Centro de soporte propio", "Tickets en soporte.dondigital.es, con el historial de cada caso."], ["Varios canales", "Teléfono, correo, WhatsApp y portal de tickets."], ["Prioridades claras", "Lo que para el trabajo va primero."], ["Altas y bajas de usuarios", "Cuentas, permisos y equipos para quien entra y sale."], ["Base de conocimiento", "Las dudas frecuentes resueltas para que el equipo gane autonomía."], ["Informes", "Qué se ha pedido, cuánto se ha tardado y qué se repite."]],
         "para": [["Empresas con muchos usuarios", "Que nadie se quede esperando sin saber a quién llamar."], ["Franquicias y cadenas", "El mismo soporte para todas las tiendas."], ["Empresas con varias sedes", "Un único punto de contacto."], ["Departamentos IT pequeños", "Quitamos el primer nivel de encima a vuestro informático."]],
         "faq": [["¿Qué diferencia hay entre Service Desk y CAU?", "En la práctica, ambos son el punto donde los usuarios piden ayuda. Nosotros lo llevamos con tickets y prioridades."], ["¿Los usuarios hablan con una persona?", "Sí. El ticket queda registrado, pero hablas con un técnico de DonDigital."], ["¿Podemos ver las incidencias abiertas?", "Sí, en el centro de soporte se ve el estado de cada una."], ["¿Atendéis en otros idiomas?", "Consultadlo en la videollamada inicial según el caso."]]},
        {"u": "/servicios-it/soporte-informatico-para-franquicias/", "n": "Soporte para franquicias", "d": "El mismo soporte en cada tienda",
         "t": "Soporte informático para franquicias y cadenas | DonDigital",
         "md": "Soporte informático para franquicias y cadenas: TPV, red, equipos y usuarios de todas las tiendas con un único punto de contacto.",
         "h1": "Soporte informático para franquicias, <em>igual en cada tienda.</em>",
         "lead": "TPV, red, impresoras y equipos de todos los locales con el mismo procedimiento, el mismo contacto y un inventario común.",
         "inc": [["TPV y caja", "Puestos de venta, impresoras de tickets y datáfonos conectados."], ["Red de cada local", "Router, wifi y conexión con la central."], ["Aperturas", "Equipos y red listos para inaugurar una tienda nueva."], ["Inventario común", "Qué equipos hay en cada local y su estado."], ["Soporte remoto", "La mayoría de problemas se resuelven sin desplazarse."], ["Procedimientos iguales", "Cada tienda funciona y se configura de la misma manera."]],
         "para": [["Franquicias", "La central controla y cada tienda está atendida."], ["Cadenas de tiendas", "Locales en varias ciudades."], ["Restauración", "Comanderas, TPV e impresoras de cocina."], ["Clínicas en red", "Varias consultas con el mismo sistema."]],
         "faq": [["¿Atendéis tiendas en toda España?", "Sí, en remoto. Para lo presencial lo valoramos según la zona."], ["¿Podéis preparar la apertura de un local?", "Sí: red, equipos, TPV y pruebas antes de abrir."], ["¿La central puede ver las incidencias?", "Sí, por local, en el centro de soporte."], ["¿Trabajáis con nuestro TPV?", "Trabajamos con los habituales; lo revisamos en la videollamada inicial."]]},
      ]},
      {"g": "Servicios gestionados", "s": [
        {"u": "/servicios-it/gestion-de-sistemas/", "n": "Gestión de sistemas", "d": "Servidores y servicios cuidados",
         "t": "Gestión de sistemas informáticos para empresas | DonDigital",
         "md": "Gestión de sistemas para empresas: servidores, usuarios, permisos, actualizaciones y copias administrados por DonDigital.",
         "h1": "Gestión de sistemas, <em>administrada por nosotros.</em>",
         "lead": "Nos encargamos de tus servidores, usuarios, permisos y servicios: que estén actualizados, protegidos y funcionando.",
         "inc": [["Servidores Windows y Linux", "Administración, actualizaciones y revisión del rendimiento."], ["Usuarios y permisos", "Quién accede a qué, con orden y sin cuentas olvidadas."], ["Directorio y correo", "Cuentas de Microsoft 365, Google Workspace o servidor propio."], ["Actualizaciones planificadas", "Parches de seguridad sin sorpresas."], ["Copias y recuperación", "Copias de los sistemas y pruebas de restauración."], ["Documentación", "Qué hay, cómo está configurado y cómo se recupera."]],
         "para": [["Empresas con servidor propio", "Que alguien lo cuide de verdad."], ["Empresas en la nube", "Microsoft 365 o Google bien administrados."], ["Despachos", "Carpetas y permisos por cliente."], ["Industria", "Sistemas que no pueden parar."]],
         "faq": [["¿Necesito un servidor?", "No siempre. Te diremos si os conviene uno propio, la nube o una combinación."], ["¿Podéis administrar nuestro servidor actual?", "Sí. Primero lo revisamos y documentamos cómo está."], ["¿Hacéis las actualizaciones fuera de horario?", "Sí, las que requieren reinicio se programan cuando no molestan."], ["¿Qué pasa si se cae un servidor?", "Actuamos según la prioridad pactada y, si hace falta, recuperamos desde la copia."]]},
        {"u": "/servicios-it/monitorizacion-y-alertas/", "n": "Monitorización y alertas", "d": "Avisos antes de que algo falle",
         "t": "Monitorización de equipos y alertas IT | DonDigital",
         "md": "Monitorización de servidores, equipos, copias y red: alertas cuando algo empieza a fallar para actuar antes de que pare el trabajo.",
         "h1": "Monitorización y alertas, <em>antes de que falle.</em>",
         "lead": "Vigilamos el estado de servidores, equipos, copias y conexión. Cuando algo empieza a ir mal, nos llega el aviso y actuamos.",
         "inc": [["Estado de servidores", "Disco, memoria, procesador y servicios caídos."], ["Copias de seguridad", "Aviso si una copia no termina bien."], ["Discos y hardware", "Señales de que un disco va a fallar."], ["Conexión y red", "Caídas de internet, del router o de la VPN."], ["Antivirus", "Amenazas detectadas y equipos sin protección."], ["Informes", "Lo que ha pasado en el mes y lo que se ha hecho."]],
         "para": [["Empresas con servidor", "Saber al momento si algo deja de funcionar."], ["Copias críticas", "No descubrir un año después que no se hacían."], ["Varias sedes", "Todas las conexiones vigiladas."], ["Comercio online", "Equipos y conexión que no pueden caerse."]],
         "faq": [["¿Vigiláis también por la noche?", "Las alertas llegan siempre; la respuesta depende de la cobertura del plan contratado."], ["¿Hay que instalar algo?", "Un agente ligero en cada equipo o servidor que queremos vigilar."], ["¿Recibo yo también los avisos?", "Si quieres, sí, o solo un resumen mensual."], ["¿Afecta al rendimiento?", "No. El agente consume muy pocos recursos."]]},
      ]},
      {"g": "Outsourcing IT", "s": [
        {"u": "/servicios-it/outsourcing-it/", "n": "Outsourcing IT", "d": "Tu departamento IT, externo",
         "t": "Outsourcing IT: departamento informático externo | DonDigital",
         "md": "Outsourcing IT para empresas: soporte, sistemas, seguridad y proyectos con un departamento informático externo a tu medida.",
         "h1": "Outsourcing IT, <em>un departamento informático externo.</em>",
         "lead": "Todo lo que haría un departamento de informática, sin tener que contratarlo: soporte, sistemas, seguridad, compras y proyectos.",
         "inc": [["Soporte a usuarios", "Incidencias y peticiones del día a día."], ["Sistemas y servidores", "Administración y mantenimiento."], ["Ciberseguridad", "Protección de equipos, correo y copias."], ["Compras y renovaciones", "Qué comprar, cuándo y a qué precio."], ["Proyectos", "Migraciones, nuevas sedes, cambios de programa."], ["Asesoría a dirección", "Un interlocutor técnico para decidir con criterio."]],
         "para": [["Empresas de 5 a 100 puestos", "Demasiado grandes para improvisar, pequeñas para un departamento propio."], ["Empresas con un informático", "Reforzamos a vuestro técnico cuando no llega."], ["Empresas en crecimiento", "Escala sin contratar de golpe."], ["Dirección", "Que la informática deje de ser un problema."]],
         "faq": [["¿Es más caro que tener un informático?", "Normalmente no: pagas por un equipo completo con distintos perfiles sin los costes de una contratación."], ["¿Podéis trabajar con nuestro informático?", "Sí, como apoyo en lo que necesite."], ["¿Venís a la empresa?", "Cuando hace falta. El resto se resuelve en remoto."], ["¿Qué permanencia tiene?", "Lo concretamos en la propuesta, según el alcance."]]},
      ]},
    ],
  },
  {
    "id": "seg", "area": "Ciberseguridad", "u": "/ciberseguridad-para-empresas/", "existe": True,
    "grupos": [
      {"g": "Consultoría y concienciación", "s": [
        {"u": "/ciberseguridad-para-empresas/auditoria-de-seguridad-informatica/", "n": "Auditoría de seguridad", "d": "Dónde estás expuesto y qué mejorar",
         "t": "Auditoría de seguridad informática para empresas | DonDigital",
         "md": "Auditoría de seguridad informática: equipos, red, correo, contraseñas, copias y accesos revisados, con un plan de mejoras por prioridad.",
         "h1": "Auditoría de seguridad informática, <em>para saber dónde estás.</em>",
         "lead": "Revisamos equipos, red, correo, contraseñas, copias y accesos. Te entregamos un informe con los riesgos y un plan de mejoras por prioridad.",
         "inc": [["Equipos y servidores", "Actualizaciones, antivirus, cifrado y usuarios con permisos de más."], ["Red y wifi", "Router, puertos abiertos, wifi de invitados y accesos remotos."], ["Correo", "Configuración, suplantación y protección contra el phishing."], ["Contraseñas y accesos", "Doble factor, cuentas compartidas y antiguos empleados."], ["Copias de seguridad", "Si existen, si están fuera de la oficina y si se pueden recuperar."], ["Informe y plan", "Riesgos explicados en claro y qué hacer primero."]],
         "para": [["Empresas que nunca lo han revisado", "Saber de dónde partís."], ["Tras un susto", "Un correo raro, un virus o un acceso extraño."], ["Clientes que lo exigen", "Proveedores a los que piden garantías."], ["Antes de un seguro", "Las aseguradoras de ciberriesgo lo preguntan."]],
         "faq": [["¿Cuánto dura la auditoría?", "Depende del tamaño. En una pyme suele resolverse en pocos días."], ["¿Afecta al trabajo?", "No. Se hace en remoto y con poca intervención de vuestro equipo."], ["¿Qué recibo al final?", "Un informe con los riesgos, su prioridad y las medidas recomendadas."], ["¿Corregís lo que encontráis?", "Si quieres, sí; te presentamos el presupuesto de las mejoras."]]},
        {"u": "/ciberseguridad-para-empresas/gestion-de-vulnerabilidades/", "n": "Gestión de vulnerabilidades", "d": "Fallos detectados y corregidos",
         "t": "Gestión de vulnerabilidades para empresas | DonDigital",
         "md": "Gestión de vulnerabilidades: análisis periódico de equipos, servidores y web, priorización de fallos y corrección planificada.",
         "h1": "Gestión de vulnerabilidades, <em>antes de que alguien las use.</em>",
         "lead": "Analizamos periódicamente equipos, servidores y web en busca de fallos conocidos, los ordenamos por riesgo y los corregimos.",
         "inc": [["Análisis periódico", "Escaneos programados de equipos, servidores y servicios."], ["Priorización", "Primero lo que es grave y está expuesto a internet."], ["Parches y actualizaciones", "Corrección planificada de los fallos."], ["Web y WordPress", "Plugins, temas y versiones con fallos conocidos."], ["Seguimiento", "Qué se ha corregido y qué queda pendiente."], ["Informe", "Evolución de los riesgos mes a mes."]],
         "para": [["Empresas con servidores", "Servicios accesibles desde internet."], ["Webs y tiendas online", "WordPress y WooCommerce expuestos."], ["Sectores regulados", "Clínicas, despachos, asesorías."], ["Empresas con ENS", "Requisito de medidas de seguridad."]],
         "faq": [["¿Cada cuánto analizáis?", "Lo habitual es mensual; los sistemas críticos, con más frecuencia."], ["¿Puede romper algo el análisis?", "Se hace de forma controlada y se avisa antes de cualquier prueba con riesgo."], ["¿Corregís vosotros los fallos?", "Sí, o se los pasamos a vuestro proveedor con instrucciones claras."], ["¿Incluye la web?", "Sí, la web y la tienda online se pueden incluir."]]},
        {"u": "/ciberseguridad-para-empresas/formacion-y-concienciacion/", "n": "Formación y concienciación", "d": "Tu equipo, la primera defensa",
         "t": "Formación en ciberseguridad para empleados | DonDigital",
         "md": "Formación y concienciación en ciberseguridad para empleados: phishing, contraseñas, correo y buenas prácticas, con sesiones y simulaciones.",
         "h1": "Formación en ciberseguridad, <em>para todo tu equipo.</em>",
         "lead": "La mayoría de ataques empiezan con un correo o una contraseña débil. Formamos a tu equipo para que sepa reconocerlos y qué hacer.",
         "inc": [["Sesiones prácticas", "En remoto o en la oficina, con ejemplos reales del sector."], ["Phishing", "Cómo reconocer correos, SMS y llamadas fraudulentas."], ["Contraseñas y doble factor", "Gestores de contraseñas como LastPass y verificación en dos pasos."], ["Simulaciones", "Correos de prueba para medir y mejorar."], ["Teletrabajo y móviles", "Buenas prácticas fuera de la oficina."], ["Qué hacer ante un incidente", "A quién avisar y qué no tocar."]],
         "para": [["Toda la plantilla", "Cualquiera puede abrir el correo equivocado."], ["Administración y contabilidad", "Fraude del CEO y facturas falsas."], ["Dirección", "Riesgos y responsabilidades."], ["Nuevas incorporaciones", "Formación al entrar."]],
         "faq": [["¿Cuánto dura una sesión?", "Entre una y dos horas, adaptadas al nivel del equipo."], ["¿Es presencial?", "Puede ser presencial o en videollamada."], ["¿Entregáis certificado de asistencia?", "Sí, para que quede constancia de la formación."], ["¿Sirve para el RGPD?", "Sí, la formación del personal es una de las medidas que se recomiendan."]]},
      ]},
      {"g": "Protección de infraestructura y datos", "s": [
        {"u": "/threatdown/", "n": "Antivirus ThreatDown", "d": "Protección de equipos, partner oficial", "existe": True},
        {"u": "/ciberseguridad-para-empresas/seguridad-del-correo/", "n": "Seguridad del correo", "d": "Phishing y suplantaciones fuera",
         "t": "Seguridad del correo electrónico para empresas | DonDigital",
         "md": "Seguridad del correo para empresas: filtro de phishing y spam, configuración SPF, DKIM y DMARC, y protección contra suplantaciones.",
         "h1": "Seguridad del correo, <em>que no te suplanten.</em>",
         "lead": "Configuramos y protegemos el correo de tu empresa para frenar el phishing, el spam y las suplantaciones de tu dominio.",
         "inc": [["SPF, DKIM y DMARC", "Que nadie pueda enviar correos haciéndose pasar por tu dominio."], ["Filtro antiphishing", "Correos maliciosos bloqueados antes de llegar."], ["Doble factor", "Cuentas protegidas aunque roben la contraseña."], ["Microsoft 365 y Google", "Configuración de seguridad de cada plataforma."], ["Avisos de reenvíos", "Reglas sospechosas detectadas en los buzones."], ["Formación", "Cómo reconocer un correo fraudulento."]],
         "para": [["Administración", "Facturas y cambios de cuenta bancaria falsos."], ["Despachos", "Información confidencial de clientes."], ["Comercio online", "Suplantaciones a clientes."], ["Cualquier empresa con dominio", "Tu marca en el remitente."]],
         "faq": [["¿Qué es DMARC?", "Una configuración del dominio que indica qué hacer con los correos que se hacen pasar por ti."], ["¿Tengo que cambiar de proveedor de correo?", "No. Trabajamos con el que tengáis."], ["¿Llegarán peor mis correos?", "Al contrario: un dominio bien configurado tiene mejor entrega."], ["¿Protege del fraude del CEO?", "Reduce mucho el riesgo, junto con la formación del equipo."]]},
        {"u": "/ciberseguridad-para-empresas/proteccion-ransomware/", "n": "Protección frente al ransomware", "d": "Prevenir, detectar y recuperar",
         "t": "Protección contra el ransomware para empresas | DonDigital",
         "md": "Protección frente al ransomware: antivirus gestionado, copias inmutables, actualizaciones y plan de recuperación para empresas.",
         "h1": "Protección frente al ransomware, <em>y un plan si llega.</em>",
         "lead": "Combinamos protección de equipos, copias que no se pueden cifrar y un plan para volver a trabajar si ocurre lo peor.",
         "inc": [["Antivirus gestionado", "ThreatDown en todos los equipos, vigilado por nosotros."], ["Copias inmutables", "Copias que el ransomware no puede borrar ni cifrar."], ["Actualizaciones", "Los fallos que usan los atacantes, corregidos."], ["Accesos remotos seguros", "Escritorios remotos y VPN bien cerrados."], ["Plan de recuperación", "Qué se restaura primero y en cuánto tiempo."], ["Respuesta ante incidentes", "Aislar, investigar y recuperar con orden."]],
         "para": [["Empresas con servidor", "El objetivo preferido de los ataques."], ["Despachos y clínicas", "Datos que no se pueden perder."], ["Industria y logística", "Producción que no puede parar."], ["Empresas que ya lo han sufrido", "Que no vuelva a pasar."]],
         "faq": [["¿Basta con un antivirus?", "No. Hacen falta también copias aisladas, actualizaciones y accesos bien protegidos."], ["¿Qué es una copia inmutable?", "Una copia que no se puede modificar ni borrar durante un tiempo, ni siquiera con una cuenta de administrador."], ["Nos han cifrado los datos, ¿qué hacemos?", "Desconecta los equipos de la red, no pagues y llámanos cuanto antes."], ["¿Recuperáis datos cifrados?", "Si hay copias, sí. Sin copias depende del caso, y no siempre es posible."]]},
        {"u": "/ciberseguridad-para-empresas/borrado-seguro-de-datos/", "n": "Borrado seguro de datos", "d": "Equipos retirados sin riesgo",
         "t": "Borrado seguro de datos y discos | DonDigital",
         "md": "Borrado seguro de discos y equipos antes de reciclarlos, venderlos o reutilizarlos, con informe de lo borrado.",
         "h1": "Borrado seguro de datos, <em>antes de que el equipo salga.</em>",
         "lead": "Antes de reciclar, vender o reutilizar un ordenador, borramos sus datos de forma que no se puedan recuperar y te entregamos el informe.",
         "inc": [["Discos y SSD", "Borrado con métodos que impiden la recuperación."], ["Ordenadores y portátiles", "Antes de reciclarlos o donarlos."], ["Servidores y NAS", "Retirada de equipos con datos de toda la empresa."], ["Móviles y tabletas", "Restablecimiento seguro y cuentas desvinculadas."], ["Informe de borrado", "Qué equipo, qué disco y cuándo se borró."], ["Reciclaje", "Os ayudamos a gestionar la retirada del equipo."]],
         "para": [["Renovación de equipos", "Lo viejo sale limpio."], ["Bajas de empleados", "Portátiles que pasan a otra persona."], ["Despachos y clínicas", "Datos especialmente protegidos."], ["Cierre o mudanza", "Equipos que no se van a usar."]],
         "faq": [["¿Formatear no es suficiente?", "No. Un formateo normal deja los datos recuperables con programas sencillos."], ["¿Puedo seguir usando el disco?", "Sí, salvo que se pida la destrucción física."], ["¿Me dais un justificante?", "Sí, un informe con los equipos y discos borrados."], ["¿Sirve para el RGPD?", "Sí, ayuda a demostrar que los datos se eliminaron correctamente."]]},
      ]},
      {"g": "Cumplimiento normativo", "s": [
        {"u": "/delegado-proteccion-datos/", "n": "Delegado de Protección de Datos", "d": "DPD certificado, desde 475 € al año", "existe": True},
        {"u": "/ciberseguridad-para-empresas/consultoria-rgpd/", "n": "Consultoría RGPD", "d": "Documentación y medidas al día",
         "t": "Consultoría RGPD y protección de datos | DonDigital",
         "md": "Consultoría RGPD para empresas: registro de actividades, contratos, textos legales de la web, cookies y medidas de seguridad.",
         "h1": "Consultoría RGPD, <em>cumplir sin complicarte.</em>",
         "lead": "Preparamos la documentación de protección de datos de tu empresa y de tu web, y las medidas técnicas para cumplirla de verdad.",
         "inc": [["Registro de actividades", "Qué datos tratáis, para qué y cuánto tiempo."], ["Contratos con proveedores", "Encargados del tratamiento bien firmados."], ["Web y cookies", "Aviso legal, privacidad y banner de cookies correctos."], ["Medidas de seguridad", "Copias, accesos y cifrado alineados con el RGPD."], ["Derechos de las personas", "Cómo responder a una solicitud de acceso o supresión."], ["Brechas de seguridad", "Qué hacer y cuándo avisar a la AEPD."]],
         "para": [["Clínicas y centros de salud", "Datos de salud de pacientes."], ["Despachos y asesorías", "Información de clientes."], ["Centros educativos", "Datos de menores y familias."], ["Tiendas online", "Clientes, pagos y cookies."]],
         "faq": [["¿Necesito un Delegado de Protección de Datos?", "Depende de la actividad. Si lo necesitas, tenemos el servicio de DPD certificado."], ["¿Incluye la web?", "Sí: textos legales y banner de cookies."], ["¿Cada cuánto hay que revisarlo?", "Cuando cambie la actividad y, como mínimo, una vez al año."], ["¿Hacéis también la parte técnica?", "Sí, y ahí está la diferencia: aplicamos las medidas, no solo las escribimos."]]},
        {"u": "/ciberseguridad-para-empresas/esquema-nacional-de-seguridad/", "n": "Esquema Nacional de Seguridad", "d": "Adecuación al ENS",
         "t": "Adecuación al Esquema Nacional de Seguridad (ENS) | DonDigital",
         "md": "Adecuación al Esquema Nacional de Seguridad para empresas que trabajan con la Administración: análisis, medidas y documentación.",
         "h1": "Esquema Nacional de Seguridad, <em>para trabajar con la Administración.</em>",
         "lead": "Si tu empresa presta servicios a la Administración pública, te ayudamos a adecuarte al ENS: análisis, medidas y documentación.",
         "inc": [["Análisis inicial", "Qué categoría os aplica y qué os falta."], ["Política de seguridad", "Documentos exigidos por el esquema."], ["Medidas técnicas", "Accesos, copias, registros y protección de equipos."], ["Gestión de riesgos", "Riesgos identificados y su tratamiento."], ["Preparación de la declaración o certificación", "Lo que pide el proceso, paso a paso."], ["Mantenimiento", "Revisiones para mantener la conformidad."]],
         "para": [["Proveedores de la Administración", "Contratos públicos que lo exigen."], ["Empresas tecnológicas", "Software y servicios para entidades públicas."], ["Asociaciones y fundaciones", "Que gestionan servicios públicos."], ["Licitaciones", "Requisito para presentarse."]],
         "faq": [["¿Qué es el ENS?", "El marco de seguridad que deben cumplir la Administración y las empresas que le prestan servicios."], ["¿DonDigital cumple el ENS?", "Sí, DonDigital tiene la declaración de conformidad del ENS en categoría básica."], ["¿Cuánto se tarda?", "Depende de la categoría y de cómo esté la empresa al empezar."], ["¿Es lo mismo que el RGPD?", "No, aunque muchas medidas coinciden y se trabajan juntas."]]},
      ]},
    ],
  },
  {
    "id": "inf", "area": "Infraestructura IT", "u": "/infraestructura-it/",
    "hub": {
      "t": "Infraestructura IT para empresas: servidores, redes y equipos | DonDigital",
      "md": "Infraestructura IT para empresas: servidores y cloud, hardware y puesto de trabajo, redes y wifi, videovigilancia y Microsoft 365.",
      "h1": "Infraestructura IT, <em>preparada para crecer.</em>",
      "lead": "Servidores, nube, equipos, redes y Microsoft 365 pensados para cómo trabaja tu empresa, instalados y mantenidos por nosotros.",
    },
    "grupos": [
      {"g": "Servidores y cloud", "s": [
        {"u": "/infraestructura-it/servidores-para-empresas/", "n": "Servidores para empresas", "d": "Físicos o virtuales, bien dimensionados",
         "t": "Servidores para empresas: instalación y mantenimiento | DonDigital",
         "md": "Servidores para empresas: estudio, suministro, instalación, virtualización y mantenimiento de servidores físicos y virtuales.",
         "h1": "Servidores para empresas, <em>a la medida de tu trabajo.</em>",
         "lead": "Te ayudamos a elegir, instalar y mantener el servidor que necesitas: en la oficina, virtualizado o en la nube.",
         "inc": [["Estudio de necesidades", "Usuarios, programas y datos para dimensionar bien."], ["Suministro", "Dell, HP, Lenovo y otras marcas, con garantía."], ["Virtualización", "Varios servidores en una sola máquina con Proxmox o Hyper-V."], ["Instalación y migración", "Del servidor viejo al nuevo sin perder datos."], ["Copias y SAI", "Protección ante fallos y cortes de luz."], ["Mantenimiento", "Actualizaciones, vigilancia y soporte."]],
         "para": [["Programas de gestión", "ERP y contabilidad en red."], ["Archivos compartidos", "Carpetas comunes con permisos."], ["Despachos", "Expedientes centralizados."], ["Industria", "Sistemas de planta."]],
         "faq": [["¿Servidor propio o nube?", "Depende de los programas, la conexión y el presupuesto. Lo vemos juntos en el estudio."], ["¿Qué es virtualizar?", "Tener varios servidores independientes dentro de una misma máquina."], ["¿Cuánto dura un servidor?", "Con mantenimiento, entre cinco y siete años de forma habitual."], ["¿Os encargáis de la garantía?", "Sí, gestionamos las incidencias con el fabricante."]]},
        {"u": "/infraestructura-it/cloud-y-migracion/", "n": "Cloud y migración a la nube", "d": "Trabaja desde cualquier sitio",
         "t": "Cloud y migración a la nube para empresas | DonDigital",
         "md": "Migración a la nube para empresas: archivos, correo, programas y servidores en cloud, con seguridad y sin parar el trabajo.",
         "h1": "Cloud para empresas, <em>migración sin sustos.</em>",
         "lead": "Llevamos tus archivos, correo y servidores a la nube con orden: plan, pruebas y migración sin parar el trabajo.",
         "inc": [["Estudio previo", "Qué conviene subir a la nube y qué no."], ["Archivos en la nube", "OneDrive, SharePoint o Google Drive organizados."], ["Correo", "Migración de buzones sin perder mensajes."], ["Servidores en la nube", "Servidores virtuales para programas y webs."], ["Seguridad", "Accesos, doble factor y copias de la nube."], ["Formación", "Que el equipo sepa trabajar de la nueva forma."]],
         "para": [["Teletrabajo", "Acceso desde casa y en movilidad."], ["Varias sedes", "Todos con los mismos archivos."], ["Servidor antiguo", "Una alternativa a renovarlo."], ["Empresas que crecen", "Pagar por lo que se usa."]],
         "faq": [["¿Es seguro tener los datos en la nube?", "Sí, si se configura bien: accesos, doble factor y copias propias."], ["¿Se pierde algo al migrar?", "Hacemos copia antes y comprobamos que todo está al terminar."], ["¿Cuánto tarda?", "Depende del volumen. Planificamos para que el trabajo no se pare."], ["¿Qué nube usáis?", "Microsoft 365, Google Workspace o servidores virtuales, según el caso."]]},
        {"u": "/infraestructura-it/nas-y-almacenamiento/", "n": "NAS y almacenamiento", "d": "Datos centralizados y protegidos",
         "t": "NAS y almacenamiento de datos para empresas | DonDigital",
         "md": "NAS y almacenamiento para empresas: instalación de Synology o QNAP, carpetas compartidas, permisos, copias y acceso remoto.",
         "h1": "NAS y almacenamiento, <em>tus datos en su sitio.</em>",
         "lead": "Instalamos y configuramos un NAS para centralizar los archivos de la empresa, con permisos, copias y acceso seguro desde fuera.",
         "inc": [["Elección del equipo", "Synology o QNAP, con los discos adecuados."], ["Carpetas y permisos", "Cada departamento ve lo suyo."], ["Discos en espejo", "Si falla un disco, no se pierden datos."], ["Copias fuera de la oficina", "Del NAS a la nube o a otro equipo."], ["Acceso remoto seguro", "Archivos desde fuera sin abrir la puerta a ataques."], ["Mantenimiento", "Actualizaciones y vigilancia de los discos."]],
         "para": [["Oficinas pequeñas", "Alternativa sencilla a un servidor."], ["Fotografía y diseño", "Archivos grandes y muchos."], ["Asociaciones", "Documentos compartidos."], ["Copias de seguridad", "Destino de las copias de los equipos."]],
         "faq": [["¿Un NAS es una copia de seguridad?", "No por sí solo. Hay que copiar también el NAS a otro sitio."], ["¿Qué capacidad necesito?", "Calculamos lo que tenéis hoy y el crecimiento previsto."], ["¿Puedo acceder desde casa?", "Sí, de forma segura."], ["¿Qué pasa si se rompe un disco?", "Se cambia y el NAS reconstruye los datos sin perderlos."]]},
      ]},
      {"g": "Hardware y puesto de trabajo", "s": [
        {"u": "/infraestructura-it/hardware-para-empresas/", "n": "Hardware para empresas", "d": "PC, Mac, portátiles y SAI",
         "t": "Hardware para empresas: ordenadores, portátiles y SAI | DonDigital",
         "md": "Suministro de hardware para empresas: ordenadores, Mac, portátiles, monitores, SAI y periféricos, preparados y listos para trabajar.",
         "h1": "Hardware para empresas, <em>listo para trabajar.</em>",
         "lead": "Te asesoramos y suministramos ordenadores, portátiles, monitores, SAI y periféricos, y te los entregamos configurados.",
         "inc": [["Asesoramiento", "El equipo justo para cada puesto, sin pagar de más."], ["PC, Mac y portátiles", "Primeras marcas con garantía."], ["Monitores y periféricos", "Puestos cómodos y completos."], ["SAI", "Que un corte de luz no tumbe servidores ni equipos."], ["Configuración previa", "Llegan con programas, usuario y seguridad."], ["Garantías", "Gestionamos las averías con el fabricante."]],
         "para": [["Renovación de equipos", "Cambiar varios puestos de golpe."], ["Nuevas incorporaciones", "Equipo listo el primer día."], ["Diseño y vídeo", "Estaciones de trabajo potentes."], ["Comercios", "TPV e impresoras."]],
         "faq": [["¿Trabajáis con marcas concretas?", "Con las principales: Dell, HP, Lenovo, Apple y otras según el uso."], ["¿Me lo entregáis configurado?", "Sí, listo para encender y trabajar."], ["¿Puedo pagarlo a plazos?", "Sí, con renting tecnológico."], ["¿Qué hago con los equipos viejos?", "Borramos los datos de forma segura y os ayudamos a reciclarlos."]]},
        {"u": "/infraestructura-it/renting-tecnologico/", "n": "Renting tecnológico", "d": "Equipos por una cuota mensual",
         "t": "Renting tecnológico para empresas | DonDigital",
         "md": "Renting tecnológico para empresas: ordenadores, portátiles, servidores y equipos por una cuota mensual, con renovación al terminar.",
         "h1": "Renting tecnológico, <em>equipos nuevos sin descapitalizarte.</em>",
         "lead": "Ordenadores, portátiles y servidores por una cuota mensual. Al terminar el contrato, renuevas los equipos.",
         "inc": [["Cuota mensual", "Sin un gran desembolso inicial."], ["Equipos nuevos", "Ordenadores, portátiles, servidores y periféricos."], ["Configuración incluida", "Te llegan listos para trabajar."], ["Mantenimiento", "Se puede sumar nuestro soporte informático."], ["Renovación", "Equipos al día al final de cada contrato."], ["Gestión con la financiera", "Nos encargamos del papeleo."]],
         "para": [["Empresas que crecen", "Más puestos sin tocar la tesorería."], ["Renovaciones grandes", "Cambiar todo el parque."], ["Autónomos y pymes", "Cuotas previsibles."], ["Proyectos temporales", "Equipos durante un tiempo."]],
         "faq": [["¿Es deducible?", "Las cuotas suelen ser gasto deducible; consúltalo con tu asesoría."], ["¿Qué pasa al terminar?", "Puedes renovar los equipos, devolverlos o quedártelos según el contrato."], ["¿Hay que pasar un estudio?", "Sí, la entidad financiera estudia cada operación."], ["¿Incluye el soporte?", "Se puede combinar con nuestro mantenimiento informático."]]},
        {"u": "/infraestructura-it/onboarding-y-offboarding-it/", "n": "Onboarding y offboarding IT", "d": "Altas y bajas de empleados",
         "t": "Onboarding y offboarding IT de empleados | DonDigital",
         "md": "Onboarding y offboarding IT: equipo, cuentas y accesos listos el primer día, y retirada ordenada de accesos y datos cuando alguien se va.",
         "h1": "Onboarding y offboarding IT, <em>altas y bajas sin olvidos.</em>",
         "lead": "Cuando alguien entra, su equipo y sus cuentas están listos el primer día. Cuando se va, retiramos accesos y recuperamos el equipo y los datos.",
         "inc": [["Equipo preparado", "Portátil o PC con programas y seguridad."], ["Cuentas y accesos", "Correo, carpetas y programas con los permisos justos."], ["Pack de bienvenida", "Equipo, periféricos y una guía rápida."], ["Bajas ordenadas", "Accesos retirados el mismo día."], ["Datos y correo", "Se conservan y se pasan a quien corresponda."], ["Equipo devuelto", "Revisado, borrado y listo para otra persona."]],
         "para": [["Empresas con rotación", "Altas y bajas frecuentes."], ["Teletrabajo", "Equipos enviados a casa."], ["Temporadas", "Refuerzos de verano o campaña."], ["Seguridad", "Antiguos empleados sin acceso."]],
         "faq": [["¿Con cuánto tiempo hay que avisar?", "Con unos días basta para preparar el equipo y las cuentas."], ["¿Enviáis equipos a casa?", "Sí, configurados y listos."], ["¿Qué pasa con el correo de quien se va?", "Se conserva y se redirige según nos digáis."], ["¿Lo hacéis aunque no tengamos mantenimiento?", "Sí, como servicio puntual."]]},
      ]},
      {"g": "Redes y seguridad física", "s": [
        {"u": "/infraestructura-it/redes-y-wifi/", "n": "Redes y wifi", "d": "Cableado, switches y wifi profesional",
         "t": "Redes y wifi para empresas: cableado y switches | DonDigital",
         "md": "Redes para empresas: cableado estructurado, switches, routers, wifi profesional y redes separadas para invitados.",
         "h1": "Redes y wifi para empresas, <em>que llegue a todos lados.</em>",
         "lead": "Diseñamos e instalamos la red de tu oficina: cableado, switches, router y wifi profesional, con redes separadas para invitados.",
         "inc": [["Cableado estructurado", "Puntos de red ordenados y etiquetados."], ["Switches y armario", "El corazón de la red, bien montado."], ["Wifi profesional", "Cobertura en toda la oficina, sin cortes."], ["Red de invitados", "Clientes conectados sin acceso a vuestros equipos."], ["VPN y sedes", "Conexión segura entre oficinas y desde casa."], ["Cortafuegos", "Router y firewall configurados con seguridad."]],
         "para": [["Oficinas nuevas", "La red bien hecha desde el principio."], ["Wifi que no llega", "Zonas sin cobertura."], ["Hoteles y restaurantes", "Wifi para clientes."], ["Naves y almacenes", "Cobertura en espacios grandes."]],
         "faq": [["¿Hacéis el cableado?", "Sí, y la instalación del armario de red."], ["¿Por qué el wifi va lento?", "Suele ser el número o la posición de los puntos de acceso. Lo medimos y lo corregimos."], ["¿Es seguro dar wifi a clientes?", "Sí, con una red de invitados separada."], ["¿Conectáis varias oficinas?", "Sí, con VPN entre sedes."]]},
        {"u": "/infraestructura-it/videovigilancia/", "n": "Videovigilancia", "d": "Cámaras IP para tu negocio",
         "t": "Videovigilancia y cámaras IP para empresas | DonDigital",
         "md": "Videovigilancia para empresas: instalación de cámaras IP, grabador, acceso desde el móvil y cumplimiento del RGPD.",
         "h1": "Videovigilancia para empresas, <em>y desde el móvil.</em>",
         "lead": "Instalamos cámaras IP y grabador para tu negocio, con acceso desde el móvil y los carteles y avisos que exige la protección de datos.",
         "inc": [["Estudio de la instalación", "Qué zonas cubrir y con qué cámaras."], ["Cámaras IP", "Interior y exterior, con visión nocturna."], ["Grabador", "Grabación continua o por movimiento."], ["Acceso desde el móvil", "Ver las cámaras desde cualquier sitio."], ["Red separada", "Cámaras aisladas del resto de equipos."], ["Protección de datos", "Carteles, plazos de grabación y registro de actividades."]],
         "para": [["Comercios", "Caja, almacén y entrada."], ["Naves y talleres", "Exterior y accesos."], ["Oficinas", "Recepción y zonas comunes."], ["Hostelería", "Sala, cocina y terraza."]],
         "faq": [["¿Cuánto tiempo se guardan las grabaciones?", "Como norma general, un máximo de un mes según la protección de datos."], ["¿Puedo grabar a los trabajadores?", "Con límites y avisos. Te ayudamos a hacerlo de forma correcta."], ["¿Se ve desde el móvil?", "Sí, con una aplicación segura."], ["¿Necesito cartel?", "Sí, el cartel informativo es obligatorio."]]},
        {"u": "/infraestructura-it/videoconferencia/", "n": "Videoconferencia", "d": "Salas de reuniones que funcionan",
         "t": "Sistemas de videoconferencia para empresas | DonDigital",
         "md": "Videoconferencia para empresas: salas de reuniones con cámara, micrófonos y pantalla, listas para Teams, Meet o Zoom.",
         "h1": "Videoconferencia para empresas, <em>reuniones sin pelearse con la tecnología.</em>",
         "lead": "Equipamos salas de reuniones con cámara, micrófonos y pantalla para que las videollamadas empiecen a la primera.",
         "inc": [["Estudio de la sala", "Tamaño, acústica y número de personas."], ["Cámara y micrófonos", "Que se vea y se oiga bien a todos."], ["Pantalla", "Presentaciones y llamadas en grande."], ["Teams, Meet o Zoom", "Configurado con la plataforma que uséis."], ["Compartir pantalla", "Sin cables ni adaptadores."], ["Formación", "Cómo empezar una reunión en un minuto."]],
         "para": [["Salas de reuniones", "Pequeñas o grandes."], ["Empresas con sedes", "Reuniones entre oficinas."], ["Despachos", "Videollamadas con clientes."], ["Formación", "Aulas y sesiones en remoto."]],
         "faq": [["¿Qué plataforma recomendáis?", "La que ya uséis. Teams, Meet y Zoom funcionan bien con estos equipos."], ["¿Hace falta un ordenador en la sala?", "Depende del sistema; algunos funcionan sin él."], ["¿Instaláis la pantalla?", "Sí, con soporte y cableado."], ["¿Funciona con portátiles de invitados?", "Sí, para compartir pantalla."]]},
      ]},
      {"g": "Microsoft 365", "s": [
        {"u": "/infraestructura-it/microsoft-365-para-empresas/", "n": "Microsoft 365 para empresas", "d": "Migración, seguridad y gestión",
         "t": "Microsoft 365 para empresas: migración y gestión | DonDigital",
         "md": "Microsoft 365 para empresas: licencias, migración de correo y archivos, seguridad, copias y administración de Teams, OneDrive y SharePoint.",
         "h1": "Microsoft 365 para empresas, <em>bien configurado.</em>",
         "lead": "Licencias, migración, seguridad y administración de Microsoft 365: correo, Teams, OneDrive y SharePoint funcionando y protegidos.",
         "inc": [["Licencias", "El plan adecuado para cada usuario."], ["Migración", "Correo y archivos desde el proveedor actual."], ["Seguridad", "Doble factor, acceso condicional y protección del correo."], ["Teams y SharePoint", "Equipos, canales y archivos organizados."], ["Copias de Microsoft 365", "Copias propias del correo y OneDrive."], ["Administración", "Altas, bajas y soporte a usuarios."]],
         "para": [["Empresas que llegan de otro correo", "Migración sin perder mensajes."], ["Teletrabajo", "Archivos y reuniones desde cualquier sitio."], ["Empresas que ya lo tienen", "Sacarle partido y protegerlo."], ["Copilot", "Prepararlo con permisos bien puestos."]],
         "faq": [["¿Microsoft hace copia de mis datos?", "Mantiene el servicio, pero no sustituye a una copia propia. Recomendamos copiar también Microsoft 365."], ["¿Podéis migrar desde Gmail u otro correo?", "Sí, con todos los mensajes y carpetas."], ["¿Qué licencia necesito?", "Depende de si necesitáis las aplicaciones de escritorio, el correo o la seguridad avanzada."], ["¿Configuráis Copilot?", "Sí, revisando antes los permisos para no exponer información."]]},
      ]},
    ],
  },
  {
    "id": "bak", "area": "Backup y continuidad", "u": "/backup-y-continuidad/",
    "hub": {
      "t": "Backup y continuidad de negocio para empresas | DonDigital",
      "md": "Backup y continuidad para empresas: copias de seguridad en la nube e inmutables, recuperación ante desastres, plan de continuidad y recuperación de datos.",
      "h1": "Backup y continuidad, <em>para volver a trabajar rápido.</em>",
      "lead": "Copias que funcionan, pruebas de recuperación y un plan para seguir trabajando si falla un equipo, llega un ataque o hay un desastre.",
    },
    "grupos": [
      {"g": "Backup empresarial", "s": [
        {"u": "/backup-y-continuidad/copias-de-seguridad-para-empresas/", "n": "Copias de seguridad", "d": "En la nube e inmutables",
         "t": "Copias de seguridad para empresas: nube e inmutables | DonDigital",
         "md": "Copias de seguridad para empresas: equipos, servidores, NAS y Microsoft 365 copiados en la nube y de forma inmutable, con pruebas de restauración.",
         "h1": "Copias de seguridad para empresas, <em>que se pueden recuperar.</em>",
         "lead": "Copiamos equipos, servidores, NAS y Microsoft 365 fuera de la oficina, de forma inmutable, y probamos que se pueden recuperar.",
         "inc": [["Regla 3-2-1", "Tres copias, en dos soportes, una fuera de la oficina."], ["Copias en la nube", "Fuera de la oficina y cifradas."], ["Copias inmutables", "Que el ransomware no pueda borrarlas."], ["Servidores y NAS", "Sistemas completos, no solo archivos."], ["Microsoft 365", "Correo, OneDrive y SharePoint."], ["Pruebas de restauración", "Comprobamos que se pueden recuperar."]],
         "para": [["Cualquier empresa", "Todas tienen datos que no pueden perder."], ["Despachos y clínicas", "Datos de clientes y pacientes."], ["Empresas con servidor", "Sistemas completos."], ["Tiendas online", "Pedidos y clientes."]],
         "faq": [["¿Cada cuánto se hacen las copias?", "Lo habitual es a diario; los datos críticos pueden copiarse varias veces al día."], ["¿Dónde se guardan?", "En centros de datos en Europa, cifradas."], ["¿Cuánto tiempo se guardan?", "Lo definimos según vuestras necesidades y obligaciones legales."], ["¿Cómo sé que funcionan?", "Vigilamos cada copia y hacemos restauraciones de prueba."]]},
        {"u": "/backup-y-continuidad/recuperacion-ante-desastres/", "n": "Recuperación ante desastres", "d": "Volver a trabajar en horas",
         "t": "Recuperación ante desastres para empresas | DonDigital",
         "md": "Recuperación ante desastres: sistemas replicados y procedimientos para volver a trabajar en horas tras un incendio, un ataque o una avería grave.",
         "h1": "Recuperación ante desastres, <em>volver a trabajar en horas.</em>",
         "lead": "Si se quema la oficina, roban el servidor o llega un ataque, tus sistemas pueden arrancar desde una copia preparada para eso.",
         "inc": [["Análisis de impacto", "Qué sistemas son críticos y cuánto podéis esperar."], ["Réplica de sistemas", "Servidores listos para arrancar fuera de la oficina."], ["Procedimiento escrito", "Qué hacer, quién y en qué orden."], ["Pruebas periódicas", "Simulamos el desastre para comprobar que funciona."], ["Comunicación", "A quién avisar: equipo, clientes, proveedores."], ["Vuelta a la normalidad", "Recuperar el sistema original cuando sea posible."]],
         "para": [["Empresas que no pueden parar", "Cada hora parada cuesta dinero."], ["Industria y logística", "Producción y envíos."], ["Clínicas", "Agenda e historias clínicas."], ["Tiendas online", "Ventas 24 horas."]],
         "faq": [["¿En cuánto tiempo volvemos a trabajar?", "Depende de lo que se contrate. Lo definimos con vosotros al principio."], ["¿Es lo mismo que una copia?", "No. La copia guarda los datos; la recuperación ante desastres permite seguir trabajando."], ["¿Lo probáis?", "Sí, con pruebas periódicas planificadas."], ["¿Es solo para grandes empresas?", "No; hay soluciones adaptadas a pymes."]]},
        {"u": "/backup-y-continuidad/plan-de-continuidad-de-negocio/", "n": "Plan de continuidad de negocio", "d": "Qué hacer si algo para la empresa",
         "t": "Plan de continuidad de negocio para empresas | DonDigital",
         "md": "Plan de continuidad de negocio: riesgos, procesos críticos, alternativas y procedimientos para que la empresa siga funcionando ante un incidente.",
         "h1": "Plan de continuidad de negocio, <em>que la empresa no se pare.</em>",
         "lead": "Identificamos lo que no puede pararse en tu empresa y preparamos alternativas y procedimientos para seguir trabajando ante un incidente.",
         "inc": [["Procesos críticos", "Qué no puede pararse y cuánto tiempo aguanta."], ["Riesgos", "Averías, ataques, cortes, incendios, bajas."], ["Alternativas", "Cómo seguir trabajando mientras se recupera."], ["Procedimientos", "Pasos claros para cada caso."], ["Responsables", "Quién decide y quién actúa."], ["Pruebas y revisión", "Simulacros y actualización anual."]],
         "para": [["Empresas con clientes exigentes", "Que piden garantías de servicio."], ["Sectores regulados", "Banca, salud, Administración."], ["Proveedores críticos", "Empresas de las que dependen otras."], ["Seguros", "Aseguradoras que lo valoran."]],
         "faq": [["¿Qué diferencia hay con la recuperación ante desastres?", "La recuperación es la parte técnica; el plan de continuidad abarca toda la empresa."], ["¿Lo exige alguna norma?", "Lo piden normas como el ENS o la ISO 22301 y muchos clientes grandes."], ["¿Cuánto se tarda en hacerlo?", "Depende del tamaño de la empresa; en una pyme, pocas semanas."], ["¿Hay que revisarlo?", "Sí, al menos una vez al año o cuando cambia la empresa."]]},
      ]},
      {"g": "Recuperación de datos", "s": [
        {"u": "/backup-y-continuidad/recuperacion-de-datos/", "n": "Recuperación de datos", "d": "Discos, NAS y archivos borrados",
         "t": "Recuperación de datos para empresas | DonDigital",
         "md": "Recuperación de datos de discos dañados, NAS, servidores, archivos borrados y ataques de ransomware, con valoración previa.",
         "h1": "Recuperación de datos, <em>cuando no hay copia.</em>",
         "lead": "Discos que no arrancan, archivos borrados, NAS averiados o datos cifrados. Valoramos el caso y te decimos qué se puede recuperar.",
         "inc": [["Valoración previa", "Qué ha pasado y qué posibilidades hay."], ["Discos y SSD", "Averías lógicas y físicas, con laboratorio colaborador."], ["NAS y servidores", "RAID rotos y volúmenes dañados."], ["Archivos borrados", "Carpetas eliminadas por error."], ["Ransomware", "Análisis de lo que se puede salvar."], ["Copias para el futuro", "Que no vuelva a hacer falta."]],
         "para": [["Discos averiados", "Ruidos, golpes o que no arrancan."], ["Borrados por error", "Carpetas que ya no están."], ["NAS que no responde", "Datos de toda la oficina."], ["Ataques", "Archivos cifrados."]],
         "faq": [["¿Siempre se pueden recuperar los datos?", "No siempre. Por eso hacemos una valoración antes de empezar."], ["¿Qué hago si el disco hace ruido?", "Apágalo y no lo intentes encender más: cada intento puede empeorarlo."], ["¿Cuánto cuesta?", "Depende de la avería; te damos el precio tras la valoración."], ["¿Los datos son confidenciales?", "Sí, se tratan con confidencialidad y se devuelven solo a la empresa."]]},
      ]},
    ],
  },
]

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

def pagina_servicio(s, area, hermanos):
    rel = [{"t": h["n"], "h": h["u"]} for h in hermanos if h["u"] != s["u"]][:6]
    rel.insert(0, {"t": area["area"], "h": area["u"]})
    return {
        "u": s["u"], "tipo": "servicio",
        "seo": {"t": s["t"], "d": s["md"], "ogt": s["t"], "ogd": s["md"], "og": "", "ld": ld(s["u"], s["n"], s["md"], s["faq"])},
        "hero": {"h1": s["h1"], "lead": s["lead"], "botones": [{"t": "Te llamamos", "h": "#te-llamamos"}, {"t": "Qué incluye", "h": "#incluye"}], "img": "", "alt": "", "chips": []},
        "secciones": [
            {"fondo": "gris", "h2": "Qué incluye <em>el servicio.</em>", "intro": [],
             "bloques": [{"tipo": "checks", "items": [{"t": t, "d": d, "ia": False} for t, d in s["inc"]]}], "cta": "Pedir presupuesto", "id": "incluye"},
            {"fondo": "", "h2": "Para quién <em>es este servicio.</em>", "intro": [],
             "bloques": [{"tipo": "tipos", "items": [{"t": t, "d": d} for t, d in s["para"]]}], "cta": "Te llamamos"},
            {"fondo": "azul", "h2": "Cómo trabajamos, <em>en cuatro pasos.</em>", "intro": [],
             "bloques": [{"tipo": "pasos", "items": PASOS[area["id"]]}, {"tipo": "nota", "html": "Trabajamos en remoto y vamos a la empresa cuando hace falta."}], "cta": "Empezar ahora"},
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
        secs.append({"fondo": "gris" if i % 2 == 0 else "", "h2": g["g"] + ".", "intro": [],
                     "bloques": [{"tipo": "servicios", "items": [{"t": s["n"], "d": s.get("lead") or s["d"], "href": s["u"]} for s in g["s"]]}],
                     "cta": "Te llamamos", **({"id": "servicios"} if i == 0 else {})})
    secs += [
        {"fondo": "azul", "h2": "Cómo trabajamos, <em>en cuatro pasos.</em>", "intro": [], "bloques": [{"tipo": "pasos", "items": PASOS[area["id"]]}], "cta": "Empezar ahora"},
        {"fondo": "", "h2": "Por qué <em>DonDigital.</em>", "intro": [], "bloques": [{"tipo": "porque", "items": PORQUE}], "cta": "Te llamamos"},
        {"fondo": "gris", "h2": "Lo que dicen <em>nuestros clientes.</em>", "intro": [], "bloques": [{"tipo": "opiniones"}], "cta": "Te llamamos"},
    ]
    return {
        "u": area["u"], "tipo": "servicio",
        "seo": {"t": h["t"], "d": h["md"], "ogt": h["t"], "ogd": h["md"], "og": "", "ld": ld(area["u"], area["area"], h["md"], None)},
        "hero": {"h1": h["h1"], "lead": h["lead"], "botones": [{"t": "Te llamamos", "h": "#te-llamamos"}, {"t": "Ver servicios", "h": "#servicios"}], "img": "", "alt": "", "chips": []},
        "secciones": secs,
        "contacto": {"h2": "Cuéntanos qué necesitas <em>y te llamamos.</em>", "p": "Como parte de nuestro procedimiento, el primer paso es una videollamada de 15 minutos para conocer tu empresa."},
    }

creadas = []
for area in AREAS:
    todos = [s for g in area["grupos"] for s in g["s"]]
    if not area.get("existe"):
        json.dump(pagina_area(area), open(os.path.join(PAG, ruta_a_archivo(area["u"])), 'w'), ensure_ascii=False, indent=1)
        creadas.append(area["u"])
    for g in area["grupos"]:
        for s in g["s"]:
            if s.get("existe"):
                continue
            json.dump(pagina_servicio(s, area, g["s"] if len(g["s"]) > 1 else todos), open(os.path.join(PAG, ruta_a_archivo(s["u"])), 'w'), ensure_ascii=False, indent=1)
            creadas.append(s["u"])

menu = [{"area": a["area"], "u": a["u"], "grupos": [{"g": g["g"], "s": [{"n": s["n"], "d": s["d"], "u": s["u"]} for s in g["s"]]} for g in a["grupos"]]} for a in AREAS + [WEB]]
json.dump(menu, open(os.path.join(RAIZ, 'src', 'data', 'menu-servicios.json'), 'w'), ensure_ascii=False, indent=1)
print(len(creadas), 'páginas:'); print('\n'.join(creadas))
