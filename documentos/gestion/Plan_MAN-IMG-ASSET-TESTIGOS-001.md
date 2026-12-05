# Plan — MAN-IMG-ASSET-TESTIGOS-001

1. Recuperar `word/media/image25.png` desde el DOCX primario sin descargar el artifact general de 181 MB.
2. Verificar 148,181 bytes y SHA-256 `e465472c14e16dfd91019d3e76a0aa5ad5bb30ba39c7db5e65540183e3444609`.
3. Inspeccionar el PNG original y confirmar los testigos, iconos, leyendas, orden, marca y procedencia.
4. Convertir el original a WebP con un proceso local controlado, conservando proporciones y legibilidad; no redibujar ni usar la presentación derivada como sustituto.
5. Verificar que el nuevo WebP se decodifique, que su RIFF size coincida con el tamaño real y que la imagen completa se visualice.
6. Comparar el resultado con el original PNG y respaldar el asset actual antes de reemplazarlo.
7. Revisar el HTML M3 y su texto alternativo; modificar solo si la auditoría demuestra que es necesario.
8. Revisar el bloque en móvil/escritorio y actualizar tareas, Beta, matriz, changelog y checkpoint.
