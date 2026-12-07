# Auditoría — MAN-PARTE-III-MEDIA-001

Fecha: 2026-12-06  
Fuente: `documentos/fuentes/Manual Borrador_parte III.docx`  
SHA Git de la fuente: `3d1e74284d2afffedefe45fd91a540a8b7f69047`  
HEAD al abrir la tarea: `c3c8479ac12b939307c5d42d7db04b48886ffc3c`.

## Hallazgo

La auditoría `MAN-DOCX-MEDIA-CROSSCHECK-001` identifica **13 medios de Parte III sin coincidencia perceptual cercana** entre los 221 medios originales y los recursos gráficos de los módulos. La clasificación textual de Parte III (91/91 candidatos) no demuestra que las figuras originales estén integradas o visualmente representadas.

## Método de extracción

Se amplía `.github/workflows/extraccion-fuentes.yml` para crear el artefacto `parte-iii-media-selective`:
- verifica el SHA Git del DOCX antes de extraer;
- copia cada medio único desde el paquete DOCX sin conversión ni modificación;
- vuelve a calcular tamaño y SHA-256 y los compara con el inventario;
- incluye `indice.tsv` y `contexto_parrafos.tsv` para relacionar cada imagen con su ubicación;
- publica solo el material de Parte III, separado del artefacto completo de extracción.

Backup exacto del workflow: blob `ad409925a7992fe9ab4c73bc5511298748869d3e`.

## Criterios de revisión

1. Inspeccionar las 13 figuras candidatas y comparar visualmente con los assets actuales, no solo por nombre.
2. Revisar también figuras equivalentes o duplicadas en el mismo DOCX para preservar las apariciones y el orden de origen.
3. Integrar únicamente imágenes originales cuya ausencia esté confirmada; copiar bytes originales y verificar SHA-256.
4. Mantener proporción, orientación, independencia y ubicación contextual. No agrupar figuras independientes en galerías o carruseles.
5. No insertar rutas HTML hasta confirmar que el binario existe en la rama.
6. Si el formato no es compatible con el navegador, documentar la conversión técnica necesaria sin alterar ni descartar el original.

**Estado:** preparación de extracción selectiva; inspección visual e integración pendientes.


## Corrección de orden del workflow — 2026-12-06

- Ejecución `47738899788` falló en la etapa selectiva porque el paso se ubicó antes de `extraer_medios_fuentes.py`, que es quien crea `inventario_medios_fuentes.tsv`.
- La verificación del DOCX y los pasos previos finalizaron correctamente; el error fue de orden de ejecución, no de integridad de los medios.
- Se reubica la extracción selectiva inmediatamente después de generar el inventario y antes de preparar los demás artefactos.
- No se modifica el DOCX ni se cambia el contenido del extractor.

**Estado:** corrección de workflow preparada; rerun pendiente.
