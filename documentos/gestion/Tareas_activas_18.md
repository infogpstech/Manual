# Tareas activas — continuación 18

Repositorio: `infogpstech/Manual`
Rama de trabajo: `redesign/manual-ux-2026-11-30`
Rama base protegida: `main` (NO MODIFICAR).

## MAN-UX114/117-AXE-TABLE-CONTRAST — comprobar contraste de tablas desplazables
- Estado: instrumentación Chromium implementada; QA pendiente.
- Base: c5bbe3c249fbb89e236b47e563dda6999b447049.
- Hallazgo: axe-core devuelve incomplete en M8 y M10 a 390 px porque no puede determinar el fondo de las celdas parcialmente recortadas por regiones de scroll horizontal.
- M7 tiene cuatro iframes externos con title; el contenido cross-origin no se puede auditar desde el manual. Se mantiene como limitación documentada, no como violación confirmada.
- Respaldo script: `2853c9301e61a2d54ee374abe03a2128c0385bba`.
- Implementación: medir en Chromium el contraste de texto/fondo efectivo de cada celda de tabla; 18 celdas M8 y 10 M10 a 390/1366; umbral 4.5:1. No se modifica HTML/CSS productivo ni se elimina scroll.
- Conservar los resultados axe incomplete y añadir evidencia de contraste computado; fallar si alguna celda está por debajo de 4.5:1.
- Beta posterior al despliegue no bloquea.


### Ajuste del parser de contraste
- Se detectó y corrigió doble escape en el regex RGB/RGBA antes de aceptar resultados; el primer run sobre el commit anterior no se usa como validación final.
- Repetir QA Chromium completo y revisar los valores de contraste medidos.

 
### Corrección sintáctica del reporte
- El primer intento de QA falló por un literal de comillas extra en el arreglo Markdown del reporte antes de iniciar el escaneo.
- Corregido en este commit; volver a ejecutar y no tomar los runs anteriores como resultado de aceptación.


### Cierre MAN-UX114/117-AXE-TABLE-CONTRAST — 2026-12-03
- Estado: COMPLETADA.
- Commit final: 6640f32c2a00f31432b1b41bead9c70f3aea2a94.
- QA run 47109886548 SUCCESS: axe-core, responsive 67/67, navegación/teclado 105/105; Pages run 47109885247 SUCCESS.
- Contraste computado en Chromium: M8 18/18 celdas y M10 10/10 celdas, ambos a 390/1366 px. Rango 13.57:1–14.82:1; mínimo requerido 4.5:1.
- No se modificó contenido ni estilo de tablas. Se conserva scroll interno accesible.
- Axe mantiene incomplete M8/M10 móvil por celdas recortadas; la comprobación explícita confirma ratios suficientes. M7 mantiene incomplete de cuatro iframes cross-origin con title.
