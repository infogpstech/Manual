# Auditoría — MAN-NAV-QA-001

## Alcance
Corregir la prueba de navegación M3 que se detiene al esperar el enlace de ampliación del formulario. No cambiar el contenido ni el comportamiento productivo del módulo.

## Estado inicial
- Rama: `redesign/manual-ux-2026-11-30`.
- HEAD: `f0b5576df79c501108b87de2aee16ba8d141d432`.
- Script: `scripts/qa/navigation-manual.cjs`, blob `9930f89e44ee33858ed3e18c26a2c9c09e0d8569`.
- HTML M3: `modulos/modulo3.html`, blob `7bc6cb89d16ebc6ed863a6eb09df991509408684`.

## Evidencia
- Run: `48100545365`, job de navegación `147598373012`, artefacto `16183554900`.
- El job falla en la línea 120 con timeout esperando que `a.image-zoom-link` sea visible.
- El test solo pulsa `button.accordion.first()`, que abre el acordeón padre de recepción.
- En el HTML, el enlace de ampliación está dentro del acordeón hijo `button.accordion[aria-controls="m3-formularios-recepcion"]`, que permanece cerrado hasta pulsarlo.
- El HTML contiene el enlace `a.image-zoom-link` con el recurso original `m3_formato_orden_trabajo_recepcion.webp`; el problema es que el test no abre el acordeón correcto.

## Corrección
1. Mantener la apertura del acordeón padre.
2. Localizar el acordeón hijo por su atributo `aria-controls="m3-formularios-recepcion"`.
3. Esperar su visibilidad, desplazarlo a vista y pulsarlo.
4. Conservar las comprobaciones del enlace, atributos seguros, apertura del original y errores JS.

## Criterios de aceptación
- El test abre padre e hijo en orden.
- El enlace de ampliación aparece y es visible.
- El enlace apunta al WebP original, abre en nueva pestaña con `noopener noreferrer` y dimensiones esperadas.
- Las pruebas anteriores de navegación/retorno del índice se conservan.

## Exclusiones
No modificar `modulos/modulo3.html`, CSS, imágenes ni el índice lateral.
