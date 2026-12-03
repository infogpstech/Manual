# Plan de implementación — MAN-IMG-HORIZONTAL-GROUPS-002
Fecha: 2026-12-03
Rama: redesign/manual-ux-2026-11-30
Base protegida: main (NO MODIFICAR).

## Fase 1 — auditoría
Completada. Ver Auditoria_MAN-IMG-HORIZONTAL-GROUPS-002.md. Los seis recursos están en tres parejas directas dentro de M7; el clasificador solo procesa .text-block y el CSS móvil apila los grupos.

## Fase 2 — clasificador
- Respaldar assets/js/image-layout.js.
- Ampliar padres a .text-block, .panel; mantener condición de hijos contiguos.
- Crear wrapper horizontal accesible con role=region, aria-label, tabindex=0 y aviso móvil.
- No agrupar elementos separados por texto ni figuras de pasos.

## Fase 3 — responsive
- Respaldar assets/css/style.css.
- Fila única en escritorio y móvil; overflow horizontal solo dentro del wrapper.
- Mantener dimensiones y proporción, sin reducción automática en móvil.
- Aviso móvil oculto en escritorio; foco visible y desplazamiento táctil/teclado.

## Fase 4 — QA
- Respaldar y actualizar scripts/qa/visual-manual.cjs.
- Recorrer M1–M10 en 390 y 1366 px; verificar todos los .image-sequence, alineación, carga, scroll interno, accesibilidad y cero overflow.
- Verificar parejas M7 esperadas y que ninguna imagen se pierda o duplique.
- Code Review, workflow completo, axe, navegación y Pages. Inspeccionar capturas.
- Cerrar solo con todos los pasos PASS; registrar y pasar a M11 ST-907.

## Estado
Plan creado; implementación pendiente.


## Corrección de instrumentación — 2026-12-03
El cálculo de `.image-sequence` ya existía en la medición productiva, pero su resultado no se exportaba dentro de `metrics`. Se añade `imageSequences` al objeto retornado para que las aserciones responsive puedan ejecutarse. No se cambia código visual ni se rebajan controles. Repetir QA integral y revisar capturas.


## Fase adicional — accesibilidad de regiones — 2026-12-03
La revisión axe detectó nombres repetidos en landmarks de grupos. Se actualiza el organizador para usar `aria-label` contextual único por página y se añade una aserción de unicidad en QA. No cambia la presentación visual ni la agrupación. Ejecutar de nuevo axe, responsive y navegación antes de cierre.
