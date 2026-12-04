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
| image27.png / image29.png | `3e069ce2677dd5c8` | Verificación de comunicación celular, §3 | una sola referencia web en línea 88 después de MAN-UX-DASHCAM-ALT-011 | Duplicado exacto en las relaciones DOCX; la referencia web repetida fue retirada. |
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


## Cotejo visual ampliado de medios (2026-12-04)

- HEAD revisado: `a2cb9bbfdcca9dd9fcdfa5bad10f341ea7965558`; M12 blob `0bc2931355a29cf754bd3b92e165fa17cc261a54`.
- Se descargó el artefacto `medios-fuentes.zip` (ID 15802034200) y el artefacto de trazabilidad `trazabilidad-fuentes.zip` (ID 15801679217). Se revisó la hoja de contacto de los 33 medios raster y se inspeccionaron individualmente image13, image14, image15, image23, image26, image27, image29, image30, image31, image32 e image33.
- image9: panel gráfico «Power Cable Installation» con referencias a alimentación desde caja de fusibles/OBD; el alt del DOCX contiene advertencia IA. No hay evidencia OEM independiente para validar el método representado.
- image13: fotografía de un punto de masa/arnés en un interior vehicular; el alt del DOCX contiene advertencia IA. No se identifica modelo/variante de vehículo ni se valida como procedimiento universal.
- image14/image15: capturas con instrucciones gráficas de selección de fusible B+ y ACC, respectivamente; ambas tienen advertencia IA en el alt del DOCX. No se validan como autoridad para identificar/reemplazar fusibles en vehículos concretos.
- image23: diagrama de rutas de cableado para cámara adicional; advertencia IA y sin validación de modelo/variante. No generalizar rutas o colores.
- image27/image29: ilustración pixelada de carretera, duplicados exactos por SHA; M12 conserva una sola referencia. No es una captura verificable de video real; MAN-UX-DASHCAM-ALT-011 corrigió el alt a «Ilustración de una carretera sinuosa entre árboles y montañas.»
- image30: diagrama oscuro de la unidad con etiquetas Red/Green/Blue; advertencia IA. El alt se corrigió para describir los indicadores; la exactitud técnica de sus posiciones sigue sin fuente OEM independiente.
- image32: logotipo Tracklink; alt ya corregido por MAN-UX-DASHCAM-LOGO-ALT-013.
- image33: variante de logotipo no referenciada; no se sustituye sin confirmación de versión oficial.

## Decisión técnica

1. No se dispone en los artefactos del repositorio de una ficha o manual OEM independiente que permita validar los diagramas técnicos. El PDF y el DOCX son parte del mismo paquete fuente y no constituyen validación independiente de autoría/precisión de las figuras.
2. No se eliminan ni se sustituyen image9, image13, image14, image15, image23 o image30 en esta fase; se mantienen bajo revisión y no deben utilizarse como autoridad técnica. No se añaden instrucciones ni advertencias técnicas al contenido.
3. Se aprueba una corrección editorial de bajo riesgo para image27: su representación es una ilustración pixelada, no una captura de cámara; el alt debe decir «Ilustración de una carretera sinuosa entre árboles y montañas.»
4. La corrección no afecta contenido técnico ni la figura fuente; M12 conservará una única referencia al asset.
5. La validación OEM/procedencia de las figuras técnicas continúa como seguimiento externo; el cotejo interno de los medios queda completado.

## Respaldo y alcance

- Respaldo exacto previo a la corrección: blob M12 `0bc2931355a29cf754bd3b92e165fa17cc261a54`.
- Alcance: cambiar solo el alt de `dashcam_3e069ce2677dd5c8.webp`; no alterar los bytes, ubicación ni cantidad de referencias.
- Investigación externa: no se pudo consultar un manual OEM externo en esta ejecución; no se inventan fuentes ni se afirma validación del fabricante.


## Comparación final, Code Review y QA (2026-12-04)

- Comparación `307119a...ba2ec6d`: un commit; archivos de producción/documentación esperados. El diff de `modulos/modulo12.html` es exactamente un cambio de atributo `alt`; no cambia ruta, asset, estructura ni contenido técnico.
- Code Review: favorable. Se confirma una sola referencia a `dashcam_3e069ce2677dd5c8.webp`, asset preservado y alt nuevo correcto.
- Workflow `47361529170`: los tres jobs finalizaron SUCCESS.
- Chromium responsive: 84/84 ejecuciones PASS, 0 fallos, en 360, 390, 768 y 1366 px.
- Navegación/teclado: 156/156 comprobaciones PASS, 0 fallos.
- axe-core: 26 escaneos, 0 violaciones, 0 hallazgos fatales. Estado global REVIEW por 7 escaneos con nodos `incomplete`: contraste de captions/figuras en M2, M8, M10 y M12, y validación de frames externos en M7. Son verificaciones manuales pendientes, no violaciones confirmadas.
- No hubo job de Pages en este workflow. Prueba manual con lector de pantalla permanece en Beta.
- Se cierra la corrección editorial del alt; continúa abierta únicamente la validación técnica/procedencia OEM de image9, image13, image14, image15, image23 e image30.


## Cierre de auditoría interna — 2026-12-04
- DOCX/PDF y 33 medios raster inspeccionados; se registran las limitaciones de validación OEM independiente.
- La referencia duplicada de carretera se retiró en MAN-UX-DASHCAM-ALT-011; alt de carretera y LED ya corregidos. Los diagramas técnicos se conservan sin alteración ni afirmación de validez.
- Auditoría interna completada. La validación técnica OEM de figuras específicas permanece como seguimiento externo.
