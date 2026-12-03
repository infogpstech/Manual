# Tareas activas — continuación 15

## MAN-UX110/111-M3-CHROMIUM-01 — completar maqueta visual y validación de composición
- Fecha: 2026-12-03.
- Estado: AUDITORÍA COMPLETADA; IMPLEMENTACIÓN EN CURSO.
- Rama: `redesign/manual-ux-2026-11-30`.
- Contexto: MAN-UX110/111 está implementada en M3 y QA responsive previo pasó, pero la revisión visual global M1–M10 sigue abierta. El mockup M3 existe en `documentos/gestion/mockups/mockup_editorial_m3.html`.
- Hallazgos confirmados comparando `modulos/modulo3.html` con el mockup:
  1. Producción M3 contiene 36 elementos `img`; el mockup contiene 33.
  2. El mockup omite los tres avisos visuales de producción (seguridad crítica en preparación; aviso de formulario Tracklink; aviso de registro de anomalías en inspección interior) y sus iconos.
  3. El mockup no define el patrón `.warning-box` ni comprueba tamaño/alineación de los iconos de advertencia.
  4. QA Chromium existente captura mockups M1–M10 en 360/390/768/1366 px, pero solo comprueba HTTP, overflow, imágenes rotas, alt y errores JS; no comprueba la correspondencia de avisos ni la alineación de tarjetas de procedimiento M3.
- Alcance de implementación: completar los tres avisos faltantes en el mockup con su texto fuente, añadir estilos compactos consistentes y ampliar QA Chromium con aserciones específicas M3 (36 imágenes, 3 avisos, iconos 34×34, asociación texto/imagen, alineación responsive y ausencia de overflow).
- No modificar contenido productivo M3 ni procedimientos técnicos en esta tarea.
- Respaldo exacto previo: pendiente de crear antes de editar el mockup y script.
- Validación: ejecutar workflow `qa-visual-manual.yml`; revisar capturas M3 móvil/escritorio y reporte; corregir fallos confirmados.
- Beta: crear lista separada de pruebas posteriores al despliegue. Beta con usuarios no bloquea esta tarea ni la siguiente.
- Siguiente tras cierre: continuar revisión visual Chromium de los mockups M1–M10 y después MAN-UX114/117 global.

### Implementación — MAN-UX110/111-M3-CHROMIUM-01
- Respaldo exacto del mockup anterior: blob `9ef3300ff7271484a02cf74a49802178416ff783`.
- Respaldo exacto del script QA anterior: blob `2481e380c1c0eaf5accbfb59e269f936154ab53f`.
- Mockup actualizado: incorpora los tres avisos presentes en producción M3 y sus iconos decorativos marcados `aria-hidden=true`; ahora representa 36 imágenes y 3 avisos.
- Se añadió estilo de aviso compacto con icono de 34×34 px, texto alineado a la izquierda y distribución flexible.
- QA Chromium ampliado para verificar conteo de imágenes/avisos, carga de iconos, dimensiones, alineación de avisos, centrado de medios y composición de tarjetas a 360/390/768/1366.
- Se ajustó la regla de alt del QA: las imágenes con `alt=""` se aceptan como decorativas solo cuando llevan `aria-hidden=true` o `role=presentation`.
- No se modificó el HTML productivo M3.
- Workflow Chromium pendiente de ejecución y revisión de capturas.

### Diagnóstico QA Chromium — MAN-UX110/111-M3-CHROMIUM-01
- Run `47102387912`: axe-core SUCCESS; navegación/teclado SUCCESS; Pages build/deploy run `47102385636` SUCCESS.
- Chromium responsive produjo 63 ejecuciones; M3 mostró 36/36 imágenes cargadas, 0 imágenes rotas, 0 alt ausentes, 3/3 avisos con iconos 34×34 y sin overflow en 360/390/768/1366.
- El único fallo fueron falsos positivos del assert de centrado: dos iconos inline `.remote-control-icon` dentro de una leyenda se evaluaban como imágenes de figura independientes. La captura confirma que su alineación inline es intencional.
- Corrección de QA: excluir `.remote-control-icon` y `.warning-icon` del control de centrado de figuras; conservar su verificación propia.
- Respaldo del script antes de esta iteración: `3bd2335760588748a88a5a5c735df9820f6fd8ef`.
- Capturas Chromium M3 móvil/escritorio inspeccionadas; distribución y avisos se visualizan sin overflow.
- Repetir workflow completo para aprobar el cambio de QA.

### Cierre MAN-UX110/111-M3-CHROMIUM-01 — 2026-12-03
- Estado: COMPLETADA.
- Commit de implementación: 76aa17974c84425e8a79d4d11fba68e690365d4a.
- QA final: run 47103048251 SUCCESS en los tres jobs (Chromium responsive, navegación/teclado y axe-core); Pages run 47103045431 SUCCESS.
- Responsive: 63 ejecuciones, 0 fallos; 40 mockups M1–M10 en 360/390/768/1366, 20 páginas productivas M1–M10 y 3 pruebas adicionales M5.
- M3: 36 imágenes cargadas, 0 rotas, 0 alt ausentes; 3 avisos, iconos 34×34 y sin overflow en cuatro viewports.
- Navegación: 105/105 PASS. axe: 22 escaneos, 0 violaciones; estado REVIEW por iframes M7 y contraste incompleto M10 móvil, sin hallazgos confirmados.
- Capturas de mockups M1–M10 móvil/escritorio y M3 productivo inspeccionadas en Chromium.
- MAN-UX110/111: piloto y validación visual global completados. Beta posterior al despliegue permanece en Pruebas_Beta_Manual.md y no bloquea.



### Cierre MAN-UX-AUD-128-M5-COAXIAL-FIGURE-01 — 2026-12-03
- Estado: COMPLETADA.
- Commit de implementación productiva: 708a80b1c80b12c096aa446690338fdb9e354862.
- Commit de mockup/QA: b212d4235b010193bb72d89ed4d2509634afdebf.
- QA Chromium run 47107004183 SUCCESS: responsive 63 ejecuciones/0 fallos, axe-core SUCCESS y navegación/teclado SUCCESS.
- M5 mockup: 28 imágenes, 0 rotas, 0 alt ausentes, sin overflow en 360/390/768/1366.
- M5 productivo: figura única cargada con alt y pie a 390/1366; sin overflow. Capturas del mockup móvil 390 y escritorio 1366 inspeccionadas; diagrama legible.
- Artefacto visual: 15718637957. No se modifican instrucciones técnicas ni se importan métodos de medición/voltaje sin validación OEM.
- Beta post-despliegue permanece en Pruebas_Beta_Manual.md y no bloquea.
