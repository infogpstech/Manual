# Registro de tareas activas — continuación 63

## MAN-CORR-B05 — resolver cobertura del alternador entre PDF y DOCX

- **Fecha:** 2026-12-07.
- **Fase:** 2 — M1: contenido y trazabilidad didáctica.
- **Prioridad:** media.
- **Estado:** BLOQUEADA — requiere decisión del responsable sobre prevalencia/alcance de las fuentes.
- **Hallazgos:** QA-VIS-025 y QA-VIS-043.
- **Archivo web:** modulos/modulo1.html, apartado 1.2.5.

### Evidencia
- PDF consolidado: búsqueda completa no localiza «alternador», «regulador» ni «sistema de carga».
- DOCX Parte VII, párrafos 1266–1291: desarrolla diagnóstico del sistema de carga y alternador, causas, regulador, correa, conexiones, terminales, estrategias de carga inteligente y criterios de medición.
- Web M1 1.2.5: síntesis de función del alternador, rectificación, regulador, correa/cableado y carga inteligente; no establece valores universales y remite el diagnóstico detallado al módulo.
- NORMAS_DESARROLLO.md declara Word y PDF fuentes de verdad, sin definir jerarquía entre PDF consolidado y DOCX por partes.

### Propuesta para aprobación
Autorizar DOCX Parte VII como fuente vigente del tema alternador y mantener 1.2.5 como síntesis introductoria; registrar la ausencia del tema en el PDF consolidado y programar su actualización.

### Alternativa
Mantener el alcance del PDF consolidado y retener la ampliación web hasta que el documento consolidado sea actualizado.

### Restricción
No modificar M1, PDF ni DOCX hasta recibir decisión. No marcar QA-VIS-025/043 como cerrados.

### Siguiente tarea ejecutable
MAN-CORR-C04 — orden y jerarquía de tablas/figuras M2, tarea editorial independiente.
