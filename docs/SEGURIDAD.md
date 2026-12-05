# Seguridad y cumplimiento

Una web no se certifica en ISO 27001 por sí sola; lo que hacemos es aplicar los controles que le afectan y dejarlos documentados (criterio ISO 9001).

## Controles aplicados

| Control | Cómo se cumple |
|---|---|
| Superficie de ataque mínima | Web estática: sin CMS, sin base de datos, sin plugins. |
| Cifrado en tránsito | HTTPS obligatorio y HSTS (`public/.htaccess`). |
| Contenido de terceros | CSP sin JS en línea; solo Cookiebot, Google (GTM/GA4/Ads) y Meta. |
| Clickjacking y sniffing | `X-Frame-Options`, `frame-ancestors`, `X-Content-Type-Options`. |
| Privacidad | Consent Mode v2 en *denied* hasta que el usuario acepta en Cookiebot. Nuestro código no guarda cookies ni `localStorage`. |
| Secretos | Ninguna clave en el repositorio. La clave de MADOS vive fuera de `public_html` en el hosting. |
| Archivos sensibles | `.htaccess` bloquea `.env`, `.md`, `.sql`, `.bak`, `.log` y ocultos. |
| Control de cambios | Git + `docs/CAMBIOS.md`; vista previa antes de producción. |
| Copias | El repositorio es la copia del código; LucusHost hace copias diarias del alojamiento. |

## Formularios (pendiente)

Los formularios enviarán a un PHP propio en el hosting (fuera de este repositorio público) que valida, limita envíos, filtra spam y crea el lead en MADOS (estado «Nuevo», origen «Web»). La web no almacena los datos. La atribución (UTM/referer) viaja en campos ocultos del propio formulario.
