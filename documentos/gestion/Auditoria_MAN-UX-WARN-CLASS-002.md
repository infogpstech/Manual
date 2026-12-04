# Auditoría — MAN-UX-WARN-CLASS-002, iconos de cuadros de advertencia M1–M10

Fecha: 2026-12-04  
Rama: `redesign/manual-ux-2026-11-30`

## Criterio

- `warning_icon.png`: nota importante/observación relevante.
- `warning_icon1.png`: precaución, advertencia o peligro cuando ignorarlo puede causar falla, daño, riesgo o consecuencia operativa.
- La clasificación se determina por el efecto de ignorar el mensaje, no únicamente por el título.

## Inventario verificado

Se extrajeron los 21 bloques `.warning-box` de M1–M10 y se revisó su texto e icono:

- 17 cuadros son advertencias/precauciones de riesgo.
- 4 cuadros son notas importantes de observación.
- 19 cuadros ya tenían icono correcto.
- Dos cuadros de M4 carecen de icono: «Precaución con la batería y los sistemas de seguridad» (M4 línea 105) y «Advertencia técnica» (M4 línea 124). Ambos describen consecuencias de seguridad/daño y deben usar `warning_icon1.png`.
- M1: 1 nota; M2: 3 advertencias; M3: 1 advertencia y 2 notas; M4: 4 advertencias; M5: 4 advertencias y 1 nota; M6: 1 advertencia; M7: 1 advertencia; M8: 2 advertencias; M9: 1 advertencia; M10: 0.

## Alcance

Añadir únicamente el icono `warning_icon1.png` a los dos cuadros sin icono de M4. No cambiar títulos, texto, procedimientos, CSS, estructura ni otros módulos.

## Respaldo y aceptación

- M4 antes del cambio: blob `51a23c246381778f6809b887f563bc4ca528f403`.
- Respaldo exacto: `documentos/gestion/respaldo/2026-12-04_MAN-UX-WARN-CLASS-002/modulos__modulo4.html`.
- Después del cambio: 21/21 cuadros con icono; 17 warning_icon1 y 4 warning_icon.
- Diff de producción limitado a dos inserciones de img; comparación inversa, Code Review, responsive, navegación, axe y Pages.


## Implementación (2026-12-04)
- Se añadió `warning_icon1.png` a los dos cuadros de riesgo M4 que carecían de icono: batería/sistemas de seguridad y advertencia técnica de CDI/ECU/bobina.
- No se modificó texto, título, estructura interna, CSS ni otros módulos.
- Resultado estático esperado: 21/21 cuadros con icono; 17 warning_icon1 y 4 warning_icon.
- Comparación, Code Review y QA pendientes.
