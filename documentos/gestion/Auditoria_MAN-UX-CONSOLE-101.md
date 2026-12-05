# Auditoría MAN-UX-CONSOLE-101 — trazabilidad de errores de consola

Fecha: 2026-12-04  
Rama: `redesign/manual-ux-2026-11-30`  
HEAD auditado: `bc6f81c64e9cc615ad2afc7c008cbbabd1b6438a`

## Alcance
Revisar cómo la suite responsive captura errores de consola y determinar si el informe permite identificar el origen (página propia o recurso externo), sin ocultar errores ni relajar los criterios.

## Evidencia
- Artifact responsive `qa-visual-manual-179`, run `47438358708`: 136 ejecuciones, 0 fallos, 0 pageErrors.
- El JSON conserva `consoleErrors` como texto, pero el listener actual solo agrega `message.text()`; no guarda `message.location()`, URL/origen ni clasificación.
- En los 136 registros solo aparece un error de consola: `Permissions policy violation: compute-pressure is not allowed in this document.` en M7 a 768 px. No hay excepciones JS. El informe no permite atribuirlo de forma demostrable al iframe porque no captura ubicación de origen.
- El harness captura errores en mockups y páginas productivas M1–M12; el caso especial M5 solo captura `pageerror`, no eventos `console`.

## Hallazgo
La suite detecta el texto del error, pero no ofrece suficiente trazabilidad para separar errores del documento principal de mensajes emitidos por frames/recursos externos. Clasificarlo como externo sin ubicación sería una inferencia no sustentada.

## Cambio autorizado
- En el harness responsive, guardar texto, tipo y `location()` de cada error de consola, incluido URL, línea y columna.
- Conservar un campo textual legible para compatibilidad de los reportes existentes.
- No descartar, filtrar ni degradar errores; toda entrada continúa visible en el reporte y los fallos JS propios siguen bloqueando.
- Extender la captura al caso especial M5 para no dejar un hueco de observabilidad.
- No modificar HTML, CSS ni JS de producción.

## Criterios de aceptación
1. Cada error conserva mensaje y ubicación disponible.
2. El informe identifica el URL/origen, permitiendo distinguir frame externo de documento local con evidencia.
3. No se suprime ningún error ni se cambia el criterio de fallo existente.
4. Suite responsive y navegación continúan ejecutándose sin regresiones.


## Revisión de instrumentación — 2026-12-05
- La revisión de HEAD encontró que el primer cambio no había cubierto el listener de las páginas productivas M1–M12: conservaba solo texto y omitía `location()`. La presentación, mockups y prueba M5 sí tenían detalle.
- Se corrige para que todos los listeners (mockups, M5, M1–M12, presentaciones y verificación de embeds M7) registren `type`, `text`, `url`, `lineNumber` y `columnNumber` cuando Chromium los proporciona.
- JSON y Markdown incluyen un inventario de errores con clasificación basada en URL: `local`, `externo/otro` o `sin ubicación`. No se presume origen externo cuando la URL falta.
- Se añade una comprobación de consistencia entre el arreglo legible `consoleErrors` y `consoleErrorDetails`; no filtra ni silencia mensajes. El criterio de bloqueo de errores JS permanece sin cambios.
- Backup exacto del harness: `94378a487cf0d1276518d47830455f197d0659a8`. Nuevo blob final: `da877eb9152b07b767d2f25d2622b02a53797199`.
- No se modifican HTML, CSS ni JS de producción. Ejecución CI pendiente.


## Primera ejecución completa — run 47518416195
- Navegación/teclado: SUCCESS, 230/230.
- Axe-core: SUCCESS, 28 escaneos, 0 violaciones y 0 críticas/serias.
- Responsive: el recorrido completó las páginas y verificaciones, pero el script terminó con `ReferenceError: consoleErrors is not defined` al serializar el resultado de los embeds M7. La causa fue que el listener especial M7 usaba arreglos no declarados; no se trata de una incidencia del manual ni de las páginas productivas.
- Se añade la declaración y el listener `location()` para M7; backup del harness anterior: `da877eb9152b07b767d2f25d2622b02a53797199`; nuevo blob: `2781b985cc6b0502ff0312c9c5774778d3b69d73`.
- El artifact visual generado fue de 243,781,426 bytes. No se descargó: el log identificó la causa exacta y descargar 243 MB de capturas no aportaba valor proporcional; se conserva el artefacto en GitHub y se repetirá QA tras el fix.


## Reejecución tras corrección M7 — run 47519066150
- Los tres jobs finalizaron en SUCCESS: responsive Chromium, navegación/teclado y axe-core.
- Responsive: `QA PASS: 136 ejecuciones; 0 incidencias`. Navegación/teclado: 230/230. Axe: 28 escaneos, 0 violaciones y 0 críticas/serias.
- La referencia a M7 dejó de producir el ReferenceError. El artefacto visual se conserva en Actions (243,878,393 bytes); no se descargó para evitar una transferencia de gran tamaño y presión innecesaria de memoria.
- La verificación de la procedencia concreta de cada evento queda pendiente de emitir el resumen compacto de `consoleDiagnostics` en el log CI; no se atribuye el aviso compute-pressure a un origen sin esa evidencia.


## Cierre — run 47520500769 (2026-12-05)
- Los tres jobs finalizaron SUCCESS: responsive Chromium, navegación/teclado y axe-core.
- Responsive: `QA PASS: 136 ejecuciones; 0 incidencias`. Navegación/teclado: 230/230. Axe-core: 28 escaneos, 0 violaciones y 0 críticas/serias.
- El resumen `CONSOLE_DIAGNOSTICS` del log identifica un único error: módulo producción M7, viewport 768 px, texto `Permissions policy violation: compute-pressure is not allowed in this document.`, URL `https://www.youtube-nocookie.com/s/player/05692067/player_embed_tcl.vflset/en_US/base.js`, línea 5163, columna 0. Clasificación: `externo/otro`. La URL demuestra que el mensaje procede del reproductor externo YouTube, no del documento local del manual.
- Criterios 1–4 satisfechos: mensaje y ubicación disponibles, origen identificable, errores conservados y sin cambio en reglas de bloqueo. No se descargó el artefacto visual de ~244 MB; el log contiene la evidencia puntual necesaria.
- Sin cambios en HTML/CSS/JS de producción. Tarea cerrada en alcance automatizado; pruebas manuales globales de Beta/lector de pantalla permanecen independientes.
