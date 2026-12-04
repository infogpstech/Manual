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
