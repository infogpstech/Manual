# Plan MAN-UX-HTML-095 — corregir p sin apertura en M3

Fecha: 2026-12-04  
Rama: `redesign/manual-ux-2026-11-30`

## Fase 1 — Auditoría y respaldo
- Auditar `modulos/modulo3.html` y guardar blob exacto previo.
- Confirmar que el hallazgo es una apertura `<p>` ausente antes del bloque existente.
- Estado: completada.

## Fase 2 — Corrección
- Insertar únicamente `<p>` antes de «III. Identificación del Voltaje de operación».
- Mantener texto, orden, imágenes y cierre existente.
- Comparar archivo contra respaldo y revisar diff.

## Fase 3 — Validación
- Ejecutar Nu HTML Checker y confirmar desaparición del error M3.
- Repetir navegación, responsive y axe-core.
- Revisar informes y Code Review.

## Fase 4 — Cierre
Actualizar tarea, auditoría, checkpoint y changelog en el commit de cierre.
