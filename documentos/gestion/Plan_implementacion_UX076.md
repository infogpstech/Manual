# Plan UX076 — cotejo de Parte I image7 (GV300W)

**Tarea:** MAN-UX-IMG-MATRIX-004E  
**Rama:** `redesign/manual-ux-2026-11-30`  
**Objetivo:** determinar si Parte I `image7.png` requiere una publicación independiente o si ya está cubierta por un recurso existente.

## Auditoría y evidencia
- Fuente: `Manual Borrador_parte I.docx`, medio `word/media/image7.png`, párrafo 240.
- Archivo extraído: 449 × 318 px, RGBA, 154,078 bytes.
- SHA-256 de la fuente: `5f71d25795d8be11d2df666946ae45cdd46c4aa8f630cd041fbc6caea9125fb2`.
- El contexto del párrafo identifica la familia GV300; la figura muestra claramente la etiqueta del modelo GV300W, su conector y la tabla lateral de asignación de pines.
- La imagen publicada `assets/images/m2_etiqueta_gv300w_redacted.webp` representa la misma fotografía y el mismo detalle técnico. La versión publicada difumina el código de barras y el IMEI que aparecen legibles en el medio original.
- M2 ya la presenta bajo «Identificación de etiquetas GV300LAU y GV300W», con texto y pie de imagen específicos del GV300W. La referencia está ubicada en el apartado correcto.

## Decisión
Reutilizar `m2_etiqueta_gv300w_redacted.webp`. No publicar ni copiar el medio original, no crear otro asset y no insertar una segunda figura. Mantener la versión redactada para no exponer el identificador único del equipo.

## Alcance de cambios
Solo actualizar los registros de auditoría, la matriz de pendientes, el checkpoint y el changelog. No modificar HTML, CSS, JavaScript, imágenes publicadas ni documentos fuente.

## Verificación y aceptación
- Inspección visual de la fuente y del asset publicado: PASS.
- Correspondencia de fotografía, modelo GV300W, conector y tabla lateral: PASS.
- Identificador único oculto en el asset publicado: PASS.
- Ubicación y pie de imagen existentes en M2: PASS.
- Duplicación de asset evitada: PASS.
- Cambios funcionales: ninguno; no requiere respaldo de código ni despliegue Pages.
- Estado: subtask 004E completada; la matriz general 004 permanece abierta para los demás medios pendientes.
