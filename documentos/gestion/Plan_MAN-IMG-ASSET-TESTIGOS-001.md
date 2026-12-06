# Plan — MAN-IMG-ASSET-TESTIGOS-001

1. Recuperar `word/media/image25.png` desde el DOCX primario sin descargar el artifact general de 181 MB.
2. Verificar 148,181 bytes y SHA-256 `e465472c14e16dfd91019d3e76a0aa5ad5bb30ba39c7db5e65540183e3444609`.
3. Inspeccionar el PNG original y confirmar los testigos, iconos, leyendas, orden, marca y procedencia.
4. Convertir el original a WebP con un proceso local controlado, conservando proporciones y legibilidad; no redibujar ni usar la presentación derivada como sustituto.
5. Verificar que el nuevo WebP se decodifique, que su RIFF size coincida con el tamaño real y que la imagen completa se visualice.
6. Comparar el resultado con el original PNG y respaldar el asset actual antes de reemplazarlo.
7. Revisar el HTML M3 y su texto alternativo; modificar solo si la auditoría demuestra que es necesario.
8. Revisar el bloque en móvil/escritorio y actualizar tareas, Beta, matriz, changelog y checkpoint.


## Ruta de recuperación con PDF secundario (2026-12-05)
1. Extraer el objeto xref125 de la página física 8 del PDF de biblioteca: completado (JPEG 889×377, 36,320 B, SHA-256 registrado).
2. Verificar los siete iconos/rótulos contra la página impresa 28 y el texto M3: completado.
3. Convertir a WebP manteniendo los píxeles y la relación de aspecto, sin añadir ni eliminar información: preparado localmente.
4. Antes de reemplazar, conservar el blob actual `662b9d5544cebf14fe07e9a6ccd186e1a5241c43` como respaldo Git y registrar que la recuperación usa PDF secundario.
5. Verificar que el nuevo WebP se decodifique, que el tamaño RIFF coincida con el archivo y que se visualice completo: pendiente de commit.
6. Cuando el PNG DOCX image25 esté disponible, cotejarlo con el PDF extraído; si hay diferencias, prevalece el DOCX.
7. Revisar responsive móvil/escritorio y actualizar tareas/Beta/matriz/changelog/checkpoint.


## Ejecución local — recuperación secundaria 2026-12-05
1. Extracción xref125: completada; JPEG 889×377, 36,320 B, SHA-256 `d2638c1b65e617ce9131689da65145745265692b3f38394ec0cca10c33ca931c`.
2. Verificación visual de siete símbolos/rótulos: completada.
3. Conversión local WebP: completada; 889×377, 20,056 B, SHA-256 `ab7603ac32f8837ac490716fc2358f88b9e1599c8d410ceae2dcca35eb2b4fc2`.
4. Decodificación y consistencia RIFF: PASS; tamaño declarado y real 20,056 B.
5. Respaldo del recurso anterior: blob Git `662b9d5544cebf14fe07e9a6ccd186e1a5241c43` permanece disponible.
6. Publicación del binario en la rama: pendiente; no se declara reparación productiva.
7. HTML M3 no requiere cambios. DOCX image25 y Beta responsive móvil/escritorio pendientes.


## Continuación — fuente primaria recuperada (2026-12-05)
1. Descargar artifact de extracción de medios `15933803623`: PASS.
2. Extraer image25 desde DOCX: PASS; 148,181 B, 889×523, SHA-256 `e465472c14e16dfd91019d3e76a0aa5ad5bb30ba39c7db5e65540183e3444609`.
3. Revisar visualmente image25 y confirmar siete testigos más precaución integrada: PASS.
4. Generar candidato WebP local desde fuente primaria: PASS; 33,328 B, SHA-256 `34993f9c6f61961aa42478df4864379851365a22d39e49cac8fdfd3e0f1231ae`; decodificación y RIFF PASS.
5. Recuperar y verificar image26–image30: PASS. image27=image29 y image28=image30 son duplicados binarios exactos; no deben duplicarse en destino sin justificación.
6. Publicar el candidato WebP en el repositorio: pendiente por falta de ruta de transferencia binaria directa en la sesión actual.
7. Cotejar image26–image30 con los assets existentes de M3 y revisar Beta responsive: pendiente.
