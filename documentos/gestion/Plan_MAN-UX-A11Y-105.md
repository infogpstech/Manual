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


## Cierre — 2026-12-05
- Resumen axe corregido: 28 escaneos, 0 violaciones, 0 críticas/serias; conteo correcto y listado agregado de incomplete.
- Reglas incomplete: color-contrast en M10/M12/M2/M8/editorial-mockup (36 nodos, 390/1366); frame-tested en M7 (8 nodos, 390/1366).
- Se conserva REVIEW y el detalle por nodo en JSON. Primer SyntaxError corregido y rerun axe SUCCESS.
- Sin cambios productivos. Revisión manual de lector de pantalla/iframe M7 y prototipo editorial pendiente.
