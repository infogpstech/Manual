# Plan MAN-UX-A11Y-093 — prueba runtime de movimiento reducido

Fecha: 2026-12-04  
Rama: `redesign/manual-ux-2026-11-30`

## Fase 1 — Auditoría
- Revisar `main.js`, `navigation.js`, harness de navegación y workflow Chromium.
- Confirmar los dos puntos de entrada y el estado actual de la suite.
- Estado: completada; auditoría `Auditoria_MAN-UX-A11Y-093.md`.

## Fase 2 — QA específico
- Crear un respaldo exacto no versionado de `scripts/qa/navigation-manual.cjs`.
- Instrumentar `Element.prototype.scrollIntoView` en el contexto de prueba, registrar opciones y delegar la implementación nativa.
- Probar `navigateToHash` y `openSection` con `reducedMotion: reduce`; ambos deben enviar `behavior: auto`.
- Probar ambos puntos con `reducedMotion: no-preference`; ambos deben enviar `behavior: smooth`.
- No modificar `main.js`, `navigation.js`, CSS ni el contenido del manual.

## Fase 3 — Comparación, revisión y pruebas
- Comparar el harness contra el respaldo y confirmar que solo se añade cobertura del comportamiento.
- Revisar aislamiento de la instrumentación, sincronización, selectores y resultados.
- Ejecutar workflow Chromium completo: responsive, navegación/teclado y axe-core.
- Revisar los informes axe e incomplete; SUCCESS no implica cero hallazgos.

## Fase 4 — Cierre
- Actualizar tarea, auditoría, changelog y checkpoint con SHA, resultados y pendientes.
- Eliminar respaldos temporales no versionados.
- Continuar con el siguiente pendiente priorizado.


## Iteración tras primera ejecución (2026-12-04)
- Run `47428754043` detectó 4 aserciones fallidas: tres expectativas antiguas del harness (un enlace M1 y capitalización del texto M11/M12) y una captura no aislada para no-preference.
- Corregir únicamente las expectativas para que reflejen el DOM vigente y aislar la prueba de navegación mediante `hashchange`, verificando el estado efectivo de `matchMedia` antes de medir.
- Repetir comparación, Code Review y workflow completo.


## Iteración de aislamiento HTTP (2026-12-04)
- Run `47429150097`: navegación 190/191 PASS. El único fallo es que el segundo `page.goto` a la misma URL no entrega Response, aunque el comportamiento `smooth` se verificó correctamente.
- Añadir query string distintivo por modo (`?motion=reduce` / `?motion=no-preference`) para que cada navegación sea independiente y el estado HTTP verificable.
- Repetir workflow completo y revisar todos los informes.


## Cierre (2026-12-04)
- Harness comparado contra respaldo; cambio limitado a instrumentación de scrollIntoView, cuatro casos de preferencia y normalización de tres aserciones obsoletas detectadas en la primera ejecución.
- Code Review favorable; `main.js` y `navigation.js` permanecen sin cambios.
- Run `47429477778`: navegación 191/191 PASS; responsive 84 ejecuciones PASS/0 incidencias; axe 26 escaneos/0 violaciones/0 fatales. Incomplete en M2/M7/M8/M10/M12 mantiene el estado global REVIEW, sin bloquear esta tarea.
- Pages `47429475369`: build y deploy SUCCESS.
- Estado: COMPLETADA.
