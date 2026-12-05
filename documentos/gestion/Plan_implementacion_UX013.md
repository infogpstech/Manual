# Plan de validación UX y accesibilidad — Fase UX013

**Estado:** plan de auditoría y pruebas; no autoriza todavía cambios funcionales.  
**Rama:** `redesign/manual-ux-2026-11-30`  
**Origen:** MAN-CP-UX-AUD-061 y hallazgos MAN-CP-UX-AUD-026–029, 058.

## Objetivo
Definir un método reproducible para validar navegación global, accesibilidad, enlaces internos y comportamiento responsive antes de implementar correcciones.

## Estado de herramientas
- No se localizó `package.json`, suite de pruebas ni configuración Playwright/Puppeteer en el árbol del repositorio.
- El único workflow localizado (`.github/workflows/extraccion-fuentes.yml`) extrae PDF/DOCX y carga artefactos; no ejecuta pruebas HTML, CSS o JavaScript.
- No se debe presentar el análisis estático como prueba de navegador.

## Lotes de validación
1. **UX013-A — HTML:** ejecutar un validador HTML reproducible sobre index y M1–M10; registrar errores por archivo/línea y separar advertencias heredadas.
2. **UX013-B — JavaScript/CSS:** ejecutar comprobación sintáctica y lint sin introducir cambios de formato fuera de alcance; revisar errores de consola y recursos.
3. **UX013-C — navegación:** probar índice global, navegación entre módulos, hash directo, recarga, atrás/adelante, enlaces “Volver al Índice” y fallo de fetch.
4. **UX013-D — móvil/teclado:** probar viewports 320, 375, 768, 851 y 1280 px; apertura/cierre, Escape, clic exterior, foco inicial/restaurado, Tab/Shift+Tab y transición móvil-escritorio.
5. **UX013-E — accesibilidad:** validar landmarks, orden de encabezados, alt, estado expandido, controles, contraste y `prefers-reduced-motion`.
6. **UX013-F — regresión:** repetir pruebas tras cada corrección y revisar diferencias contra respaldos exactos.

## Criterios de aceptación
- Cero errores HTML/JS bloqueantes nuevos.
- Todos los enlaces y hashes llevan al destino previsto.
- Menú móvil mantiene foco contenido mientras está abierto y restaura foco al control al cerrar.
- La navegación respeta `prefers-reduced-motion`.
- Sin desbordamiento horizontal a los anchos definidos.
- Cada hallazgo tiene evidencia reproducible, archivo/línea, impacto y tarea atómica.
- Code Review favorable y pruebas repetibles antes de cerrar.

## Restricciones
- No editar HTML/CSS/JS hasta terminar auditoría del archivo afectado, convertir hallazgos en tareas, respaldar el original y registrar checkpoint de inicio.
- No modificar `main`; no declarar pruebas de navegador si no se ejecutan.
- La elección e instalación de herramientas debe respetar el entorno autorizado del proyecto; no añadir dependencias solo para ocultar errores existentes.


## Seguimiento de ejecución — 2026-12-01

| Lote | Avance | Evidencia / límite |
|---|---|---|
| UX013-A — HTML | Parcial | Análisis estático: IDs duplicados 0, 144 rutas locales válidas, 16 hashes locales rotos, 8 imágenes sin alt, 30 botones sin type, 9 paneles sin ID. No se ejecutó validador HTML5. |
| UX013-B — JS/CSS | Parcial | Tres scripts pasan compilación sintáctica; CSS con llaves balanceadas. No se ejecutó parser/linter CSS ni pruebas de runtime. |
| UX013-C — navegación | Parcial estático | Rutas, hash, popstate, fetch error y foco revisados en código. Prueba de navegador bloqueada por política del entorno. |
| UX013-D — móvil/teclado | Estático | Breakpoints y flujo de foco revisados; no se midieron viewports ni se ejecutaron interacciones reales. |
| UX013-E — accesibilidad | Parcial estático | Headings, alt, ARIA, landmarks y muestreo de contraste registrados. Sin lector de pantalla ni auditoría WCAG completa. |
| UX013-F — regresión | Pendiente | No hay cambios funcionales de UX en esta fase; iniciar después de aprobar tareas/correcciones y disponer de entorno de prueba. |

**Bloqueo de entorno:** Chromium local no permite acceder a localhost por política de la organización. No se intentó eludir la restricción. El éxito del workflow GitHub Pages confirma build/deploy, no aceptación UX.

**Criterio para continuar:** cerrar la auditoría estática y las tareas atómicas; después obtener un entorno de navegador autorizado para ejecutar C–F. No declarar UX013 finalizada mientras falten validadores HTML/CSS y pruebas reales.


### Resultados de parser local — 2026-12-01
- Se analizó el artifact de GitHub Pages generado en commit `eed0e2e61b6fb091159de49f8fb2669ac4940604`. Comparación con la rama actual `fd5b03021047fdbbd49697b869282137b99f4218`: solo cambiaron seis archivos de gestión/documentación; HTML/CSS/JS del sitio permanecieron iguales.
- **HTML:** parser de `lxml/libxml2` con `recover=False`: cero errores de parseo en index.html y M1–M10. No es un validador HTML5 y no sustituye comprobación de conformidad.
- **CSS:** parser `tinycss2`: cero errores de parseo en `assets/css/style.css`.
- **JavaScript:** `node --check`: los tres scripts compartidos pasan comprobación sintáctica.
- Esto mejora la validación estática A/B, pero no acredita comportamiento de navegador, accesibilidad, responsive ni ausencia de errores de runtime.


### Smoke test HTTP del artifact local — 2026-12-01
- Se sirvió el artifact de GitHub Pages desde un servidor HTTP local de pruebas (sin Chromium). Se solicitaron index.html y M1–M10: 11/11 respuestas HTTP 200.
- Se extrajeron 144 referencias locales href/src de esas páginas y se solicitaron: 144/144 HTTP 200, cero fallos.
- El artifact base corresponde al commit `eed0e2e61b6fb091159de49f8fb2669ac4940604`; compare contra la rama actual confirmó que entre ambos solo cambiaron documentos de gestión, por lo que HTML/CSS/JS son iguales.
- Esto valida la disponibilidad de recursos en el artifact servido localmente; no valida la publicación pública, JS interactivo, responsive ni navegación real.


## Seguimiento actualizado — 2026-12-04

| Lote | Estado actual | Evidencia / pendiente |
|---|---|---|
| UX013-A — HTML | Parcial | Inventario actual 13/13 páginas: 219 referencias locales válidas, 23 hashes válidos, 0 IDs duplicados, 0 imágenes sin alt, 0 botones sin type y un h1 por página. Falta validador formal HTML5. |
| UX013-B — JS/CSS | Parcial | Parser CSS/JS anterior sin errores; falta repetir sintaxis en HEAD y validación formal CSS/consola. |
| UX013-C — navegación | Parcial con runtime CI | GitHub Actions Chromium: navegación 200/200 (run 47431552425), incluidos hash, historial, foco, drawer, fetch fallido, reduced-motion, ARIA y carga lenta. Falta completar escenarios no cubiertos. |
| UX013-D — móvil/teclado | Parcial con runtime CI | Responsive 84/84, 0 incidencias (run 47431552425). Viewports generales 360/390/768/1366; ampliar a 320/375/851/1280. |
| UX013-E — accesibilidad | Parcial | Axe 26 escaneos, 0 violaciones/0 fatales; incomplete en M2/M7/M8/M10/M12. Lector de pantalla manual pendiente. |
| UX013-F — regresión | En ejecución | Repetición de suites Chromium tras cambios: navegación 200/200, responsive 84/84 y axe SUCCESS. Mantener en cada corrección posterior. |

**Entorno:** GitHub Actions Chromium es el entorno remoto autorizado usado para pruebas automatizadas. No se intenta eludir la política que bloquea localhost en el entorno local. El build/deploy de Pages no se presenta como aceptación UX.

**Siguiente:** ejecutar validador HTML5 de conformidad (MAN-UX-TEST-087) y ampliar responsive a los viewports faltantes. No declarar UX013 finalizada mientras A/B y las pruebas manuales pendientes sigan abiertas.


### Resultados formales HTML5 — 2026-12-04
- Nu HTML Checker 26.11.28: 160 mensajes; 5 errores, 2 warnings, 153 info. El JSON se emitió por stderr; se corrige el workflow para parsearlo desde `report.json`.
- Errores raíz: M3 línea 276 cierre `</p>` sin apertura; M11 línea 91 cierre `</div>` extra que provoca errores en cascada. Warnings: section sin encabezado M10 línea 28 y M11 línea 22.
- JS `node --check`: 3/3 PASS. CSS tinycss2: 0 errores.
- Hallazgos convertidos en tareas atómicas MAN-UX-HTML-095/096 y MAN-UX-SEM-097. No se modifica contenido productivo.


### Resultado formal HTML5 y descomposición de hallazgos — 2026-12-04
- Nu HTML Checker 26.11.28 run `47433424179`: 160 mensajes, 5 errores, 2 warnings, 153 info; JSON estructurado conservado como artifact. El exit code 1 se mantiene por errores HTML.
- Errores raíz: M3 línea 276 (p sin apertura) y M11 línea 91 (div sobrante con tres errores en cascada). Warnings: section sin heading en M10/M11.
- Tareas atómicas: MAN-UX-HTML-095, MAN-UX-HTML-096, MAN-UX-SEM-097. No se alteró HTML en la fase de validación.
- JS node --check 3/3 PASS; CSS tinycss2 0 errores. UX013-A sigue parcial hasta resolver hallazgos y repetir validador.


### Revalidación UX013 tras correcciones HTML5 — 2026-12-04

| Lote | Estado | Evidencia / pendiente |
|---|---|---|
| UX013-A — HTML5 | COMPLETADO | Nu HTML Checker 26.11.28 run 47434486639: 0 errores, 0 warnings, 153 mensajes info. Inventario 13 páginas: 219 refs válidas, 23 hashes válidos, 0 IDs duplicados, 0 alt ausentes, 0 botones sin type. |
| UX013-B — JS/CSS | Parcial | node --check 3/3 PASS; tinycss2 CSS 0 errores. Falta lint/conformidad CSS formal y revisión completa de consola. |
| UX013-C — navegación | Parcial con CI | Run 47434486806: 200/200 PASS, incluidos drawer, hash, historial, foco, Escape, fetch fallido, reduced-motion, ARIA y carga lenta. |
| UX013-D — responsive | Parcial con CI | 84/84 PASS, 0 incidencias; viewports actuales 360/390/768/1366. Aún ampliar a 320/375/851/1280 definidos en el plan inicial. |
| UX013-E — accesibilidad | Parcial | Axe 26 escaneos, 0 violaciones/0 fatales; incomplete M2 color-contrast, M7 frame-tested, M8/M10/M12 color-contrast. Lector de pantalla manual pendiente. |
| UX013-F — regresión | En ejecución | Suites completas tras correcciones: navegación, responsive, axe, Nu HTML y Pages. Mantener repetición después de cada cambio posterior. |

Pages run 47434485175 build/deploy SUCCESS. No declarar UX013 globalmente cerrada hasta completar B, viewports faltantes y lector de pantalla manual.


### MAN-UX-RESP-098 — extensión de viewports pendientes
- HEAD actual: UX013-A completada; UX013-D parcial por cobertura 390/768/1366 en páginas productivas.
- Se prepara ampliación del harness a 320/375/851/1280 además de los anchos actuales. No se modifican páginas productivas.
- Auditoría/plan: `Auditoria_MAN-UX-RESP-098.md`, `Plan_MAN-UX-RESP-098.md`.


### MAN-UX-RESP-098 — implementación en CI
- Se amplía la prueba productiva M1–M12 y el caso M5 a 320, 375, 851 y 1280 px, manteniendo 390/768/1366. Los mockups y presentaciones mantienen su matriz actual.
- El reporte JSON/Markdown ahora declara los viewports productivos y 136 ejecuciones esperadas. Pendiente ejecutar Chromium y revisar resultados.


### Cierre MAN-UX-RESP-098 — QA responsive ampliado (2026-12-04)
- Run `47436016441`: 136/136 PASS, 0 incidencias automatizadas; artifact `qa-visual-manual-176` ID `15896455692` revisado.
- M1–M12 y M5 productivo: 320/375/390/768/851/1280/1366 px. Mockups y presentaciones mantienen su matriz original.
- Navegación/teclado: 200/200 PASS en el mismo run. Axe: 26 escaneos, 0 violaciones y 0 fatales; quedan incomplete para revisión manual (M2/M7/M8/M10/M12).
- Consola: dos avisos compute-pressure emitidos por el embed externo M7; no hay excepciones JS propias.
- UX013-D queda completada en pruebas automatizadas; no equivale a aceptación Beta física ni a cierre global UX013.


### MAN-UX-A11Y-100 — comprobación adicional de contraste
- Axe-core run `47436016441`: 0 violaciones/0 fatales; `color-contrast` quedó incomplete en M2/M8/M10/M12 por fondos no determinables ante solapamientos.
- Se amplía harness para medición runtime de leyendas M2 y celdas de tablas M8/M10/M12, con umbral 4.5:1 y detección de cobertura del centro.
- Revisión manual de lector de pantalla y frames externos M7 sigue pendiente. No declarar UX013-E completa hasta resolver estos límites.


### Cierre MAN-UX-A11Y-100 — contraste runtime (2026-12-04)
- Run `47438358708`: responsive 136/136 PASS, navegación PASS, axe 26 escaneos, 0 violaciones/0 fatales.
- M2 leyendas 14.82:1; M8 44, M10 10 y M12 119 celdas por viewport, mínimo 13.57:1; 0 centros cubiertos; todas superan 4.5:1.
- UX013-E mejora a **parcial con contraste automatizado verificado**. Axe mantiene incomplete en M2/M8/M10/M12 por limitación de cálculo de fondo y M7 frame-tested por iframe cross-origin. No sustituye lector de pantalla/manual Beta.
- Próximo paso: revisión completa de consola, aislar errores locales de ruido externo y ejecutar pruebas manuales disponibles. No cerrar UX013 global.


### MAN-UX-CONSOLE-101 — auditoría de trazabilidad (2026-12-04)
- Se detecta una brecha de observabilidad: `consoleErrors` guarda texto sin origen y el caso especial M5 no escucha eventos console.
- Run base `47438358708`: 136 ejecuciones, 0 fallos, 0 pageErrors y un mensaje `compute-pressure` en M7/768, aún sin atribución demostrada.
- Se autoriza ampliar el harness con tipo, texto, URL, línea y columna; mantener visibles todos los errores y no cambiar los criterios de bloqueo. Producción intacta.


### MAN-UX-CONSOLE-101 — reejecución CI y observabilidad
- Run `47519066150`: responsive 136/136 PASS, navegación 230/230 PASS y axe 28 escaneos, 0 violaciones/0 críticas-serias. El ReferenceError de instrumentación M7 queda corregido.
- El artefacto visual se mantiene en GitHub Actions sin descarga local por su tamaño (243.9 MB). Para confirmar el origen de los errores de consola, se añade salida compacta del inventario JSON al log CI; pendiente reejecutar.


## Actualización UX013-B — 2026-12-05
- JS: node --check 3/3 PASS en ejecuciones HTML5 recientes.
- CSS: tinycss2 0 errores sintácticos; pendiente validación semántica objetiva mediante MAN-UX-CSS-103. No se considerará tinycss2 como lint semántico.
- Responsive UX013-D: matriz productiva de ocho anchos completada en MAN-UX-012, run 47527518399 SUCCESS, 149 ejecuciones/0 incidencias.
- Navegación: 230/230 PASS. Axe: 28 escaneos, 0 violaciones/0 críticos-serios; REVIEW por incomplete. Lectores de pantalla y pruebas físicas permanecen pendientes de Beta.
- UX013 global continúa abierta hasta cerrar CSS semántico y las verificaciones manuales de accesibilidad/Beta; no declarar conformidad WCAG global.


## Cierre MAN-UX-CSS-103 — 2026-12-05
- Stylelint 16 con nueve reglas semánticas objetivas: 1 CSS, 0 warnings, 0 opciones inválidas, 0 parse errors; run `47540902420` SUCCESS.
- tinycss2: 0 errores sintácticos; Nu HTML Checker: 154 info, 0 errores/0 warnings; JS node --check 3/3 PASS.
- La incidencia de captura del primer intento fue corregida; el step ahora falla si no interpreta JSON o detecta warnings/errores.
- UX013-B: CSS semántico automatizado completado; JavaScript mantiene verificación sintáctica y diagnóstico de consola. No se declara ESLint ni lint JS formal. UX013 global sigue abierta por revisión manual de lector de pantalla, frames externos M7 y Beta física.


## Continuidad UX013-B — lint JavaScript (2026-12-05)
- CSS semántico automatizado completado mediante MAN-UX-CSS-103: Stylelint 0 warnings, tinycss2 0 errores, Nu HTML 0 errores/0 warnings.
- JavaScript: `node --check` 3/3 PASS y diagnóstico runtime de consola completado; se inicia MAN-UX-JS-104 para añadir lint estático objetivo y completar la comprobación automatizada.
- Responsive: 149 ejecuciones/0 incidencias; navegación 230/230; axe 28 escaneos/0 violaciones/0 críticos-serios (REVIEW por incomplete). Lector de pantalla y Beta física siguen pendientes.


## Cierre MAN-UX-JS-104 — 2026-12-05
- ESLint 9: `main.js`, `navigation.js`, `image-layout.js`; 3 archivos, 0 errores, 0 warnings y 0 fatales. Run `47541337201` SUCCESS.
- Se declararon como readonly los globals estándar `CSS` y `DOMParser` tras comprobar sus usos; ningún cambio en scripts productivos.
- Stylelint 0 warnings; tinycss2 0 errores; Nu HTML Checker 154 info/0 errores/0 warnings; node --check 3/3 PASS.
- UX013-B queda completada en comprobaciones automatizadas de sintaxis/lint y diagnóstico de consola. UX013 global sigue abierta por lector de pantalla, revisión de frames externos M7 y pruebas Beta en dispositivos reales. No se declara conformidad WCAG global.


## Continuidad UX013-E — detalle de axe incomplete (2026-12-05)
- Axe automatizado mantiene 28 escaneos, 0 violaciones y 0 hallazgos críticos/serios; estado REVIEW por reglas incomplete. Contraste runtime M2/M8/M10/M12 ya se midió por separado; M7 contiene iframe cross-origin.
- Se inicia MAN-UX-A11Y-105 para hacer visible en logs/Markdown el resumen agregado de reglas incomplete, páginas, viewports y nodos, sin descargar el artifact grande ni alterar el criterio REVIEW.
- Lector de pantalla, revisión del iframe externo y pruebas físicas continúan pendientes de Beta.


## Cierre MAN-UX-A11Y-105 — 2026-12-05
- axe reporta 28 escaneos, 0 violaciones, 0 críticas/serias; estado REVIEW. Log agregado de incomplete: color-contrast en M10/M12/M2/M8/editorial-mockup (36 nodos, 390/1366); frame-tested M7 (8 nodos, 390/1366).
- El informe ahora muestra conteo real y reglas/páginas/anchos/nodos; JSON conserva detalle por nodo. La corrección del primer SyntaxError quedó validada.
- Navegación/teclado SUCCESS; responsive run 47541808858 aún en ejecución al registrar.
- UX013-E sigue sin cierre global: requiere lector de pantalla real, revisión del reproductor externo M7 y revisión del prototipo editorial. No declarar conformidad WCAG global.
