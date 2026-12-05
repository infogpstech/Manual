# Auditoría MAN-UX-TEST-087 — validador formal HTML5

Fecha: 2026-12-04  
Rama: `redesign/manual-ux-2026-11-30`  
HEAD auditado: `4936665f4973bfb09b3a90b2bd98f9438f8f5816`

## Estado previo
- El análisis con `lxml/libxml2` (recover=False) reportó cero errores de parseo en index y M1–M10, pero no es un validador HTML5 de conformidad.
- El inventario estático actual index+M1–M12 está limpio: 219 referencias locales, 23 hashes válidos, cero IDs duplicados, cero imágenes sin alt y cero botones sin type.
- No hay `package.json` ni validador HTML5 configurado en el repositorio.
- GitHub Actions Chromium está disponible como entorno remoto autorizado; no se debe intentar eludir la restricción del navegador local.

## Hallazgo
La aceptación UX013-A sigue incompleta porque falta una comprobación formal HTML5 que identifique errores y advertencias por archivo/línea. Los parsers tolerantes no sustituyen conformidad.

## Alcance autorizado
- Añadir un workflow independiente que ejecute Nu HTML Checker (`vnu.jar`) sobre `index.html` y M1–M12.
- Descargar el validador de forma temporal en el runner; no añadir dependencias al sitio ni modificar HTML/CSS/JS productivo.
- Guardar el informe JSON como artifact aunque el validador detecte errores.
- Repetir `node --check` para los tres scripts productivos y parseo CSS `tinycss2` en el mismo runner, identificándolos como pruebas sintácticas.
- Registrar conteo, severidad, archivo/línea y estado del job.

## Riesgos
- La versión más reciente de Nu HTML Checker puede reportar errores heredados del HTML existente; no corregir automáticamente sin clasificación y tarea atómica.
- No confundir warnings del checker con errores bloqueantes ni parsers sintácticos con validación de conformidad.


## Integración CI del validador (2026-12-04)
- Se añade `.github/workflows/qa-html5-manual.yml`: Nu HTML Checker temporal, HTML index+M1–M12, CSS asociado, reporte JSON y artifact aunque existan hallazgos.
- El workflow repite `node --check` en los tres scripts y `tinycss2` sobre `style.css`; los resultados se distinguen de conformidad HTML5.
- Sin cambios de HTML/CSS/JS productivo ni dependencias persistentes. Ejecución CI pendiente.


## Resultados de Nu HTML Checker — run 47432823050
- Nu HTML Checker 26.11.28 ejecutó index y M1–M12; exit code 1.
- Mensajes: 160 (5 errores, 2 warnings, 153 info). Los 153 info son principalmente barras finales en elementos vacíos (`img`, `meta`, `link`), sin impacto de contenido.
- Errores: M3 línea 276, `</p>` sin elemento p abierto; M11 línea 91, `</div>` extra que desencadena mensajes de main sin cerrar y cierres sobrantes en líneas 92 y 95.
- Warnings: M10 línea 28 y M11 línea 22, `section` sin encabezado.
- JS: los tres `node --check` PASS. CSS: tinycss2, 0 errores.
- Defecto de instrumentación: el validador emite JSON por stderr; el primer workflow lo guardó en `stderr.txt` mientras el parser leía el `report.json` vacío. Se corrige la redirección/parser y se repetirá para conservar el reporte estructurado.
- Tareas atómicas: MAN-UX-HTML-095 (M3), MAN-UX-HTML-096 (M11), MAN-UX-SEM-097 (semántica section M10/M11). No se modificó HTML productivo.


## Segundo rerun y clasificación (2026-12-04)
- Run `47433159699` confirma que el JSON se guarda correctamente en `report.json`: 160 mensajes, 5 errores, 2 warnings (`info/subType=warning`) y 153 info.
- Se conserva el detalle completo en el JSON. Se mejora el resumen para distinguir warning de info y no imprimir los 153 mensajes informativos como si fueran hallazgos accionables.
- CSS tinycss2: 0 errores; JS node --check: 3/3 PASS. El validator sigue exit code 1 por los 5 errores HTML documentados.
- El rerun adicional solo ajusta clasificación del resumen; no modifica HTML productivo.


## Cierre de MAN-UX-TEST-087 (2026-12-04)
- Nu HTML Checker 26.11.28 ejecutado por GitHub Actions run `47433424179`; artifact `html5-conformance-manual` contiene JSON estructurado.
- Resultado: 160 mensajes: 5 errores, 2 warnings y 153 info. Exit code 1 por errores reales; no se presenta como conformidad aprobada.
- Errores raíz convertidos en tareas: M3 línea 276 (MAN-UX-HTML-095) y M11 línea 91 (MAN-UX-HTML-096; los otros tres mensajes son cascada). Warnings de section sin heading M10/M11 (MAN-UX-SEM-097).
- Mensajes info: barras finales en elementos vacíos. No se corrigen masivamente.
- JS `node --check`: 3/3 PASS. CSS tinycss2: 0 errores.
- Runtime autorizado: run `47431552425` navegación 200/200, responsive 84/84, axe 26 escaneos/0 violaciones/0 fatales; comparación `8a13d10`→HEAD actual confirma solo documentación/workflow, sin cambios productivos.
- Resultado: tarea 087 COMPLETADA por integración, ejecución, clasificación y creación de tareas derivadas. UX013-A permanece parcial hasta resolver 095/096/097.


## Resultado final verificado (2026-12-04)
- Run `47434486639`: Nu HTML Checker 26.11.28, index + M1–M12, 0 errores, 0 warnings, 153 mensajes informativos; artifact `15893901352`.
- JS 3/3 PASS y CSS tinycss2 0 errores. Los hallazgos se resolvieron en MAN-UX-HTML-095/096 y MAN-UX-SEM-097.
- MAN-UX-TEST-087 y UX013-A COMPLETADAS.
