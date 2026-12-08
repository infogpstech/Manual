# Plan de implementación — MAN-CORR-A01

- **Fase:** 1 — UX y diseño responsive.
- **Fecha:** 2026-12-07.
- **Rama:** `redesign/manual-ux-2026-11-30`.
- **Checkpoint de inicio:** MAN-CP-MAN-CORR-A01-INICIO-117.

## Objetivo
Mantener el enlace activo del índice lateral sincronizado con la sección visible, tanto al desplazarse manualmente como al navegar por hash.

## Secuencia
1. Crear respaldo exacto de `assets/js/navigation.js`; no versionarlo.
2. Construir mapa de enlaces del módulo actual filtrando por pathname.
3. Resolver IDs y observar destinos reales; excluir IDs inexistentes y enlaces de otros módulos.
4. Implementar `IntersectionObserver` con zona de activación debajo del control sticky; seleccionar el destino visible más próximo al inicio de esa zona.
5. Implementar fallback pasivo con `requestAnimationFrame` solo para navegadores sin IntersectionObserver.
6. Mantener `updateActiveLink()` para hash/popstate y centralizar la asignación única de `aria-current`.
7. Comparar con respaldo; Code Review de ciclo de vida del observador, elementos ocultos, IDs repetidos, M3 subenlaces y navegación de historial.
8. Previsualización focalizada de scroll manual y navegación por hash en viewport móvil y escritorio. No ejecutar suites automatizadas.
9. Actualizar auditoría, tarea, changelog y checkpoint en el commit; limpiar respaldo temporal.

## Aceptación
- Un solo enlace activo.
- El activo corresponde al destino visible.
- Los enlaces de otros módulos no reciben estado.
- Los subenlaces M3 se actualizan.
- No se modifica el hash durante scroll.
- Hashchange/popstate y navegación por TOC conservan su funcionamiento.

## Siguiente tarea
MAN-CORR-A03 — mejorar legibilidad y desplazamiento de la tabla eléctrica M1.
