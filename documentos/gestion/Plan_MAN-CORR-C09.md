# Plan — MAN-CORR-C09
- Fecha: 2026-12-08.
- Fase: 3 — responsive/navegación.
- Rama: `redesign/manual-ux-2026-11-30`.
- Auditoría: `Auditoria_MAN-CORR-C09.md`.
- Checkpoint de inicio: MAN-CP-MAN-CORR-C09-AUDITORIA-154.

## Objetivo
Corregir de forma común los solapamientos del botón sticky «Contenido» con encabezados sin ID en M3/M4/M7/M8/M9/M11.

## Secuencia
1. Respaldar `assets/css/style.css` y revisar el HEAD exacto.
2. Extender el selector móvil existente a h2/h3/h4 dentro de main y establecer scroll-margin-top de 4.5rem.
3. Conservar el ID de M2 agregado por C08; evitar reglas redundantes.
4. Crear `scripts/qa/sticky-heading-offset.cjs` para abrir M3/M4/M7/M8/M9/M11 a 390/768 px, expandir acordeones, recorrer encabezados y medir gap real con el control sticky.
5. Añadir un job Chromium focalizado en `.github/workflows/qa-visual-manual.yml`; usar marcador `[parity-only]` en el commit para omitir integradores ajenos del workflow de extracción.
6. Ejecutar `node --check`, Stylelint/CSS3 y Chromium; revisar informe y capturas.
7. Actualizar Beta, matriz, backlog, auditoría, changelog, tareas y checkpoint.

## Criterios de aceptación
- Todos los encabezados h2/h3/h4 de los seis módulos quedan al menos 8 px debajo del botón sticky en 390 y 768 px.
- M2 conserva su gap ≥8 px en los seis anchos con botón visible.
- El cambio solo afecta el breakpoint móvil/tablet; no altera escritorio, contenido ni navegación.
- Cero errores JS/consola en el test focalizado.
- Cerrar los hallazgos sticky solo con evidencia por módulo y viewport.


## Implementación registrada
- CSS previo respaldado: `18e130267b020ed6efdc3723b0b3714b22f022b7`.
- Selector responsive común ampliado a h2/h3/h4 y offset 4.5rem.
- Script `scripts/qa/sticky-heading-offset.cjs` creado; `node --check` PASS.
- Job `sticky-heading-offset` agregado a QA visual. Pendiente resultado Chromium.


## Ajuste del test tras primera ejecución
El primer recorrido midió 284 encabezados con gap mínimo de 31 px; las dos incidencias fueron avisos `compute-pressure` originados por iframes YouTube de M7. El script registra esos avisos como externos únicamente cuando existe un frame YouTube, manteniendo bloqueantes los errores de la página principal y cualquier otro error. Repetición Chromium pendiente.


## Ampliación por h1 detectado en M11
- Se identificó que el objetivo de navegación real es el h1 del encabezado, no el elemento header que lo contiene.
- El selector responsive incluye ahora h1 de header y main, además de h2/h3/h4.
- El test se amplía a los 12 módulos en 390/768 px y recorre todos los encabezados.
- `visual-m11.cjs` falla si el h1 se superpone al botón; el workflow M11 se dispara también por cambios en style.css.


## Cierre — 2026-12-08
Selector común h1–h4 y QA Chromium M1–M12 completados. 24 páginas, 448 encabezados, gap mínimo 31 px, cero incidencias. Render M11 confirma focus.overlap=false en cuatro viewports. MAN-CORR-C09 COMPLETADA.
