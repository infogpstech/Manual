# Plan — MAN-CORR-C11
- Fecha: 2026-12-08. Fase 3 — M12 Dashcam JC371.
- Rama: `redesign/manual-ux-2026-11-30`.
- Auditoría: `Auditoria_MAN-CORR-C11.md`. Checkpoint de inicio: MAN-CP-MAN-CORR-C11-INICIO-164.

## Secuencia
1. Reordenar encabezados 01–06 y mover tabla de parámetros bajo sección 03.
2. Reconstruir tabla LED con cuatro grupos semánticos y patrones cromáticos fuente.
3. Retirar marcadores duplicados de pasos 1–3.
4. Agrupar pares de imágenes de pasos 1 y 3 en grid responsive.
5. Reunir la ilustración de la unidad y una sola captura celular; añadir marco, alt/captions y límite de 340 px.
6. Mover 4.7 después de 4.6.
7. Ejecutar Chromium 390/768/1366, HTML5/CSS y revisar capturas.

## Aceptación
Encabezados y tabla en secuencia; LED rojo/verde/azul/blanco; cero marcadores duplicados; pares horizontales en tablet/escritorio y verticales en móvil; una captura celular sin OCR ni upscale; 4.7 tras 4.6; cero overflow, imágenes rotas, alt ausentes o errores.


## Ajuste de QA tras primera ejecución
El primer recorrido pasó todos los criterios de orden, responsive, duplicación, figura celular, imágenes/alt y overflow. Falló solo la consulta del test que buscaba aria-label en el elemento table, aunque está correctamente en el div contenedor. Selector corregido; repetir Chromium.


## Ajuste de legibilidad móvil
La inspección de la captura móvil detectó compresión excesiva de la tabla LED. Añadir `min-width:760px` al table dentro del contenedor `overflow-x:auto`; verificar scroll interno en 390/768 y ausencia de overflow de documento. La tabla debe ocupar 760 px en escritorio.


## Ajustes de accesibilidad
- Secciones principales 01–06 usan h2; subsecciones 4.1/4.7 h3.
- Caption del marco telefónico en #f9fafb sobre fondo oscuro.
- Patrones LED decorativos usan aria-hidden=true, sin aria-label en span genérico; tabla aporta color y estado textual.
- Verde ajustado a #15803d.
- Repetir axe-core y QA Chromium tras commit.


## Verificación específica de scroll
El reporte de estructura debe incluir ledTableWidth, ledWrapperWidth y ledScrollable; exigir table ≥760 px y scroll interno en 390/768. Repetir QA después de corregir el reporte.
