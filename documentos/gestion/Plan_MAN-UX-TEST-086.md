# Plan MAN-UX-TEST-086 — completar inventario y desglosar pendientes

Fecha: 2026-12-04  
Rama: `redesign/manual-ux-2026-11-30`

## Fase 1 — Inventario estático
- Revisar index y M1–M12 contra el árbol Git.
- Contar rutas locales, hashes, IDs duplicados, h1, alt y botones sin type.
- Comparar con inventario histórico y registrar falsos positivos de URL encoding.
- Estado: completada; auditoría `Auditoria_MAN-UX-TEST-086-ESTATICA.md`.

## Fase 2 — Convertir hallazgos pendientes en tareas atómicas
- UX013-A: ejecutar validador HTML5 de conformidad y registrar errores/warnings por archivo (MAN-UX-TEST-087).
- UX013-B: actualizar parser CSS/JS en HEAD y mantener el resultado como análisis sintáctico, no conformidad.
- UX013-C: navegación Chromium CI 200/200; cobertura parcial, mantener pendiente solo escenarios no incluidos.
- UX013-D: responsive 84/84 en 360/390/768/1366; ampliar a 320/375/851/1280.
- UX013-E: axe 26 escaneos, 0 violaciones; revisar incomplete y realizar lector de pantalla manual.
- UX013-F: mantener regresión tras cada cambio; los runs CI recientes constituyen evidencia automatizada.

## Fase 3 — Cierre
- No cerrar UX013 hasta formalizar A/B y completar los pendientes manuales de C–E.
- Actualizar tarea, auditoría, checkpoint y changelog.
