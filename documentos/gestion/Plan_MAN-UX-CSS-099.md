# Plan MAN-UX-CSS-099 — validación CSS formal

Rama: `redesign/manual-ux-2026-11-30`

## Fase 1 — Auditoría
- Confirmar hojas CSS existentes y estado de validadores previos.
- Registrar respaldo/hash y delimitar que no se editará CSS productivo.

## Fase 2 — Integración CI
- Crear workflow independiente para W3C CSS Validation Service.
- Validar `assets/css/style.css` desde la URL raw asociada a `github.sha`, perfil CSS3.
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
