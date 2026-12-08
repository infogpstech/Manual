# Registro de tareas activas — continuación 64

## MAN-CORR-C04 — orden y jerarquía de tablas/figuras M2

- **Fecha:** 2026-12-07.
- **Fase:** 3 — M2: modelos, pinout, periféricos e imágenes.
- **Prioridad:** media.
- **Estado:** IMPLEMENTACIÓN Y MOCKUP COMPLETADOS; render integrado completo pendiente por red.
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

### Resultado de implementación y pruebas
- Respaldos exactos: modulos/modulo2.html SHA 3b71d9041546ed7d85c2664e208cc38663b279ef; assets/css/style.css SHA 62086804b56d06207cfa23ec0b6f147c87cbadf1.
- Archivos actualizados: modulos/modulo2.html SHA 47ddd687d21b4f5e2eda7b2bf0591b1ead2c7cde; assets/css/style.css SHA ce0b1a0907c97e1e2f23bf07b418b1b39c1077d5.
- El panel 2.2 ahora presenta clasificación/capacidades antes de unidades descontinuadas; galería obsoleta antes del protocolo; unidades actuales y sus figuras después del encabezado; 2.1 Funcionalidades debajo.
- Orden de imágenes: GV55/GV100 + GV300 (primer recorte), GMT100, CalAmp (recorte final). El PNG original se mantiene intacto (SHA 3c632e060a301d3b7bb933e4d1491b59aa8a0cce); dos contenedores CSS muestran los primeros 2/3 y el último 1/3.
- Pinouts conservados: 16 pines GV300 (9 y 10 agrupados), seis conductores GV58LAU y cuatro GV75W; listas y diagramas se mantienen por legibilidad móvil.
- Mockup Playwright/Chromium a 390/768/1366: pageWidth=viewport en todos. Galería obsoleta: items 480/364/240 px; scrollWidth 1108/1116, viewport interno 340/678/1010. Galería actual: 720/364 px; scrollWidth 1096/1100. Scroll interno sin overflow de página. Capturas revisadas.
- Code Review: PASS; sin cambios en pinouts ni JS; secuencia/hierarquía comprobadas.

### Criterios de aceptación
- Orden visual coincide con fuente.
- Figuras completas, sin recorte accidental ni deformación; el recorte CSS usa el PNG original y las proporciones medidas.
- Jerarquía interna sigue la secuencia fuente sin alterar la navegación externa del sitio.
- Listas y diagramas de pinout permanecen completos y legibles.
- Sin overflow de página a 390/768/1366; secuencias horizontales conservan scroll interno.
- Respaldo exacto, diff, Code Review y previsualización registrados.

### Siguiente tarea
MAN-CORR-C05 — botón de pánico y figuras de periféricos M2.
