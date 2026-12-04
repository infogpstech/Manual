# Auditoría — MAN-UX-DASHCAM-AI-010, medios con advertencia de generación automática

- Fecha: 2026-12-04.
- Rama: `redesign/manual-ux-2026-11-30`; HEAD auditado: `7b79e2d9a59c5a0d69bfe54191fcf80a312a691b`.
- Fuente: artefacto `fuentes-extraidas` del workflow `47254852055`, archivo `Dashcam_JC371_Manual_v2.docx`, mapa `docx_image_context.tsv`.
- HTML de destino: `modulos/modulo12.html`, blob `ee311e8ac661061c3700653f7f47529b6123284d`.
- Alcance: detectar recursos cuyo alt del DOCX contiene la advertencia «El contenido generado por IA puede ser incorrecto» y cotejarlos con las referencias publicadas. Esta advertencia no demuestra por sí sola autoría IA, pero sí obliga a revisión visual/técnica antes de tratarlos como evidencia.

## Correspondencias críticas

| Medio DOCX | SHA-256 (prefijo) | Contexto fuente | Destino actual en M12 | Hallazgo |
|---|---|---|---|---|
| image9.png | `15d801657aaa3aad` | §4.4, conector OBD2 | línea 49, `dashcam_15d801657aaa3aad.webp` | Alt de origen incluye advertencia IA; verificar que no represente una conexión universal. |
| image13.png | `c784fa245c69cf6b` | Paso 2, conexión a masa | línea 55, `dashcam_c784fa245c69cf6b.webp` | Alt de origen describe interior/gato/pequeño/acostado y advertencia IA; revisar fidelidad y utilidad. |
| image14.jpeg | `39b8e7bb66776d66` | Paso 3, identificación de fusibles ACC/B+ | línea 58, `dashcam_39b8e7bb66776d66.webp` | Alt de origen incluye advertencia IA; recurso asociado a identificación de fusibles. No usar como autoridad de asignación. |
| image15.jpeg | `5ae87e54cd3ea729` | Paso 3, identificación de fusibles ACC/B+ | línea 59, `dashcam_5ae87e54cd3ea729.webp` | Alt de origen incluye advertencia IA; segundo recurso del mismo paso. |
| image23.png | `b460c102915d4527` | §4.5, cámara adicional en rastra portacontenedores | línea 77, `dashcam_b460c102915d4527.webp` | Alt de origen «Diagrama» más advertencia IA; no asumir que sus rutas/cableado sean exactos. |
| image27.png / image29.png | `3e069ce2677dd5c8` | Verificación de comunicación celular, §3 | líneas 88–89, misma referencia publicada dos veces | Duplicado exacto de origen y doble referencia web; contexto visual requiere cotejo con imagen y texto. |
| image30.png | `fae3a425bd805255` | Verificación de comunicación celular, §3 | línea 90, `dashcam_fae3a425bd805255.webp` | Alt de origen incluye advertencia IA; validar que la imagen represente el estado/indicador descrito. |

## Duplicados exactos identificados

- image26.jpg e image28.jpeg: SHA-256 completo `4833a141a77566af62c3df40be2faeef896f86d41a6d0a8445465f4d566ca041`; mismo medio físico en dos relaciones DOCX.
- image27.png e image29.png: SHA-256 completo `3e069ce2677dd5c8fa3dc4ccc494a0c6f6cc63ebd7d82019926f256934e99329`; mismo medio físico en dos relaciones DOCX y dos referencias consecutivas en M12.
- No eliminar una referencia repetida sin comprobar si el documento fuente utiliza la repetición como secuencia intencional; tampoco duplicar bytes.

## Riesgos y decisión provisional

1. Los recursos asociados a OBD2, masa, fusibles y cableado no deben considerarse instrucciones técnicas válidas solo por aparecer en el DOCX. La advertencia de alt y el carácter visual no sustituyen una fuente OEM.
2. No se cambian las imágenes ni se altera el procedimiento M12 en esta fase. Antes de retirar o sustituir, cotejar el PDF del fabricante, el manual oficial JC371 y la correspondencia de cada imagen.
3. Revisar las etiquetas alt genéricas o extensas de M12. El alt debe describir lo que realmente se ve y no copiar pasos de instalación completos.
4. Confirmar si los duplicados de comunicación celular representan una secuencia, una repetición de extracción o dos ubicaciones distintas del mismo recurso.
5. La inspección de la hoja de contacto es preliminar; quedan pendientes aperturas ampliadas individuales, comparación contra PDF y revisión de derechos/procedencia.

## Próxima acción
Recuperar imágenes del PDF `Dashcam_JC371_Manual_v2.pdf` y cotejarlas con los originales DOCX y los WebP publicados. Después, decidir con evidencia si las imágenes señaladas se conservan con alt corregido, se sustituyen por una figura oficial verificable o se excluyen. No reconstruir diagramas ni cableado.
