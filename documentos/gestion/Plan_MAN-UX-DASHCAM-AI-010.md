# Plan — MAN-UX-DASHCAM-AI-010

Fecha: 2026-12-04  
Rama: `redesign/manual-ux-2026-11-30`

1. Recuperar medios DOCX y mapa de relaciones: completado.
2. Identificar medios cuyo alt incluye advertencia automática de contenido IA: completado.
3. Relacionar cada medio con el asset WebP y línea de M12: completado.
4. Verificar duplicados exactos por SHA-256: completado.
5. Recuperar medios de PDF y manual oficial; inspección ampliada y cotejo fuente↔WebP pendiente.
6. Confirmar exactitud de imágenes relacionadas con OBD2, masa, fusibles, cableado y cámaras adicionales.
7. Revisar alt text y decidir conservar, corregir, sustituir o excluir. Sin cambios de producción hasta finalizar revisión.
8. Respaldo, comparación inversa, Code Review y QA responsive/axe antes de cualquier edición.


## Revisión ampliada y corrección editorial acotada

1. Recuperar los dos artefactos de medios/trazabilidad y revisar visualmente los 33 raster: completado.
2. Inspeccionar individualmente medios con advertencia IA, duplicados, formulario y logotipos: completado.
3. Comparar contra una fuente OEM independiente: bloqueado; no existe en el repositorio y no se pudo consultar externamente. No inferir validez técnica.
4. Corregir únicamente el alt de la ilustración de carretera image27/image29 para identificarla como ilustración, no como captura de video.
5. Mantener sin cambios image9, image13, image14, image15, image23 e image30 hasta validación OEM; no usarlas como autoridad técnica.
6. Respaldo M12 blob `0bc2931355a29cf754bd3b92e165fa17cc261a54`; comparar el diff y ejecutar QA responsive/navegación/axe.
7. Registrar QA y pendientes; no cerrar la validación técnica de medios ni MAN-UX-DASHCAM-PII-012.
