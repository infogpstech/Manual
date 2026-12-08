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
5. Implementar fallback pasivo con `requestAnimationFrame` solo para navegadores sin IntersectionObserver. **Hecho.**
6. Mantener `updateActiveLink()` para hash/popstate y centralizar la asignación única de `aria-current`.
7. Comparar con respaldo; Code Review de ciclo de vida del observador, elementos ocultos, IDs repetidos, M3 subenlaces y navegación de historial. **Comparación PASS; Code Review estático PASS.**
8. Previsualización focalizada de scroll manual y navegación por hash en viewport móvil y escritorio. **Mockup PASS en tres viewports; fallback probado en dos.**
9. Actualizar auditoría, tarea, changelog y checkpoint en el commit; limpiar respaldo temporal. **En curso.**

## Resultado de previsualización
- Playwright 1.57.0 / Chromium 144.0.7559.96; mockup con enlaces del módulo actual, dos acordeones, subencabezado M3 y un enlace homónimo de otro módulo.
- Scroll manual en 390×844, 768×1024 y 1366×900: el enlace correcto se activa para cada destino; el enlace de otro módulo no se activa; solo un `aria-current` presente; hash no cambia.
- Fallback sin IntersectionObserver: 390×844 y 1366×900 PASS.
- Inspección visual de capturas mockup móvil/escritorio realizada. La página completa del repositorio no pudo cargarse por restricción de red; la integración real queda pendiente.

## Aceptación
- Un solo enlace activo.
- El activo corresponde al destino visible.
- Los enlaces de otros módulos no reciben estado.
- Los subenlaces M3 se actualizan.
- No se modifica el hash durante scroll.
- Hashchange/popstate y navegación por TOC conservan su funcionamiento.

## Siguiente tarea
MAN-CORR-A03 — mejorar legibilidad y desplazamiento de la tabla eléctrica M1.
