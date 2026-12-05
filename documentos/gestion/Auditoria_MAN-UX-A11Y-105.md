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


## Primer intento de QA — 2026-12-05
- Commit `7c2e0a3b4199a12aa09b4d2bfec9d590aae1aa48`; run `47541663899`; job `145741062546`.
- El job instaló Playwright/axe y Chromium, inició servidor HTTP, pero falló al cargar el script con `SyntaxError: Invalid or unexpected token` en la zona final del resumen.
- Causa: se insertó el texto literal `\\n` entre dos sentencias `console.log`, fuera de una cadena JavaScript.
- axe no ejecutó los escaneos; no se interpreta el resultado como fallo de accesibilidad ni como PASS. Sin cambios productivos.
- Corrección: separar las sentencias con salto de línea real, ejecutar `node --check` y repetir la suite.


## Corrección y QA final — 2026-12-05
- Se corrigió la sintaxis de la primera implementación (run 47541663899); el primer job no llegó a ejecutar axe. En el segundo commit el script pasa y se ejecuta correctamente.
- Run `47541808858`, job `145741521149`: SUCCESS. Log final: `AXE REVIEW: 28 escaneos, 0 violaciones, 0 críticas/serias.`
- Resumen agregado: `color-contrast` en M10/M12/M2/M8/editorial-mockup, viewports 390/1366, 36 nodos; `frame-tested` en M7, viewports 390/1366, 8 nodos.
- El conteo de escaneos usa `report.scans.length`; los detalles completos por nodo permanecen en report.json y la sección Markdown agrega ID/páginas/anchos/nodos.
- Navegación/teclado del mismo workflow: SUCCESS. Responsive aún en ejecución al momento del registro.
- No se cambia axe, tags, umbrales, páginas, viewports ni criterios FAIL. Sin cambios productivos.
- **Estado:** COMPLETADA para observabilidad del reporte y ejecución axe automatizada. El estado REVIEW se mantiene correctamente.
