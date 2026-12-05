# Auditoría — MAN-UX-A11Y-105, resumen accionable de axe incomplete

- Fecha: 2026-12-05.
- Rama: `redesign/manual-ux-2026-11-30`.
- HEAD auditado: `86f93f3b8e715888bb4e6aaf673a955a1fe99a2f`.
- Archivo: `scripts/qa/accessibility-manual.cjs`.
- Blob de respaldo: `64752b7eb453a7d236cddd6e73cd1530e1df124d`.

## Hallazgo
El script conserva los detalles de reglas incomplete en cada escaneo, dentro de `incompleteRules`, pero al final ejecuta:
`console.log('AXE '+report.status+': '+report.scans+' escaneos, ...')`.
`report.scans` es un array de objetos; al concatenarlo produce `[object Object]` en lugar del conteo real. En Markdown se incluye una columna de cantidad incomplete por scan, pero no una relación agregada de reglas y ubicaciones.

## Alcance autorizado
- Cambiar el resumen a `report.scans.length`.
- Agregar agregación por ID de regla incomplete, páginas, anchos y total de nodos afectados.
- Imprimir la agregación en stdout para que sea visible en logs de Actions.
- Añadir sección Markdown con la misma información.
- Mantener íntegro `report.json` y todos los detalles por nodo.

## Restricciones
No cambiar tags axe, páginas, viewports, criterios de contraste, criterios FAIL, umbrales ni contenido productivo. No descargar artefactos de decenas de MB para leer el reporte cuando el log puede resumirlo.

## Aceptación
1. Log informa número real de escaneos.
2. Log/Markdown muestran reglas incomplete y su alcance por página/viewport/nodos.
3. Estado REVIEW se conserva cuando hay incomplete.
4. Cero cambios productivos; Code Review y QA favorables.

## Estado
Auditoría completada; implementación pendiente.
