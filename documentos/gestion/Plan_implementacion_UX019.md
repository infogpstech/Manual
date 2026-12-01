# Plan de implementación UX019 — inicialización del TOC sin bloquear controles

**Tarea:** MAN-UX-PERF-083
**Checkpoint de inicio:** MAN-CP-UX-AUD-109
**Rama:** redesign/manual-ux-2026-11-30

## Objetivo
Registrar controles y listeners de navegación antes de esperar cualquier petición de módulos, y cargar el TOC progresivamente.

## Auditoría
- DOMContentLoaded es async y espera Promise.all de los diez módulos antes de registrar listeners.
- Una respuesta lenta bloquea toggle, Escape, cierre exterior, hashchange y popstate.
- No hay timeout individual ni carga progresiva; el aviso role=status se agrega al final.

## Respaldo
- navigation.js blob: cb77a0e197792c854ebfb2bb5fb22ca4f3afa81f

## Diseño
1. Convertir DOMContentLoaded a callback síncrono.
2. Inicializar estado, funciones y todos los listeners antes de iniciar loadTOC().
3. Crear diez grupos placeholder en orden 1–10 y poblar cada uno conforme su fetch resuelva.
4. Usar AbortController y timeout individual de 10 segundos por módulo.
5. Mantener enlaces directos al módulo si falla la carga de su índice; añadir aviso local y resumen role=status.
6. Re-resolver hash/foco cuando el grupo del módulo actual esté listo; al final actualizar estado activo y resumen.
7. Preservar sub-TOC M3, foco accesible, reduced-motion, Escape, toggle y clic exterior.

## Pruebas
- Compilación V8.
- Verificar en el código que todos los listeners se registran antes de la primera llamada fetch.
- Ejecutar harness con fetch pendiente y confirmar que el toggle/listeners ya están registrados.
- Simular una respuesta lenta, una respuesta exitosa y un error/timeout; confirmar carga progresiva y estado por módulo.
- Confirmar el orden de grupos 1–10 y que el grupo actual resuelve hash sin esperar al resto.
- Confirmar role=status y reduced-motion preservados.
- Browser real con red lenta, teclado y fetch fallido pendiente de entorno autorizado.

## Aceptación
El menú funciona mientras se cargan los módulos; un fetch lento/fallido no bloquea los demás grupos; hay timeout y estado visible; orden 1–10 preservado; foco y navegación previos no se regresionan.

## Resultado de implementación — 2026-12-01
- DOMContentLoaded es síncrono; listeners esenciales se registran antes de iniciar loadTOC.
- Se generan diez grupos placeholder ordenados y se rellenan progresivamente.
- Timeout individual 10 s con AbortController/Promise.race; fallos aislados y avisos locales.
- Estado de carga y resumen usan role=status; aria-busy se actualiza.
- Hash/foco del módulo actual se resuelve al completar su grupo; sub-TOC M3, foco y reduced-motion preservados.
- Harness simulado: controles activos con fetch pendiente, menú abre, timeout/error aislados y ocho grupos cargados; PASS.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.


## Code Review — 2026-12-01
- Diff revisado; listeners antes del fetch y carga progresiva confirmados.
- Harness de diez peticiones pendientes y resolución mixta (timeout/error/éxito) aprobado.
- Timeout 10 s, abort, clearTimeout, role=status y aria-busy revisados.
- Code Review favorable. Navegador real con red lenta pendiente.
