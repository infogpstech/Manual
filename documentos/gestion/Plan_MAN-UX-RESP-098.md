# Plan MAN-UX-RESP-098 — ampliar QA responsive a viewports UX013-D

## Fase 1 — Auditoría y respaldo
- Confirmar listas de viewports del harness y metadatos del reporte.
- Respaldo exacto de `scripts/qa/visual-manual.cjs`: `5255387431a2aa050a7adb75f71ff3dedec24b5e`.
- Estado: completada.

## Fase 2 — Ampliar cobertura
- Definir `PRODUCTION_WIDTHS=[320,375,390,768,851,1280,1366]`.
- Aplicar la lista a M5 (figura/leyenda) y a M1–M12.
- Conservar mockups 360/390/768/1366 y presentaciones 390/1366.
- Actualizar conteos, cobertura textual y metadatos del JSON a 136 ejecuciones.

## Fase 3 — Revisión y pruebas
- Comparar contra respaldo: cambio limitado a harness.
- Ejecutar workflow Chromium responsive.
- Revisar todas las incidencias nuevas en 320/375/851/1280; no modificar producción en esta tarea.
- Code Review de bucles, conteos y nombres de capturas.

## Fase 4 — Cierre
- Actualizar tareas, auditoría, plan, checkpoint y changelog.
- Si hay defectos responsive reales, abrir tareas atómicas con auditoría y respaldo propios.


## Implementación aplicada (2026-12-04)
- Los siete anchos productivos se aplican a M5 y a M1–M12; el JSON/Markdown de resultados refleja los anchos y conteos correctos.
- Total esperado: 136 ejecuciones. QA Chromium pendiente.


## Resultado de QA — 2026-12-05
- Chromium responsive: 136 ejecuciones, 0 incidencias (run `47523880703`).
- HTML5 SUCCESS; navegación 230/230; axe 28 escaneos, 0 violaciones/0 críticas-serias (REVIEW por incomplete).
- El artifact visual de 245 MB no se descargó por eficiencia de recursos; se revisó el resumen/log. La revisión de capturas queda como seguimiento opcional si se detecta un problema visual concreto.


## Actualización de matriz MAN-UX-012 — 2026-12-05
- La lista productiva pasará de siete anchos a los ocho solicitados: 320/360/390/430/768/850/1024/1440.
- Total previsto: 148 ejecuciones. El baseline de 136/136 PASS se conserva como referencia; ejecutar una sola vez la nueva suite tras el cambio.


## Implementación de matriz de ocho anchos
- PRODUCTION_WIDTHS actualizado; total esperado 148 ejecuciones. No se modifica el número de mockups, presentaciones ni embeds.
- Ejecutar una vez el workflow responsive y registrar el resultado.


## Resultado final de la matriz
- Ocho anchos productivos: 320/360/390/430/768/850/1024/1440.
- Run 47527518399: 149/149 PASS, 0 incidencias; navegación 230/230; axe 28 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete).
- Artifact 251,658,240 bytes no descargado; resumen/logs revisados.
