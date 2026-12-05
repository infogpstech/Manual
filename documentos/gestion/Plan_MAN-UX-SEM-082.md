# Plan MAN-UX-SEM-082 — validar ARIA runtime de acordeones

Fecha: 2026-12-04  
Rama: `redesign/manual-ux-2026-11-30`

## Fase 1 — Auditoría
- Revisar M6, M7 y M10; confirmar cantidad de acordeones, IDs y adyacencia.
- Revisar el inicializador de acordeones en `main.js`.
- Estado: completada; auditoría `Auditoria_MAN-UX-SEM-082.md`.

## Fase 2 — QA runtime
- Respaldar `scripts/qa/navigation-manual.cjs` sin versionar la copia.
- En Chromium, recorrer los 17 acordeones de M6/M7/M10.
- Comprobar `type=button`, ID único, `aria-controls` correcto y estado inicial.
- Pulsar cada botón, verificar apertura/aria-expanded y volver al estado inicial.
- No modificar HTML, JS productivo ni CSS.

## Fase 3 — Revisión y cierre
- Comparar diff, ejecutar navegación, responsive y axe-core.
- Actualizar tarea, auditoría, checkpoint y changelog con resultados.


## Implementación Playwright (2026-12-04)
- Añadido un caso por módulo M6/M7/M10, con 7/5/5 acordeones esperados.
- Cada acordeón se activa y vuelve a su estado original; se verifican 17 relaciones y estados ARIA.
- Respaldo: blob `3e8a9f46013460b669b8c819b75c7e195d293519`. Comparación y QA pendientes.


## Cierre (2026-12-04)
- Respaldo exacto: blob `3e8a9f46013460b669b8c819b75c7e195d293519`. Diff limitado al harness y revisión estática favorable.
- Run `47431552425`: navegación 200/200 PASS; M6/M7/M10 validan 17 relaciones y transiciones ARIA; responsive 84/84 PASS, 0 incidencias; axe 26 escaneos, 0 violaciones/0 fatales, incomplete en M2/M7/M8/M10/M12.
- Estado: COMPLETADA, sin cambios de producción.
