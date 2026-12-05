# Plan MAN-UX-CSS-099 — validación CSS formal

Rama: `redesign/manual-ux-2026-11-30`

## Fase 1 — Auditoría
- Confirmar hojas CSS existentes y estado de validadores previos.
- Registrar respaldo/hash y delimitar que no se editará CSS productivo.

## Fase 2 — Integración CI
- Crear workflow independiente para W3C CSS Validation Service.
- Ejecutar análisis local con `css-tree`: parser CSS con posiciones y lexer de gramática de propiedades/valores.
- Mantener Nu HTML Checker `--also-check-css` y tinycss2 como verificaciones complementarias; evitar depender del servicio W3C que respondió HTTP 500 repetidamente.
- Guardar respuesta JSON y resumen de errores/advertencias como artifact.
- Añadir reintentos, timeout y fallo explícito si el servicio no responde.

## Fase 3 — Ejecución y revisión
- Ejecutar el workflow en la rama de trabajo.
- Revisar todos los errores y advertencias; no aplicar arreglos automáticos.
- Si aparecen errores reales, abrir tarea atómica con auditoría y respaldo antes de editar CSS.

## Fase 4 — Cierre
- Registrar resultados en tareas y checkpoint.
- Confirmar diff CSS productivo cero.
- Mantener UX013-B parcial hasta completar la revisión de consola y cualquier corrección derivada.


## Ajuste de estrategia (2026-12-04)
- El servicio W3C devolvió HTTP 500 en dos ejecuciones CI consecutivas; se descarta como dependencia operativa.
- Se implementa parser/lexer local `css-tree` para validación reproducible y artifact JSON. El resultado CI determinará si hay errores de sintaxis o valores incompatibles.


### Refinamiento de css-tree
- No comparar valores que contienen `var()` con el lexer, porque css-tree no puede resolver referencias a custom properties. Mantener parseo estructural y reportar por separado las declaraciones omitidas del cotejo semántico.
- No clasificar la limitación del matcher como error de conformidad.


## Resultado — 2026-12-04
- Run `47437632529`: PASS, 788 declaraciones cotejadas, 68 con `var()` excluidas solo del matching semántico, 0 errores.
- Artifact `css-conformance-manual-4` ID `15895812769` revisado.
- CSS productivo no se modificó. Se cierra MAN-UX-CSS-099 con la limitación documentada de que no hubo respuesta del W3C CSS Validator.
