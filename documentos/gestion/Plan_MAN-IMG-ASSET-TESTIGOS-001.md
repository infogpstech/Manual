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
