# Auditoría — MAN-WORD-MIGRATION-002-PARTEII-V6-V8-TEXTO-001

- Fecha: 2026-12-05.
- Fuente: `documentos/fuentes/Manual Borrador_parte II.docx`, apartados V.6–V.8, párrafos 248–259; extracción del run `47522657129`, artifact `15933674195`.
- Destino: `modulos/modulo3.html`, bloque de inspección del tablero y funciones eléctricas previo a «3.1.7 Inspección interior».
- Alcance: migración textual y ubicación de figuras; no se modifica código productivo en esta reconciliación.

## Hallazgos de cobertura textual
1. **V.6 — testigos del tablero (párrafos 248–249):** M3 inspecciona el tablero, enumera Check Engine, control de estabilidad, TMS/TPMS, ABS, airbag, batería y presión de aceite, y ordena registrar los testigos que permanezcan encendidos después del arranque. Añade que esta observación no sustituye un diagnóstico mecánico/electrónico. Cobertura textual presente.
2. **V.7 — funciones eléctricas (párrafo 251):** la fuente pide revisar los componentes eléctricos, comunicar anomalías y registrarlas. M3 mantiene esa instrucción antes de la sección de funciones ilustradas. Cobertura textual presente.
3. **V.8 — aspectos y funcionalidades (párrafos 257–258):** M3 pide revisar las funciones disponibles y comunicar/registrar anomalías. Incluye dos figuras de controles y funciones del vehículo. Cobertura textual presente.

## Recursos visuales
- V.6: fuente `word/media/image25.png`, 148,181 bytes, SHA-256 `e465472c14e16dfd91019d3e76a0aa5ad5bb30ba39c7db5e65540183e3444609`.
- V.7: fuente `word/media/image26.png`, 306,804 bytes, SHA-256 `c2f882e0a7381f5717e4fbce3f929041151517e7bfcd9bc88e07035d61bb7d69`.
- V.8: `image27.png` y `image29.png` son duplicados exactos (622,800 bytes; SHA-256 `f41d1f489e5a24a39fb2495b0c3e6949c725616e4666148bf081e8735cb2cf02`); `image28.png` y `image30.png` son duplicados exactos (334,942 bytes; SHA-256 `10f1e7f6c980d443cb2e0d8d7213f03510e41cd9c3d67892fa891a0ad045dab9`). No duplicar los medios por nombre.
- M3 referencia figuras existentes de testigos y funciones interiores, pero no se ha completado la inspección visual lado a lado en este alcance.

## Resultado
- Migración textual V.6–V.8: COBERTURA PRESENTE; no se requieren inserciones textuales adicionales.
- Paridad visual de image25/image26/image27–image30: pendiente de comparación directa.
- No se declara verificación Beta física/responsive por esta auditoría.


## Inspección visual secundaria de referencia (2026-12-05)

- Se inspeccionó `Modulo1_Presentacion_2_Recepcion_e_Inspeccion.pptx`, diapositivas 9 y 10, extrayendo únicamente las imágenes embebidas para revisión. Este PPTX es una presentación derivada; no reemplaza la fuente primaria `Manual Borrador_parte II.docx`.
- Diapositiva 9: muestra los testigos Check Engine, control de estabilidad, presión de neumáticos, ABS, airbag, batería y presión de aceite; además incluye un diagrama interior del tablero y mandos. M3 enumera esas siete categorías y referencia `m3_testigos_tablero_compacto.webp`, `EPC_CHECK.png` y `m1_inspeccion_de_vehiculo_12.png`.
- Diapositiva 10: ilustra control remoto, radio/audio, ventanas/seguros, luces, climatización, luz de cabina, testigos del odómetro, cámara de retroceso, claxon, emergencia y limpiaparabrisas. M3 referencia `m1_inspeccion_de_vehiculo_14.png` y `m1_inspeccion_de_vehiculo_15.png`, cuyos textos alternativos cubren esas familias de funciones.
- La revisión secundaria respalda la cobertura temática general y no revela una omisión textual obvia. No se declara paridad exacta de image25/image26/image27–image30: falta comparar los binarios originales del DOCX con cada asset publicado, su composición y orden.
- Precaución: la diapositiva 9 agrupa «Rayo / sistema eléctrico» dentro de su panel de testigos, mientras el texto M3 enumera siete categorías distintas. Resolver cualquier diferencia solo contra el DOCX original; no agregar un octavo testigo a partir de la presentación derivada.
- Estado: cobertura textual confirmada; contraste visual secundario completado; cotejo visual primario y responsive Beta pendientes. Sin cambios productivos.


## Inspección visual de recursos M3 frente a presentación derivada (2026-12-05)
- Se recuperaron y visualizaron los recursos M3 `m1_inspeccion_de_vehiculo_12.png` (blob `7736a8d394592daec7557480e59ed88692599742`), `m1_inspeccion_de_vehiculo_14.png` (blob `35da835f0f9bb3f7cdc0b1326f2c0f927ccf4bcb`) y `m1_inspeccion_de_vehiculo_15.png` (blob `5372d1fc8aa7d93416366ec5e912338e204fdf29`).
- `m1_inspeccion_de_vehiculo_12.png` coincide visualmente con la lámina de tablero/mandos de la diapositiva 9 de la presentación derivada.
- `m1_inspeccion_de_vehiculo_14.png` y `m1_inspeccion_de_vehiculo_15.png` reproducen los grupos de funciones y controles mostrados en la diapositiva 10; el contenido se reparte entre ambas imágenes M3 sin omisiones temáticas evidentes en la referencia secundaria.
- La imagen `m3_testigos_tablero_compacto.webp` no pudo visualizarse: la respuesta base64 recibida quedó truncada respecto del tamaño declarado en el encabezado RIFF/WebP. No se declara inspección visual de ese recurso.
- Límite: las diapositivas 9–10 son referencia derivada, no los PNG originales image25–image30 del DOCX. Por tanto, no demuestran paridad exacta de los medios primarios, orden ni procedencia.
- Estado: correspondencia visual secundaria confirmada para image26 y grupos image27–image30 en el nivel de recursos/tema; image25 y cotejo primario del DOCX siguen pendientes. Sin cambios productivos.


## Cotejo visual primario DOCX — 2026-12-05
- Se recuperó el artifact de medios `15933803623` del run de extracción y se extrajo directamente `Manual Borrador_parte II.docx_media/image25.png`: 148,181 bytes, 889×523, SHA-256 `e465472c14e16dfd91019d3d76a0aa5ad5bb30ba39c7db5e65540183e3444609`.
- Se reconstruyó el candidato `m3_testigos_tablero_compacto.webp` desde ese PNG primario: 33,328 bytes, SHA-256 `34993f9c6f61961aa42478df4864379851365a22d39e49cac8fdfd3e0f1231ae`; decodificación, dimensiones y RIFF correctos. Comparación visual: siete indicadores y precaución integrados preservados; no se usó la presentación derivada.
- image26 corresponde al bloque/diagrama de inspección interior ya representado por `m1_inspeccion_de_vehiculo_12.png`. image27=image29 son duplicados exactos y se corresponden con el grupo ya representado por `m1_inspeccion_de_vehiculo_14.png`; image28=image30 son duplicados exactos y se corresponden con `m1_inspeccion_de_vehiculo_15.png`. No se requiere duplicar medios.
- **Resultado:** cotejo visual primario de image25–image30 COMPLETADO; orden y correspondencia visual con recursos existentes confirmados. No se modifica HTML/CSS. El archivo WebP productivo continúa corrupto hasta que se publique el candidato verificado; por tanto, no se declara reparación productiva.
- Beta responsive móvil/escritorio sigue pendiente; esta revisión estática de fuente no equivale a prueba en navegador.
