# Auditoría — MAN-IMG-ASSET-TESTIGOS-001

Fecha: 2026-12-05  
Rama: `redesign/manual-ux-2026-11-30`  
Base protegida: `main` (NO MODIFICAR).

## Hallazgo confirmado
- Archivo: `assets/images/m3_testigos_tablero_compacto.webp`.
- Blob actual: `662b9d5544cebf14fe07e9a6ccd186e1a5241c43`.
- Tamaño real reportado por GitHub: 5,817 bytes.
- La cabecera RIFF/WebP declara un tamaño de 9,044 bytes (el contenedor completo debería superar 9 KB), incompatible con los 5,817 bytes almacenados.
- La API devolvió el archivo completo según el tamaño de GitHub, pero el decodificador de imagen rechazó el contenido. La cabecera y el tamaño confirman que el recurso está truncado/incompleto.
- Destino HTML: `modulos/modulo3.html`, bloque de verificación de testigos, alrededor de las líneas 318–323. La etiqueta `img` referencia el WebP y tiene texto alternativo que enumera siete testigos.
- Respaldo exacto del HTML auditado: blob `5973ec12135cc5ed603680f1ee6393ad7cf44d41`. El HTML no se modifica en esta auditoría.

## Fuente primaria y referencia secundaria
- Fuente primaria: `documentos/fuentes/Manual Borrador_parte II.docx`, `word/media/image25.png`; 148,181 bytes; SHA-256 `e465472c14e16dfd91019d3e76a0aa5ad5bb30ba39c7db5e65540183e3444609`.
- La diapositiva 9 de `Modulo1_Presentacion_2_Recepcion_e_Inspeccion.pptx` presenta un panel derivado de testigos y un diagrama de mandos; sirve solo como referencia secundaria y no reemplaza image25.
- M3 conserva texto con siete categorías de testigos y la referencia visual EPC aparte. El fallo del WebP puede ocultar el panel gráfico, aunque el texto alternativo permanece.
- No se autoriza reconstruir el recurso mediante recortes o aproximaciones de la presentación derivada. Debe recuperarse image25 original y verificarse hash/tamaño.

## Impacto y dependencias
- Impacto: la imagen compacta de testigos puede no mostrarse en el navegador.
- Dependencia: recuperar el PNG original image25 y comparar contenido/orden con el destino.
- Riesgo: reemplazarlo por un recorte secundario puede perder iconos, leyendas, marca, orden o atribución.
- No se altera el texto de testigos ni se añade un octavo indicador por inferencia.

## Decisión
- Incidencia confirmada; no se modifica producción hasta recuperar el PNG original.
- Próximo: obtener image25 por un método selectivo/local, verificar SHA-256 y dimensiones, reconstruir WebP desde el original, inspeccionar el resultado y actualizar HTML solo si fuera necesario.
- Pruebas: inspección de cabecera/tamaño y decodificación visual; después revisión focalizada del bloque M3 en móvil/escritorio.
