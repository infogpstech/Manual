# Plan — MAN-UX-DASHCAM-AI-010

Fecha: 2026-12-04  
Rama: `redesign/manual-ux-2026-11-30`

1. Recuperar medios DOCX y mapa de relaciones: completado.
2. Identificar medios cuyo alt incluye advertencia automática de contenido IA: completado.
3. Relacionar cada medio con el asset WebP y línea de M12: completado.
4. Verificar duplicados exactos por SHA-256: completado.
5. Recuperar medios de PDF y cotejar fuente↔WebP: completado. El manual OEM independiente no está disponible en el paquete actual.
6. Confirmar exactitud de imágenes relacionadas con OBD2, masa, fusibles, cableado y cámaras adicionales.
7. Revisar alt text y decidir conservar, corregir, sustituir o excluir: corrección de alt de la ilustración de carretera completada.
8. Respaldo, comparación inversa, Code Review y QA responsive/axe: completados para la corrección editorial.


## Revisión ampliada y corrección editorial acotada

1. Recuperar los dos artefactos de medios/trazabilidad y revisar visualmente los 33 raster: completado.
2. Inspeccionar individualmente medios con advertencia IA, duplicados, formulario y logotipos: completado.
3. Comparar contra una fuente OEM independiente: pendiente externo; no existe en el paquete actual. No inferir validez técnica.
4. Corregir únicamente el alt de la ilustración de carretera image27/image29: completado en MAN-UX-DASHCAM-ALT-011.
5. Mantener sin cambios image9, image13, image14, image15, image23 e image30 hasta validación OEM; no usarlas como autoridad técnica.
6. Respaldo M12 blob `0bc2931355a29cf754bd3b92e165fa17cc261a54`; comparar el diff y ejecutar QA responsive/navegación/axe.
7. Registrar QA; auditoría interna completada. Mantener la validación OEM/procedencia como seguimiento externo.


## Cierre de corrección editorial (2026-12-04)

- Comparación y Code Review favorables; el cambio de producción se limita al alt de una imagen.
- Responsive 84/84 PASS; navegación 156/156 PASS.
- axe-core: 26 escaneos, 0 violaciones y 0 hallazgos fatales; REVIEW por 7 escaneos incomplete que requieren revisión manual.
- Pendiente: validación técnica/procedencia OEM de las seis figuras señaladas y prueba manual de lector de pantalla en Beta.


## Estado final
Cotejo interno DOCX/PDF, inspección visual y correcciones editoriales puntuales completados. No se altera ninguna figura técnica sin fuente OEM independiente. La validación técnica externa permanece separada.
