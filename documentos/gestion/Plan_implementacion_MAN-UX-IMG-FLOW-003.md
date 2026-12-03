# Plan de revisión semántica — MAN-UX-IMG-FLOW-003

Repositorio: infogpstech/Manual  
Rama: `redesign/manual-ux-2026-11-30`  
Inicio: 2026-12-03

## Objetivo
Verificar que cada imagen conserve relación semántica con su encabezado, párrafo, paso, advertencia o secuencia, tanto en escritorio como en móvil, sin alterar el contenido ni el orden de lectura.

## Implementación existente
- `assets/js/image-layout.js` procesa figuras hijas de `.text-block`.
- Agrupa figuras consecutivas en `.image-sequence`.
- Solo permite floats para imágenes verticales/cuadradas entre dos párrafos hermanos y sin pie adyacente.
- Las imágenes horizontales, desconocidas o sin contexto se mantienen en bloque.
- Las figuras directas del panel no se procesan con floats.

## Evidencia inicial
- Chromium run 47111390734, artefacto 15722008638.
- 120 registros de contexto de imagen en páginas productivas M1–M10 a 390 px.
- No se detectaron gaps negativos ni solapamientos generales en capturas móviles/escritorio.
- La suite visual global pasó 67/67; el reporte expone heading, texto anterior/siguiente, dimensiones y contexto por imagen.

## Trabajo pendiente
1. Revisar cada registro imagen→texto/heading y cotejar el asset con el contexto.
2. Revisar excepciones de figuras directas de panel, secuencias, captions, advertencias, formularios y diagramas anchos.
3. Contrastar móvil/escritorio para casos donde cambia el flujo.
4. Registrar discrepancias con archivo, sección, imagen y evidencia de captura.
5. Modificar JS/CSS solo ante un defecto confirmado; respaldo exacto y prueba Chromium específica antes de integrar.

## Aceptación
Relación semántica coherente para todas las figuras; secuencias y captions preservados; sin floats que crucen headings/listas/avisos; orden DOM accesible; cero solapamientos/overflow; QA responsive reproducible.


## Cierre — 2026-12-03
- Se revisaron los 120 contextos de imagen de producción M1–M10 y las capturas a 390/1366 px.
- M2/M3/M4/M5/M7 conservan correspondencia imagen→texto; las secuencias y los iconos inline están en sus contextos; las figuras horizontales y sin contexto se mantienen en bloque.
- Cero gaps negativos y cero solapamientos observados; no se aplicaron floats fuera de los criterios. Sin cambios JS/CSS.
- Estado: COMPLETADA.
