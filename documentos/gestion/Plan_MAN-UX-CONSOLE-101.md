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


## Corrección tras primera ejecución
- Run 47518416195: navegación 230/230 y axe 28/28 sin violaciones. El responsive recorrió las páginas, pero falló al construir el registro M7 por `ReferenceError: consoleErrors is not defined`.
- Causa aislada: el bloque especial de embeds M7 incluía `consoleErrors`/`consoleErrorDetails` en el resultado sin inicializarlos ni conectar listener. Se añadió captura idéntica a los demás contextos.
- Artifact de 243.8 MB no descargado; logs suficientes para identificar el error. Repetir las tres suites en el siguiente commit.


## Verificación CI tras el fix M7
- Run `47519066150`: responsive PASS, 136 ejecuciones/0 incidencias; navegación 230/230; axe 28 escaneos/0 violaciones/0 críticas-serias.
- El fallo de instrumentación M7 está resuelto. Se evita descargar el artefacto visual de 243.9 MB para mantener el uso de memoria bajo.
- Paso de cierre: publicar el resumen compacto de `consoleDiagnostics` en stdout y repetir el workflow para verificar la ubicación/origen sin descargar capturas.


## Cierre de fase — 2026-12-05
- Run 47520500769 SUCCESS en responsive, navegación y axe.
- Evidencia de consola: un error M7/768 emitido desde `youtube-nocookie.com/.../player_embed_tcl.../base.js`, línea 5163, columna 0; clasificado externo/otro. No corresponde al código local del manual.
- 136 ejecuciones responsive sin incidencias; navegación 230/230; axe 28 escaneos sin violaciones ni críticas/serias.
- No se requieren más suites para esta tarea. La instrumentación queda implementada y verificada; no se modificó producción.
