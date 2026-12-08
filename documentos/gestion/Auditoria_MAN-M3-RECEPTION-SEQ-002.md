# Auditoría — MAN-M3-RECEPTION-SEQ-002 / secuencia de recepción

## Fuentes
- `documentos/fuentes/manual/manual.html`, páginas 23–28, representación del PDF fuente.
- `modulos/modulo3.html` en HEAD previo `17ae8f71a3965ea0e9e55b8ea9e2a1df5472de53`.
- Recursos ya existentes: `m3_identificacion_vehiculo.webp`, `m3_aseguramiento_area_trabajo.webp`, `m3_protocolo_inspeccion_visual_interior.webp`.

## Hallazgos confirmados

1. La fuente ordena la recepción así: aproximación/saludo y solicitud de llaves/documentos (p.23); confirmación de identidad del vehículo (p.24); aseguramiento del área (p.25); inspección visual interior (p.26); procedimiento de encendido (p.27); verificación de testigos y funciones eléctricas (p.28).
2. El HTML actual inicia con área/disponibilidad y luego presenta aproximación/saludo, invirtiendo los dos primeros bloques de recepción.
3. No existe un encabezado ni bloque explícito de confirmación de identidad en el HTML, aunque el recurso gráfico de seis campos ya existe. El registro maestro exige comparar marca, modelo, color, año, placa y VIN contra el vehículo físico y detener/reportar discrepancias antes de intervenir.
4. La infografía de inspección visual interior estaba ubicada después de comunicación de resultados, inmediatamente antes del inicio de instalación; corresponde a la página fuente 26 y debe preceder al procedimiento de encendido.
5. El contenido de encendido no conserva de forma explícita y ordenada todas las comprobaciones fuente de freno de estacionamiento, P/neutral, pedal de freno/embrague, posición de ignición, arranque y registro de testigos. La fuente textual y el diagrama Smart Key discrepan sobre el número de pulsaciones; el registro maestro exige remisión al fabricante, sin fijar un número universal.
6. El HTML tiene apartados numerados 3.1.7–3.1.10, pero faltan secciones explícitas para identidad, inspección visual interior y procedimiento de encendido; el índice no refleja de forma clara toda la secuencia.
7. La infografía de recepción presenta cuatro acciones visuales, mientras la página 23 enumera dos pasos numerados. Debe conservarse como apoyo gráfico, sin convertir sus cuatro elementos en una numeración fuente nueva.
8. El formato de OT en blanco está integrado. La muestra de OT completada permanece pendiente de fuente anonimizada/autorización; no se debe publicar un formulario con datos personales ni inventar datos de ejemplo.

## Diseño

- Reordenar los bloques según la fuente y separar aproximación, identidad, aseguramiento del área e inspección visual.
- Incorporar el recurso existente de identidad junto a los seis campos y el criterio de discrepancia.
- Mover la infografía de inspección visual al contexto de página 26.
- Dar encabezados estables a los bloques de inspección y encendido/verificación para que el TOC muestre la secuencia.
- Añadir las precondiciones de encendido y remitir el funcionamiento Smart Key al manual OEM de la variante exacta, sin número universal de pulsaciones.
- Conservar el contenido eléctrico/batería y los criterios de seguridad existentes; no introducir pruebas energizadas en SRS/CAN/LIN.
- Actualizar la prueba de sub-TOC M3 para la nueva cantidad y orden de encabezados.

## Criterios de aceptación

1. Secuencia visible: aproximación → identidad → asegurar área → inspección visual interior → encendido/testigos/funciones → inspección complementaria interior → exterior → comunicación → inicio de instalación.
2. Los seis campos de identidad y la detención ante discrepancias están explícitos.
3. Las tres infografías se ubican en su contexto y aparecen una sola vez.
4. Smart Key remite al OEM y no prescribe un número fijo de pulsaciones.
5. El sub-TOC M3 incluye todos los encabezados nuevos en orden y los destinos abren los paneles antecesores.
6. QA Chromium sin errores, imágenes rotas, alt ausentes ni overflow.


## Actualización de estado — 2026-12-08 / HEAD 66e819c8e68b8b9f6cb3708359120e4475781fae

- La secuencia web actual ya presenta aproximación → identidad → aseguramiento del área → protocolo de inspección visual → encendido. Los hallazgos históricos 2–6 de esta auditoría están parcialmente resueltos en el HTML actual; no se deben repetir como omisiones vigentes.
- Se confirma una nueva diferencia de orden: el bloque de identificación de voltaje/baterías/relé aparece antes de la verificación de testigos y antes de la inspección interior/exterior, mientras que la fuente lo presenta después del inicio del procedimiento de instalación (págs. 32–35).
- Las figuras de encendido de la página 27 siguen ausentes de las referencias del HTML productivo, aunque los recursos están disponibles en `assets/images/`.
- La auditoría visual consolidada y el estado de los hallazgos actuales se mantienen en `Auditoria_MAN-M3-VISUAL-001.md`.


## Implementación posterior — 2026-12-08

Los hallazgos vigentes de la secuencia se implementaron en MAN-M3-VISUAL-001: se incorporaron las figuras de encendido de p.27 y se trasladó el bloque de preinstalación al final de la secuencia de recepción/inicio de instalación. El mapa y la numeración se registran en la auditoría visual consolidada. La validación Chromium queda pendiente.


## QA visual de implementación — 2026-12-08

- Run 48122172036 confirmó carga de las siete figuras y orden de secciones; la inspección detectó dos defectos responsive (badge INICIO y tarjetas de encendido) corregidos en el refinamiento posterior.
- La nueva prueba incluye aserciones de estos dos aspectos; re-test pendiente.
