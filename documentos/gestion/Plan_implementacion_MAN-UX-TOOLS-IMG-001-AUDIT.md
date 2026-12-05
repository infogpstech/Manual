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


## Resultado de auditoría — 2026-12-03
- `m5_multimetro_digital.svg` se creó en commit 18f5897e9b86a722294870d9f81e062262629f6f como SVG original del proyecto; no contiene recursos externos ni marca/modelo. La fotografía image13 de Parte I se descartó por marca de agua. La preocupación por licencia de tercero queda resuelta.
- La image8.jpeg de Parte V (SHA-256 f6896c91b8224a4e9dad924b1c06cd9944c7d08ac5ff46747bdedf1c72f420f5) muestra una caja de fusibles/conector y cables; no es un esquema de relé. El contexto fuente es M7 bomba/fusilera. La matriz 006D ya la asigna a M7; se mantiene pendiente de validación OEM y derechos, sin publicar como conexión universal.
- MAN-UX-TOOLS-IMG-001 COMPLETADA: QA responsive M5 PASS, asset multímetro original y sin imagen de relé en M5.
