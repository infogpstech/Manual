# Plan MAN-UX-PERF-083 — medir controles durante carga lenta

Fecha: 2026-12-04  
Rama: `redesign/manual-ux-2026-11-30`

## Fase 1 — Auditoría
- Confirmar que listeners esenciales se registran antes de `loadTOC()`.
- Revisar carga progresiva, `aria-busy`, timeout y aviso de fallo.
- Estado: completada; auditoría `Auditoria_MAN-UX-PERF-083.md`.

## Fase 2 — Prueba Playwright
- Respaldar el harness exacto sin versionar la copia.
- Interceptar un fetch de módulo y retrasarlo 2.5 segundos.
- Abrir el drawer mientras `aria-busy=true`; comprobar `aria-expanded=true` y `aria-hidden=false`.
- Cerrar con Escape antes de que finalice el fetch; comprobar drawer oculto, `aria-expanded=false` y foco restaurado al toggle.
- Esperar `aria-busy=false`, verificar 12 grupos, sin avisos y sin excepciones JS.
- Mantener la prueba existente de ruta fallida y `role=status`.

## Fase 3 — Revisión y QA
- Diff limitado al harness; producción intacta.
- Ejecutar Chromium navegación, responsive y axe-core.
- Revisar informes y Pages.

## Fase 4 — Cierre
Actualizar tarea, auditoría, checkpoint y changelog con SHA y resultados.


## Implementación del caso lento (2026-12-04)
- Se añade una ruta Playwright con demora controlada de 2.5 s en M12, menor al timeout de 10 s.
- Verificar busy=true, abrir drawer, Escape/foco, busy=false, 12 grupos, cero avisos y cero excepciones.
- Respaldo: blob `5d5996e694f2483b3827568ac5205533270c8105`. Diff y QA pendientes.


## Cierre (2026-12-04)
- Code Review favorable; modificación limitada al harness Playwright. Respaldo exacto: blob `5d5996e694f2483b3827568ac5205533270c8105`.
- Run `47430611393`: navegación 197/197 PASS; responsive 84/84 PASS, 0 incidencias; axe 26 escaneos, 0 violaciones/0 fatales. Incomplete en M2/M7/M8/M10/M12 mantiene status REVIEW.
- La carga lenta de M12 no bloquea el drawer; Escape cierra y restaura foco; el TOC termina con 12 grupos y cero avisos. Ruta fallida mantiene `role=status`.
- Estado: COMPLETADA; no hay cambios de producción.
