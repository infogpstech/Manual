# Auditoría MAN-UX-PERF-083 — controles durante carga lenta del TOC

Fecha: 2026-12-04  
Rama: `redesign/manual-ux-2026-11-30`  
HEAD auditado: `147aced9704e43976d289f1f09aa04ef3403c6e8`

## Hallazgos
1. `navigation.js` registra los listeners de toggle, clic del TOC, Escape, foco y resize antes de invocar `loadTOC()`.
2. `openMenu()` y `closeMenu()` no dependen de que la búsqueda esté habilitada; durante la carga, el foco inicial pasa al primer enlace del sidebar porque el input sigue disabled.
3. `loadTOC()` crea los 12 grupos antes de resolver los fetch y agrega el contenido de cada módulo conforme responde; `aria-busy` permanece true hasta completar todos.
4. Cada módulo dispone de timeout de 10 segundos y señal de aborto; un módulo lento puede retrasar el estado final, pero no debería bloquear el panel.
5. El harness ya prueba una ruta fallida y el aviso `role=status`, pero no mide apertura/cierre del menú mientras un fetch sigue pendiente.

## Alcance autorizado
- Añadir únicamente un caso Playwright al harness `scripts/qa/navigation-manual.cjs`.
- Retrasar la respuesta de un módulo (2.5 s, inferior al timeout) y verificar que el drawer abre/cierra con Escape mientras `aria-busy=true`.
- Confirmar que la carga termina, los 12 grupos quedan disponibles y no aparece aviso de error.
- Conservar la prueba existente de ruta fallida.
- No modificar `navigation.js`, estilos ni contenido productivo.

## Resultado
Auditoría completada; medición runtime real pendiente.


## Implementación del harness (2026-12-04)
- Respaldo exacto no versionado del harness: blob `5d5996e694f2483b3827568ac5205533270c8105`.
- Se añade una prueba Chromium que retrasa el fetch de M12 durante 2.5 s y verifica el estado `aria-busy`, apertura del drawer, cierre con Escape, restauración de foco y finalización de los 12 grupos sin avisos.
- Se conserva la prueba existente de ruta fallida/ `role=status` y las pruebas reduced-motion.
- Solo se modifica el harness; Code Review y QA completos pendientes.
