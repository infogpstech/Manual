# Plan MAN-UX-TEST-087 — ejecutar Nu HTML Checker

Fecha: 2026-12-04  
Rama: `redesign/manual-ux-2026-11-30`

## Fase 1 — Auditoría
- Confirmar que los parsers previos no son validadores de conformidad.
- Confirmar inventario limpio y ausencia de validador configurado.
- Estado: completada; auditoría `Auditoria_MAN-UX-TEST-087.md`.

## Fase 2 — Integración de QA
- Crear workflow GitHub Actions independiente para index y M1–M12.
- Descargar Nu HTML Checker temporalmente; no versionar jar ni añadir dependencia de producción.
- Emitir reporte JSON y conservarlo como artifact incluso si hay errores.
- Repetir node --check de JS y parser tinycss2 de CSS; etiquetar como sintaxis, no conformidad.

## Fase 3 — Clasificación
- Revisar errores y warnings por archivo/línea.
- Separar defectos reales, avisos heredados y falsos positivos.
- Crear tareas atómicas para los defectos que requieran cambios; no modificar contenido automáticamente.

## Fase 4 — Cierre
- Actualizar Plan UX013, tarea, auditoría, checkpoint y changelog.
- Mantener UX013-A parcial hasta resolver errores bloqueantes y documentar advertencias restantes.


## Integración CI (2026-12-04)
- Workflow nuevo `.github/workflows/qa-html5-manual.yml` con Nu HTML Checker `vnu.jar` temporal, JSON por archivo/línea, `node --check` y tinycss2.
- El reporte se publica como artifact incluso cuando el validador encuentra errores; no se modifican archivos productivos.
