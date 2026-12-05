# Auditoría — MAN-UX-012, matriz responsive M1–M12

- Fecha: 2026-12-05.
- Rama: `redesign/manual-ux-2026-11-30`.
- HEAD auditado: `4ff2913d889250c56802da7136e863bfcb94c708`.
- Archivo de QA: `scripts/qa/visual-manual.cjs`.
- Backup exacto: `4d688ddb549ef42890f671980ce3af92d99b79e7`.

## Hallazgo
El plan de MAN-UX-012 exige ocho anchos productivos: `320, 360, 390, 430, 768, 850, 1024, 1440` px. El harness actual usa siete: `320, 375, 390, 768, 851, 1280, 1366`. El baseline 136/136 PASS no demuestra los anchos exactos solicitados.

## Cambio autorizado
- Sustituir únicamente `PRODUCTION_WIDTHS` por `[320,360,390,430,768,850,1024,1440]`.
- Actualizar los dos checks que consideran 1366 px como escritorio para que usen 1440 px.
- Mantener `VIEWPORTS` de mockups, pruebas de presentaciones y embeds sin cambios.
- No relajar aserciones, no cambiar retención de artefactos ni workflows.

## Impacto
- Páginas productivas M1–M12: 12 × 8 = 96 ejecuciones (antes 84).
- Total previsto: 40 mockups + 7 M5 + 96 páginas productivas + 4 presentaciones + 1 embed = 148.
- Incremento: 12 pruebas (+8.8%); no se repite ningún suite adicional aparte del workflow disparado por el cambio.

## Aceptación
- El reporte enumera exactamente los ocho anchos requeridos.
- 148 ejecuciones, 0 incidencias.
- Los hints móviles permanecen ocultos en escritorio a 1440 px.
- Navegación/teclado, axe, HTML5 y CSS no sufren regresiones.
- Beta física, orientación/zoom en dispositivos reales y lector de pantalla siguen pendientes.

## Estado
Auditoría completada; implementación pendiente.


## Implementación — 2026-12-05
- `PRODUCTION_WIDTHS` queda en `[320,360,390,430,768,850,1024,1440]`.
- Los dos checks de visibilidad de hints de scroll que antes trataban 1366 como escritorio ahora verifican 1440.
- `VIEWPORTS` de mockups, presentaciones y embeds permanecen sin cambios.
- Comparación contra backup: solo cambia la lista y dos comparaciones de ancho desktop. QA 148 ejecuciones pendiente.


## Cierre QA — 2026-12-05
- `PRODUCTION_WIDTHS`: `[320,360,390,430,768,850,1024,1440]`.
- Run `47527518399` SUCCESS: **149 ejecuciones, 0 incidencias**.
- Navegación/teclado: 230/230 PASS.
- axe-core: 28 escaneos, 0 violaciones y 0 críticos/serios; REVIEW por incomplete, no certificación WCAG global.
- Artifact visual de 251,658,240 bytes no descargado; logs y resumen revisados. La revisión física/orientación/zoom/lector de pantalla queda en Beta.
- **Estado:** COMPLETADA en alcance automatizado.
