# Plan de implementación — MAN-CORR-A02

- **Fase:** 1 — UX y diseño responsive.
- **Fecha:** 2026-12-07.
- **Rama:** `redesign/manual-ux-2026-11-30`.
- **Checkpoint inicio:** MAN-CP-MAN-CORR-A02-INICIO-114.

## Objetivo
Evitar que los destinos de navegación interna queden debajo del control sticky «Contenido» en pantallas de hasta 850 px, manteniendo intactos el control, el índice, el comportamiento de escritorio y la navegación accesible.

## Ejecución
1. Auditar el CSS, JS y estructura de módulos. Hecho; causa identificada como offset de desplazamiento insuficiente.
2. Crear respaldo exacto de `assets/css/style.css` inmediatamente antes de modificarlo; conservarlo fuera del repositorio versionado.
3. Añadir una regla responsive única con `scroll-margin-top:4.5rem` a encabezado del módulo, destinos internos de `main` y botones accordion.
4. Comparar el archivo contra el respaldo y confirmar que solo se agregó esa regla.
5. Code Review de selectores, breakpoint, cobertura de targets y ausencia de efectos sobre portada/escritorio.
6. Inspección manual focalizada en 360×800, 390×844, 768×1024 y 1366×900. Confirmar anclas, acordeones y paneles visibles; el estado visual solo se marca PASS si se inspecciona el navegador.
7. Actualizar tarea, auditoría, changelog y checkpoint; limpiar respaldo temporal y registrar commit.

## Aceptación
- En 360/390/768 px, encabezado y target seleccionado quedan por debajo del control sticky.
- En 1366 px no hay cambios.
- No se altera `assets/js/navigation.js`, hash, popstate, foco ni apertura de acordeones.
- Diff aislado, sin reglas duplicadas.
- Limitaciones de previsualización se declaran sin simular una prueba.

## Siguiente tarea
MAN-CORR-A01 — sincronizar navegación activa con scroll, con auditoría y checkpoint independientes.
