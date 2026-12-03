# Tareas activas — continuación 21

Repositorio: infogpstech/Manual  
Rama de trabajo: redesign/manual-ux-2026-11-30  
Rama base protegida: main (NO MODIFICAR).

## Cierres — 2026-12-03
- MAN-UX-IMG-FLOW-003: COMPLETADA; 120 contextos imagen/texto revisados; cero gaps negativos/solapamientos; sin cambios JS/CSS.
- MAN-UX-STRUCTURE-004: COMPLETADA; estructura M1–M10 y glosario M10 §10.4; Chromium navigation 105/105 PASS.
- MAN-UX-NUMBERING-001: COMPLETADA; H1 1–10 y prefijos de acordeones correctos; deep links M1–M10 PASS.
- MAN-UX-SIDEBAR-INTRO-001: COMPLETADA; introducción del sidebar justificada en escritorio y drawer móvil.

## MAN-UX-NAV-INDEX-001 — prueba de retorno al índice en escritorio
- Estado: COMPLETADA. Chromium navigation run 47120405152: 110/110 PASS; retorno desktop desde M1 al índice con sidebar visible, TOC 10 grupos/60 enlaces, sin overflow ni errores JS.
- La suite existente valida índice 360/1366, TOC, deep links M1–M10, retorno móvil, teclado y paginación (105/105 PASS).
- Falta una aserción específica: abrir un módulo desde el TOC en viewport 1366, volver al índice y comprobar sidebar visible, TOC cargado y sin pérdida de estado.
- Próximo paso: respaldar scripts/qa/navigation-manual.cjs, añadir el caso Playwright sin tocar código productivo y dejar que el push active el workflow QA.
- Aceptación: prueba desktop PASS, sin errores JS, TOC 10 grupos, sidebar visible y enlace de retorno funcional.

## Pendientes independientes
- MAN-UX-RECEPTION-012: lector de pantalla pendiente; QA responsive/teclado ya PASS.
- M7: comprobar reproducción de cuatro iframes externos después del despliegue.
- MAN-UX-SAFETY-011/P0: espera documentación OEM/aprobación técnica; no bloquea trabajo de navegación.


### MAN-UX-NAV-INDEX-001 — prueba desktop implementada
- Se añade un caso Playwright que abre M1 desde el TOC a 1366 px, vuelve al índice y comprueba sidebar visible, TOC 10 grupos, enlaces y ausencia de overflow/errores JS.
- Respaldo exacto previo: blob 6fc876b9bd3a50d511445c7ef6483f8e29074a6a.
- Estado: test implementado; workflow Chromium automático pendiente.


### Próxima tarea — MAN-UX-IMG-LOCK-001 — corrección visual M7
- Hallazgo confirmado: M7 §7.2.1 paso 4 contiene la acción «Accione el cierre remoto» sin icono de cierre; M7 §7.2.2 ya tiene icono de apertura. El mockup M7 sí muestra ambos.
- Respaldo exacto M7: blob 1f5a34cc3cefe10ab0b044b89ae8c2e44e1da971.
- Asset original lock: blob 3fddedb439eec12475725e66aa8ce292cfea5b01 (PNG RGBA 385×496); unlock: blob 1ef42c5543ada7d9be67a98716709639e3c96e12.
- Cambio mínimo: insertar el icono lock inline tras «Accione el cierre remoto» con clase remote-control-icon y alt contextual. No cambiar el texto ni el procedimiento.
- QA responsive pendiente tras el cambio.
