# Plan de implementación — MAN-CORR-A03

- **Fase:** 1 — UX y diseño responsive.
- **Fecha:** 2026-12-07.
- **Rama:** redesign/manual-ux-2026-11-30.
- **Checkpoint de inicio:** MAN-CP-MAN-CORR-A03-INICIO-119.

## Objetivo
Hacer legible la tabla eléctrica de tres columnas en M1 mediante scroll interno real y condicionar los avisos de desplazamiento al overflow medido.

## Secuencia
1. Crear respaldos exactos de modulos/modulo1.html, assets/css/style.css y assets/js/main.js; no versionarlos.
2. Agregar .table-scroll--wide al wrapper de tabla eléctrica M1, sin alterar tabla, texto, orden ni glosario.
3. Cambiar CSS de hints: ocultos por defecto, visibles solo con .is-visible.
4. Añadir helper común en main.js que compare scrollWidth y clientWidth, sin tolerancia adicional; actualizar al cargar, resize, ResizeObserver y apertura de acordeones/hash.
5. Comparar contra respaldos y revisar diff de los tres archivos. **PASS.**
6. Code Review: paneles ocultos, cambio de tamaño, hints huérfanos, tablas sin overflow, M8/M10/M11, ausencia de listeners duplicados. **PASS estático.**
7. Previsualizar 320, 390, 575, 576, 700, 768, 851, 915 y 1366 px. **Mockup PASS en todos los tamaños.**
8. Actualizar auditoría, tarea, changelog y checkpoint en commit; limpiar respaldos.

## Resultado de previsualización
- Playwright 1.57.0 / Chromium 144.0.7559.96, mockup con estructura de módulo, sidebar desktop, contenedor responsive, tabla eléctrica wide y glosario.
- Viewports 320/390/575/576/700/768/851/915/1366: hint eléctrico visible solo cuando overflow real; hint glosario oculto; documentElement.scrollWidth igual al viewport.
- Fallback MutationObserver sin ResizeObserver: apertura de panel y cambios de viewport actualizan el hint correctamente.
- Captura 390 px inspeccionada; la validación del sitio completo queda pendiente por falta de red.

## Aceptación
- M1 tabla eléctrica conserva legibilidad y scroll interno a 320/390.
- Hint solo visible con overflow medido.
- Glosario no muestra hint si no desborda.
- M8/M10/M11 conservan hint cuando realmente lo necesitan.
- No se altera contenido técnico ni accesibilidad de las regiones.

## Siguiente tarea
MAN-CORR-A04 — alineación del propósito y economía editorial M1.
