# Plan de implementación — MAN-CORR-A02

- **Fase:** 1 — UX y diseño responsive.
- **Fecha:** 2026-12-07.
- **Rama:** `redesign/manual-ux-2026-11-30`.
- **Checkpoint inicio:** MAN-CP-MAN-CORR-A02-INICIO-114.

## Objetivo
Evitar que los destinos de navegación interna queden debajo del control sticky «Contenido» en pantallas de hasta 850 px, manteniendo intactos el control, el índice, el comportamiento de escritorio y la navegación accesible.

## Estado
- Regla CSS implementada y comparada con el respaldo.
- Code Review estático PASS.
- Inspección visual real pendiente por falta de navegador en el entorno de edición; no marcar aceptación visual hasta verificarla.

## Ejecución
1. Auditar el CSS, JS y estructura de módulos. Hecho; causa identificada como offset de desplazamiento insuficiente.
2. Crear respaldo exacto de `assets/css/style.css` inmediatamente antes de modificarlo; conservarlo fuera del repositorio versionado. **Hecho:** SHA del respaldo `1f0e46677acdb6e7dc0b67785c6d57c8e278d8d7`.
3. Añadir una regla responsive única con `scroll-margin-top:3.5rem` a encabezado del módulo, destinos internos de `main` y botones accordion. **Hecho.**
4. Comparar el archivo contra el respaldo y confirmar que solo se agregó esa regla. **PASS.**
5. Code Review de selectores, breakpoint, cobertura de targets y ausencia de efectos sobre portada/escritorio. **PASS estático.**
6. Inspección manual focalizada en 360×800, 390×844, 768×1024 y 1366×900. **Pendiente:** no hay navegador/previsualizador disponible; no se declara PASS visual.
7. Actualizar tarea, auditoría, changelog y checkpoint; limpiar respaldo temporal y registrar commit. **En curso.**

## Resultado de previsualización
- Mockup local con la estructura y reglas CSS relevantes del módulo: Chromium 144.0.7559.96 y Playwright 1.57.0.
- Viewports: 360×800, 390×844, 768×1024 y 1366×900.
- Targets probados: botón accordion con ID, panel con ID y encabezado con ID. En móvil/tablet el destino queda en y=72.2 px y el borde inferior del botón sticky en y=56.4 px; no hay intersección. En 1366 px el botón no se muestra y no hay intersección.
- Capturas revisadas visualmente en 390×844 y 768×1024. Mockup, no render de la página completa.

## Aceptación
- En 360/390/768 px, encabezado y target seleccionado quedan por debajo del control sticky.
- En 1366 px no hay cambios.
- No se altera `assets/js/navigation.js`, hash, popstate, foco ni apertura de acordeones.
- Diff aislado, sin reglas duplicadas.
- Limitaciones de previsualización se declaran sin simular una prueba.

## Siguiente tarea
MAN-CORR-A01 — sincronizar navegación activa con scroll, con auditoría y checkpoint independientes.
