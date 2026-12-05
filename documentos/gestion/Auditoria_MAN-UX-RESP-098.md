# Auditoría MAN-UX-RESP-098 — ampliar viewports responsive de producción

Fecha: 2026-12-04  
Rama: `redesign/manual-ux-2026-11-30`  
HEAD auditado: `d66eaa23165eb8ecc7db31de235f5de29a177979`  
Archivo: `scripts/qa/visual-manual.cjs`

## Alcance actual
- Línea 7: mockups M1–M10 usan 360, 390, 768 y 1366 px (40 ejecuciones).
- Línea 58: comprobación específica de figura/leyenda de M5 usa 360, 768 y 1366 px (3 ejecuciones).
- Línea 81: páginas productivas M1–M12 usan 390, 768 y 1366 px (36 ejecuciones).
- Líneas 169–170: presentaciones usan 390 y 1366 px (4 ejecuciones).
- Línea 240: reporte declara 84 ejecuciones; metadatos de producción y texto de cobertura están desactualizados (declaran 20 comprobaciones productivas y 24 páginas aunque el bucle ejecuta 36).

## Brecha
El plan UX013-D solicita medir 320, 375, 768, 851 y 1280 px. La suite no cubre 320, 375, 851 ni 1280 en páginas productivas M1–M12. Los mockups ya tienen cobertura independiente; no son sustituto de páginas reales.

## Cambio autorizado
- Introducir una lista central `PRODUCTION_WIDTHS=[320,375,390,768,851,1280,1366]`.
- Usarla tanto en la comprobación especial de M5 como en el recorrido productivo M1–M12.
- Conservar los cuatro viewports actuales de mockups y los dos de presentaciones.
- Corregir metadatos y resumen de cobertura del reporte para reflejar 7 pruebas M5, 84 comprobaciones de páginas productivas y 136 ejecuciones totales (40 mockups + 7 M5 + 84 productivas + 4 presentaciones + 1 embeds).
- Incluir explícitamente los viewports productivos en report.json.

## Riesgos y dependencias
- Aumenta la duración y tamaño de artifact; el workflow tiene timeout de 25 minutos. Estimación conservadora: 136 ejecuciones, dentro del margen observado de la suite actual.
- Los nuevos anchos pueden revelar overflow o problemas de legibilidad reales. No relajar aserciones ni ocultar incidencias; convertir hallazgos de producción en tareas separadas.
- No modificar HTML, CSS, JS de producción ni workflows.

## Respaldo
Blob exacto previo no versionado: `5255387431a2aa050a7adb75f71ff3dedec24b5e`.

## Criterios
- El reporte registra los siete anchos productivos y las 136 ejecuciones esperadas.
- Cada módulo M1–M12 se comprueba en los siete anchos.
- M5 conserva sus aserciones de figura/leyenda en los mismos siete anchos.
- Code Review sin bloqueantes; QA CI ejecutado y artifact revisado.


## Implementación del harness (2026-12-04)
- Se define `PRODUCTION_WIDTHS=[320,375,390,768,851,1280,1366]` y se reutiliza en la prueba especial M5 y en los doce módulos productivos.
- El reporte registra `productionViewports`, 7 pruebas M5, 84 comprobaciones productivas M1–M12 y 136 ejecuciones totales.
- Mockups (360/390/768/1366), presentaciones (390/1366) y embeds M7 mantienen su cobertura previa.
- Diff de producción: ninguno; solo harness. QA pendiente.


## Validación del harness — 2026-12-05
- Commit con el harness ampliado probado en run `47523880703`: 136 ejecuciones, 0 incidencias; siete viewports productivos en M1–M12 y M5.
- HTML5 run `47523880589` SUCCESS; navegación/teclado 230/230; axe 28 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete).
- Artifact `qa-visual-manual-203`: 244,981,018 bytes. No descargado para evitar transferencia de 245 MB; logs y resumen del workflow revisados. La inspección individual de capturas queda diferida; no se repite la suite.
- No se modificó producción ni se relajaron aserciones.


## Adenda MAN-UX-012 — 2026-12-05
- La matriz de ocho anchos del plan no coincide con la lista actual de siete anchos de `PRODUCTION_WIDTHS`.
- Se registra el ajuste mínimo: sustituir la lista por `[320,360,390,430,768,850,1024,1440]` y cambiar los dos checks desktop de 1366 a 1440.
- El total sube de 136 a 148 (+12 ejecuciones); no se modifica la cobertura de mockups, presentaciones ni embeds.


## Implementación MAN-UX-012 — 2026-12-05
- La matriz productiva se actualizó a 8 anchos (320/360/390/430/768/850/1024/1440); el total esperado pasa a 148 ejecuciones.
- Se conservan los viewports de mockups y presentaciones; checks de hints de escritorio actualizados a 1440.
- QA pendiente.


## Cierre de matriz MAN-UX-012 — 2026-12-05
- Matriz productiva final: 320/360/390/430/768/850/1024/1440 px.
- Run `47527518399`: responsive 149/149 PASS, 0 incidencias; navegación 230/230; axe 28 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete).
- Artifact visual 251,658,240 bytes no descargado por eficiencia; logs revisados.
