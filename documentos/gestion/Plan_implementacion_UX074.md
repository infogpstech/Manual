# Plan UX074 — deduplicación de medios y guía de extracción local

**Tarea:** MAN-UX-IMG-RECOVERY-003  
**Rama:** redesign/manual-ux-2026-11-30

## Objetivo
Integrar las instrucciones de uso del extractor en el inventario Markdown y evitar que el PDF compilado genere copias de imágenes que ya existen en las fuentes DOCX.

## Auditoría comparativa realizada
Artefacto de referencia: Actions run 46874465522, artifact 15600042396.
- PDF: 302 imágenes raster extraídas.
- DOCX: 214 imágenes raster en los medios de las siete partes.
- Comparación por píxeles RGBA normalizados: 6 coincidencias PDF↔DOCX, pese a que los bytes/formato de archivo difieren.
- Repeticiones internas PDF: 45 instancias, equivalentes a 257 imágenes únicas.
- Repeticiones internas DOCX: 26 instancias, equivalentes a 188 imágenes únicas.
- Unión visual única entre ambas fuentes: 439 recursos (257 + 188 - 6).
- Coincidencias cruzadas: PDF p30 xref344 = Parte III image4; PDF p65 xref549/xref550 = Parte V image10/image11; PDF p66 xref561 = Parte V image12; PDF p72 xref610 = Parte V image29; PDF p85 xref698 = Parte VI image25.
- Las 24 páginas completas renderizadas son referencias de página, no se consideran imágenes embebidas duplicadas.

## Implementación
1. El extractor de Actions indexa primero los medios DOCX.
2. El extractor PDF calcula huella visual RGBA y reutiliza el archivo Word existente si la imagen ya está presente.
3. Las repeticiones internas PDF se registran como DUPLICADO_REUTILIZADO y apuntan a una única copia.
4. El script local procesa primero los DOCX, deduplica entre documentos y contra PDF, conserva una fila de inventario por aparición y no modifica fuentes.
5. Se incorporan al mismo Markdown las instrucciones de instalación, ejecución, salida y manejo de errores.

## Archivos modificados
- scripts/extraer_medios_fuentes.py
- scripts/extraer_imagenes_fuentes_local.py
- documentos/gestion/IMAGENES_PENDIENTES_EXTRAER.md
- documentos/gestion/checkpoint.md
- documentos/gestion/Auditoría.md
- documentos/gestion/Tareas_activas_7.md
- documentos/gestion/CHANGESLOGS.md

## Validación
- Comparación binaria y visual del artefacto anterior completada.
- Comparación visual confirma las seis coincidencias entre PDF y Word.
- Nueva ejecución de Actions run 46877648153 se encuentra en curso para validar la deduplicación de pipeline.
- La ejecución local del script queda pendiente de prueba en el equipo del usuario.
- No se eliminan ni modifican los documentos fuente ni los medios Word originales.

## Aceptación
- Instrucciones integradas en el mismo MD de pendientes.
- Coincidencias cruzadas identificadas explícitamente.
- Pipeline y script local con deduplicación por contenido visual, no solo por nombre o hash binario.
- Inventario conserva referencias y contexto de las apariciones repetidas.
