# Plan MAN-ELECTRICAL-CONTENT-102 — M3 §3.1.3 / validación de figura fuente

1. Recuperar exclusivamente `word/media/image16.png` desde `Manual Borrador_parte II.docx` usando extracción selectiva o un artefacto ligero.
2. Verificar SHA-256 y dimensiones del archivo recuperado frente a la referencia `61bbbe5d18d6e31b8d20f9fed98c3b05b566862716d0fbc34e9e651282433cad` y 1,751,641 bytes.
3. Comparar visualmente la figura original con `assets/images/m3_aseguramiento_area_trabajo.webp` (blob `1d18362f106989747527ef2bc2da527ad0391a1b`).
4. Comprobar que los cinco criterios de M3 reflejan el contenido de la figura sin omisiones, alteraciones ni elementos añadidos.
5. Si existe diferencia confirmada, abrir tarea atómica, respaldar M3 y el recurso afectado y corregir solo la discrepancia. Si coincide, actualizar matriz/Beta y cerrar la validación visual.
6. No descargar el artefacto completo de 181,774,337 bytes ni recrear la figura. No declarar revisión visual hasta inspeccionar los dos archivos reales.

Estado inicial: metadatos y texto cotejados; extracción binaria selectiva y comparación visual pendientes.
