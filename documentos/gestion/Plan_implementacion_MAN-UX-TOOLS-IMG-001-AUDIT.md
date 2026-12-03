# Plan de auditoría — MAN-UX-TOOLS-IMG-001 — M5 herramientas

Fecha: 2026-12-03  
Rama: redesign/manual-ux-2026-11-30

## Estado inicial
QA visual responsive M5 completado en Chromium run 47125309976: 67/67 PASS; imágenes cargan, alt presentes, sin overflow ni errores JS/consola.

## Preguntas pendientes
1. Identificar el asset exacto de relay image8 en M5 y cotejarlo con el diagrama de relé de M7; no asumir que son equivalentes.
2. Verificar procedencia/licencia de m5_multimetro_digital.svg mediante metadatos, comentarios SVG, historial Git y registros de assets.
3. Revisar si los nuevos documentos fuente Dashcam JC371 Manual v2 y GPS Tracker ST aportan evidencia relevante; no atribuirles contenido no leído.

## Procedimiento
- Inspeccionar HTML M5/M7 y rutas de assets.
- Consultar historial de commits de los assets y documentación de licencias.
- Comparar contenido visual y contexto de uso de relay image8 y el diagrama M7.
- Documentar fuente, autoría/licencia y decisión; si no hay evidencia, mantener asset sin modificar y dejar la atribución como pendiente.

## Restricciones
No modificar M5/M7 ni reemplazar imágenes sin evidencia verificable. main permanece protegido.
