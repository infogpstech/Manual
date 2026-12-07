# Auditoría — MAN-HISTORICAL-PDF-MIGRATION-001

## Fuentes y cobertura
- `historico/Manual Borrador I.pdf`: 26 páginas con capa de texto.
- `historico/Manual Borrador II.pdf`: 28 páginas con capa de texto.
- Total: 54 páginas; no se requieren páginas OCR adicionales según `pdf_ocr_report.tsv`.

## Mapeo temático
| Fuente | Bloques/temas | Destino vigente |
|---|---|---|
| Histórico I pp.1–3 | Portada, tabla de contenido e introducción | Portada/índice y M1 |
| Histórico I pp.4–7 | Presaberes y términos | M1 y M10 |
| Histórico I pp.8–12 | Modelos, funciones y pines GV300/GV58/GV75 | M2 |
| Histórico I pp.13–15 | Herramientas y materiales | M5/M4 |
| Histórico I pp.16–17 | Orden de trabajo | M3 |
| Histórico I pp.18–26 | Recepción, inspección y comunicación de resultados | M3 |
| Histórico II pp.1–5 | Seguridad, prevención de cortocircuito y técnicas de herramientas | M5 |
| Histórico II pp.6–14 | Arnés, relés y motocicletas | M4/M7 |
| Histórico II pp.15–20 | Wester Short, empalmes y terminales | M4 |
| Histórico II pp.21–22 | Botón de pánico y ubicación | M6 |
| Histórico II pp.23–28 | Funciones y reconocimiento de circuitos | M2/M4/M7 |

## Comprobaciones de menor similitud
- Histórico I p.25: título de inspección física exterior y revisión de carrocería; M3 conserva el apartado y las figuras de inspección exterior.
- Histórico II p.3: prevención de cortocircuito; M5 conserva la sección y precauciones.
- Histórico II p.4: técnica de herramientas y protección de superficies; M5 conserva ambos contenidos.
- Histórico II p.15: procedimiento Wester Short; M4 conserva la técnica, mientras que la longitud fija 4–5 cm de la versión antigua no se reintroduce porque la fuente vigente fue reconciliada con longitud necesaria.

## Decisión textual
Los PDF históricos son versiones anteriores de contenido posteriormente revisado en los siete DOCX vigentes. No se confirma contenido textual exclusivo que deba añadirse al manual en esta pasada. Se conservan como fuentes de contraste histórico; no se copian de nuevo los bloques duplicados ni instrucciones superadas.

## Medios pendientes
- Histórico I: 11 medios únicos.
- Histórico II: 26 medios únicos.
- Total: 37 medios únicos pendientes de inspección individual y comparación con DOCX/HTML.

## Resultado
- Texto: revisión comparativa preliminar completada; sin cambios productivos.
- Imágenes: pendiente; no declarar migración histórica completa hasta revisar los 37 recursos.


## Preparación del artefacto de medios históricos (2026-12-06)
- Workflow modificado para seleccionar y publicar los 37 medios PDF únicos de ambos históricos, con control de conteo y existencia de cada archivo.
- Artefacto esperado: historical-pdf-media. Revisión de contacto, correspondencia y exclusiones pendientes.


## Corrección de nombres del artefacto histórico (2026-12-06)
- El primer artefacto registró 37 filas pero publicó 36 archivos: el sufijo endswith("I.pdf") asignó ambos documentos al prefijo historico_I y una imagen se sobrescribió.
- Workflow corregido para comparar el nombre completo del documento, comprobar nombres únicos y exigir que el número de archivos publicados coincida con el inventario.
- Se repetirá la publicación antes de iniciar el cotejo visual; el artefacto anterior no se considera completo.


## Comparación cruzada de imágenes preparada (2026-12-06)
- Workflow ampliado para publicar 221 medios DOCX verificados, 10 medios DOCX no estándar (8 WDP y 2 WMF/EMF) y todas las imágenes referenciadas actualmente por M1–M12 con índice de módulo/alt/hash.
- Estos artefactos se compararán contra los 37 medios PDF históricos (11 del histórico I y 26 del histórico II) para identificar duplicados, omisiones reales y recursos obsoletos.
- No se declarará la migración histórica cerrada hasta clasificar los 37 recursos y revisar los 10 formatos no estándar.


## Primera inspección visual de los 37 medios — 2026-12-06

Se descargó el artefacto corregido `historical-pdf-media` del run `47682674969`. El ZIP contiene 37 imágenes únicas y un índice; no hay colisión entre documentos. Se generó hoja de contacto y se revisaron visualmente los 37 recursos. Esta primera pasada identifica tema y destino probable, pero no certifica duplicación exacta frente a los 221 medios DOCX: esa comparación cruzada sigue pendiente.

### Mapeo preliminar por documento y páginas

| PDF histórico | Página(s) / recursos | Contenido visual observado | Destino probable en manual actual |
|---|---|---|---|
| Histórico I | p.7 img001–002 | Fotografías de dispositivos GPS y equipo GMT100 | M2 — modelos y dispositivos |
| Histórico I | p.9 img002 | Etiqueta/diagrama de identificación de conductores del dispositivo | M2 — identificación de pines |
| Histórico I | p.10 img001 | Símbolo de tierra/masa | M5 — simbología y seguridad eléctrica |
| Histórico I | p.14 img003–005 | Herramientas manuales de corte/pelado | M5 — herramientas |
| Histórico I | p.17 img002 | Captura de referencia técnica/etiquetado de cableado | M4/M7 — confirmar por contexto de página |
| Histórico I | p.21 img001 | Relés de referencia | M7 — relés e ignición |
| Histórico I | p.24 img002–003 | Fotografías del interior y mandos del vehículo | M3 — inspección interior |
| Histórico II | p.1 img001–003 | Vehículo para recepción, guantes y uniforme | M3 — recepción; M5 — equipo/herramientas de protección |
| Histórico II | p.2 img002 | Objeto personal dentro del vehículo | M3 — inspección de pertenencias |
| Histórico II | p.3 img001–003 | Comparación de probador, pinza y prueba eléctrica | M5 — herramientas y verificación |
| Histórico II | p.4 img001–002; p.5 img001 | Tablero, empalme y referencia de manipulación del vehículo | M3/M4 — inspección y arnés |
| Histórico II | p.8 img001; p.9 img002 | Herramientas para retirar molduras y palanca plástica | M5 — herramientas |
| Histórico II | p.9 img003; p.11 img001 | Fusilera/relés y diagrama de relé | M7 — identificación y circuito de relé |
| Histórico II | p.15 img002; p.17 img001–003; p.18 img003; p.19 img002–003 | Empalme, encintado, termocontráctil y conexiones de arnés | M4 — construcción y tendido del arnés |
| Histórico II | p.20 img001 | Accesorio/herramienta eléctrica | M5/M6 — confirmar con el contexto textual exacto |
| Histórico II | p.21 img002–003; p.22 img001 | Botón de pánico y ejemplos de ubicación en el vehículo | M6 — botón de pánico y ubicaciones |
| Histórico II | p.25 img001 | Conexiones en zona de llave/ignición | M7 — identificación de señal de ignición |

### Pendientes de la comparación cruzada
1. Cotejar cada uno de los 37 recursos contra los 221 medios Word verificados y los assets actuales M1–M12 usando hashes y comparación visual; una similitud temática no basta para declarar duplicación.
2. Revisar los 10 medios Word no estándar (8 WDP y 2 WMF/EMF) y convertirlos solo si el contenido visual se puede recuperar fielmente.
3. Identificar cualquier imagen histórica que no exista en las fuentes Word actuales y decidir si es exclusiva, vigente y necesaria; conservarla si no hay prueba de obsolescencia.
4. No retirar ni resumir imágenes por ser antiguas: registrar por separado los casos reemplazados por la fuente Word vigente.

**Estado:** inspección visual preliminar completada; cotejo exacto e integración de diferencias todavía abiertos.


## Preparación del cotejo cruzado (2026-12-06)
- Se verificó que el workflow incluye los tres artefactos necesarios: 221 medios DOCX verificados, 10 no estándar y assets de imagen referenciados por M1–M12.
- El run anterior se ejecutó antes de incorporar estos pasos; se agregó un comentario marcador para que el próximo push ejecute la versión actualizada. No cambia la lógica de extracción ni los documentos fuente.


## Incidencia — assets con espacio codificado (run 47685114685)
- El job falló en `Prepare images referenced by current manual modules`: `modulos/modulo11.html` referencia `imagen%20st907_referencia_arnes2.png`, mientras el archivo del repositorio contiene espacio literal.
- Los 37 PDF históricos, 221 DOCX verificados y 10 medios no estándar se publicaron antes del fallo.
- Causa: el script no decodificaba percent-encoding de los atributos `src` HTML.
- Corrección propuesta: `urllib.parse.unquote` previo a resolver el path. No modificar el nombre ni el archivo fuente.


## Comparación exacta PDF histórico vs assets web (2026-12-06)
- Se cruzaron los SHA-256 del índice de 37 medios PDF históricos contra `web_assets_manifest.tsv` de los módulos actuales y el inventario de medios DOCX.
- **36/37** recursos PDF coinciden exactamente por SHA-256 con un asset web ya existente y referenciado en M1–M12. Las coincidencias incluyen dispositivos/pines, herramientas, inspección del vehículo, seguridad, empalmes, relés y botón de pánico. No duplicar estos recursos.
- **0/37** coinciden byte a byte con medios DOCX originales; esto no demuestra ausencia en Word, ya que los recursos de Word pueden estar transformados o exportados con otra codificación. La coincidencia exacta con assets web es evidencia más fuerte para 36 casos.
- Único recurso sin coincidencia exacta en assets web: histórico II p.25 img001, 800×452, 577,445 bytes, SHA-256 `8587ad985594b45e8f40885b4b8c9841fa5fc0f2817a2e72b757683c8d031a39`. Es una fotografía del conjunto del interruptor de encendido/conectores con una punta de probador. Se asocia a la sección de identificación 12V+, ACC, IGN y START; M7 contiene el texto, pero no una figura equivalente referenciada.
- Decisión: integrar la fotografía en M7 como referencia visual del conector del interruptor, con pie que indique que la imagen no identifica por sí sola las funciones y que deben confirmarse con diagrama y método no invasivo del vehículo. No presentarla como autorización para perforar aislamiento, cortar o sondear conductores.
- También se migra por separado el diagrama PDF consolidado p.73 img003 (ver auditoría M4/M7); no forma parte de los 37 históricos.
- Los 10 medios DOCX no estándar (8 WDP y 2 WMF/EMF) siguen pendientes de revisión y conversión fiel.


## Cierre de migración de imágenes históricas (2026-12-06)
- 36/37 medios históricos coinciden exactamente por SHA-256 con assets web actuales.
- El único recurso sin coincidencia exacta, histórico II p.25 img001, se integró en M7 como `m7_interruptor_ignicion_conectores.png` con pie contextual y validación SHA-256.
- El diagrama PDF consolidado p.73 img003, no perteneciente al conjunto histórico de 37, se integró como `m7_moto_rele_sin_corte.png` y conserva la leyenda «No es necesario cortar ningún cable».
- Los cuatro recursos oscuros de p.41/p.68/p.72/p.73 se contrastaron contra renders completos: no aparecen como contenido visible. No se descartaron figuras visibles.
- Estado: medios PDF históricos y lote PDF M4/M7 migrados. La revisión global de presentación se mantiene para la fase auditor/editor.


## Cierre de cotejo SHA de 37 medios históricos (2026-12-07)

- Artifact `historical-pdf-media`, run `47682674969`, ID `16001766070`: 37 medios originales.
- Los 37 SHA-256 coinciden con recursos ya publicados en M1/M2/M7.
- La comparación con el inventario DOCX y el manifiesto actual no detectó recursos exclusivos.
- No se migran duplicados ni se crean archivos nuevos.
- Los PDF históricos quedan cubiertos en su componente de medios raster extraídos; la revisión de páginas vectoriales y diferencias textuales continúa en la tarea global.
