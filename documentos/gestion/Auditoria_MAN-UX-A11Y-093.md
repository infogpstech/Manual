# Auditoría MAN-UX-A11Y-093 — desplazamiento y prefers-reduced-motion

Fecha: 2026-12-04  
Rama: `redesign/manual-ux-2026-11-30`  
HEAD auditado: `25ef64c09a2d075ac96ead31b59f8ca49ae2a429`

## Alcance
Validar en Chromium el comportamiento de desplazamiento de los dos puntos de entrada existentes, sin modificar la lógica de producción:
- `assets/js/main.js`, función global `openSection(id)`.
- `assets/js/navigation.js`, función `navigateToHash(moveFocus)`.

## Hallazgos
1. Ambos puntos de entrada consultan `window.matchMedia("(prefers-reduced-motion: reduce)")`.
2. Ambos seleccionan `behavior: "auto"` cuando el usuario solicita movimiento reducido y `"smooth"` cuando no existe esa preferencia.
3. La función global `openSection(id)` se conserva por compatibilidad; no se encontraron invocaciones internas, pero no se descartan consumidores externos.
4. `scripts/qa/navigation-manual.cjs` cubre navegación, hash, foco, teclado, retorno y errores de carga, pero no verifica explícitamente la preferencia de movimiento ni el argumento enviado a `scrollIntoView`.
5. `.github/workflows/qa-visual-manual.yml` ejecuta la suite Chromium de navegación en cada push que modifica el script; permite validar el nuevo caso en Actions.

## Riesgos y límites
- Una prueba que no intercepte `scrollIntoView` no demuestra qué comportamiento fue solicitado al navegador.
- La instrumentación debe registrar los argumentos y delegar la llamada original, sin alterar el comportamiento de la página.
- La prueba automatizada no sustituye la comprobación subjetiva de movimiento ni la evaluación manual con tecnologías de asistencia.

## Resultado de auditoría
- Código de producción: implementación existente y coherente en ambos puntos de entrada.
- Brecha confirmada: falta cobertura automatizada específica de `reduce` y `no-preference`.
- No se modifica producción en esta fase.


## Diagnóstico de la primera ejecución Chromium (run 47428754043)
- Navegación: 187/191 comprobaciones PASS; 4 fallos identificados.
- Tres fallos eran aserciones históricas del propio harness: M1 ya expone un único enlace `#inicio-modulo` después de normalizar la navegación; M11/M12 usan «Volver al índice principal» con «índice» en minúscula. El HTML y el destino `../index.html` son correctos.
- El caso `no-preference` leyó la primera llamada capturada durante la carga, sin aislar una nueva invocación del listener `hashchange`. Se corrige el harness para verificar primero el estado real de `matchMedia`, limpiar el registro y disparar un evento de hash controlado antes de evaluar `scrollIntoView`.
- Reduce pasó para ambos puntos de entrada; `openSection` también pasó en no-preference. No se identifica fallo en código de producción.
- Respaldo exacto del harness antes de esta iteración: blob `1be33b9d815aed3e3599aa0932afb6f78878561e`; el respaldo inicial sigue siendo `2cb393b66e6e3906e1e3182777e265014708c83c`.
- Revisión y QA repetidos pendientes; producción permanece sin cambios.


## Segunda ejecución Chromium — aislamiento de navegación (run 47429150097)
- Navegación: 190/191 PASS. Las cuatro comprobaciones previas de la iteración anterior ya pasan; los cuatro escenarios de movimiento se ejecutan y tres validan correctamente.
- Único fallo: el segundo `page.goto` reutilizó exactamente la misma URL y Playwright no entregó un objeto Response en esa navegación; el evento `hashchange` sí registró `behavior: smooth` y `matchMedia` confirmó no-preference. No es un fallo de producción.
- Se diferencia la URL de cada modo mediante un query string de prueba para obtener respuesta HTTP independiente, manteniendo el mismo documento y hash.
- Respaldo exacto del harness antes de esta iteración: blob `35282b2de1513cbc410c02ba48a4e151d02b6924`. Producción intacta; rerun pendiente.


## Cierre y resultados finales (2026-12-04)
- Code Review favorable: solo se modifica `scripts/qa/navigation-manual.cjs`; el hook de prueba registra `behavior`/`block` y delega la llamada nativa. No se modifican `main.js`, `navigation.js` ni archivos productivos.
- Se corrigieron tres aserciones antiguas del harness (conteo M1 y capitalización de M11/M12) y se aisló la respuesta HTTP por modo de movimiento.
- QA final run `47429477778`: navegación/teclado 191/191 PASS, incluidas las cuatro pruebas reduce/no-preference; responsive 84/84 PASS, 0 incidencias; axe 26 escaneos, 0 violaciones/0 fatales. Axe mantiene estado REVIEW por incomplete en M2/M7/M8/M10/M12, sin relación con esta tarea.
- GitHub Pages run `47429475369`: build SUCCESS y deploy SUCCESS.
- Resultado: MAN-UX-A11Y-093 COMPLETADA. No se modifica código de producción.
