# Plan — MAN-UX-A11Y-105

**Rama:** `redesign/manual-ux-2026-11-30`  
**Base protegida:** `main` (NO MODIFICAR).

1. Respaldar `scripts/qa/accessibility-manual.cjs` mediante su blob actual.
2. Corregir el conteo de escaneos usando `report.scans.length`.
3. Agregar un resumen agregado por ID de regla incomplete, páginas, anchos y nodos; no omitir ni resumir fuera del reporte los detalles completos.
4. Añadir sección Markdown de reglas incomplete.
5. Comparar el script con el backup; diff limitado a la presentación del resumen.
6. Ejecutar QA de accesibilidad; revisar logs compactos y confirmar que REVIEW/incomplete se mantiene.
7. Actualizar UX013, tarea, auditoría, changelog y checkpoint.


## Corrección tras primer QA
- Reemplazar la secuencia literal `\\n` entre sentencias por un salto de línea real de JavaScript.
- Ejecutar `node --check scripts/qa/accessibility-manual.cjs` antes de push.
- Repetir el workflow y verificar resumen AXE, resumen INCOMPLETE y estado REVIEW.
