# Registro de tareas activas — continuación 64

## MAN-CORR-C04 — orden y jerarquía de tablas/figuras M2

- **Fecha:** 2026-12-07.
- **Fase:** 3 — M2: modelos, pinout, periféricos e imágenes.
- **Prioridad:** media.
- **Estado:** EN IMPLEMENTACIÓN — fuente y artefactos de QA cotejados.
- **Hallazgos:** QA-VIS-059 y QA-VIS-068.
- **Archivos previstos:** modulos/modulo2.html, assets/css/style.css.

### Fuentes y evidencia
- DOCX Parte I páginas 9–13; página10 contiene la secuencia de modelos y la jerarquía interna.
- Artifact textual fuente 16111492718.
- Artifact visual QA 16112901093, con capturas 390/768/1366 y evidencia de dimensiones.
- La fuente coloca los modelos en orden GV55/GV100 → GV300 → GMT100 → CalAmp.
- La web actual coloca CalAmp dentro de la imagen compuesta antes de GMT100.

### Cambios
1. Restituir la secuencia de modelos descontinuados: GV55/GV100 → GV300 → GMT100 → CalAmp. Reutilizar el PNG original y recortarlo mediante CSS en dos segmentos, sin editar ni recrear el recurso.
2. Mover la galería de modelos descontinuados entre su definición y el protocolo de reemplazo.
3. Restaurar la jerarquía interna: 1. Clasificación y capacidades; 1.1 Unidades descontinuadas; 1.2 Protocolo; 2. Unidades actualmente en uso; 2.1 Funcionalidades.
4. Mover las figuras de unidades actuales inmediatamente después de «Unidades actualmente en uso».
5. Mantener el acordeón web 2.1 Introducción Técnica / 2.2 Arquitectura de Hardware como adaptación de navegación.
6. Mantener listas de pines y diagramas: se verifican 16 pines GV300, 6 conductores GV58LAU y 4 conductores GV75W; no hay pérdida de datos que justifique duplicar en tablas.

### Criterios de aceptación
- Orden visual coincide con fuente.
- Figuras completas, sin recorte accidental ni deformación; el recorte CSS usa el PNG original y las proporciones medidas.
- Jerarquía interna sigue la secuencia fuente sin alterar la navegación externa del sitio.
- Listas y diagramas de pinout permanecen completos y legibles.
- Sin overflow de página a 390/768/1366; secuencias horizontales conservan scroll interno.
- Respaldo exacto, diff, Code Review y previsualización registrados.

### Siguiente tarea
MAN-CORR-C05 — botón de pánico y figuras de periféricos M2.
