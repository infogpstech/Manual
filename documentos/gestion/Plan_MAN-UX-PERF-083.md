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
