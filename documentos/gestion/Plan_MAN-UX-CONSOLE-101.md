# Plan MAN-UX-CONSOLE-101 — trazabilidad de consola

## Fase 1 — Auditoría
- Confirmar los listeners de consola y el formato JSON/Markdown actual.
- Inspeccionar el último artefacto responsive y registrar los mensajes observados.

## Fase 2 — Instrumentación
- Guardar `type`, `text` y `location` (URL, línea y columna) de cada ConsoleMessage.
- Aplicar la captura también al bloque de pruebas especiales M5.
- Mantener el arreglo de mensajes legibles y todos los criterios de fallo.

## Fase 3 — Verificación
- Ejecutar CI Chromium responsive, navegación y axe.
- Inspeccionar artifact y confirmar que cada mensaje tenga procedencia cuando Chromium la proporcione.
- No etiquetar como externo un mensaje sin URL de frame/recurso que lo sustente.

## Fase 4 — Cierre
- Actualizar tareas, auditoría, matriz UX013, changelog y checkpoint.
- No modificar archivos productivos.
