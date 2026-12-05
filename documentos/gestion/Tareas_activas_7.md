
### Resultado MAN-UX-PARTV-IMG-006C — iconos M7
- **Estado:** integración estática completada; QA visual responsive pendiente.
- image13 → m7_sleep_mode_locks.webp bajo Central Lock/Sleep Mode. image14 → m7_testigo_motor.webp bajo advertencia de corte a bomba.
- WebP lossless; transparencia conservada; comparación inversa, IDs, referencias y alt PASS. CSS sin cambios.
# Tareas activas — continuación 7

Continúa Tareas_activas.md y sus continuaciones 2–6. Registro de la auditoría de correspondencia de relés.

## MAN-UX-RELAY-IMG-002 — verificar identidad y ubicación de Parte II image8
- **Fase:** auditoría de correspondencia visual y validación técnica.
- **Estado:** auditoría visual completada; integración bloqueada por identidad técnica insuficiente.
- **Fuente:** Parte II image8.png, artifact GitHub Actions 15565065767.
- **Hallazgo:** la imagen muestra un relé gris diferente del relé Bosch negro ya publicado en M7. La resolución y la vista de terminales no permiten confirmar inequívocamente el modelo ni el número de pines.
- **Contexto:** Parte II enumera un relé de cinco pines para el kit; M7 contiene imágenes y diagramas de terminales 30/85/86/87/87a.
- **Restricción:** no insertar image8 en M7 ni describir conexiones hasta verificar modelo y pinout con documentación OEM legible. No inferir el número de terminales.
- **Criterio de aceptación:** identificar modelo/terminales, confirmar correspondencia con el texto fuente, decidir ubicación y alt; después respaldar M7, implementar y comparar inversamente.
- **Plan:** documentos/gestion/Plan_implementacion_UX063.md.
- **Siguiente:** continuar la matriz de recursos con figuras cuya identidad y ubicación estén verificadas; mantener QA visual responsive pendiente.


## MAN-UX-PARTV-IMG-006A — inventario visual inicial de Parte V
- **Estado:** inspección visual de los 31 medios completada; asignación por sección y publicación pendientes.
- **Confirmado:** image24 es duplicado píxel a píxel de warning_icon.png; no se duplica.
- **QR:** image10/11/12/29 tienen destinos recuperados en el registro previo, pero siguen sin publicar hasta validar contenido, disponibilidad y autorización.
- **Relés:** image4/18/23 son diagramas distintos y no sustituyen automáticamente las figuras actuales de M7.
- **Fusileras y cableado:** image5/6/7/15/16/17/31 y fotografías restantes requieren modelo/contexto/ubicación exactos.
- **Sin cambios de código/assets.** Siguiente: cotejar contexto de cada recurso con la fuente y clasificar publicar/reutilizar/excluir.
- **Plan:** documentos/gestion/Plan_implementacion_UX064.md.


## MAN-UX-PARTV-IMG-006B — extraer contexto de ubicación de imágenes DOCX
- **Fase:** instrumentación de auditoría de fuentes.
- **Estado:** implementación completada y validada; GitHub Actions SUCCESS (run 46878861942); 260 referencias OK, 0 sin resolver.
- **Problema:** el artefacto actual extrae medios DOCX y texto en archivos separados, pero no relaciona cada imagen con el párrafo que la contiene ni con su contexto inmediato. Esto impide confirmar la sección de origen de algunas figuras de Parte V.
- **Alcance:** añadir un generador de mapa TSV/JSON que relacione cada archivo word/media/* con el documento, párrafo/tabla, texto del párrafo, contexto anterior/siguiente, descripción alternativa disponible, tamaño y SHA-256.
- **Restricciones:** no alterar documentos fuente, imágenes ni contenido del manual; no cambiar las etapas de integración actuales; solo ampliar el artefacto temporal de auditoría.
- **Aceptación:** soportar a:blip y v:imagedata, resolver relaciones internas, conservar orden del documento, limpiar tabulaciones/saltos para TSV, registrar hash y evitar rutas externas; pruebas con DOCX sintético y ejecución Actions.
- **Respaldo:** .github/workflows/extraccion-fuentes.yml copiado exactamente en documentos/gestion/respaldo/2026-12-02_MAN-UX-PARTV-IMG-006B/.
- **Plan:** documentos/gestion/Plan_implementacion_UX065.md.

### Resultado MAN-UX-PARTV-IMG-006B — mapa de contexto DOCX
- **Estado:** script y workflow implementados; pruebas sintéticas PASS; GitHub Actions pendiente.
- Se añade scripts/mapear_imagenes_docx.py y un paso previo a las integraciones en extraccion-fuentes.yml.
- TSV incluye documento, párrafo/tabla, medio, alt, contexto anterior/actual/siguiente, bytes, SHA-256 y estado.
- **Pruebas:** py_compile PASS; DOCX sintético inline + tabla PASS; hash y contexto verificados.
- **Pendiente:** revisar el artifact real y usar el mapa para asignar las imágenes de Parte V.


## MAN-UX-PARTV-IMG-006B-RETRY-CRC — tolerar CRC histórico de DOCX
- **Estado:** corrección implementada y validada; extracción real de siete DOCX completada en GitHub Actions run 46878861942.
- Run 46870198451 produjo BadZipFile: Bad CRC-32 en medios de las siete fuentes; el TSV quedó vacío y no es válido.
- El extractor previo ya desactiva esa comprobación por la anomalía existente. Replicar el bypass en el nuevo script sin modificar fuentes.
- **Plan:** documentos/gestion/Plan_implementacion_UX066.md.

## MAN-UX-TOOLS-IMG-001-IDEMPOTENCY — reejecución segura del integrador M5
- **Estado:** corrección implementada y validada; integrador M5 completó el run 46878861942 sin fallos.
- Run 46870198451 abortó porque el script confundió el estado final ya integrado con un estado parcial.
- Reconocer el estado final completo y validado como éxito sin cambios; bloquear únicamente estados parciales o inconsistentes.
- **Plan:** documentos/gestion/Plan_implementacion_UX067.md.


## MAN-UX-AUTO-IMG-RETRY-FIX — corrección de CRC e idempotencia
- **Estado:** completada y validada; run 46878861942 SUCCESS con prueba local del extractor, mapa DOCX e integraciones M3/M5/M7.
- Mapa DOCX: se aplica el bypass CRC ya usado por el extractor.
- Integrador M5: reconoce el estado final completo, valida ubicación/cantidades/alt/IDs y termina sin escribir ni crear commit; bloquea estados parciales.
- **Run previo:** 46870198451 falló por ambos problemas; no se cierra hasta validar la nueva ejecución.


### Resultado MAN-UX-PARTV-IMG-006B — mapa de contexto DOCX
- **Estado:** validado; GitHub Actions SUCCESS (run 46871152142); artifact 15596249451.
- TSV con 260 referencias entre siete DOCX; 260 OK, 0 sin resolver.
- El mapa registra párrafo/tabla, texto anterior/actual/siguiente, alt, bytes y SHA-256.
- **Pruebas:** py_compile PASS; DOCX sintético inline/tabla PASS; relación no resuelta PASS; CRC real de las siete fuentes PASS.

### Resultado MAN-UX-AUTO-IMG-RETRY-FIX — corrección de reejecución
- **Estado:** GitHub Actions SUCCESS (run 46871152142).
- El mapa produjo 260 referencias; el integrador M5 validó la integración ya publicada y omitió sin escribir ni crear commit.
- Las integraciones previas de M3 también se omitieron como ya existentes; sin commits duplicados.
- Pages build/deployment run 46871150181: SUCCESS.

### Avance MAN-UX-PARTV-IMG-006A — contexto de origen de Parte V
- Se genera la matriz medio→párrafo con el TSV validado; quedan identificados los contextos de los 31 medios.
- image24 es duplicado exacto del icono global de advertencia; los diagramas de relé image4/18/23 no son intercambiables; fusileras y fotos de cableado requieren identificación OEM/modelo.
- Los QR quedan pendientes de validación de destino/contenido/autorización. Sin cambios de código/assets.


## MAN-UX-PARTV-IMG-006C — integrar iconos de cierre y testigo de motor en M7
- **Fase:** integración editorial de recursos verificados de Parte V.
- **Estado:** integración estática, Actions y Pages completados; QA visual responsive pendiente.
- **Fuentes:** Parte V image13.png (450×225; SHA-256 b01100d5f330dd39faa5d6d8d5f0161bd9ca431b57fc84a08a67941ca664dbc0) y image14.png (1280×1024; SHA-256 3da6cbfde92a672a03ce04536e8ff1b7357a7dcc648601ac26315b3270a85010).
- **Contexto confirmado por mapa:** image13 aparece en p98/p100 junto al bloqueo/desbloqueo con control remoto durante Sleep Mode; image14 aparece en p108 en consideraciones del corte a bomba, junto a advertencias/testigo de motor.
- **Destino:** M7, bajo el procedimiento Central Lock/Sleep Mode y bajo el criterio de corte a bomba de combustible.
- **Diseño:** convertir a WebP lossless, preservar transparencia de image14, usar .img-container responsive y alt descriptivo; no modificar CSS ni texto técnico existente. La nota del testigo debe indicar que es un ejemplo y que puede variar según vehículo.
- **Restricciones:** no añadir procedimientos eléctricos ni presentar iconos como guía de conexión; mantener el texto de validación OEM existente.
- **Respaldos:** M7 y workflow en documentos/gestion/respaldo/2026-12-02_MAN-UX-PARTV-IMG-006C/.
- **Plan:** documentos/gestion/Plan_implementacion_UX070.md.

### Avance MAN-UX-PARTV-IMG-006C — integrador automatizado
- **Estado:** script y workflow añadidos; ejecución Actions pendiente.
- Se validan hashes de image13/image14, conversiones WebP lossless, anclas únicas, comparación inversa, IDs y referencias.

### Cierre parcial MAN-UX-PARTV-IMG-006C — iconos M7
- **Estado:** integración estática, Actions y Pages completados; QA visual responsive pendiente.
- Commit: 4e7433d5067d6299032367927d17ea72e7918f33.
- image13 e image14 integradas en sus contextos; WebP lossless; transparencia preservada; CSS sin cambios.
- Actions 46872428782 SUCCESS; Pages 46872549985 SUCCESS.


## MAN-UX-TOOLS-MULTIMETER-001 — ilustración original del multímetro digital
- **Estado:** COMPLETADA. Chromium run 47111390734 valida M5 a 390/1366; SVG visible, 0 imágenes rotas, alt ausentes, overflow o errores JS.
- **Hallazgo:** Parte I image13 es una foto de multímetro con marca de agua repetida «pngtree»; no se usará. M5 ya tiene texto/precaución de multímetro, pero carece de imagen.
- **Solución:** crear SVG original genérico, sin marca/modelo ni pinout, insertarlo bajo el párrafo descriptivo con nota «ilustración referencial». No incluir conexiones ni valores eléctricos.
- **Respaldo:** documentos/gestion/respaldo/2026-12-02_MAN-UX-TOOLS-MULTIMETER-001/modulos__modulo5.html.
- **Plan:** documentos/gestion/Plan_implementacion_UX071.md.

### Resultado MAN-UX-TOOLS-MULTIMETER-001 — ilustración original
- **Estado:** integración estática completada; QA visual responsive pendiente.
- image13 de Parte I descartada por marca de agua; se crea m5_multimetro_digital.svg original y genérico.
- SVG XML/render PASS; 3,311 bytes; sin recursos externos; referencia única; comparación inversa HTML PASS; CSS sin cambios.


### Cierre MAN-UX-TOOLS-MULTIMETER-001
- **Estado:** integración estática y Pages completados; QA visual responsive pendiente.
- Commit: 18f5897e9b86a722294870d9f81e062262629f6f; Pages 46873616679 SUCCESS.
- SVG original sin marca ni modelo; la foto pngtree fue excluida. XML/render y comparación inversa PASS.

## MAN-UX-RECEPTION-IMG-009D-REVIEW-26 — cotejo de duplicados restantes
- **Estado:** completado; sin cambios de código/assets.
- image25 = m1_inspeccion_de_vehiculo_11.png (pixel-identical); image26 = _12 (pixel-identical).
- image27/image29 = _14; image28/image30 = _15; todos pixel-identical y ya publicados en M3.
- No duplicar assets; cierre del cotejo de medios 25–30.


## MAN-UX-IMG-RECOVERY-001 — extracción exhaustiva de medios DOCX/PDF
- **Estado:** extracción PDF/DOCX validada en run 46878861942; artifact 15602995648, 549 filas de inventario y 0 errores bloqueantes.
- **PDF:** extracción por página de imágenes incrustadas/XObjects, máscaras de transparencia y xrefs; render de página completa como respaldo para escaneos, diagramas vectoriales o imágenes no extraíbles como objeto.
- **DOCX:** auditar los medios extraídos de word/media; validar formatos raster/SVG y clasificar WMF/EMF para conversión.
- **Informe:** extraccion/inventario_medios_fuentes.tsv incluye página, apartado/contexto, medio, formato, bytes, SHA-256, estado y nombre sugerido para subida manual si el medio no se recupera.
- **Regla:** solo pedir una imagen manual cuando la extracción falle; indicar documento, página, apartado y nombre exacto recomendado.


## MAN-UX-IMG-RECOVERY-002 — lista de imágenes y extractor local
- **Fase:** automatización de extracción local y documentación de pendientes visuales.
- **Estado:** archivos implementados y versionados; extracción de referencia en Actions validada; prueba local del usuario pendiente.
- **Requisitos:** lista Markdown con documento fuente enlazado, página/párrafo/contexto y nombre exacto de entrega; script ejecutable desde la carpeta de fuentes; no modificar originales; preservar formatos WMF/EMF/WDP; generar inventario con SHA-256.
- **Resultado:** se añade `documentos/gestion/IMAGENES_PENDIENTES_EXTRAER.md` y `scripts/extraer_imagenes_fuentes_local.py`.
- **Evidencia:** run 46874465522 SUCCESS; 302 imágenes PDF extraídas, 24 páginas PDF renderizadas como fallback, 223 medios DOCX auditados, 549 filas y 0 errores bloqueantes.
- **Pendientes visuales:** Parte I image7; Parte II image16; Parte V image4/image18/image23, image5/image6/image7, image15/image16/image17 y image31. La lista incluye enlaces y nombres de entrega.
- **No solicitar nuevamente:** Parte I image14 tiene cobertura identificada; image13 se excluyó por marca de agua y M5 ya tiene SVG original; imágenes integradas en M3/M5/M7 se reutilizan.
- **Plan:** documentos/gestion/Plan_implementacion_UX073.md.
- **Siguiente:** continuar con el cotejo visual y técnico de los recursos listados, sin publicar diagramas eléctricos no validados por modelo/OEM.


### Cierre de implementación MAN-UX-IMG-RECOVERY-002
- **Estado:** documentación y script local añadidos; revisión estática completada; prueba local pendiente.
- El extractor procesa PDF/DOCX, conserva formatos especiales, soporta el CRC histórico de los DOCX y recorre párrafos en tablas.
- La lista identifica las imágenes de cotejo pendientes, incluye enlaces a las fuentes y nombres exactos de entrega.
- Actions de extracción de referencia 46874465522: SUCCESS; 549 filas; 0 errores bloqueantes.
- **Próximo:** continuar con la inspección visual de los medios de Parte V y el recurso GV300W de Parte I. Los esquemas eléctricos permanecen sujetos a validación OEM.


## MAN-UX-IMG-RECOVERY-003 — instrucciones y deduplicación PDF/DOCX
- **Estado:** comparación visual y deduplicación validadas en run 46878861942; artifact 15602995648; prueba local automatizada SUCCESS.
- Se confirma que el PDF es la compilación del mismo manual distribuido en siete DOCX. Se compararon 302 imágenes PDF con 214 raster DOCX.
- Detección RGBA: 6 coincidencias cruzadas, 45 repeticiones dentro del PDF y 26 dentro de DOCX. Unión visual única: 439 imágenes.
- El pipeline y el script local ahora procesan Word primero y reutilizan su archivo si PDF contiene la misma imagen; repeticiones registradas como DUPLICADO_REUTILIZADO.
- El MD `IMAGENES_PENDIENTES_EXTRAER.md` contiene ahora guía de instalación, ejecución, salida e interpretación del inventario.
- **Run de validación:** 46877648153 (en curso al actualizar).
- **Plan:** `documentos/gestion/Plan_implementacion_UX074.md`.
- **Siguiente:** revisar resultado de Actions y artefacto deduplicado; corregir si aparecen diferencias. No solicitar al usuario recursos que ya están en DOCX o en assets.


### Cierre MAN-UX-IMG-RECOVERY-003
- **Estado:** implementado y validado en Actions.
- El MD de pendientes contiene instrucciones completas del extractor y la auditoría PDF/Word.
- Pipeline run 46878861942 SUCCESS: 251 imágenes PDF únicas; 51 apariciones reutilizadas; 24 páginas fallback; 223 medios DOCX; 27 duplicados DOCX identificados; 0 errores.
- Prueba real del extractor local: 447 archivos únicos y 78 apariciones duplicadas reutilizadas de 549 referencias.
- Artefacto revisado: sin duplicados visuales restantes en PDF ni entre PDF y DOCX; hashes/rutas canónicas consistentes.
- **Plan:** documentos/gestion/Plan_implementacion_UX074.md.
- **Siguiente:** seguir con el cotejo visual de los recursos pendientes enumerados en IMAGENES_PENDIENTES_EXTRAER.md, sin volver a solicitar recursos ya recuperados.


### MAN-UX-IMG-RECOVERY-003 — documentación sincronizada
- El MD principal refleja run #29 SUCCESS, artefacto 15602995648 y salida local 447 únicos / 78 reutilizaciones.
- Recuento DOCX ajustado: 27 duplicados (26 raster y un WDP).


## MAN-UX-IMG-WARNING-ICON-001 — icono global único para notas de advertencia
- **Fase:** normalización de recursos gráficos y reutilización global.
- **Estado:** COMPLETADA; integración y validaciones aprobadas.
- **Requisito obligatorio:** el triángulo con signo de admiración utilizado en las notas «Importante», «Advertencia» y mensajes equivalentes debe existir como **un solo archivo maestro** en el repositorio. Todos los módulos y mensajes deben reutilizar ese mismo recurso mediante su ruta/referencia; no crear copias por módulo, sección o mensaje.
- **Referencia conocida:** `assets/images/warning_icon.png`. Parte V `image24` ya fue identificada como duplicado píxel a píxel de este recurso y no debe añadirse como archivo independiente.
- **Alcance de auditoría:** localizar las apariciones del icono y los archivos duplicados visualmente idénticos; confirmar cuál es el archivo canónico, actualizar las referencias para que apunten a él y retirar únicamente las copias redundantes después de verificar que ningún integrador o ruta dependa de ellas. No eliminar otros iconos triangulares que tengan diseño o significado diferente.
- **Criterios de aceptación:** un único archivo físico canónico para este símbolo; todas las notas de advertencia reutilizan su referencia; cero copias idénticas adicionales en los assets publicados; rutas válidas, alt accesible y presentación responsive conservada; comparación inversa y revisión de referencias sin regresiones.
- **Restricciones:** no modificar el diseño del icono ni el texto de las advertencias; no alterar imágenes fuente; no confundir este recurso con iconos de peligro distintos.
- **Auditoría:** 11 cuadros existentes ya reutilizan `assets/images/warning_icon.png` en seis módulos; el directorio de imágenes contiene una sola copia canónica. Parte V image24 es un duplicado de fuente ya excluido de assets.
- **Hallazgo corregible:** la advertencia técnica explícita de M7 estaba fuera de `.warning-box` y no mostraba el icono. Se integrará al componente común sin alterar su texto.
- **Plan:** `documentos/gestion/Plan_implementacion_UX075.md`.
- **Implementación:** M7 ahora presenta «Advertencia técnica» dentro de `.warning-box` con la referencia canónica `../assets/images/warning_icon.png`; texto preservado.
- **Validación:** 12 cuadros / 12 referencias únicas en siete módulos; una sola copia del asset; CSS sin cambios; estructura `div` balanceada; Code Review favorable.
- **GitHub Pages:** run 46884015283 SUCCESS (build y deploy).
- **Commit de código:** `baff87ba61f7626b3022f9f660574037d7ba526e`.
- **Cierre:** requisito cumplido; no crear ni copiar el icono en futuras advertencias.


## MAN-UX-PARTV-IMG-006D — asignación contextual de los 31 medios
- **Estado:** asignación contextual completada; publicación de diagramas/QR permanece bloqueada por validaciones independientes.
- **Fuente verificada:** artifact 15596249451 del run 46871152142; `docx_image_context.tsv` contiene 31 referencias de Parte V con contexto resuelto (31 OK). Inspección visual de los 31 medios raster realizada.
- **M7 señal/encendido:** image1, image2, image3, image4. image4 es un único medio físico reutilizado en p31 y p269.
- **M7 bomba/fusilera:** image5, image6, image7, image8, image9, image15, image16, image17, image19. Mantener la asociación a vehículo/configuración; no publicar como pinout universal.
- **QR:** image10, image11, image12 e image29; no publicar hasta comprobar destino, contenido, disponibilidad y autorización.
- **M7 Sleep Mode:** image13 ya integrada como `m7_sleep_mode_locks.webp`; aparece en dos contextos fuente, pero se conserva una referencia de asset. image14 ya integrada como `m7_testigo_motor.webp`.
- **M7 ignición/BCM/arranque:** image18, image20, image21, image22, image23; diagramas distintos y dependientes de modelo. Validación OEM obligatoria.
- **M7 motocicletas/CDI:** image25, image26, image27, image28, image30, image31; ejemplos específicos, sujetos a revisión técnica y de seguridad.
- **Reutilización/exclusión:** image24 (p229 y p260) es duplicado exacto de `warning_icon.png`; no crear copia. image4 también aparece dos veces en la fuente.
- No se encontraron assets equivalentes exactos para los medios restantes. No se modificó código ni se publicaron nuevas figuras.
- **Plan:** `documentos/gestion/Plan_implementacion_UX078.md`.
- **Siguiente:** validación de QR y verificación OEM por familia de diagramas antes de autorizar integración.


## MAN-UX-PARTV-QR-010 — decodificar y verificar QR de Parte V
- **Estado:** decodificación y trazabilidad completadas; publicación de enlaces bloqueada hasta verificar externamente disponibilidad, contenido y autorización.
- Fuente: artifact 15596249451 / run 46871152142; medios originales image10, image11, image12 e image29; mapa de contexto DOCX con párrafos y SHA-256.
- image10 (p69; SHA-256 `12a4bfbdf13946ebc4a16c73f81d3701da10bf319928144db7ed58324048f8aa`) → `https://www.youtube.com/watch?v=gukqmK_ywoU&list=PL_WdHAZ-tPPBbJ4qfnJ1VIa6ctnNPfBoc&index=6`. Contexto: comportamiento de bomba tradicional, voltaje con motor encendido/apagado.
- image11 (p78; SHA-256 `53c4ab90801f06268ea3135f47d48e747a2f8f1304951328561e9bdf69ed6599`) → `https://youtu.be/Cn7qpCiL9WU?si=B57HKXcJMvaLt-jK`. El texto fuente dice «Escanea este código QR para ver el video» y continúa con bomba tipo ignición.
- image12 (p96; SHA-256 `dd9d6f3e71a6e8eeae06652d1fb1ed0fc4b977d6468a1c25b2e7cc74b55fbd13`) → `https://www.youtube.com/watch?v=qtF-RcteLsk&list=PL_WdHAZ-tPPBbJ4qfnJ1VIa6ctnNPfBoc&index=2`. Contexto: identificación de línea con multímetro y puertas cerradas; sección exacta pendiente de cotejo global.
- image29 (p253; SHA-256 `2b255c6cd7fa59c2b314efb41be449b9f61d56c749b9bfaaf654acb77f03a8`) → `https://youtu.be/IfSSr1jprfs?si=5DtpX2IAdShgsib6`. Contexto: consideraciones del método de apagado en motocicletas.
- Decodificación 4/4 PASS; destino HTTPS/YouTube 4/4 PASS; contexto de origen 4/4 recuperado. Título, disponibilidad actual, contenido real y derechos NO VERIFICADOS. No convertir a enlaces publicados ni atribuir títulos sin inspección del video y autorización.
- No hay cambios de código/assets. Plan UX079.


## MAN-UX-SAFETY-011 — retirar la prueba invasiva de identificación de ignición en M7
- **Fase:** P0 — seguridad y exactitud técnica.
- **Estado:** auditoría completada; corrección bloqueada por aprobación técnica/OEM.
- **Hallazgo:** `modulos/modulo7.html`, bloque «Prueba de confirmación de Ignición» (línea 361), recomienda cortar el cable sospechoso e intentar encender el vehículo para identificarlo. No es un método general seguro y puede provocar daños o afectar módulos electrónicos.
- **Requisito inicial:** retirar la instrucción invasiva o sustituirla por una advertencia de no cortar ni intervenir conductores no identificados.
- **Requisitos derivados:** la redacción debe indicar que la identificación requiere documentación OEM específica y revisión técnica autorizada; no incluir pinouts, colores, puentes, puntos de corte ni pruebas invasivas. No proponer un procedimiento de medición alternativo sin validación.
- **Dependencia obligatoria:** aprobación del responsable técnico y documentación OEM aplicable antes de modificar contenido técnico, según la consolidación P0.
- **Auditoría:** hallazgo confirmado en M7 línea 361; evidencia histórica en Auditoría.md líneas 735, 871, 1149 y 1659. No se encontraron en este entorno fuentes OEM que autoricen un procedimiento alternativo.
- **Respaldo:** blob exacto M7 `f2a07294533cfc709e2d1d330e17dbede6c4c94d`.
- **Plan:** `documentos/gestion/Plan_implementacion_UX080.md`.
- **Pendiente:** aprobación técnica/OEM; luego implementar el texto mínimo, comparar contra respaldo, revisar y probar.


## MAN-UX-RECEPTION-012 — completar identidad documental y seguridad de recepción en M3
- **Fase:** P1 — cobertura editorial de recepción.
- **Estado:** QA responsive y teclado completados con Chromium run 47111390734 (M3, 390/1366); 0 overflow, imágenes rotas, alt ausentes o errores JS. Lector de pantalla sigue pendiente; la tarea permanece parcialmente abierta.
- **Hallazgos:** M3 §6 compara marca, modelo, placa y color, pero no menciona año ni VIN en la lista textual; tampoco explica qué hacer ante discrepancia documental. M3 §3/§6 menciona neutral para transmisión manual, pero no posición P para automática.
- **Fuente y evidencia:** Auditoría.md líneas 1188, 1637 y 1758; presentaciones 1 y 2. La presentación 1 incluye ejercicio de discrepancia de placa con detención/reporte; presentación 2 indica neutral o P según transmisión.
- **Alcance mínimo:** incluir año y VIN en el cotejo textual; indicar que ante discrepancia se detenga la recepción y se reporte al supervisor para aclaración; precisar neutral para transmisión manual y P para automática, conservando freno de estacionamiento.
- **Restricciones:** no inventar pasos Smart Key ni secuencias de encendido; no cambiar campos del formulario ni procedimientos eléctricos; preservar imágenes, IDs, estructura y resto del texto.
- **Respaldo exacto M3:** blob `8de683ab8aeb659e42b17751678a50761a1ce767`.
- **Plan:** `documentos/gestion/Plan_implementacion_UX081.md`.


### Resultado MAN-UX-RECEPTION-012 — implementación M3
- **Implementación:** la verificación textual ahora incluye marca, modelo, color, año de fabricación, placa y VIN; ante discrepancias se detiene la recepción y se reporta al supervisor; se precisa neutral para transmisión manual y P (Parking) para automática, con freno de estacionamiento en ambos casos.
- **Alcance:** solo se modificaron tres frases del texto M3. Smart Key, formularios, imágenes, CSS, JS, IDs y el resto del contenido permanecen intactos.
- **Comparación inversa:** PASS; al restaurar los tres fragmentos originales, M3 coincide exactamente con el respaldo blob `8de683ab8aeb659e42b17751678a50761a1ce767`.
- **Revisión estática:** 0 desbalances de div, 16 IDs, 0 IDs duplicados; tres requisitos presentes.
- **Pendiente:** Code Review independiente, build Pages y QA real de navegador/teclado. La contradicción Smart Key permanece abierta y no se modifica.
- **Commit funcional:** se registra en el checkpoint documental de cierre siguiente.


### Cierre de implementación MAN-UX-RECEPTION-012
- **Commit funcional:** `45ae8d9702acdcc3108cf758a584823679122126`.
- **GitHub Pages:** run 46899989411 SUCCESS; build, deploy y reporte de estado completados.
- **Code Review:** favorable; diff limitado a tres fragmentos respaldados por fuente, sin cambios colaterales.
- **Pruebas:** comparación inversa exacta PASS; 16 IDs, cero duplicados; div balanceados; requisitos año/VIN, discrepancia y posición P presentes.
- **Estado:** implementación aprobada estáticamente y desplegada. QA visual/responsive, teclado y lector de pantalla en navegador real siguen pendientes; no se declaran completados.


## MAN-SRC-011-O — reconciliar matriz de trazabilidad con implementaciones recientes
- **Fase:** auditoría documental y trazabilidad de fuentes.
- **Estado:** auditoría y respaldo completados; actualización documental preparada.
- **Objetivo:** sincronizar la matriz fuente→requisito→módulo→estado con implementaciones verificadas del 2026-12-02, sin reabrir tareas completadas ni cambiar contenido técnico.
- **Alcance:** Parte III en M3/M6/M4 y recepción en M3; actualizar estados de cobertura, dejar explícitos pendientes OEM, QA navegador y derechos de imágenes.
- **Evidencia:** MAN-UX-RECEPTION-012 commit `45ae8d9702acdcc3108cf758a584823679122126`, Pages run 46899989411 SUCCESS; MAN-UX-EDT-146 M6 commit `61588526cfedc667cd3fcfbe404b8b47a175eb61`; registros de integración M3/M4 y auditorías previas.
- **Respaldo exacto:** `Matriz_trazabilidad_fuentes_web.md` blob `4bf5d928dc99d0d0abe14e5614a0dab00218d512`.
- **Restricciones:** conservar entradas históricas; no marcar cobertura completa por similitud temática; no cambiar pinouts, relés, voltajes, Smart Key ni instrucciones dependientes de OEM. Mantener separados implementación estática y QA visual real.
- **Plan:** `documentos/gestion/Plan_implementacion_UX082.md`.

### Resultado MAN-SRC-011-O — matriz sincronizada
- Se añade actualización fechada de Parte III para M3/M4/M5/M6/M7, con estados implementado, parcial y bloqueado.
- Se reflejan los commits de recepción M3 y desmontaje M6; la higiene M6 §6.4 se marca implementada.
- Se conservan bloqueos de batería/mediciones, coaxial/fibra con derechos pendientes, Smart Key y relés 85/86/L200 por revisión OEM.
- No se borran ni reescriben hallazgos históricos. Sin cambios de código/assets.
- **Estado:** actualización documental completada; comparación de prefijo íntegro PASS.


## MAN-SRC-011-P — revisión cruzada de seguridad Partes IV–VI
- **Fase:** auditoría P0 de procedimientos de bloqueo, relés y periféricos.
- **Estado:** auditoría dirigida completada; sin cambios de contenido por dependencias OEM/técnicas.
- **Fuente verificable:** artifact de extracción 15602995648, archivo ZIP SHA-256 `a0a66e1644477cd272bea430ed4e591263d592e7c645402b8115e5c8051e34a4`; textos DOCX Partes IV, V y VI inspeccionados.
- **Alcance:** cotejar relé de motocicletas/CDI, Push Start, corte de bomba/ignición/BCM/arranque, vehículos no aptos, terminales, alimentación, IGN, apertura de seguros, antena y micrófono contra M2/M4/M7/M9.
- **Hallazgos:** M7 conserva instrucciones históricas de relés y prueba invasiva de corte, junto con advertencias nuevas; las advertencias no eliminan ni validan los procedimientos antiguos. M9 presenta criterios generales de suspensión, pero no reproduce toda la lista de modelos restringidos. M2/M4 contienen periféricos y pines generales, sin sustituir fichas OEM por versión exacta.
- **Restricciones:** no editar ni ampliar instrucciones de corte, relés, Smart Key, CDI, bomba, BCM, fusibles, batería, sensores, apertura de seguros o pinouts sin documentación OEM y aprobación técnica. No publicar métodos de vigilancia encubierta; privacidad/consentimiento de audio sigue pendiente.
- **Plan:** `documentos/gestion/Plan_implementacion_UX083.md`.

### Resultado MAN-SRC-011-P — matriz de Partes IV–VI actualizada
- Se cotejan los procedimientos críticos de Parte IV §2.9/§3–6, Parte V §6.5.1–6.5.5 y Parte VI §6.5.6–6.10 contra M2/M4/M7/M9.
- Se confirma que M7 conserva instrucciones históricas de relé, L200, motocicletas y prueba de corte; las advertencias recientes no las retiran ni validan.
- M9 mantiene evaluación general de factibilidad; no se incorporan listas de modelos ni métodos sin validación.
- Privacidad/consentimiento de audio, pinouts de micrófono, antena, relés, CDI, Push Start, bomba, BCM, fusibles y circuitos de puerta permanecen parciales/bloqueados.
- Matriz actualizada con estados explícitos. Sin cambios HTML/CSS/JS/assets.
- **Estado:** revisión dirigida completada; auditoría exhaustiva de Partes IV–VI continúa abierta.

### MAN-UX-WARN-ICONS-001 — clasificación técnica de notas y advertencias visuales
- Prioridad P1. Estado: auditoría completada; pendiente implementación.
- Requisito: warning_icon.png = Nota importante; warning_icon1.png = Precaución o peligro.
- Criterio: advertencia si ignorar el texto puede causar daño al vehículo, error eléctrico/electrónico, conexión incorrecta, funcionamiento inesperado o riesgo de seguridad. Nota importante para recomendaciones, recordatorios, trazabilidad y calidad cuya omisión no genere por sí misma ese riesgo directo. Evaluar consecuencias, no solo etiquetas.
- Auditoría: M1=1, M2=2, M3=3, M4=1, M5=3, M6=0, M7=1, M8=0, M9=1, M10=0. Total 12.
- Cambios previstos: 8 bloques a warning_icon1: M2 (2), M3 (1), M4 (1), M5 (2), M7 (1), M9 (1). Mantener 4 como nota importante: M1 (1), M3 (2), M5 (1).
- No alterar texto técnico, procedimientos, estilos, clases ni layout. M2 conserva una recomendación de conexión directa no validada; cambiar el icono no aprueba ese procedimiento.
- Pruebas: inventario 12; distribución 8/4; assets y rutas; comparación inversa exacta, diff y Code Review. QA visual de navegador pendiente si no hay navegador conectado.

### Resultado MAN-UX-WARN-ICONS-001 — implementación y Code Review
- **Estado:** completada en fase estática.
- Se cambian 8 iconos a warning_icon1.png: M2 (2), M3 (1), M4 (1), M5 (2), M7 (1), M9 (1). Se conservan 4 warning_icon.png: M1 (1), M3 (2), M5 (1).
- Verificación post-cambio: 12 bloques totales; distribución exacta 8 advertencias/peligros y 4 notas importantes. M6/M8/M10 sin bloques iconográficos.
- Code Review del commit 655b0180aeb09b6cb0e0f0f55cc3c20b9a95cd87: seis archivos HTML; ocho cambios de una línea, únicamente src de icono. Sin cambios de texto, CSS, estructura ni lógica.
- Assets warning_icon.png y warning_icon1.png presentes en Git. Rutas relativas comprobadas.
- Comparación inversa: los parches confirman que solo cambia la ruta del icono en los ocho bloques previstos. No se detectan cambios fuera de alcance.
- Limitación: QA visual en navegador real pendiente; la verificación de conteos/rutas es estática.


## MAN-SRC-011-P-MEDIA — revisión visual de medios y seguridad de Parte V
- **Estado:** auditoría visual y documental completadas para el alcance extraído; integración bloqueada por seguridad, OEM y derechos.
- **Fuente:** artifact 15602995648, ZIP SHA-256 `a0a66e1644477cd272bea430ed4e591263d592e7c645402b8115e5c8051e34a4`; texto Parte V SHA-256 `c57d5d12f2c518ebcd81b22a4cfdac38b5e0ce51f724d59e03cf46d2831aaabe`.
- **Medios:** 31/31 inspeccionados visualmente y agrupados por contexto: Push Start, relés, fusibles/fusileras, arneses, QR, señales/indicadores y motocicletas.
- **Hallazgo P0:** M7 línea 361 mantiene la instrucción de cortar un cable sospechoso e intentar arrancar. La revisión de Parte V e imágenes no la valida como método seguro/universal.
- **Riesgos:** apagado remoto, corte de bomba/ignición/BCM, Smart Key, relés, arranque, CDI/Kill Switch y líneas positivas/negativas dependen de vehículo, versión y configuración. Diagramas y fotografías no autorizan extrapolación.
- **QR:** image10/11/12/29 decodificados anteriormente; destino, contenido, título, disponibilidad y derechos continúan sin verificar.
- **Restricciones:** no integrar imágenes de circuitos ni publicar instrucciones de corte, pinouts, secuencias de prueba o conexión de relés sin documentación OEM exacta y aprobación técnica. No cambiar M7 durante esta auditoría.
- **Pruebas:** 31 medios inspeccionados; texto de §§6.5.1–6.5.5 cotejado; M7 línea 361 reconfirmada. Sin cambios funcionales ni pruebas eléctricas.
- **Plan:** documentos/gestion/Plan_implementacion_UX093.md.


## MAN-UX-PARTV-QR-010 — integrar videos de Parte V en reproductores embebidos
- Confirmación del usuario (2026-12-02): los cuatro videos enlazados por los QR son de su propiedad; se retira la dependencia de autorización de terceros.
- Destinos decodificados: image10 → https://www.youtube.com/watch?v=gukqmK_ywoU&list=PL_WdHAZ-tPPBbJ4qfnJ1VIa6ctnNPfBoc&index=6; image11 → https://youtu.be/Cn7qpCiL9WU?si=B57HKXcJMvaLt-jK; image12 → https://www.youtube.com/watch?v=qtF-RcteLsk&list=PL_WdHAZ-tPPBbJ4qfnJ1VIa6ctnNPfBoc&index=2; image29 → https://youtu.be/IfSSr1jprfs?si=5DtpX2IAdShgsib6.
- Se insertan cuatro reproductores youtube-nocookie.com/embed/ en M7: dos junto a corte de bomba, uno junto a Sleep Mode y uno en métodos de apagado de motocicletas. Se añade CSS adaptable 16:9.
- Los videos se presentan como material complementario; no se agregan instrucciones eléctricas ni se modifica el texto técnico de seguridad.
- Pendiente: validar reproductores en navegador real/móvil, disponibilidad pública y permiso de inserción de cada video. Si alguno restringe el embed, conservar enlace directo como alternativa.
- QA estático: cuatro iframes, títulos descriptivos, loading=lazy, privacy-enhanced domain y CSS responsive. No se afirma revisión del contenido audiovisual.


## MAN-UX-IMG-HEIGHT-002 — uniformidad de dimensiones y excepciones de imágenes
- **Fase:** UX096 — normalización editorial y ampliación técnica.
- **Estado:** COMPLETADA. Chromium run 47111390734: en los 20 escenarios productivos M1–M10 × 390/1366, 0 imágenes fuera de 260 px, 0 iconos warning fuera de 34×34 px y 0 iconos remotos fuera de 24 px; 0 overflow.
- **Requisitos iniciales:** verificar todas las imágenes del manual para que compartan una altura visual uniforme y ancho automático, conservando proporción. Excluir los iconos y bloques de advertencia/nota importante de la regla general y definir reglas CSS independientes para ellos. Aumentar moderadamente el tamaño de los iconos de advertencia respecto del tamaño actual.
- **Requisitos derivados:** distinguir fotografía/figura técnica de iconos, logos, capturas, diagramas y reproductores; no deformar imágenes; no imponer una altura que recorte información; revisar desktop y móvil; evitar duplicar selectores CSS; preservar el recurso maestro de advertencia y su reutilización.
- **Auditoría:** inventario estático de M1–M10 completado: 116 etiquetas img, 17 iconos de advertencia, 2 iconos de control remoto y 97 imágenes editoriales; sin estilos inline en las imágenes de módulos. Revisión de dimensiones intrínsecas y estilos calculados en navegador queda pendiente de QA visual real.
- **Criterios de aceptación:** altura consistente para imágenes editoriales comparables; width:auto y object-fit adecuado; excepciones explícitas; iconos de advertencia ligeramente mayores; cero recortes/deformaciones y QA responsive.
- **Restricción:** no cambiar el contenido ni reemplazar assets durante la normalización visual sin tarea y respaldo separados.


### Implementación MAN-UX-IMG-HEIGHT-002 (2026-12-02)
- `assets/css/style.css`: se centraliza la altura de figura editorial en `--manual-editorial-image-height:260px`; las imágenes dentro de `.img-container` conservan `width:auto`, `max-width:100%` y `object-fit:contain`.
- Se eliminan las declaraciones repetidas de altura 260px en reglas específicas de infografías M3, procedimiento/identificación de vehículo, formato de orden e imágenes de `.img-grid-ignition`. Se mantienen límites específicos de ancho (680px/760px) y el diseño de cuadrícula responsive.
- Iconos de advertencia aumentan de 30px a 34px (incluido `flex-basis`) y conservan `object-fit:contain`; siguen fuera de la regla general de figuras. Iconos de control remoto (24px), portada (máx. 420px/300px) y reproductores permanecen con sus estilos independientes.
- Comparación contra respaldo exacto: solo 9 líneas de CSS modificadas; 9 adiciones y 9 eliminaciones según el patch de GitHub. Sin cambios HTML ni assets. El respaldo temporal se eliminó tras revisión.
- Verificación estática: llaves CSS balanceadas, cadenas cerradas, token definido y aplicado, object-fit contain presente, warning-icon 34px, sin selectores duplicados de altura; excepciones de control remoto/portada y media queries conservadas.
- Code review: sin hallazgos bloqueantes en el diff. Riesgo residual: no se ha podido ejecutar QA visual de navegador real para comprobar apariencia y dimensiones calculadas en todos los viewports.
- **Pendiente exclusivamente:** QA visual responsive real (desktop/tablet/móvil), comprobación de figuras especialmente anchas/verticales y de iconos dentro de advertencias. No marcar como QA visual aprobado hasta ejecutarla.

## MAN-UX-IMG-FLOW-003 — alineación contextual de imágenes con los párrafos
- **Fase:** UX096.
- **Estado:** COMPLETADA. Revisión semántica de los 120 contextos de imagen productivos M1–M10; sin ubicaciones ajenas al texto, gaps negativos ni solapamientos. No se requirieron cambios JS/CSS.
- **Requisitos iniciales:** revisar cada imagen junto con el párrafo y su contexto. Las imágenes cuadradas o verticales podrán alinearse a izquierda o derecha para permitir flujo legible del texto. Las imágenes horizontales deberán ubicarse después del texto completo del párrafo y nunca interrumpirlo a mitad.
- **Requisitos derivados:** separar imágenes que actualmente estén anidadas dentro de p/span/encabezados; mantener orden de lectura y relación con su explicación; evitar floats que colapsen contenedores o crucen advertencias/listas; usar layout responsive con apilado en móvil; definir excepciones para secuencias, diagramas anchos, tablas, galerías y figuras que requieren ancho completo.
- **Auditoría pendiente:** inventario de posición DOM, orientación, dimensiones, texto anterior/siguiente, clases, contenedores y módulos afectados.
- **Criterios de aceptación:** cada figura tiene ubicación semántica coherente; texto sin interrupciones ni saltos forzados; imágenes horizontales después del párrafo; orden visual y DOM accesible; pruebas desktop/móvil.


### Auditoría contextual adicional — MAN-UX-IMG-FLOW-003 (2026-12-02)
- Se confirma que image-layout.js consulta `.panel` y `.text-block`, y asigna floats automáticos también a `.img-container` que son hijos directos del panel.
- Riesgo reproducible por estructura DOM: una figura hija directa del panel puede flotar junto al siguiente `.text-block` hermano, aunque el texto pertenezca a otro apartado. En bloques de texto, una figura seguida inmediatamente por un heading también puede flotar junto al nuevo título.
- Diseño correctivo: procesar automáticamente solo figuras dentro de `.text-block`; mantener figuras directas del panel como bloques; permitir float solo cuando la figura está entre párrafos hermanos dentro del mismo bloque de texto. Si no cumple el contexto, renderizar en bloque. Los grupos de figuras consecutivas permanecen como secuencias.
- CSS actual fija altura 260px/ancho automático y 30px para warning-icon; esas reglas se conservan. No cambiar alturas ni excepciones de avisos.
- Respaldo exacto previo JS: `04021c128187bb7d2a619d5e628af8f6432af02c`; CSS: `e536a078c4cb0cfbeee62ff4c37c80761e8d0f8f`. Ambos creados desde el contenido íntegro auditado.
- No se modifican HTML ni recursos. Implementación pendiente de prueba estática, revisión de diff y QA navegador.


### Resultado de corrección contextual MAN-UX-IMG-FLOW-003
- image-layout.js procesa solo figuras hijas de `.text-block`; las figuras directas de `.panel` quedan en flujo de bloque.
- Las figuras cuadradas/verticales solo flotan cuando están entre dos párrafos hermanos del mismo text-block. Si el contexto inmediato es un heading u otro elemento, usan `.figure-block-context` y se muestran como bloque.
- Horizontales siguen como bloque; dimensiones desconocidas como bloque seguro; grupos consecutivos mantienen `.image-sequence`.
- CSS añade `.figure-block-context` al selector de bloque; altura 260px, ancho automático, warning-icon 30px y media queries existentes se conservan.
- Pruebas de invariantes estáticas PASS. Pendiente Node/browser real y QA visual responsive.

- **Pruebas ejecutadas en entorno local:** `node --check assets/js/image-layout.js` PASS; harness DOM simulado PASS para figura vertical entre párrafos, figura junto a heading, horizontal, dimensiones desconocidas, secuencia consecutiva y figura directa de panel sin procesar.
- **Limitación:** el harness no sustituye QA visual real ni prueba de viewport en navegador.

## MAN-UX-STRUCTURE-004 — orden lógico y pedagógico del manual
- **Fase:** UX096.
- **Estado:** auditoría estructural estática completada; pendiente resolver la secuencia pedagógica M4/M5/M6 y QA de navegación real.
- **Requisitos iniciales:** colocar introducción al principio y glosario de términos al final del manual; revisar y reordenar el resto del contenido siguiendo una progresión técnica y pedagógica.
- **Requisitos derivados:** definir estructura global portada → introducción/presaberes → fundamentos → preparación/herramientas → instalación/configuración → diagnóstico/verificación → referencias/glosario; validar enlaces, IDs, anchors, índice principal y navegación lateral; conservar referencias cruzadas y numeración; evitar duplicar conceptos.
- **Auditoría pendiente:** árbol de páginas, secuencia actual de módulos y secciones, dependencias didácticas, referencias cruzadas, TOC y comportamiento de navegación.
- **Criterios de aceptación:** orden aprobado y documentado; navegación actualizada; enlaces y anchors íntegros; glosario al final; introducción al inicio; pruebas de navegación directa y sidebar.

## MAN-UX-PRESABERES-BUSCAM-001 — ampliar conceptos BUS, CAN, HighCam y LowCam
- **Fase:** UX096 — investigación técnica.
- **Estado:** auditoría interna de fuentes completada; investigación oficial y confirmación terminológica pendientes.
- **Requisitos iniciales:** ampliar presaberes con explicaciones sencillas de líneas BUS/CAM (confirmar si «CAM» es la denominación correcta o si se refiere a CAN), HighCam y LowCam: qué son, para qué sirven y su relación con sistemas de seguridad y GPS.
- **Requisitos derivados:** explicar conceptos sin convertirlos en instrucciones de conexión; diferenciar CAN bus, redes/módulos de carrocería y señales discretas; aclarar terminología HighCam/LowCam según fabricante/arquitectura, no asumir significado universal; incluir ejemplos, límites y glosario; citar manuales técnicos oficiales y documentación de fabricantes.
- **Auditoría pendiente:** localizar el apartado de presaberes, terminología existente y cobertura M1–M10; identificar si HighCam/LowCam son señales de cámara, CAN-H/CAN-L u otra nomenclatura del contexto original antes de redactar.
- **Criterios de aceptación:** conceptos correctos, simples, contextualizados y citados; distinguir evidencia de fabricante de explicación general; no inferir pines, voltajes ni compatibilidad universal.

## MAN-UX-IMG-GAPS-001 — inventario de imágenes y diagramas faltantes
- **Fase:** UX096.
- **Estado:** auditoría visual inicial completada; reutilización segura en M6 implementada; brechas restantes pendientes de derechos y validación OEM.
- **Requisitos iniciales:** elaborar una lista de imágenes, diagramas e ilustraciones contextuales que faltan en módulos sin apoyo visual suficiente.
- **Requisitos derivados:** registrar módulo/sección, concepto a ilustrar, tipo de recurso, propósito didáctico, fuente requerida, estado de derechos, prioridad y nombre recomendado; reutilizar assets ya publicados cuando sean equivalentes; diferenciar ilustración conceptual de diagrama eléctrico OEM; no inventar pinouts ni cableados.
- **Criterios de aceptación:** inventario priorizado y trazable; faltantes confirmados por inspección; fuentes y derechos identificados; recursos críticos bloqueados hasta validación OEM.

## MAN-UX-NAV-INDEX-001 — conservar sidebar al volver al índice principal
- **Fase:** UX096 — navegación.
- **Estado:** COMPLETADA. QA Chromium confirma sidebar visible al volver al índice en escritorio y comportamiento móvil correcto.
- **Requisitos iniciales:** al activar «Volver al índice principal», navegar al inicio como ahora, pero conservar visible el panel lateral de contenido en escritorio.
- **Requisitos derivados:** determinar si el cierre procede de lógica de navegación, detección de viewport, estado persistente o inicialización; mantener el comportamiento móvil actual salvo necesidad; no romper deep links, hash, foco, accesibilidad ni navegación entre módulos.
- **Criterios de aceptación:** en escritorio el índice carga con sidebar visible y estado correcto; navegación directa y retorno funcionan; en móvil el panel conserva el comportamiento responsive previsto; sin duplicar listeners ni estados.

## MAN-UX-ELEC-VEHICLE-001 — ampliar características electrónicas por marca y arquitectura
- **Fase:** UX096 — investigación técnica y ampliación editorial.
- **Estado:** registrada; investigación OEM pendiente.
- **Requisitos iniciales:** ampliar la sección de características electrónicas de marcas ya incluidas y nuevas marcas; investigar gestores/sensores de energía que monitorizan el polo negativo de batería (ejemplos BMW y Mercedes-Benz), módulos IPDM E/R de Nissan Frontier NP300, Mitsubishi L200, ZNA Rich 6/7 y otras características o curiosidades técnicas útiles.
- **Requisitos derivados:** explicar función y arquitectura a nivel conceptual; diferenciar IBS/Battery Sensor, gestión de energía, distribución inteligente de potencia, IPDM E/R y módulos equivalentes; registrar marca/modelo/año/mercado cuando el fabricante limite la aplicación; priorizar manuales de taller, boletines y documentación oficial OEM; evitar asignaciones de pines, procedimientos de bypass o afirmaciones universales.
- **Auditoría pendiente:** revisar contenido actual de M10 y referencias por fabricante/modelo; construir matriz marca/modelo/sistema/fuente/alcance/estado de validación.
- **Criterios de aceptación:** cada afirmación técnica con fuente oficial identificable; aplicación delimitada; lenguaje pedagógico; curiosidades separadas de requisitos de instalación; sin recomendaciones de desconexión o intervención eléctrica no aprobadas.

## MAN-UX-OBD2-TOOLS-001 — módulo de multímetros y escáneres OBD-II
- **Fase:** UX096 — herramientas de diagnóstico.
- **Estado:** registrada; investigación de manuales y compatibilidad pendiente.
- **Requisitos iniciales:** crear un módulo para multímetros y escáneres OBD-II; explicar lectura y borrado de códigos de falla con y sin escáner; documentar específicamente Steren SCAN-03 y variantes, conexión Wi-Fi/Bluetooth y aplicaciones compatibles como Torque y EOBD Facile.
- **Requisitos derivados:** confirmar variantes exactas del hardware y protocolo de conexión; distinguir OBD-II genérico de funciones propietarias; identificar Android/iOS, Bluetooth clásico/BLE/Wi-Fi, alimentación, emparejamiento, permisos y perfiles de conexión según manual; documentar compatibilidad real de Torque y EOBD Facile con adaptador/protocolo; explicar DTC, freeze frame, readiness y diferencia entre borrar códigos y reparar la causa; describir métodos sin escáner solo cuando sean oficiales y seguros.
- **Auditoría pendiente:** revisar M5, contenido existente de herramientas, Steren SCAN-03 y variantes, manuales oficiales del fabricante, documentación oficial de Torque/EOBD Facile y requisitos por sistema operativo.
- **Criterios de aceptación:** instrucciones verificadas por variante; fuentes oficiales; pasos de conexión reproducibles; advertir que borrar DTC no repara la falla ni debe hacerse antes de registrar datos; no proponer puentes ni secuencias de autodiagnóstico específicas sin fuente del vehículo.

**Nota de numeración:** el usuario proporcionó los puntos 1–6 y 8–9; no se creó un punto 7 inexistente. Son ocho tareas nuevas registradas.


### Actualización MAN-SRC-011-P — comprobación de persistencia (2026-12-02)
- **Estado:** revisión cruzada dirigida actualizada; auditoría exhaustiva abierta.
- M2/M4/M7/M9 cotejados contra matriz K. M7 mantiene la prueba invasiva de ignición en líneas 367–370; configuración de relé/L200 2025 en 120–139; método de motocicleta en 168–180; y afirmación no validada sobre «el más seguro en carretera» para corte de arranque.
- M9 conserva criterios generales de factibilidad/suspensión, sin listado de modelos. M2/M4 no contienen política de privacidad/consentimiento de audio.
- No se modifica código ni contenido técnico. Se mantiene P0 y bloqueos OEM; solicitar diagrama por modelo/año/versión/mercado y aprobación técnica.


### Auditoría inicial MAN-UX-IMG-HEIGHT-002 / MAN-UX-IMG-FLOW-003 (2026-12-02)
- **Alcance:** CSS global y diez módulos M1–M10; revisión estática de selectores, atributos img, contenedores y anidación en párrafos.
- **Inventario:** 108 etiquetas img en total: M1=1, M2=17, M3=33, M4=16, M5=30, M6=0, M7=10, M8=0, M9=1, M10=0. De ellas, 12 son iconos warning (M1=1, M2=2, M3=3, M4=1, M5=3, M7=1, M9=1) y 96 son figuras/recursos no warning.
- **CSS:** regla global img establece max-width:100%, height:auto; .img-container img usa max-height:340px en escritorio y 280px en móvil, pero no una altura visual uniforme. Hay excepciones específicas con max-height:none/360px y estilos de portada. .warning-icon mantiene 24×24 px. Las clases .figure-float/.figure-float-right y .image-sequence existen en CSS pero no se utilizan en M1–M10.
- **Posición:** no se detectaron imágenes anidadas dentro de etiquetas <p> en los diez archivos; todas las figuras revisadas usan .img-container. Sin embargo, los contenedores aparecen dentro de bloques .text-block y pueden quedar entre párrafos o entre texto que conceptualmente pertenece al mismo apartado. El selector de float no está aplicado, por lo que no existe actualmente flujo lateral real.
- **Módulos sin figuras:** M6, M8 y M10 no contienen imágenes. M1/M9 solo contienen iconos de advertencia.
- **Limitación:** la orientación/dimensiones intrínsecas y el ajuste visual de cada archivo no pueden aprobarse solo con HTML/CSS estático; requiere inventario binario/visual y QA navegador. El recuento de «figuras» excluye 12 iconos warning.
- **Decisión:** no modificar CSS/HTML en esta auditoría. La implementación deberá clasificar formato/orientación y conservar excepciones para diagramas horizontales, secuencias, logos, advertencias, formularios y embeds.


### Resultado preliminar MAN-UX-IMG-GAPS-001 — inventario de recursos visuales faltantes
- **Archivo:** documentos/gestion/IMAGENES_FALTANTES_MODULOS.md.
- **Auditoría:** M6/M8/M10 tienen cero imágenes; M1/M9 solo iconos de advertencia, sin figuras contextuales.
- **Propuestas:** M1 GNSS y red CAN conceptual; M6 herramientas de desmontaje, secuencia de clips/conectores, protección, almacenamiento y limpieza; M8 flujo de diagnóstico no invasivo, iconografía de síntomas y registro; M9 factibilidad y categorías de vehículos; M10 gestión de energía, sensor de batería terminal negativo e IPDM E/R.
- **Restricciones:** diagramas BMW/Mercedes/Nissan/Mitsubishi/ZNA bloqueados hasta manual OEM por modelo/año/mercado; no incluir pines, cableados, tensiones ni ubicaciones sin fuente. Recursos originales/licencia verificable y alt text obligatorios.
- **Estado:** inventario preliminar creado; cotejo visual y fuentes oficiales pendientes.


### MAN-UX-NAV-INDEX-001 — auditoría e implementación inicial (2026-12-02)
- **Auditoría:** index.html contiene toggle + portal-sidebar + portal-container. En CSS, .portal-sidebar estaba oculto por defecto en todos los tamaños y solo aparecía con .is-open; al navegar desde cualquier módulo a ../index.html se carga un documento nuevo y se pierde el estado abierto. navigation.js inicializa aria-hidden según viewport, pero no restaura el panel del índice. En módulos, el sidebar global de escritorio sí está visible.
- **Respaldo:** contenido exacto previo de assets/css/style.css conservado para comparación; blob 0da2d27279463351894c93e0ebb66f84249e75ae.
- **Cambio:** media query min-width:851px para presentar el índice como layout de dos columnas, sidebar sticky visible, altura máxima con scroll y ocultar el toggle en escritorio. En móvil permanece el panel desplegable existente.
- **Estado:** implementación CSS inicial; pruebas de navegador desktop/móvil y comparación inversa pendiente.


### Resultado MAN-UX-NAV-INDEX-001 — Code Review estático
- **Estado:** implementación CSS y revisión estática completadas; QA visual en navegador pendiente.
- Diff del commit 3701611cfe381638eb5b58170d3ce4d8d533b7e7: únicamente ocho líneas añadidas al final de assets/css/style.css; prefijo previo idéntico al respaldo (14,061 caracteres). No cambia JS, HTML, reglas móviles ni estilos de módulos.
- **Pruebas:** balance de llaves CSS PASS; breakpoint >=851px PASS; grid de dos columnas PASS; sidebar display:block y sticky PASS; toggle oculto en escritorio PASS; reglas de drawer móvil preservadas PASS; index.html contiene el sidebar PASS; módulos conservan enlace ../index.html PASS; navigation.js sin cambios.
- **Code Review:** Blocking 0; Non-blocking 0; Nitpicks 0 en el diff CSS. No se declara prueba visual real ni despliegue.
- **Pendiente:** verificar visualmente índice y navegación en escritorio/tablet/móvil, especialmente altura del sidebar, scroll interno, ancho del contenido y comportamiento del drawer móvil.


### Auditoría inicial MAN-UX-STRUCTURE-004 — orden del contenido (2026-12-02)
- **Módulos:** títulos actuales M1 Introducción; M2 Sistemas GPS; M3 Preparación; M4 Arnés y conexiones; M5 Seguridad y herramientas; M6 Desmontaje; M7 Señales y relés; M8 Configuración y diagnóstico; M9 Casos especiales; M10 Fabricantes.
- **Hallazgo confirmado:** M1 contiene el apartado acordeón «Términos y Conceptos Claves» dentro de la sección introductoria, antes de fundamentos de electrónica vehicular. El glosario incluye 18 entradas y no está al final del manual.
- **Dependencia:** el índice lateral se genera en navigation.js leyendo diez módulos y sus acordeones; trasladar el glosario a M10 puede conservar el total de módulos, pero requiere IDs nuevos/únicos, anchor, TOC y referencias cruzadas. Crear M11 exigiría ampliar el cargador de módulos y la cantidad fija de 10.
- **Orden actual:** la progresión general parte de fundamentos GPS, continúa por modelos, preparación, arnés, herramientas, desmontaje, señales/relés, diagnóstico y casos especiales/fabricantes. La reubicación del glosario es una acción clara; cualquier reordenación adicional requiere matriz de prerrequisitos y no debe hacerse solo por intuición.
- **Estado:** auditoría inicial; no se modifican módulos ni navegación. Pendiente definir estructura objetivo y revisar dependencias/anchors antes de mover secciones.


### Corrección de auditoría MAN-UX-IMG-HEIGHT-002 / MAN-UX-IMG-FLOW-003 — lógica dinámica (2026-12-02)
- **Archivo adicional:** assets/js/image-layout.js (blob verificado en rama; contenido inspeccionado).
- **Corrección del hallazgo previo:** aunque las clases figure-float/image-sequence no aparecen escritas en el HTML, image-layout.js las agrega dinámicamente al cargar la página. Por tanto, sí están activas en ejecución.
- **Comportamiento actual:** cada .img-container individual dentro de .panel/.text-block recibe float alternado izquierda/derecha, sin consultar ancho/alto ni orientación. Dos o más contenedores consecutivos se agrupan en .image-sequence. Esto puede hacer que imágenes horizontales floten junto al texto, contrario al requisito del usuario, y la alternancia no considera el contexto del párrafo.
- **Impacto:** causa probable de interrupciones de lectura/espacios o distribución inadecuada. El selector .img-container img limita max-height pero no garantiza altura uniforme. warning-icon queda fuera de .img-container y conserva 24×24 px.
- **Decisión técnica preliminar:** reemplazar alternancia ciega por clasificación de proporción/orientación y contexto: cuadradas/verticales pueden flotar a un lado; horizontales deben quedar después del párrafo completo; grupos/secuencias deben conservar orden y no dividirse. En móvil, figuras apiladas. Requiere auditoría visual y respaldo de CSS/JS/HTML antes de implementación.
- **Estado:** auditoría estática de lógica completada; no se modifica código. Se corrige expresamente el registro anterior que indicaba que las clases no se usaban: no están declaradas en HTML, pero sí se aplican desde JS.


### MAN-UX-IMG-FLOW-003 — auditoría previa y respaldo (2026-12-02)
- **Archivos auditados:** assets/js/image-layout.js (23 líneas) y assets/css/style.css (hoja compartida).
- **Causa:** el script alterna float izquierda/derecha sin leer dimensiones intrínsecas; las imágenes horizontales reciben el mismo tratamiento que las verticales/cuadradas. Los grupos consecutivos sí se agrupan en secuencia.
- **Cambio delimitado:** clasificar por `naturalWidth/naturalHeight` después de cargar; horizontal ratio >=1.25 en bloque; cuadrada/vertical en float lateral de escritorio; grupos en bloque; sin dimensiones en bloque seguro. No mover nodos ni cambiar orden DOM.
- **Respaldo:** `documentos/gestion/respaldo/2026-12-02_MAN-UX-IMG-FLOW-003/` contiene copia exacta de ambos archivos originales.
- **Estado:** auditoría y respaldo completados; implementación y pruebas pendientes.


### Resultado MAN-UX-IMG-FLOW-003 — implementación y pruebas estáticas (2026-12-02)
- `assets/js/image-layout.js`: sustituye la alternancia ciega por clasificación según `naturalWidth/naturalHeight`, esperando carga/error de la imagen. Ratio <1.25 (cuadrada/vertical) = float alternado; ratio >=1.25 (horizontal) = bloque con clear both; dimensiones desconocidas = bloque seguro; grupos consecutivos = `.image-sequence`.
- `assets/css/style.css`: añade únicamente reglas para `.figure-block-horizontal` y `.figure-block-unknown`. El contenido CSS previo permanece idéntico al respaldo; adición limitada a 238 caracteres. No se alteran excepciones existentes, warning-icon, grids ni reglas móviles.
- Cobertura: M1–M10 cargan `image-layout.js`.
- Pruebas: `node --check` PASS; simulación DOM PASS para imagen cuadrada, vertical, horizontal, dimensión desconocida, agrupación y orden; balance de llaves CSS PASS; respaldo exacto JS/CSS PASS; diff CSS restringido PASS.
- Code Review estático: sin defectos bloqueantes identificados en el cambio delimitado. Sin navegador real no se declara QA visual.
- **Pendiente:** inspección semántica por módulo de los casos donde el texto de `.text-block` se encuentra fragmentado alrededor de una imagen; confirmar que las figuras horizontales quedan tras el párrafo completo; probar desktop/tablet/móvil y revisar floats con listas/advertencias.


### Resultado MAN-UX-IMG-HEIGHT-002 — implementación y revisión estática (2026-12-02)
- Figuras dentro de `.img-container`: altura CSS común de 260px, `width:auto`, `max-width:100%` y `object-fit:contain`; se conserva proporción y no se recorta contenido. Secuencias, grid de encendido, infografías M3 y formato de orden de trabajo armonizados a 260px.
- Iconos `.warning-icon`: pasan de 24×24px a 30×30px con flex-basis 30px. Los iconos siguen fuera de la regla general; warning-box/nota importante conserva estructura.
- Cover/branding fuera de `.img-container` y embeds permanecen sin cambios.
- Pruebas: reconstrucción inversa exacta contra respaldo PASS; balance CSS PASS; verificadas reglas para base, secuencias, grid, cuatro infografías y formato de orden; no quedan límites móviles 280px redundantes. Code Review estático sin defectos bloqueantes detectados.
- **Limitación:** no se ha renderizado en navegador. Las imágenes panorámicas pueden reducir su altura renderizada al limitarse por ancho; comprobar legibilidad en desktop y móvil antes de cerrar.


### Resultado MAN-UX-STRUCTURE-004 — reubicación del glosario (2026-12-02)
- Se trasladó íntegro el acordeón/panel con 18 términos desde M1 al final de M10, como sección 10.4. Nuevo id: `m10-glosario-terminos`.
- M1 queda con «1. Control documental y presaberes» y «2. Fundamentos de Electrónica Vehicular»; no se alteró el texto de las 18 definiciones.
- El índice lateral sigue cargando diez módulos; el TOC enumera los acordeones por orden y ahora incluye el glosario como cuarto tema de M10. No fue necesario modificar navigation.js ni main.js.
- Pruebas estáticas: M1 sin glosario, M10 con 10.4 como último acordeón, 18 entradas conservadas, id antiguo ausente en M1–M10, pareja botón/panel intacta, cargador fijo de diez módulos intacto. PASS.
- **Pendiente:** QA visual/navegación directa en navegador; posibles enlaces externos antiguos al id `m1_terminos_y_conceptos_claves` no pueden verificarse en el repositorio.


### MAN-UX-PRESABERES-BUSCAM-001 — auditoría interna inicial (2026-12-02)
- **M2:** sección 17 «Electrónica Automotriz Moderna: Redes CAN/LIN» solo dice que los vehículos usan redes multiplexadas, define CAN BUS como par trenzado (H/L) y describe BCM como «fuente ideal de señales de seguros». El contenido es demasiado breve y la última afirmación requiere matiz técnico: BCM es un módulo de control, no un punto universal de toma de señales.
- **M5:** describe par trenzado, coaxial y fibra óptica en el contexto de identificación visual, pero no desarrolla CAN-H/CAN-L ni su relación con GPS.
- **M7:** advierte no intervenir líneas CAN/multiplexadas; menciona CAN en el apartado de identificación de cables. No explica función diferencial ni relación con módulos de seguridad.
- **HighCam, LowCam y «BUS CAM»:** no aparecen como términos en M1–M10. No se puede confirmar si «CAM» es un error por CAN o una nomenclatura de otra tecnología.
- **Dependencia crítica:** el plan exige documentación oficial. En esta sesión no hay herramienta de búsqueda web externa disponible; GitHub search devolvió `incomplete_results=true` sin resultados, por lo que no constituye evidencia de ausencia. No se inventan fuentes ni se sustituyen por blogs.
- **Propuesta pendiente de investigación:** distinguir CAN bus, CAN High/CAN Low (CAN-H/CAN-L), LIN y posibles buses/cámaras; definir HighCam/LowCam solo después de identificar fabricante, dispositivo o contexto. Explicar a nivel conceptual cómo los módulos de seguridad intercambian mensajes y cómo un GPS puede interactuar indirectamente con el vehículo, sin instrucciones de conexión ni pinouts.
- **Estado:** auditoría interna completada; redacción e implementación bloqueadas hasta identificar qué significa «HighCam/LowCam» y consultar fuentes oficiales.


### MAN-UX-ELEC-VEHICLE-001 — auditoría interna inicial (2026-12-02)
- **M10:** contiene solo tres apartados breves (VAG, Toyota/Lexus y BMW/Mini), con advertencias generales de consultar documentación OEM. No hay ficha técnica de BMW IBS/sensor de batería en borne negativo, Mercedes-Benz, IPDM E/R Nissan, Mitsubishi L200 ni ZNA Rich 6/7.
- **Búsqueda M1–M10:** «gestión de energía» aparece una vez en M10; «IBS» aparece una vez en M5 sin desarrollar gestión energética; no aparecen «IPDM», «sensor de batería», «terminal negativo», «Steren» ni modelos ZNA como contenido técnico de M10.
- **Diseño requerido:** matriz marca/modelo/año/mercado/sistema/fuente OEM/alcance/estado. Explicar conceptualmente sensores de batería/gestión energética y módulos de distribución inteligente, sin asignaciones de pines ni procedimientos de desconexión.
- **Investigación externa:** no hay búsqueda web externa disponible en esta sesión. No se incorporan afirmaciones sobre BMW/Mercedes/Nissan/Mitsubishi/ZNA ni se inventan fuentes.
- **Estado:** auditoría interna completada; investigación OEM y redacción pendientes.

### MAN-UX-OBD2-TOOLS-001 — auditoría interna inicial (2026-12-02)
- **M5:** incluye apartado «Multímetro digital» y menciones generales a scanner/códigos de falla; no se identifican instrucciones específicas de OBD-II, lectura/borrado, freeze frame, readiness ni emparejamiento de adaptadores.
- **Búsqueda M1–M10:** no aparecen Steren SCAN-03, Torque ni EOBD Facile; «OBD-II/OBD2» no aparece como término. «scanner» aparece una vez en M5 y «multímetro» en M1/M3/M5/M7.
- **Requisitos de investigación:** confirmar número de modelo/revisión del SCAN-03, radio Bluetooth clásico/BLE/Wi-Fi, perfil/protocolo, app y sistema operativo. Distinguir lectura, registro y borrado de DTC; explicar freeze frame/readiness y advertir que borrar códigos no repara la causa.
- **Investigación externa:** no hay búsqueda web externa disponible en esta sesión; no se afirma compatibilidad de SCAN-03 con Torque/EOBD Facile ni se inventan pasos de conexión.
- **Estado:** auditoría interna completada; manual del fabricante y documentación oficial de apps pendientes.


## MAN-UX-IMG-LOCK-001 — iconos pequeños de cierre y apertura de seguros
**Estado:** COMPLETADA. Los dos iconos individuales están integrados en sus menciones correctas y el QA Chromium global valida M7 sin imágenes rotas ni alt ausentes.

- **Auditoría M1–M10:** las menciones que realmente instruyen pulsar un botón del control remoto se localizan en M7: §16, paso 5 (cierre, dos pulsaciones) y el párrafo de Nota técnica adicional (apertura, dos pulsaciones para desactivar la alarma). M2 describe señales de apertura/bloqueo, M3 registra/verifica funciones y M4 incluye checklist; no ordenan pulsar los botones del control remoto.
- **Ubicación:** icono de cierre inline junto al texto del paso 5; icono de apertura inline junto a la mención de presionar dos veces apertura. El WebP combinado actual aparece como bloque después de la lista y no reemplaza los iconos inline.
- **Assets:** el árbol recursivo del HEAD confirma `m7_sleep_mode_locks.webp` y no contiene `m7_sleep_mode_locks.png` ni `m7_sleep_mode_unlocks.png`. No se integran recursos inexistentes ni se recorta/reconstruye el WebP combinado.
- **Dependencia:** recibir los dos PNG originales para validar dimensiones, transparencia y contenido. Después, reemplazar el WebP combinado si las dos imágenes individuales cubren sus usos.
- **Criterios de layout:** clase inline dedicada, altura visual compacta, ancho automático, `vertical-align:middle`, margen lateral mínimo, sin afectar altura de línea; alt breve y contextual.
- **Fase:** auditoría e integración editorial de iconos de controles del vehículo.
- **Estado:** COMPLETADA. El icono lock está junto a «Accione el cierre remoto» y el icono unlock junto a la instrucción de apertura.
- **Recursos indicados:** `assets/images/m7_sleep_mode_locks.png` (botón de cierre) y `assets/images/m7_sleep_mode_unlocks.png` (botón de apertura). En el HEAD actual solo existe `m7_sleep_mode_locks.webp`; los dos PNG solicitados aún no aparecen en el árbol de la rama.
- **Alcance:** sustituir el recurso anterior por los dos iconos individuales; insertarlos junto a cada mención explícita a pulsar cierre/apertura en el control remoto, incluyendo M7 §16 y otras ubicaciones equivalentes verificadas.
- **Diseño:** iconos inline pequeños, proporción preservada, alineación vertical armónica con la línea de texto, sin alterar altura de línea ni deformar párrafos; responsive.
- **Restricciones:** no inventar ni reconstruir los PNG; no insertar un icono de cierre en instrucciones de apertura ni viceversa; no alterar procedimientos técnicos.
- **Criterios:** archivos fuente disponibles y verificados; todas las menciones mapeadas; referencias correctas; alt contextual; CSS específico solo si es necesario; diff mínimo, comparación inversa, Code Review y pruebas responsive.
- **Dependencia:** resuelta; ambos PNG originales están en `assets/images/` y sus referencias cargan correctamente. Plan UX097.

## MAN-UX-INDICATORS-001 — uso contextual de testigo de motor y EPC
**Estado:** COMPLETADA. Chromium run 47120405152 valida M3 y M7 en 390/1366; EPC y testigo de motor cargan en su contexto, con alt, sin imágenes rotas, overflow ni errores JS.

- **M3:** `m3_giro_llave_y_testigos.webp` ya aparece en «Referencias visuales adicionales» del procedimiento de encendido; `m1_inspeccion_de_vehiculo_11.png` muestra varios testigos, incluido Check Engine, después del apartado de verificación de testigos del tablero.
- **M7:** `m7_testigo_motor.webp` ya aparece junto a la nota «Ejemplo visual de testigo de avería del motor; los indicadores pueden variar según el vehículo», en el contexto de posibles testigos al evaluar el método de corte a bomba.
- **EPC:** no se encontró mención literal EPC en M1–M10 ni un asset con nombre EPC en el árbol de imágenes revisado. No se sustituye EPC por Check Engine ni se inventa un indicador.
- **Decisión:** conservar las tres referencias existentes en sus ubicaciones; no duplicar recursos ni crear iconografía sin fuente y licencia.
- **Fase:** auditoría visual y semántica de indicadores del tablero.
- **Estado:** registrada; inventario contextual pendiente.
- **Alcance:** revisar las menciones a testigo de motor, avería del motor y EPC en M1–M10; reutilizar los recursos existentes solo cuando el significado y el contexto coincidan.
- **Recursos conocidos:** `assets/images/m7_testigo_motor.webp` ya existe y está integrado en M7 como ejemplo. No se localizó todavía un asset EPC dedicado en el inventario de nombres del HEAD.
- **Restricciones:** no presentar el testigo como universal; no inferir que EPC y check-engine son equivalentes; indicar variación por fabricante/modelo cuando corresponda; no crear iconos OEM sin fuente/licencia.
- **Criterios:** matriz mención→indicador→asset→ubicación; alt y notas referenciales; evitar duplicados; respaldo y revisión antes de editar. Plan UX097.

## MAN-UX-WARN-CLASS-002 — revisión global de notas importantes frente a advertencias
- **Fase:** auditoría de clasificación semántica y riesgo.
- **Estado:** COMPLETADA. Comparación inversa, Code Review y QA automatizado satisfactorios.
- **Requisito:** `warning_icon.png` identifica «Nota importante» (observación relevante); `warning_icon1.png` identifica «Precaución/Advertencia/Peligro» cuando ignorarla pueda causar una falla, daño al vehículo, riesgo de seguridad o consecuencia operativa significativa.
- **Alcance:** revisar cada nota de M1–M10 y clasificarla por consecuencia técnica, no solo por su título actual. Corregir etiqueta/icono cuando la semántica no coincida; conservar las observaciones que no constituyan advertencia.
- **Criterios:** inventario completo con justificación breve de riesgo, 100% de notas clasificadas, referencias de icono correctas, texto técnico preservado salvo aprobación, revisión estática y QA visual. No asumir que la tarea previa MAN-UX-WARN-ICONS-001 cubrió notas fuera de sus 12 bloques.

- **Inventario final:** 21 cuadros `.warning-box` en M1–M10; los 21 tienen icono correcto: 17 advertencias (`warning_icon1.png`) y 4 notas importantes (`warning_icon.png`).
- **Clasificación revisada:** M1 regla de fusibles = nota importante (sin afirmar que Add-a-Fuse sea universal); M2 precaución de terminal negativa y recomendación de conexión directa por falla de conector = advertencias; M3 nota de seguridad crítica = advertencia; las dos notas de formulario/registro = importantes; M4 riesgos de soldadura = advertencia; M5 medición de multímetro y desconexión de batería = advertencias, mantenimiento de herramientas = importante; M7 relé ilustrativo = advertencia; M9 alto voltaje = peligro.
- **Hallazgos fuera de cuadro:** M2 discrepancia 8–36 V frente a etiquetas 8–32 V debe destacarse como advertencia; M5 advertencia sobre batería no desconectada automáticamente y cables SRS/airbag deben destacarse con icono de advertencia; M3 dos cuadros etiquetados «PRECAUCIÓN» describen integridad documental/registro, no peligro inmediato y deben renombrarse «IMPORTANTE» manteniendo icono note.
- **Respaldos exactos:** M2 `a4b85de49a4edf5442ddbcbd9f71f19bb8aaefd6`; M3 `67cc1b96601f64e9dde4b16d3e5f046977bcfdf3`; M5 `1cf9ad6ae0aaf4e52c698738e7e3456d48fa2ca7`.
- **Alcance de implementación:** cambios mínimos de icono/etiqueta y conversión de los avisos de riesgo a warning-box; no reescribir procedimientos ni validar instrucciones técnicas no aprobadas.


### Resultado de implementación
- M2: discrepancia de alimentación 8–36 V frente a etiquetas 8–32 V convertida en PRECAUCIÓN con warning_icon1.
- M3: dos cuadros de formulario/registro renombrados de PRECAUCIÓN a IMPORTANTE; conservan warning_icon.
- M5: cautela sobre desconexión de batería y conductores SRS/airbag convertidas en cuadros de advertencia con warning_icon1.
- No se reescribieron procedimientos ni se cambió la regla Add-a-Fuse. Conteo esperado global: 15 cuadros, 11 advertencias y 4 notas importantes.
- Comparación inversa M2/M3/M5 byte por byte PASS. QA visual navegador pendiente.

- **Verificación estática final:** 21/21 cuadros con icono; M1=1 nota, M2=3 advertencias, M3=1 advertencia/2 notas, M4=4 advertencias, M5=4 advertencias/1 nota, M6=1 advertencia, M7=1 advertencia, M8=2 advertencias, M9=1 advertencia, M10=0. Las dos etiquetas M3 PRECAUCIÓN fueron sustituidas por IMPORTANTE. PASS.

## MAN-UX-DOC-CONTROL-001 — control documental al final del manual
- **Fase:** auditoría y reubicación de control de versiones.
- **Estado:** COMPLETADA. Control documental ubicado en M10 §10.5 y validado en navegador responsive y navegación.
- **Alcance:** ubicar el bloque de control documental al final del manual, conservando la estructura de diez módulos y la navegación existente cuando sea posible.
- **Registros permitidos (exactamente cuatro):**
  1. **Versión 1.0 — Documento PDF:** creación del manual, presaberes, herramientas, diagramas de relés, recepción, revisión, instalación y entrega del vehículo.
  2. **Versión 1.5 — Versión web:** modulación, instrucciones, soluciones de problemas y conceptos de electrónica automotriz.
  3. **Versión 1.6 — Rediseño web:** reestructuración y expansión de conceptos e instrucciones.
  4. **Versión 1.7 — Expansión web:** implementación del uso de herramientas y estrategias para encontrar bloqueos y aperturas.
- **Restricciones:** no añadir versiones, fechas, autores, aprobaciones o cambios no suministrados; conservar solo estos cuatro registros; no eliminar otros controles requeridos sin auditar dependencias. Verificar anchors, TOC y pareja acordeón/panel. Plan UX097.

- **Auditoría M1:** el control de versiones está en el acordeón inicial «1. Control documental y presaberes», dentro del panel `intro_manual_borrador_i`; la tabla contiene tres registros históricos 1.0.0, 2.0.0 y 3.0.0, con columnas de fecha y autor que no forman parte del nuevo requisito.
- **Auditoría M10:** el glosario ya está al final como acordeón 10.4; se puede añadir 10.5 después de ese acordeón y antes del cierre de la sección, sin crear M11.
- **Dependencias:** `navigation.js` descubre dinámicamente todos los `.accordion` de los diez módulos y genera su enlace TOC; `main.js` enlaza cada botón con el panel hermano siguiente. No se requiere cambiar JavaScript ni el número fijo de módulos.
- **Diseño aprobado para implementación:** retirar solo la tabla de M1, renombrar su acordeón a «1. Presaberes» conservando el ID del panel; añadir en M10 «10.5. Control documental y versiones» con exactamente cuatro filas y dos columnas (versión/descripcion). No agregar fechas ni autores.
- **Respaldos exactos previos:** M1 blob `1b77c0285a77eb50ac15bb1996e30ed774624645`; M10 blob `1045550a7f5388f7372789d87c22e750d1182ef5`. Los blobs de respaldo coinciden SHA por SHA con los originales; se conservan fuera del árbol de trabajo.
- **Riesgo:** IDs y estructura de acordeones/TOC; mitigación: conservar `intro_manual_borrador_i`, mantener pareja botón/panel y no modificar `navigation.js`/ `main.js`.

- **Resultado:** M1 conserva el panel `intro_manual_borrador_i` y el acordeón ahora se titula «1. Presaberes»; la tabla se trasladó a M10 como acordeón 10.5.
- **Registros:** exactamente 1.0, 1.5, 1.6 y 1.7; dos columnas, sin fechas/autores ni versiones adicionales.
- **Pruebas estáticas:** tabla antigua ausente en M1; panel M1 conservado; ID M10 único; cuatro filas exactas; 10.5 después de 10.4 y antes del cierre de sección; scripts de navegación sin cambios. PASS.
- **Pendiente:** QA visual responsive y verificación interactiva del TOC/acordeón en navegador real.


## Continuidad MAN-2026-12-02 — estado consolidado
- MAN-UX-IMG-HEIGHT-002: implementación de 260px/auto y warning-icon 30px ya existente; QA visual responsive pendiente.
- MAN-UX-IMG-FLOW-003: guardas contextuales implementadas; Node check y harness DOM 6/6 PASS; QA navegador pendiente.
- MAN-UX-IMG-LOCK-001: dos ubicaciones identificadas en M7 (cierre paso 5 y apertura nota técnica); integración bloqueada hasta recibir los PNG originales, ausentes del árbol.
- MAN-UX-INDICATORS-001: auditoría completada; recursos de testigos existentes en M3/M7; EPC no aparece en M1–M10 y no hay asset EPC dedicado.
- MAN-UX-WARN-CLASS-002: clasificación implementada; inventario 15 cuadros, 11 warning_icon1 y 4 warning_icon; QA navegador pendiente.
- MAN-UX-DOC-CONTROL-001: tabla trasladada a M10 10.5; M1 conserva presaberes; exactamente cuatro registros 1.0/1.5/1.6/1.7; QA navegador pendiente.
- No se cierra QA visual sin navegador real.

## MAN-UX-NUMBERING-001 — numeración jerárquica de módulos y secciones
- **Estado:** COMPLETADA. H1 1–10 y prefijos de acordeones verificados en M1–M10; navegación 105/105 PASS y deep links 10/10.
- **Requisito:** cada módulo se identifica con su número principal y sus secciones usan el mismo prefijo decimal. Ejemplo: 2. Sistemas GPS; 2.1. Introducción técnica; 2.2. Arquitectura de hardware; 2.3. Instalación de periféricos.
- **Alcance:** normalizar H1 de M1–M10 y títulos de acordeón/sección; actualizar la numeración de subsecciones ya numeradas para subordinarlas a su sección. Mantener orden, contenido, IDs, parejas acordeón/panel y diez módulos.
- **Hallazgos:** M2 mezcla secciones 2/4/14/17; M3 usa 7; M4 10/12/13/20; M5 6/8/9/9.1; M7 mezcla 11/16/7.1–7.3; M8 usa 19; M9 usa 18/21. M1 usa 1 y 2, con subsecciones 1.1–1.4. M6 usa 6.1–6.5 y M10 10.1–10.5.
- **Dependencia:** assets/js/navigation.js prefija el H1 en el índice lateral; deberá evitar duplicar el número cuando el H1 ya lo incluya.
- **Restricciones:** no reordenar temas ni cambiar significado; no renumerar listas procedimentales internas que no sean encabezados de sección.
- **Criterios:** diez H1 numerados 1–10; acordeones de cada módulo con prefijo N.1, N.2...; enlaces TOC conservan destino; no hay números duplicados en títulos de módulo; HTML estático válido y diff acotado.

## MAN-UX-SIDEBAR-INTRO-001 — justificar introducción del panel lateral
- **Estado:** COMPLETADA. Capturas index-1366 y drawer móvil 390 inspeccionadas; introducción del sidebar justificada y legible; navegación 105/105 PASS.
- **Archivo:** assets/css/style.css, selector .portal-sidebar .sidebar-intro p, línea 77; texto en index.html, línea 15.
- **Requisito:** justificar el párrafo de introducción del panel lateral de portada, manteniendo tipografía, tamaño, color, márgenes y comportamiento responsive.
- **Criterios:** text-align: justify solo en el párrafo de introducción; no alterar otros textos de navegación ni el bloque principal de introducción de M1.

## MAN-SRC-CONTENT-008 — incorporar contenido faltante de fuentes Word
- **Estado:** COMPLETADA para la fase editorial segura. QA Chromium responsive/navegación y Pages verificados; cotejo de los siete DOCX continúa en MAN-SRC-CONTENT-009.
- **Fuentes:** documentos/fuentes/Manual Borrador_parte I.docx a Manual Borrador_parte VII.docx; artifact de extracción existente 15596249451 (fuentes-extraidas), consultado y descomprimido. Los siete TXT se inspeccionaron; los documentos originales permanecen intactos.
- **Requisito:** completar el manual web con contenido existente en las partes Word segmentadas, evitando omisiones y duplicaciones.
- **Brechas confirmadas:** Parte VII contiene capítulos VIII Desinstalación, IX Reactivación y X Revisiones por falla. M6 solo cubre desmontaje de paneles/almacenamiento; M8 contiene triage inicial y tabla de ocho síntomas, pero no desarrolla la revisión editorial segura del dispositivo y la atención del reclamo.
- **Fase inicial delimitada:** M6: añadir 6.6 Desinstalación del dispositivo GPS y 6.7 Reactivación del servicio. M8: añadir contenido no invasivo sobre fallas de ubicación/reporte, revisión visual, documentación y atención de reclamos.
- **Restricciones:** no copiar procedimientos de corte/restauración de circuitos, pines/terminales de relé, medición de corriente, pruebas A/B de batería, umbrales, reprogramación no autorizada ni intervenciones eléctricas detalladas. Estas partes de Parte VII siguen sujetas a validación OEM/empresa según UX086/UX087. No se asume que un DOCX sea aprobación OEM.
- **Criterios:** cada contenido añadido se traza a Parte VII; se mantiene cautela de consulta técnica; no se duplican checklist de M4 ni limpieza de M6; no se cambian procedimientos sensibles; pruebas HTML/IDs/TOC y revisión estática.

### Verificación y estado final de MAN-UX-NUMBERING-001 / MAN-UX-SIDEBAR-INTRO-001 / MAN-SRC-CONTENT-008
- **Estado de implementación:** completada estáticamente; QA visual de navegador pendiente.
- Numeración H1/secciones de los diez módulos normalizada; TOC ajustado para no duplicar prefijos.
- Texto de introducción del sidebar justificado.
- Contenido seguro de Parte VII incorporado en M6 (desinstalación/reactivación) y M8 (fallas/reclamos).
- Validación estructural final: H1 1–10; acordeones M1–M10 [2,4,1,4,4,7,5,3,2,5]; M6/M8 contienen las secciones nuevas; revisión estática sin alteraciones en las diez páginas restantes fuera de numeración.
- **QA:** M6 y M8 HTTP 200 en 390/768/1366, sin overflow, imágenes rotas, alt ausentes ni errores; responsive global 84/84 PASS, navegación 156/156 PASS; axe 0 violaciones/0 fatales (REVIEW por incomplete en otros módulos); Pages SUCCESS.
- **Siguiente:** el cotejo global de brechas continúa en MAN-SRC-CONTENT-009; los procedimientos que requieren validación técnica se gestionan por separado.

### MAN-SRC-CONTENT-008-A — competencias previas (Parte I)
- Se detectó que Parte I, sección 2.1 «Conocimientos y Habilidades Básicas», no tenía un apartado equivalente completo en M1.
- Se incorpora M1 §1.3 «Conocimientos y habilidades básicas para la instalación» con siete competencias: electricidad vehicular, sistemas del vehículo, herramientas, lectura de diagramas, seguridad, comunicación/documentación y diagnóstico.
- Redacción resumida para evitar duplicar el desarrollo detallado de M3, M5, M7 y M8. Se conserva la referencia a procedimientos específicos y documentación del fabricante.
- No se incorporan comandos, pinouts ni instrucciones eléctricas; contenido conceptual de Parte I, sin dependencia OEM.

## MAN-SRC-CONTENT-009 — cotejo granular de cobertura de Partes II–VI
- **Estado:** COTEJO TEXTUAL Y VISUAL II–VI COMPLETADO. Las brechas editoriales seguras detectadas se incorporaron en M2 y M5; validaciones OEM/derechos de recursos concretos continúan en tareas específicas.
- **Motivo:** confirmar por fragmentos qué contenido ya está representado, qué brechas editoriales pueden cubrirse sin duplicación y qué procedimientos o recursos requieren validación OEM/empresa.
- **Cobertura preliminar:** Parte II (modelos GPS y recepción) en M2/M3; Parte III (inspección, preinstalación, tipos de cable e higiene) en M3/M5/M6/M7; Partes IV–VI (arnés, empalmes, terminales, señales, relés y métodos de bloqueo) en M4/M7.
- **Restricción:** no incorporar instrucciones de corte, relé, pinout, Smart Key, bomba de combustible o motocicletas sin validación OEM/empresa; mantener las tareas P0 registradas.
- **Resultados del cotejo textual:** Parte II (herramientas, materiales, formularios y recepción) está representada en M3/M5; Parte III (inspección interior/exterior, comunicación, preinstalación, cables, higiene y desmontaje) se distribuye entre M3/M5/M6; Parte IV (empalmes, encintado y terminales) está en M4, y el botón de pánico en M2; Parte V contiene procedimientos de corte/bloqueo en M7 que no se replican ni se modifican; Parte VI (señal de alimentación/ignición y apertura de seguros) está representada en M7, mientras que las categorías generales de vehículos no aptos aparecen en M9.
- **Brecha segura incorporada:** M2 §2.3 ahora agrupa botón de pánico, antena GPS externa (2.3.2) y servicio de micrófono (2.3.3). Se añadieron compatibilidad condicionada, montaje/protección del cable y comprobación final. No se publican asignaciones de pines ni conexiones basadas solo en colores.
- **QA estática M2:** PASS; H1 «2. Sistemas GPS», 4 acordeones/4 paneles, 47 div de apertura y 47 de cierre, títulos 2.3.1–2.3.3 únicos y sección 2.4 conservada.
- **No incorporado:** lista de modelos específicos con restricción de bloqueo de Parte VI, porque el borrador no aporta año, versión, mercado ni respaldo OEM para cada caso; tampoco se copian instrucciones de corte, relé, bomba, Smart Key o motocicletas.
- **Cierre de auditoría:** mapa de contexto de 202 referencias II–VI revisado; 179 medios por nombre, 159 huellas SHA y cuatro grupos de duplicados exactos entre partes. Cada grupo y bloque temático tiene decisión de reutilizar, no duplicar o mantener fuera de la guía general.
- **Brechas seguras incorporadas:** M2 §2.3 (periféricos con compatibilidad condicionada) y M5 «Otras herramientas» (tres nombres explícitamente etiquetados en fuente). No se importaron imágenes ni se copiaron especificaciones no confirmadas.
- **Seguimiento independiente:** fichas OEM, derechos/procedencia de medios y validación de variantes concretas se mantienen en tareas específicas; el inventario/cotejo II–VI no queda pendiente por esas decisiones.
- **Siguiente:** continuar MAN-UX-IMG-GAPS-001 y los pendientes editoriales aprobados sin reabrir el inventario II–VI.


### Resultado de implementación MAN-UX-IMG-LOCK-001 — 2026-12-02
- Los PNG originales ya están disponibles en la rama: `m7_sleep_mode_locks.png` y `m7_sleep_mode_unlocks.png`, ambos 385 × 496 px, RGBA. Se conservan sus archivos originales sin recorte ni reconstrucción.
- M7 §7.2.1 incorpora el icono de cierre junto a la instrucción de doble pulsación; la nota técnica de §7.2.2 incorpora el icono de apertura junto a la instrucción correspondiente.
- Se conserva `m7_sleep_mode_locks.webp` como referencia visual combinada de Sleep Mode; no se utiliza en lugar de los iconos inline.
- CSS: nueva clase `.remote-control-icon`, 24 px de alto, ancho automático, proporción conservada, alineación central y contraste sobre fondo neutro oscuro.
- Respaldo exacto usado para comparación: M7 blob `74e794426bb5c16a39da6c4b5facb50269df5b25`; CSS blob `e1efe44adac3b36d2bd9802852b71079e64ece43`. Los respaldos se mantuvieron en memoria y no se versionaron.
- QA estática PASS: dos referencias inline correctas, WebP preservado, CSS único, div balanceados y IDs únicos. M7 contiene 2 imágenes nuevas en línea; el resto del inventario de imágenes se conserva.
- Pendiente: QA visual real en escritorio/móvil y verificación de contraste/legibilidad en navegador. No se declara prueba visual ejecutada.


### MAN-SRC-CONTENT-009 — resultado del cotejo visual de medios II–VI (2026-12-02)
- Matriz creada: `documentos/gestion/Matriz_imagenes_Partes_II_III_IV_VI.md`; la matriz individual de Parte V se conserva en `Matriz_imagenes_Parte_V.md`.
- Artifact 15602995648 / workflow 46878861942: mapa de contexto con 260 referencias, 260 OK y 0 relaciones sin resolver.
- Partes II–VI: 202 referencias; 179 medios distintos por nombre; 159 huellas SHA distintas; 4 grupos de duplicados exactos entre partes.
- Se cotejaron visualmente las hojas de contacto de medios de II–VI y se contrastaron con los recursos img/alt de M1–M10. Parte II tiene cobertura de herramientas/recepción en M3/M5; Parte III tiene cobertura parcial y candidatos visuales para M6; Parte IV tiene cobertura de empalmes/terminales en M4; Parte VI contiene candidatos de antena/micrófono y diagramas de pinout bloqueados.
- No se importan imágenes nuevas. Se excluyen del uso universal los diagramas de corte, relés, fusibles, BCM, motocicletas y pinouts sin OEM. Los recursos con atribución/stock o derechos no confirmados permanecen sin publicar.
- Tablas: no aparecen bloques `[TABLA]` en los TXT extraídos de II–VI ni referencias de imágenes dentro de tablas nativas. Sí se detectan figuras rasterizadas con tablas/diagramas en Parte V image15–16 y Parte VI image24–25; publicación bloqueada hasta validar OEM.
- Pendiente: verificar derechos/licencia de candidatos visuales; validación OEM de diagramas; extraer/revisar las tablas rasterizadas y QA visual real. La tarea no se declara cerrada.


### Reconciliación de estados por evidencia — 2026-12-02
- Se sincronizan estados históricos con evidencia posterior: MAN-UX-PARTV-IMG-006B, MAN-UX-PARTV-IMG-006B-RETRY-CRC, MAN-UX-TOOLS-IMG-001-IDEMPOTENCY, MAN-UX-AUTO-IMG-RETRY-FIX, MAN-UX-IMG-RECOVERY-001 y MAN-UX-IMG-RECOVERY-003 quedan validadas por el run 46878861942 (SUCCESS).
- MAN-UX-TOOLS-MULTIMETER-001 queda como implementación estática/Pages completados, con QA responsive pendiente.
- MAN-UX-NAV-INDEX-001 queda como implementación CSS/Code Review estático completados, con QA real pendiente.
- No se cierran MAN-UX-IMG-GAPS-001, MAN-UX-PARTV-IMG-006C ni las tareas P0/OEM bloqueadas.


### Resultado MAN-UX-IMG-GAPS-001 — auditoría e integración segura (2026-12-02)
- M1/M6/M8/M9/M10 inspeccionados; matriz actualizada en `IMAGENES_FALTANTES_MODULOS.md`.
- M6 §6.1 incorpora `m2_prevencion_de_corto_circuito_11.png`, recurso existente de M5 con alt descriptivo. No se duplica ni modifica el archivo de imagen.
- QA estática M6 PASS: una referencia nueva, contenedor `.img-container`, div balanceados (19/19), IDs únicos y comparación exacta del cambio previsto.
- M8 ya contiene tabla HTML de fallas; Parte VII image20–23 se registran como candidatos para revisión de derechos/exactitud, sin integración.
- M1/M9 requieren iconografía conceptual original/licenciada; M10 continúa bloqueado por documentación OEM de gestión energética/IPDM.
- Estado: implementación parcial M6; inventario de brechas completado a nivel visual inicial. No se declara cerrada la tarea hasta resolver derechos, OEM y recursos pendientes.


### Verificación estructural global — MAN-UX-STRUCTURE-004 / NUMBERING-001 / SIDEBAR-INTRO-001 / SRC-CONTENT-008 (2026-12-02)
- Se revisaron index.html, navigation.js y M1–M10.
- Los diez módulos tienen un único H1 con prefijo 1–10; los acordeones tienen prefijo correcto y emparejamiento exacto con paneles: [3,4,1,4,4,7,5,3,2,5].
- En las diez páginas: div balanceados, IDs únicos y enlace de retorno al índice.
- navigation.js genera diez grupos de TOC, evita duplicar el prefijo del H1 y mantiene anchors por acordeón; index.html contiene sidebar, TOC y script de navegación.
- Glosario ausente de M1 y presente en M10 §10.4 antes del control documental §10.5.
- El CSS conserva el selector específico para justificar la introducción del sidebar; no se detectó cambio en otros párrafos.
- La verificación confirma estructura/numeración, no comportamiento de navegador. La secuencia M4 (arnés) → M5 (seguridad/herramientas) → M6 (desmontaje) merece decisión editorial antes de reordenar módulos o renumerar enlaces; no se realiza un cambio de arquitectura sin aprobación.
- M6/M8 conservan las ampliaciones seguras desde Parte VII. QA visual real sigue pendiente.


### Reconciliación MAN-UX-PARTV-IMG-006C — 2026-12-02
- Se confirma que image13 e image14 ya están integradas en M7 mediante `m7_sleep_mode_locks.webp` y `m7_testigo_motor.webp`; el contexto y el alt text están documentados.
- La ejecución Actions 46872428782 y Pages 46872549985 figura como SUCCESS en el registro previo.
- La nueva tarea MAN-UX-IMG-LOCK-001 añade los dos PNG individuales de cierre/apertura junto a las instrucciones, sin sustituir el WebP de secuencia.
- Estado funcional completado; queda QA visual responsive real.


### Resultado de auditoría interna MAN-UX-PRESABERES-BUSCAM-001 — 2026-12-02
- Búsqueda exacta en los siete TXT DOCX y el TXT del PDF: no aparecen `HighCam`, `LowCam` ni `BUS CAM`.
- Las fuentes I/II y el PDF contienen menciones generales a CAN como red de comunicación multiplexada; no definen CAN-H/CAN-L ni asignaciones eléctricas.
- M2 §2.4 contiene un apartado «Electrónica Automotriz Moderna: Redes CAN/LIN»; M7 solo advierte que no se intervengan líneas CAN.
- No se corrige «CAM» a «CAN» de forma silenciosa ni se inventa significado para HighCam/LowCam. No se añade contenido.
- Pendiente: fuente de origen que identifique el término, fabricante/modelo o documentación oficial que confirme nomenclatura y significado. No hay búsqueda web externa disponible en esta ejecución.


### Revisión de accesibilidad de imágenes y variantes de advertencia — 2026-12-02
- M1–M10 contienen 108 etiquetas img en total; las 17 etiquetas con alt vacío corresponden exclusivamente a iconos de advertencia decorativos (`warning_icon.png` o `warning_icon1.png`). No se detectaron imágenes de contenido sin alt en la revisión estática.
- Los dos iconos de advertencia no son duplicados: `warning_icon.png` es amarillo y `warning_icon1.png` es rojo. Se conservan como variantes visuales distintas; no se fuerza una unificación que elimine su significado cromático.
- No se modifica HTML ni assets. QA visual de contraste y legibilidad sigue pendiente.


### Actualización MAN-UX-PARTV-QR-010 — corrección de estructura del primer reproductor (2026-12-02)
- **Estado:** corrección estática de marcado completada; QA de navegador y disponibilidad del video pendientes.
- En M7, el reproductor «identificación de líneas y Sleep Mode» estaba dentro de un párrafo y duplicaba el contenedor `.video-embed-block`; el HTML resultaba inválido por anidación de bloques dentro de `<p>`.
- Se cerró el párrafo previo antes del reproductor, se conservó un único contenedor de video y se mantuvo el texto introductorio como párrafo separado.
- Se preservan ID de video, título, `youtube-nocookie.com`, `loading="lazy"`, permisos y CSS 16:9. No se altera el contenido técnico ni los otros tres iframes.
- Commit M7: `9377bb99421f03d5d6035aac343d96128d0ea430`.
- Pendiente: validador HTML completo, comprobación visual desktop/móvil, disponibilidad pública y permiso de inserción efectivo. No se afirma que el video reproduzca correctamente.


### Barrido estático global de marcado — 2026-12-02
- Tras corregir el reproductor M7, se inspeccionaron M1–M10: todos los div están balanceados; no se detectó div dentro de p; la pila de etiquetas queda vacía y no hay IDs duplicados.
- Conteos div apertura/cierre: M1 12/12, M2 47/47, M3 62/62, M4 39/39, M5 61/61, M6 19/19, M7 36/36, M8 12/12, M9 11/11, M10 15/15.
- PASS estático dentro del alcance de anidación básica; no equivale a validación HTML5 ni a QA visual/teclado/lector de pantalla.


### Reconciliación de MAN-UX-WARN-ICONS-001 — inventario vigente (2026-12-02)
- **Estado:** clasificación e implementación estática vigentes; QA visual de navegador pendiente.
- El recuento histórico de 12 bloques quedó desactualizado tras incorporaciones posteriores en M2, M5, M6 y M8. El barrido actual de M1–M10 encuentra **17** bloques con icono de advertencia: **13** con `warning_icon1.png` (precaución/peligro) y **4** con `warning_icon.png` (nota importante).
- Distribución actual por módulo: M1 1 nota; M2 3 precauciones; M3 1 precaución + 2 notas; M4 1 precaución; M5 4 precauciones + 1 nota; M6 1 precaución; M7 1 precaución; M8 1 precaución; M9 1 precaución; M10 0.
- La inspección de contexto confirma que los bloques añadidos posteriormente en M6 y M8 son precauciones operativas; los bloques adicionales de M2/M5 también advierten sobre alimentación/conexiones, medición eléctrica, airbags o desconexión de batería. No se cambió texto técnico.
- **Hallazgo de seguridad separado:** M2 conserva una recomendación de eliminar un conector defectuoso y realizar conexiones directas. El icono rojo solo clasifica el riesgo; no valida el procedimiento. Mantenerlo bajo MAN-SRC-011-P para revisión técnica/OEM; no modificarlo en esta tarea.
- Sin cambios de HTML, CSS ni assets en esta reconciliación. Conteo y distribución confirmados por lectura de los diez módulos.


## MAN-SRC-011-O — sincronización de matriz de trazabilidad
- **Estado:** actualización documental implementada; revisión de alcance completada.
- **Commit de matriz:** `51524729d0e305ef049fa989d49911a9d170a6f6`.
- Se añadió una sección fechada al final de `Matriz_trazabilidad_fuentes_web.md` con el estado de M1 §1.3, M2 §2.3, M3 recepción, M4 tendido/registro, M6 desmontaje/higiene y M8 fallas/reclamos.
- Se conserva el historial; se distingue cobertura editorial de aprobación técnica. Los procedimientos OEM, los derechos de medios y la QA visual siguen abiertos donde corresponde.
- **Pruebas:** comparación por append (contenido histórico intacto); sin cambios de código ni assets; revisión de consistencia documental sin incidencias bloqueantes.
- **Pendiente:** cotejo global de fuentes y QA visual/navegación en navegador real; no cerrar tareas OEM por esta actualización.


## MAN-UX-STRUCTURE-004 — resolución de secuencia pedagógica (2026-12-02)
- **Estado:** COMPLETADA. Secuencia M1–M10 y glosario en M10 verificados; Chromium navigation 105/105 PASS, TOC 10/10, deep links M1–M10 y retorno al índice PASS.
- **Resultado:** M3 ya introduce preparación de materiales/herramientas antes de M4; M5 desarrolla seguridad y uso de herramientas como referencia ampliada. M7 conserva su referencia a M9. M10 mantiene glosario §10.4 al final del contenido antes del control documental §10.5.
- **Decisión:** no renumerar ni mover módulos/archivos en esta fase porque los números forman parte de títulos, rutas, anchors dinámicos y referencias cruzadas; no se encontró evidencia suficiente para justificar una migración que pueda romper enlaces.
- **Plan:** `documentos/gestion/Plan_implementacion_UX099.md`.
- **Archivos auditados:** `index.html`, `assets/js/navigation.js`, M1–M10.
- **Pendiente:** prueba en navegador de TOC, enlaces profundos, sidebar, teclado, retorno al índice y responsive. Si se solicita reordenar físicamente, preparar mapa de migración y pruebas integrales antes de tocar URLs/IDs.
- **Cambios funcionales:** ninguno; no se modifican HTML, CSS, JS ni assets.

### MAN-UX-IMG-LOCK-001 — aclaración del usuario y corrección final (2026-12-02)
- **Relación:** esta corrección es la continuación de MAN-UX-IMG-LOCK-001; MAN-UX-IMG-074 se conserva como ID de seguimiento documental, no como una tarea funcional distinta.
- **Aclaración:** el usuario confirmó que la imagen WebP con varias filas de candados es un error de extracción; la fuente original estaba recortada y el recurso correcto son los dos PNG individuales lock/unlock. Esta indicación sustituye la decisión previa de conservar el WebP como referencia de Sleep Mode.
- **Corrección aplicada:** se retira la imagen compuesta del M7 y del mockup; los iconos lock y unlock permanecen inline junto a las acciones correspondientes en §7.2.1 y §7.2.2.
- **Limpieza:** tras rastrear index, M1–M10, mockups M1–M10, CSS y JavaScript, se confirma que no quedan referencias al WebP; se elimina el archivo huérfano en commit `786431b9712167b1e1303ae3e864eaca59a8b180`.
- **Estado actualizado:** implementación y QA estática PASS; QA visual responsive/teclado/lector de pantalla pendiente de navegador autorizado. No se modificaron procedimientos técnicos ni CSS productivo.
- **Commits:** M7 `f1352921bf743a0720d6583e73e51c89de921873`; mockup `9ec66258979b68fc7afedc058f6092773e83b160`; limpieza del asset `786431b9712167b1e1303ae3e864eaca59a8b180`.


### MAN-UX-INDICATORS-001 — nuevo recurso EPC y actualización de alcance (2026-12-02)
- Se localiza en la rama de trabajo `assets/images/EPC_CHECK.png`, blob `611ba93b95f1ba3e7086ea00b5059d7ac1826f16`, PNG RGBA de 1303 × 539 px.
- Inspección visual: muestra las letras EPC en color ámbar sobre fondo oscuro; es un recurso específico del indicador EPC, no un testigo Check Engine ni un icono genérico de avería.
- M3 §3.1.6 ya contiene el apartado «IV. Verificación de Testigos en el Tablero» y la imagen del panel de testigos, por lo que es el contexto pertinente para un ejemplo adicional. M7 conserva su imagen de testigo de motor en el contexto de avería; no se sustituye ni se equipara con EPC.
- Alcance actualizado: añadir el EPC como ejemplo visual contextual en M3, con alt y nota que aclaren que puede variar/no estar presente según vehículo y que se debe consultar el manual del fabricante. No añadir diagnóstico, causas, procedimientos ni equivalencias técnicas.
- Respaldos antes de edición: M3 blob `8809f21f0ed8df5df57b6d7aee75722b379ab5b9`; mockup M3 blob `187a7cb13431afa99542eb8617101825ca14d588`; CSS sin cambios previstos.
- Estado: auditoría complementaria completada; implementación puntual pendiente.


### Resultado MAN-UX-INDICATORS-001 — EPC integrado en M3 (2026-12-02)
- Se incorpora `assets/images/EPC_CHECK.png` en M3 §3.1.6, después del panel general de testigos, con alt descriptivo y nota de variación por vehículo/consulta OEM.
- M7 conserva `m7_testigo_motor.webp` como ejemplo de testigo de avería del motor; no se confunde ni sustituye por EPC.
- Mockup M3 actualizado con la misma ubicación contextual.
- Comparación inversa exacta en M3 y mockup; 1 referencia EPC en cada archivo; alt presentes; IDs duplicados 0; balance div M3 0; CSS sin cambios.
- Code Review estático: 0 bloqueantes y 0 no bloqueantes. No se añade diagnóstico ni procedimiento de reparación.
- QA visual navegador PASS en Chromium run 47120405152: M3 390/1366, EPC_CHECK.png visible junto a la verificación de testigos; M7 390/1366, m7_testigo_motor.webp visible junto a su nota; 0 imágenes rotas, alt ausentes, overflow o errores JS. Tarea COMPLETADA.


## MAN-SRC-011-P — revalidación de seguridad y cobertura M2/M4/M7/M9 (2026-12-02)
- **Prioridad:** P0 — exactitud técnica/seguridad. **Estado:** revalidación estática completada; procedimientos bloqueados hasta documentación OEM y aprobación técnica.
- **M2 §2.2:** permanece la recomendación de eliminar el conector defectuoso y hacer conexiones directas (línea 294). No se convierte en procedimiento general.
- **M2 audio:** se describen pines y funciones de micrófono/parlante (líneas 77, 129, 135, 166); no existe política de privacidad, consentimiento, retención o tratamiento de audio.
- **M4:** contiene referencias generales a arnés y micrófonos como componentes (líneas 34–40); no se localiza política de privacidad ni un procedimiento de audio específico.
- **M7:** permanecen la configuración específica L200 2025 y retirada de aislante (líneas 129–134), la afirmación comparativa de corte de motor de arranque (153–155), el método genérico de motocicletas (166–178) y la prueba invasiva de cortar cable e intentar arrancar (355–358). No se modifica ninguno.
- **M9:** contiene criterios generales de factibilidad/suspensión (33–41); no contiene una lista específica de modelos.
- **Respaldos actuales:** M2 `e7a45ecd639fc13c6a1eb9ee2d6b1ded6a0f95aa`; M4 `3d5e18f4ecc31617200b123123d01262273acf52`; M7 `d8eb475cafe7e4bb69c6bfda485c84c9adacc006`; M9 `9831847eeeefcf320926f9bf7f5d01ff554776e8`.
- **Siguiente:** solicitar/revisar diagramas y manuales OEM específicos para los modelos citados y aprobación del responsable técnico; mientras tanto, mantener los bloqueos y continuar tareas editoriales no dependientes de P0.


### MAN-SRC-CONTENT-009 — aclaración de imagen de candados (2026-12-02)
- El usuario aclara que la lámina con varias filas de candados es una extracción errónea: el original estaba recortado para mostrar un solo icono. No debe interpretarse como una secuencia de varios candados ni publicarse como recurso compuesto.
- La matriz Parte V image13 y la huella duplicada V image13 / VI image9 quedan marcadas como artefactos de extracción no reutilizables.
- M7 utiliza los dos PNG individuales `m7_sleep_mode_locks.png` y `m7_sleep_mode_unlocks.png` como referencias inline en las filas/acciones del control remoto. No se altera el DOCX fuente original.
- Las matrices `Matriz_imagenes_Parte_V.md` y `Matriz_imagenes_Partes_II_III_IV_VI.md` fueron actualizadas; la implementación web ya está registrada en MAN-UX-IMG-LOCK-001.


### MAN-UX-IMG-GAPS-001 — diagrama de factibilidad M9 (2026-12-02)
- **Subtarea:** convertir la lista existente de cinco criterios de factibilidad de M9 en un flujo visual accesible, sin duplicar contenido ni crear una imagen raster.
- **Fuente:** `modulos/modulo9.html` §9.1, «Evaluación de factibilidad antes de intervenir», lista de cinco pasos (líneas 35–41). El mockup M9 ya representa el mismo listado con clase `.steps`.
- **Diseño:** mantener la lista ordenada semántica y su texto literal; aplicar tarjetas neutras numeradas en una columna responsive. No añadir flechas, decisiones, compatibilidades ni pasos nuevos.
- **Respaldos:** M9 blob `9831847eeeefcf320926f9bf7f5d01ff554776e8`; CSS blob `3b86ddeac0e75a077b34548c65d5791f00c14799`; mockup M9 blob `c87ba098253a81fea008b721d204bd0715ea2d43`.
- **Alcance:** clase `.feasibility-flow` en M9 y estilo CSS aislado; mockup alineado. No crear assets, no modificar texto técnico, no cambiar categorías de vehículos ni criterios OEM.
- **Estado:** implementación y QA responsive completados; subfase cerrada.


### Resultado MAN-UX-IMG-GAPS-001 — flujo de factibilidad M9 (2026-12-02)
- Se convierte la lista existente de cinco criterios de factibilidad en un flujo visual de tarjetas numeradas mediante `.feasibility-flow`; se conserva la semántica `ol/li`, texto literal y orden.
- M9 producción, CSS y mockup M9 actualizados. No se crea imagen raster ni se añade contenido técnico.
- Comparación inversa exacta en los tres archivos; 5 pasos en M9/mockup; 0 IDs duplicados; balance de llaves CSS 0; viewport y media query móvil presentes.
- Code Review estático: 0 bloqueantes y 0 no bloqueantes. QA visual navegador pendiente.
- Estado de MAN-UX-IMG-GAPS-001: COMPLETADA para el alcance visual aprobado; M1 no requiere imágenes informativas adicionales, M6 reutiliza una figura de herramientas existente, M8/M9 tienen flujos visuales y M10 no requiere imágenes. Los medios candidatos sin procedencia/licencia o identidad técnica suficiente se mantienen fuera de la publicación y se rastrean en sus matrices específicas.


### MAN-UX-IMG-GAPS-001 — flujo inicial de diagnóstico M8 (2026-12-02)
- **Subtarea:** presentar el proceso inicial de diagnóstico no invasivo como flujo visual, conservando los seis pasos de la página productiva.
- **Fuente:** `modulos/modulo8.html` §8.1.1, lista de seis pasos (blob `d25710dd172932ac0b31ee4191dd6be1df4e9213`).
- **Mockup previo:** `mockup_editorial_m8.html` contiene una lista resumida de cinco pasos; se alineará al texto productivo completo antes de aplicar la visualización.
- **Diseño:** tarjetas numeradas en una columna responsive, lista ordenada semántica; mantener explícita la inspección no invasiva y el paso final condicionado a causa identificada y procedimiento autorizado.
- **Respaldos:** M8 blob `d25710dd172932ac0b31ee4191dd6be1df4e9213`; CSS blob `8b3a430cf817e3928369bbc55a8eda0f81dc7f81`; mockup M8 blob `86ef1022f7badb0a61bc1e652e52a705092c52d8`.
- **Alcance:** clase `.diagnostic-flow` en la lista inicial; CSS aislado y mockup alineado. No cambiar la tabla de fallas ni las listas de reclamos.
- **Estado:** implementación y QA responsive completados; subfase cerrada.


### Resultado MAN-UX-IMG-GAPS-001 — flujo inicial de diagnóstico M8 (2026-12-02)
- M8 §8.1.1 aplica `.diagnostic-flow` a la lista existente de seis pasos; se conserva semántica `ol/li`, texto y orden.
- Mockup M8 se alinea al contenido productivo completo de seis pasos; la lista de registro de reclamos mantiene su clase `.steps`.
- CSS comparte la regla base entre `.feasibility-flow` (M9) y `.diagnostic-flow` (M8), sin estilos duplicados.
- Comparación inversa exacta en M8, CSS y mockup; 6 pasos en ambos; 0 IDs duplicados; div balance M8 0; CSS braces balance 0; viewport/media query presentes.
- Code Review estático: 0 bloqueantes y 0 no bloqueantes. QA visual navegador pendiente.
- MAN-UX-IMG-GAPS-001 sigue parcial: M6 recurso existente, M9 factibilidad y M8 diagnóstico visualizados; M1/M10 y elementos P2 restantes siguen pendientes de fuentes/derechos/OEM.


### Regresión estática global M1–M10 — 2026-12-02
- Barrido posterior a los cambios M3/M7/M8/M9: todos los módulos mantienen div balanceados, 0 IDs duplicados y 0 imágenes sin alt.
- Conteos img: M1 1, M2 18, M3 34, M4 16, M5 32, M6 2, M7 11, M8 1, M9 1, M10 0.
- Verificaciones especiales: EPC M3 1; lock/unlock M7 1/1; WebP compuesto 0; flujo M8 6 pasos; flujo M9 5 pasos; CSS braces balance 0; regla compartida de flujo 1.
- QA estática PASS. No equivale a validación HTML5 ni a QA visual/teclado/lector de pantalla en navegador.


### MAN-UX-IMG-LOCK-001 — extensión de referencias en M3/M4 (2026-12-02)
- **Aclaración de uso:** los iconos lock/unlock son referencias visuales de los botones del control remoto del vehículo. Se aplican en las filas o listas que describen cierre/apertura de seguros y en la guía visual del control remoto.
- **M3:** la imagen `m1_inspeccion_de_vehiculo_15.png` muestra el control remoto junto a otros controles; añadir una leyenda con lock=cierre y unlock=apertura.
- **M4:** añadir lock y unlock a las filas de verificación posterior a la instalación para bloqueo y apertura de seguros.
- **Límite técnico:** no asociar automáticamente estos botones a bomba de combustible o línea de ignición. Solo aplicar esas referencias si una instrucción específica del vehículo/documentación OEM confirma que el botón activa esa función. No generalizar ni crear procedimientos nuevos.
- **Respaldos:** M3 `cf730edcf6e64b3eb1be68512ab4933a6b7ee18c`; mockup M3 `9942bd4b213ba0306c6c8a728649cc9dddc3f9c7`; M4 `3d5e18f4ecc31617200b123123d01262273acf52`; mockup M4 `6dc7b8e163a741441abf2892ae836560b9a0c9c2`. CSS productivo conserva `.remote-control-icon`.
- **Estado:** alcance complementario auditado; implementación puntual pendiente.


### Resultado MAN-UX-IMG-LOCK-001 — referencias en M3/M4 (2026-12-02)
- M3: se añadió una leyenda bajo la imagen de controles del vehículo, con lock=cierre de seguros y unlock=apertura de seguros.
- M4: los iconos se añadieron a las filas de verificación posterior para bloqueo y apertura de seguros.
- Mockups M3/M4 alineados. Comparación inversa exacta en los cuatro archivos; conteos 1 lock/1 unlock por módulo; 0 IDs duplicados; div balanceados; CSS productivo sin cambios.
- Code Review estático: 0 bloqueantes y 0 no bloqueantes.
- Límite: los iconos no se asignan genéricamente a bomba de combustible o ignición. Si un vehículo activa esas funciones al pulsar el control, debe existir un procedimiento específico y validación OEM antes de incluirlo.
- QA visual en navegador pendiente.


### Regresión ampliada lock/unlock M3/M4/M7 — 2026-12-02
- Los tres módulos tienen exactamente 1 lock y 1 unlock en sus contextos: M3 leyenda del control remoto, M4 filas de verificación, M7 pasos Sleep Mode/apertura.
- M1–M10: 120 imágenes, 0 atributos alt ausentes, 0 IDs duplicados, div balanceados en los diez módulos.
- M7 sin referencia al WebP compuesto; CSS productivo mantiene `.remote-control-icon`.
- Resultado: PASS estático. La asociación de botones con bomba/ignición queda condicionada a documentación OEM específica; no se añade como comportamiento universal.


## MAN-UX-PARTV-IMG-006E — reconciliación documental de matriz Parte V
- **Fecha:** 2026-12-02. **Fase:** P1 — trazabilidad documental.
- **Estado:** actualización documental implementada; verificación post-commit pendiente.
- Se corrige image13: la extracción compuesta es errónea y queda excluida; los PNG individuales lock/unlock son los recursos válidos ya integrados en M3/M4/M7.
- Se corrige image14: ya integrada en M7 como `assets/images/m7_testigo_motor.webp` por MAN-UX-PARTV-IMG-006C; no duplicar ni volver a solicitar.
- Se conserva el estado real de QR: reproductores insertados, QA de reproducción y disponibilidad en navegador pendiente.
- No se modifica código productivo, CSS, JavaScript ni assets. Los diagramas y fotografías dependientes de modelo siguen bloqueados por validación OEM/técnica y derechos.
- **Respaldo:** blob previo de la matriz `99617afbdb2034d50403377a183c097d451a2657`, conservado en historial Git.
- **Plan:** `documentos/gestion/Plan_implementacion_UX103.md`.
- **Criterio de cierre:** relectura de archivos tras commit, coincidencia de referencias, y checkpoint final. QA visual no se declara realizado.


### Consolidación de QA real Chromium M1–M10 (2026-12-03)
- Run `47009179316` SUCCESS; 63/63 ejecuciones: mockups M1–M10 (40), M5 figura/leyenda productivo (3) y páginas productivas M1–M10 (20).
- Producción: viewports 390/1366, acordeones expandidos; 0 overflow, 0 imágenes rotas, 0 alt ausentes, 0 errores JS, 0 recursos locales fallidos.
- Los pendientes genéricos de QA responsive automatizada para los módulos incluidos en esta matriz quedan cubiertos por este run; no se consideran cerradas las revisiones manuales de contraste/lector de pantalla ni las validaciones OEM/derechos.
- Artefacto de capturas e informe `15673493511`. No se modificó `main`.


### MAN-UX-IMG-HEIGHT-002 — corrección de lock/unlock inline en M3
- Run `47010051794` detectó dos iconos remotos lock/unlock en M3 de 203×260 px; el resto de figuras estándar 260 px y warning icons 34×34 estaban correctos.
- Causa: selector `.img-container img` más específico que `.remote-control-icon`.
- Se añade override `.img-container img.remote-control-icon` con altura/máximo 24 px, inline-block y alineación vertical. Los iconos remotos y de advertencia quedan fuera de la regla de altura editorial.
- Pendiente repetir matriz Chromium M1–M10.


### Cierre MAN-UX-IMG-HEIGHT-002 — dimensiones editoriales e iconos (2026-12-03)
- Estado: **PASS / cerrada**. Run `47010605291`, 63/63 pruebas de la suite completa.
- Imágenes estándar 260 px y object-fit contain; excepciones de formularios/infografías conservan auto; warning icons 34×34; lock/unlock inline M3 20×24.
- La regla `.img-container img.remote-control-icon` corrige la cascada que escalaba lock/unlock a 203×260 px.
- 0 discrepancias, overflow, imágenes rotas, alt ausentes, JS errors o fallos locales. Artefacto `15675376137`.


### Cierre QA — MAN-UX-PRESABERES-002 — 2026-12-03
- Los cuatro apartados 1.1.1–1.1.4 aparecen en orden en M1; IDs únicos (13/13) y contenido previo preservado según comparación inversa documentada.
- Chromium run 47111390734: M1 HTTP 200 en 390/1366; 0 overflow, imágenes rotas, alt ausentes, errores de página, consola o rutas locales.
- Capturas móvil y escritorio inspeccionadas; lectura y jerarquía visibles. Tarea COMPLETADA.

### Cierre QA — MAN-UX-TOOLS-MULTIMETER-001 — 2026-12-03
- El SVG original genérico de multímetro se muestra en M5; la foto image13 con marca de agua «pngtree» permanece excluida.
- Chromium run 47111390734: M5 HTTP 200 en 390/1366; 0 imágenes rotas, alt ausentes, overflow, errores de página/consola o fallos locales.
- Capturas móvil y escritorio inspeccionadas; ilustración visible, proporcionada y acompañada de su nota referencial. Tarea COMPLETADA.

### Cierre QA — MAN-UX-IMG-HEIGHT-002 — 2026-12-03
- Chromium run 47111390734 cubre M1–M10 en 390/1366 (20 escenarios productivos).
- 0 imágenes editoriales fuera de 260 px; 0 iconos de advertencia fuera de 34×34 px; 0 iconos remotos fuera de 24 px; 0 imágenes rotas, alt ausentes u overflow.
- Capturas revisadas; proporciones y excepciones visuales conservadas. Tarea COMPLETADA.

### Avance QA — MAN-UX-RECEPTION-012 — 2026-12-03
- M3 390/1366 HTTP 200; 0 overflow, imágenes rotas, alt ausentes o errores JS; captura móvil/escritorio revisada.
- La verificación visual y teclado del navegador queda PASS con run 47111390734. No se simula lector de pantalla; ese punto permanece pendiente antes del cierre integral.

### Inicio de revisión semántica — MAN-UX-IMG-FLOW-003 — 2026-12-03
- Se inspecciona `assets/js/image-layout.js`: solo procesa figuras hijas de `.text-block`; secuencias contiguas se agrupan; figuras verticales/cuadradas flotan únicamente entre dos párrafos hermanos sin pie adyacente; horizontales, desconocidas y contextos no válidos permanecen en bloque.
- El artefacto 15722008638 registra 120 contextos de imagen productivos M1–M10 a 390 px. No se detectan gaps negativos; las capturas M1–M10 no muestran solapamientos generales.
- Pendiente revisión semántica individual fuente→figura→párrafo, y comprobar las excepciones directas del panel, secuencias y captions. No se modificó JS/CSS.



### Revalidación de MAN-UX-PARTV-IMG-006C — 2026-12-03
- Criterio vigente: la imagen compuesta de candados es una extracción errónea y no debe volver a publicarse.
- M7 conserva `m7_sleep_mode_locks.png` y `m7_sleep_mode_unlocks.png` inline, además de `m7_testigo_motor.webp`.
- El integrador es un auditor idempotente sin escritura y bloquea la reaparición del WebP compuesto.
- Workflow de extracción `47132382449` SUCCESS; py_compile, extracción, integradores M3/M5/M7 y auditoría de paridad completados. Salida del auditor: «iconos PNG lock/unlock individuales y testigo WebP están validados; imagen compuesta excluida; sin escritura».


### Cierre MAN-UX-IMG-LOCK-001 — verificación en HEAD (2026-12-04)
- `assets/images/m7_sleep_mode_locks.png`: blob `3fddedb439eec12475725e66aa8ce292cfea5b01`, 10,201 bytes; `m7_sleep_mode_unlocks.png`: blob `1ef42c5543ada7d9be67a98716709639e3c96e12`, 14,178 bytes.
- M7 contiene un uso inline de cada recurso: cierre en «Accione el cierre remoto» y apertura en la nota de desactivación de alarma. No queda referencia al WebP combinado.
- QA run `47365727349`: responsive 84/84 PASS; M7 a 390/768/1366 sin imágenes rotas, alt ausentes, errores ni fallos locales; navegación 156/156 PASS; axe 26 escaneos, 0 violaciones/0 fatales, M7 `frame-tested` incomplete por embeds externos; Pages build/deploy SUCCESS.
- Code Review estático favorable; se cierra la tarea de iconos lock/unlock.


### Cierre MAN-UX-DOC-CONTROL-001 — QA navegador (2026-12-04)
- M1 conserva el panel `intro_manual_borrador_i` y el acordeón «1.1. Presaberes»; no queda tabla de versiones en M1.
- M10 §10.5 aparece después de 10.4 y antes del cierre del módulo; tabla de dos columnas con exactamente cuatro filas: 1.0, 1.5, 1.6 y 1.7; sin fechas ni autores.
- QA run `47365727349`: M10 HTTP 200 en 390/768/1366, sin overflow, imágenes rotas, alt ausentes, errores de página/consola ni fallos locales. Navegación/teclado 156/156 PASS; responsive 84/84 PASS; Pages build/deploy SUCCESS.
- Code Review estático favorable; `navigation.js` y `main.js` sin cambios. Tarea completada.

- **Auditoría/plan:** `Auditoria_MAN-UX-WARN-CLASS-002.md`, `Plan_MAN-UX-WARN-CLASS-002.md`.
- **Respaldo M4:** `documentos/gestion/respaldo/2026-12-04_MAN-UX-WARN-CLASS-002/modulos__modulo4.html`, blob `51a23c246381778f6809b887f563bc4ca528f403`.


### Resultado de implementación MAN-UX-WARN-CLASS-002 (2026-12-04)
- M4: se insertó `warning_icon1.png` en los cuadros «Precaución con la batería y los sistemas de seguridad» y «Advertencia técnica».
- No se alteraron textos ni procedimientos; solo dos inserciones de icono.
- Conteo esperado M1–M10: 21 cuadros con icono, 17 warning_icon1 y 4 warning_icon.


### Cierre MAN-UX-NAV-INDEX-001 — QA Chromium (2026-12-04)
- Run `47365727349`: navegación 156/156 PASS, 0 fallos.
- Prueba específica: «Retorno desktop conserva sidebar y TOC» PASS; sidebar visible, `aria-hidden=false`, 280 px, 12 grupos y 88 enlaces al volver desde M1.
- Captura `index-return-desktop-1366.png` revisada: sidebar y tabla de contenido visibles al retornar. En móvil 360 px el panel permanece en el drawer previsto y el botón «Contenido» lo abre.
- Sin excepciones JS en el retorno; deep links M1–M12, TOC, búsqueda, foco/teclado y anterior/siguiente PASS.
- Tarea completada; no se requirieron cambios adicionales de código.


### Cierre MAN-UX-WARN-CLASS-002 — Code Review y QA (2026-12-04)
- Comparación `659f18c...a2205b2`: cambio de producción limitado a dos inserciones de `<img class="warning-icon" src="../assets/images/warning_icon1.png" alt=""/>` en M4; no cambian textos, títulos, procedimientos, CSS ni scripts. Respaldo previo disponible y revisión inversa satisfactoria.
- Conteo estático final en M1–M10: 21 cuadros, 17 warning_icon1 y 4 warning_icon; 21/21 contienen el icono correspondiente.
- QA run `47368371395` (commit `a2205b2`): Chromium responsive 84/84 PASS, 0 incidencias; M4 390/768/1366 sin overflow, imágenes rotas, alt ausentes ni errores; cuatro iconos de 34×34 px en cada viewport, sin discrepancias.
- Navegación/teclado 156/156 PASS, 0 fallos.
- Axe-core: 26 escaneos en 13 páginas, 0 violaciones y 0 hallazgos fatales. Estado global REVIEW por comprobaciones incompletas en M2 (contraste de captions parcialmente cubiertas), M7 (iframes externos no auditables por axe) y M8/M10/M12 (contraste de celdas parcialmente cubiertas); M4 no presenta violaciones ni comprobaciones incompletas.
- Pages build/deploy del HEAD documental `9222beb` SUCCESS.
- Tarea cerrada.


### Cierre QA MAN-SRC-CONTENT-008 (2026-12-04)
- QA run `47368371395`: M6 y M8 a 390/768/1366 con HTTP 200, cero overflow horizontal, cero imágenes rotas, cero alt ausentes y cero errores de página/consola/locales.
- Suite responsive global 84/84 PASS; navegación/teclado 156/156 PASS. Axe: 26 escaneos/13 páginas, 0 violaciones y 0 hallazgos fatales; estado REVIEW por comprobaciones incompletas en M2/M7/M8/M10/M12, no atribuibles a la incorporación editorial M6/M8.
- Pages build/deploy `47373390626` SUCCESS.
- Se cierra la fase de incorporación segura de Parte VII en M6/M8. El cotejo de las siete partes fuente continúa en MAN-SRC-CONTENT-009.


### MAN-SRC-011-G-TOOLS — identificación textual de herramientas complementarias (2026-12-04)
- La fuente Parte II muestra y etiqueta llave de ratchet, juego de llaves fijas milimétricas y palanca saca seguros; M5 ya contiene además la imagen de una pinza de corte diagonal.
- Se incorporó una lista textual con los tres nombres explícitamente etiquetados en la imagen fuente debajo de «Otras herramientas». La imagen separada de pinza de corte diagonal se conserva con su texto alternativo, sin incluirla en la lista derivada de Parte II.
- Los materiales de la fuente (terminales, relay, cinta aislante y cinchos) ya están representados en M5 con condición de servicio para el relay/SOS. No se añade el adhesivo ni se especifica un relay comercial/voltaje, porque la fuente no aporta función/compatibilidad suficiente.
- Respaldo M5 previo: blob `ce145f669110919eae118ca5655dc0061e220339`; copia exacta en `documentos/gestion/respaldo/2026-12-04_MAN-SRC-011-G-TOOLS/modulo5.html`.
- Pendiente: Code Review y QA responsive/navegación/axe/Pages.


### Cierre MAN-SRC-011-G-TOOLS — QA de M5 (2026-12-04)
- La lista textual de «Otras herramientas» contiene únicamente las tres herramientas explícitamente etiquetadas en Parte II: llave de ratchet, juego de llaves fijas milimétricas y palanca saca seguros. La pinza de corte diagonal se mantiene descrita en el alt de su imagen independiente.
- Code Review del diff `2b72a9b...90b31bd`: único cambio de producción, un párrafo y una lista de tres elementos en M5; no cambia texto técnico previo, imágenes, CSS, JS ni navegación. Respaldo exacto previo conservado.
- QA run `47374643241`: responsive 84/84 PASS, 0 incidencias; M5 a 390/768/1366 sin overflow, imágenes rotas, alt ausentes ni errores.
- Axe M5: 0 violaciones y 0 incomplete a 390/1366. Navegación/teclado global 156/156 PASS. Pages `47374639636` SUCCESS.
- MAN-SRC-011-G-TOOLS COMPLETADA.

### MAN-UX-IMG-GAPS-001 — cierre QA de subfases M8/M9 (2026-12-04)
- M8 §8.1.1 conserva una lista semántica de seis pasos con `.diagnostic-flow`; M9 §9.1 conserva cinco criterios con `.feasibility-flow`. CSS compartido y aislado, sin duplicar contenido.
- Mockups M8/M9: 360/390/768/1366, HTTP 200, sin overflow, imágenes rotas, alt ausentes ni errores. Producción M8/M9: 390/768/1366 con los mismos resultados.
- QA run `47374643241`: responsive global 84/84 PASS; navegación 156/156 PASS; axe 0 violaciones/0 fatales. M9 sin incomplete; M8 presenta una comprobación `color-contrast` incompleta en celdas de tabla parcialmente cubiertas en móvil, no en el flujo diagnóstico. Pages `47374639636` SUCCESS.
- Subfases M8 y M9 cerradas; MAN-UX-IMG-GAPS-001 permanece PARCIAL por otros recursos/ubicaciones no integrados (M1/M10 y medios pendientes de procedencia/validación).


### Cierre MAN-UX-IMG-FLOW-003 — revisión semántica de figuras (2026-12-04)
- Plan `Plan_implementacion_MAN-UX-IMG-FLOW-003.md`: revisión de los 120 contextos de imagen productivos M1–M10 y capturas móviles/escritorio completada.
- La relación imagen→heading/párrafo/paso se mantiene coherente; secuencias y captions se preservan; figuras horizontales, sin contexto y directas de panel se mantienen en bloque. No se detectaron gaps negativos ni solapamientos generales.
- No se modificaron `image-layout.js` ni CSS; la revisión concluye sin defecto que justifique cambio.
- MAN-UX-IMG-FLOW-003 COMPLETADA.


### Cierre MAN-UX-IMG-GAPS-001 — auditoría visual y QA (2026-12-04)
- M1: los 14 medios existentes cubren sus contenidos; no se identifican imágenes informativas adicionales necesarias.
- M6: se reutiliza el recurso de herramientas plásticas existente. Las figuras de desmontaje candidatas de Parte III no se integran porque no tienen procedencia/licencia confirmada; se conservan registradas en la matriz.
- M8: flujo de diagnóstico de seis pasos; M9: flujo de factibilidad de cinco criterios; ambos conservan listas semánticas y diseño responsive.
- M10: no tiene referencias de imagen y no necesita una figura adicional para el control documental/glosario.
- QA run `47374643241`: responsive 84/84 PASS; M8/M9 producción 390/768/1366 y mockups 360/390/768/1366 sin overflow, imágenes rotas, alt ausentes ni errores; navegación 156/156 PASS; axe 0 violaciones/0 fatales. M8 mantiene una comprobación incompleta de contraste en celdas de tabla móvil, ajena al flujo; M9 sin incomplete. Pages `47374639636` SUCCESS.
- La auditoría de brechas visuales queda completada para el contenido aprobado. Los medios sin derechos/procedencia o con dependencia técnica se mantienen en matrices específicas; no impiden el cierre editorial de esta tarea.


### Cierre MAN-UX-PARTV-IMG-006C — integridad e idempotencia (2026-12-04)
- Workflow `47132382449` SUCCESS; job único `extract` y todos los pasos PASS.
- `py_compile` incluyó `scripts/integrar_iconos_sleep_mode_m7.py`; el workflow ejecutó el auditor después de extraer la fuente image14 y los recursos actuales.
- Salida exacta: `MAN-UX-PARTV-IMG-006C: iconos PNG lock/unlock individuales y testigo WebP están validados; imagen compuesta excluida; sin escritura.`
- La extracción publicó los artefactos `fuentes-extraidas` (15738195784) y `fuentes-texto-trazabilidad` (15737831206).
- Sin cambios de producción en M7 por el auditor; tarea COMPLETADA.
