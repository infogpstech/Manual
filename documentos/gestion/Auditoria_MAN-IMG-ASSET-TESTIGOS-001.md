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


## Recuperación visual desde PDF secundario (2026-12-05)
- Se encontró en Library el archivo `Modulo 1.pdf` (6,494,549 bytes), versión PDF del manual. La página física 8 (página impresa 28) contiene el panel de siete testigos correspondiente a image25.
- Se extrajo el objeto de imagen PDF xref 125: JPEG 889×377 px, 36,320 bytes, SHA-256 `d2638c1b65e617ce9131689da65145745265692b3f38394ec0cca10c33ca931c`.
- El objeto contiene los siete testigos y rótulos: Check Engine, control de estabilidad, TMS (presión de neumáticos), ABS, Airbag, batería y presión de aceite. Coincide con la enumeración del HTML M3 y con la página de referencia.
- El PDF es fuente secundaria; el PNG DOCX image25 (148,181 bytes, SHA-256 `e465472c14e16dfd91019d3e76a0aa5ad5bb30ba39c7db5e65540183e3444609`) no se recuperó como binario. No se afirma identidad binaria ni paridad de compresión con el DOCX.
- Se autoriza reconstrucción conservadora del WebP desde el objeto PDF, manteniendo exactamente los siete símbolos y rótulos, sin redibujar ni añadir contenido. Registrar la procedencia secundaria y conservar el blob dañado como respaldo Git.


## Recuperación local conservadora desde PDF secundario — 2026-12-05
- Se extrajo el objeto PDF xref125 de `Modulo 1.pdf`, página física 8 / impresa 28: JPEG 889×377 px, 36,320 bytes, SHA-256 `d2638c1b65e617ce9131689da65145745265692b3f38394ec0cca10c33ca931c`.
- Se verificaron visualmente los siete símbolos/rótulos: Check Engine, control de estabilidad, TMS, ABS, Airbag, batería y presión de aceite.
- Se generó localmente un WebP 889×377, 20,056 bytes, SHA-256 `ab7603ac32f8837ac490716fc2358f88b9e1599c8d410ceae2dcca35eb2b4fc2`; decodificación correcta y tamaño RIFF declarado = tamaño real.
- El blob productivo dañado sigue siendo `662b9d5544cebf14fe07e9a6ccd186e1a5241c43`; se conserva como respaldo Git. El nuevo binario todavía no se ha publicado en la rama, por lo que no se declara reparación productiva.
- HTML M3 inspeccionado; referencia y texto alternativo correctos, sin cambios necesarios.
- PDF es fuente secundaria. DOCX image25 (148,181 B, SHA-256 `e465472c14e16dfd91019d3e76a0aa5ad5bb30ba39c7db5e65540183e3444609`) sigue siendo prioritario y pendiente de cotejo.
- QA local del archivo generado: dimensiones, decodificación, RIFF/tamaño y revisión visual PASS. Publicación binaria y Beta responsive móvil/escritorio pendientes.


## Recuperación de fuente primaria y reconstrucción candidata — 2026-12-05
- Se localizó el artifact de GitHub Actions `15933803623` (run de extracción previo), ZIP `manual-source-media.zip`, y se extrajo `Manual Borrador_parte II.docx_media/image25.png`.
- **Fuente primaria verificada:** 148,181 bytes, 889×523 px, SHA-256 `e465472c14e16dfd91019d3e76a0aa5ad5bb30ba39c7db5e65540183e3444609`; coincide exactamente con el tamaño/hash registrados en el inventario y la auditoría.
- La imagen primaria muestra los siete testigos (Check Engine, control de estabilidad, TMS/presión de neumáticos, ABS, Airbag, batería y presión de aceite) y la precaución integrada. Se verificó visualmente.
- Se generó candidato WebP local desde el PNG primario, sin redibujar ni recortar: 889×523, 33,328 bytes, SHA-256 `34993f9c6f61961aa42478df4864379851365a22d39e49cac8fdfd3e0f1231ae`; decodificación PASS y RIFF declarado = tamaño real.
- El candidato aún no se publicó en GitHub. El asset de rama sigue siendo el blob truncado `662b9d5544cebf14fe07e9a6ccd186e1a5241c43`; el WebP secundario anterior no debe usarse para reemplazar la fuente primaria.
- Image26: 306,804 B, 923×635, SHA-256 `c2f882e0a7381f5717e4fbce3f929041151517e7bfcd9bc88e07035d61bb7d69`. Image27=image29 exactos (622,800 B, 979×567, SHA-256 `f41d1f489e5a24a39fb2495b0c3e6949c725616e4666148bf081e8735cb2cf02`). Image28=image30 exactos (334,942 B, 711×403, SHA-256 `10f1e7f6c980d443cb2e0d8d7213f03510e41cd9c3d67892fa891a0ad045dab9`).
- El contexto DOCX sitúa image25 en V.6 testigos, image26 en V.7 funciones eléctricas y image27–30 como dos grupos visuales repetidos en V.8. No duplicar imágenes idénticas; cotejar contra el destino antes de decidir integración.
- QA realizado: extracción ZIP, tamaño, dimensiones, SHA-256, igualdad binaria de pares duplicados, decodificación WebP, integridad RIFF y revisión visual. Beta responsive queda pendiente.
