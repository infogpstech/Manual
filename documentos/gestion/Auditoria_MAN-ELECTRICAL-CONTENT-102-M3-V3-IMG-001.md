# Auditoría MAN-ELECTRICAL-CONTENT-102 — M3 §3.1.3 / figura de aseguramiento del área (2026-12-05)

- Rama: `redesign/manual-ux-2026-11-30`.
- HEAD auditado: `5f14213dce0b77134577a7e25fda3b09c8014c14`.
- Archivo destino: `modulos/modulo3.html`, sección `3.1.3 Recepción del Vehículo`.
- Fuente: `documentos/fuentes/Manual Borrador_parte II.docx`, blob `ca4b40a7f713224b93b77fc8923445afa6a94cf0`.
- Artefacto de trazabilidad: workflow `47522657129`, artifact `15933674195` (`fuentes-texto-trazabilidad`).

## Alcance y evidencia

- El texto extraído identifica el encabezado «3. Asegurar el área de trabajo» en el párrafo 224 y la figura `word/media/image16.png` en el párrafo 226.
- La tabla `docx_image_context.tsv` registra la misma figura con índice de párrafo 240; se conserva esta diferencia de indexación como discrepancia de metadatos, no como diferencia de contenido.
- Metadatos de la figura fuente: PNG, 1,751,641 bytes, SHA-256 `61bbbe5d18d6e31b8d20f9fed98c3b05b566862716d0fbc34e9e651282433cad`.
- El artefacto pequeño de trazabilidad contiene texto y metadatos, no los bytes de la imagen. El artefacto `fuentes-extraidas` asociado tiene 181,774,337 bytes; no se descarga completo para extraer una sola figura, de acuerdo con las normas de eficiencia de memoria.
- El HTML vigente de M3 contiene cinco verificaciones previas (vehículo estacionado, apertura completa de puertas, área sin tránsito, ausencia de trabajos simultáneos y capacidad de encendido) y referencia `assets/images/m3_aseguramiento_area_trabajo.webp` con texto alternativo.
- Blob de la imagen publicada: `1d18362f106989747527ef2bc2da527ad0391a1b`, 163,410 bytes.

## Hallazgo

La cobertura textual de las cinco verificaciones está presente en M3. Sin los bytes de `image16.png` no puede confirmarse que la figura WebP publicada sea una conversión fiel de la figura fuente ni que conserve todos sus elementos visuales. El SHA y el tamaño diferentes no permiten concluir por sí solos que exista una discrepancia, porque el formato y la compresión también son diferentes.

## Decisión

- No modificar M3 ni reemplazar la imagen con una recreación.
- Mantener pendiente la comparación visual de la figura original contra el WebP publicado.
- Recuperar únicamente `word/media/image16.png` mediante una extracción selectiva del DOCX o un artefacto ligero; no descargar el ZIP completo de 181 MB.
- Si la comparación confirma una omisión visual, crear una tarea de corrección separada, conservar el original y aplicar backup/diff/Code Review antes de modificar producción.

## Verificación

- Inspección estática de M3 y de los metadatos de la fuente: completada.
- Comparación visual fuente→WebP: pendiente; no simulada.
- Cambios productivos: ninguno.
- Estado: PARIDAD TEXTUAL PRESENTE; VALIDACIÓN VISUAL DE FIGURA PENDIENTE.


## Continuidad — extracción selectiva habilitada (2026-12-05)

- La descarga del artefacto completo de 181,774,337 bytes continúa prohibida por proporcionalidad; el artefacto de trazabilidad pequeño confirma metadatos, pero no incluye el PNG.
- El DOCX original está versionado en `documentos/fuentes/Manual Borrador_parte II.docx`. Se inspeccionó el workflow `.github/workflows/extraccion-fuentes.yml`: acepta push sobre la rama de trabajo y ejecuta la extracción.
- Se añade una extracción selectiva en CI que lee directamente `word/media/image16.png` desde el DOCX, valida tamaño y SHA-256 esperados y publica un artifact independiente de aproximadamente 1.75 MB. El mensaje `[parity-only]` evita ejecutar integradores productivos; no se modifican HTML, CSS ni assets.
- La extracción y comparación visual siguen pendientes hasta revisar el artifact específico. No se declara éxito anticipado.


## Resultado de extracción y cotejo visual (2026-12-05)

- Workflow: `47561905399` SUCCESS; extracción selectiva y publicación SUCCESS; integradores productivos SKIPPED por `[parity-only]`.
- Artifact selectivo: `parte-ii-image16-selectiva`, ID `15950236500`. PNG: 1,751,641 bytes, 1090 × 1042 px, SHA-256 `61bbbe5d18d6e31b8d20f9fed98c3b05b566862716d0fbc34e9e651282433cad`; coincide con la referencia fuente.
- Cotejo visual directo PNG→WebP: coinciden composición, cinco bloques numerados, títulos, descripciones, iconografía, fotografías, marca y orden. No se observan omisiones ni elementos añadidos.
- Decisión: el WebP publicado es visualmente fiel a image16.png en el contenido observado. No se requiere sustituir asset ni modificar M3/HTML/CSS.
- La comparación visual no equivale a aceptación Beta en dispositivo ni validación práctica del área de trabajo.
- Estado: VALIDACIÓN DE FIGURA COMPLETADA; aceptación práctica/responsive permanece independiente.
