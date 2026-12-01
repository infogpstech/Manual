# Plan de implementación UX014 — movimiento reducido en navegación

**Tarea:** MAN-UX-A11Y-093  
**Checkpoint de inicio:** MAN-CP-UX-AUD-096  
**Rama:** `redesign/manual-ux-2026-11-30`

## Objetivo
Respetar `prefers-reduced-motion` en los dos puntos de entrada que solicitan desplazamiento suave.

## Auditoría
- `navigation.js:navigateToHash` es el camino activo en index y M1–M10.
- `main.js:openSection(id)` es una función global sin invocaciones internas encontradas; se conserva por compatibilidad.
- Index carga solo navigation.js. Los módulos cargan main.js antes de navigation.js. Los scripts no compartirán helpers que creen dependencias de carga.

## Respaldos
- main.js blob previo: `6841e7e1c419323160f7952dd81b9f97ebf0c160`.
- navigation.js blob previo: `f53bd7f9faaba5a1ca964a657293b986f7b61295`.

## Cambio delimitado
En ambos puntos, consultar `window.matchMedia("(prefers-reduced-motion: reduce)").matches`:
- `true`: `behavior: "auto"`.
- `false`: `behavior: "smooth"`.

No modificar hash, apertura de paneles, foco, listeners, sidebar, CSS ni contenido HTML.

## Pruebas
1. Comprobar sintaxis de ambos scripts.
2. Simular `matches=true` y confirmar `auto`.
3. Simular `matches=false` y confirmar `smooth`.
4. Comparar contra los blobs de respaldo y confirmar que solo cambian las dos opciones de scroll.
5. Confirmar que openSection permanece definida y global.
6. Browser test de hash, TOC y scroll real pendiente de entorno autorizado.

## Aceptación
Ambos caminos respetan reduced-motion; no se elimina la función global; diff mínimo; sintaxis y pruebas simuladas aprobadas; documentación y checkpoint actualizados.

## Resultado de implementación — 2026-12-01
- main.js:openSection y navigation.js:navigateToHash consultan prefers-reduced-motion.
- Reduce selecciona auto; sin reduce selecciona smooth.
- La función global openSection se conserva.
- Compilación sintáctica V8 de ambos archivos: PASS.
- Simulación de preferencias: reduce → auto; no-preference → smooth: PASS.
- No se ejecutó browser test real; permanece pendiente de entorno autorizado.