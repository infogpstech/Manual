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


## Iteración de reporte (2026-12-04)
- Run inicial `47432823050` produjo JSON en stderr; el parser leyó stdout vacío y escribió `messages=0`, resultado inválido.
- Se redirige stderr a `report.json`, stdout a `stdout.txt` y se mejora el resumen para contar por `type/subType` y reportar errores/warnings con archivo/línea.
- Hallazgos reales ya inspeccionados: 5 errores (M3 1, M11 4 en cascada), 2 warnings (M10/M11), 153 info de barras finales.
- Repetir el workflow para confirmar conteos y artifact estructurado.


## Clasificación del resumen (2026-12-04)
- Run `47433159699` captura JSON correctamente; 5 errores, 2 warnings, 153 info.
- Se ajusta el contador para separar `info/subType=warning` de mensajes informativos y generar resumen por archivo/severidad.
- Repetir workflow para validar el resumen final.


## Cierre de ejecución (2026-12-04)
- Nu HTML Checker 26.11.28 integrado y ejecutado en GitHub Actions; reporte JSON estructurado generado.
- 5 errores (dos causas raíz), 2 warnings y 153 info clasificados; tasks 095, 096 y 097 creadas para corrección/decisión semántica.
- JS 3/3 sin errores; tinycss2 CSS 0 errores. QA runtime Chromium previo sigue vigente porque comparación hasta HEAD actual solo muestra documentación y workflow.
- MAN-UX-TEST-087 COMPLETADA como tarea de obtención/ejecución del validador. La aceptación HTML5 de UX013 no está completada.


## Cierre (2026-12-04)
- La captura y clasificación del JSON quedó verificada en run `47434486639`: 0 errores/0 warnings, 153 info, artifact `15893901352`.
- JS 3/3 PASS; CSS tinycss2 0 errores. Las correcciones derivadas se completaron y el validador se ejecuta sin hallazgos bloqueantes.
- MAN-UX-TEST-087 COMPLETADA.
