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


## Inspección visual de los 13 candidatos — 2026-12-06

La revisión individual del artefacto selectivo identificó 11 figuras independientes que no están representadas por un asset equivalente y 2 equivalencias visuales:
- **Integrar (11):** image12.jpeg e image13.jpeg (diagramas de baterías en paralelo/serie); image15.png (tablero con indicador de voltaje); image16.jpeg e image17.png (toma de corriente y accesorio 12/24 V); image35.jpeg e image36.png (arnés GV58LAU); image37.png (diagrama de conexiones del arnés GV300); image48.png, image49.png e image50.png (vistas del relé/arnés GV58LAU).
- **Equivalente (2):** image22.png corresponde visualmente a la comparación coaxial/fibra ya representada en M5; image26.jpeg muestra guantes de trabajo equivalentes a la figura de guantes existente en M5/M6. No duplicar.
- Los 11 medios que se integrarán se copiaron directamente del DOCX con tamaños y SHA-256 contrastados con el inventario; el workflow volverá a verificar el SHA Git del DOCX.
- La imagen de conexiones GV300 incluye una leyenda +12 V; su pie advierte que es el ejemplo ilustrado y exige verificar el rango del equipo en la etiqueta/ficha OEM.
- Las fotos de relé/arnés GV58LAU se presentan como referencia de una variante, no como esquema universal.

## Integración preparada

Script: `scripts/integrar_medios_parte_iii_visuals.py`.  
Workflow: `.github/workflows/extraccion-fuentes.yml`.  
Backup del workflow antes de esta integración: blob `27dbe1ce1ca755ee37a7ee302349492c52a0aea0`.

El script tiene modo `--dry-run` para verificar DOCX, medios, hashes y cinco puntos de inserción antes de copiar. El modo `--apply` conserva los bytes originales y actualiza M2, M3, M7 y registros.

**Estado:** clasificación visual terminada; integración automatizada pendiente.


### Integración visual ejecutada por workflow
- Se integraron 11 medios originales con bytes y SHA-256 verificados: 5 en M3, 3 en M2 y 3 en M7.
- Dos candidatos adicionales se clasificaron como equivalentes visuales ya representados: imagen 22 (diagrama coaxial/fibra óptica en M5) e imagen 26 (guantes de trabajo en M5/M6). No se duplican.
- Se conservaron las 11 imágenes como archivos originales en assets/images; no se recortaron, redibujaron ni recomprimieron.
- Artefacto selectivo y contexto: workflow run 47740334163.
- M2/M3/M7 incorporan figuras con alt y pies contextualizados; los diagramas GV300/GV58LAU quedan condicionados a variante y ficha OEM.
- QA visual/Beta móvil y escritorio sigue pendiente.

**Estado:** 11 imágenes integradas; 2 equivalencias confirmadas; paridad visual de Parte III pendiente de Beta.


## Verificación del commit de integración — 2026-12-06

- Commit: `6c3e22b9a7f8c396059b6075209b9791570941b0`.
- Workflow run `47740334163`: success; sin pasos fallidos.
- Los 11 archivos añadidos son los originales extraídos del DOCX; el integrador verificó tamaño y SHA-256 antes de copiarlos.
- M2/M3/M7 contienen las cinco agrupaciones de figuras esperadas; el workflow verificó las referencias de imágenes y publicó el inventario de assets actuales.
- La rama base `main` permaneció intacta.
- La aceptación visual manual/Beta sigue pendiente.

**Estado:** integración técnica y verificación automatizada completadas; Beta visual pendiente.
