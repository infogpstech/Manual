# Plan — MAN-UX-DASHCAM-ALT-011

Fecha: 2026-12-04  
Rama: `redesign/manual-ux-2026-11-30`

1. Auditar M12 y recuperar texto DOCX/PDF y medios fuente: completado.
2. Respaldar exactamente `modulos/modulo12.html`: blob `ee311e8ac661061c3700653f7f47529b6123284d`.
3. Eliminar la segunda referencia consecutiva al duplicado exacto image27/image29.
4. Corregir el alt de la imagen de carretera y el alt del diagrama de indicadores LED.
5. Retirar la cadena OCR «XC4000-07405Live VideoG4 Jing Gang Ao Gao Su» que no pertenece al párrafo DOCX; conservar el texto original de comunicación celular.
6. Comparar el archivo editado contra el respaldo; verificar que no haya cambios fuera del bloque.
7. Code Review estático: HTML balanceado, IDs únicos, referencias existentes, alt presentes y texto fuente conservado.
8. Ejecutar QA Chromium responsive/axe/navegación y Pages; documentar límites de derechos/procedencia y Beta.
