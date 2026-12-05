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


## Implementación completada — QA pendiente
- Todos los listeners de consola registran mensaje, tipo y ubicación disponible, incluidos M1–M12, M5 especial, mockups, presentaciones y embeds M7.
- JSON y Markdown exponen URL, línea, columna y clasificación prudente del origen. Se comprueba la correspondencia entre mensaje y detalle.
- No se modifican criterios de bloqueo ni se suprimen mensajes. Sin cambios productivos.
- Ejecutar QA visual responsive, navegación y axe; inspeccionar el artefacto JSON/Markdown y confirmar que el error compute-pressure de M7 tenga procedencia verificable.
