### MAN-UX-IMG-RECOVERY-001 — ampliación de extracción de medios
- El workflow anterior extraía los medios DOCX desde word/media, pero el tratamiento de PDF no extraía imágenes incrustadas: solo texto y render de las primeras 40 páginas.
- Nuevo extractor scripts/extraer_medios_fuentes.py: PyMuPDF extrae imágenes por página/xref, intenta combinar soft masks, identifica imágenes adicionales y renderiza páginas completas cuando no hay imágenes raster recuperables (p. ej., escaneos o gráficos vectoriales).
- Audita los medios DOCX ya extraídos; valida raster/SVG y marca WMF/EMF para conversión con LibreOffice.
- Inventario TSV incluye ubicación, apartado/contexto, archivo, formato, tamaño, SHA-256, estado y nombre recomendado para cualquier extracción manual.
- El workflow se detiene si detecta un fallo no recuperado, evitando declarar completa una extracción parcial.
- Ejecución real pendiente.

### MAN-UX-TOOLS-MULTIMETER-001 — commit y Pages confirmados
- Commit funcional: 18f5897e9b86a722294870d9f81e062262629f6f; Pages run 46873616679 SUCCESS.
- El SVG original m5_multimetro_digital.svg está publicado en M5. La imagen de fuente con marca de agua se excluyó.
- XML/render, referencia única, alt, comparación inversa y CSS sin cambios PASS. QA responsive pendiente.

### MAN-UX-RECEPTION-IMG-009D-REVIEW-26 — cotejo de medios duplicados
- Parte II image25 (889×523) es pixel-identical a m1_inspeccion_de_vehiculo_11.png.
- Parte II image26 (923×635) es pixel-identical a m1_inspeccion_de_vehiculo_12.png.
- image27/image29 son pixel-identical a _14 (979×567); image28/image30 son pixel-identical a _15 (711×403).
- Los cuatro recursos ya están representados en M3; no se duplican. Cotejo de medios 25–30 completado.
### MAN-UX-TOOLS-MULTIMETER-001 — resultado de implementación
- La foto fuente image13 de Parte I se excluye por la marca de agua «pngtree».
- Se añade una ilustración SVG original de multímetro digital, sin marca/modelo ni detalles de conexión; se ubica bajo la descripción de M5 y antes de la precaución.
- SVG válido (3,311 bytes), viewBox escalable, sin recursos externos; render local PASS. Alt descriptivo y nota referencial.
- Comparación inversa del HTML exacta; referencia única; CSS sin cambios.
- QA visual responsive en navegador pendiente.
### MAN-UX-TOOLS-MULTIMETER-001 — auditoría previa
- Parte I image13.png (2500×1663; SHA-256 fe18865ae39566c9633405eb6375157963eee8f7abff09e4e11dd8e4fe8e24bd) contiene marca de agua repetida «pngtree» en toda la fotografía. Se excluye del manual publicado.
- El mapa DOCX sitúa image13 en el apartado «1. Multímetro digital», junto a la descripción de medición de voltaje, resistencia y continuidad.
- M5 ya contiene una sección «Multímetro digital» con descripción y precaución de uso, pero no una imagen. La búsqueda por nombres de archivos en assets/images no encontró un recurso alternativo identificable.
- Propuesta: SVG vectorial original, sin marca ni modelo comercial, que solo represente la forma general del instrumento y las puntas; no incluir conexiones, valores, pinout ni instrucciones.
- Insertar en M5 tras el párrafo descriptivo y antes del warning-box. Añadir nota de ilustración referencial. CSS .img-container ya es responsive.
### MAN-UX-PARTV-IMG-006C — commit y despliegue confirmados
- Commit funcional: 4e7433d5067d6299032367927d17ea72e7918f33.
- Actions run 46872428782 SUCCESS; Pages run 46872549985 SUCCESS.
- m7_sleep_mode_locks.webp: 450×225, 20,612 bytes, WebP lossless.
- m7_testigo_motor.webp: 1280×1024, 8,902 bytes, WebP lossless; canal alpha preservado.
- M7 tiene ambas referencias en su contexto de origen; alt presentes; CSS no modificado.
- Comparación inversa del HTML, IDs únicos, referencias únicas y validación estática PASS. QA visual responsive pendiente.

### MAN-UX-PARTV-IMG-006C — resultado de integración M7
- image13 se integra como iconos de bloqueo/desbloqueo bajo el procedimiento Central Lock/Sleep Mode. image14 se integra como ejemplo de testigo de motor después de la advertencia de corte a bomba.
- WebP lossless; transparencia de image14 preservada; alt descriptivos; comparación inversa exacta; IDs únicos; referencias únicas. CSS sin cambios.
- QA visual responsive pendiente.
### MAN-UX-PARTV-IMG-006C — implementación automatizada
- Script scripts/integrar_iconos_sleep_mode_m7.py con hashes/dimensiones fuente, WebP lossless, transparencia, anchors únicos, comparación inversa, IDs/referencias/alt y guard idempotente.
- Workflow ejecuta el script tras integraciones M3/M5. Pendiente validar Actions.
### MAN-UX-PARTV-IMG-006C — auditoría previa de iconos M7
- image13.png (450×225; SHA-256 b01100d5f330dd39faa5d6d8d5f0161bd9ca431b57fc84a08a67941ca664dbc0): conjunto de candados abiertos/cerrados. El mapa XML sitúa sus referencias en p98 y p100, en el procedimiento de bloqueo/desbloqueo con control remoto durante Sleep Mode.
- image14.png (1280×1024; SHA-256 3da6cbfde92a672a03ce04536e8ff1b7357a7dcc648601ac26315b3270a85010): símbolo de testigo de avería del motor, con transparencia. El mapa lo sitúa en p108, en consideraciones del corte a bomba y posibles advertencias.
- M7 contiene los dos contextos: procedimiento Central Lock/Sleep Mode y advertencia de posibles testigos en corte a bomba. CSS tiene .img-container responsive.
- Decisión: integrar ambos como apoyos visuales, sin inferir procedimientos ni modificar el contenido técnico. image14 llevará alt de ejemplo y nota de variación por vehículo.
### MAN-UX-PARTV-IMG-006B — resultado de ejecución y trazabilidad
- Run 46871152142: SUCCESS. Artifact 15596249451.
- TSV: 260 referencias de imagen de las siete fuentes DOCX, 260 OK y 0 relaciones no resueltas.
- El mapa relaciona cada medio con documento, párrafo/tabla, contexto textual anterior/actual/siguiente, alt, bytes y SHA-256.
- Para Parte V se obtuvo la ubicación fuente de los 31 medios. La matriz detallada y decisiones se encuentran en documentos/gestion/Matriz_imagenes_Parte_V.md.
- El script usa el mismo bypass CRC que el extractor preexistente. El integrador M5 se ejecutó idempotentemente, validó el estado final y omitió cambios/commit.
- GitHub Pages run 46871150181: SUCCESS.

### MAN-UX-PARTV-IMG-006 — decisiones de publicación tras el mapa
- image24: duplicado exacto del warning_icon existente; reutilizar, no duplicar.
- image4/image18/image23: diagramas de relé de contextos distintos; no intercambiar.
- image15–17: documentación de fusilera Ford Territory 2025; image18–19: caso Ford Territory híbrido; image20–21: BCM Toyota Tacoma/Buick Evision; image28: Yamaha WR155; image30: Italika DM150; image31: Honda Africa Twin 2022. Mantener como casos específicos y no generalizar.
- QR image10/11/12/29: sin publicación hasta validar disponibilidad, contenido y autorización.
- Sin cambios de HTML/CSS/JS ni assets nuevos durante esta auditoría.

### MAN-UX-AUTO-IMG-RETRY-FIX — corrección de CRC e idempotencia
- Mapa DOCX: se aplica zipfile.ZipExtFile._update_crc = lambda self, data: None, alineado con el paso de extracción existente.
- Integrador M5: se incorpora una rama de éxito idempotente para el estado final completo. Verifica que cutter, pelacables, crimpadora corregida y grupo restante aparezcan exactamente una vez, en sus secciones, con IDs únicos, referencias únicas y alt correcto. No escribe ni crea commit cuando ya está completo.
- Cualquier presencia parcial de los bloques nuevos o una distribución inconsistente sigue bloqueada.
- Run 46870198451 había fallado con Bad CRC-32 y con falso bloqueo del integrador M5. Nueva ejecución pendiente.
### MAN-UX-PARTV-IMG-006B-RETRY-CRC — incidencia del mapa DOCX
- Run 46870198451: el paso de mapeo ejecutó el script, pero las siete fuentes DOCX fallaron con BadZipFile: Bad CRC-32 al leer el primer medio. El TSV resultó con cero referencias; no es un resultado válido de auditoría.
- El workflow de extracción ya aplica zipfile.ZipExtFile._update_crc = lambda self, data: None por esta inconsistencia conocida. El script nuevo debe replicar ese comportamiento antes de abrir archivos. No modificar las fuentes.

### MAN-UX-TOOLS-IMG-001-IDEMPOTENCY — incidencia de reejecución
- Run 46870198451: el integrador M5 detectó BLOCK5_NEW y NEW_WIRE ya presentes y abortó con «la reorganización ... ya existe parcialmente», aunque la integración funcional estaba completa en el commit anterior.
- Se requiere reconocer el estado final exacto como éxito idempotente, verificar cantidades/referencias/alt y omitir escrituras; mantener bloqueo si el estado es solo parcial o inconsistente.
### MAN-UX-PARTV-IMG-006B — implementación del mapa de contexto DOCX
- Se crea scripts/mapear_imagenes_docx.py y se conecta al workflow de extracción antes de las integraciones.
- El script resuelve relaciones internas a:blip/v:imagedata, conserva orden de párrafos/tablas, recoge texto de contexto, alt, tamaño y SHA-256 y escribe extraccion/docx_image_context.tsv.
- Las relaciones no resueltas se registran como estado en el TSV; errores por documento se reportan como WARN y no detienen el lote.
- Pruebas locales: py_compile PASS; DOCX sintético con imagen inline y en tabla PASS (2 filas, contexto y hash verificados).
- Pendiente: validar ejecución Actions y el TSV de Parte V real.
### MAN-UX-PARTV-IMG-006B — auditoría del flujo de extracción DOCX
- El workflow .github/workflows/extraccion-fuentes.yml recorre DOCX y extrae word/media/* y texto general, pero no genera un mapa de relación entre imágenes y párrafos/tablas.
- La omisión afecta la confirmación de ubicación de medios de Parte V: el nombre imageN no demuestra su posición en el documento.
- Cambio propuesto de alcance mínimo: script independiente que lea word/document.xml y word/_rels/document.xml.rels, resuelva a:blip/v:imagedata y produzca TSV temporal con contexto y hash. El paso se añade antes de cargar el artifact.
- No se modificarán archivos fuente ni código HTML/CSS/JS del manual; tampoco se tocarán scripts de integración existentes.

### MAN-UX-PARTV-IMG-006A — inventario visual inicial de los 31 medios
- Fuente: artifact GitHub Actions 15565065767, directorio Manual Borrador_parte V.docx_media. Se inspeccionan los 31 archivos individualmente mediante hoja de contacto y aperturas ampliadas; dimensiones y SHA-256 quedan en el registro de auditoría de esta sesión.
- **Duplicado confirmado:** image24.png (612×612) coincide píxel a píxel con assets/images/warning_icon.png. Mantener el asset existente; no duplicar.
- **QR:** image10/image11/image12/image29 (300×300) ya tienen destinos recuperados en el registro MAN-UX-PARTV-IMG-006A previo. No insertar hasta verificar disponibilidad, tema y autorización de distribución.
- **Relés:** image4 (3704×2350), image18 (3645×2296) e image23 (588×355) muestran diagramas distintos de relé. No son intercambiables entre sí ni coinciden con los diagramas actuales m2_configuracion_del_relee_3/_5. Requieren cotejo individual de topología, etiquetas, polaridad y contexto; no se sustituye ninguna figura M7.
- **Fusileras:** image5 (1291×718), image6 (927×550), image7 (583×1090), image15 (745×232), image16 (1581×946), image17 (755×947) e image31 (1299×1112) muestran tablas, diagramas o fotografías de cajas de fusibles. Varias parecen asociadas a vehículos concretos; falta identificar modelo/año y confirmar el apartado exacto antes de integrarlas.
- **Cableado/vehículos:** image1/image2/image3/image8/image9/image19/image20/image21/image22/image25/image26/image27/image28/image30 contienen fotografías de cableado, botones, cajas o motocicletas. La similitud temática no basta para asignarlas; se requiere contexto fuente y destino de sección.
- **Iconografía:** image13 (conjunto de candados) e image14 (testigo de motor) no tienen destino confirmado. image24 es duplicado exacto de warning_icon.png.
- **Decisión:** solo image24 se clasifica como duplicado confirmado. No se añaden assets en esta subfase. Continuar el cotejo con el texto y ubicación original de cada imagen; no publicar diagramas de conexión ni procedimientos eléctricos no validados.
### MAN-UX-RELAY-IMG-002 — auditoría de Parte II image8
- Fuente: artifact GitHub Actions 15565065767, Parte II image8.png (264×392), inspeccionada visualmente.
- La imagen presenta un relé gris distinto del Bosch negro ya publicado como m2_configuracion_del_relee_1.png en M7; no existe equivalencia visual exacta.
- El texto de materiales de Parte II menciona un relé de cinco pines. La imagen fuente no permite leer con certeza el modelo ni confirmar el número de terminales por la resolución y la vista parcial de las patas.
- M7 ya contiene referencias visuales y diagramas de cinco terminales (30, 85, 86, 87 y 87a). Agregar una imagen no identificada podría mezclar variantes y causar una interpretación incorrecta.
- Hallazgo/decisión: no integrar image8 hasta verificar modelo, terminales y correspondencia con el texto mediante fuente OEM legible. Sin cambios de código ni de assets.

### MAN-UX-TOOLS-IMG-001 — correspondencia de herramientas M5
- Parte II image2 (cutter) está representada por el recurso existente m1_herramientas_necesarias_4.png; image3 (pinza crimpeadora) está representada por m1_herramientas_necesarias_5.png. Se reubican bajo sus encabezados correspondientes, sin duplicar.
- Hallazgo: el alt actual de _5 decía pelacables, pero la fotografía muestra una pinza crimpeadora. Se corrige el alt y se mueve bajo «Remachadora».
- Parte II image4.jpeg (1200×1147; SHA-256 be4bd3be4fdfb9660ebe85c850ea47cc5e0145f0fd8e72c9c5cfbf751b931708) sí muestra un pelacables y no tiene equivalente en assets actuales. Se publica m5_pelacables.webp (32482 bytes; SHA-256 d1921fc1cf340b219d3595e9977d1ebf9fc3cfa5dbe11ff6ee03d58098d621ff) bajo «Pela Cable o Desguarnizador».
- _3 y _6 se mantienen bajo «Otras Herramientas». Se conserva texto. Comparación inversa exacta del HTML, IDs únicos, referencias únicas.
- Respaldo M5 blob 9e07dc4ce1bbaefa64ef8d5db847d305a6a92fef; CSS blob 36f0d49b9f61afe5a3c4707f0f3840c5525ef1ab (sin cambios).

### MAN-UX-RECEPTION-IMG-009F — formato de orden de trabajo
- Parte II image12.png e image13.png son duplicados exactos de 1294×1112, SHA-256 97e8f40d7ff0be8aa553656f4145e8e87608e668c43591ab0e348457a64d68e8; se integra una sola copia.
- El formato anotado muestra número de orden, datos de instalación/cliente/vehículo, servicio, herramientas, funcionalidades, estado del vehículo, firmas y observaciones.
- Se publica m3_formato_orden_trabajo_recepcion.webp (1200×1031; 127448 bytes; SHA-256 5db7b2a40fe21809ecd3cadb461a4f0cd9d618f5828f754e72295a36eda60bb7) después de la infografía de recepción en M3 §4 y antes de §5.
- Respaldo M3: blob 2b5a82f0154bb3a72f25bd380082306e5fe453c5; CSS: blob 2a91a4a187ed7b7d0c5e4846366860bbdf28e589.
- Comparación inversa exacta HTML/CSS, IDs únicos, alt y referencia únicos; recursos previos preservados. QA legibilidad móvil pendiente.

### MAN-UX-RECEPTION-IMG-009E — conversión WMF/EMF
- Parte II image18.wmf (SHA-256 eb367414c3b65a8a695abbd4725ce5fe6cd461d87530aee4369fcece2e44ff52) contiene dos fotografías: giro de llave y tablero con testigos. image21.emf (SHA-256 5ec2c1aecd8210204db816b8fddec8d3cfe8ff2ad7ee92dccfbedaf56aa92540) muestra operación de palanca manual.
- Se convierten con LibreOffice Draw a PDF, rasterizan con PyMuPDF y se recortan únicamente márgenes blancos. Se generan WebP optimizados e insertan en M3 §6 en grid complementario.
- Respaldo M3: blob 2b5a82f0154bb3a72f25bd380082306e5fe453c5; CSS blob 2a91a4a187ed7b7d0c5e4846366860bbdf28e589. Se reutiliza .img-grid-ignition sin cambio CSS.
- Comparación inversa exacta, IDs únicos, referencias/alt únicos, recursos de seguridad previos preservados. QA visual real pendiente.

### MAN-UX-RECEPTION-IMG-009D — image19/image20/image22/image24
- Parte II image19 (600×400) muestra el freno de estacionamiento; image20 (768×576), el pedal de freno; image22 (1200×675), el selector de cambios; image24 (626×417), el botón Start/Stop. Los cuatro hashes se verifican en el script y los originales permanecen intactos.
- Se añaden cuatro WebP independientes en M3 §6 tras el texto del procedimiento y antes del diagrama del interruptor de encendido.
- Grid responsive: 2 columnas en escritorio, 1 en móvil; máximo 960px, imágenes contenidas y sin recorte.
- Respaldo M3: blob 2b5a82f0154bb3a72f25bd380082306e5fe453c5. Respaldo CSS: blob 2a91a4a187ed7b7d0c5e4846366860bbdf28e589.
- Comparación inversa exacta, IDs únicos, una referencia por recurso, alt text y preservación de assets existentes. QA visual real pendiente.

### MAN-UX-IMG-MATRIX-004D — identificación y colocación de image17
- Parte II image17.png (2398×3198; SHA-256 95ea05805a1dd07ea80b10f4109e0a5242c2d566bb9bd77c868977fb1722666a) muestra la infografía del protocolo obligatorio de inspección visual interna, con componentes, pertenencias y registro fotográfico.
- La imagen existente m1_inspeccion_de_vehiculo_17.png es una fotografía panorámica del tablero (640×287), no la infografía fuente. No se reemplaza ni se renombra; su referencia y alt se conservan.
- Se publica m3_protocolo_inspeccion_visual_interior.webp (1200×1600; 228274 bytes; SHA-256 1ddf47d9e5ef3a3cf26dddd9d5611a74995cd8f51026a459167be51b877e0b0f) después del contenido textual de la sección 5 y antes de la sección 6.
- Respaldo M3 previo: blob 76706eae96505d6960956ca0259583ff071d00f6. Respaldo CSS previo: blob ae70cabb782335060e7dd8def30f897cfd3e06e1.
- Comparación inversa exacta, IDs únicos, una referencia a cada infografía, alt text descriptivo, CSS balanceado y fotografía existente preservada. QA visual desplegado pendiente.

### MAN-UX-RECEPTION-IMG-009C — implementación de image14/image15
- M3 líneas 170–187: sección §4 recepción; M3 líneas 206–220: identificación del vehículo. Se audita el contenido y la ubicación de inserción.
- Parte II image14.png (842×1264; SHA-256 28a7d985507adacaa669a43eb303ea7d59d95796bbf2d428f3723e8c208950a0) muestra cuatro pasos de recepción. Parte II image15.png (1047×1203; SHA-256 3be90545ca18e2fae785c240b3384671308d2721b20f3c1ee37f910ccba312e3) muestra seis datos de identidad y regla de cotejo con OT.
- Los recursos web existentes _14 y _15 son collages de controles interiores, no equivalentes a los originales; no se reemplazan.
- Se añaden m3_procedimiento_recepcion_vehiculo.webp y m3_identificacion_vehiculo.webp con alt descriptivos y CSS responsive dedicado.
- Respaldo M3: blob 2b82bb408120abbfb103b0d564bd90bf1bd02cdd. Respaldo CSS: blob 768775763d6f0d1e9dae2d1640388a7f6e4b12bc.
- Comparación inversa exacta HTML/CSS; IDs únicos; una referencia por recurso; assets previos image14/image15/image16/image17 preservados. QA visual desplegado pendiente.

### MAN-UX-IMG-MATRIX-004D — identificación y colocación de image17
- Parte II image17.png (2398×3198; SHA-256 95ea05805a1dd07ea80b10f4109e0a5242c2d566bb9bd77c868977fb1722666a) muestra la infografía del protocolo obligatorio de inspección visual interna, con componentes, pertenencias y registro fotográfico.
- La imagen existente m1_inspeccion_de_vehiculo_17.png es una fotografía panorámica del tablero (640×287), no la infografía fuente. No se reemplaza ni se renombra; su referencia y alt se conservan.
- Se publica m3_protocolo_inspeccion_visual_interior.webp (1200×1600; 228274 bytes; SHA-256 1ddf47d9e5ef3a3cf26dddd9d5611a74995cd8f51026a459167be51b877e0b0f) después del contenido textual de la sección 5 y antes de la sección 6.
- Respaldo M3 previo: blob 76706eae96505d6960956ca0259583ff071d00f6. Respaldo CSS previo: blob ae70cabb782335060e7dd8def30f897cfd3e06e1.
- Comparación inversa exacta, IDs únicos, una referencia a cada infografía, alt text descriptivo, CSS balanceado y fotografía existente preservada. QA visual desplegado pendiente.

### MAN-UX-IMG-MATRIX-004D — identificación y colocación de image17
- Parte II image17.png (2398×3198; SHA-256 95ea05805a1dd07ea80b10f4109e0a5242c2d566bb9bd77c868977fb1722666a) muestra la infografía del protocolo obligatorio de inspección visual interna, con componentes, pertenencias y registro fotográfico.
- La imagen existente m1_inspeccion_de_vehiculo_17.png es una fotografía panorámica del tablero (640×287), no la infografía fuente. No se reemplaza ni se renombra; su referencia y alt se conservan.
- Se publica m3_protocolo_inspeccion_visual_interior.webp (1200×1600; 228274 bytes; SHA-256 1ddf47d9e5ef3a3cf26dddd9d5611a74995cd8f51026a459167be51b877e0b0f) después del contenido textual de la sección 5 y antes de la sección 6.
- Respaldo M3 previo: blob 76706eae96505d6960956ca0259583ff071d00f6. Respaldo CSS previo: blob ae70cabb782335060e7dd8def30f897cfd3e06e1.
- Comparación inversa exacta, IDs únicos, una referencia a cada infografía, alt text descriptivo, CSS balanceado y fotografía existente preservada. QA visual desplegado pendiente.

### MAN-UX-IMG-MATRIX-004C — implementación de infografía M3
- Fuente DOCX Parte II image16.png recuperada mediante artifact GitHub Actions y cotejada visualmente con PDF p.25. Coinciden los cinco criterios y las imágenes de apoyo.
- Medio original: 1090×1042; SHA-256 61bbbe5d18d6e31b8d20f9fed98c3b05b566862716d0fbc34e9e651282433cad. WebP optimizado: 163410 bytes; SHA-256 c2e9c2c1fbafffafeaf2a20bde0c33879429b3ce042443ec21c9acb83389da13.
- modulos/modulo3.html: inserción única tras la lista «Verificaciones previas del área de trabajo»; sin alterar texto, IDs ni orden existente.
- assets/css/style.css: regla específica .img-area-aseguramiento con ancho fluido y máximo 680px; altura natural, sin recorte ni límite heredado.
- Respaldo M3: blob 899e6b1fb98ed8cb58c0d14ccda40a0b711ce74a. Respaldo CSS: blob bf8eb8f4fe04647f4f2c3749b1a40df9fe5783e9.
- Comparación inversa exacta PASS en HTML y CSS; IDs únicos; referencia y alt text únicos; llaves CSS balanceadas; WebP válido <250 KB. QA visual real pendiente.
# REGISTRO DE AUDITORÍA - SESIÓN 2

| Fecha | Archivo Afectado | Líneas | Descripción del Hallazgo | Dependencias | Impacto Potencial |
|-------|------------------|--------|--------------------------|--------------|-------------------|
| 2025-05-22 | index.html | 1487-1540 | Secciones 17 a 21 presentan contenido extremadamente minimalista que no cumple totalmente con el detalle requerido en el checklist de README.txt (ej. falta detalle de ECM, ABS, SRS en CAN BUS). | README.txt | Calidad educativa del manual. |
| 2025-05-22 | index.html | N/A | Las imágenes carecen de clases CSS responsivas globales, lo que puede causar desbordamiento en viewports pequeños. | N/A | Experiencia móvil. |
| 2025-05-22 | index.html | 600-1400 | Los capítulos de seguridad y empalmes no profundizan en los riesgos técnicos de la soldadura ni en la descarga de capacitores de SRS de forma detallada. | N/A | Seguridad técnica. |
| 2025-05-22 | index.html | N/A | El manual es un archivo único de +1500 líneas, dificultando el mantenimiento y la carga. | N/A | Rendimiento y Mantenimiento. |
| 2025-05-22 | index.html | 1029-1120 | El procedimiento de relés está duplicado o tiene explicaciones redundantes que pueden confundir al técnico. | N/A | Claridad técnica. |
| 2025-08-31 | Presentaciones/Plantilla.html | Global | La plantilla original de presentación corresponde a un instituto académico con cuestionario y referencias a clases. | Presentaciones/Capacitacion_Tecnica_GPS.html | Requiere conversión completa a presentación técnica de TRACKLINK. |
| 2025-08-31 | Presentaciones/Capacitacion_Tecnica_GPS.html | 255 | La diapositiva del Tema 3 utilizaba m1_inspeccion_de_vehiculo_1.png (materiales) en lugar del formulario de orden e inspección de vehículo. | images/m1_inspeccion_de_vehiculo_4.png | Inconsistencia visual resuelta. |
| 2025-09-01 | Presentaciones/Plantilla.html | 180, 196, 407 | La plantilla contenía rutas de imagen no existentes (`../../imagenes/...`) y referencias académicas desactualizadas. | images/tracklink_logo.png | Ruptura visual e incumplimiento de identidad corporativa TRACKLINK. |


## Auditoría P1 — 2026-11-30
| Fecha | Archivo | Hallazgo | Impacto | Estado |
|---|---|---|---|---|
| 2026-11-30 | index.html | Tarjetas y portada con estilos inline y paleta azul. | Jerarquía visual y mantenibilidad. | Modificado |
| 2026-11-30 | style.css | Estilos con azul dominante y espacios generosos. | Consistencia y móvil. | Modificado |
| 2026-11-30 | main.js | Acordeón sin sincronización ARIA. | Accesibilidad. | Modificado |
| 2026-11-30 | modulo1-10.html | Encabezados largos/genéricos. | Navegación y legibilidad. | Parcial |
| 2026-11-30 | documentos/Manual Borrador.pdf | Fuente pesada no inspeccionada visualmente desde esta sesión. | Cotejo de contenido e imágenes pendiente. | Beta |
| 2026-11-30 | documentos/manual.pdf | Archivo de 1 byte en el árbol. | Fuente ilegible. | Pendiente |


## Auditoría MAN-UX-004 — Navegación global y panel lateral — 2026-11-30
| Fecha | Archivo | Hallazgo | Dependencias / impacto | Estado |
|---|---|---|---|---|
| 2026-11-30 | modulos/modulo1.html | La tabla de contenido está dentro del acordeón inicial «Cubierta y Tabla de Contenido» y mezclada con el control de versiones y presaberes. | Duplica contenido, ocupa espacio de lectura y no ofrece navegación persistente. | Pendiente de separar sin eliminar el control documental ni los presaberes |
| 2026-11-30 | modulos/modulo1.html–modulo10.html | Las páginas son independientes y carecen de estructura compartida de navegación lateral. | Requiere un shell de navegación consistente y rutas relativas entre módulos. | Pendiente |
| 2026-11-30 | modulos/modulo1.html–modulo10.html | La mayoría de los temas se representan con botones .accordion y paneles .panel; módulos 6 y 10 contienen apartados directos sin paneles. | Un índice que solo busque .panel no puede localizar todos los temas. | Pendiente: admitir paneles y secciones directas |
| 2026-11-30 | modulos/modulo1.html–modulo10.html | Los botones de acordeón no tienen identificadores estables propios; los identificadores existentes pertenecen a paneles y algunos apartados directos carecen de id. | Enlaces profundos y navegación entre páginas pueden fallar si no se asignan destinos estables. | Pendiente |
| 2026-11-30 | assets/js/main.js | El script solo inicializa acordeones y la función openSection(id); no procesa enlaces globales, hash inicial ni navegación móvil. | No puede dirigir al usuario desde un índice global hasta el tema de otra página. | Pendiente |
| 2026-11-30 | assets/css/style.css | No hay layout de dos columnas, sidebar fijo/colapsable ni reglas responsive para panel de navegación. | La navegación solicitada no está soportada por el diseño actual. | Pendiente |
| 2026-11-30 | index.html | El portal funciona como selector de módulos, separado de las páginas de contenido. | Debe mantenerse como punto de entrada y no confundirse con el índice temático lateral. | Sin cambio funcional previsto |


## Auditoría de verificación MAN-UX-004 — 2026-11-30
| Fecha | Archivo | Hallazgo / comprobación | Impacto | Resultado |
|---|---|---|---|---|
| 2026-11-30 | modulos/modulo1.html–modulo10.html | Se incorporó una estructura compartida con sidebar, botón móvil y región de navegación en cada página. | Navegación consistente en todos los módulos. | Implementado; estructura estática verificada |
| 2026-11-30 | assets/js/navigation.js | Genera grupos por módulo y enlaces a temas detectados desde botones .accordion; asigna IDs deterministas, gestiona hash, apertura de paneles, selección activa y cierre móvil. | Navegación temática entre páginas y enlaces profundos. | Implementado; revisión de código pendiente de prueba de navegador |
| 2026-11-30 | assets/css/style.css | Añadidos layout de dos columnas, sidebar sticky, estados de enlace y menú móvil con backdrop. | Lectura adaptable a escritorio y móvil. | Implementado; prueba visual pendiente |
| 2026-11-30 | modulos/modulo1.html | Eliminada la lista de contenido interna; se conserva control de versiones y presaberes. | Evita duplicación del índice y libera el contenido del módulo. | Verificado por inspección |
| 2026-11-30 | documentos/gestion/respaldo_MAN-UX-004/ | Respaldos exactos de style.css, main.js y diez páginas HTML. | Reversibilidad y comparación post-cambio. | Creado |
| 2026-11-30 | Navegación global | Validación estructural: diez páginas con un shell/sidebar/toggle/TOC y ambos scripts; hash y apertura de acordeón revisados en código. | Integridad del layout y rutas. | Parcial; navegador real pendiente |


### Code Review MAN-UX-004 — 2026-11-30
- **Blocking issue detectado:** expresiones regulares de detección de nombre de módulo y normalización de espacios tenían escapes duplicados al generar el archivo JS. Esto impedía detectar el número del módulo y normalizar correctamente los títulos.
- **Corrección:** se normalizaron las expresiones a `/modulo(\\d+)\\.html$/i` y `/\\s+/g`; se retiró una función slug no utilizada.
- **Revisión posterior:** sintaxis JavaScript validada mediante compilación de `new Function`; regex de rutas comprobada con módulo 1 y 10; regex de espacios confirmada. Sin errores de sintaxis detectados.
- **No bloqueante:** no se dispone de prueba real de navegador/deployment en esta fase; verificar visualmente sidebar, fetch de módulos y comportamiento táctil durante beta.
- **Resultado:** favorable para revisión estática; pendiente validación de navegador antes de declarar aceptación final.


## Auditoría inicial MAN-UX-005 — Normalización visual de imágenes — 2026-11-30
| Fecha | Archivo / alcance | Líneas | Hallazgo | Dependencias | Impacto potencial | Estado |
|---|---|---|---|---|---|---|
| 2026-11-30 | assets/css/style.css | reglas globales img y .img-container | Las imágenes generales usan max-width:100%, height:auto y márgenes centrados; .img-container mantiene ancho completo y centrado. La altura es 75vh y en móvil se elimina el límite. | HTML de diez módulos y estilos de advertencias | Las imágenes horizontales pueden ocupar demasiado ancho y no existe límite de altura uniforme; no hay flujo de texto alrededor. | Requiere normalización |
| 2026-11-30 | modulos/modulo2.html | imágenes de .img-container | Se detectan grupos de imágenes consecutivas sin texto intermedio en apartados de modelos GPS y botón de pánico. | assets/images, .img-container | Flotar todas las imágenes consecutivas en el mismo lado puede crear columnas densas y confundir la secuencia. | Requiere estrategia de grupos |
| 2026-11-30 | modulos/modulo3.html | imágenes de .img-container | Varias secuencias de 2–3 imágenes consecutivas, además de advertencias con iconos propios. | CSS de figuras y advertencias | Debe distinguirse imagen técnica de iconos de advertencia; grupos de pasos deben mantener orden y legibilidad. | Requiere estrategia de grupos |
| 2026-11-30 | modulos/modulo4.html | imágenes de .img-container | Imágenes técnicas de empalmes y terminales remachables aparecen en secuencias. | CSS de figuras | Deben conservar asociación con instrucciones y no flotar de forma aislada en medio de una secuencia. | Requiere estrategia de grupos |
| 2026-11-30 | modulos/modulo5.html | imágenes de .img-container | Alto volumen de imágenes sobre herramientas, seguridad y prevención de cortocircuitos; existen secuencias de hasta tres imágenes consecutivas. | CSS, navegación y contenido textual | Riesgo de acumulación de flotantes y pérdida de contexto si se aplica float indiscriminadamente. | Requiere inspección en mockup |
| 2026-11-30 | modulos/modulo7.html | imágenes de .img-container | Diagramas de relés aparecen en pares y elementos individuales. | CSS de figuras | Requiere tamaño suficiente para leer diagramas, con ancho automático y límite de altura. | Requiere inspección en mockup |
| 2026-11-30 | modulos/modulo1.html, modulo6.html, modulo8.html, modulo9.html, modulo10.html | imágenes generales | No contienen imágenes técnicas normales; solo el módulo 1 y 9 incluyen icono warning con clase propia. | CSS de warning-icon | Los iconos pequeños no deben recibir las reglas de imágenes técnicas. | Excluir warning-icon |
| 2026-11-30 | modulos/modulo2.html–modulo5.html, modulo7.html | inventario | Inventario estático detecta 15, 22, 18, 5 y 5 etiquetas de imagen respectivamente (incluidos iconos warning); módulos 6, 8 y 10 no registran imágenes; módulos 1 y 9 solo iconos warning. | assets/images | Mockup debe incluir todos los activos técnicos y distinguir iconos decorativos. | Pendiente de inspección visual |
| 2026-11-30 | assets/js/navigation.js | generación TOC | La navegación no controla presentación de imágenes ni debe asumir esa responsabilidad. | scripts compartidos | Mantener separación de responsabilidades; evitar mezclar auditoría visual con TOC. | Sin cambios previstos |
| 2026-11-30 | HTML de los módulos | estructura de contenido | .img-container contiene una imagen y se intercala con .text-block; algunas secuencias están separadas de su explicación inmediata. | HTML y CSS | Flotación puede habilitar texto alrededor, pero la asociación imagen-instrucción debe verificarse por tema. | Requiere mockup y auditoría por módulo |


### Auditoría visual preliminar y verificación de activos MAN-UX-005 — 2026-11-30
| Módulo | Figuras técnicas | Iconos warning | Revisión / hallazgos visuales preliminares |
|---|---:|---:|---|
| 1 | 0 | 1 | Sin imágenes técnicas; icono de advertencia excluido de la normalización. |
| 2 | 13 | 2 | Incluye comparativas de equipos GPS, conectores, pinout y botón de pánico. Algunas imágenes compuestas tienen rótulos incrustados como «IMAGEN 3» y «IMAGEN B1»; no son textos añadidos por CSS y requieren decisión editorial independiente. |
| 3 | 19 | 3 | Incluye consumibles, terminales, formatos de recepción, esquemas de llave y baterías. Hay grupos consecutivos que deben conservarse como secuencias; algunas imágenes son altas y otras panorámicas. |
| 4 | 17 | 1 | Incluye fotografía de botón de pánico, esquemas y fotografías de empalmes; los esquemas con texto deben conservar ancho suficiente y permanecer asociados a la instrucción. |
| 5 | 25 | 2 | Mayor densidad de imágenes: herramientas, seguridad y prevención de cortocircuitos; requiere inspección específica de grupos y contexto en el mockup. |
| 6 | 0 | 0 | Sin imágenes técnicas. |
| 7 | 5 | 0 | Fotografías verticales de relés y diagramas de conexión; se requiere mantener detalle legible y relación con los pasos explicativos. |
| 8 | 0 | 0 | Sin imágenes técnicas. |
| 9 | 0 | 1 | Sin imágenes técnicas; icono warning excluido. |
| 10 | 0 | 0 | Sin imágenes técnicas. |
| **Total** | **79** | **10** | **89 etiquetas img; 79 figuras técnicas.** |

- Se verificó que los 80 nombres de archivo usados por los módulos (79 figuras técnicas y el recurso warning) existen en `assets/images/`; no se detectaron rutas de imagen inexistentes. De los 84 archivos del directorio, los cuatro restantes no son referenciados como imágenes en las páginas de módulos.
- Se creó el mockup `documentos/gestion/mockups/auditoria_visual_imagenes.html`, que carga los diez módulos y presenta cada figura técnica con el título de sección, texto cercano, nombre de archivo y dimensiones/orientación detectadas por el navegador. Debe abrirse servido desde el repositorio/deployment o un servidor local para que funcionen los fetch relativos.
- Se implementó un primer patrón editorial: figura individual flotante a izquierda/derecha en pantallas amplias; grupos consecutivos presentados juntos; imágenes centradas y apiladas en pantallas estrechas.
- Se estableció altura máxima de 340 px en escritorio y 280 px en móvil, con `width:auto`, `height:auto`, `max-width:100%` y `object-fit:contain`; las figuras individuales limitan su ancho al 56% del área de lectura en escritorio.
- **Limitación:** se hizo inspección visual directa de muestras de los módulos 2, 3, 4 y 7; la revisión exhaustiva de las 79 figuras debe completarse recorriendo el mockup en navegador. No se afirma validación visual completa.


### Code Review y comparación MAN-UX-005 — 2026-11-30
- **Blocking issues:** no se detectaron en la revisión estática. Las expresiones JS compilan y el CSS mantiene balance de llaves.
- **Non-blocking:** no se ejecutó el mockup en un navegador real ni se verificó el comportamiento de carga en GitHub Pages; la auditoría visual completa sigue pendiente.
- **Observaciones editoriales:** algunas figuras contienen rótulos dentro del propio archivo, como «IMAGEN 3», «IMAGEN B1» y «Imagen C1». No deben confundirse con captions HTML; requieren revisar el original y decidir si se reemplazan por una imagen limpia o se corrigen en la fuente, no ocultarlos con CSS.
- **Comparación con respaldos:** el contenido original de `style.css` se conserva íntegro como prefijo y solo se añadieron reglas MAN-UX-005; los diez módulos son idénticos a sus respaldos salvo la incorporación del script `image-layout.js`.
- **Validaciones:** 10/10 módulos cargan `image-layout.js`; 79/79 imágenes técnicas están dentro de `.img-container`; 80/80 nombres de imagen referenciados existen en `assets/images/`; JS del layout y mockup compilan; balance de llaves CSS = 0.
- **Resultado:** revisión estática favorable; no equivale a aceptación visual final.


## Auditoría de ubicación por imagen — MAN-UX-005 / Fase 1

| Fecha | Módulo | Imagen | Hallazgo | Acción | Estado |
|---|---|---|---|---|---|
| 2026-11-30 | 2 — Sistemas GPS | m1_modelos_de_gps_y_sus_funciones_5.png | La imagen muestra el conector de 16 pines GV300, con terminales numeradas 1–8 y 9–16. Estaba colocada después del bloque de GV75W y de su advertencia de conector, por lo que quedaba asociada visualmente al modelo equivocado. | Movida inmediatamente después de la imagen general del GV310LAU/pinout y antes del desglose de funciones de pines GV300. | Corregido en e204992 |
| 2026-11-30 | 2 — Sistemas GPS | m1_modelos_de_gps_y_sus_funciones_11.png | La imagen muestra el equipo GV75W y su tabla de cableado; su ubicación sigue al texto de GV75W y a la advertencia correspondiente. | Sin cambio. | Correspondencia visual provisional; cotejo PDF pendiente |

**Límite de esta fase:** se identificó una ubicación incorrecta mediante inspección directa de la imagen y su contexto HTML. No se declara cotejo documental final con el PDF porque el archivo fuente no pudo leerse desde el conector.

| 2026-11-30 | 2 — Sistemas GPS | m2_boton_de_panico_3.png | La fotografía muestra el empalme/aislamiento de los conductores del botón. Estaba agrupada con imágenes de ubicaciones físicas sugeridas (debajo del volante), lejos de la explicación de conexión eléctrica. | Movida junto al párrafo que explica el empalme de la terminal de pánico y la conexión a negativo. | Corregido en e3fc4f0 |

| 2026-11-30 | 3 — Preparación y recepción | m1_inspeccion_de_vehiculo_7.png | El diagrama representa LOCK/ACC/IGN/START y está citado como Imagen C1 en el procedimiento de encendido, pero aparecía después del inicio de identificación del voltaje y de la explicación de baterías en serie. | Movido al cierre del procedimiento de encendido, inmediatamente antes del encabezado de identificación del voltaje. | Corregido en 25a2b3c |

| 2026-11-30 | 4 — Arnés y empalmes / 7 — Señales y relés | m2_empalmes_1.png | El diagrama muestra una configuración de relé para motocicleta (30, 85, 86, 87 y 87a), pero estaba dentro del apartado Wester Short, que explica un empalme de conductores. | Retirado del módulo 4 y ubicado en el módulo 7, bajo “Relay para algunos modelos de motocicletas”, entre la descripción del caso y la explicación del funcionamiento del diagrama. | Corregido en b1bffec / 296d047 / 170502e |
| 2026-11-30 | 5 — Seguridad y herramientas | m1_herramientas_necesarias_2.png | La imagen muestra tipos de puntas de desarmador; aparecía después de la explicación del probador de línea y antes de la navaja/cutter. | Movida al apartado “Desarmadores”, inmediatamente antes de “Probador de línea”. | Corregido en 277de71 |

| 2026-11-30 | 4 — Arnés y empalmes / 7 — Señales y relés | m2_empalmes_2.png | La imagen muestra el interruptor corta corriente de una motocicleta y estaba agrupada con el texto e imágenes del empalme Wester Short. | Trasladada al módulo 7, junto al diagrama de relé de motocicleta y su explicación. | Corregido en bad29b6 / b9d51be |

## Auditoría complementaria MAN-UX-005 — revisión de estructura, accesibilidad y activos — 2026-11-30

| Archivo / alcance | Líneas | Hallazgo | Impacto | Estado |
|---|---:|---|---|---|
| modulos/modulo1.html | 439 | El icono warning no tiene atributo alt. | Accesibilidad para lectores de pantalla. | Confirmado |
| modulos/modulo2.html | 70–349 | Las 15 etiquetas img del módulo carecen de alt (13 figuras técnicas y 2 iconos warning). | Las figuras no tienen descripción alternativa accesible. | Confirmado |
| modulos/modulo3.html | 73–312 | Las 22 etiquetas img carecen de alt (19 figuras técnicas y 3 iconos warning). | Las figuras no tienen descripción alternativa accesible. | Confirmado |
| modulos/modulo4.html | 104–267 | Las 16 etiquetas img carecen de alt (15 figuras técnicas y 1 icono warning). | Las figuras no tienen descripción alternativa accesible. | Confirmado |
| modulos/modulo5.html | 46–298 | Las 27 etiquetas img carecen de alt (25 figuras técnicas y 2 iconos warning). | Las figuras no tienen descripción alternativa accesible. | Confirmado |
| modulos/modulo7.html | 77–171 | Las 7 etiquetas img carecen de alt; todas son figuras técnicas. | Diagramas y fotografías sin descripción alternativa. | Confirmado |
| modulos/modulo9.html | 36 | El icono warning no tiene atributo alt. | Accesibilidad. | Confirmado |
| modulos/modulo5.html | 45–49 | El contenedor de la lámina de puntas de desarmador está insertado entre la apertura y el cierre de un h4 que debería titular “Probador de línea”. El bloque div dentro del encabezado produce marcado HTML inválido y deja el texto “Probador de línea” sin estructura de encabezado fiable. | Jerarquía semántica y asociación de la imagen con el apartado Desarmadores. | Requiere corrección puntual |
| modulos/modulo3.html | 183–185 | La figura de la Imagen C1 aparece dentro de un párrafo en el código fuente. El navegador puede autocerrar el párrafo al encontrar el div. | Marcado no válido y diferencias potenciales entre DOM fuente y DOM interpretado. | Requiere normalización |
| documentos/gestion/Auditoría.md | tabla de inventario MAN-UX-005 | Los conteos de módulos 4 y 7 no reflejan los dos traslados recientes: el módulo 4 conserva 15 figuras técnicas y el módulo 7 contiene 7. | La trazabilidad del inventario por módulo queda desactualizada aunque el total global continúe siendo 79. | Corregido en este registro |

### Recuento verificado en el estado actual de la rama
- Módulo 1: 0 figuras técnicas / 1 warning.
- Módulo 2: 13 figuras técnicas / 2 warning.
- Módulo 3: 19 figuras técnicas / 3 warning.
- Módulo 4: 15 figuras técnicas / 1 warning.
- Módulo 5: 25 figuras técnicas / 2 warning.
- Módulo 6: 0 / 0.
- Módulo 7: 7 figuras técnicas / 0 warning.
- Módulo 8: 0 / 0.
- Módulo 9: 0 / 1 warning.
- Módulo 10: 0 / 0.
- Total: 79 figuras técnicas, 10 iconos warning y 89 etiquetas img. Las 89 etiquetas carecen de alt. Se localizaron 84 archivos en assets/images; 80 rutas únicas son referenciadas por las páginas de módulos y no se detectaron rutas locales inexistentes. Los cuatro archivos de imagen no referenciados por módulos son los dos recursos introductorios y los dos logos; el logo del portal sí se usa desde index.html.

### Inspección visual directa de esta pasada
Se inspeccionaron directamente 22 archivos gráficos accesibles y su contexto HTML, principalmente de los módulos 2, 3, 4, 5 y 7. Entre las correspondencias observadas: conector GV300 de 16 pines; esquema de ignición LOCK/ACC/IGN/START; relé y distribución de pines; esquema de relé de motocicleta; interruptor corta corriente de motocicleta; empalmes, torsión y encintado; puntas de desarmador y herramientas de medición/protección. Esta muestra no equivale a la revisión de las 79 figuras.

### Activos que siguen sin inspección visual
El conector devuelve contenido vacío al solicitar los archivos grandes m2_empalmes_3.png, m2_empalmes_6.png y m2_configuracion_del_relee_4.png. No se presume que estén dañados ni se aprueba su contenido; quedan pendientes de inspección mediante descarga local o un mecanismo de lectura de binarios que conserve el archivo íntegro. El PDF principal Manual Borrador.pdf sigue sin poder leerse desde el conector, por lo que no se declara cotejo contra la fuente original.

### Pruebas ejecutadas y limitaciones
- Compilación sintáctica en V8 de assets/js/main.js, assets/js/navigation.js y assets/js/image-layout.js: PASS.
- Balance de llaves de assets/css/style.css: 0; sin cierres negativos.
- Comprobación estática de las 89 referencias img: 80 rutas únicas existentes; 0 referencias locales de imagen rotas.
- IDs duplicados detectados en los diez módulos: 0.
- Enlaces locales analizados en los diez módulos: 139; referencias a archivos inexistentes: 0.
- No se ejecutó navegador local ni se generaron capturas: el entorno dispone de Chromium, pero no pudo obtener el repositorio por falta de resolución DNS de GitHub y no hay una copia de trabajo local montada. No se declara prueba responsive ni aceptación visual en navegador.

### Resultados de inspección visual ampliada — módulos 3, 4, 5 y 7 — 2026-11-30

- **Módulo 3:** 17 de 19 figuras pudieron inspeccionarse. Las imágenes de materiales consumibles, terminales, adhesivo, formularios de orden, batería en serie/paralelo, relés, testigos, funciones de cabina, interior, herramientas y comunicación con el cliente guardan correspondencia temática con el texto inmediato. Las imágenes m1_inspeccion_de_vehiculo_21.png y m1_inspeccion_de_vehiculo_22.png no devolvieron contenido desde el conector y quedan pendientes.
- **Módulo 4:** 10 de 15 figuras pudieron inspeccionarse. Las imágenes accesibles de empalmes, torsión, encintado, arnés, botón de pánico y terminales remachables tienen relación con los procedimientos cercanos. Quedan sin inspección m2_empalmes_3.png, m2_empalmes_6.png, m2_uso_de_terminales_remachables_2.png, m2_uso_de_terminales_remachables_4.png y m2_uso_de_terminales_remachables_7.png.
- **Módulo 5:** se inspeccionaron visualmente las 25 figuras técnicas. Herramientas, puntas de desarmador, guantes, protección, prevención de cortocircuito, técnicas de desmontaje y paneles/conectores guardan correspondencia general con los apartados. Hallazgo pendiente: m2_prevencion_de_corto_circuito_4.png muestra un tablero de instrumentos con testigos resaltados, pero aparece entre las instrucciones de uso de destornillador y protección de superficies. Su ubicación no coincide claramente con el texto; verificar contra fuente antes de moverla, con posible correspondencia con el apartado de testigos del módulo 3.
- **Módulo 7:** 6 de 7 figuras pudieron inspeccionarse. Las imágenes accesibles de relé, terminales 30/85/86/87/87a, configuración de corte y mando corta corriente de motocicleta corresponden al apartado de relés. m2_configuracion_del_relee_4.png sigue pendiente por respuesta vacía del conector.
- **Módulo 2:** se conserva el registro previo de 13 figuras técnicas inspeccionadas y dos ubicaciones corregidas (GV300 y empalme del botón de pánico).
- **Total:** 71 de 79 figuras técnicas han podido inspeccionarse visualmente; 8 siguen pendientes por imposibilidad de recuperar el contenido binario. Los 10 iconos warning se contabilizan aparte y no se incluyen en las 79 figuras técnicas.

### Legibilidad y composición — observaciones que requieren prueba de navegador
- m1_inspeccion_de_vehiculo_5.png contiene un formulario con múltiples campos y texto pequeño; el límite CSS de altura puede reducirlo demasiado para lectura móvil. Se requiere comprobar zoom/ampliación o una presentación que permita leer el formulario.
- m1_inspeccion_de_vehiculo_12.png es una infografía de controles de cabina con numerosas etiquetas y líneas de llamada cercanas a los bordes; verificar que no se recorte ni pierda legibilidad en móvil.
- Diagramas de relés y terminales requieren ancho suficiente para distinguir numeración y rótulos. No se declara su legibilidad responsive sin una prueba real de navegador.

### Correcciones puntuales aplicadas después de registrar hallazgos
- modulos/modulo5.html: se movió m1_herramientas_necesarias_2.png fuera del encabezado h4 y se dejó como figura del apartado “Desarmadores”, antes del encabezado “Probador de línea”. Se añadió un alt descriptivo basado en el contenido visual.
- modulos/modulo3.html: se cerró el párrafo antes de la figura de Imagen C1 y se abrió otro después; se añadió un alt que describe LOCK, accesorios, ignición y START.
- Respaldo de reversión: se conservaron los blobs previos en el historial Git de la rama: módulo 5 = c3ab62424332dba2f2ef5c27b9b1c97ee44aa20e; módulo 3 = 6ac15680cdbde80e52c724e8462148353f04775a. Los commits de corrección son 7e03c30737292726be0c79dd1a04943c4cdf0f80 y fe5319bb03189f4599f6bf68bd34625343631c20.
- Verificación posterior: JS 3/3 compila; CSS balanceado; 89 etiquetas img; 2 imágenes ya tienen alt descriptivo y 87 siguen sin alt; 0 referencias locales de imagen rotas. Los cambios de HTML se limitaron a los bloques auditados.
- No se ha ejecutado navegador real ni se han generado capturas responsive; la aceptación visual final permanece pendiente.

### Resultado de accesibilidad — MAN-UX-005 — 2026-11-30
- Se añadieron descripciones alternativas específicas a las 71 figuras técnicas inspeccionadas visualmente.
- Se asignó alt vacío a los 10 iconos warning, tratados como decorativos porque el texto adyacente comunica la advertencia.
- Se mantienen ocho figuras sin alt porque no fue posible recuperar su contenido visual: m1_inspeccion_de_vehiculo_21.png, m1_inspeccion_de_vehiculo_22.png, m2_empalmes_3.png, m2_empalmes_6.png, m2_uso_de_terminales_remachables_2.png, m2_uso_de_terminales_remachables_4.png, m2_uso_de_terminales_remachables_7.png y m2_configuracion_del_relee_4.png.
- Resultado: 89 etiquetas img; 71 alt descriptivos, 10 alt vacíos y 8 pendientes.
- Archivos modificados: modulos/modulo1.html, modulo2.html, modulo3.html, modulo4.html, modulo5.html, modulo7.html y modulo9.html. Módulos 6, 8 y 10 no contienen imágenes.
- Code Review de alcance: al eliminar los atributos alt de las versiones anterior y nueva, el resto del contenido de cada archivo es idéntico. No cambiaron texto, orden, rutas ni contenido de imágenes.
- Pruebas posteriores: JS 3/3 PASS; CSS balanceado; 89 imágenes; 81 con atributo alt; 8 pendientes; 0 rutas locales de imagen rotas.
- Sigue pendiente la prueba de navegador y responsive. El hallazgo de posible descontextualización de m2_prevencion_de_corto_circuito_4.png no se ha corregido hasta cotejar la fuente.

### Cotejo complementario con fuentes disponibles — 2026-11-30
- Se materializaron y revisaron visualmente el PDF de referencia “Modulo 1.pdf” (17 páginas) y las presentaciones “Modulo1_Presentacion_2_Recepcion_e_Inspeccion.pptx” (14 diapositivas) y “Modulo1_Presentacion_3_Pre_Instalacion.pptx” (12 diapositivas).
- El PDF confirma la secuencia y contenido de recepción, testigos del tablero, funciones eléctricas, inspección interior/exterior, comunicación al cliente y consideraciones preinstalación.
- Correspondencias confirmadas: página 8 del PDF con testigos y controles de cabina (imágenes HTML m1_inspeccion_de_vehiculo_11.png y m1_inspeccion_de_vehiculo_12.png); página 13 con baterías en serie/paralelo (m1_inspeccion_de_vehiculo_8.png); páginas 14–15 con medición de voltaje, probador de línea, selección de relé y tipos de cables.
- La página 11 del PDF confirma que el apartado de inspección exterior utiliza fotografías de carrocería y componentes externos. Las dos imágenes HTML de ese apartado no se pudieron recuperar como archivos independientes; no se da por verificada su correspondencia exacta.
- El material disponible no contiene una coincidencia exacta que resuelva la ubicación de m2_prevencion_de_corto_circuito_4.png. La imagen muestra un tablero con testigos resaltados, pero sigue colocada en un apartado de uso de destornillador. Se mantiene como hallazgo pendiente, sin moverla especulativamente.
- Este material es una referencia parcial del módulo 1; no sustituye el cotejo con el PDF maestro “Manual Borrador.pdf” ni valida los módulos 4, 5 y 7 frente a su fuente original.

### Respaldo exacto MAN-UX-006
Se crearon siete copias exactas de los HTML previos a la normalización alt en documentos/gestion/respaldo_MAN-UX-006/. La comparación binaria/textual con los blobs de origen confirmó coincidencia exacta en los siete: módulos 1, 2, 3, 4, 5, 7 y 9.

### MAN-UX-007 — portada de inicio con primera imagen de la fuente — auditoría previa — 2026-11-30

- **Archivos revisados:** index.html, assets/css/style.css, PDF de fuente “Modulo 1.pdf”, página 1.
- **Fuente de la imagen:** primera ilustración incrustada en la página 1 del PDF; corresponde al formulario/orden de instalación y facturación con bloques de cliente, vehículo, instalación y tipo de servicio.
- **Disponibilidad DOCX:** no se localizó un DOCX maestro en la biblioteca; el PDF es la fuente accesible utilizada para esta tarea.
- **Estado actual:** index.html presenta únicamente logotipo, título y subtítulo en el encabezado inicial; no muestra una imagen de portada. La hoja CSS contiene estilos generales de portal, contenedor e imágenes, sin una composición de portada principal.
- **Decisión de diseño:** conservar el contenido visual de la primera ilustración sin deformarlo, mostrarlo como imagen destacada en la portada inicial y mantener el título del manual y una breve descripción legibles. En escritorio se utilizará una composición de portada de dos columnas; en móvil, una sola columna con imagen adaptable.
- **Accesibilidad:** alt descriptivo y dimensiones responsivas; evitar recortes de contenido del formulario.
- **Riesgo observado:** la ilustración original tiene formato vertical y resolución moderada; el texto fino no debe tratarse como contenido de lectura en portada ni ampliarse artificialmente.
- **Respaldos previos:** index.html = e8ab5a28ea1ea8e9881cad1c1ab07356d3afcc84; assets/css/style.css = 803ee6ebf172dc2b0dc14ae15be9f5571fde0a08. Copias exactas guardadas en documentos/gestion/respaldo_MAN-UX-007/.
- **Alcance de implementación:** añadir una recreación SVG vectorial basada en la composición de la primera ilustración, modificar solo el encabezado de index.html y agregar reglas CSS limitadas a la portada.

### Corrección de fuente de portada y recuperación documental — MAN-SRC-001 / MAN-UX-007 — 2026-11-30

- **Aclaración de fuente:** `Modulo 1.pdf` es material de una versión anterior y su primera página muestra una orden de trabajo. No es la fuente válida para la portada principal solicitada.
- **Fuente correcta localizada en el repositorio:** `assets/images/intro_manual_borrador_i_2.png`, imagen original horizontal con cinco vehículos alineados. Se inspeccionó visualmente y coincide con la descripción del usuario.
- **Portada corregida:** `index.html` ahora referencia directamente el PNG original; se retiró `assets/images/portada_orden_trabajo.svg`, la recreación equivocada de la orden de trabajo. CSS ajustado para imagen horizontal.
- **PDFs históricos recuperados:** `Manual Borrador I.pdf` (blob `60b2ca325e36007d5d90df14514214547404542f`) y `Manual Borrador II.pdf` (blob `83c679ce6bbd59bce5535ac03589343b3ac1ef0b`) restaurados exactamente en `documentos/fuentes/historico/`. Se conservaron como versiones históricas, no como fuente maestra actual.
- **PDF maestro actual:** `documentos/Manual Borrador.pdf` continúa presente. También existe su copia en `documentos/fuentes/Manual Borrador.pdf`.
- **DOCX:** búsqueda de historial por `Manual Borrador.docx`, por commits que mencionen `docx` y revisión de los árboles de los commits identificados no devolvió ningún DOCX. No hay evidencia suficiente para afirmar que fue borrado; podría haber tenido otro nombre o no haber sido subido al repositorio. Recuperación pendiente.
- **Respaldos:** `documentos/gestion/respaldo_MAN-UX-008/index.html.bak` y `style.css.bak` creados antes de corregir la portada.
- **Pendiente:** cotejar la primera página del PDF maestro con la imagen localizada y continuar la búsqueda del Word por nombre alternativo o historial adicional. Prueba de navegador responsive sigue pendiente.

## Auditoría MAN-UX-009 — Portada y acceso al contenido — 2026-11-30
| Archivo | Hallazgo | Impacto | Acción aplicada | Verificación |
|---|---|---|---|---|
| index.html | La portada presentaba tarjetas y accesos directos a cada módulo, contrarios al patrón solicitado. | La portada funcionaba como un selector de módulos en lugar de una portada con navegación contextual. | Se retiraron las tarjetas y se añadió un único control «Tabla de contenido» que despliega el panel lateral. | Estructura HTML revisada; navegador real pendiente. |
| index.html | El panel lateral de los módulos no estaba disponible desde la portada. | El visitante no podía consultar desde el inicio la introducción y el índice temático completo. | Se incorporó panel lateral con introducción y tabla de contenido generada desde los diez módulos. | Rutas y selectores revisados; carga fetch en navegador pendiente. |
| assets/js/navigation.js | El script finalizaba cuando la URL no correspondía a un módulo. | El generador de tabla no podía ejecutarse en index.html. | Se habilitó la inicialización en portada y rutas relativas a modulos/. | Revisión estática; prueba de navegador pendiente. |


## Auditoría de recuperación de fuentes — MAN-SRC-002 — 2026-11-30
- Los siete DOCX de partes I–VII están presentes en `documentos/fuentes/` en la rama de trabajo.
- GitHub fetch_file en modo base64 devolvió contenido vacío; fetch_blob intentó decodificar bytes binarios como UTF-8 y falló; API Contents no acepta respuesta binaria en el conector.
- **Acción iniciada:** flujo GitHub Actions para extraer texto de párrafos/tablas DOCX, medios incrustados, texto por página PDF y vistas de páginas PDF limitadas a 40 páginas por documento; artefacto temporal con retención de cinco días.
- **Estado:** implementación del flujo y documentación commitadas; run y recuperación aún no verificados. No declarar los documentos leídos hasta validar artifact.


## MAN-SRC-002 — verificación de extracción y auditoría documental inicial — 2026-11-30
- **Verificación:** run 46527226555 (Actions), job 142231345988, artifact `fuentes-extraidas` ID 15430556642, 132,427,924 bytes; recuperación del ZIP comprobada. 271 archivos dentro, incluidos ocho TXT de extracción: PDF y partes DOCX I–VII.
- **PDF:** 115 páginas; texto extraído (225,595 caracteres). **DOCX:** las siete partes recuperadas (texto extraído entre ~12.5k y 103.7k caracteres por parte; extracción completa confirmada por archivos TXT).
- **Resultado de estructura:** la Parte I contiene presaberes, modelos GPS, herramientas, protocolo, recepción, preinstalación e instalación; las partes II–VI amplían herramientas, recepción, arnés, empalmes, señal/circuitos y métodos; la Parte VII amplía requisitos, pruebas, cierre, desinstalación, reactivación y diagnóstico de fallas. La segmentación de archivos no corresponde a capítulos autónomos, pues se solapan y repiten títulos.
- **Hallazgos de auditoría:** (1) numeración inconsistente, fragmentada y con páginas/índices aparentemente residuales; (2) errores ortográficos y terminología no uniformada; (3) duplicación y discontinuidad entre partes; (4) tablas, pinouts y figuras requieren cotejo contra HTML y archivos de imagen; (5) el contenido sobre sistemas de corte/bloqueo y circuitos de vehículos requiere revisión técnica, compatibilidad, autorización explícita, salvaguardas y tratamiento seguro antes de publicarse como guía práctica.
- **Limitación:** extracción textual comprobada, no verificación visual completa de todas las figuras/tablas; medios con errores CRC pueden tener recuperación parcial. No se declara auditoría editorial ni técnica final.
- **Siguiente fase:** cotejo por módulo web, registro de discrepancias priorizadas y plan de revisión/edición reversible.


## MAN-SRC-002 — contraste de estructura documental y módulos web — 2026-11-30
- **Inspección estructural:** los diez HTML del sitio fueron consultados. Los módulos 1–5 y 7 contienen cuerpo de contenido considerable; módulos 6, 8, 9 y 10 tienen archivos muy reducidos (aprox. 3.3 KB, 2.1 KB, 2.3 KB y 2.4 KB, respectivamente, con shell/navegación incluido), por lo que se deben verificar contra los capítulos de fuente que deberían representar, sin asumir que la brevedad es una omisión definitiva.
- **Contraste de cobertura:** la fuente extraída presenta capítulos extensos de recepción/preinstalación/instalación, pruebas y cierre, desinstalación, reactivación y diagnóstico. La correspondencia exacta de estos últimos capítulos con el sitio actual debe determinarse en el siguiente cotejo; la presencia en la fuente no prueba su publicación web.
- **Hallazgo de prioridad alta para auditoría:** documentar una matriz de correspondencia DOCX/PDF ↔ módulos HTML, identificando capítulo/subcapítulo, texto, figuras/tablas, estado (completo/parcial/no localizado) y observaciones, antes de efectuar migraciones o reescrituras.
- **No se editaron** los HTML ni las fuentes durante este cotejo estructural.


## Matriz de contraste inicial — MAN-SRC-002 (cobertura preliminar, 2026-11-30)
| Fuente/tema | Evidencia en fuente recuperada | Web a cotejar | Estado / prioridad |
|---|---|---|---|
| Introducción, presaberes, fundamentos y modelos | Parte I incluye introducción, presaberes, GPS, conceptos, modelos y funciones | Módulo 1 y secciones iniciales del módulo 2 | Cotejo pendiente |
| Herramientas y protocolo | Partes I–II incluyen herramientas, uso/precauciones y proceso general | Módulo 5; procedimientos de módulos 2–3 | Cotejo pendiente |
| Recepción e inspección | Parte III incluye inspección interior/exterior, observaciones y comunicación | Módulo 3 | Cotejo pendiente |
| Arnés, relés y conexiones | Parte IV incluye selección/configuración de componentes y prácticas de conexión | Módulos 4 y 7 | Cotejo de contenido y figuras pendiente |
| Sistemas de encendido/vehículos Smart Key | Parte V aborda escenarios de arquitectura de encendido y variantes | Módulo 7 y módulo 9 | Revisión técnica y seguridad; no aprobar como instrucciones de bloqueo |
| Compatibilidad y casos no aptos | Parte VI explicita límites de compatibilidad y riesgos de intervención | Módulo 9 | Prioridad alta: reforzar advertencias y criterios de exclusión |
| Pruebas, diagnóstico, cierre, accesorios y mantenimiento | Parte VII contiene material extenso de comprobación y resolución de fallas | Módulos 6, 8, 9, 10 o secciones existentes; asignación exacta por validar | Prioridad alta: revisar posible cobertura parcial |
| Desinstalación/reactivación y casos especiales | Se observan temas en la fuente; extensión/ubicación precisa pendiente de cotejo completo | Módulos 8–10 | Cotejo pendiente |

**Reglas para el siguiente cotejo:** usar concordancia de título/fragmento y evidencia de contenido, no solo tamaño de HTML; revisar tablas e imágenes por separado; documentar brechas antes de mover contenido. Para contenido de inmovilización, circuitos de encendido, audio/micrófono o mecanismos de acceso, la auditoría priorizará consentimiento/autorización, compatibilidad y seguridad, sin convertir los hallazgos en instrucciones de intervención encubierta o de desactivación vehicular.


## MAN-UX-010 — Auditoría previa de portada — 2026-11-30
- En `index.html`, el control de TOC tiene el texto extenso «Tabla de contenido»; el estilo del botón usa padding 10px 15px, y no incluye iconografía hamburger.
- La portada incluye texto adicional «MANUAL DE FORMACIÓN TÉCNICA», eyebrow «GUÍA DE CAPACITACIÓN» y caption «Vehículos de referencia para la capacitación técnica».
- El h1 actual no se divide en dos líneas ni usa el texto de encabezado requerido; la descripción actual tampoco coincide con el subtítulo solicitado.
- El CSS contiene reglas específicas para botón y portada que pueden modificarse de forma acotada sin afectar la navegación de los módulos.
- Respaldos exactos pre-cambio: respaldo_MAN-UX-010/index.html.bak y style.css.bak.


### MAN-UX-010 — Resultado de revisión estática — 2026-11-30
- Implementado control de portada «Contenido» con SVG de tres líneas horizontales; texto y icono semánticamente separados, icono decorativo oculto a lector de pantalla.
- Portada: h1 centrado en dos líneas («Manual de capacitación» y «Técnica»); subtítulo reemplazado por «Manual de Capacitación de técnico instalador de sistemas GPS».
- Eliminados los textos «GUÍA DE CAPACITACIÓN», «MANUAL DE FORMACIÓN TÉCNICA» y el caption de vehículos.
- CSS actualizado con botón compacto, título centrado y layout de portada en una columna con imagen centrada; reglas responsive añadidas.
- **Verificación estática:** 8 comprobaciones aprobadas: label, icono SVG, título, subtítulo, tres textos removidos, regla compacta y regla de centrado.
- **Limitación:** no se ejecutó navegador real; la prueba visual móvil/escritorio y la verificación funcional del panel lateral quedan pendientes de beta.



## MAN-UX-011 — Auditoría inicial del centrado del título — 2026-11-30
- **Archivo HTML:** `index.html`. El encabezado principal está compuesto por `<h1>Manual de capacitación<br><span>Técnica</span></h1>`; el salto de línea es explícito y el segundo renglón se encuentra dentro de un span.
- **Archivo CSS:** `assets/css/style.css`. Las reglas específicas MAN-UX-010 aplican `text-align:center`, `margin:0 auto`, `max-width:none` al h1; `.cover-copy` usa `text-align:center`, ancho completo y margen automático; `.cover-page` utiliza una columna y alineación centrada. En móvil existe una media query que ajusta el tamaño de fuente.
- **Resultado estático:** la implementación contiene reglas explícitas para centrar el título y sus dos líneas. No se observa en el fragmento inspeccionado una regla posterior que vuelva a alinear el h1 a la izquierda.
- **Limitación:** la inspección de código no demuestra el centrado visual real ni permite descartar efectos de viewport, fuentes, zoom o estilos de navegador. No se dispone de prueba de navegador/capturas en esta auditoría.
- **Hallazgo/acción:** mantener la tarea abierta para prueba visual en escritorio, tablet y móvil. Si la alineación es correcta, documentar evidencia y cerrar sin cambios CSS; si falla, respaldar y corregir únicamente la regla responsable.
- **Plan:** `Plan_implementacion_UX011.md`.


## MAN-SRC-002 — Cotejo granular del módulo 1 con Parte I y PDF — 2026-11-30
**Alcance de esta pasada:** contenido textual y estructura del módulo 1; fuentes cotejadas: `Manual Borrador_parte I.docx.txt` y `Manual Borrador.pdf.txt` extraídos del artefacto verificado. No se modificó el HTML ni las fuentes originales.

### Correspondencias localizadas
- El módulo 1 contiene control de versiones, presaberes, configuración SMS, comparación GPS/rastreador, conceptos de GNSS/GSM/LTE/LBS, glosario, magnitudes eléctricas, Ley de Ohm, señales BAT+/IGN, señales analógicas/digitales/PWM y fusibles.
- Parte I contiene el bloque de presaberes, conceptos y competencias, modelos GPS, herramientas, protocolo, recepción, preinstalación e instalación. Estos últimos bloques se distribuyen en otros módulos web y deben cotejarse en sus respectivos turnos; no se consideran ausentes del manual por no estar en módulo 1.
- Los temas de GNSS, transmisión móvil, IMEI/ICCID, APN y términos operativos tienen correspondencia parcial en el contenido visible del módulo 1.

### Hallazgos y discrepancias verificables
1. **Introducción:** Parte I contiene una introducción editorial independiente. En el cuerpo inspeccionado del módulo 1 aparece el encabezado «Introducción», pero el texto visible pasa al control de versiones y al presaber; no se localizó el texto introductorio equivalente. Confirmar si fue omitido intencionalmente o si debe reincorporarse.
2. **Fundamentos GPS:** la fuente explica el cálculo de posición por diferencias de tiempo entre señales satelitales y la sincronización de tiempo. El módulo web explica GNSS y posicionamiento híbrido, pero no se localizó una explicación equivalente de la medición temporal/sincronización. Cotejo pendiente de contexto técnico y nivel didáctico.
3. **Componentes del sistema:** la fuente distingue módulo receptor, antena GNSS, antena GSM/LTE y plataforma. El módulo web describe estos componentes de forma distribuida dentro de su explicación de arquitectura; revisar si la descripción y la función de cada elemento quedan completas y sin confundir antena GNSS con módem celular.
4. **Competencias previas:** la fuente enumera siete competencias (electricidad, sistemas del vehículo, herramientas, diagramas, seguridad, comunicación/documentación y diagnóstico). El módulo web contiene una explicación general de electrónica y sistemas del vehículo, pero no se localizó una lista equivalente completa. Verificar si las competencias se trasladaron a módulos de herramientas/recepción o si falta un resumen en presaberes.
5. **Glosario:** la fuente contiene definiciones operativas para instalación, desinstalación, reinstalación, traspaso, revisión por falla, revisión preventiva, bloqueo, apertura, botón de pánico, ubicación y pruebas. La web incluye términos adicionales (p. ej. homologación) y redacciones distintas. Se detectan numeraciones repetidas/saltos en el bloque web (14, 16, 17, 17, 18) y términos que deben armonizarse con la fuente. No corregir numeración ni definiciones hasta completar cotejo de todos los términos y determinar el glosario maestro.
6. **Terminología:** alternancia entre «GPS», «rastreador», «tracker», «relay/relé», «switch/interruptor» y expresiones de inglés/español. Registrar para normalización transversal, sin reemplazos masivos antes de validar nombres de modelos y etiquetas de fabricantes.
7. **Configuración SMS:** la web presenta comandos de ejemplo AT para APN, servidor y frecuencia que no aparecen como bloque equivalente en el índice inicial de Parte I. Validar contra fuente PDF completa y manuales de fabricante antes de conservarlos como instrucción genérica; deben identificarse como ejemplos dependientes del modelo/firmware si se confirman.
8. **Señales críticas:** la web contiene la indicación «No usar para reporte de ignición» asociada a PWM y recomienda Add-a-Fuse. La fuente de presaberes no contiene ese mismo resumen. Validar exactitud y contexto en capítulos técnicos y documentación del fabricante antes de editar o ampliar.

### Estado de aceptación del módulo 1
- Texto y estructura: cotejo parcial; no aprobado todavía.
- Tablas y elementos visuales: revisión específica pendiente.
- Enlaces, anchors y lectura responsive: pendiente de beta.
- Cambios de contenido: ninguno aplicado en esta pasada.
- Próximo paso: cotejar módulo 2 contra el apartado II de Parte I y las figuras/tablas asociadas, conservando una lista individual de hallazgos y evidencia.


## MAN-SRC-002 — Cotejo granular y hallazgos técnicos preliminares en módulos 2–10 — 2026-11-30
**Estado:** revisión estructural y lectura de fragmentos; no equivale a auditoría completa de estos módulos. No se modificaron los HTML.

### Módulo 2 — Sistemas GPS y modelos
- La fuente Parte I incluye clasificación de equipos, unidades descontinuadas, modelos vigentes, guía de conexión rápida, pines comunes y modelos GV58LAU/GV75W. El módulo web contiene secciones de unidades descontinuadas, modelos GV300, GV58LAU y GV75W.
- La fuente DOCX presenta una tabla de 16 pines con funciones y colores; el texto web describe varios pines, pero no desarrolla textualmente las funciones de los pines 4, 5, 7, 12, 15 y 16. Puede existir información en figuras/infografías; se debe inspeccionar cada figura antes de clasificarlo como omisión.
- El apartado de unidades descontinuadas en web contiene repetición textual («retirados del catálogo para nuevas instalaciones en instalaciones nuevas») y carece, en el fragmento visible, del protocolo de reemplazo que aparece en la fuente. Confirmar cuerpo completo y corregir redacción después del cotejo.
- La advertencia web que recomienda retirar el conector del GV75W y hacer conexiones directas no debe aceptarse como regla general sin validar modelo, revisión del equipo y documentación del fabricante.
- El bloque del botón de pánico amplía la fuente; revisar consistencia entre «no polarizado», tipo de señal y conexión descrita, así como la ubicación/ocultamiento y su accesibilidad autorizada.
- El módulo incorpora un resumen CAN/LIN que requiere cotejo con la fuente técnica y revisión de seguridad eléctrica; no se ha aprobado su precisión en esta pasada.

### Módulo 3 — Preparación, recepción e inspección
- La estructura web incluye preparación de materiales, formulario de orden, recepción, aproximación al cliente, inspección interior/exterior y comunicación de resultados, en correspondencia general con Partes I–III.
- La fuente contiene apartados específicos de inspección interior/exterior, comunicación, identificación de voltaje, batería y tipos de cable. Se requiere revisar uno por uno texto, numeración, formularios, fotografías y tablas antes de declarar cobertura.
- La advertencia de transmisión manual (neutro y freno de estacionamiento) está presente en el texto web inspeccionado; debe conservarse y validarse en su contexto.
- La lectura de esta pasada fue parcial; no se declara auditado el módulo 3.

### Módulo 4 — Arnés, conexiones, empalmes y encintado
- La fuente Parte III/IV contiene ensamble del arnés, conexiones principales, extensiones, tendido, selección de cables/terminales, relés, empalmes, encintado y terminales remachables. El módulo web cubre parte de estos temas; falta cotejo completo de cada subapartado e imagen.
- **Discrepancia técnica de alta prioridad confirmada:** el texto de `modulos/modulo4.html` indica «Pin 12 (Naranja): Conexión al botón de pánico». La tabla de pines de la fuente DOCX identifica el botón de pánico en el pin 13 (naranja), mientras que el pin 12 aparece como entrada 1 (naranja con negro, sin uso en esa tabla). El módulo 2 también describe el botón de pánico en el pin 13. La referencia del módulo 4 debe bloquearse para corrección hasta verificar contra la ficha oficial del modelo GV300 y la figura correspondiente.
- Revisar también consistencia entre la nomenclatura «relay/relé/relee», nombres de empalmes y los pasos de preparación/aislamiento. No se aplicó cambio.

### Módulo 5 — Herramientas y seguridad
- El texto web incluye desarmadores, probador de línea, cutter, pelacables, remachadora, materiales y medidas de seguridad. La fuente Parte I/II contiene apartados de herramientas con estructura repetida de función, uso correcto y precaución.
- Pendiente cotejar todas las herramientas y precauciones una por una; revisar si faltan herramientas/medios de protección y si cada uso descrito coincide con la fuente y las especificaciones del fabricante.
- La inspección previa detectó una figura de puntas de desarmador ubicada dentro del encabezado «Probador de línea»; la reubicación y el alt descriptivo ya constan en el historial MAN-UX-005, pero falta aceptación visual y cotejo de fuente.

### Módulos 6, 8, 9 y 10 — Brecha potencial de cobertura
- Tamaños observados de HTML: módulo 6 ≈ 3.3 KB; módulo 8 ≈ 2.1 KB; módulo 9 ≈ 2.3 KB; módulo 10 ≈ 2.4 KB, incluyendo navegación y estructura común.
- Módulo 6 presenta únicamente una explicación breve de desmontaje y prevención de daños.
- Módulo 8 presenta una tabla muy reducida de fallas («Sin GPS» y «No reporta»).
- Módulo 9 presenta una advertencia de alto voltaje y un caso de interferencia por parabrisas térmico.
- Módulo 10 presenta particularidades resumidas de fabricantes VAG, Toyota/Lexus y BMW/Mini.
- La Parte VII contiene material amplio sobre requisitos/normas de instalación, pruebas posteriores, documentación, monitoreo, ocultamiento, protección del arnés, reinstalación de paneles, aceptación, desinstalación, restauración, reactivación y diagnóstico. Es una brecha potencial de alta prioridad: debe trazarse capítulo por capítulo contra los diez módulos antes de afirmar qué contenido falta o dónde corresponde.

### Módulo 7 — Relés y señales
- La página contiene explicaciones del relé de cinco pines, señales de alimentación, apertura e ignición. La lectura textual detecta una **contradicción interna**: primero se describe el pin 85 como tierra y el 86 como activación positiva; más adelante se indica una configuración con pin 85 a positivo y pin 86 a la salida negativa del GPS.
- Esta contradicción requiere revisión contra los diagramas originales, la hoja técnica del relé y el modelo de GPS antes de cualquier corrección. No se debe elegir una de las dos versiones por inferencia.
- Por tratarse de circuitos de seguridad/funcionamiento vehicular, la revisión debe validar compatibilidad, autorización, salvaguardas, estado seguro, reversibilidad y pruebas; no se aprobarán instrucciones que puedan provocar una intervención insegura.

### Próxima secuencia obligatoria
1. Terminar módulo 2: cada párrafo, tabla, pinout e imagen.
2. Terminar módulo 3: cada sección, formulario, figura y numeración.
3. Terminar módulos 4 y 5, resolviendo discrepancias con fuente técnica verificable.
4. Continuar módulos 6–10 con matriz de capítulo/subcapítulo.
5. Repetir la revisión transversal de imágenes y tablas y documentar el estado completo de cobertura.

## MAN-UX-012 — Auditoría visual y funcional integral en dispositivos móviles — 2026-11-30
**Estado:** registrada; auditoría estática inicial en curso. La prueba visual con navegador/dispositivo real sigue pendiente.

### Alcance obligatorio
- Portada: título en dos líneas, marca, imagen, botón «Contenido» e icono de tres líneas.
- Botones de navegación en los diez módulos: área táctil, legibilidad, foco, estados, consistencia y ausencia de desbordamiento.
- Panel lateral: apertura/cierre con botón, cierre por selección, toque fuera y Escape; desplazamiento interno; capas y fondo; dimensiones en pantallas estrechas.
- Índice: carga de los diez módulos, agrupación de temas, enlaces internos/externos, estado activo, hash, carga directa y botón atrás/adelante.
- Acordeones: apertura desde el índice, teclado, estado ARIA y coexistencia con el panel lateral.
- Lectura: tablas, imágenes, formularios, listas, bloques de advertencia y pie de página; comprobar zoom, scroll horizontal y ausencia de elementos cortados.
- Pruebas en anchos de referencia 320, 360, 390, 430, 768, 850, 1024 y 1440 px; orientación vertical/horizontal y zoom del navegador.
- Revisar consola, errores de red, recursos faltantes y rendimiento de la generación del índice.

### Hallazgo estático confirmado
- assets/js/navigation.js: closeMenu() reemplazaba el contenido completo del botón de portada por «Tabla de contenido». Esto eliminaba el SVG de tres líneas y el texto «Contenido» tras cerrar el panel con Escape, clic exterior o selección de enlace. La apertura también alternaba el contenido completo del botón.
- Se aplicó una corrección controlada para conservar el SVG y la etiqueta visible «Contenido» en portada y actualizar el nombre accesible mediante aria-label. En páginas de módulos se conserva el texto de estado «☰ Contenido» / «✕ Cerrar contenido».
- La corrección requiere prueba de navegador en portada y módulos antes de considerarse aceptada.

### Riesgos y puntos que requieren prueba real
- La carga de los otros nueve HTML se ejecuta en paralelo y los errores se silencian; un fallo de red puede producir un índice incompleto sin aviso visible.
- El panel móvil usa position: fixed, overflow: auto y una capa ::after; se debe probar que el scroll queda dentro del panel, que el fondo no recibe interacción y que el panel no queda tapado por el botón sticky.
- El listener de cierre por clic exterior debe probarse con enlaces, controles, scroll y taps dentro del panel para descartar cierres involuntarios.
- Debe probarse que el foco de teclado no quede detrás del panel y que Escape restaure el estado accesible; la implementación actual no gestiona explícitamente el foco ni el bloqueo de scroll del documento.
- Debe comprobarse el rendimiento de diez peticiones simultáneas en conexiones móviles lentas y el comportamiento cuando una o más páginas no responden.

### Criterios de aceptación
- Botón de portada siempre muestra solo «Contenido» junto al icono de tres líneas, antes, durante y después de abrir/cerrar.
- Panel abre/cierra de forma consistente por todos los medios previstos y no se cierra al interactuar dentro.
- Los diez módulos y todos los temas aparecen; no hay enlaces rotos, hashes sin destino ni acordeones que queden cerrados al navegar.
- Panel desplazable, contenido principal legible, sin solapamientos ni scroll horizontal involuntario.
- Estados ARIA, teclado y foco coherentes.
- Capturas y resultados de cada ancho de prueba documentados; errores corregidos y regresión verificada.

### Plan de ejecución
1. Inspección de HTML/CSS/JS de portada y diez módulos.
2. Corregir defectos funcionales reproducibles con respaldo y cambio mínimo.
3. Ejecutar pruebas visuales y funcionales en navegador en anchos indicados.
4. Revisar consola/red y rendimiento; repetir pruebas tras cada corrección.
5. Documentar capturas, resultados PASS/FAIL y defectos abiertos; no cerrar MAN-UX-012 hasta completar evidencia real.
### Continuación MAN-SRC-002 — módulo 2: inspección de figuras y cotejo de modelos — 2026-11-30
**Alcance de esta pasada:** texto del apartado II de Parte I (líneas extraídas 141–175 y tablas 1–5) frente a todo el texto disponible de modulos/modulo2.html; inspección visual directa de las figuras 5, 6, 8 y 11. El resto de figuras conserva el estado de inspección previa registrado en MAN-UX-005.

#### Correspondencias confirmadas
- La figura 5 del sitio muestra físicamente el conector GV300 con pines 1–8 y 9–16; la figura 6 reproduce el esquema de funciones EARP/EARN/PWR/IN2/IN1/OUT1/AD1/IN3/AD2 y MICP/AGND/IGN/RXD/TXD/GND/AD3/OUT3/OUT2. Estas figuras sí contienen información de los 16 pines que no aparece desarrollada por completo en la lista textual web.
- La tabla fuente 2 y la figura del conector coinciden en que el pin 12 corresponde a IN1/entrada 1 (naranja con negro) y el pin 13 a IN2/entrada 2 (naranja); la tabla fuente 3 identifica el pin 13 naranja como entrada negativa del botón de pánico. El módulo 2 también asigna el botón de pánico al pin 13. Se confirma que la referencia al pin 12 localizada en módulo 4 es inconsistente con esta tabla y figura; aún debe validarse la revisión exacta del hardware antes de editar.
- La figura 8 del GV58LAU muestra seis conductores: naranja IN1/OUT3, amarillo OUT2, verde OUT1, blanco IGN, negro GND y rojo VIN. La tabla fuente 4 asocia esos colores a pánico, apertura, bloqueo, ignición, negativo y positivo, respectivamente. El módulo 2 coincide en el código de colores, aunque debe aclarar que el significado operativo de entradas/salidas depende de la configuración y del modelo/firmware.
- La figura 11 del GV75W muestra más conductores/funciones que los cuatro enumerados en el texto web: VIN rojo, GND negro, IN1 amarillo, IGN blanco, OUT verde, LATCH_OUT azul, TXD morado, RXD gris y conductores USB. La fuente DOCX solo enumera en su tabla 5 rojo, negro y blanco, por lo que no ofrece respaldo textual completo para el resto. El azul de la figura aparece como LATCH_OUT, no debe renombrarse automáticamente como bloqueo de motor sin ficha del fabricante y confirmación de la configuración.

#### Brechas y errores editoriales confirmados
1. El bloque web «Unidades Descontinuadas» contiene una repetición literal («para nuevas instalaciones en instalaciones nuevas») y no reproduce el protocolo de reporte a central de monitoreo y a un superior que sí aparece en Parte I.
2. La fuente incluye cuatro capacidades concretas (rutas/geocercas, alertas de velocidad/hábitos, voz/periféricos y sensores). El módulo web solo presenta una introducción general y no desarrolla este listado de capacidades.
3. La fuente contiene la subsección «2.2. Guía de Conexión Rápida», con cotejo de arnés e infografía antes de energizar, explicación de pines 1–16, advertencia de que no todas las funciones se usan y necesidad de aislar cables no utilizados/configurar algunas funciones. El sitio tiene texto general de conector y listas parciales, pero no presenta el bloque completo equivalente en el cuerpo textual. Las figuras cubren parte del pinout; no sustituyen las precauciones y el flujo de comprobación.
4. El texto fuente termina la sección GV58LAU con «modelo GV50Lau», error tipográfico/inconsistencia de modelo en el propio DOCX. La web no reproduce ese rótulo erróneo, pero debe uniformarse el nombre GV58LAU en la fuente editorial si se edita.
5. La fuente explica la evolución del GV58LAU: versiones iniciales sin conector desmontable y versiones modernas con arnés directo. Ese detalle no aparece en el texto web inspeccionado.
6. La web afirma que el GV75W presenta una falla en el conector y recomienda eliminarlo para realizar conexiones directas. Esa recomendación no aparece en Parte I ni queda respaldada por las figuras consultadas. Se mantiene como afirmación técnica no verificada y de riesgo; no se debe presentar como procedimiento general sin boletín/ficha oficial que identifique versión, lote y método autorizado.
7. El texto web del GV58LAU recomienda conectar primero el negativo antes de cualquier otra conexión de potencia/señal. La fuente no establece esa secuencia. Debe verificarse contra el manual del equipo y el procedimiento eléctrico aplicable; no se valida como regla universal.
8. El apartado CAN/LIN del módulo 2 no se encuentra en el capítulo II de Parte I revisado. Debe documentarse como contenido añadido y verificar técnicamente las afirmaciones sobre BCM y señales antes de conservarlo como recomendación general.

#### Estado del módulo 2
- Texto de modelos: cotejo detallado realizado en esta pasada; se identificaron correspondencias y brechas arriba descritas.
- Pinout: figuras 5 y 6 inspeccionadas; no se clasifica como omisión de pines 4, 5, 7, 12, 15 y 16, porque el esquema visual los incluye. Falta validar cada asignación/color con documentación oficial de revisión exacta.
- GV58LAU/GV75W: figuras 8 y 11 inspeccionadas; discrepancias de alcance y nomenclatura registradas.
- Aprobación editorial/técnica: pendiente; no se cambió el HTML ni la fuente.
- Siguiente: terminar revisión de las restantes figuras del módulo 2 y sus captions/alt; continuar con la siguiente sección de fuente y luego módulo 3, sin saltar subsecciones.

### MAN-UX-012 — inspección estática adicional de navegación
- Se confirmó en el JS actualizado que la portada mantiene el nodo SVG y el span «Contenido»; el aria-label describe abrir/cerrar el panel y no se reemplaza el contenido del botón.
- En páginas de módulos el botón sigue alternando «☰ Contenido» y «✕ Cerrar contenido».
- El CSS define breakpoint móvil hasta 850 px para los módulos y hasta 700 px para algunos estilos de portada; el panel se mantiene fixed y scrollable. No se puede declarar resultado visual sin navegador/capturas.
- Sigue pendiente comprobar con interacción real el cierre por toque exterior, Escape, selección de tema, foco, scroll interno, cambio de orientación, y el comportamiento cuando falla alguna de las diez peticiones fetch.
### MAN-SRC-002 — módulo 3: recepción, inspección y preinstalación — cotejo parcial — 2026-11-30
**Fuentes cotejadas:** estructura de capítulos de Parte I, sección V (recepción, páginas de contenido 23–32) y sección VI (preinstalación, páginas 32–35), frente a modulos/modulo3.html. Se inspeccionó el cuerpo HTML completo disponible; las imágenes 7, 8 y 10 se revisaron visualmente. Las imágenes 21 y 22 siguen sin poder leerse desde el conector (contenido binario vacío). Esta pasada no equivale a aceptación completa del módulo.

#### Correspondencias localizadas
- Preparación de materiales: el módulo web enumera GPS, orden de trabajo, herramientas, consumibles, relé y pulsador. La fuente contempla preparación logística/materiales en el índice; falta cotejo con el capítulo/parte que desarrolla los materiales.
- Orden de trabajo: el módulo contiene explicación, formulario ilustrado, datos del dispositivo y precaución para completar la orden. Corresponde al apartado IV 1.1 y a la recepción.
- Recepción y trato al cliente: se incluyen disponibilidad del vehículo, autorización para moverlo, saludo/presentación, explicación del proceso, acompañamiento y solicitud de llave.
- Inspección: se encuentran identidad del vehículo, transmisión, freno de estacionamiento, encendido, testigos, funciones eléctricas, inspección física interior/exterior, registro de anomalías y comunicación/firma del cliente.
- Preinstalación: aparecen identificación del sistema 12/24 V, baterías en serie/paralelo y selección de relé según voltaje.
- Imagen C1: muestra posiciones LOCK, accesorios, ignición y START; coincide temáticamente con la explicación de encendido. Imagen 8 muestra baterías en serie y paralelo. Imagen 10 muestra dos relés identificados como 24 VDC; la ilustración no aporta un ejemplo visual equivalente de 12 V.

#### Diferencias de estructura y cobertura
1. La fuente incluye explícitamente «Asegurar el área de trabajo» como paso 3 de recepción. No se localizó un procedimiento equivalente en el cuerpo de módulo 3; debe confirmarse si se trasladó a otro módulo o si falta.
2. La fuente ordena aproximación al cliente, confirmación de identidad, asegurar área, inspección interior, encendido y testigos. El módulo web reordena los apartados: presenta disponibilidad, luego aproximación, y agrupa identidad/encendido dentro de «Procedimiento estándar de Inspección». La secuencia no se conserva de forma explícita y la numeración visible salta del punto 4 al 6.
3. El contenido de confirmación de identidad aparece como subapartado dentro de un bloque extenso, no como sección autónoma. La comprobación de puerta, transmisión y freno sí se encuentra en el texto.
4. La sección de inspección interior se concentra en plásticos, parabrisas, tapizados/alfombras, asientos y herramientas/llanta de repuesto. La inspección exterior cubre carrocería, faros, retrovisores, insignias y llantas. Debe cotejarse cada punto contra el desarrollo completo de la fuente y el formulario.
5. La fuente contiene «Aspectos y funcionalidades» y «Verificación de testigos» como apartados separados. En web aparecen ambos, pero el texto «Verificación de funciones eléctricas» no enumera todos los componentes a revisar: el listado parece depender de la imagen 14/15 y del formulario. Revisar las imágenes y asegurar que cada control se pueda identificar y registrar.
6. El texto «Información del dispositivo GPS» aparece como párrafo aislado, sin explicación ni campos visibles asociados en HTML. Verificar si el formulario ilustrado contiene la información necesaria o si falta desarrollar el apartado.
7. El bloque de preinstalación de módulo 3 no muestra el apartado de tipos de cables de arneses que figura en el índice de Parte I; puede corresponder al módulo 4, por lo que no se clasifica todavía como omisión global.

#### Hallazgos de marcado, redacción y accesibilidad
- Hay etiquetas de bloque dentro de párrafos (por ejemplo, h3/div.flow-container dentro de p) y encabezados h4 que contienen texto de párrafo completo y varios subtemas. Aunque el navegador puede reparar el árbol automáticamente, la estructura semántica y la lectura con tecnologías de asistencia pueden resultar inconsistentes; separar encabezados, párrafos y listas en una corrección editorial.
- El encabezado «Formulario de Orden de Trabajo» contiene a continuación «Datos de la orden de instalación» dentro del mismo h4; varios pasos de recepción también están agrupados en un único encabezado h4. Debe normalizarse la jerarquía sin perder contenido.
- Se observan errores y estilo inconsistente en el texto: «faLTEn», «ordenes», «relay», uso irregular de mayúsculas, listas escritas como guiones dentro de párrafos y puntuación ausente. Corregir después de cerrar cotejo de cobertura.
- Las imágenes 21 y 22 de inspección exterior carecen de alt y el conector devuelve contenido binario vacío para ambas; no se inventan descripciones. Se mantienen pendientes de inspección visual.
- La imagen 10 presenta relés de 24 VDC; debe quedar claro en texto que es un ejemplo de 24 V y que la selección debe corresponder al voltaje real del vehículo y a la especificación del relé, sin inferir que todos los vehículos usan ese tipo.

#### Estado del módulo 3
- Cobertura de recepción/preinstalación: correspondencia general alta; revisión granular todavía parcial.
- Falta confirmar el procedimiento de seguridad del área de trabajo y completar el cotejo de controles/funciones del vehículo.
- Figuras 21 y 22 pendientes de lectura visual; el resto de imágenes debe compararse con las fuentes y formularios originales antes de aprobación.
- Marcado HTML y redacción requieren normalización, pero no se aplicaron cambios en esta pasada.
- Próximo: recuperar visualmente las dos imágenes exteriores, completar cotejo de formularios y apartados de fuente, y continuar con módulo 4.
### MAN-UX-012 — verificación estructural de los diez módulos — 2026-11-30
- Inspección estática de modulos/modulo1.html a modulo10.html: 10/10 contienen exactamente un botón manual-nav-toggle, un panel manual-sidebar y un contenedor manual-toc.
- Los diez módulos cargan main.js y navigation.js; no se encontraron IDs duplicados en el marcado HTML estático de ninguno de los diez archivos.
- Inventario de acordeones: M1=3, M2=4, M3=1, M4=4, M5=4, M6=3, M7=5, M8=1, M9=2, M10=3. El recuento es estructural, no una prueba de que cada enlace generado navegue correctamente.
- main.js asigna aria-expanded y aria-controls a los acordeones y responde al evento click; los botones nativos permiten activación por teclado. La función openSection abre el panel y actualiza el acordeón asociado.
- No se ha probado todavía la navegación generada en vivo, los diez fetch simultáneos, el hash, la interacción táctil, el scroll del panel, el foco, el comportamiento de historial ni la presentación visual en viewport real.
- Conclusión: consistencia estructural estática 10/10; aceptación funcional/visual pendiente.
### MAN-UX-012 — hallazgo de capas del panel de portada
- Se detectó una segunda incidencia funcional en el panel de la portada: el botón .portal-toc-toggle tiene z-index 50 mientras que la capa de fondo .portal-layout.nav-open:after tiene z-index 55. Al abrir el panel, la capa puede quedar por encima del propio botón e interceptar el toque; el panel se cierra al tocar el fondo, pero no mediante el mismo botón.
- Corrección estática aplicada en assets/css/style.css: en estado abierto, .portal-layout.nav-open .portal-toc-toggle eleva su z-index a 65, por encima del fondo (55) y del panel lateral (60), para permitir el cierre directo desde el control.
- Requiere prueba táctil real para confirmar que el botón permanece visible, alcanzable y no tapa contenido del panel en 320–430 px ni en escritorio.
### MAN-SRC-002 — módulo 4: arnés, empalmes, terminales y entrega — revisión estática detallada — 2026-11-30
**Alcance:** lectura completa de modulos/modulo4.html (cuatro acordeones, texto, advertencias, enlaces internos y 16 referencias de imagen), cotejo del pinout GV300 con las tablas y figuras de Parte I ya revisadas. Las imágenes sin alt no pudieron inspeccionarse visualmente en esta pasada porque el conector devolvió contenido binario vacío; no se asignan descripciones inventadas.

#### Corrección realizada con respaldo
- Se corrigió «Pin 12 (Naranja): Conexión al botón de pánico» a «Pin 13 (Naranja)». La tabla fuente 3 y el esquema GV300 revisado identifican el pin 13 naranja como entrada negativa del botón de pánico; pin 12 naranja/negro corresponde a entrada 1 sin uso. Módulo 2 también ubica el pánico en pin 13.
- Antes de editar se creó respaldo íntegro: documentos/gestion/respaldo_MAN-SRC2-20261130/modulo4_antes_correccion_pinout.html. La corrección se limitó a la referencia del pin; no se alteró el resto del protocolo.

#### Hallazgos de contenido y estructura
1. Los encabezados visibles son 10, 12, 13 y 20. No aparecen 11 ni 14–19 en este módulo. Debe compararse con el índice maestro y el reparto entre módulos para determinar si son secciones trasladadas o numeración incorrecta; no renumerar por inferencia.
2. La sección 10 contiene una secuencia básica de planificación, agrupación, terminales y protección. No desarrolla varios detalles que la fuente de arnés incluye (cálculo de recorrido completo, extensiones, calibre por función, tendido, fijación, separación de calor/humedad/bordes móviles y ubicación discreta); revisar si están en otros apartados antes de clasificar como omisión.
3. El texto denomina «GV300W y GV310LAU» a la serie, pero el pinout citado parece derivarse del conector GV300. Se requiere verificar si la asignación es idéntica para ambas variantes y sus revisiones; evitar generalizar el mismo pinout sin ficha de cada modelo.
4. El bloque de pánico se corrigió a pin 13. El pin 14 azul se vincula al pin 86 del relé de bloqueo y pin 3 blanco a ignición; esas funciones requieren validación por modelo/revisión, esquema de arnés y tipo de salida (no asumir que un pin tiene la misma función en toda variante).
5. Se presenta «Empalme Wester Short» y más adelante se prescribe «Western Union» como estándar. Son denominaciones que no deben tratarse como equivalentes sin aclarar técnica, geometría y uso. La expresión «Wester short» parece error de escritura; normalizar tras confirmar la técnica realmente mostrada en las imágenes.
6. El texto recomienda torsionar conductores, usar empalmes tipo T y cinta aislante, pero no define límites de aplicación, tipo de cable, protección mecánica ni cuándo corresponde usar terminal sellado/termocontráctil según ambiente. Requiere revisión técnica para no presentar una sola técnica como universal.
7. En el apartado de terminales se llama «remachado» a la operación de crimpado y se recomienda usar un probador de línea para expandir una terminal tipo unión. Este último procedimiento no está justificado por la función normal de un probador de línea y puede dañar la herramienta o el terminal; debe retirarse o sustituirse por herramienta adecuada después de validación técnica.
8. La recomendación de crimpar el cable de mayor calibre para que presione al menor calibre no es una regla universal de crimpado. La combinación de calibres y terminal debe estar aprobada por el fabricante del terminal y la herramienta; no validar la recomendación sin especificación.
9. Para conexiones al chasis, el texto indica metal con metal y terminales de anillo/horquilla, pero debe añadirse un criterio de protección contra corrosión y sujeción mecánica compatible con el fabricante, sin comprometer el contacto eléctrico.
10. El texto sobre borne de batería propone recortar una terminal redonda para adaptarla al tornillo. Esta adaptación puede reducir área de contacto o resistencia mecánica; requiere validación y no debe mantenerse como método recomendado general.
11. La sección 20 «Estándares de Calidad y Protocolo de Entrega» solo contiene tres fotografías requeridas (toma de energía, corte de motor y tierra chasis). El encabezado promete un protocolo de entrega más amplio, pero no se observa lista de comprobación, prueba final, documentación, firma o aceptación en ese panel.
12. La advertencia contra soldadura presenta afirmaciones absolutas sobre fragilización y vibración y prescribe Western Union/terminales remachables como norma. Debe verificarse contra estándar de reparación automotriz y fabricante; no se debe formular como prohibición universal sin referencia técnica.

#### Imágenes y accesibilidad
- El módulo contiene 16 etiquetas img; cinco imágenes de contenido no tienen atributo alt: m2_empalmes_3.png, m2_empalmes_6.png, m2_uso_de_terminales_remachables_2.png, m2_uso_de_terminales_remachables_4.png y m2_uso_de_terminales_remachables_7.png. No se inventaron descripciones porque no se pudo recuperar su contenido visual.
- La imagen de advertencia usa alt vacío, correcto si es decorativa y el texto de advertencia adyacente comunica toda la información.
- Se identifican saltos grandes en numeración de secciones; deben contrastarse con el índice de la fuente y navegación del índice global.

#### Estado del módulo 4
- Corrección del pin de pánico aplicada y respaldada.
- Cotejo textual y estático realizado; validación técnica de las funciones GV300W/GV310LAU, técnicas de empalme/crimpado, adaptaciones de terminal y advertencia de soldadura pendiente.
- Alt de cinco imágenes y contenido visual de estas imágenes pendientes de recuperar.
- No se declara completo el módulo ni se considera aprobada la sección de calidad/entrega.
### MAN-SRC-002 — módulo 5: herramientas y seguridad — revisión detallada — 2026-11-30
**Alcance:** lectura del HTML completo de módulo 5: cuatro acordeones, advertencias, 27 imágenes, contenido de herramientas, EPP, prevención de accidentes, cortocircuitos, identificación de cables y desmontaje de plásticos.

#### Corrección de seguridad aplicada con respaldo
- El texto original combinaba una regla general de no desconectar batería con otra que recomendaba realizar la instalación sin desconectarla siempre que fuera posible. Ambas formulaciones podían interpretarse como autorización general para trabajar con circuitos energizados, sin distinguir el sistema intervenido.
- Se sustituyeron por una instrucción condicionada al procedimiento del fabricante: no desconectar de forma automática, pero tampoco trabajar energizado si el procedimiento requiere aislamiento. Se advierte expresamente no realizar pruebas energizadas en SRS/airbag ni en líneas sensibles con herramientas no autorizadas.
- Respaldo íntegro previo: documentos/gestion/respaldo_MAN-SRC2-20261130/modulo5_antes_revision_seguridad.html. La modificación se limitó a los dos párrafos de seguridad eléctrica.

#### Hallazgos de cobertura, secuencia y redacción
1. Los encabezados visibles son 6, 8, 9 y 8.1; el 8.1 aparece después del 9 y repite el número 8. Debe cotejarse con el índice maestro para restablecer secuencia y jerarquía sin renumerar por inferencia.
2. En herramientas se describen desarmadores, probador de línea, cutter, pelacables y remachadora, pero «Otras Herramientas» queda como encabezado sin desarrollo textual. El contenido visual incluye ratchet, llaves y palancas; verificar si la fuente lista más herramientas o materiales que no se describen.
3. El apartado de probador de línea enumera mediciones de corriente, identificación de tierra y detección de fallas. Debe precisarse que una lámpara de pruebas no es apropiada para todos los circuitos electrónicos; usar multímetro o herramienta indicada por fabricante en módulos electrónicos, sensores y líneas de comunicación. No aplicar cargas de prueba a circuitos SRS/airbag.
4. La instrucción sobre el uso de desarmadores como palanca en seguros plásticos puede provocar daños; diferenciar destornillador de herramienta de extracción de molduras y priorizar útiles plásticos adecuados.
5. La sección de seguridad personal menciona guantes y gabardina/overol, pero no especifica cuándo se requiere protección ocular, calzado, iluminación, control de herramientas ni manejo de bordes cortantes. Comparar con el protocolo de seguridad corporativo y fuente.
6. La prevención de cortocircuitos mezcla protección de herramientas, uso de probador, técnicas de destornillador, identificación de cables y desmontaje de molduras. Conviene dividirlo en subtítulos y listas semánticas para facilitar consulta, sin eliminar detalles.
7. La imagen m2_prevencion_de_corto_circuito_4.png muestra testigos del tablero, pero está insertada entre ejemplos de técnica de destornillador/protección de superficies. La relación con el párrafo inmediato no es clara; confirmar ubicación o pie de imagen con la fuente original antes de moverla.
8. La sección de coaxial/fibra óptica incluye conectores BNC/F y SC/LC/ST como ejemplos generales, pero no advierte que en vehículos los conectores y métodos de identificación pueden ser específicos. No identificar cables solo por color, grosor o tacto; confirmar con documentación del vehículo.
9. El texto de fibra óptica indica que suele ser de colores vivos y que puede sentirse delicada/flexible. No usar manipulación táctil como método de identificación; inspeccionar marcas y documentación sin doblar, desconectar ni probar con herramientas eléctricas.
10. En el desmontaje de plásticos se sugiere aplicar lubricante en aerosol a clips rígidos. No se especifica compatibilidad con plásticos, acabados ni componentes eléctricos; retirar esa recomendación o acotarla a producto autorizado y procedimiento validado.
11. El texto dice que conectores de luces/controles deben desconectarse con vehículo apagado, pero no detalla precauciones para SRS, tiempos de espera, procedimientos de fabricante ni reconexión. Mantener advertencia explícita de no manipular conectores de airbag sin procedimiento autorizado.
12. El panel de prevención termina con instrucción de reportar daños al superior, pero no presenta un flujo de registro, evidencia fotográfica o detención del trabajo. Comparar con protocolo de recepción/orden de trabajo.

#### Imágenes y accesibilidad
- Se encontraron 27 imágenes; todas las etiquetas img del módulo incluyen atributo alt (incluidas imágenes decorativas con alt vacío).
- La imagen de testigos del tablero está fuera de contexto inmediato, según inspección visual y ubicación del HTML; requiere verificación contra el material fuente.
- La estructura de las imágenes está repartida entre bloques textuales y contenedores independientes; comprobar en móvil que el orden visual coincide con la secuencia explicativa y que no se separa una imagen del párrafo que describe.

#### Estado del módulo 5
- Corrección de los dos textos de batería aplicada y respaldada.
- Revisión estática de contenido, estructura y referencias de imagen realizada.
- Queda pendiente validar las advertencias de medición en circuitos electrónicos, coaxiales/fibra, SRS, lubricante en clips y herramientas de prueba con documentación del fabricante y seguridad de taller.
- No se declara completa la auditoría técnica del módulo.
### MAN-SRC-002 — módulo 6: desmontaje — revisión completa del HTML — 2026-11-30
- El módulo contiene una introducción breve y tres subsecciones: herramientas de desmontaje (6.1), procedimiento general (6.2) y prevención de daños estéticos (6.3). No contiene imágenes, tablas ni formularios.
- Correspondencias con el módulo 5: uso de palancas de nylon/fibra, ganchos de precisión y extractor de grapas; inspección de tornillos ocultos; revisar conectores antes de retirar paneles; proteger bordes con cinta de enmascarar.
- La indicación «Nunca utilice desarmadores metálicos para hacer palanca» es coherente con el objetivo de evitar daños, pero debe matizarse: no usar destornilladores como palanca sobre superficies plásticas; seleccionar herramienta de extracción y punto de apoyo específicos según manual de reparación.
- El procedimiento general no indica desconectar o desactivar sistemas SRS, comprobar zonas de airbags/cortinas, identificar conectores de alta tensión en híbridos ni respetar tiempos de espera del fabricante antes de manipular componentes. Debe incorporarse una advertencia de detenerse y consultar procedimiento específico antes de desmontar cerca de SRS, cableado naranja, pretensores o componentes de alta tensión.
- La instrucción «aplique fuerza firme y constante» es demasiado general: puede inducir a forzar paneles. Debe indicar detenerse si no cede, localizar clips/tornillos adicionales y aplicar fuerza en el punto y dirección de liberación definidos por fabricante.
- No existe una secuencia de registro/almacenamiento de tornillos, clips, conectores o fotografías de referencia, aunque parte de esa práctica aparece en módulo 5. Confirmar si debe consolidarse aquí o enlazarse explícitamente.
- El módulo es demasiado breve frente al alcance habitual de desmontaje y frente a los temas de Parte VII (protección, desmontaje/reinstalación y restauración). Es una brecha de cobertura probable, pero debe cerrarse el mapa fuente capítulo por capítulo antes de declarar omisión definitiva.
- Estado: cotejo estructural completo del HTML; cotejo textual con todos los subapartados fuente y validación del procedimiento del fabricante pendientes. No se modificó el HTML.

### MAN-SRC-002 — módulo 7: señales y relés — revisión de seguridad y coherencia — 2026-11-30
- El HTML contiene tres bloques principales: configuración de relé/corte de ignición (sección 11), identificación avanzada de conductores/señales (sección 16) y procedimientos de identificación (7.1–7.3). La secuencia visible 11, 16, 7.1, 7.2, 7.3 no corresponde a un orden editorial claro y debe cotejarse con el índice maestro.
- **Contradicción interna confirmada:** el primer bloque define 85 como negativo y 86 como positivo; el siguiente bloque describe 85 como positivo y 86 como salida negativa del GPS. La configuración básica posterior vuelve a usar 85 como positivo y 86 como negativo. No se debe elegir una variante por inferencia: hay que especificar tipo de salida del GPS, polaridad, supresión de bobina, diagrama y relé exacto.
- El texto indica conectar 30 a la línea de ignición y 87a al circuito que continúa al sistema, pero también dice que 85 se puentea con 30. Esa conexión depende del esquema y del circuito; el diagrama y la descripción deben ser consistentes y validados con el fabricante del vehículo y del relé.
- En el caso Mitsubishi L200 2025 se afirma que la corriente que llega al llavín es negativa y se invierten 30/87a; el contenido no incluye mediciones, diagrama verificable, variante de vehículo, mercado ni ficha. No generalizar a todas las L200 2025; identificar versión/mercado y validar con diagrama oficial.
- La recomendación de inmovilización compara corte de ignición, bomba y motor de arranque y califica uno como «más seguro en carretera». Es una afirmación de riesgo alto: no recomendar intervención que apague motor en movimiento ni cortar sistemas críticos sin autorización, evaluación de riesgo, diseño fail-safe y validación del fabricante/operador. Debe revisarse por responsable técnico.
- La prueba propuesta de cortar un cable sospechoso e intentar arrancar el vehículo es peligrosa y no es un método aceptable de identificación general. Sustituir por diagnóstico no invasivo con diagrama eléctrico y medición apropiada; nunca cortar cables para identificar una señal.
- El bloque de alimentación constante sugiere simular el cierre de puertas con destornillador en pestillo o retirar tornillo del interruptor. Es un procedimiento dependiente del mecanismo; puede provocar cierre accidental, daño o estado de alarma. Debe seguirse el método de servicio del fabricante, mantener acceso de emergencia y no forzar pestillos.
- La instrucción de medir cables de mayor calibre y excluir coaxial, pares trenzados, fibra, CAN y multiplexado es una advertencia útil, pero no basta para identificarlos. No se debe usar probador con carga en CAN, sensores, líneas de comunicación o circuitos electrónicos; consultar diagramas y especificación de impedancia/tensión.
- El procedimiento de apertura de seguros con vehículo encendido/apagado propone unir o conmutar señales mediante relé. Requiere validación del tipo de entrada (positivo/negativo/resistiva/digital), BCM y estrategia OEM; no aplicar como regla universal.
- En vehículos push-start se recomiendan corte de bomba o relé principal en compartimento del motor, sin documentar modelo ni validación. No debe sugerirse un punto de corte universal; requiere diseño aprobado y validación del sistema.
- En motocicletas se describe aplicar pulso negativo constante al sistema de apagado y tomar negativo de batería; falta identificar circuito exacto, polaridad, protección y compatibilidad del modelo. No aplicar sin diagrama del fabricante.
- Estado: hallazgos estáticos confirmados; no se modifica por ser contenido de seguridad crítica. Se requiere revisión por documentación OEM, ficha del relé/GPS y aprobación de responsable técnico antes de cualquier reescritura.

### MAN-UX-012 — observación de módulos 6–10
- La estructura HTML de módulos 6–10 mantiene el patrón compartido de navegación (verificación estática 10/10 ya registrada). En módulo 6 se detecta un acordeón dentro de section.text-block y panel sin id propio; main.js lo puede inicializar por relación adyacente, pero la navegación por hash solo puede apuntar a IDs existentes. Probar la generación de TOC y la apertura de este acordeón en móvil.
- Módulos 8, 9 y 10 son muy breves y contienen una o más tablas/advertencias/casos sin desarrollo suficiente aparente; no se concluye omisión hasta cruzar con Partes VI–VII.
- La prueba visual real en navegador y la comprobación táctil de panel/índice siguen pendientes; la inspección estática no sustituye capturas ni pruebas.
### MAN-SRC-002 — módulo 8: configuración y diagnóstico — revisión del HTML — 2026-11-30
- El módulo contiene una sola sección (19. Diagnóstico Técnico y Resolución de Fallas) y una tabla de dos filas: «Sin GPS» → verificar orientación de antena/cielo; «No reporta» → verificar LED celular y saldo SIM.
- La tabla no incluye una secuencia de diagnóstico ni distingue falta de posicionamiento GNSS, falta de comunicación celular, falta de alimentación, configuración de APN/servidor, SIM no registrada, cobertura, antena/cable, estado del equipo o intervalo de reporte.
- «Sin GPS» no se resuelve necesariamente con orientar la antena al cielo: depende de ubicación/instalación, antena integrada/externa, vista de cielo, alimentación, estado GNSS y modelo. «No reporta» tampoco se reduce a LED y saldo; debe diferenciar registro de red, señal, SIM, APN, servidor, datos y plataforma.
- No hay referencias a seguridad de diagnóstico, mediciones, herramientas, registro de evidencias ni confirmación posterior de reparación. No hay imágenes ni formularios.
- La brevedad frente al alcance del título «Diagnóstico y resolución de fallas» y al material de diagnóstico/postinstalación de Parte VII representa una brecha de cobertura muy probable; se debe completar el mapa fuente y reconstruir el contenido sin inventar procedimientos.
- Estado: HTML revisado completo; no se modificó por falta de trazabilidad de procedimientos y modelos.

### MAN-SRC-002 — módulo 9: casos especiales — revisión del HTML — 2026-11-30
- El módulo contiene dos secciones: «18. Casos Especiales: Híbridos y Start-Stop» con una sola advertencia de alto voltaje y «21. Experiencia de Campo y Casos Reales» con un único caso de interferencia por parabrisas térmico.
- La advertencia «Nunca toque cables NARANJA» es una simplificación. El color naranja se usa para identificar cableado de alto voltaje en muchos híbridos/EV, pero la identificación y el procedimiento seguro deben basarse en documentación del fabricante, desconexión/aislamiento y verificación de ausencia de tensión por personal capacitado. No manipular conectores, cables o componentes HV.
- La sección no explica zonas HV, componentes típicos, señalización, EPP, distancias, procedimiento de emergencia, límites de trabajo ni qué hacer al detectar daño. No debe enseñar al instalador GPS a intervenir en el sistema HV.
- El caso de parabrisas térmico se menciona en una sola frase; faltan método de reconocimiento, impacto posible en antena GNSS, alternativas de ubicación, validación de recepción y restricciones del fabricante del GPS/vehículo.
- No se incluyen casos Start-Stop desarrollados, imágenes, diagramas ni referencias a procedimientos OEM. La cobertura frente al título y al índice fuente parece incompleta; pendiente cotejo con Parte VII y anexos.
- Estado: HTML revisado completo; no se modificó contenido de seguridad HV.

### MAN-SRC-002 — módulo 10: fabricantes — revisión del HTML — 2026-11-30
- El módulo tiene tres apartados: Grupo VAG, Toyota/Lexus y BMW/Mini; cada uno contiene un único párrafo general, sin modelos/años/mercado, referencias de fabricante, diagramas, condiciones de prueba ni procedimiento de instalación.
- VAG: la afirmación sobre conexión directa a batería y sensor de corriente/estado de reposo es general. Debe distinguir punto de conexión autorizado, sensor IBS/BMS, corriente parasitaria y temporización de sleep por modelo. No debe concluirse que toda conexión directa impide el reposo.
- Toyota/Lexus: la advertencia de no usar la batería auxiliar de 12 V de un híbrido para arrancar otro vehículo requiere precisión; distinguir entre alimentar/arrancar el propio híbrido mediante punto auxiliar de emergencia y usarlo como fuente para arrancar otro automóvil. Añadir referencia al manual del modelo.
- BMW/Mini: la afirmación de que la mayoría de circuitos ACC permanecen activos 15–20 minutos no tiene fuente ni aplica necesariamente a todos los modelos. Debe especificarse modelo/año/estado de cierre y medir según procedimiento oficial.
- No hay información sobre procedimientos específicos de conexión, puntos de alimentación autorizados, CAN, redes de comunicación, modo sleep, gestión de energía, fusibles ni advertencias de garantía. La cobertura por fabricante es muy reducida y requiere fuentes OEM.
- Estado: HTML revisado completo; no se modificó por falta de referencias de modelo y fabricante.

### MAN-SRC-002 — mapa preliminar de cobertura de módulos 6–10
- M6 desmontaje: tres subsecciones breves, sin imágenes. Cobertura parcial probable frente a desmontaje, protección y reinstalación de Partes VI–VII.
- M7 señales/relés: contenido extenso pero con contradicciones y procedimientos de riesgo; necesita validación técnica prioritaria.
- M8 diagnóstico: solo dos fallas y dos acciones generales; brecha de cobertura alta frente al diagnóstico de postinstalación y monitoreo.
- M9 casos especiales: advertencia HV y una mención de parabrisas térmico; desarrollo insuficiente para híbridos/Start-Stop y casos reales.
- M10 fabricantes: tres notas genéricas sin modelos, fuentes OEM ni procedimientos verificables.
- Este mapa es preliminar: no declarar omisiones definitivas hasta cotejar capítulos, subcapítulos, anexos, imágenes y tablas de Partes II–VII contra cada módulo.

### MAN-UX-012 — revisión estática adicional de módulos 8–10
- Los módulos 8, 9 y 10 contienen respectivamente 1, 2 y 3 acordeones. No se encontraron imágenes de contenido en 8 y 10; módulo 9 contiene solo icono decorativo de advertencia.
- Los encabezados y tablas de módulos 8–10 deben probarse en anchos estrechos; la tabla de diagnóstico de módulo 8 tiene dos columnas y puede requerir desplazamiento/estilo responsive. No se ejecutó navegador ni prueba visual real.
- La auditoría visual móvil sigue abierta; no se declaran validados panel lateral, acordeones ni tablas.
### MAN-SRC-002 — trazabilidad directa contra Parte VII: mapa de cobertura de cierre — 2026-11-30
**Fuente revisada:** extracción completa de `Manual Borrador_parte VII.docx.txt` (secciones VII, VIII, IX y X) y comparación con módulos web 4–10. Este mapa permite clasificar con mayor certeza las brechas antes consideradas potenciales.

#### Sección VII — Instalación
- 7. Requisitos y normas para la Instalación de GPS y Accesorios: incluye seguridad del vehículo, identificación de circuitos, alimentación, tierra, empalmes, protección/ruta de cableado, ubicación GPS, antena, accesorios, relés/bloqueo, vehículos no convencionales, pruebas finales y condición final. El contenido web está disperso entre módulos 3–7 y no existe una sección única de aceptación; debe mapearse cada requisito a su ubicación web.
- 8. Pruebas posteriores a la instalación: 8.1 pruebas manuales; 8.2 conexión y puesta en marcha; 8.3 documentación y orden de trabajo (Tracklink, ControlCar, datos de instalación y periféricos); 8.4 pruebas con monitoreo; 8.5 ocultamiento y aseguramiento; 8.6 protección de unidad/arnés; 8.7 reinstalación de paneles; 8.8 verificación post instalación; 8.9 requisitos de instalación en norma. El módulo web no presenta este bloque completo: el módulo 4 solo conserva tres fotografías bajo «Estándares de Calidad y Protocolo de Entrega» y módulos 6–10 no desarrollan esta lista. Brecha confirmada de cobertura.

#### Sección VIII — Desinstalación
- Fuente incluye 1.1/1.2 localización del equipo; 1.3 identificación de conexiones y accesorios; 1.4 recomendaciones de desinstalación; 1.5 restauración de circuitos; 1.6 consulta con técnico/monitoreo; 1.7 pruebas posteriores; 1.8 registro en orden de trabajo; 1.9 documentación fotográfica; 1.10 notificación a monitoreo; 1.11 cierre.
- No se encontró módulo web dedicado a desinstalación ni un procedimiento equivalente en los módulos 1–10 revisados. **Brecha confirmada** frente a la estructura fuente; se requiere decidir ubicación y recuperar todos los subapartados sin omitir restauración eléctrica ni cierre administrativo.

#### Sección IX — Reactivación
- Fuente distingue procedimiento de reactivación, unidad descontinuada, unidad vigente y consideraciones finales. No se localizó módulo web dedicado ni equivalencia textual completa. **Brecha confirmada**; debe crearse contenido o mapearse si existe en otro recurso del sitio.

#### Sección X — Revisiones por falla
- La fuente contiene fallas de dispositivo (no ubica: unidad descontinuada/dañada/sin alimentación; ubica con saltos/retrasos: programación, cobertura/comunicaciones o falla física), fallas de instalación, problemas reportados por cliente, vehículo que no enciende, movimiento sin encendido, botón de pánico, descarga de batería, consumo GPS/parasitario, pruebas comparativas, alimentación a ignición, sistema de carga/alternador y otras causas.
- Módulo 8 solo tiene dos filas («Sin GPS» y «No reporta») y no reproduce el diagnóstico escalonado, causas, mediciones, criterios de cierre ni tablas de referencia de la fuente. **Brecha confirmada y de alta prioridad**.
- La fuente contiene varias tablas y 23 imágenes para este bloque; no aparecen integradas en módulo 8. Debe recuperarse cada tabla, ejemplo de cálculo, procedimiento de medición y figura, verificando fórmulas/unidades y referencias antes de publicar.

#### Módulos 6–10: clasificación actualizada
- M6 Desmontaje: representa parcialmente sección VII.1, pero omite parte de los subapartados 1.1–1.6 (identificación de clips/tornillos, almacenamiento, conectores y secuencia detallada) y la relación con 8.7 de reinstalación. Brecha parcial confirmada.
- M7 Señales y relés: representa parte de VII.2.6–2.9 y temas de VI.6, pero no integra todos los requisitos de seguridad, comprobaciones finales ni la documentación de la fuente. Las contradicciones de pinout y procedimientos de corte requieren resolución con la fuente y OEM.
- M8 Diagnóstico: brecha confirmada respecto a X y 8.1–8.4.
- M9 Casos especiales: cubre parcialmente vehículos híbridos/Start-Stop (VII.7.11) y un ejemplo de parabrisas térmico; no incluye requisitos completos de vehículos no convencionales ni procedimientos de seguridad.
- M10 Fabricantes: contenido complementario no equivalente a las secciones fuente. Requiere fuentes OEM; no sustituye los requisitos de vehículos no convencionales.
- M4/M5 también deben absorber trazabilidad de VII.2 (arnés, empalmes, terminales) y VI.4.4 higiene/limpieza; el bloque de entrega de M4 no sustituye VIII/IX/X.

#### Acciones necesarias derivadas
1. Crear matriz maestra requisito por requisito de VII.7, VII.8.1–8.9, VIII.1.1–1.11, IX y X, indicando sección web destino, evidencia fuente, estado (completo/parcial/ausente) y responsable de validación.
2. Registrar nuevas tareas de desarrollo para desinstalación, reactivación y diagnóstico completo, conservando el orden y todos los subapartados de fuente.
3. Recuperar y cotejar las 23 imágenes/tablas del bloque X; no redibujar ni reescribir valores sin cotejo.
4. No declarar concluida la auditoría documental hasta terminar la matriz y cotejar Partes II–VI y figuras.
### MAN-SRC-003 — ampliación de matriz a Partes I–VI
- Se extrajeron los índices y apartados de las Partes I–VI y se incorporaron a la matriz los fundamentos GPS, modelos, formularios, recepción, preinstalación, desmontaje, arnés, relés, señales, terminales, periféricos y estrategias de corte.
- La fuente presenta numeración inconsistente (p. ej. 2.3 repetido y numeración reiniciada en las secciones posteriores). La matriz conserva identificadores descriptivos para evitar renumeración inferida.
- La matriz queda como mapa de trazabilidad inicial, no como aprobación. Falta cotejo granular de cada párrafo, figura, tabla y formulario.

### MAN-UX-012 — auditoría móvil y mejoras funcionales del panel — 2026-11-30
- **Inspección estática de CSS:** en <=850 px el layout cambia a bloque; el botón queda sticky; el panel usa posición fija, ancho limitado a 88vw/340px y overlay. La capa del botón abierto se sitúa sobre overlay/panel. En 320 px el panel cabe por cálculo CSS, pero no se considera validación visual real.
- **Hallazgos de funcionamiento/accesibilidad:** el menú no bloqueaba el desplazamiento del documento de fondo; no gestionaba foco inicial ni retorno de foco; Escape cerraba sin devolver el foco; no declaraba aria-hidden en el panel; los fallos de fetch de módulos se omitían silenciosamente y podían dejar un índice parcial sin aviso.
- **Correcciones aplicadas:** se añadió bloqueo de scroll del fondo mientras el panel está abierto; aria-hidden sincronizado con apertura/cierre; foco inicial en el primer enlace; ciclo de foco con Tab/Shift+Tab; Escape cierra y devuelve foco al botón; aviso visible/semántico cuando no se pueden cargar uno o más módulos. Se mantiene el botón de portada y la etiqueta «Contenido» sin reemplazar su icono.
- **Respaldos previos:** documentos/gestion/respaldo_MAN-UX-012-20261130/navigation_antes_mejoras_panel_movil.js y documentos/gestion/respaldo_MAN-UX-012-20261130/style_antes_mejoras_panel_movil.css.
- **Límite de verificación:** cambios revisados estáticamente; no hay ejecución de navegador, emulación táctil ni capturas en este entorno. Pendiente validar Chrome Android/iOS y escritorio, especialmente scroll táctil, zoom, orientación, foco y carga con red lenta.
### MAN-SRC-002 — módulo 3: recepción e inspección — ampliación de revisión
- Lectura del HTML completo y cotejo temático de orden de trabajo, formulario Tracklink, disponibilidad, acercamiento al cliente, identificación, encendido, voltaje, baterías, funciones, inspección interior/exterior y cierre.
- Hallazgos confirmados: no aparece un paso explícito «Asegurar el área de trabajo»; numeración salta de 4 a 6; «Información del dispositivo GPS» queda aislada sin campos o formulario visible; bloques de título h4 contienen párrafos largos y subtemas; existe un párrafo que contiene encabezado y contenedor de flujo (HTML no válido); faltan atributos alt en las imágenes 21 y 22; el bloque de inspección exterior queda sin texto alternativo para sus imágenes.
- La sección de verificación de voltaje sugiere inferir tensión por brillo del probador de línea; no es método cuantitativo fiable y debe reemplazarse por medición con instrumento adecuado y procedimiento de fabricante. La afirmación de que el tacómetro da lectura precisa no aplica a todos los vehículos; indicar únicamente si el vehículo tiene voltímetro de sistema.
- La explicación de baterías en paralelo es ambigua; debe expresarse según tensión nominal de cada batería y configuración comprobada, no inferir por cantidad de baterías.
- La recepción exige comprobar freno de estacionamiento y neutro, pero el texto no diferencia vehículos con freno electrónico, transmisión automática, híbridos/EV ni procedimientos de encendido OEM.
- No se cambió módulo 3 en esta pasada: se requiere cotejar los formularios e imágenes originales y confirmar texto fuente para completar el paso de aseguramiento de área sin inventar procedimientos.

- **Ajuste de revisión del parche móvil:** se retiró `touch-action:none` de body porque podía bloquear el desplazamiento táctil del propio panel en navegadores móviles. Se conserva `overflow:hidden` para bloquear el fondo; el desplazamiento interno del sidebar debe validarse en navegador real.

- **Corrección aplicada en módulo 3:** se separó el texto introductorio, el encabezado h3, el contenedor de flujo y el párrafo explicativo; antes existían elementos de bloque (h3/div) dentro de un p, HTML inválido que el navegador reinterpreta automáticamente. Respaldo: documentos/gestion/respaldo_MAN-SRC2-20261130/modulo3_antes_correccion_semantica.html. No se modificó el contenido técnico.

- **Ajuste responsive de accesibilidad:** se corrigió el estado aria-hidden para que el sidebar permanezca accesible cuando está visible en escritorio y se oculte solo cuando está cerrado en móvil; al cambiar a escritorio se limpia el estado de menú móvil y se restaura el sidebar visible. Respaldo: documentos/gestion/respaldo_MAN-UX-012-20261130/navigation_antes_aria_desktop.js.

### MAN-SRC-004 — módulo 5: corrección editorial puntual y hallazgos pendientes
- Se corrigieron cinco expresiones con errores ortográficos o gramaticales inequívocos: «al los cables», «guardas pláticas», «mucha importación», «heridas en la manos», errores de capitalización OCR en «consulte/suelten», una instrucción redundante sobre el estado de las herramientas y la frase «que lector».
- Se conservó el vocabulario técnico «guardas plásticas (tubings)» y no se modificaron recomendaciones eléctricas ni de seguridad.
- Respaldo exacto previo: `documentos/gestion/respaldo_MAN-SRC2-20261130/modulo5_antes_correccion_editorial.html`.
- Hallazgos aún abiertos: numeración visible 6, 8, 9 y 8.1 (no normalizar sin cotejo con la fuente); encabezado «Otras Herramientas» seguido de imágenes sin descripción individual; «Otros materiales utilizados» aparece sin desarrollo; bloques de texto extensos mezclan subtítulos y párrafos sin jerarquía semántica uniforme; revisar el bloque de riesgos de desconexión y la imagen de testigos señalada en auditoría anterior.
- No se añadió contenido técnico nuevo. La validación realizada es textual/estática; no se ejecutó navegador ni se cotejó con la fuente maestra.

### MAN-SRC-005 — módulo 4: arnés y conexiones — revisión estructural complementaria
- Se inspeccionaron los cuatro encabezados desplegables: 10. Ensamble del Arnés Eléctrico; 12. Técnicas de Empalme y Encintado; 13. Uso de Terminales Remachables; 20. Estándares de Calidad y Protocolo de Entrega. La secuencia visible presenta saltos 10→12→13→20; no se renumera sin confirmar la estructura de la fuente.
- El módulo contiene 16 imágenes; cinco carecen de atributo alt: `m2_empalmes_3.png`, `m2_empalmes_6.png`, `m2_uso_de_terminales_remachables_2.png`, `m2_uso_de_terminales_remachables_4.png` y `m2_uso_de_terminales_remachables_7.png`.
- Las cinco imágenes están asociadas respectivamente a la demostración del empalme Wester Short, encintado del arnés, remachado de terminales y conexiones a chasis/batería. Esta relación contextual no basta para redactar descripciones visuales precisas; deben inspeccionarse los archivos gráficos antes de añadir alt.
- No se modificó módulo 4. Se mantiene pendiente la inspección de imágenes, cotejo con fuente y verificación de secuencia. Las referencias a calibre, conexiones a batería/chasis y empalmes deben permanecer sin cambios hasta cotejo técnico.

### MAN-SRC-006 — módulos 5 y 6: continuidad editorial y alcance de desmontaje
#### Módulo 5
- La revisión de continuidad detecta bloques de texto sin jerarquía semántica: «Técnicas en la utilización de herramientas», «Identificación de Cables», «Cable de Fibra Óptica» y «Cables Eléctricos Comunes» aparecen como texto corrido en lugar de encabezados diferenciados.
- Se detecta una frase interrumpida por una imagen entre dos contenedores: el primer bloque termina en «un cable que no era nuestra» y el siguiente comienza «intención cortar…». Debe reconstruirse el párrafo y decidir la posición de la figura sin perder su relación con la explicación.
- Hay contenedores .text-block vacíos y encabezados «Otras Herramientas» / «Otros materiales utilizados» sin desarrollo textual inmediato. No se eliminaron ni completaron hasta verificar si las imágenes siguientes corresponden a esos apartados y cotejar la fuente.
- Se detecta una afirmación general que propone identificar cables por apariencia y tacto. Debe matizarse con el procedimiento de identificación y documentación del vehículo; no basta el color, textura o tipo de conector para autorizar una prueba o intervención. Se deja pendiente validación técnica.
- No se aplicaron cambios adicionales: una edición semántica automática no superó las comprobaciones de coincidencia exacta y se descartó antes de escribir archivos.
#### Módulo 6
- El archivo contiene solo tres apartados desplegables: herramientas de desmontaje (6.1), procedimiento general (6.2) y prevención de daños estéticos (6.3), con listas breves y sin figuras.
- El procedimiento cubre inspección visual, aplicación de fuerza y desconexión de periféricos, pero no desarrolla criterios de parada ante resistencia, registro/organización de sujetadores, protección de conectores, secuencia por modelo ni comprobación final de ajuste/ruidos. Se registra como brecha potencial, pendiente cotejo con la fuente original.
- El texto «Nunca utilice desarmadores metálicos» es una regla absoluta; validar si la fuente establece excepciones y reforzar el uso de herramienta apropiada según el tipo de fijación. No se cambia sin cotejo.
- La frase «daños estéticos irreparables» resulta categórica y «grillos» es coloquial; proponer redacción más clara en la próxima revisión editorial.
- Módulo 6 no contiene imágenes ni atributos alt que auditar.

### MAN-SRC-007 — módulo 7: relés e identificación de señales
- Inventario estático: cinco encabezados desplegables, siete imágenes; una imagen carece de alt: `m2_configuracion_del_relee_4.png`, ubicada tras el ejemplo de configuración modificada para Mitsubishi L200 2025.
- La numeración visible mezcla 11, 16 y 7.1–7.3. No renumerar hasta cotejar con el índice y la fuente original.
- Se mantienen contradicciones ya registradas en la conexión de bobina de relé (85/86): una explicación asigna 85 a negativo y 86 a positivo; otra indica 85 a positivo y 86 a salida negativa del GPS. El mismo documento presenta una configuración básica con puente 30–85, pero posteriormente describe el caso L200 sin ese puente y con alimentación independiente. Requiere diagrama exacto, referencia del relé y validación por modelo; no corregir por intuición.
- Riesgo de seguridad: el texto propone una «prueba de corte» cortando un cable sospechoso para comprobar si el motor no arranca o se apaga. No debe mantenerse como procedimiento general sin autorización del fabricante, análisis del circuito y condiciones controladas; puede provocar averías, pérdida de control o afectar módulos electrónicos.
- Riesgo de procedimiento: se indica simular el cierre de una puerta introduciendo un destornillador en el pestillo. Debe revisarse contra la guía del fabricante del vehículo; puede dañar el mecanismo o generar un cierre accidental.
- La frase «Corte de Motor de Arranque: el más seguro en carretera» es ambigua y potencialmente peligrosa. No se debe sugerir ninguna estrategia de inmovilización que pueda detener el motor durante la marcha. Requiere revisión técnica y reformulación conforme a política de seguridad de la empresa y fabricante.
- La identificación de positivo, ACC, IGN y START se describe con probador/multímetro, pero faltan condiciones de medición, protección del circuito y exclusiones explícitas para SRS, CAN/LIN y líneas de baja tensión. Se debe integrar un procedimiento seguro y dependiente del diagrama OEM; no usar el probador de línea indiscriminadamente.
- El bloque Push Start advierte sobre señales digitales/bajo voltaje, pero después sugiere intervenir bomba o relé principal. Esa recomendación no puede ser universal: depende de arquitectura, modelo, año y autorización técnica.
- No se modificó módulo 7. Los siete diagramas/fotos requieren cotejo con fuente y, en particular, verificar la variante L200 2025 antes de conservarla como procedimiento general.


### MAN-SRC-008 — módulos 8–10: diagnóstico, alto voltaje y particularidades por fabricante
- **Módulo 8 — Diagnóstico Técnico y Resolución de Fallas:** el contenido visible se limita a una tabla de dos filas («Sin GPS» y «No reporta»). La orientación de antena hacia el cielo y la comprobación de LED celular/saldo SIM son verificaciones iniciales, pero no permiten distinguir por sí solas fallas de alimentación, antena/cielo, cobertura, SIM, APN, registro en red, servidor o plataforma. No se incluyen condiciones previas, secuencia de aislamiento, criterios de resultado ni escalamiento. La brecha es de cobertura y diagnóstico; no se añadieron pasos sin respaldo de la fuente.
- **Módulo 9 — Casos especiales:** contiene una advertencia breve sobre conductores naranjas de alto voltaje y una mención a interferencia por parabrisas térmico. La advertencia es útil como señal de peligro, pero no define alcance, límites de intervención, identificación por documentación del vehículo, aislamiento/confirmación de ausencia de tensión ni qué hacer si el técnico encuentra un sistema HV. No debe interpretarse como autorización para manipular componentes de otros colores. El caso del parabrisas térmico no desarrolla comprobaciones de recepción GNSS ni evidencia de campo. Se requiere procedimiento de seguridad OEM y fuente técnica autorizada; no se improvisa.
- **Módulo 10 — Fabricantes:** tres notas genéricas para VAG, Toyota/Lexus y BMW/Mini. Las afirmaciones sobre modo sleep, conexión directa a batería, convertidor DC/DC, arranque auxiliar desde híbridos y tiempos de 15–20 minutos no citan modelo, año, sistema ni documento OEM. Se consideran indicaciones que requieren acotación y verificación por vehículo, no reglas universales. No se cambiaron.
- **Estructura y navegación:** M8 y M9 incluyen enlaces «Volver al Índice» a #intro_manual_borrador_i; ese destino no está definido en el HTML de esos módulos. Debe verificarse si el destino se resuelve en el shell global; en caso contrario, los enlaces son destinos locales rotos. M10 no presenta enlace de retorno equivalente. Confirmar comportamiento real del TOC y navegación entre módulos antes de corregir.
- **Inventario estático:** M8 contiene una tabla de 2 columnas/2 filas de datos y un acordeón; M9 contiene dos acordeones, una advertencia y una mención de caso; M10 contiene tres acordeones y una introducción. No hay imágenes técnicas en estos tres módulos; el icono de advertencia de M9 es decorativo (alt vacío).
- **Estado:** revisión estática completa de los tres HTML; no se modificó su contenido. Los hallazgos de seguridad y especificidad OEM quedan bloqueados hasta cotejo documental y validación técnica.
- **Pruebas:** lectura del HTML completo y revisión de enlaces/estructura; no se ejecutó navegador, prueba responsive ni validación OEM.


### MAN-SRC-009 — Módulo 8 frente al material ampliado de diagnóstico de batería
- **Archivo web:** `modulos/modulo8.html`; el panel 19 «Diagnóstico Técnico y Resolución de Fallas» contiene únicamente dos filas: «Sin GPS» → orientación de antena al cielo y «No reporta» → LED celular/saldo SIM. No hay pasos de diagnóstico de descarga de batería, consumo parasitario, batería interna del localizador ni sistema de carga.
- **Material complementario localizado:** archivo de biblioteca `Texto pegado.txt` (28.2 KB, 380 líneas) contiene un apartado amplio «2.4 Descarga de la batería del vehículo», con distinción entre batería interna del GPS y batería del vehículo; estados energéticos; ejemplo de 0,58 mA; inspección de instalación; comparación de consumo con GPS conectado/desconectado; prueba temporal bajo ignición; comprobación de batería; consumo parasitario; alternador y otras causas. Este archivo es material de referencia complementario, pero su procedencia y relación exacta con los DOCX versionados del repositorio no están demostradas todavía; no se considera fuente normativa ni se transcribe automáticamente.
- **Discrepancias y riesgos del texto complementario:** (1) indica como criterio de descarte que una reducción de «±0,60 mA» permite descartar el GPS, pero no define de forma consistente la comparación, incertidumbre, condiciones ni un umbral válido; no usar ese valor como criterio de aceptación. (2) el ejemplo de 0,58 mA es ilustrativo y no demuestra consumo constante real del GV310LAU; mantener explícita esa limitación. (3) la conducta de carga de batería interna y umbral del 20 % se debe confirmar por modelo, firmware y configuración. (4) la prueba en serie con multímetro puede interrumpir alimentación y alterar módulos; debe tener advertencias y método OEM, preferir pinza DC apropiada cuando proceda. (5) la prueba temporal bajo ignición puede afectar rastreo, reporte, recuperación y otras funciones; requiere aprobación del responsable y evaluación de requisitos del servicio. (6) los rangos 20–50 mA, 12,6–12,8 V y 13,8–14,7 V son orientativos, no límites universales; los sistemas de carga inteligente y tipos de batería exigen especificación OEM.
- **Brecha de estructura:** la matriz ya identifica X.3.4 y X.3.4b como temas ausentes. El HTML no tiene secciones diferenciadas ni tabla para la descarga de batería. El título «Configuración y diagnóstico» no representa el alcance real del panel.
- **Acción:** cotejar `Texto pegado.txt` con Parte VII DOCX/PDF, establecer procedencia y versión, extraer páginas/figuras/tablas originales y separar diagnóstico del servicio GPS de diagnóstico externo del vehículo. Solo después definir la arquitectura del módulo 8 y aprobar los criterios de medición con un técnico competente.
- **Pruebas:** inspección estática del HTML y lectura completa del archivo complementario; sin pruebas de navegador, sin mediciones físicas y sin validación OEM. No se modificó el HTML.


### MAN-SRC-010 — verificación de disponibilidad de fuentes primarias
- Se confirmó mediante el árbol de GitHub que el repositorio de la rama de trabajo contiene `Manual Borrador.pdf` y los siete DOCX de Partes I–VII. La Parte VII tiene blob `a1804cb21d53d25f32bb5affb9dc0c79935a5c12`; el PDF tiene blob `2fb4f9e24421a53108803d5e1a4c140c560a8def`.
- La API de archivos de GitHub no proporciona texto legible de estos documentos binarios en esta sesión. La Biblioteca recupera `Texto pegado.txt`, pero no hay evidencia suficiente para atribuirlo a una versión concreta de Parte VII.
- **Resultado:** la existencia de los originales queda confirmada, no así su contenido interno ni la procedencia del texto auxiliar. No se asignan páginas ni se modifica M8. La revisión de fuente primaria queda bloqueada hasta obtener extracción textual/visual verificable.




### MAN-SRC-011 — cotejo verificable de Parte VII y discrepancia DOCX/PDF (2026-11-30)

**Evidencia de extracción y versión**
- Se recuperó el artefacto de GitHub Actions `fuentes-extraidas` del run `46527226555` (artifact `15430556642`), asociado a la rama `redesign/manual-ux-2026-11-30` y al commit de ejecución `a130849276afc7ec79a7733e923cf78e4ba4ff68`.
- Integridad del ZIP verificada localmente: SHA-256 `e859bcc48fc45cfbbc5549e73f953e3a7cef1b499806532390c9468009436325`. El árbol actual confirma que los blobs del PDF y de Parte VII siguen siendo, respectivamente, `2fb4f9e24421a53108803d5e1a4c140c560a8def` y `a1804cb21d53d25f32bb5affb9dc0c79935a5c12`; coinciden con los registrados para la rama.
- Se pudo leer el texto extraído de las siete partes DOCX y del PDF de 115 páginas. Parte VII contiene 926 líneas extraídas y 23 medios; se dispone de texto por página del PDF y de imágenes renderizadas de sus páginas. La extracción no sustituye la inspección visual de cada figura ni la comparación de formato/relaciones de medios del DOCX.

**Hallazgos detallados de Parte VII**
- Líneas 1–56: periféricos (micrófono, parlante, buzzer, sensor de temperatura y nivel de combustible). Hay una frase incompleta: «La conexión con el arnés del será descrita…» (línea 52). Las instrucciones sobre micrófono requieren revisión prioritaria de consentimiento informado de las personas afectadas, transparencia del servicio, base contractual/legal, aviso a ocupantes y política de retención/acceso a audio. El texto enfatiza ocultamiento, reserva de ubicación y evitar fotografías que revelen la instalación (líneas 5–16); la sola solicitud del titular no acredita consentimiento de conductor/ocupantes ni autorización suficiente. No convertir criterios de discreción en guía para vigilancia encubierta.
- Líneas 57–141: requisitos y normas de instalación; revisar correspondencia uno a uno con la lista web de seguridad, circuitos, alimentación, tierra, empalmes, protección, ubicación, antena, accesorios, relés, vehículos no convencionales, pruebas y condición final. La matriz debe registrar cada criterio y no resumirlo en un solo renglón.
- Líneas 142–366: pruebas posteriores a la instalación, con apartados 8.1–8.9. Incluyen pruebas manuales, puesta en marcha, orden de trabajo, monitoreo, aseguramiento, protección, reinstalación, verificación final y aceptación. Cobertura no equivalente en módulos 1–10; falta comprobar y documentar todos los puntos de cada checklist, no solo el título.
- Líneas 367–464: desinstalación, apartados 1.1–1.11. Incluye localización, identificación de conexiones, retiro, restauración de circuitos, consulta/escalamiento, pruebas, OT, fotografías, notificación y cierre. No existe procedimiento completo equivalente en el sitio actual.
- Líneas 465–481: reactivación; distingue unidad descontinuada y vigente, reemplazo/reprogramación, autoridad y pruebas finales. No existe procedimiento completo equivalente en el sitio actual.
- Líneas 482–661: diagnóstico de dispositivo, instalación, cliente, señal de movimiento, botón de pánico y periféricos. Se detecta numeración irregular/duplicada en el bloque de funcionalidades (dos apartados numerados 2.4 en el DOCX) y un punto de lista vacío al final del diagnóstico de funcionalidades (línea 586/587, según extracción). Debe cotejarse antes de renumerar.
- Líneas 662–805: descarga de batería: distingue batería interna y batería del vehículo, enumera capacidades nominales para GV310LAU/GV58LAU/GV75W, describe estados energéticos, cálculo ilustrativo de 0,58 mA, recopilación del reclamo, inspección eléctrica, comparación GPS conectado/desconectado y prueba temporal de alimentación bajo ignición. Riesgos: capacidades internas y comportamiento de carga requieren ficha técnica/modelo/firmware; el 0,58 mA es una medición puntual, no especificación; el texto contiene duplicación del procedimiento comparativo (líneas 747–785); la frase de ±0,60 mA se contradice dentro del mismo párrafo (primero niega que sea umbral universal y luego la llama «parámetro esperado», línea 784); la prueba temporal bajo ignición puede quitar funciones contratadas y solo admite autorización, evaluación y restauración documentadas (líneas 786–801).
- Líneas 806–901: batería, consumo parasitario, alternador y otras causas. Debe revisarse la instrucción de desconectar batería durante 24–48 horas para evaluar autodescarga (líneas 827–829): no es un método universal para vehículos modernos y puede afectar memorias, módulos, seguridad o procedimientos OEM. La medición de corriente en serie contiene advertencias útiles, pero necesita prerrequisitos y procedimiento de aislamiento específico; preferencia por pinza DC cuando su resolución sea suficiente. Rangos 20–50 mA y 13,8–14,7 V se declaran orientativos, pero se deben mantener siempre subordinados a especificación OEM. Los valores 12,6–12,8 V describen principalmente carga, no salud/capacidad de arranque (líneas 816–829).
- Líneas 903–924: tres tablas extraídas: consumo teórico acumulado a 0,58 mA (1–90 días), comparación ilustrativa 180 mA vs 35 mA (diferencia 145 mA), y rangos orientativos de tensión en reposo. La tabla 2 no prueba consumo directo del GPS; la conexión puede mantener módulos despiertos. Validar unidades, fórmulas, contexto de medición y legibilidad de tablas originales.
- Línea 926: registro de 23 imágenes DOCX. Se requiere inventario de relación imagen-párrafo/tabla, inspección visual y contraste con los 23 medios extraídos; no asignar alt ni reemplazar imágenes sin revisar cada una.

**Discrepancia entre fuentes maestras**
- El PDF extraído tiene 115 páginas. Sus páginas 104–108 incluyen desinstalación/reactivación y páginas 109–115 comienzan «Revisión por falla», con fallas de GPS, instalación, cliente, botón de pánico, periféricos y diagnóstico externo.
- El DOCX Parte VII contiene además el desarrollo ampliado de descarga de batería, consumo parasitario, sistema de carga/alternador y tres tablas (líneas 662–924). Esos apartados ampliados no se localizaron en el texto extraído del PDF de 115 páginas; el PDF presenta un contenido más corto en el tramo de diagnóstico. No se puede asumir que ambos archivos sean versiones idénticas ni que uno sustituya al otro. Debe establecerse cuál es la fuente editorial aprobada y conservar la diferencia como discrepancia hasta confirmación.

**Comparación con el sitio**
- `modulos/modulo8.html` solo contiene una tabla con dos filas («Sin GPS» y «No reporta»), por lo que no representa las secciones de diagnóstico X descritas arriba.
- `modulos/modulo8.html` y `modulos/modulo9.html` enlazan a `#intro_manual_borrador_i`, pero el destino no está presente en esos HTML ni en `index.html`. El manejador de `navigation.js` solo intercepta enlaces dentro del TOC; no corrige esos enlaces de retorno. El destino actual es local e inexistente. Hallazgo estático confirmado; prueba en navegador aún pendiente.
- `modulos/modulo10.html` no incluye enlace de retorno equivalente dentro del contenido. La navegación global al índice principal sí existe en el encabezado de los tres módulos.

**Estado**
- Auditoría de fuente Parte VII: lectura textual y contraste estructural ejecutados; inspección visual de las 23 imágenes, cotejo de cada requisito de las Partes I–VI y pruebas reales de navegación/responsive siguen pendientes.
- No se modificó ningún HTML ni archivo fuente durante esta fase de auditoría. Los hallazgos se convierten en tareas MAN-SRC-011 y sub-tareas trazables.



### MAN-SRC-011 — inspección visual inicial de los 23 medios de Parte VII
- **Método:** se extrajeron los 23 archivos de `Manual Borrador_parte VII.docx_media/` y se revisó una hoja de contacto completa; después se inspeccionaron individualmente los recursos de ubicación de micrófono, conexiones de parlante, pinout, GV58LAU, instalación en tablero, herramientas de sondeo, fusibles y tablas.
- **Inventario visual:** imágenes 1–2 muestran dos ubicaciones propuestas para micrófono en el revestimiento superior (esquina del parabrisas/visera y panel de luz de cabina). En la imagen 1 aparece además una etiqueta de advertencia de airbag. No se demuestra que esas ubicaciones sean seguras para todos los vehículos; se requiere comprobar rutas y zonas de despliegue de airbags frontales/de cortina y seguir la documentación OEM. La imagen 2 también se ubica en zona de techo donde pueden existir airbags de cortina.
- **Privacidad:** las imágenes 1–2, junto con el texto de ocultamiento/confidencialidad, refuerzan el hallazgo de privacidad ya registrado. No se debe orientar la capacitación a ocultar captación de audio a conductor/ocupantes; requerir consentimiento/aviso, base legal y límites de acceso/retención antes de autorizar el servicio.
- **Imágenes 4–8:** presentan parlante, conductores y ubicación en tablero; la imagen 5 declara blanco→pin 9, azul→pin 10, rojo→pin 11 y negro→pin 6. El texto extraído desarrolla rojo/negro y señales blanco/azul, pero debe cotejarse la correspondencia con el modelo exacto y revisión de arnés antes de publicar un pinout general. La imagen 7 propone dos posiciones de montaje en el tablero; comprobar que no interfieran con airbags, módulos, sensores, ventilación ni elementos de seguridad.
- **Imágenes 9–11:** muestran un sensor/cableado de periférico, un sensor de nivel con sonda y un módulo de sensor. La identificación exacta de cada periférico debe ligarse al párrafo y ficha de fabricante; no basta la apariencia para confirmar compatibilidad.
- **Imágenes 12–13:** muestran una punta metálica fina aplicada a un conector/terminal. Riesgo de deformar terminales, expandir contactos, perforar aislamiento o provocar cortocircuito. No se debe convertir la imagen en instrucción de introducir puntas genéricas en cavidades; validar método de back-probing y herramientas autorizadas por el fabricante.
- **Imagen 14:** etiqueta de dispositivo GV58LAU, con identificación de cables y orientación «THIS SIDE TOWARDS SKY». Deben validarse modelo/revisión, pinout, color de conductores y orientación con la ficha técnica vigente; la etiqueta no sustituye el diagrama de conexión.
- **Imagen 15:** unidad/objeto envuelto con cinta, sin escala, identificación ni explicación suficiente. No es posible determinar si representa aislamiento, protección, fijación o una práctica correcta. Requiere contexto o sustitución por evidencia clara; no presentarla como método aprobado.
- **Imagen 16:** fotografía de cableado/dispositivo instalado cerca de la zona superior/lateral del tablero y parabrisas. La imagen no permite comprobar la ruta interna completa ni distancia a airbags/cableado OEM; solicitar contexto y validación del modelo antes de usar como ejemplo de instalación conforme.
- **Imagen 17:** fotografía de un área de panel/puerta con componente expuesto; no hay explicación ni identificación inequívoca de la función. Requiere pie de figura y contexto.
- **Imágenes 18–19:** ilustraciones de técnico en zona del conductor y cableado de encendido expuesto. La imagen 19 no muestra instrumento de medición, protección ni diagrama del vehículo; no debe usarse como demostración autosuficiente de identificación de señales. Añadir contexto de seguridad, autorización, esquema OEM y límites de prueba.
- **Imagen 20:** secuencia gráfica para revisar fusibles, incluye selección de ignición, identificación de caja, conexión de probador/multímetro, prueba de fusibles y sustitución por igual capacidad. Falta definir herramienta y modo de medición compatibles, estado de circuito, puntos de prueba, prevención de cortocircuito y cuándo se debe aislar el circuito. La imagen no valida una secuencia universal para todos los vehículos.
- **Imagen 21:** comparación visual de fusible quemado y en buen estado. Debe confirmar que la característica visual resaltada es inequívoca para el tipo de fusible mostrado y que la revisión no sustituye medición adecuada.
- **Imagen 22:** tabla de amperaje/color y «elemento que protege» (5–50 A). La asociación entre amperaje y sistemas (por ejemplo, motor, ABS, bomba, ECU) es demasiado general y puede interpretarse como asignación universal. Los colores/tamaños dependen de estándares y el valor instalado debe respetar diagrama y especificación OEM; la tabla necesita advertencia explícita y verificación de cada ejemplo.
- **Imagen 23:** lámina comparativa de familias de fusibles (Micro2, Micro3, Low Profile Mini, Mini Blade/ATM, ATO/ATC, Maxi y PAL). La identificación visual es útil como orientación, pero revisar denominación, escala y compatibilidad con el portafusible; no inferir amperaje ni aplicación por tamaño/color únicamente.
- **Resultado de la inspección:** los 23 recursos se visualizaron en una hoja de contacto; se inspeccionaron individualmente los recursos de micrófono, parlante, pinout, periféricos, sondeo, etiqueta GV58LAU, montaje, ilustraciones de encendido y fusibles. Queda pendiente asociar cada imagen a su anclaje/párrafo exacto del DOCX y verificar legibilidad en la página original. No se añadió alt ni se sustituyó ningún recurso.
- **Estado:** hallazgos añadidos a MAN-SRC-011-B; ningún HTML ni fuente fue modificado.



### MAN-SRC-011-C — cotejo de pruebas, entrega, desinstalación, reactivación y diagnóstico (Parte VII)

**8.1–8.9 Pruebas posteriores a la instalación (DOCX líneas 142–366)**
- 8.1 (144–155): pruebas manuales de alimentación, ignición, bloqueo, apertura y pánico. Se prescribe un probador de línea con bombilla incandescente y una punta metálica. Riesgo: no se delimitan las señales/circuitos donde ese instrumento está permitido ni las exclusiones para módulos electrónicos, SRS, CAN/LIN o líneas de baja tensión. No publicar como método universal; exigir diagrama y método OEM, herramienta adecuada y prevención de cortocircuito.
- 8.2 (156–165): conexión y puesta en marcha, estados de LED verde/rojo/azul y condición de servicio Tracklink/ControlCar. Los estados/tiempos y la instrucción de no encender el vehículo hasta que el LED azul llegue a cierto estado deben verificarse por modelo, firmware y servicio; «tiempo prudente» no es criterio medible.
- 8.3 (166–203): OT, IMEI/SIM, funciones y fotos por servicio. Hay errores editoriales («En la Formulario», referencia cruzada posiblemente incorrecta a Unidad IV sección 1.2) y la frase «ubicación donde quedó instalado y oculto» necesita política de privacidad y control de acceso a fotografías. Las evidencias con IMEI/SIM, ubicación de GPS y micrófono son datos sensibles operativamente; usar solo canales corporativos autorizados, retención definida y permisos.
- 8.4 (204–227): pruebas con monitoreo, envío de fotos/mensajes por WhatsApp, Telegram o llamada. No se limita a canales corporativos aprobados ni define tratamiento de identificadores e imágenes. Error de redacción «ubicació» (línea 213) y ejemplo con puntuación/capitalización incorrecta (216). Debe quedar trazable quién confirma, qué pruebas se ejecutan y cómo se registra el resultado.
- 8.5 (228–246): ocultamiento/aseguramiento. Debe equilibrarse discreción con accesibilidad de mantenimiento; no autorizar ubicaciones en zonas de airbag, calor, humedad, movimiento o sin acceso futuro. Relacionar con imágenes 1–2 y 16.
- 8.6 (247–254): protección de unidad y arnés; cotejar cada condición y material recomendado con las fotos y especificaciones de equipo.
- 8.7 (255–270): reinstalación de paneles/componentes; verificar conectores, fijaciones, clips y ausencia de ruidos/holguras, incluyendo controles de sistemas afectados.
- 8.8 (271–304): checklist de verificación post instalación con pruebas manuales, dispositivo/componentes, paneles, limpieza. Hay solapamiento con 8.1 y 8.9; decidir si se trata de checklist de cierre o repetir pruebas, sin eliminar criterios.
- 8.9 (305–366): requisitos de instalación en norma y criterio de aceptación. Incluye seguridad/funcionamiento, instalación eléctrica, arnés, GPS/accesorios, integridad, pruebas, documentación, limpieza y aceptación. Debe convertirse en lista verificable con resultado/observación/responsable, no solo resumen narrativo.

**VIII Desinstalación (DOCX líneas 367–464; PDF páginas 104–107)**
- 1.1–1.11 cubren localización, uso de OT/fotos, identificación de conexiones, accesorios, retiro, restauración de circuitos, consulta, pruebas posteriores, registro, fotos, notificación y cierre. No se encontró flujo equivalente completo en módulos 1–10. La instrucción de seguir el cableado del botón de pánico para localizar equipo discreto exige que la empresa documente autorización de acceso y que el personal solo intervenga equipos del servicio autorizado; no debe normalizar búsqueda/manipulación no autorizada.
- La restauración de circuitos es un punto crítico: no cortar por color/ubicación; identificar antes y documentar; prueba de funcionamiento original y confirmación con monitoreo. Debe tener límites claros para escalar si no se identifica un circuito con certeza.

**IX Reactivación (DOCX líneas 465–481; PDF página 108)**
- Diferencia unidad descontinuada (reemplazo) y vigente (reprogramación por asistente/autorizado); incluye excepción de reemplazo de unidad vigente por unidad REC bajo autoridad. No existe flujo web completo. Definir matriz de autoridad, compatibilidad, trazabilidad IMEI/SIM, estado del servicio, pruebas y actualización documental. Corregir referencia cruzada que apunta a «Unidad IX, Revisión por Falla» si se confirma error editorial; no renumerar sin índice aprobado.

**X Revisiones por falla (DOCX líneas 482–901; PDF páginas 109–115)**
- 1.1 (unidad no ubica) desglosa unidad descontinuada, dañada y sin alimentación; 1.2 (saltos/retrasos) desglosa programación, cobertura/infraestructura y falla física. M8 solo contempla «Sin GPS» y «No reporta», sin estas causas ni criterios de descarte.
- 2 (fallas de instalación) y 3 (reclamos del cliente) incluyen no arranca, ruido de relay, funcionalidades, movimiento con motor apagado y botón de pánico. Se debe auditar cada causa/solución. La desconexión del GPS y prueba de arranque (líneas 599–621) requiere procedimiento autorizado y condiciones controladas, especialmente si el circuito de bloqueo está implicado.
- Se duplica el número 2.4: «El Relay Produce Ruido…» y «Problemas con funcionalidades adicionales» (líneas 562 y 578). Hay un punto vacío en la lista de diagnóstico de periféricos (línea 588/589). No corregir numeración hasta definir estructura maestra.
- En «vehículo aparece en movimiento» (635–644) se menciona el cable blanco y pin 85 del relay; debe cotejarse con la contradicción de pines 85/86 de M7 y con el diagrama aplicable, no universalizar.
- El bloque de batería (662–901) contiene mediciones, comparaciones, umbrales y prueba temporal ya registrados en MAN-SRC-011. Se añade que el criterio ±0,60 mA es internamente contradictorio (784); la desconexión 24–48 h (827–829) puede alterar configuración/módulos; los valores de carga y consumo se subordinan a OEM. La prueba temporal de ignición (786–801) puede alterar reportes/alertas contratados.
- Las tres tablas de líneas 903–924 requieren validación de fórmula/unidad y advertencias sobre carácter ilustrativo. En la tabla de 180 mA vs 35 mA, la diferencia observada puede reflejar módulos despiertos por la instalación y no el consumo directo del GPS.

**Cobertura web verificada**
- M8 contiene una sola tabla con dos filas y no desarrolla los apartados X.1–X.3.4b.
- M4 incluye un apartado de calidad/entrega, pero no sustituye el checklist detallado 8.1–8.9 ni la documentación específica por servicio.
- M6 no presenta procedimiento completo de reinstalación y verificación post-desmontaje.
- M7 tiene contenido parcial de relés/identificación, pero mantiene la contradicción de 85/86 y no sustituye diagnóstico/validación OEM.
- M9/M10 no incorporan procedimientos completos de desinstalación/reactivación ni diagnóstico.

**Resultado:** cotejo de texto de Parte VII ampliado a 1–901 y tablas 903–924; inspección de recursos visuales inicial completada. No se editó el sitio. Sigue pendiente validar referencias cruzadas, tablas/imágenes contra su posición exacta y resolver versión aprobada PDF/DOCX.



### MAN-SRC-011-D — periféricos y requisitos generales de instalación (Parte VII, líneas 1–141)

**Líneas 1–56 — periféricos**
- Micrófono (1–16): el texto incluye soldadura/aislamiento, dos ubicaciones en techo, ocultamiento y reglas de confidencialidad. La web menciona soporte de audio en modelos GPS (M2) y enumera micrófonos en planificación del arnés (M4), pero no incorpora un marco explícito de consentimiento de las personas captadas, aviso al conductor/ocupantes, alcance de captación, acceso, uso, retención y eliminación del audio. Riesgo de privacidad alto. Las ubicaciones deben validarse además contra airbags de cortina/frontales y cableado OEM; no se autoriza ocultamiento como objetivo por sí mismo.
- Parlante (17–37): describe función bidireccional, compatibilidad GV300W/GV310LAU, alimentación, tierra, señales blanco/pin 9 y azul/pin 10, recomendación de soldadura y montaje. M2 solo menciona compatibilidad de audio de forma general; M4 menciona periféricos pero no reproduce el procedimiento completo. La imagen 5 añade rojo/pin 11 y negro/pin 6: cotejar pinout completo y revisión de arnés con ficha oficial; el texto contiene una oración extensa con puntuación incorrecta (19) y exige revisar que el parlante no interfiera con componentes ni accesos.
- Buzzer (38–46): describe función y conexión negro a GND, rojo a salida programable pin 7/café. No se encontró desarrollo equivalente completo en M2/M4; validar carga eléctrica, tipo de salida y compatibilidad del buzzer antes de publicar.
- Sensor de temperatura (47–52): requiere módulo adicional y configuración; la frase de conexión está incompleta: «La conexión con el arnés del será descrita según la programación del dispositivo GPS» (52). La web no presenta procedimiento completo; requiere diagrama y ficha del módulo/sensor.
- Sensor de nivel de combustible (53–56): compatibilidad general GV300W/GV310LAU, variabilidad por sensor, remisión a documentación específica y calibración. La web no desarrolla esta integración de forma suficiente; no inventar conexiones ni calibración.

**Líneas 57–141 — requisitos y normas generales**
- Seguridad (59–64): prohíbe intervenir sistemas críticos, modificar frenos/dirección/airbags y exponer equipos a calor/agua/golpes. M5 y M9 incluyen advertencias parciales; falta un criterio claro de parada/escalamiento y de consulta OEM antes de desmontar zonas con airbags o componentes de seguridad.
- Identificación de circuitos (65–67): requiere confirmar línea y comportamiento con vehículo apagado/ignición/encendido. M5/M7 cubren fragmentos, pero M7 mantiene instrucciones de prueba y pinout pendientes de validación; no se debe generalizar por color.
- Alimentación y tierra (68–77): capacidad, estabilidad, no tomar de sensores críticos y contacto metal-metal. M4 cubre conexión principal, pero se debe cotejar protección/fusible, capacidad, caída de tensión y el punto de masa por vehículo.
- Empalmes (78–84) y tendido (85–92): M4 cubre empalmes y distribución; faltan comprobar todas las condiciones de tensión mecánica, holgura, aplastamiento, protección de aristas, calor, vibración y acceso a diagnóstico.
- Unidad GPS (93–99) y antena (100–106): M1/M2 presentan dispositivos/antenas; la ubicación debe mantener recepción, acceso y seguridad. «Oculto» no debe desplazar requisitos de OEM, airbags, acceso futuro ni privacidad.
- Accesorios (107–115): M2/M4 incluyen algunos periféricos, pero falta verificar compatibilidad por modelo, pines, polaridad, fijación, protección y pruebas para cada accesorio.
- Relés/bloqueo (116–123): M7 contiene configuraciones, pero conserva contradicción 85/86 y prácticas riesgosas ya registradas en MAN-SRC-007. La fuente dice no improvisar ni instalar cuando exista riesgo, y exige recuperación del funcionamiento normal; estos criterios deben prevalecer sobre diagramas no validados.
- Vehículos no convencionales (124–126): M9 tiene advertencia HV breve y M10 notas genéricas de fabricante; no existe flujo de evaluación adicional ni criterio formal de detención y consulta OEM.
- Pruebas finales (127–138) y condición final (139–141): M4 contiene «Estándares de Calidad y Protocolo de Entrega» con tres fotos (energía, corte, tierra), pero no refleja toda la lista de pruebas GNSS, funciones, accesorios, reinstalación, ruidos y condición original. Requiere ampliar checklist después de cerrar la auditoría.

**Calidad editorial de fuente**
- Línea 19: oración extensa con dos ideas separadas por coma; revisar puntuación.
- Línea 52: frase incompleta por omisión del nombre del arnés/módulo.
- Línea 141: oración demasiado extensa, con mayúscula tras coma y mezcla de criterio final con instrucción de corrección; separar y puntuar.
- Nomenclatura inconsistente en el documento: «relay/relé», GV310Lau/GV310LAU, Controlcar/ControlCar, GNSS/GPS; crear glosario y regla editorial sin alterar pinouts.

**Estado:** se completó el cotejo textual inicial de líneas 1–141 con M2, M4, M5, M7, M9 y M10. Faltan confirmar fichas de fabricante, posición exacta de imágenes y aprobación de privacidad. No se modificó contenido web.


### MAN-SRC-011-E — cotejo inicial de Parte I: presaberes y glosario

**Fuente revisada:** Manual Borrador_parte I.docx.txt, líneas 87–138; índice de la Parte I, líneas 19–86. Comparación inicial con modulos/modulo1.html (blob 51446f4188d0d9e626b831a55058bad96f0f7aa4).

- **Portada/control documental:** la Parte I fuente identifica propiedad Motorlink S.A.–Tracklink Honduras y ©2026 (líneas 11–13). El HTML de M1 incluye tabla de versiones con fechas de mayo de 2025 y footer ©2025; la portada indexada no muestra fecha/versión. Discrepancia documental confirmada; definir fecha y versión oficial, no armonizar por intuición.
- **Introducción:** el DOCX contiene dedicatoria, agradecimientos, propiedad, domicilios e introducción (líneas 4–18 y 87–90). M1 no reproduce dedicatoria/agradecimientos ni el cuerpo de introducción de fuente como tal; su panel mezcla control documental y presaberes. Definir si esos elementos deben publicarse en web o conservarse en control documental.
- **1.1 Sistema de rastreo GPS:** fuente presenta el rastreador como receptor GNSS y herramienta de telemetría/seguridad. M1 distingue navegador y rastreador, pero mezcla explicación de constelaciones, red celular y comandos remotos. Cotejar cada afirmación técnica y separar recepción GNSS de transmisión GSM/LTE.
- **1.2 Fundamentos:** fuente llama «triangulación» al cálculo de posición a partir de diferencias de tiempo de señales satelitales (línea 93). El término técnico requiere corrección/precisión: el receptor determina posición mediante pseudodistancias/trilateración, no triangulación geométrica simple. En M1 la palabra triangulación se utiliza para LBS celular (antenas), por lo que debe diferenciarse explícitamente el método satelital del posicionamiento por red móvil.
- **1.3 Componentes:** fuente identifica módulo receptor, antenas GNSS/GSM-LTE y plataforma. M1 contiene conceptos relacionados, pero no conserva la misma secuencia ni una definición sistemática de todos los componentes. Cotejar arquitectura y límites de cada antena.
- **1.4 Diferenciación de usos:** fuente compara navegación y rastreo/seguridad y menciona acciones remotas. M1 añade inmovilización/apagado «de forma segura»; no debe afirmarse seguridad universal de apagado remoto. Requiere política y límites para impedir cualquier instrucción que pueda detener motor durante la marcha.
- **2.1 Conocimientos/habilidades:** fuente enumera siete competencias (electricidad, sistemas del vehículo, herramientas, diagramas, seguridad, comunicación/documentación y diagnóstico; líneas 106–122). M1 resume el contenido en cuatro bloques diferentes y no deja trazabilidad uno a uno de las siete competencias. Crear matriz de siete requisitos y verificar cuáles están presentes en M1/M3/M5/M7.
- **3. Glosario:** fuente contiene 14 términos (líneas 123–138), entre ellos instalación nueva, desinstalación, reinstalación, traspaso, revisión por falla/preventiva, bloqueo, apertura, pánico, ubicación, pruebas manuales/plataforma, OT y datos de instalación. M1 presenta otro glosario: incorpora «Homologación», GSM/LTE, LBS y plataforma; omite o redefine términos; salta del 14 al 16 y duplica el 17. La numeración debe normalizarse tras decidir glosario maestro, sin eliminar conceptos fuente.
- **Terminología técnica:** «Pooling» en fuente (línea 134) parece error por «polling»; verificar significado interno antes de corregir. «Bloqueo de Motor (Corte)» define interrupción de componentes vitales para detener el vehículo remotamente (131); debe sustituirse por definición segura que no sugiera apagado en marcha y que remita a autorización y método aprobado.
- **Privacidad de datos:** el término «Datos de instalación» enumera datos de contacto, ubicación y horario (138). M1 incluye IMEI/ICCID y otros datos, pero no explica manejo, acceso ni protección de información del cliente. Añadir política de tratamiento solo con fuente corporativa autorizada.
- **Contenido añadido en M1 sin respaldo identificado en Parte I:** comandos SMS genéricos AT+APN, AT+SERVER y AT+REPORT; definición de A-GPS; explicación LBS; magnitudes eléctricas y señales BAT+/IGN/PWM; regla «Use siempre Add-a-Fuse». No se encontraron en las líneas revisadas de Parte I. Buscar su procedencia en Partes II–VII u otra fuente oficial. Los comandos no deben tratarse como universales: requieren fabricante/modelo/firmware; la regla universal de Add-a-Fuse requiere revisión por aplicación y especificación OEM.
- **Calidad editorial del HTML:** «via» sin tilde, «aLTErnativo» con mayúsculas internas, «Al momento de realizar un trabajo se debe de conocer», saltos de numeración 14→16 y 17 duplicado. Registrar para edición posterior; no corregir mientras la auditoría global continúe.

**Alcance de esta pasada:** cotejo inicial de presaberes y glosario; no es todavía auditoría completa de Partes I–VI ni validación técnica OEM. No se modificó HTML.


### MAN-SRC-011-F — modelos GPS, pinouts y recursos visuales de Parte I

**Fuente textual:** Parte I, líneas 139–175. **Fuente visual:** 14 imágenes legibles extraídas de Parte I; un archivo WDP no pudo abrirse con el visor disponible. **Web:** modulos/modulo2.html.

- **Clasificación/capacidades (140–146):** la fuente enumera rutas/geocercas, alertas, voz/periféricos y sensores. M2 cubre funciones y hardware, pero mezcla capacidades generales con funciones específicas por modelo. Se requiere matriz modelo→función→configuración necesaria→evidencia OEM.
- **Unidades obsoletas (147–150):** la fuente define obsolescencia por disponibilidad del fabricante/tecnología de red y exige informar a monitoreo/superior antes de reemplazo. M2 no se verificó aún para todos los criterios de reporte, compatibilidad, estado de soporte y apagado de redes 2G; no usar «obsoleto» como sinónimo automático de defectuoso.
- **GV300W/GV310LAU (153–164):** la fuente afirma 8–36 V y conector de 16 pines. Sin embargo, las etiquetas visibles en imágenes 6 y 7 parecen indicar «Operating Voltage: DC 8–32V». M2 repite 8–36 V. Discrepancia crítica de rango eléctrico: confirmar fichas exactas por modelo/revisión antes de conservar 8–36 V o cambiarlo. No energizar fuera de especificación.
- **Nomenclatura:** el texto alterna GV300Lau, GV300W y GV310LAU; las etiquetas de imagen identifican GV310LAU y GV300W. Debe fijarse denominación oficial de cada unidad y evitar agruparlas como si fueran idénticas sin comprobar pinout/revisión.
- **Pinout GV300:** el HTML M2 asigna pines 1/2 a micrófono, 3 a ignición, 6 a GND, 8 a apertura, 9/10 a parlante, 11 a alimentación, 13 a pánico y 14 a bloqueo. La fuente visual muestra etiquetas de pines por unidad, pero no sustituye ficha técnica. M2 describe «Pines 9 y 10 (Morados): Salidas para audio (micrófono/parlante activo)»; es ambiguo porque las tablas de fuente distinguen micrófono en 1/2 y parlante en 9/10. Separar funciones y validar pinout.
- **GV58LAU:** imagen 11 muestra seis cables etiquetados: naranja IN1/OUT3, amarillo OUT2, verde OUT1, blanco IGN, negro GND y rojo VIN. M2 transforma las salidas/entradas programables en funciones fijas: naranja pánico, amarillo apertura y verde bloqueo. El rótulo de la unidad no garantiza esa asignación por defecto; verificar programación, configuración del dispositivo y versión del arnés antes de presentarla como estándar. En Parte VII, el pin 7/OUT3 se usa además como ejemplo de buzzer; revisar compatibilidad de asignaciones.
- **GV75W:** imagen 12 muestra más conductores que los cuatro que M2 enumera (VIN rojo, GND negro, IN1 amarillo, IGN blanco, OUT verde, LATCH OUT azul, TXD morado, RXD gris, USB_VBUS naranja, USB_DM café, USB_DP rosado). M2 solo documenta rojo/negro/blanco/azul; debe aclarar cuáles se usan, cuáles quedan aislados y bajo qué configuración. Eliminar el conector y hacer conexiones directas (advertencia en M2) no está respaldado por la fuente Parte I; puede comprometer sellado/IP67, garantía y resistencia a humedad. Bloquear esa recomendación hasta obtener procedimiento OEM y confirmar la causa de la supuesta falla del conector.
- **IP67:** M2 afirma protección IP67 para GV75W; la fuente textual dice hardware impermeable, pero no aporta grado IP. Confirmar en ficha técnica del modelo exacto.
- **Secuencia de conexión:** M2 ordena conectar siempre primero el negativo. No se localizó esta secuencia en el texto Parte I. No universalizar sin guía OEM; debe especificarse modelo, estado de alimentación y precauciones.
- **Recursos visuales Parte I:** hoja de contacto de 14 imágenes legibles: portada/vehículos, logotipo, familias de dispositivos, GV75W, etiquetas GV300, conectores 1–8/9–16, iconos de advertencia, infografía GV58, pinout GV75W, multímetro y probador incandescente. Imágenes 6–7 presentan etiquetas de modelo y rango de alimentación; imagen 11 contiene asignación de IO del GV58; imagen 12 contiene pinout extendido del GV75W; imagen 14 muestra probador incandescente con punta metálica. Se requiere inspección visual individual de todos los recursos y correspondencia con los párrafos antes de aprobar alt o ubicación.
- **Riesgo del probador:** imagen 14 muestra una punta metálica expuesta. El texto de Parte I/II permite uso de probador en líneas básicas pero también enumera riesgos para BCM/ECU/CAN/SRS. El procedimiento debe restringir instrumento por tipo de circuito y método OEM; no recomendarlo indiscriminadamente.

**Resultado:** cotejo de modelos y recursos de Parte I iniciado; se identificaron discrepancias de voltaje, pinout programable, rango de cables GV75W, IP67, desconexión de conector y secuencia de GND. No se modificó M2.


### MAN-SRC-011-G — herramientas, equipamiento y preparación logística (Partes I–II)

**Fuentes:** Parte I, líneas 176–224; Parte II, líneas 1–132. **Web:** M5 y menciones dispersas en M1/M3/M7.

- **Multímetro digital (Parte I, 179–199):** fuente indica VDC, resistencia/continuidad y corriente; explica tierra negra y punta roja, pero recomienda «sondear o pinchar» conductor (188) y describe medición de consumo directamente desde batería sin detallar conexión en serie, fusible, escala/entrada ni límites de corriente (182/192). Debe corregirse técnicamente antes de enseñar: no medir resistencia/continuidad en circuito energizado; no poner amperímetro en paralelo con batería; usar método seguro y especificaciones del instrumento; evitar perforar aislamiento o ensanchar terminales. La frase «del auto» queda separada en línea 199, señal de extracción/edición defectuosa.
- **Probador de línea (Parte I, 200–224):** la fuente distingue LED y foco incandescente; atribuye mayor seguridad al digital y propone usar incandescente para pulsos negativos cuando el digital no los detecta (207), pero después advierte que el consumo incandescente puede activar SRS, dañar BCM/ECU o alterar CAN (218–224). Esta tensión requiere resolver el método por circuito y fabricante; no afirmar que el probador incandescente es sustituto general para señales negativas. M5 tiene explicación de probador, pero no desarrolla la matriz de usos/prohibiciones con precisión suficiente.
- **Desarmadores (Parte II, 1–29):** M5 incluye desarmadores y precauciones; cotejar tamaños, tipo de punta, uso de herramienta plástica y límites para no usar como palanca/cincel. No aplicar una prohibición absoluta de herramienta metálica si la fuente permite usos concretos y protegidos.
- **Cutter (Parte II, 30–59):** M5 contiene cutter; cotejar profundidad, dirección de corte, retracción/bloqueo y riesgo de cortar conductores internos, CAN, fibra/coaxial, SRS y tapicería. Evitar instrucciones que induzcan a abrir arneses sin identificar recorrido interno.
- **Pelacables (Parte II, 60–89):** M5 incluye pelacables; cotejar calibre/ranura, no cortar filamentos y longitud de aislamiento. Debe armonizarse con recomendaciones de empalme y calibre en M4.
- **Remachadora/crimpadora (Parte II, 90–118):** M5 incluye remachadora; cotejar selección de matriz, terminal y calibre, prueba de tracción/retención cuando proceda, no reutilizar terminal deformado y protección final. No asumir que cinta aislante compensa un crimpado defectuoso.
- **Inventario de cobertura:** búsqueda estática en diez HTML encontró la palabra multímetro en M1, M3 y M7, pero no una sección completa de herramienta en M5; M5 no contiene mención a cautín, soldador, pistola de calor ni pinza amperimétrica. No concluir que estas herramientas sean obligatorias sin fuente; confirmar si existen en otras fuentes/partes.
- **Otros materiales/preparación (Parte II, 119–132):** fuente incluye un checklist de GPS, arnés, OT, herramientas limpias, cinta, fajillas, terminales de ojo/horquilla, relé de 5 pines y botón SOS. M5 conserva encabezado «Otros materiales utilizados» sin lista desarrollada. El inventario logístico no se encontró en M5; localizar si se trasladó a otro módulo o quedó omitido.
- **Encabezados y medios:** M5 tiene 27 imágenes con alt, pero sus encabezados incluyen «Otras Herramientas» y «Otros materiales utilizados» sin texto de desarrollo. Las imágenes debajo del primero no equivalen a descripciones/criterios de uso. Inspeccionar las 27 imágenes y asociarlas con herramienta, uso y precaución.
- **Riesgo de alcance:** el README enumera varias herramientas avanzadas (multímetro, probador, crimpadora, trim tools, cautín, pistola de calor, pinza amperimétrica, osciloscopio, scanner OBD, Power Probe), pero el texto extraído de Partes I–II solo desarrolla multímetro, probador, desarmadores, cutter, pelacables y crimpadora en el tramo revisado. Buscar evidencia en Partes III–VII antes de considerar que todas están incluidas.

**Resultado:** comparación inicial de herramientas y kit logístico; faltan inspección visual de medios de Parte II, cotejo exacto con M5 y validación técnica de instrumentos. No se modificó M5.


### MAN-GOV-001 — verificación de normas, README y estado real de tareas

- **Normas leídas completas:** documentos/gestion/NORMAS_DESARROLLO.md, documentos/gestion/Normas_repositorio.md y README.txt. La primera exige auditoría antes de modificar código, registro de hallazgos, respaldo, cambio mínimo, comparación, Code Review, pruebas, changelog y limpieza. La segunda exige plan por fase, checkpoint, continuidad automática y gestión de tareas por archivos de hasta 10,000 caracteres.
- **Interpretación aplicada:** se han modificado únicamente documentos de gestión para registrar la auditoría; no se han modificado HTML, CSS, JS ni fuentes maestras. No se ejecutan correcciones del manual mientras la auditoría global siga abierta.
- **Diferencia de rutas normativas:** Normas_repositorio.md referencia documentacion/Tareas_activas.md y documentacion/Plan_implementacion_Px.md, mientras la estructura real del repo y README usan documentos/gestion/. Se ha seguido la ruta real existente y el README. Conviene normalizar la norma de repositorio en una futura fase documental, sin editar las normas durante esta auditoría.
- **Tamaño de tareas:** Tareas_activas.md tiene 41,860 caracteres; por norma se creó Tareas_activas_2.md. Esta continuación llegó a 9,905 caracteres, por lo que los nuevos registros continúan en Tareas_activas_3.md.
- **Checkpoint:** se encontraron 31 registros en checkpoint.md; el registro más antiguo MAN-CP-SRC2-005 se trasladó íntegro a checkpoint_historico.md, manteniendo 30 registros recientes. No se eliminó el contenido histórico.
- **README y checklist:** README.txt marca con [x] todos los objetivos de las 18 secciones, pero la auditoría actual confirma brechas materiales: multímetro sin desarrollo completo, ausencia de procedimientos completos de desinstalación/reactivación, M8 con solo dos filas diagnósticas, ausencia de diagnóstico ampliado de batería, y validaciones visuales/funcionales no ejecutadas. Las marcas [x] no son evidencia de aceptación y deben revisarse en fase de cierre.
- **Afirmaciones de funcionamiento:** README declara diseño responsive, carga y navegación de los diez módulos, limpieza de extracción y correspondencia de figuras. No se ha ejecutado navegador real ni pruebas móviles en esta sesión; estas afirmaciones se mantienen como pendientes de validación independiente.
- **Investigación externa:** Normas_repositorio.md requiere documentar fuentes externas y opiniones. En esta sesión no se dispone de una herramienta de búsqueda web; no se inventaron fuentes ni se presentaron rangos OEM como confirmados. La validación técnica permanece bloqueada hasta disponer de fichas oficiales o aprobación interna.
- **Estado:** normas y gestión documental verificadas; hallazgos registrados. No se editó README ni los archivos de normas.


### MAN-SRC-011-I — recepción, formularios, inspección y preinstalación (Partes II–III)

**Fuentes:** Parte II líneas 133–168; Parte III líneas 1–86. En PDF, inspección interior aparece en p.30, comunicación al cliente y preinstalación en p.32, limpieza en p.37. **Web:** M3 (blob 697f3098379e6728f5a164221a7ae829cb035a29).

- **Formulario de OT (Parte II 133–143):** fuente describe datos de instalación, OT y formulario Tracklink. M3 muestra un ejemplo de OT y un formulario Tracklink; no se encontró referencia a ControlCar en M3. Parte VII 8.3 requiere formularios diferenciados Tracklink/ControlCar, por lo que debe comprobarse si existe formulario ControlCar en otra fuente o módulo.
- **Recepción y acercamiento (Parte II 144–168):** fuente cubre saludo/presentación, solicitud de llaves/documentos, identidad, seguridad del área, inspección, encendido, testigos, funciones y aspectos del vehículo. M3 integra estos pasos en una sola sección extensa. La numeración no se conserva: fuente presenta pasos 1–8 y continúa con 9–12 en Parte III; M3 muestra 1–4, salta al 6 y reenumera interior/exterior/comunicación como 7–9. No renumerar hasta resolver el índice maestro.
- **Procedimiento de encendido:** fuente pide verificar testigos y encender según llave/Smart Key; M3 incluye transmisión manual y freno de emergencia, pero no especifica selector P en automático ni modo READY en híbridos/EV. Debe incorporar solo un procedimiento general seguro y remitir a OEM para cada arquitectura; el vehículo no debe moverse sin autorización.
- **Inspección interior (Parte III 1–10; PDF p.30):** incluye plásticos/tapas/paneles, parabrisas/polarizado, tapizados/alfombras, movimiento/ajuste de asientos, herramientas y llanta de repuesto. M3 incluye esos elementos de forma resumida y con imágenes; verificar que cada ítem tenga campo de registro y evidencia.
- **Inspección exterior (Parte III 11–18):** carrocería, abolladuras/rayones/piezas faltantes, faros, retrovisores, insignias, llantas y repuesto, registro en OT. M3 muestra dos imágenes sin alt (m1_inspeccion_de_vehiculo_21.png y 22.png). La primera es un relé doble: uno rotulado 24VDC y otro con NO 40A/14VDC, NC 30A/14VDC, con diagrama 30/85/86/87/87a. La segunda es un diagrama comparativo coaxial/fibra óptica. Sus textos alternativos deben describir lo visible sin avalar la especificación ni el diagrama hasta validación.
- **Comunicación y firma (Parte III 19–28; PDF p.32):** fuente pide explicar observaciones, solicitar teléfono de contacto, firma del cliente y técnico, e inicio de instalación. M3 incluye explicación y firma, pero no el campo/procedimiento de número telefónico de contacto. La OT y los datos del cliente deben tratarse conforme a política de privacidad; no registrar más datos de los necesarios.
- **Preinstalación, voltaje (Parte III 29–44; PDF p.32):** fuente diferencia 12/24V y selecciona relé según voltaje. M3 contiene el contenido, pero conserva el término «tacómetro» como si fuera medidor de voltaje. Un tacómetro mide RPM; si se quiere referir al indicador de tensión, usar «voltímetro/indicador de voltaje» y aclarar que no todos los vehículos lo tienen. El brillo de un probador incandescente (línea 42) no es medición precisa ni método suficiente para elegir relé; confirmar con instrumento adecuado y especificación OEM.
- **Baterías serie/paralelo (35–37):** explicación general de suma de voltaje/capacidad; debe aclarar que los resultados dependen de baterías compatibles y configuración real. No inferir 24V solo por número de baterías.
- **Desconexión de batería (33):** fuente indica que el manual no recomienda desconectarla por pérdida de configuraciones/testigos/fallas. No convertir esto en regla universal de mantener circuitos energizados: debe prevalecer el procedimiento OEM, especialmente en SRS, airbags, híbridos/EV y sistemas con capacitores. La política empresarial debe definir cuándo se detiene y escala.
- **Tipos de cables coaxial/fibra/comunes (46–66):** M3 no contiene estos apartados; M5 incluye información de identificación. La fuente afirma que pueden diferenciarse visualmente y al tacto (64), lo cual no es método suficiente para intervenir un arnés; color, rigidez y textura no confirman función. Conectores coaxiales BNC/F-type y colores de fibra no son universales en automoción. Requerir diagramas, marcación OEM y no sondear/cortar SRS, coaxial, fibra ni redes de comunicación.
- **Airbags y pares trenzados (65):** la referencia a cubiertas/conectores amarillos y pares trenzados es orientativa; no todos los vehículos usan exactamente los mismos colores. No manipular SRS ni identificar por color solamente.
- **Higiene y limpieza (67–86; PDF p.37):** incluye manos/guantes, protectores de superficies, orden de herramientas, no dejar piezas sobre tapicería, retirar residuos, limpiar y verificar acabado. M3 no contiene «limpieza» ni «higiene». Brecha de contenido confirmada; incorporar checklist de entrega solo tras cotejar la fuente y definir productos aptos para cada material.
- **Inicio de instalación (27–28):** la fuente condiciona inicio a completar inspección, informar al cliente y cumplir seguridad; M3 presenta flujo, pero no enlaza de forma verificable cada condición con una casilla/resultado de OT.
- **Estructura M3:** un solo acordeón y varios h4 contienen títulos más párrafos completos; la jerarquía mezcla título y cuerpo. El paso 5 no aparece en el flujo numerado (1–4, 6), y la numeración fuente 9–12 se convierte en 7–10. Se requiere reorganización semántica en una fase posterior.
- **Imágenes M3:** 22 imágenes; dos carecen de alt. Imagen de relés y diagrama coaxial/fibra inspeccionadas visualmente; no aprobar sus contenidos técnicos hasta validar fuente/modelo.
- **Estado:** cotejo textual inicial de recepción, inspección y preinstalación; falta inspección visual de los 33 medios de Parte II y 36+ medios de Parte III, además de cotejo campo por campo de formularios y checklist. No se modificó M3.


### MAN-SRC-011-J — desmontaje, arnés, cableado y relé (Parte III, líneas 87–169)

**Fuente:** Parte III DOCX, líneas 87–169. **Web:** M4, M6 y M7; la auditoría previa de M7 (MAN-SRC-007) sigue vigente.

- **Desmontaje de paneles (88–110):** fuente cubre herramientas plásticas, clips/tornillos ocultos, fotos previas, fuerza gradual, desconexión de conectores con vehículo apagado, almacenamiento y reporte de daños. M6 contiene solo tres pasos generales y no refleja todos los controles. La recomendación de aplicar lubricante en aerosol a clips rígidos (95) requiere especificar producto compatible y autorización OEM; no debe rociarse indiscriminadamente en paneles/conectores. «Vehículo apagado» no equivale a circuito seguro: SRS/HV y módulos con energía almacenada requieren procedimiento OEM y tiempo de descarga. Error fuente: «panales» por «paneles» (88).
- **Ensamble del arnés (112–130):** define funciones y modelo/diagrama, bloqueo, apertura, pánico, IGN, GND y positivo. M4 presenta planificación y ensamble parcial; M7 cubre parte del relé. Falta una matriz de conexión por modelo y función. La instrucción «+12 V constante» (121) no aplica sin distinción a sistemas 24 V ni sustituye rango de entrada del dispositivo; debe indicarse alimentación dentro de especificación del modelo, protegida y verificada.
- **Ubicaciones de circuitos (125–130):** switch, clúster, fusilera y estribo aparecen como lugares habituales. Son orientaciones, no mapas universales. En particular, afirmar que en el estribo izquierdo suele pasar la alimentación de bomba (129) puede inducir a intervenir circuitos no identificados. Requerir diagrama/confirmación OEM y no asumir función por ubicación o color.
- **Discreción/ocultamiento (122–134):** la fuente indica distribuir GPS, conexiones, relé y botón para dificultar identificación/manipulación y que no queden visibles ni accesibles. Debe reformularse en equilibrio con acceso de mantenimiento, servicio autorizado, privacidad y zonas de airbag. No instruir ocultamiento de micrófono para evitar que ocupantes conozcan la captación de audio.
- **Tendido del arnés (131–134):** exige ruta original, alejar calor/humedad/bordes/movimiento, fijar con fajillas y evitar tensión/vibración. M4 cubre parte; cotejar la secuencia de tres imágenes y comprobar que los recursos no estén mezclados con ejemplos de corte/relé.
- **Calibre y color (135–141):** fuente indica 16 AWG café para conexiones del relé/corte y 22 AWG para extensiones GPS, prohibiendo sustituir 16 por 22. No se aporta corriente, longitud, temperatura, tipo de aislamiento ni especificación de terminal para demostrar que 16/22 AWG son adecuados en todos los casos. Debe presentarse como estándar interno solo si está validado por corriente y fabricante; el color café tampoco es universal. No usar calibre como sustituto de cálculo o especificación OEM.
- **Relé (142–160):** existe contradicción interna importante: 2.7 define pin 85 como bobina negativa/masa y 86 como positivo (148–149), pero 2.8 ordena puentear 30 con 85 para darle alimentación y conectar la salida negativa del GPS a 86 (155–156). El diagrama debe determinar la configuración exacta y el tipo de relé (diodo/resistencia, polaridad de bobina, 12/24V); no se puede resolver por texto.
- **Relé L200 2025 (163–167):** la fuente dice «no realizar puente entre 30 y 86» (163), mientras la configuración anterior puentea 30–85 (155); luego indica que 85 y 30 ya no comparten puente y la bobina debe tener alimentación independiente (166). Posible error de pin en 163, pero no corregir sin diagrama original y validación en vehículo/modelo exacto. M7 conserva conflicto relacionado; bloqueo de edición técnica.
- **Riesgo de inmovilización:** línea 151 y 160 describen que el relé puede apagar el vehículo si está encendido. No debe interpretarse como permiso de apagar motor durante la marcha. Toda función remota debe estar sujeta a la política de seguridad del servicio, estado del vehículo, legislación y método autorizado; no publicar procedimiento operativo que facilite detener un vehículo en movimiento.
- **Cruce con módulos:** M4 desarrolla empalmes, terminales y parte del arnés; M6 solo un resumen de desmontaje; M7 incluye configuración de relé y señales, con contradicciones ya registradas. La cobertura no es equivalente a la secuencia completa de Parte III.
- **Estado:** cotejo textual de líneas 87–169 completado; diagramas de relé, tres imágenes de arnés y recursos asociados pendientes de inspección individual. Ningún HTML fue modificado.


### MAN-SRC-011-K — corte de ignición, Push Start, bomba, motocicletas y alimentación (Partes IV–VI)

**Fuentes:** Parte IV líneas 1–111; Parte V líneas 1–137; Parte VI líneas 1–144. **Web:** M7, M4 y secciones de M5/M9/M10; hallazgos previos MAN-SRC-007 siguen activos.

**Parte IV — relé de motocicleta, empalmes y terminales**
- 2.9 (1–6): indica usar relé para aislar una señal negativa del kill switch/CDI y evitar corrientes de retorno, pero la descripción de pulso «constante» y no cortar el arnés debe cotejarse con el diagrama y el tipo de CDI. No generalizar entre AC-CDI/DC-CDI ni entre modelos.
- Empalme Western Short (10–12): el nombre aparece como «Wester Short» y «Wester union»; normalizar tras confirmar técnica. Se presenta como unión para extensiones de GPS y botón de pánico; validar resistencia mecánica, calibre y entorno de vibración.
- Empalme T (13–17): la fuente recomienda remachar un conductor grande sobre uno pequeño y expandir una terminal hembra con un probador de línea (16). Esta última práctica puede deformar terminales, dañar contactos o causar cortos; sustituir por herramienta/terminal del calibre correcto según fabricante, no por punta de probador.
- Encintado (18–30): secuencia de cubrir empalmes, agrupar cables y tensión uniforme; la técnica de «corte mecánico» (26) no debe comprometer el aislamiento ni dejar adhesivo suelto. Especificar cinta automotriz adecuada, temperatura y superficies.
- Terminales (31–54): selección de terminal y crimpadora, terminal hembra y dos conductores en un terminal; el texto propone blanco+café al pin 85 y otro café al pin 30 (42), lo que depende del diagrama y no puede generalizarse. Quitar pintura/óxido del chasis (48) requiere protección anticorrosiva posterior y punto de masa aprobado. El método de modificar terminal de batería sin desconectarla (51) puede exponer a cortocircuito; requiere procedimiento de seguridad y terminal apropiada, no cortar terminales improvisadamente.
- Botón de pánico (55–73): señal momentánea negativa y ubicación oculta pero accesible. Aclarar polaridad por modelo, no asumir pulsador sin polaridad en todo caso. Mantener accesibilidad al conductor y no interferir con airbags, asiento, palancas ni controles.
- Identificación IGN/ACC/START (74–99): colores de cable se describen como ayuda, no deben usarse como criterio de identificación. La instrucción de realizar prueba de corte con vehículo encendido (95) es un riesgo crítico; no usar corte experimental para identificar conductor. Los valores +12V no aplican a todos los vehículos y el método necesita diagrama y medición segura. Distinción ACC/IGN/START requiere condiciones de arranque por arquitectura.
- Corte (100–106): distancia mínima de 20 cm del conector sin fuente técnica; la identificación de lado de alimentación/consumidor mediante corte y voltaje (104–105) necesita diagrama y verificación controlada. El procedimiento no debe permitir intervenir un cable no identificado con certeza.

**Parte V — Push Start, bomba, ignición, BCM y arranque**
- 6.5.1 (1–20): describe señal directa negativa a botón Push Start, señal doble y positiva mediante relé. Las pruebas propuestas se hacen con el vehículo encendido y la señal aplicada puede apagarlo. Alto riesgo de afectar BCM/Smart Key, módulos de seguridad y sistemas de propulsión; no convertir en guía genérica. Requiere esquema OEM, identificación de entradas/salidas y autorización del fabricante/empresa.
- 6.5.2 bomba de combustible (21–62): identifica fusible/relé, tipos de alimentación y tiempos de apagado de 30 s–3 min (28) y 30 s–4 min (60); inconsistencia de tiempo. El corte puede provocar pérdida de potencia/motor apagado durante circulación; debe bloquearse como procedimiento operativo general. La afirmación de no aplicabilidad a turbodiésel/LPG y la clasificación de bombas por comportamiento requieren validación por modelo. No asumir que un circuito temporizado o un relé controla solo la bomba.
- 6.5.3 ignición (63–88): afirma apagado inmediato y recomienda intervenir relé/bobina; reconoce riesgos de módulos y DTC, pero no limita explícitamente el apagado remoto a vehículo estacionado. La prueba de interrupción en circuito con motor activo no debe utilizarse como diagnóstico general. Verificar polaridad 85/86 por diagrama del relé (algunos tienen diodo/resistencia) y esquema OEM; el pin 86 no es siempre negativo.
- 6.5.4 bloqueo de arranque (89–99): impide nuevo arranque, no detiene motor en marcha; es una distinción de seguridad útil. No obstante, las conexiones 30/85/87a y el uso de positivo constante requieren esquema específico, protección y comprobación de que no afecten otros módulos.
- 6.5.5 motocicletas (100–137): describe fusible/relé, kill switch, CDI/ECU, shock y bomba EFI. La ubicación de caja de fusibles bajo asiento en 200–300 cc no es universal; colores/calibre/recorrido no bastan para identificar. El procedimiento de prueba sobre CDI con motor en marcha (127) puede dañar electrónica o provocar apagado inesperado. La fuente reconoce el riesgo de corte por señal shock durante la marcha (128), pero el resto del capítulo debe alinearse con esa prohibición.
- Parte IV/ V: la referencia a relé y pulso negativo constante debe verificarse con características de CDI, supresión de bobina y tipo de salida GPS.

**Parte VI — vehículos no aptos, alimentación, señales y periféricos**
- 6.5.6 (7–44): incluye criterio de no intervenir vehículos sin método comprobado y separar instalación GPS de bloqueo; este principio es positivo. Sin embargo, el umbral «accesorios >36V» para eléctricos (12) no sustituye evaluación de arquitectura EV/HV ni aislamiento. La lista de modelos Chevrolet/Ford/Mazda/Chery/Deepal (21–42) no incluye años, versiones, motores ni fuente; no debe aplicarse a una línea de modelo completa sin matriz exacta.
- 6.6 terminales de unión (45–52): stripping de 1.5 cm y doblar cables finos para aumentar grosor (48) requiere validación; no doblar hebras para compensar terminal incorrecta. Terminal y matriz deben corresponder a calibre.
- 6.7 alimentación (54–81): exige positivo permanente, reposo 5–10 minutos y fusible «10 A o superior» (61). El calibre del fusible debe proteger el conductor y corresponder al consumo/especificación del equipo, no ser siempre 10 A o mayor. La prueba de reposo y tiempo dependen del vehículo. El método para simular puerta cerrada con desarmador en el pestillo (67) puede dañar mecanismo o generar cierre accidental; usar procedimiento OEM. Introducir la punta del probador entre filamentos (76) puede dañar conductor; preferir conector de derivación aprobado y herramienta de back-probe adecuada.
- 6.8 IGN (82–101): define señal separada del circuito de corte y evita líneas de comunicación/sensores; es un criterio útil. No obstante, el calibre recomendado (18/16 AWG o superior) no define función eléctrica; la prueba debe usar diagrama y herramienta adecuada, no probador indiscriminado.
- 6.9 apertura de seguros (102–129): reconoce señales negativas, positivas y resistivas. Procedimiento de apertura con probador de línea y separación de conductores finos puede dañar BCM/módulo de puerta si el circuito es multiplexado o de baja tensión. Retirar sensores o simular pestillo debe seguir OEM. No empalmar dos líneas solo por comportamiento aparente; validar aislamiento, lógica, temporización y compatibilidad.
- 6.10 antena (130–136): afirma antena externa necesaria para GV310LAU y recomendable para GV300W en baja cobertura «como redes 2G». GNSS y red celular son subsistemas distintos: antena GNSS mejora recepción satelital, no cobertura GSM/2G. El conector «tipo F» debe verificarse con ficha de dispositivo; no cortar/extender cable es criterio de fabricante pendiente de validar.
- Micrófono (137–142): fija rojo a MICP pin1 y dorado a AGND pin2, compatible según texto con GV300W/GV310LAU. Confirmar diagrama/versión del arnés; además de compatibilidad técnica, falta política explícita de consentimiento/aviso de audio, acceso y retención.

**Cobertura web**
- M7 solo presenta cinco bloques de relé, identificación IGN/START y Push Start; no cubre la totalidad de alternativas de Partes IV–VI, como corte de bomba, corte BCM, bloqueo de arranque, motocicletas, criterios de no aptitud, conexiones de terminales, alimentación, apertura y antena/micrófono.
- M4 presenta empalmes y terminales, pero la auditoría previa detectó imágenes/alt y secuencias pendientes.
- M9 contiene advertencia HV breve; no incorpora el flujo de evaluación de vehículo no apto ni lista de modelos restringidos.
- M10 contiene notas generales VAG/Toyota/BMW, sin una matriz de restricción por año/versión.

**Conclusión de seguridad:** todos los procedimientos de corte de ignición, bomba, botón Push Start, BCM, CDI y bloqueo remoto quedan en estado bloqueado para publicación/edición hasta validación OEM, política de operación segura y aprobación técnica. La capacitación no debe enseñar pruebas de corte con motor en marcha ni inducir a apagar un vehículo en circulación.


### MAN-SRC-011-L — cotejo detallado Parte III (PDF pp. 21–37) frente a M3

**Fuentes primarias:** Manual Borrador.pdf, páginas impresas 21–37 (PDF de 17 páginas en este recorte); **web:** modulos/modulo3.html, blob 697f3098379e6728f5a164221a7ae829cb035a29. Se inspeccionaron las páginas renderizadas, texto y 22 etiquetas IMG del HTML.

#### Trazabilidad por página y apartado
- **p. 21 — IV Protocolo de trabajo / 1.1 Orden de trabajo:** la fuente presenta secciones de datos de cliente, vehículo, instalación y facturación/servicio. M3 incluye imagen de ejemplo y explicación general, pero no desarrolla un checklist completo de campos que deben verificarse ni explica qué hacer con campos faltantes o discrepancias.
- **p. 22 — 1.2 Formulario Tracklink:** la imagen fuente muestra número de orden, información de instalación, cliente, vehículo, dispositivo GPS, tipo de servicio, estado del vehículo, herramientas/accesorios, funcionalidades, documentos y firmas de recepción/entrega. M3 muestra formulario e información GPS, pero la sección no explica en texto todos los campos ni diferencia claramente firma de recepción y firma de entrega. Confirmar vigencia del formulario antes de actualizar etiquetas/campos.
- **p. 23 — recepción / saludo y llaves:** M3 conserva aproximación y solicitud de llaves/documentos; la fuente especifica atención tanto en taller como a domicilio. Comprobar que el contexto de domicilio se mantenga explícito.
- **p. 24 — identidad:** fuente exige comparar marca, modelo, color, año, placa y VIN. M3 indica marca, modelo, placa y color, pero no se localizó el VIN en su texto; el campo de VIN de la fuente queda omitido o no explicado. Debe añadirse al cotejo cuando la orden lo incluya y explicar cómo actuar ante discrepancias.
- **p. 25 — área de trabajo:** la fuente enumera vehículo estacionado, apertura completa de puertas, ausencia de tránsito de personas, ausencia de otros trabajos (reparación/lavado/instalación) y capacidad de encendido. M3 cubre disponibilidad y estacionamiento, pero no se localizó una lista completa equivalente de apertura de puertas y tránsito de personas. Verificar que se incluyan los cinco criterios.
- **p. 26 — inspección visual interior:** fuente enumera tablero, paneles/cubiertas, empaques de puertas, asientos/alfombrado, consola, tapicería del techo, palanca de cambios y parabrisas; además pertenencias visibles y evidencia fotográfica. M3 describe el estado físico, pero revisar si conserva cada elemento, pertenencias del cliente y evidencia fotográfica explícita.
- **p. 27 — procedimiento de encendido:** fuente contiene contradicción interna: el texto indica que para Smart Key se presiona una vez el botón, mientras el paso ilustrado indica presionarlo dos veces para activar ignición. M3 solo indica llave/ignición y no desarrolla Smart Key ni distingue el modo de encendido de accesorios de cada fabricante. No elegir una de las dos instrucciones sin consultar manual OEM; expresar que la secuencia depende del vehículo y consultar su procedimiento. La fuente también indica posición neutral para transmisión manual y P para automática; M3 menciona neutral y freno de emergencia, pero verificar la inclusión expresa de P para automática.
- **p. 28 — testigos y funciones eléctricas:** la fuente muestra Check Engine, estabilidad, TPMS, ABS, airbag, batería y aceite; también advierte registrar e informar. M3 incluye testigos e inspección funcional, pero debe aclarar que el técnico registra testigos/funciones visibles y no realiza diagnóstico ni borra fallas durante la recepción. Confirmar que el listado completo se conserve.
- **p. 29 — aspectos y funcionalidades:** la fuente muestra control remoto, radio/audio, ventanas/central lock, luces altas/bajas/intermitentes, climatización, luz de cabina, odómetro/testigos, cámara de retroceso, claxon, luces de emergencia y limpiaparabrisas. M3 tiene un panel/imagen de funciones; comparar uno por uno, pues una imagen por sí sola no garantiza cobertura textual ni un campo para registrar cada resultado.
- **p. 30 — inspección interior y kit:** la fuente incluye plásticos/tapas/paneles, parabrisas/polarizado, tapizados, movilidad/ajuste de asientos, kit de herramientas y llanta de repuesto, con registro de anomalías. M3 contiene el bloque de inspección interior y revisión de kit; confirmar que se mantengan polarizado, ajuste eléctrico y ubicación alternativa de repuesto en pickups.
- **p. 31 — inspección exterior:** fuente exige carrocería (abolladuras, rayones, piezas faltantes), funcionamiento de faros delanteros/traseros, retrovisores, insignias y condición de llantas/repuesto. M3 tiene dos imágenes sin atributo alt (m1_inspeccion_de_vehiculo_21.png y m1_inspeccion_de_vehiculo_22.png). Deben inspeccionarse visualmente y describirse; no inventar alt por nombre de archivo. El texto sí conserva los criterios principales.
- **p. 32 — comunicación, firma e inicio:** fuente pide informar observaciones, solicitar teléfono de contacto, obtener firma del cliente junto a la del técnico y comenzar solo después de completar inspección. M3 incluye informe/contacto/firma/inicio, pero revisar que la firma documente conocimiento del estado previo y que no se presente como autorización genérica para acciones no descritas.
- **pp. 32–34 — consideraciones preinstalación y baterías:** contenido fuente ausente en M3: advertencia de que el manual no recomienda desconectar batería como procedimiento general, identificación del sistema 12/24 V, inspección de baterías en serie/paralelo y explicación de voltaje/corriente. M3 contiene la selección de voltaje y relé, pero no se encontró la advertencia de batería ni la explicación de paralelo. Reincorporar solo tras resolver contradicciones y mantener las condiciones de OEM.
- **p. 34 — métodos de verificación:** fuente propone indicador de voltaje, toma de encendedor y brillo del probador como referencia; M3 mantiene esos métodos, pero la frase de que el brillo del probador permite inferir voltaje no es una medición cuantitativa. Debe advertirse que no sustituye a un multímetro adecuado y no confirma 12/24 V de forma fiable.
- **pp. 35–36 — relé y cables:** M3 incluye selección de relé, coaxial/fibra/eléctrico común y precauciones; evitar presentar color/tacto/grosor como identificación concluyente. Los conectores amarillos o cables trenzados son señales de precaución, no identificación universal de SRS/sensores; consultar documentación OEM y no probar/cortar circuitos desconocidos.
- **p. 37 — higiene y limpieza:** omisión confirmada en M3: higiene de manos/guantes, protectores de superficies, herramientas ordenadas, no colocar tornillos/clips en el interior, no comer/beber, retirar residuos, inspección de tablero/puertas/asientos/alfombras/consola/paneles y limpieza con productos compatibles. Debe incorporarse al módulo o enlazarse a una sección existente, preservando todos los controles.
- **Estructura/flujo:** M3 muestra un flujo «Recepción y Auditoría Visual → Firma de Hoja de Estado y Llaves → Identificación de Señales y Puntos de Tierra → Instalación Eléctrica y Soldadura → Verificación de Comandos → Registro Fotográfico y Firma». No aparece así en Parte III y mezcla recepción con instalación/certificación. Separar recepción, inspección y autorización de inicio de las fases técnicas posteriores. La sección usa numeración 1, 2, 3, 4 y salta a 6; el encabezado 7/8/9 mezcla niveles de sección y subapartados. Normalizar después de cotejar todo el índice.
- **Preparación de materiales:** M3 presenta relé y pulsador como indispensables para todas las instalaciones. La fuente de Parte III no establece que sean universales para todos los modelos/servicios; condicionar la lista a orden, modelo GPS y alcance aprobado.

#### Resultado y alcance
La Parte III está parcialmente representada, pero hay omisiones confirmadas (VIN en identidad, advertencia de batería, topología serie/paralelo, higiene y limpieza) y discrepancias de procedimiento (Smart Key, flujo mezclado). No se modificó M3. El cotejo cubrió todas las páginas 21–37 del recorte disponible; la comprobación de cada funcionalidad e imagen requiere una pasada adicional de correspondencia visual.

### MAN-GOV-002 — Interpretación de fragmentación de los archivos fuente
**Aclaración del usuario, 2026-11-30:** El manual original fue dividido en varias partes únicamente para facilitar su carga y almacenamiento en GitHub. **Esas partes de archivo no representan necesariamente módulos, capítulos ni límites pedagógicos del manual.** La auditoría debe leer y cotejar todas las partes como un único documento fuente continuo, atendiendo a su contenido, paginación, títulos, continuidad de párrafos, figuras, referencias cruzadas y secuencia global. No se deben crear, renombrar, numerar ni dividir los módulos web por correspondencia uno-a-uno con los archivos fragmentados. Los límites de cada DOCX/PDF fragmentado se consideran límites técnicos de almacenamiento, no estructurales ni editoriales. Al registrar trazabilidad, identificar páginas/secciones/temas fuente y mapearlos al módulo web que corresponda por contenido; si un tema cruza archivos, mantener su continuidad.


### MAN-SRC-011-M — segunda pasada textual/semántica de M3 (continuidad Parte III)
- Reinspección del HTML de M3 y los bloques de recepción, disponibilidad, aproximación, encendido, voltaje, testigos, funciones e inspección interior.
- **Estructura editorial:** encabezados h4 contienen párrafos de texto de sección y se usan como contenedor de instrucciones; varios pasos y listas se concatenan en un único párrafo, sin listas HTML. Esto dificulta navegación semántica, lectura por lector de pantalla, revisión y escaneo móvil. Separar títulos, subtítulos y listas sin alterar secuencia ni contenido.
- **Orden/identificación:** M3 omite VIN del cotejo explícito; la numeración 4→6 y los subapartados I/II/III mezclados con 7 y 6 no es consistente. No corregir numeración hasta reconstruir el índice fuente unificado.
- **Encendido:** las instrucciones para transmisión y pedal se presentan genéricas; Smart Key no contempla secuencia OEM; requiere registrar tipo de vehículo y aplicar manual de fabricante, sin mover/arrancar vehículo sin autorización.
- **Voltaje:** tacómetro confundido con indicador de voltaje; una lectura de panel y una toma de accesorios no garantizan identificación del sistema nominal; brillo de tester no es medición cuantitativa. El texto de paralelo contiene error conceptual («corriente se suma») simplificado/ambiguo: no usar como fundamento de selección sin validación.
- **Funciones y testigos:** el contenido de testigos/funciones se presenta entre párrafos y figuras; se debe convertir en lista verificable, registrable y con estado (funciona/no funciona/no se pudo verificar), preservando la evidencia de condición previa.
- **Interior:** descripción incluye elementos, pero se concatena y tiene errores de mayúsculas, puntuación y listas; cobertura de pertenencias, polarizado, asientos y kit debe cotejarse individualmente contra la fuente completa.
- **Estado:** hallazgos documentados; M3 no se modificó. No se dispone de prueba real de navegador/lectores de pantalla ni validación OEM.


### MAN-SRC-011-N — cierre de revisión textual M3: exterior, comunicación y entrega a instalación
- Se inspeccionó el tramo final HTML: inspección exterior, comunicación de observaciones, firma y autorización de inicio.
- **Accesibilidad visual:** las imágenes `m1_inspeccion_de_vehiculo_21.png` y `_22.png` carecen de atributo alt; no asignar descripciones genéricas sin identificar visualmente cada imagen y su finalidad.
- **Secuencia:** el módulo llega al punto 10 «Inicio del Procedimiento de Instalación», pero el flujo inicial presenta instalación eléctrica y comandos antes de completar inspección, comunicación y autorización. Reordenar solo después de mapear el contenido fuente continuo.
- **Inspección exterior:** texto y encabezado mezclan numeración, listas y registro; debe quedar un checklist para carrocería, faros, retrovisores, insignias, llantas y repuesto, anotando las condiciones preexistentes sin inferir defectos.
- **Comunicación:** pedir teléfono, informar anomalías y firma se encuentran concatenados en párrafo. Se necesita checklist y claridad sobre quién firma, qué se confirma y dónde se conserva el registro, sin ampliar requisitos no respaldados.
- **Cierre de recepción:** autorización/inicio se expresa como conclusión pero no como registro inequívoco de autorización y traspaso a instalación. Revisar formulario y flujo de aceptación.
- **Estado:** M3 no modificado. Alt-text pendiente de inspección visual real; pruebas y aprobación OEM siguen pendientes.


### MAN-UX-AUD-014 — inventario estructural comparativo de M1–M10
- Se recorrieron los diez HTML de módulos de la rama de trabajo y se extrajeron encabezados, cantidad de imágenes, imágenes sin atributo alt y cantidad de acordeones como revisión estática de estructura.
- Resultados preliminares: M1 3 acordeones; M2 4; M3 1 y 2 imágenes sin alt; M4 4 y 5 imágenes sin alt; M5 4; M6 3 acordeones pero solo 2 encabezados; M7 5 y 1 imagen sin alt; M8 1 acordeón y 3 encabezados; M9 2 acordeones; M10 3 acordeones.
- Los conteos son una señal de consistencia editorial, no una evaluación de contenido completa ni una prueba visual. M3/M4/M7 déficits de alt ya documentados. M6/M8/M9/M10 presentan una estructura escasa que exige contrastar cobertura y navegación. El extractor reportó para M1 una sola imagen en el conteo aunque el módulo contiene referencias visuales fuera del patrón simple; validar el conteo antes de conclusiones.
- Revisión del índice: títulos largos o que absorben texto de sección, diferencias de granularidad y módulos de alcance desigual; no homogeneizar solo por conteo, sino por claridad, continuidad y estructura de aprendizaje.
- Sin cambios a los módulos. Navegador, validación móvil real, lector de pantalla y verificación de enlaces/recursos pendientes.


### MAN-UX-AUD-015 — enlaces internos de retorno a índice sin destino
- Verificación estática de referencias `href/src` de M1–M10 contra el árbol completo de archivos de la rama: 16 enlaces a `#intro_manual_borrador_i` no encuentran ID/name en los módulos ni en `index.html`.
- Afecta M2 (3), M3 (1), M4 (4), M5 (4), M7 (1), M8 (1), M9 (2); M1/M6/M10 no reportaron ese destino.
- `navigation.js` intercepta únicamente enlaces generados dentro del TOC; el enlace de retorno del contenido no se intercepta ni resuelve el hash inexistente. La navegación de retorno falla o queda sin destino.
- Se verificaron las referencias externas de archivo (href/src relativo) de los diez módulos frente al árbol; no se reportaron recursos inexistentes, con el hallazgo de anchors separado. La verificación no incluye ejecución/browser ni recursos externos de red.
- **Acción:** sustituir el destino por ruta real del índice, preferiblemente `../index.html` desde módulos o ancla existente; verificar desde cada página y en móvil. Sin edición aún.


### MAN-UX-AUD-016 — revisión estática CSS responsive y layout de figuras
- Se inspeccionó la hoja CSS global, breakpoint 850px del panel, breakpoint 700px del portal y estilos MAN-UX-005 para figuras flotantes/secuencias.
- **Panel móvil:** CSS fija sidebar y backdrop; bloqueo scroll de fondo implementado. No se puede acreditar desplazamiento interno, foco, cobertura del overlay o contraste sin prueba real.
- **Tablas:** `.control-table` y tablas de módulo no tienen wrapper/estrategia de overflow horizontal explícita en CSS global; riesgo de ancho excedente en móvil. Debe comprobarse tabla por tabla.
- **Acordeones:** título usa flex y ancho 100%, pero no existe CSS de control explícito de wrap/overflow del texto interno; inspeccionar títulos largos en viewport estrecho y zoom.
- **Figuras:** float hasta 56% ancho desktop, centrado en rango 851–1100px y stack en móvil; secuencias flex con ajuste. Potencial impacto en texto de párrafos, altura, carga de imagen, orden visual y captions; revisar con cada módulo y figuras con orientación/rotulación.
- **Contraste:** no se efectuó análisis formal de contraste/axe; colores CSS parecen neutrales pero no se declara aprobación WCAG.
- **Movimiento:** `prefers-reduced-motion` desactiva transición y scroll suave. Verificar movimiento generado por JS `scrollIntoView` en ese modo; el JS puede mantener smooth sin consultar preferencia.
- **Estado:** revisión estática, no browser/viewport/device test; no cambios CSS.


### MAN-UX-AUD-017 — distinción de atributos alt omitidos vs iconos decorativos
- Se volvió a inspeccionar la sintaxis de todas las etiquetas img de M1–M10, distinguiendo atributo alt ausente (problema) de alt vacío en iconos decorativos.
- Confirmado: 8 imágenes técnicas/documentales sin atributo alt: M3 (2), M4 (5), M7 (1). M3 exteriores 21/22; M4 cinco imágenes; M7 una imagen ya registrada en auditorías anteriores. Deben inspeccionarse visualmente antes de redactar alt.
- Se identificaron 10 iconos `warning_icon.png` con alt vacío en M1, M2, M3, M4, M5 y M9; alt vacío es correcto si el icono es redundante y decorativo porque el texto de advertencia comunica el contenido. Confirmar que los contenedores no dependan solo del icono.
- ID duplicados: ninguno detectado en M1–M10 en revisión estática.
- Conteo anterior de M1 imágenes resultó incompleto; se aclara que no debe utilizarse como cifra fiable de imágenes totales. No se modificó HTML.


### MAN-UX-AUD-018 — preferencia de movimiento y desplazamiento JS
- Se revisaron las llamadas `scrollIntoView({behavior:'smooth'})` en `navigation.js` y `openSection` en `main.js`.
- El JS solicita desplazamiento suave explícitamente sin consultar `prefers-reduced-motion`; el CSS desactiva `html` smooth scroll y transiciones, pero no controla explícitamente el parámetro de comportamiento de estas llamadas.
- **Riesgo de accesibilidad:** usuarios que solicitan movimiento reducido podrían recibir scroll animado al abrir temas o navegar por hash. Resolver con helper que consulta media preference o behavior auto y probar en modo normal/reducido.
- No se modificó JS. Revisión estática únicamente.


### MAN-UX-AUD-019 — asociación estática de acordeones y paneles
- Se comprobó por inspección estática la asociación inmediata accordion→panel esperada por `main.js` en M1–M10.
- Resultado: 29 acordeones totales; el extractor no detectó pares cuestionables (cada control parece seguido por un panel en estructura textual). Conteos: M1 3, M2 4, M3 1, M4 4, M5 4, M6 3, M7 5, M8 1, M9 2, M10 3.
- Este resultado no valida comportamiento de apertura, cierre, focus, altura, contenido dinámico ni compatibilidad DOM real; parser/regex aproximado y browser tests pendientes.
- Sin cambios de código.


### MAN-UX-AUD-020 — jerarquía de encabezados y navegación semántica
- Extracción estática de encabezados h1–h6 en los diez módulos detecta inconsistencias significativas: sidebar h2 «Contenido del manual» precede al h1 del módulo en DOM; M2, M3, M4 y M7 saltan de h1 a h3; M5 y M8 saltan de h1 a h4. M7 usa h5 en subtítulos; M3 combina h4 con texto descriptivo largo dentro de encabezados; M5 títulos h4 sin niveles h2/h3.
- M6/M9/M10 tienen estructura muy escasa (2 headings incluyendo h1/h2 sidebar) y el contenido parece dominado por acordeones no representados en jerarquía heading (confirmar visualmente/semánticamente).
- El panel lateral y los encabezados de contenido forman un orden de headings potencialmente confuso para navegación por lector de pantalla. Separar landmarks y estructurar headings de forma consistente (sidebar headings no deben distorsionar la jerarquía del contenido principal).
- La extracción detecta saltos; no prueba necesariamente todos los errores DOM ni evaluación WCAG.
- Sin cambios a HTML; browser/lector de pantalla pendientes.


### MAN-UX-AUD-021 — granularidad del índice lateral de temas
- `navigation.js` genera el índice de temas solo a partir de botones `.accordion`; subtítulos y encabezados internos no reciben entradas de TOC salvo que sean controles accordion.
- M3 agrupa un flujo extenso de recepción e inspección dentro de un único accordion; el índice lateral ofrece una entrada para todo el bloque y no acceso directo a etapas internas. M5/M7 y otros módulos pueden presentar subtemas dentro de un bloque similar; medir por módulo durante la revisión.
- La navegación granular depende de hashes/IDs de accordion, no de encabezados internos. Esto dificulta saltar a partes largas, especialmente móvil y lector de pantalla, aunque no es necesariamente un defecto en módulos breves.
- Acción: diseñar anchors/TOC internos selectivos para bloques largos, sin saturar el índice y sin crear módulos según fragmentos fuente. Validar orientación/scroll.
- Sin cambios JS/HTML.


### MAN-UX-AUD-022 — paneles de accordion sin ID / relación aria-controls
- Se inspeccionó cada botón accordion y el panel inmediato siguiente en M1–M10, comprobando ID del panel para que `main.js` pueda asignar `aria-controls`.
- **Confirmado:** M6, los 3 paneles sin ID; M7, 3 de 5 paneles sin ID; M10, 3 paneles sin ID. M1–M5, M8 y M9 paneles identificados en esta revisión.
- `main.js` solo asigna `aria-controls` si panel.id existe; los paneles sin ID no tienen relación programática de control. El script `navigation.js` sí asigna IDs a los botones accordion para TOC, pero no al panel.
- Acción: asignar IDs únicos estables a paneles faltantes y asociar `aria-controls`; revisar consistencia de `aria-expanded`, navegación y hash.
- Sin cambios HTML/JS; análisis estático.


### MAN-UX-AUD-023 — tablas y contenido tabular
- Se localizaron 2 tablas HTML en los módulos: M1 (control de versiones, cuatro columnas) y M8 (diagnóstico, dos columnas). Ambas contienen `thead`/`th` y `tbody`/`td`, por lo que la semántica tabular básica está presente.
- El CSS global define ancho 100%, border-collapse, padding y font-size, pero no wrapper de scroll horizontal ni estrategia de transformación móvil. La tabla de M1 (4 columnas) tiene riesgo de overflow o celdas comprimidas en móvil; M8, aunque más corta, también debe comprobarse.
- M8 tiene solo dos pares de falla/acción, brecha de cobertura diagnóstica ya registrada en auditorías de contenido; este hallazgo confirma el formato tabular, no su suficiencia.
- Acción: probar viewport/zoom; wrapper con overflow-x o presentación responsive que preserve asociaciones fila/columna y encabezados.
- Sin cambios HTML/CSS.


### MAN-UX-AUD-024 — consistencia interna de la matriz de trazabilidad
- Se inspeccionaron IDs de filas de la matriz: 273 filas/tablas extraídas por patrón; cinco rangos de Parte VII (367–464, 465–481, 806–829, 830–855 y 856–880) aparecen duplicados en dos bloques. Estos rangos se reutilizan como resumen/actualización y podrían ser referencias deliberadas, pero no se indica claramente que sean duplicados de consolidación.
- La matriz contiene múltiples bloques de ampliación que recapitulan rangos previos (p. ej. tabla inicial, ampliación de Parte VII, actualización C y actualización D); puede dificultar localizar el estado vigente y ver el alcance sin duplicar.
- Acción: conservar evidencia histórica, pero separar matriz consolidada única de notas de auditoría/actualizaciones; definir estado actual, última revisión, evidencia y bloqueos por ID; no borrar historia.
- Se registra como mejora documental, no discrepancia de contenido técnico.


### MAN-UX-AUD-025 — disponibilidad de fuentes binarias para cotejo final
- Se intentó recuperar contenido de los DOCX fuente Partes II–VI desde la rama GitHub mediante fetch_file. Los resultados de los archivos DOCX devolvieron contenido textual vacío (aunque SHA y URL están disponibles); el conector no expone su contenido binario como texto.
- Las búsquedas en la biblioteca de archivos no localizaron los DOCX/PDF fuente originales; devolvieron presentaciones de capacitación, que no sustituyen el manual fuente.
- Por tanto, las revisiones anteriores se basan en extractos, páginas/recortes, transcripciones y hallazgos registrados que sí estuvieron accesibles, y no acreditan un cotejo visual/textual exhaustivo de cada figura, tabla y página de los fragmentos DOCX II–VI en esta sesión.
- **Bloqueo para cierre de auditoría completa:** obtener versiones accesibles de las fuentes (PDF legible/convertido, DOCX materializado o extracción de texto/figuras) y continuar cotejo página por página. No inventar equivalencias ni marcar filas como verificadas sin evidencia.
- No se modificó fuente ni contenido web.


### MAN-UX-AUD-026 — Accesibilidad del panel lateral como diálogo móvil
- El menú móvil se presenta como panel fijo con fondo oscurecido y captura de foco mediante un trap manual, pero no declara semántica de diálogo (`role=dialog`/`aria-modal`) ni una relación accesible explícita entre el overlay y el panel. La experiencia se comporta modal visualmente; validar su anunciación y navegación por lector de pantalla.
- El trap manual se limita a enlaces, botones y tabindex positivo/neutral; verificar también controles y elementos interactivos adicionales que puedan incorporarse. El foco se mueve al primer enlace al abrir y se restaura al cerrar con botón/Escape, pero el cierre por overlay/click fuera no restaura foco.
- Acción: evaluar una semántica modal accesible apropiada, mantener cierre/Escape y foco, y comprobar teclado, lector de pantalla y desktop. No se editó código.

### MAN-UX-AUD-027 — Preferencia de movimiento y scroll
- Confirmado en lectura directa de `navigation.js` y `main.js`: navegación por hash y `openSection` llaman `scrollIntoView({behavior:'smooth'})`; CSS `prefers-reduced-motion` solo neutraliza smooth-scroll CSS y no las opciones explícitas JS.
- Acción: centralizar scroll y respetar `prefers-reduced-motion: reduce` tanto en hash como `openSection`; validar comportamiento. Sin cambios.


### MAN-UX-AUD-028 — enlace para saltar al contenido
- Revisión estática de M1–M10: los diez módulos cuentan con `<main>`, navegación y footer, pero no se detectó enlace de salto (skip link) al contenido principal. Esto obliga a usuarios de teclado/lector a atravesar navegación repetida en cada página.
- Acción: añadir enlace visible al recibir foco (p. ej. «Saltar al contenido») con destino estable al `main`, comprobar foco y scroll, sin romper el layout. No se modificó HTML/CSS.


### MAN-UX-AUD-029 — botón de navegación móvil y actualización del contenido
- Inspección directa de `navigation.js`: en páginas de módulo, `updateToggleState()` sustituye `toggle.textContent` al abrir/cerrar. El botón no contiene SVG en esas páginas, por lo que actualmente cambia a texto «✕ Cerrar contenido»/«☰ Contenido», no preserva iconografía como en la portada (donde la función retorna antes de modificar contenido). No se confirmó fallo funcional, pero existe inconsistencia visual/semántica entre portada y módulos.
- También `aria-expanded` se inicializa false por HTML y el sidebar se configura `aria-hidden` según viewport; en escritorio el botón está oculto y `aria-expanded` puede permanecer false aunque sidebar no esté oculto. Revisar estados y markup compartido.
- Acción: unificar botón con icono SVG/elemento persistente y estado accesible sincronizado; evitar reemplazar contenido del control. Sin cambios de código.


### MAN-UX-AUD-030 — procesamiento de imágenes por script
- Se revisó `assets/js/image-layout.js`: agrupa contenedores de imágenes consecutivos en secuencias y alterna float izquierda/derecha para contenedores aislados. La agrupación se basa en los hijos directos `.img-container` de `.panel`/`.text-block`; elementos intercalados (texto, captions u otros bloques) interrumpen agrupación y la alternancia se reinicia por parent.
- No se determinó un fallo concreto en código mediante análisis estático. Riesgo de orden de lectura/visual y flotación por contenido no agrupado; comprobar con DOM y viewport, incluidos paneles que se abren/cerran.
- Acción: revisar orden visual y de lectura, captions/figuras y limpieza de floats; no editar aún.


### MAN-UX-AUD-031 — omisión del paso «Asegurar el área de trabajo» en M3
- **Archivo afectado:** `modulos/modulo3.html`, sección «7. Protocolo de Inspección y Recepción del Vehículo».
- **Fuente cotejada:** `Modulo 1.pdf`, página impresa 25 (página 5 del archivo consultado), apartado «3. Asegurar el área de trabajo» y su infografía.
- **Hallazgo:** la fuente establece cinco verificaciones previas: vehículo correctamente estacionado; puertas con apertura completa; ausencia de tránsito de personas en el área; vehículo sin trabajos simultáneos de reparación, lavado o instalación de accesorios; y capacidad de encendido. M3 contempla disponibilidad del vehículo, autorización para moverlo y precauciones de transmisión/freno, pero no presenta este paso ni el conjunto de verificaciones como control previo de seguridad.
- **Impacto:** el flujo web no transmite de forma explícita las condiciones del área antes de iniciar la inspección. La omisión puede dejar sin verificar el espacio de trabajo, el acceso a puertas y la interferencia de otras actividades.
- **Acción requerida:** incorporar el paso en el lugar correspondiente del flujo, conservando las cinco verificaciones y la infografía/figura de la fuente; cotejar su ubicación y redacción con la secuencia completa antes de editar.
- **Estado:** hallazgo documental confirmado; sin cambios en HTML/CSS/JS. La fuente DOCX Parte III sigue sin poder leerse mediante GitHub, por lo que este cotejo se limita al PDF auxiliar disponible.


### MAN-UX-AUD-032 — cobertura incompleta de inspección visual interior en M3
- **Archivo afectado:** `modulos/modulo3.html`, sección «Protocolo de Inspección y Recepción del Vehículo».
- **Fuente cotejada:** `Modulo 1.pdf`, página impresa 26 (página 6 del archivo), apartado «4. Protocolo de inspección visual interior del vehículo» e infografía.
- **Hallazgo:** la fuente define una inspección visual previa que incluye ocho componentes (tablero de instrumentos, paneles/cubiertas, empaques de puertas, asientos y alfombrado, consola/revestimientos, tapicería del techo, palanca de cambios y parabrisas interior); además exige revisar pertenencias visibles del cliente y documentar toda anomalía, daño o faltante en la orden con evidencia fotográfica. M3 contiene una revisión física posterior de plásticos, parabrisas, tapizados/alfombras y herramientas, pero no reproduce el alcance completo ni el control de pertenencias y evidencia fotográfica de esta inspección inicial.
- **Impacto:** la recepción puede quedar sin un registro sistemático de componentes interiores, objetos del cliente y evidencia de condiciones preexistentes antes de intervenir.
- **Acción requerida:** separar la inspección visual inicial de la inspección física posterior, incluir los componentes/objetos indicados y hacer explícito el registro fotográfico de anomalías en la orden de trabajo; conservar la relación con la fuente visual.
- **Estado:** omisión documental confirmada por texto e imagen; sin cambios HTML/CSS/JS. Cotejo limitado al PDF auxiliar disponible; DOCX Parte III aún inaccesible desde GitHub.


### MAN-UX-AUD-033 — inspección exterior del vehículo incompleta en M3
- **Archivo afectado:** `modulos/modulo3.html`, apartado «Inspección Física del Exterior del Vehículo».
- **Fuente cotejada:** `Modulo 1.pdf`, página impresa 31 (página 11 del archivo), sección 10.2 e infografía.
- **Hallazgo:** el texto de M3 menciona carrocería, faros delanteros/traseros, retrovisores, insignias y llantas/repuesto. La fuente visual amplía la inspección a parabrisas delantero y trasero, VIN, defensas, guardafangos, copas, esquinas del vehículo, paneles de carrocería y sus rayones/golpes, además de luces de freno y reversa. Estos puntos no aparecen como verificaciones explícitas en el texto actual de M3.
- **Impacto:** el técnico puede realizar una inspección exterior parcial y dejar sin registrar daños o componentes que la fuente considera relevantes antes de la instalación.
- **Acción requerida:** completar la lista de verificación exterior según los elementos identificados en la fuente, separar identidad/VIN de condición física cuando corresponda y asociar el registro de hallazgos a la orden de trabajo.
- **Estado:** discrepancia de cobertura confirmada por texto e infografía; sin cambios HTML/CSS/JS. Cotejo limitado al PDF auxiliar; DOCX Parte III aún inaccesible.


### MAN-UX-AUD-034 — omisión completa de higiene y limpieza del vehículo
- **Alcance:** módulos M1–M10; la secuencia fuente corresponde al cierre de «Consideraciones pre-instalación» en el bloque revisado de M3.
- **Fuente cotejada:** `Modulo 1.pdf`, página impresa 37 (página 17 del archivo), apartado «4.4 Higiene y Limpieza Durante y Después de la Instalación».
- **Hallazgo:** la fuente establece medidas durante el trabajo (manos limpias/guantes, protectores de superficies, herramientas organizadas, no apoyar tornillos o clips sobre el vehículo, no consumir alimentos/bebidas y retirar residuos) y una revisión final de limpieza (retirar residuos y herramientas, limpiar huellas/suciedad, revisar tablero/puertas/asientos/alfombras/consola/paneles desmontados, retirar adhesivos y devolver superficies en condiciones similares). La búsqueda literal y contextual de los diez módulos no encontró este apartado ni sus medidas equivalentes.
- **Impacto:** el manual web omite un protocolo de cuidado y entrega del vehículo que forma parte de la calidad del servicio y prevención de daños/suciedad.
- **Acción requerida:** incorporar el apartado completo en la secuencia adecuada, diferenciando limpieza durante la instalación y limpieza antes de la entrega; preservar advertencias sobre productos adecuados para cada superficie.
- **Estado:** omisión confirmada por comparación de fuente y búsqueda en M1–M10; sin cambios HTML/CSS/JS. Cotejo limitado al PDF auxiliar; DOCX Parte III sigue inaccesible.


### MAN-UX-AUD-035 — reglas repetidas para el título principal de portada
- **Archivos afectados:** `assets/css/style.css` (declaraciones en las líneas 53–65 y 97–102) e `index.html` (H1 de portada).
- **Hallazgo:** el título `.cover-copy h1` y el subtítulo reciben reglas en más de un bloque; existen valores previos de anchura/tamaño/alineación y después reglas globales y media queries que los vuelven a definir. La cascada final declara `text-align:center`, `max-width:none` y `margin:0 auto`; el HTML separa «Manual de capacitación» y «Técnica» con salto de línea y `span`. Por inspección estática, la regla final mantiene el centrado en el rango general y el breakpoint móvil modifica el tamaño, pero las declaraciones repetidas dificultan mantener y verificar la presentación.
- **Impacto:** riesgo de regresión al editar estilos de portada y dificultad para identificar qué regla controla cada viewport. No se confirma un defecto visual mediante análisis estático.
- **Acción requerida:** consolidar en una sola regla base y ajustes responsive mínimos, conservando el eje central de ambas líneas; validar escritorio, tablet y móvil con navegador y capturas antes de cerrar MAN-UX-011.
- **Estado:** observación estática confirmada; no se modificó CSS/HTML. Validación visual real pendiente.


### MAN-UX-AUD-036 — advertencia incompleta al revisar funciones eléctricas
- **Archivo afectado:** `modulos/modulo3.html`, apartado «Verificación de Funciones Eléctricas».
- **Fuente cotejada:** `Modulo 1.pdf`, página impresa 28 (página 8 del archivo), advertencia bajo la ilustración de funciones del habitáculo.
- **Hallazgo:** la fuente indica revisar cada componente eléctrico, reportar el estado al cliente, a un superior o al encargado, y registrarlo en la orden de trabajo. El texto de M3 conserva la revisión y el registro en la orden, pero omite explícitamente la comunicación del resultado a las personas responsables.
- **Impacto:** el procedimiento no establece el paso de comunicar al cliente o responsable los componentes eléctricos que ya presentan fallas antes de iniciar la instalación.
- **Acción requerida:** restituir la instrucción de reportar los hallazgos al cliente, superior o encargado, además de documentarlos en la orden. Mantener la advertencia vinculada a la ilustración de controles del vehículo.
- **Estado:** diferencia textual confirmada; sin cambios HTML/CSS/JS. La ilustración de funciones eléctricas sí está incluida en M3 mediante las imágenes correspondientes, por lo que no se registra como imagen faltante.


### MAN-UX-AUD-037 — salto en la numeración de subsecciones de inspección interior
- **Archivo afectado:** `modulos/modulo3.html`, apartado «7. Inspección Física del Interior del Vehículo».
- **Fuente cotejada:** `Modulo 1.pdf`, página impresa 30 (página 10 del archivo), secciones 9.1 y 9.2.
- **Hallazgo:** M3 presenta «I. Condiciones Generales del Interior» y luego «III. Revisión de Herramientas», sin subsección II. La fuente organiza el contenido como 9.1 Condiciones Generales del Interior y 9.2 Revisión de Herramientas. No existe en el bloque fuente una segunda subsección intermedia que justifique el salto romano.
- **Impacto:** la numeración transmite la impresión de que falta contenido y dificulta referenciar el procedimiento durante la capacitación.
- **Acción requerida:** corregir «III» por «II» o normalizar las subsecciones con una numeración coherente, tras comprobar que no exista una subsección II en otra parte del módulo.
- **Estado:** error estructural confirmado por inspección del bloque completo de M3 y cotejo con la fuente; sin cambios funcionales.


### MAN-UX-AUD-038 — orden incorrecto de subsecciones en prevención de accidentes (M5)
- **Ubicación:** `modulos/modulo5.html`, acordeones consecutivos alrededor de las líneas 150–177.
- **Hallazgo:** el acordeón «9. Prevención de Accidentes» aparece antes de «8.1. Prevención de Cortocircuito y Manejo de Herramientas». La secuencia visible retrocede de 9 a 8.1 y mezcla un nivel de sección con un subapartado posterior.
- **Impacto:** la numeración dificulta seguir el orden del procedimiento y puede generar referencias incorrectas durante la capacitación.
- **Acción requerida:** revisar la jerarquía y el orden de los acordeones; ubicar 8.1 dentro de la sección 8 correspondiente o renumerar según la estructura final, verificando también el índice generado.
- **Estado:** confirmado por inspección estática del HTML; no se modificó código funcional ni se realizó prueba de navegador.


### MAN-UX-AUD — revisión cruzada M4–M10 (sin nuevo hallazgo)
- Se releyeron los bloques visibles de M4, M6, M7, M8, M9 y M10, incluidos títulos de acordeones, jerarquía de encabezados, contenido textual, cantidad de imágenes y atributos `alt`.
- Se reconfirmaron hallazgos ya registrados: M4 pinout GV300 y secuencia 10→12→13→20; M6 estructura breve y paneles sin ID; M7 contradicción 85/86 y paneles sin ID; M8 diagnóstico reducido a dos pares falla/acción; M9 advertencia HV/caso de parabrisas térmico sin procedimiento completo; M10 notas de fabricante sin referencia OEM específica.
- No se duplican hallazgos ya existentes ni se asigna un nuevo ID. La revisión es estática; no sustituye cotejo documental ni pruebas en navegador.
- **Siguiente:** resolver la extracción verificable de DOCX Partes II–VII y continuar la matriz de cobertura de cada módulo contra la fuente aprobada.

### MAN-UX-AUD-039 — rutas de imágenes de presentaciones y regresión Chromium
- **Archivos:** `presentaciones/Capacitacion_Tecnica_GPS.html` y `presentaciones/Plantilla.html`.
- Las rutas de las 13 imágenes ya estaban corregidas a `../assets/images/` (11 en Capacitación, 2 en Plantilla); los 13 recursos existen en `assets/images/`.
- Se amplió `scripts/qa/visual-manual.cjs` con cuatro ejecuciones Chromium: ambas páginas a 390 y 1366 px; se validó HTTP 200, conteo esperado, carga real, alt y ausencia de overflow.
- **QA:** run 47108360094 SUCCESS, 67 ejecuciones/0 fallos; axe-core y navegación/teclado SUCCESS. Pages run 47108357506 SUCCESS.
- **Capturas:** artefacto 15719253558; páginas móviles y escritorio inspeccionadas. 11/11 y 2/2 imágenes cargadas, 0 rotas, 0 alt ausentes, sin overflow.
- **Estado:** COMPLETADA. No se alteraron las rutas ni el contenido de las presentaciones.


### MAN-UX-AUD-040 — glosario M1 (hallazgo histórico no aplicable a la versión actual)
- La auditoría histórica describía saltos de numeración, número 17 duplicado y errata «aLTErnativo» en un acordeón de glosario.
- Revisión del HTML actual `modulos/modulo1.html`: no existe el acordeón «3. Glosario de Términos y Conceptos Claves» ni una entrada «LBS» con esa errata. La estructura actual del módulo comprende Introducción/Presaberes, Fundamentos de Electrónica Vehicular y Conocimientos/Habilidades.
- **Decisión:** hallazgo SUPERSEDED por la reorganización del M1. No se vuelve a introducir un glosario ni se reescriben definiciones sin una fuente vigente y aprobación editorial.
- No se modificó HTML productivo.

### MAN-CP-UX-AUD-049 — consolidación de prioridades y dependencias
- Fecha: 2026-12-01. Prioridades, dependencias, lotes y criterios de aceptación consolidados en `documentos/gestion/Consolidacion_prioridades_UX.md`.
- P0 seguridad/exactitud; P1 fuentes y UX funcional; P2 editorial/recursos; P3 refinamiento visual.
- DOCX II–VII sin lectura íntegra verificable y navegador no ejecutado. Auditoría abierta; sin cambios funcionales.


### MAN-SRC-M1-001 — discrepancias y riesgos de interpretación en el Módulo 1
**Fuente inspeccionada:** Library `Modulo 1.pdf`, páginas PDF 7–17 (paginación impresa 27–37); contraste con presentaciones del Módulo 1.

1. **Secuencia Smart Key contradictoria (p. 27):** el texto principal indica presionar una vez el botón de arranque con freno/embrague; el diagrama del mismo procedimiento indica presionarlo dos veces. No unificar ni elegir una variante sin confirmar el procedimiento OEM y el estado de encendido que se pretende comprobar.
2. **Posición de transmisión ambigua (p. 27):** se solicita verificar posición neutral y movimiento lateral libre de la palanca; para transmisión automática se exige Parking (P). La instrucción debe separarse claramente por tipo de transmisión y revisarse por seguridad antes de publicar.
3. **Uso del probador de línea como estimación de voltaje (p. 34):** el brillo se presenta como indicio de voltaje menor/mayor y base para seleccionar relé. Esto no constituye una medición cuantitativa ni debe presentarse como sustituto de un instrumento adecuado o del procedimiento del fabricante. Requiere revisión técnica/OEM.
4. **Numeración incompleta (p. 31):** aparece el encabezado 10.2 sin que en el fragmento inspeccionado aparezca 10.1. Verificar si falta contenido o si la numeración debe corregirse tras cotejo del documento fuente.
5. **Consistencia de la secuencia de ignición (p. 27):** el párrafo introductorio habla de colocar llave en ignición y luego arrancar; el diagrama usa una secuencia específica de cuatro pasos y la indicación Smart Key difiere. Requiere aclaración editorial basada en el procedimiento correcto.

**Cotejo con presentaciones:** las presentaciones de protocolo/recepción mantienen correspondencia temática con los apartados de orden de trabajo, inspección interior/exterior y comunicación (págs. impresas 21–32). La presentación preinstalación resume voltaje, baterías, relé y tipos de cables; se debe conservar la discrepancia del probador de línea como hallazgo, no convertir el resumen en validación técnica.

**Estado:** hallazgos registrados; no corregidos en la fuente ni en el manual web. Los puntos 1–3 son bloqueantes para publicación técnica hasta revisión OEM/experta. No se ejecutó validación visual de figuras en esta pasada.


### MAN-SRC-M1-002 — hallazgos adicionales del cotejo visual de páginas 29–37
**Fuente:** Library `Modulo 1.pdf`, páginas PDF 9–17 (paginación impresa 29–37); se inspeccionaron imágenes renderizadas de las páginas 27–37.

1. **Jerarquía incorrecta del apartado 4.4 (p. 37):** “Higiene y Limpieza Durante y Después de la Instalación” está numerado como subapartado de “4. Tipos de Cables en los arneses eléctricos de los vehículos”. El contenido no pertenece a esa clasificación. Requiere reorganización estructural y renumeración coordinada con las secciones posteriores.
2. **Numeración 10.2 confirmada visualmente (p. 31):** el encabezado de inspección exterior pasa directamente a 10.2, sin 10.1 visible. Cotejar contra el original editable para determinar si falta contenido o solo el número.
3. **Diagrama de encendido confirma discrepancia (p. 27):** la imagen del paso 4 dice dos pulsaciones del botón push-start; el párrafo debajo indica una pulsación. La presentación de recepción resume la secuencia sin resolver el número de pulsaciones. Hallazgo técnico bloqueante, pendiente OEM.
4. **Instrumentación/voltaje (p. 34):** la imagen del tacómetro muestra un indicador de voltaje y el texto lo describe como lectura precisa; en el mismo bloque se recomienda inferir voltaje por brillo del probador de línea. Separar medición cuantitativa de observación luminosa no cuantitativa. Revisión técnica pendiente.
5. **Advertencia de cables SRS y conectores amarillos (p. 36):** se verificó visualmente la advertencia sobre conectores amarillos y cables trenzados. Mantener como advertencia preventiva, pero evitar convertir el color en criterio universal; confirmar terminología y excepciones con documentación OEM.
6. **Correspondencia visual:** las páginas 29–32 muestran controles de funciones, interior/exterior y comunicación; las páginas 33–37 muestran baterías, voltaje, relé, tipos de cable e higiene. No se detectó ausencia total de ilustraciones principales, pero no se validaron resolución de origen, derechos/licencias ni correspondencia por modelo.

**Estado:** cotejo visual de páginas 27–37 realizado. Hallazgos registrados, no corregidos. Bloqueantes técnicos: Smart Key, posición de transmisión, voltaje/probador y advertencias SRS. Editoriales: 10.2 sin 10.1 visible y 4.4 mal jerarquizado.


### MAN-SRC-M1-003 — cotejo fuente PDF frente a módulo web 3
**Archivos:** Library `Modulo 1.pdf`, páginas impresas 27–37; repositorio `modulos/modulo3.html`, líneas aproximadas 175–305.

1. **Cobertura incompleta de consideraciones preinstalación:** la fuente PDF inicia “VI. CONSIDERACIONES PRE-INSTALACIÓN” en la página impresa 32 y desarrolla identificación de voltaje, baterías, medición en cabina, selección de relé, tipos de cables y advertencias hasta la página 36. El módulo web 3 termina después de “10. Inicio del Procedimiento de Instalación” (línea 305) y no contiene ese bloque.
2. **Advertencia sobre batería ausente:** el PDF incluye en página 32 la nota de no recomendar desconectar la batería como procedimiento general y explica posibles efectos. No se encontró ese bloque en el módulo web 3.
3. **Detalle de Smart Key omitido:** el PDF contiene instrucciones específicas para Smart Key y una discrepancia interna entre una y dos pulsaciones. El bloque de encendido web (líneas 175–184) solo describe el procedimiento genérico con llave y no refleja la variante Smart Key.
4. **Tipos de cables y advertencias de seguridad ausentes:** las páginas 35–36 del PDF describen coaxial, fibra óptica, cables comunes, advertencias SRS y cables trenzados. No se encontró el contenido equivalente en el módulo web 3.
5. **Higiene y limpieza ausente:** el apartado 4.4 de la página 37 del PDF no tiene correspondencia en el módulo web 3.
6. **Numeración/estructura distinta:** el PDF agrupa la preparación en sección VI después del protocolo de recepción; el módulo web 3 concluye la preparación/recepción en el punto 10 y vuelve al índice. Se requiere decidir la ubicación correcta y la división entre módulos antes de incorporar contenido.

**Impacto:** posible omisión de instrucciones operativas, advertencias de seguridad y contenido formativo en la versión web. **Dependencia:** confirmar que `Modulo 1.pdf` es fuente autorizada para el bloque del módulo web 3 y determinar el mapeo editorial definitivo. **Estado:** hallazgo de auditoría; no se modificó `modulos/modulo3.html`.


### MAN-SRC-M1-004 — verificación de contenido reubicado en módulos web adyacentes
**Archivos revisados:** `modulos/modulo2.html`, `modulos/modulo4.html`, `modulos/modulo5.html` (rama de trabajo).

- **Módulo 2:** no se encontraron términos ni apartados coincidentes con consideraciones preinstalación, desconexión de batería, Smart Key, cable coaxial/fibra o higiene en la búsqueda realizada.
- **Módulo 4 (Arnés y conexiones):** contiene referencias al relé y a conexiones/arnés, pero no se encontró desarrollo de identificación de voltaje 12/24 V, verificación de baterías, coaxial/fibra, advertencia SRS ni limpieza.
- **Módulo 5 (Seguridad y herramientas):** sí contiene contenido reubicado que coincide temáticamente con la fuente PDF: advertencia sobre desconexión de batería (línea 159), identificación de coaxial/fibra y cables sensibles/SRS (aprox. líneas 215–237). Por tanto, estos temas no deben clasificarse como ausentes en todo el manual web; están ubicados en otro módulo.
- **Diferencia sustantiva sobre batería:** el módulo 5 presenta una recomendación condicionada: no desconectar como regla automática, consultar procedimiento del fabricante y aislar solo si corresponde. La fuente PDF de Módulo 1 dice que no recomienda desconectar durante la instalación y justifica mantener energizado el sistema para identificar líneas. Se requiere armonización técnica/editorial autorizada; no reemplazar una versión por otra sin decisión documentada.
- **Contenido aún sin ubicación confirmada:** no se encontró una sección equivalente de higiene/limpieza en los módulos 2, 4 o 5; tampoco un bloque explícito y completo de verificación de sistema 12/24 V y selección de relé que reproduzca el bloque PDF. El módulo 4 sí trata relés, pero no se encontró la explicación de voltaje operativo en esa pasada.

**Conclusión de auditoría:** la brecha del módulo 3 es en parte una diferencia de distribución modular, no necesariamente una omisión global. Debe resolverse el mapa de contenidos antes de mover o duplicar texto. No se modificaron archivos funcionales.


### MAN-SRC-M1-005 — búsqueda de higiene/voltaje y contenido relacionado en módulos 6–10
**Archivos revisados:** `modulos/modulo6.html` a `modulos/modulo10.html`.

- **Módulo 6:** encabezado “Desmontaje”; no se localizaron referencias a higiene/limpieza, desconexión de batería ni preinstalación/voltaje en la búsqueda.
- **Módulo 7:** “Señales y relés”; contiene secciones de alimentación +12 V, relé y referencias a coaxial/fibra óptica (aprox. líneas 242–248). El contenido de coaxial/fibra ya se localizó en M5; revisar si existe duplicación parcial y definir la fuente/ubicación principal. No se encontró una sección completa de selección de relé por sistema 12/24 V.
- **Módulo 8:** “Configuración y diagnóstico”; no se localizaron los términos de higiene/limpieza o preinstalación buscados.
- **Módulo 9:** “Casos especiales”; no se localizaron los términos de higiene/limpieza o preinstalación buscados.
- **Módulo 10:** “Fabricantes”; hay referencias a 12 V, aparentemente dentro de información de fabricante/modelo, no un procedimiento completo de verificación de voltaje/baterías.
- **Higiene/limpieza:** no se encontró un apartado equivalente en M6–M10; sumado a M2/M4/M5, permanece como posible omisión global respecto de la fuente PDF, sujeta a lectura integral y confirmación de autoridad de fuente.

**Estado:** búsqueda de términos y encabezados completada en M6–M10; no sustituye revisión línea por línea. No se modificó código.


### MAN-UX-IMG-056 — accesibilidad y existencia de imágenes en módulos 3, 4, 5 y 7
**Archivos revisados:** `modulos/modulo3.html`, `modulos/modulo4.html`, `modulos/modulo5.html`, `modulos/modulo7.html`.

- **Existencia de recursos:** se revisaron todas las referencias `img src` frente al árbol completo de la rama. M3: 22/22 existentes; M4: 16/16; M5: 27/27; M7: 7/7. No se detectaron rutas rotas en este grupo.
- **Texto alternativo ausente:** M3, líneas 281 y 284, imágenes `m1_inspeccion_de_vehiculo_21.png` y `m1_inspeccion_de_vehiculo_22.png`; M4, líneas 126, 152, 204, 219 y 228 (cinco imágenes); M7, línea 157 (una imagen). Estas imágenes requieren descripciones alternativas que expliquen su contenido o función.
- **Alt vacío en iconos de advertencia:** M3 (3), M4 (1) y M5 (2) usan `alt=""` en `warning_icon.png`; si el icono es decorativo y el texto de advertencia está presente como texto, el alt vacío es correcto y evita repetición para lectores de pantalla.
- **M5:** todas las imágenes revisadas tienen atributo alt; M5 tiene dos iconos de advertencia con alt vacío.

**Impacto:** barrera de accesibilidad para imágenes informativas sin texto alternativo. **Estado:** hallazgos de auditoría; no se modificaron recursos ni HTML.


### MAN-UX-IMG-057 — cierre del inventario estático de imágenes M1–M10
**Archivos revisados:** `modulos/modulo1.html`, `modulos/modulo2.html`, `modulos/modulo6.html`, `modulos/modulo8.html`, `modulos/modulo9.html`, `modulos/modulo10.html`.

- M1: 1 imagen, ruta existente, 0 sin atributo alt; icono warning con alt vacío.
- M2: 15 imágenes, rutas existentes, 0 sin atributo alt; 2 iconos warning con alt vacío.
- M6, M8 y M10: sin referencias img en el HTML inspeccionado.
- M9: 1 imagen, ruta existente, 0 sin atributo alt; icono warning con alt vacío.
- No se detectaron rutas de imagen rotas en los módulos revisados.
- Sumado al inventario MAN-UX-IMG-056, quedan revisados M1–M10: M3 (2), M4 (5) y M7 (1) conservan ocho imágenes informativas sin atributo alt. Los alt vacíos de iconos de advertencia se consideran decorativos si el aviso textual acompaña.

**Estado:** inventario estático completo de etiquetas img en M1–M10. No incluye validación visual en navegador, carga real de red, ni verificación de contraste/resolución.


### MAN-UX-SEM-058 — jerarquía de encabezados y anclas internas M1–M10
**Archivos:** `modulos/modulo1.html`–`modulos/modulo10.html`.

- **Jerarquía:** se detectaron saltos de nivel de encabezado en M2 (h1→h3, línea 62), M3 (h1→h3, línea 36), M4 (h1→h3, línea 38), M5 (h1→h4, línea 38), M7 (h1→h3, línea 43) y M8 (h1→h4, línea 35). Los módulos M1, M6, M9 y M10 no mostraron saltos según la comprobación estática. Revisar la jerarquía semántica considerando que el encabezado “Contenido del manual” pertenece a la navegación lateral y no necesariamente debe ser h1 del documento.
- **Anclas locales rotas:** 16 enlaces `href="#intro_manual_borrador_i"` no encuentran un elemento con ese id en su propio archivo: M2 (3), M3 (1), M4 (4), M5 (4), M7 (1), M8 (1), M9 (2). En M1 el id sí existe. Los enlaces aparecen como “Volver al Índice” y no retornan a un destino local válido en esos módulos.
- **IDs duplicados:** no se encontraron IDs duplicados en M1–M10 durante el análisis estático.
- **Limitación:** análisis regex/estático; no reemplaza pruebas de navegación con navegador ni verificación de los destinos globales.

**Impacto:** accesibilidad y navegación por teclado/lector de pantalla; experiencia de retorno al índice. **Estado:** hallazgos, sin modificaciones.


### MAN-UX-NAV-059 — verificación de enlaces a archivos entre módulos
**Archivos:** `modulos/modulo1.html`–`modulos/modulo10.html`.

- Se comprobaron los enlaces a archivos locales de cada módulo contra el árbol de la rama.
- Los diez módulos incluyen `../assets/css/style.css` y `../index.html`; ambos destinos existen.
- No se detectaron enlaces a archivos locales inexistentes en esta revisión.
- Este resultado no invalida los 16 enlaces de fragmento local sin destino registrados en MAN-UX-SEM-058; son problemas distintos.

**Estado:** verificación estática de destinos de archivo aprobada para los módulos revisados; prueba de navegador pendiente.


### MAN-UX-NAV-060 — rutas de CSS y JavaScript de módulos M1–M10
- Se verificaron los recursos declarados en etiquetas `link` y `script` de los diez módulos HTML.
- Cada módulo declara cuatro recursos relativos (CSS compartido y tres scripts); las 40 referencias apuntan a archivos existentes en el árbol de la rama.
- Recursos revisados: `assets/css/style.css`, `assets/js/main.js`, `assets/js/navigation.js` y `assets/js/image-layout.js`.
- No se detectaron referencias rotas. Esta verificación confirma existencia, no ejecución ni ausencia de errores en navegador.


### MAN-UX-JS-061 — revisión estática de acordeones y navegación global
**Archivos:** `assets/js/main.js`, `assets/js/navigation.js`, módulos HTML M1–M10.

- `main.js`: inicializa cada botón `.accordion`, agrega `aria-expanded`, `aria-controls` cuando el panel tiene id, y alterna clase/visibilidad al hacer clic. La función global `openSection(id)` aparece definida, pero no se encontró invocación en `index.html` ni en los diez módulos revisados; posible código sin uso.
- `navigation.js`: construye la tabla de contenido desde los encabezados y acordeones de los diez módulos; maneja hash, apertura del acordeón, estado activo, menú móvil, Escape, cierre al hacer clic fuera y ciclo de foco con Tab/Shift+Tab.
- El enlace de tabla de contenido asigna IDs dinámicos a los acordeones en el DOM actual y en documentos parseados de otros módulos.
- **Riesgos pendientes de prueba:** comportamiento real de carga/fetch de los diez módulos, foco al cambiar de viewport, hash al recargar, compatibilidad de `CSS.escape`, anuncios de lector de pantalla y sincronía entre scripts. No se ejecutó navegador ni pruebas automatizadas.
- No se detectó en lectura estática un fallo lógico concluyente que justifique editar estos scripts sin pruebas.

**Estado:** revisión estática; sin modificaciones.


### MAN-UX-TEST-062 — infraestructura de validación automatizada
**Alcance:** árbol del repositorio y workflow de GitHub Actions.
- No se localizó `package.json`, configuración de Playwright/Puppeteer, pruebas unitarias ni configuración HTMLHint/validator en el árbol de la rama.
- El único workflow `.github/workflows/extraccion-fuentes.yml` instala `python-docx` y `pymupdf`, extrae PDF/DOCX y publica artefactos; no ejecuta pruebas de interfaz, HTML, CSS o JavaScript.
- Por tanto, la frase “pruebas automatizadas disponibles” en el checkpoint 057 no está respaldada por infraestructura de pruebas identificada; se corrige su interpretación: las comprobaciones realizadas hasta ahora fueron estáticas y manuales mediante inspección del repositorio.
- Confirmación directa de riesgos ya registrados: `navigation.js` usa `scrollIntoView({behavior:"smooth"})` sin consultar `prefers-reduced-motion`; el cierre por clic exterior llama `closeMenu()` sin restaurar foco; el control de foco solo intercepta Tab cuando el foco está exactamente en el primer/último elemento, no constituye un diálogo modal completamente robusto.
- **Estado:** hallazgos documentados; no se modificó código. Plan de validación UX013 creado.


### MAN-UX-SEM-063 — tipo de botón y relación acordeón/panel
**Archivos:** `modulos/modulo1.html`–`modulos/modulo10.html`.
- Se identificaron 30 botones de acordeón sin atributo `type="button"` (3,4,1,4,4,3,5,1,2,3 por módulo). También los diez controles de apertura de navegación carecen de `type` explícito.
- Actualmente no se localizó un formulario que envuelva esos controles; por ello no se demuestra un envío accidental en el estado actual. Sin embargo, el comportamiento predeterminado HTML es `submit` si un botón queda dentro de un formulario en una modificación futura. Hallazgo preventivo de prioridad baja/media.
- Confirmación corregida de IDs de panel: M6 (3), M7 (3) y M10 (3) tienen paneles sin ID. M1–M5 y M8–M9 tienen ID en todos los paneles revisados. La comprobación anterior de MAN-UX-SEM-058 no detectaba todos los tipos de etiqueta de panel; esta inspección amplia confirma el hallazgo previo MAN-CP-UX-AUD-022.
- En los paneles sin ID, `main.js` no asigna `aria-controls` porque solo lo configura cuando `panel.id` existe. Deben asignarse IDs estables y únicos y comprobar relación control/panel.
- No se modificó HTML/JS; validación estática únicamente.


### MAN-UX-CI-064 — estado de validación CI de la rama
- Se consultó el estado combinado del commit de auditoría `59db77d1f9e60e8d6768157307fee393c14c3b6c`: no hay status checks asociados.
- Se consultaron ejecuciones de workflow asociadas al commit: no se devolvieron ejecuciones.
- Esto es consistente con la configuración localizada: el workflow existente se dispara manualmente o cuando se modifica el propio YAML, no por cambios HTML/CSS/JS/documentación ordinaria.
- **Resultado:** no hay evidencia de CI ejecutado para esta rama/commit. No interpretar la ausencia de checks como aprobación. No se realizaron cambios funcionales.


### MAN-SRC-065 — recuperación de presentaciones fuente del Módulo 1
**Fuentes localizadas en Library:**
- `Modulo1_Presentacion_1_Protocolo_y_Orden.pptx` (1,672,743 bytes).
- `Modulo1_Presentacion_2_Recepcion_e_Inspeccion.pptx` (8,811,538 bytes).
- `Modulo1_Presentacion_3_Pre_Instalacion.pptx` (4,136,556 bytes).
- `Modulo 1.pdf` (6,494,549 bytes).

**Resultado de lectura:** los extractos recuperados de las presentaciones corroboran contenido complementario para Módulo 1: secuencia de recepción e inspección (11 pasos), comprobación del área de trabajo, inspección interior/exterior, registro de pertenencias/daños, batería y configuraciones serie/paralelo, identificación 12/24 V, selección de relé y tipos de cable. La presentación 3 explicita la postura de no desconectar batería como procedimiento general; el tema sigue sujeto a validación técnica antes de editar.

**Límite:** las búsquedas de Library dirigidas a módulos/partes II–VII devolvieron únicamente estos tres PPTX del Módulo 1 y el PDF del Módulo 1; no se localizaron fuentes equivalentes de los módulos restantes. La lectura PPTX disponible fue por fragmentos indexados, no inspección visual completa de todas las diapositivas.

**Estado:** recuperación parcial mejorada para Módulo 1; bloqueo de fuentes II–VII continúa. No se modificó contenido del manual.


### MAN-SRC-066 — corrección del cotejo de preinstalación y recepción en M3
**Revisión directa ampliada:** `modulos/modulo3.html` líneas 175–207 y 211–234, 238–306; fuentes `Modulo1_Presentacion_2_Recepcion_e_Inspeccion.pptx`, `Modulo1_Presentacion_3_Pre_Instalacion.pptx` y `Modulo 1.pdf`.

- **Corrección de MAN-SRC-M1-003 / MAN-CP-UX-AUD-053:** el módulo web 3 SÍ contiene el bloque de preinstalación en líneas 184–207: identificación de 12/24 V, inspección de baterías en serie/paralelo, verificación de voltaje en cabina y selección del relé. La conclusión previa de que ese bloque no estaba en M3 fue incorrecta y queda sustituida por este registro.
- M3 también incluye verificación de testigos y funciones eléctricas (líneas 211–234), inspección interior/exterior y comunicación al cliente (238–306). La presentación 2 contiene una secuencia de 11 pasos y detalla funciones que en M3 se representan en parte mediante imágenes; verificar si la explicación textual cubre el nivel de detalle requerido, no asumir ausencia total.
- La advertencia de batería y la identificación de coaxial/fibra/cables sensibles se localizan en M5; M7 contiene además advertencias de cables de comunicación. Debe evaluarse consistencia y duplicación, no trasladar contenido automáticamente.
- No se encontró aún una sección explícita de higiene/limpieza en M3 ni en M2/M4–M10 revisados; se mantiene como posible omisión global, pendiente búsqueda integral.
- **Riesgos técnicos no resueltos:** la fuente y M3 presentan el brillo del probador de línea como indicio de voltaje (M3 línea 201); requiere revisión técnica antes de mantenerlo como método de selección. La discrepancia Smart Key de la fuente sigue pendiente de resolver.

**Estado:** rectificación documental; no se modificó HTML. La trazabilidad de la corrección se conserva sin borrar hallazgos previos.


### MAN-SRC-067 — detalle de inspección interior y secuencia de encendido
**Fuentes:** `Modulo1_Presentacion_2_Recepcion_e_Inspeccion.pptx`, diapositivas 6–8; `Modulo 1.pdf`, páginas impresas 26–29; `modulos/modulo3.html`, líneas 174–178 y 238–248.

- **Inspección interior parcial:** la presentación 2 enumera tablero, paneles/cubiertas, empaques de puertas, asientos/alfombrado, consola central, tapicería del techo, palanca de cambios y parabrisas interior. M3 líneas 242–248 menciona plásticos/paneles, parabrisas, asientos/tapizados, kit de herramientas y repuesto, pero no explicita todos los componentes enumerados (en especial empaques de puertas, tapicería del techo y palanca de cambios). El bloque requiere completar la lista y no asumir que las fotografías sustituyen instrucciones textuales.
- **Posición de transmisión:** M3 línea 174 indica neutral en vehículos mecánicos, pero no explicita posición P para automáticos. La presentación 2 diapositiva 8 pide neutral o P. Confirmar el procedimiento seguro y ajustar la instrucción según transmisión; no dejar la condición ambigua.
- **Smart Key:** la fuente PDF mantiene discrepancia entre párrafo y diagrama sobre una/dos pulsaciones. La presentación 2 recuperada no resuelve esa contradicción. Mantener bloqueado hasta fuente OEM o revisión experta.
- **Testigos/funciones/exterior:** M3 sí incorpora el listado visual de testigos y funciones eléctricas y el resumen de inspección exterior; no se clasifican como ausentes.

**Impacto:** omisión de puntos de inspección interior y posible ambigüedad operativa en selección de posición de transmisión. **Estado:** auditoría; no se modificó M3.


### MAN-SRC-068 — cobertura de higiene y limpieza frente a fuente PPTX
**Fuente:** `Modulo1_Presentacion_3_Pre_Instalacion.pptx`, diapositivas 11–12; destino revisado: módulos web M1–M10.
- La fuente detalla higiene durante la instalación: manos limpias/guantes, protectores para asientos/alfombras/paneles, herramientas organizadas, no colocar tornillos/clips/conectores sobre superficies del vehículo, no consumir alimentos/bebidas, retirar residuos de cable/cinta/plástico/termocontráctil/empaques; y limpieza/inspección final antes de entregar el vehículo.
- Búsqueda de términos y variantes en M1–M10: solo se encontró una mención aislada a guantes en M5; no se localizó el procedimiento completo de higiene ni la lista de limpieza/entrega final.
- **Conclusión:** posible omisión de contenido formativo de higiene y limpieza en la versión web. La búsqueda estática por términos no sustituye lectura integral; ampliar búsqueda de sinónimos/figuras y confirmar destino editorial antes de implementar.
- No se modificó HTML.


### MAN-SRC-069 — armonización de preinstalación, cables sensibles y limpieza
**Fuentes:** `Modulo1_Presentacion_3_Pre_Instalacion.pptx`, diapositivas 4–12 y extractos de `Modulo 1.pdf`; destinos `modulos/modulo3.html`, `modulos/modulo5.html`, `modulos/modulo7.html`.

- **Cobertura confirmada:** M3 ya incluye voltaje 12/24 V, configuración serie/paralelo, comprobaciones en cabina y selección de relé. No duplicar este bloque ni clasificarlo como ausente.
- **Diferencia de batería:** la presentación usa «NO DESCONECTAR LA BATERÍA COMO PROCEDIMIENTO GENERAL»; M5 explica que la desconexión no debe aplicarse automáticamente y que se debe seguir el procedimiento del fabricante, aislando cuando el procedimiento lo exija. La versión M5 es más condicional; requiere revisión del responsable técnico para armonizar el mensaje sin recomendar mediciones energizadas en circuitos que deban aislarse.
- **Probador de línea:** PPTX describe la intensidad luminosa como referencia; M3 la vincula a voltaje inferior/superior. Esa relación no debe presentarse como lectura calibrada ni sustituir un multímetro. Validación técnica requerida.
- **Cables sensibles:** M5 describe coaxial/fibra/cables comunes y señales visuales de precaución. M7 incluye contenido de identificación avanzada y señales, generando solapamiento. Mantener ambos solo si se separa claramente la finalidad preventiva de M5 y el procedimiento de identificación de M7.
- **Instrucción de riesgo:** M7 propone cortar un cable sospechoso e intentar arrancar para confirmar ignición. Se clasifica como bloqueante para publicación hasta revisión técnica/OEM; no ejecutar como prueba general. Otras recomendaciones sobre Push Start y señales deben verificarse por modelo.
- **Higiene:** M5 contempla organización y almacenamiento de piezas, pero no reproduce la higiene completa y la limpieza final de la fuente. Revisar la frase de colocar piezas en el asiento trasero para distinguir piezas grandes/ensamblajes de tornillos, clips y conectores sueltos, que no deben dejarse sobre superficies del vehículo.

**Impacto:** riesgo de instrucción eléctrica ambigua, duplicación de contenido y ausencia de criterios de entrega limpia. **Estado:** auditoría; no se modificó HTML. PPTX consultado por texto indexado, no por inspección visual completa.


### MAN-UX-TEST-070 — resultados estáticos UX013-A/B
**Alcance:** `index.html`, `modulos/modulo1.html`–`modulo10.html`, `assets/js/main.js`, `assets/js/navigation.js`, `assets/js/image-layout.js`, `assets/css/style.css`.

| Comprobación | Resultado | Límite |
|---|---|---|
| IDs duplicados | 0 detectados en los once HTML | Búsqueda estática de atributos id |
| Imágenes M1–M10 | 89 referencias; 8 sin alt informativo (M3:2, M4:5, M7:1) | No confirma carga ni adecuación visual |
| Botones sin type | 30 acordeones | Revisión estática; no hay form contenedor localizado previamente |
| Hash local | 16 referencias sin destino local | No prueba rutas globales ni navegación en navegador |
| Jerarquía de headings | Saltos en M2, M3, M4, M5, M7 y M8 | Revisión de etiquetas h1–h6; no evaluación de lector de pantalla |
| Sintaxis JS | 3 scripts compilan sin error mediante `new Function` | No ejecuta scripts ni detecta fallos de runtime |
| CSS | Llaves balanceadas | No equivale a parseo/validación CSS |

**Conclusión:** no se encontraron IDs duplicados ni errores sintácticos en los tres scripts. Persisten hallazgos semánticos y de navegación. La fase no se considera validación HTML5 ni aceptación UX; no se ejecutaron navegador, pruebas táctiles, responsive, lector de pantalla ni validación de consola. Sin cambios en código.


### MAN-UX-TEST-071 — revisión estática responsive/foco
- `style.css`: breakpoints 700, 760, 850 y 851–1100 px; layout lateral en escritorio y panel fijo en móvil <=850 px. Imágenes limitadas a ancho del contenedor. Las tablas tienen ancho 100 %, sin regla explícita localizada de overflow-x.
- `style.css` define reduced-motion para scroll CSS/transiciones; `navigation.js` usa `scrollIntoView` con `behavior:"smooth"` explícito, por lo que la preferencia no queda respetada de forma garantizada.
- `navigation.js`: Escape y toggle cierran restaurando foco; click exterior y selección de enlace cierran sin hacerlo. El trap de Tab se limita a los extremos de la lista y no valida foco que escape por otras rutas.
- **Impacto:** potencial incumplimiento de preferencia de movimiento, pérdida de contexto de teclado al cerrar por exterior/enlace y posible desbordamiento de tablas en pantallas estrechas.
- **Estado:** hallazgos estáticos confirmados; sin cambios. Pruebas reales responsive/teclado/lector de pantalla pendientes.


### MAN-UX-IMG-072 — correspondencia visual de figuras preinstalación
**Fuentes visuales inspeccionadas:** PPTX diapositivas 4–12 y PDF impreso pp. 35–37 (PDF pp. 15–17). Se renderizaron las diapositivas y páginas para comparación visual.

| Fuente | Figura/contenido | Destino web | Resultado |
|---|---|---|---|
| PPTX diap. 5 | Diagramas y fotografías de baterías serie/paralelo | M3 `m1_inspeccion_de_vehiculo_8.png` | Correspondencia temática localizada |
| PPTX diap. 6 | Tablero, toma de encendedor y probador de línea | M3 texto líneas aprox. 198–201; sin imagen específica localizada | Figura equivalente pendiente; referencia `m1_inspeccion_de_vehiculo_9.png` no existe en el árbol |
| PPTX diap. 7 | Selección del relé 12/24 V | M3 `m1_inspeccion_de_vehiculo_10.png` | Correspondencia temática localizada |
| PDF p.35 | Fotografía de coaxial y esquema coaxial/fibra óptica | M5 texto de identificación; imágenes actuales 7/9/10 tratan arnés, conector amarillo y cables trenzados | Texto presente; figura comparativa equivalente no localizada |
| PDF p.36 | Conector amarillo y cables entrelazados | M5 imágenes `_9.png` y `_10.png` | Correspondencia temática según alt y secuencia |
| PPTX diap. 11 / PDF p.37 | Higiene, protectores, herramientas, no dejar piezas, no alimentos/bebidas y retiro de residuos | M1–M10 | No se localizó bloque ni figura equivalente |
| PPTX diap. 12 / PDF p.37 | Limpieza final y revisión de tablero, puertas, asientos, alfombras, consola y paneles | M1–M10 | Brecha confirmada |

**Límite:** las fuentes se inspeccionaron visualmente; los PNG web no se abrieron individualmente en esta pasada. No se afirma identidad exacta de imágenes basándose solo en alt. No se modificaron recursos.


### MAN-UX-IMG-073 — inventario de activos no referenciados y alt ausentes
- Inventario de `assets/images/`: 84 imágenes; 82 aparecen referenciadas desde index.html/M1–M10. Activos sin referencia HTML localizada: `intro_manual_borrador_i_1.png`, `tracklink_logo.png`. No se concluye que sean prescindibles; revisar CSS, JS y documentación histórica antes de eliminarlos.
- Imágenes informativas sin alt: M3: `m1_inspeccion_de_vehiculo_21.png` (línea 281), `m1_inspeccion_de_vehiculo_22.png` (284); M4: `m2_empalmes_3.png` (126), `m2_empalmes_6.png` (152), `m2_uso_de_terminales_remachables_2.png` (204), `m2_uso_de_terminales_remachables_4.png` (219), `m2_uso_de_terminales_remachables_7.png` (228); M7: `m2_configuracion_del_relee_4.png` (157).
- Los activos no se abrieron visualmente, por lo que la redacción de alt queda pendiente hasta inspección individual. No se modificó HTML ni se borraron recursos.


### MAN-SRC-074 — correspondencia visual de recepción e inspección
**Fuente:** `Modulo1_Presentacion_2_Recepcion_e_Inspeccion.pptx`, diapositivas 5–13; destinos M2/M3.

| Fuente | Correspondencia web | Resultado |
|---|---|---|
| Diap. 5 — área de trabajo: estacionamiento, puertas, tránsito/personas, inactividad, encendido | M2: espacio alrededor del vehículo y apertura de puertas; M3: disponibilidad/condición para encender | Parcial; no se encontró lista equivalente completa |
| Diap. 6 — lista de inspección interior | M3: texto y figuras 16–19 | Parcial; texto no explicita empaques, techo ni palanca |
| Diap. 7 — pertenencias, daños/faltantes y evidencia | M3: flujo menciona registro fotográfico/firma; orden y anomalías se registran | Parcial; falta procedimiento explícito de inventario/evidencia |
| Diap. 8 — freno parking, transmisión neutral/P, freno/embrague, encendido y testigos | M3: neutral para mecánicos, freno/embrague y testigos | Parcial; P automático no explícito y Smart Key sigue contradictorio en PDF |
| Diap. 9 — testigos | M3: imagen 11 y registro de testigos | Presente |
| Diap. 10 — funciones eléctricas | M3: imágenes 14/15 y registro de funciones | Presente temáticamente |
| Diap. 11–12 — inspección física interior/exterior | M3: imágenes 16–19 y 21–22, texto de revisión | Parcial en detalle interior; exterior presente, alt faltante en 21/22 |
| Diap. 13 — comunicación y firma | M3: informar, solicitar contacto, firma e inicio | Presente |

No se modificó contenido. No se validó procedimiento Smart Key ni transmisión con fuente OEM.


### MAN-UX-NAV-075 — navegación global y gestión del foco
- La construcción de rutas en `navigation.js` coincide con la estructura actual: index apunta a `modulos/modulo1.html`–`modulo10.html`; desde módulos apunta a los archivos vecinos. Los diez archivos existen.
- El script maneja respuesta fetch fallida con aviso `role=status`; implementa hash inicial, `hashchange`, `popstate` y `pushState` para enlaces internos. No se ejecutaron escenarios reales.
- **Hallazgo:** el click en un enlace del TOC cierra el menú con `closeMenu()` sin restaurar ni transferir foco. Para un enlace del mismo módulo, el sidebar móvil puede ocultarse mientras el foco sigue en su enlace; el destino recibe scroll, pero no foco. Requiere corrección accesible y prueba.
- **Estado:** revisión estática; sin cambios JS. Hash directo, recarga, historial y fallo de fetch pendientes en navegador.


### MAN-UX-A11Y-076 — muestreo de contraste
Se calcularon relaciones de contraste de colores principales en `style.css`: texto #25282b/#f3f4f5 13.46:1; #25282b/blanco 14.82:1; muted #646a70/blanco 5.47:1; heading #3f454b/blanco 9.70:1; link #333b42/blanco 11.38:1; blanco/#454b50 8.84:1; advertencia #51452f/#faf7ef 8.75:1. Las combinaciones muestreadas superan 4.5:1. No se evaluaron todos los estados/colores ni se realizó auditoría WCAG completa. Sin cambios CSS.


### MAN-UX-SEM-077 — ubicación de saltos de encabezado
| Módulo | Salto | Evidencia |
|---|---|---|
| M2 | h1 → h3 | línea 25 a 62 |
| M3 | h1 → h3 | línea 25 a 36; h4 con títulos y texto concatenado en 101, 141, 237, 275, 295 |
| M4 | h1 → h3 | línea 25 a 38 |
| M5 | h1 → h4 | línea 25 a 38; subsecciones de herramientas en h4 |
| M7 | h1 → h3 | línea 25 a 43 |
| M8 | h1 → h4 | línea 25 a 35 |

El h2 del sidebar precede al h1 del contenido en los diez módulos. La corrección debe considerar landmarks y orden de lectura, sin rebajar encabezados indiscriminadamente. Sin cambios HTML.


### MAN-UX-NAV-078 — enlaces de retorno sin destino
Se localizaron 19 enlaces `#intro_manual_borrador_i`: tres en M1 resuelven; 16 en M2/M3/M4/M5/M7/M8/M9 no tienen destino local. El portal index no contiene ese ID ni `contenido-manual`; el selector CSS `#contenido-manual` no corresponde a un elemento existente. No se debe enlazar a ese fragmento hasta crear un destino real. Definir si el retorno va al portal `../index.html` o a un ancla de módulo y unificar etiqueta/destino. Sin cambios.


### MAN-SRC-079 — secuencia documental y flujo de recepción en M3
**Fuentes:** presentación 1, diapositivas 1–6; presentación 2, diapositivas 2–8; `modulos/modulo3.html`.
- La fuente enumera marca, modelo, color, año, placa y VIN para identificar el vehículo. M3 compara marca, modelo, placa y color; año/VIN no aparecen en la lista textual de verificación (aunque existan campos de formulario), por lo que la instrucción queda parcial.
- Presentación 2 describe 11 pasos de recepción/inspección. El flujo de seis pasos que M3 coloca bajo «Protocolo de Inspección y Recepción» incorpora identificación de señales y puntos de tierra e instalación eléctrica/soldadura, etapas que exceden la recepción. El cuerpo de M3 después enumera apartados 1,2,3,4,6,7,8,9,10; no se localizó apartado 5.
- Presentación 1 contiene ejercicio de discrepancia de placa y detención/reporte; M3 pide comparar y verificar, pero el bloque revisado no explicita qué hacer cuando los datos no coinciden.
- **Impacto:** secuencia confusa, omisión de campos de identidad en la instrucción y falta de respuesta explícita ante discrepancia documental. **Estado:** auditoría; requiere definición editorial. Sin cambios.


### MAN-UX-SEM-080 — bloques de texto vacíos
| Archivo | Línea | Contexto | Resultado |
|---|---:|---|---|
| M2 | 300 | Después de imagen `m1_modelos_de_gps_y_sus_funciones_11.png` | `.text-block` vacío |
| M5 | 166 | Después de imagen de prevención de accidentes | `.text-block` vacío |
| M5 | 289 | Después de imágenes 14–16 de desmontaje | `.text-block` vacío |

No se detectaron encabezados, enlaces o botones vacíos ni imágenes sin src. Los bloques podrían actuar como separadores, pero no contienen contenido; verificar presentación antes de retirar. Sin cambios.


### MAN-UX-NAV-081 — integridad de rutas locales
Se verificaron 144 referencias locales `href/src` en `index.html` y M1–M10 contra el árbol de la rama: 144 destinos existen, sin rutas locales de archivo rotas. Los fragmentos se excluyeron y se mantienen como hallazgo separado MAN-UX-NAV-078. No se validó carga en navegador/servidor. Sin cambios.


### MAN-UX-SEM-082 — asociación acordeón/panel
Se comprobaron los 30 botones `.accordion` de M1–M10: todos tienen un elemento `.panel` inmediatamente después; no se detectó asociación incorrecta. Nueve paneles carecen de ID (M6/M7/M10), hallazgo que impide que `main.js` genere `aria-controls`. Sin cambios; ver MAN-UX-SEM-063.


### MAN-UX-PERF-083 — inicialización diferida por carga de módulos
En `navigation.js`, el callback `DOMContentLoaded` espera `Promise.all` de fetch de los módulos antes de registrar listeners de toggle, TOC, teclado, resize, hashchange y popstate. El catch evita rechazo no controlado, pero no evita que una solicitud lenta retrase la interacción inicial. **Impacto potencial:** menú y navegación no responden hasta completar todas las cargas. No se midió tiempo real. Sin cambios JS.


### MAN-UX-TEST-084 — despliegue y disponibilidad de navegador
- GitHub Pages run `46705837660`, commit `3787fc127be8aa5cc514ee7b650638af9302dc0d`: build/deploy concluido con éxito. Esto no ejecuta validaciones UX ni tests de interfaz.
- Se intentó abrir el artifact estático en Chromium local; el navegador bloqueó `127.0.0.1` por política de la organización. La carga desde archivo local tampoco permitió completar la prueba.
- No se realizaron pruebas de navegador. No se sortearon las restricciones. UX013-C/D siguen pendientes de entorno autorizado.


### MAN-UX-A11Y-085 — estructura base de páginas
Index y M1–M10: 11/11 con `lang=es`, viewport, título, un `main`, `header`, `footer`, `aside` etiquetado y `nav aria-label="Temas por módulo"`. Estructura estática favorable; orden de lectura y anuncios de lector de pantalla no probados. Sin cambios.


### MAN-UX-TEST-086 — consolidación del plan UX013
Se añadió estado de ejecución por lote A–F en `Plan_implementacion_UX013.md`: A/B parciales; C/D/E estáticos; F pendiente. Se deja explícito que Pages build/deploy no es prueba UX y que Chromium local está bloqueado por política organizacional. Sin cambios funcionales.


### MAN-UX-TEST-087 — parser estático de HTML/CSS y sintaxis JS
Artifact Pages del commit `eed0e2e61b6fb091159de49f8fb2669ac4940604`; compare con la rama actual confirma que desde ese commit solo cambiaron seis archivos de gestión. Resultados: lxml/libxml2 HTMLParser (recover=False) 0 errores en index y M1–M10; tinycss2 0 errores CSS; `node --check` pasa en los tres JS compartidos. Lxml no es validador HTML5; tinycss2 parsea CSS, no valida diseño/compatibilidad; node check no ejecuta scripts. Runtime/navegador sigue bloqueado.


### MAN-UX-PLAN-088 — consolidación de prioridades
Se actualizó `Consolidacion_prioridades_UX.md` para incorporar hallazgos MAN-069–087, separando bloqueos P0 técnicos, P1 editoriales/UX, P2 semántica/recursos y P3 regresión. Se mantiene auditoría abierta por fuentes II–VII y navegador no disponible. Sin cambios funcionales.


### MAN-UX-CONT-089 — densidad de módulos y soporte visual
Se observa variación importante de extensión/recursos: M6 3.3 KB, 3 acordeones y sin imágenes; M8 2.1 KB, un acordeón, una tabla con dos fallas y sin imágenes; M9 2.3 KB, dos acordeones y solo icono de advertencia; M10 2.4 KB, tres acordeones y sin imágenes. M2–M5 presentan entre 15 y 27 imágenes por módulo. Se registra como posible desbalance, no como omisión confirmada, porque faltan fuentes II–VII verificables. Sin cambios.


### MAN-SRC-090 — bloqueo de extracción documental
El workflow `.github/workflows/extraccion-fuentes.yml` permite `workflow_dispatch` y genera artifact `fuentes-extraidas` con texto/medios DOCX/PDF. El conector GitHub disponible no ofrece acción de dispatch; no se alteró el workflow ni se creó commit artificial para activarlo. La extracción de fuentes II–VII queda pendiente de ejecución por canal autorizado.


### MAN-SRC-091 — inventario de fuentes originales II–VII
El árbol Git confirma los DOCX II–VII y `Manual Borrador.pdf` en `documentos/fuentes/`, con tamaños entre 12.2 y 24.0 MB. Por tanto, no están ausentes: permanecen sin extracción/lectura verificable por limitación del conector. El workflow existente debe generar el artifact de texto y medios. Se aclaró el estado en la consolidación de prioridades.


### MAN-UX-NAV-092 — índice lateral sin subtemas en M3
El TOC se genera únicamente desde `.accordion`. M3 tiene un solo acordeón que contiene todo el protocolo, 11 bloques de texto y 22 imágenes; las subsecciones h3/h4 internas no se incluyen en el índice. El usuario solo puede saltar al inicio del bloque, no a inspección interior/exterior, funciones o comunicación. M8 también tiene un acordeón, pero es breve. **Impacto:** navegación profunda limitada en M3. Sin cambios; definir acordeones por etapa o anchors de headings internos.


### MAN-UX-A11Y-093 — movimiento suave en openSection
Además de `navigation.js`, `main.js` contiene `openSection(id)` que fuerza `scrollIntoView({behavior:"smooth"})` sin consultar `prefers-reduced-motion`. La corrección debe cubrir ambos puntos de entrada, preferiblemente con helper común. `main.js` asigna `aria-controls` solo cuando el panel tiene ID; nueve paneles no lo reciben. Sin cambios JS.


### MAN-UX-A11Y-094 — alcance real de openSection
Búsqueda en index, M1–M10 y scripts encontró solo la definición de `openSection` en `main.js`, sin llamadas actuales. Se corrige el alcance de MAN-UX-A11Y-093: es deuda preventiva/dead code, no fallo runtime reproducido. El camino activo que fuerza smooth sin reduced-motion sigue siendo `navigation.js:navigateToHash`.


### MAN-UX-TEST-095 — smoke test HTTP de recursos
En artifact Pages servido localmente, index + M1–M10 devolvieron HTTP 200 (11/11) y las 144 referencias locales `href/src` devolvieron HTTP 200 (144/144). Cero fallos de recursos en el artifact. No es prueba de dominio público ni de JavaScript/interacción/responsive; Chromium sigue bloqueado. Sin cambios.


### MAN-UX-A11Y-096 — auditoría y alcance final de movimiento reducido
- **Fecha:** 2026-12-01. Se revisaron íntegramente `assets/js/main.js` y `assets/js/navigation.js`, además del orden de carga en index y M1–M10.
- `navigation.js:navigateToHash` es el punto activo que ejecuta `scrollIntoView({behavior:"smooth"})` desde la navegación por TOC/hash.
- `main.js:openSection(id)` es una función global sin llamadas internas localizadas. No se elimina porque su exposición global puede servir como punto de compatibilidad externo no documentado.
- Index carga solo `navigation.js`; los módulos cargan `main.js` antes de `navigation.js`. Por tanto, no se introduce dependencia desde navigation.js hacia main.js.
- **Cambio autorizado:** consultar `window.matchMedia("(prefers-reduced-motion: reduce)")` de forma independiente en ambos scripts; seleccionar `auto` para reduce y `smooth` en caso contrario. No modificar el resto de los flujos.
- **Respaldo:** main.js blob `6841e7e1c419323160f7952dd81b9f97ebf0c160`; navigation.js blob `f53bd7f9faaba5a1ca964a657293b986f7b61295`.
- **Estado:** auditoría completa; sin cambios de código en este checkpoint. Inicio de implementación documentado en `Plan_implementacion_UX014.md`.

### MAN-UX-A11Y-097 — implementación de reduced-motion
- Fecha: 2026-12-01. Se modificaron únicamente las dos llamadas scrollIntoView auditadas.
- navigation.js:navigateToHash: behavior es auto si prefers-reduced-motion: reduce y smooth en caso contrario.
- main.js:openSection(id): se conserva la función global y aplica la misma selección de comportamiento.
- Comparación: un reemplazo exacto en cada archivo; no se alteraron hash, apertura de paneles, listeners, foco, sidebar ni CSS.
- Pruebas: compilación sintáctica V8 de ambos archivos sin errores; simulación reduce → auto y no-preference → smooth.
- No se ejecutó navegador real. Runtime, teclado y scroll real siguen pendientes de entorno autorizado.
### MAN-UX-NAV-098 — auditoría de navegación profunda M3
- Fecha: 2026-12-01. Se revisaron modulo3.html, navigation.js y las reglas de style.css que controlan el TOC y sidebar.
- M3 contiene un único acordeón con el protocolo completo. Dentro del panel hay dos h3 y siete h4 relevantes; el TOC actual solo crea enlaces para botones .accordion.
- Varios h4 contienen explicación adicional dentro de la propia etiqueta. Para evitar enlaces extensos, cada heading tendrá un data-toc-label corto, separado de su texto visible.
- Los headings carecen de IDs estables. Se asignarán IDs únicos en el HTML de M3 sin cambiar su texto ni jerarquía.
- navigateToHash abre actualmente el panel solo cuando el hash apunta al panel o al botón. Un hash a un heading interno requiere localizar y abrir su panel contenedor antes del scroll.
- style.css aplica formato a .toc-list y links, pero no define jerarquía para una lista secundaria.
- Alcance: solo M3, navigation.js y style.css. No dividir el acordeón ni reescribir contenido técnico.
- Respaldos: modulo3.html blob 697f3098379e6728f5a164221a7ae829cb035a29; navigation.js blob 3503d5013eceb4d0f99fcbaf6fed5a7adb7aaec0; style.css blob 46a4a3aec90c8ac0a37b2c40ec51ba138dafec7c.
- Estado: auditoría y plan completados; sin cambios de código en este commit.

### MAN-UX-NAV-099 — implementación de subnavegación M3
- Se asignaron IDs estables y data-toc-label a diez headings del panel M3: dos h3 y ocho h4. Rectificación de conteo: el registro inicial MAN-CP-UX-AUD-098 indicó siete h4; la lectura completa del HTML confirma ocho.
- navigation.js ahora genera una sublista de diez enlaces bajo el acordeón principal de M3. La sublista solo se agrega al módulo 3.
- navigateToHash localiza el panel ancestro del destino y lo abre antes del desplazamiento, por lo que funcionan los enlaces internos a headings.
- style.css incorpora sangría, borde guía y tamaño secundario para la sublista.
- No se cambió el texto visible, la numeración, el orden de secciones, imágenes ni el acordeón principal.
- Pruebas estáticas: diez IDs y etiquetas presentes; sin IDs duplicados; script JS compila en V8; llaves CSS balanceadas. No se ejecutó navegador real.


### MAN-UX-NAV-100 — Code Review de subnavegación M3
- Se revisó el diff del commit 10a53e9c67bb9a8fbe5f3379728942f12031d70b.
- Los cambios funcionales se limitan a M3, navigation.js y style.css. Los diez IDs/data-toc-label están en los headings previstos; la lista secundaria se genera solo para M3; el hash a heading hijo abre el panel contenedor.
- Se detectó y corrigió un cambio documental accidental en MAN-UX-SEM-082: el registro histórico conserva nueve paneles sin ID pendientes, no diez. También se corrigió el conteo de sublinks en tareas y el criterio de aceptación del plan a diez.
- **Resultado:** Code Review favorable tras corrección documental; no se requieren cambios adicionales al código en esta pasada.
- **Límite:** no se ejecutó navegador real. Los enlaces, click, historial, foco, teclado y responsive requieren entorno autorizado.


### MAN-UX-SEM-101 — auditoría de relaciones ARIA en paneles
- Fecha: 2026-12-01. Se revisaron M6, M7 y M10 completos a nivel de estructura de acordeones/paneles.
- M6: tres botones accordion y tres paneles adyacentes; los tres paneles carecen de ID.
- M7: cinco botones y cinco paneles adyacentes; dos paneles ya tienen ID y tres carecen de ID.
- M10: tres botones y tres paneles adyacentes; los tres paneles carecen de ID.
- Total: 11 relaciones botón/panel revisadas; nueve paneles sin ID. No se detectaron IDs duplicados en los tres documentos.
- main.js asigna aria-controls al botón cuando el panel inmediato tiene ID y actualiza aria-expanded al abrir/cerrar. Por tanto, basta con asignar IDs estables a los nueve paneles faltantes; no es necesario modificar JS.
- IDs propuestos: M6 (herramientas-desmontaje, procedimiento-general-desmonte, prevencion-danos-esteticos); M7 (identificacion-ignicion, identificacion-arranque, senales-push-start); M10 (grupo-vag, toyota-lexus, bmw-mini), con prefijo por módulo.
- Respaldos: M6 fd573142970e658f2b63de68368555154542631e; M7 6d82343050dbb4e1a5a6bff4b4219b69caa16031; M10 6293953f54195640450043910563b38fb8473434.
- Estado: auditoría completada; sin cambios de código en este commit.


### MAN-UX-SEM-102 — implementación de IDs ARIA
- Se añadieron IDs estables a los nueve paneles que carecían de ellos en M6, M7 y M10.
- M6: m6-herramientas-desmontaje, m6-procedimiento-general-desmonte, m6-prevencion-danos-esteticos.
- M7: m7-identificacion-ignicion, m7-identificacion-arranque, m7-senales-push-start. Se conservaron los dos IDs que ya existían.
- M10: m10-grupo-vag, m10-toyota-lexus, m10-bmw-mini.
- Se verificó que los 11 botones accordion mantienen panel inmediato y que los 11 paneles tienen IDs únicos.
- main.js ya asigna aria-controls a cada botón cuando el panel inmediato tiene ID; no fue necesario modificar JS.
- Pruebas estáticas: M6 3/3, M7 5/5, M10 3/3 paneles con ID; cero IDs duplicados en los documentos afectados.
- No se ejecutó navegador/lector de pantalla; verificación runtime de aria-controls pendiente.


### MAN-UX-NAV-103 — auditoría de enlaces de retorno
- Fecha: 2026-12-01. Se revisaron los enlaces de retorno en M1–M10 y sus destinos.
- Se localizaron 19 enlaces de retorno: 3 en M1 y 16 en M2, M3, M4, M5, M7, M8 y M9.
- Los 3 enlaces de M1 apuntan a #intro_manual_borrador_i, un ID existente en el primer panel. Los otros 16 usan el mismo fragmento, ausente en sus respectivos módulos.
- Los diez módulos tienen header sin ID propio. Los enlaces de retorno están dentro de bloques back-to-top y muestran flecha hacia arriba; por su ubicación y propósito, se decide que deben volver al inicio del módulo, no salir al portal.
- **Destino canónico:** #inicio-modulo en el header de cada módulo. Se mantiene el enlace superior "Volver al Índice Principal" hacia ../index.html, diferenciando claramente ambas acciones.
- **Etiqueta canónica:** "↑ Volver al inicio del módulo". Se estandarizarán los 19 enlaces, incluidos los tres funcionales de M1.
- Respaldos: M1 51446f4188d0d9e626b831a55058bad96f0f7aa4; M2 d3acf55dfe4ea8251b3b6b25ecfb6e8ca290bd32; M3 e2d8fe8b445c7eeeb23d45dc4a074ed7e7010d6d; M4 8c90cdbe299b30d57b2770b34f26e6d1f03f50c3; M5 5b6f1db4d4b1f0edb8f27c985e194a2535e05f7e; M6 354a8466a28de07ab83b97fcf60440199f6efbf0; M7 c3b0133cbba949a228151b8864bd3707105a7296; M8 25476828928eac614a90b8e045059f59a9bb9b60; M9 e235a5298bce7586a6b067bdb007c2046e1f3178; M10 caf65ced21aa8950f2bff0695bd1b6483aa4e6ea.
- Estado: auditoría y decisión completadas; sin cambios HTML en este commit.


### MAN-UX-NAV-104 — implementación de destinos de retorno
- Se añadió id="inicio-modulo" al header de M1–M10.
- Se actualizaron los 19 enlaces inferiores: 16 que tenían el fragmento roto y tres de M1 que ya funcionaban con un destino anterior.
- Todos los enlaces inferiores apuntan ahora a #inicio-modulo y muestran "↑ Volver al inicio del módulo".
- Los diez enlaces superiores "← Volver al Índice Principal" conservan ../index.html.
- Verificación estática: 10/10 headers con ancla; 19/19 enlaces inferiores al destino canónico; 10/10 enlaces al portal intactos; cero referencias residuales a #intro_manual_borrador_i en href.
- No se modificó texto técnico ni navegación lateral. No se ejecutó navegador real.


### MAN-UX-NAV-105 — Code Review de enlaces de retorno
- Se revisó el diff del commit 7e7f770396c306d98b1cd5757e485b9c2da89196.
- Los diez módulos reciben un único id="inicio-modulo" en su header.
- Los 19 enlaces inferiores apuntan a ese destino y muestran la etiqueta acordada. Los diez enlaces superiores al portal permanecen en ../index.html.
- Se confirma que M1 también fue estandarizado aunque sus tres enlaces anteriores eran funcionales; así queda una única semántica en M1–M10.
- No se detectan cambios al contenido técnico, al TOC ni a los acordeones.
- **Resultado:** Code Review favorable; diff coherente con MAN-UX-NAV-078.
- **Límite:** no se ejecutó navegador real para verificar desplazamiento/scroll restoration.


### MAN-UX-NAV-106 — auditoría de foco tras navegación TOC
- Fecha: 2026-12-01. Archivo: assets/js/navigation.js.
- openMenu() mueve foco al primer enlace; Escape y el botón toggle llaman closeMenu(true) y devuelven foco al toggle.
- El clic exterior llama closeMenu() sin restaurar foco; se conserva este comportamiento para no quitar foco al control pulsado.
- El clic en un enlace TOC llama closeMenu() antes de navegar. En el mismo módulo, después de pushState se ejecuta navigateToHash() sin mover foco; el foco puede quedar en un enlace dentro del sidebar que acaba de ocultarse en móvil.
- En enlaces a otro módulo, el documento se recarga y el hash inicial se resuelve, pero navigateToHash() tampoco enfoca el destino.
- navigateToHash() abre paneles para hashes a panel/botón y ahora también para headings hijos (M3), pero solo desplaza la vista.
- Los errores de fetch sí generan un aviso role=status; no debe perderse ni ocultarse al implementar foco.
- **Decisión:** al resolver navegación TOC/hash, enfocar el destino lógico después de cerrar el sidebar: botón accordion si el hash apunta al panel; destino mismo si es heading u otro elemento. Añadir tabindex=-1 solo a destinos no naturalmente enfocables y usar focus({preventScroll:true}).
- Aplicar a clic del TOC mismo módulo, carga inicial con hash, hashchange y popstate. No restaurar foco al toggle en clic exterior; mantener Escape/toggle con restauración.
- Respaldo: navigation.js blob c4c2c163b1f7ee7c815a0ca1c50a5dff0385e79f.
- Estado: auditoría y diseño completados; sin cambios JS en este commit.


### MAN-UX-NAV-107 — implementación de foco tras navegación
- navigateToHash ahora admite moveFocus. Cuando el hash apunta a un panel, el foco va al botón accordion adyacente; cuando apunta a un heading u otro destino, se enfoca el destino, añadiendo tabindex=-1 solo si no es naturalmente enfocable.
- El foco se aplica después del scroll y usa preventScroll para evitar un segundo desplazamiento.
- El clic TOC del mismo módulo invoca navigateToHash(true) después de cerrar el sidebar.
- Hash inicial, hashchange y popstate también mueven el foco, cubriendo deep links, recarga, atrás/adelante y navegación entre módulos.
- Si el hash no tiene destino, el foco vuelve al toggle visible.
- El clic exterior conserva el foco del control pulsado; si el foco permanecía dentro del sidebar y se pulsa un área no enfocable, vuelve al toggle. El clic sobre el propio toggle no se trata como clic exterior.
- Al cambiar a viewport móvil, si el foco estaba dentro del sidebar que pasa a ocultarse, se mueve al toggle.
- Escape/toggle siguen restaurando foco al toggle; el aviso role=status por fallo de fetch se conserva; reduced-motion continúa aplicado.
- Pruebas estáticas: compilación V8 PASS y verificaciones de rutas de foco/atributos PASS. No se ejecutó navegador real.


### MAN-UX-NAV-108 — Code Review de foco TOC
- Se revisó el diff del commit 41a3c711a166d9f507ce3ad333c09a3b5a688dea.
- navigateToHash(true) se invoca en TOC mismo módulo, hash inicial, hashchange y popstate.
- Destino panel → botón accordion; heading/destino → foco al destino, con tabindex=-1 cuando no es naturalmente enfocable.
- Scroll conserva prefers-reduced-motion y focus usa preventScroll.
- Clic exterior enfoca control pulsado; si el foco quedaría en sidebar oculto, usa toggle. Escape/toggle mantienen restauración; resize a móvil también evita foco oculto.
- Se preserva role=status en fallo de fetch.
- Prueba adicional: focusElement extraído del código se ejecutó con elementos simulados; elemento no enfocable recibió tabindex=-1 y focus({preventScroll:true}); elemento enfocable recibió foco sin cambio de tabindex. Sintaxis V8 PASS.
- **Resultado:** Code Review favorable; sin cambios adicionales de código.
- **Límite:** hash/recarga/atrás/adelante, teclado y lector de pantalla requieren navegador real autorizado.


### MAN-UX-PERF-109 — auditoría de inicialización del TOC
- Fecha: 2026-12-01. Archivo: assets/js/navigation.js.
- El callback DOMContentLoaded está declarado async y espera Promise.all de diez módulos antes de crear el TOC y antes de registrar toggle, Escape, cierre exterior, hashchange y popstate.
- Una respuesta lenta bloquea la inicialización de los controles esenciales y también retrasa la resolución del hash inicial.
- Los fetch individuales capturan errores y el TOC muestra un aviso role=status, pero el aviso aparece solo después de completar todos los fetch; no hay timeout por módulo ni carga progresiva.
- **Decisión:** hacer síncrono el callback DOMContentLoaded; registrar primero todos los controles y listeners; después iniciar loadTOC() de forma asíncrona.
- El TOC se construirá progresivamente por módulo, manteniendo orden 1–10 mediante grupos placeholder; cada petición tendrá timeout individual de 10 segundos con AbortController.
- Mostrar estado de carga role=status y, al terminar, resumen de módulos no disponibles; los grupos fallidos conservarán un enlace directo al módulo y aviso local.
- Al terminar de construir el grupo del módulo actual, volver a resolver hash y foco sin esperar a los otros módulos. Preservar reduced-motion, manejo de foco, apertura de paneles y sub-TOC M3.
- Respaldo: navigation.js blob cb77a0e197792c854ebfb2bb5fb22ca4f3afa81f.
- Estado: auditoría y diseño completados; sin cambios JS en este commit.


### MAN-UX-PERF-110 — implementación de TOC no bloqueante
- Se convirtió el callback DOMContentLoaded en síncrono y se registraron primero toggle, TOC, clic exterior, Escape, resize, hashchange y popstate.
- Después se inicia loadTOC() de forma asíncrona; el menú y sus controles funcionan antes de recibir cualquier respuesta fetch.
- Se crean diez grupos placeholder en orden 1–10 y se rellenan progresivamente conforme responde cada módulo.
- Cada fetch usa timeout individual de 10 segundos con AbortController y Promise.race. Un fallo/timeout deja enlace directo al módulo y aviso local; se agrega resumen role=status al final.
- El estado de carga también usa role=status y aria-busy en el TOC.
- El hash/foco del módulo actual se resuelve al terminar su grupo, sin esperar a los demás; se preservan sub-TOC M3, foco y reduced-motion.
- **Prueba harness:** con diez fetch pendientes, toggle y listeners estaban registrados y el menú abrió; placeholders 1–10 visibles. Al simular un timeout, un error de red y ocho respuestas exitosas, ocho grupos se poblaron, dos quedaron con aviso, se mostró resumen role=status y aria-busy pasó a false.
- Sintaxis V8 PASS. No se ejecutó navegador real ni medición de red en navegador.


### MAN-UX-PERF-111 — Code Review del TOC no bloqueante
- Se revisó el diff del commit 3237bfea58f8c686824c38fd6ec95dca87237f37.
- DOMContentLoaded ya no es async ni contiene await antes de registrar los listeners; loadTOC se invoca al final.
- Diez grupos placeholder se crean en orden 1–10 y se rellenan por módulo al resolver cada fetch.
- Cada fetch tiene timeout independiente de 10 s; un error/timeout queda aislado, conserva el enlace directo y añade aviso local.
- Se revisó el manejo de Promise.race, clearTimeout y abort; el resumen role=status y aria-busy se mantienen.
- Harness simulado confirmó controles activos con diez fetch pendientes, menú operativo, timeout de un módulo, error de red en otro y ocho respuestas exitosas.
- **Resultado:** Code Review favorable; sin cambios adicionales de código.
- **Límite:** falta prueba real con red lenta, navegación y consola en navegador autorizado.


### MAN-UX-SEM-112 — auditoría de tipo de botones
- Fecha: 2026-12-01. Se revisaron los botones en M1–M10.
- Se encontraron 30 botones accordion sin atributo type; ninguno declara type explícito.
- Los diez botones manual-nav-toggle ya declaran type="button" en M1–M10; no requieren modificación.
- Decisión: añadir type="button" únicamente a los 30 botones accordion. No cambiar texto, clases, atributos ARIA, listeners ni estructura de paneles.
- Respaldos M1–M10: b939d21de19aac9f56b43b831e785221cc12a1b4; 6eb1d955974f9ed15b13165ea72ada6bc3136184; 89693c744f57834b02424634efcf5ea83c12a497; 04226575ff952760a2ab09d2b6284ae4dcc64f92; b1b14c3a26a888b2bc04274f48b6ffdc21bb1afc; a251d200296adcf079f3333d678717625ad72da0; 80ae224210b243b4299221f91c7a080eaf3694c9; c2a0da06b73a1a6bfe06ffb6184dc879fee20011; a325245bb299218732a5fe322827d3835d279325; 7b38a69e25e4979742772e259c5116a6c339d775.
- Estado: auditoría completada; sin cambios HTML en este commit.


### MAN-UX-SEM-113 — implementación type=button
- Se añadió type="button" a los 30 botones accordion en M1–M10.
- Los diez botones manual-nav-toggle ya tenían type="button" y permanecen sin cambios.
- Conteos por módulo: M1 3, M2 4, M3 1, M4 4, M5 4, M6 3, M7 5, M8 1, M9 2, M10 3; total 30.
- Pruebas estáticas: 30/30 acordeones type=button; 10/10 toggles type=button; cero controles objetivo sin tipo.
- No se modificaron etiquetas, ARIA, clases, scripts ni contenido.
- Browser test real no requerido para el atributo, pero regresión interactiva global sigue pendiente.


### MAN-UX-SEM-114 — Code Review type=button
- Se revisó el diff del commit 20681a1b389238317a07213708a39e8ea382190f.
- El diff de cada módulo solo añade type="button" a los botones con clase accordion.
- Conteos confirmados: 30 acordeones, 10 toggles. Los toggles ya tenían type="button" y no aparecen modificados.
- No se alteraron ARIA, clases, texto, IDs, estructura panel ni JavaScript.
- **Resultado:** Code Review favorable; no se requieren cambios adicionales.


### MAN-UX-SRC-115 — habilitar inspección verificable de imágenes web
- El inventario de M1–M10 identificó ocho imágenes informativas sin alt: dos en M3 y seis en M4/M7 según los src auditados.
- El conector GitHub entrega metadata de los PNG, pero no bytes utilizables para inspección; el directorio contiene 84 assets (34,768,748 bytes). Los ocho PNG seleccionados suman aproximadamente 14 MB.
- Se revisó .github/workflows/extraccion-fuentes.yml: ya extrae DOCX/PDF y publica artifact fuentes-extraidas por cinco días; workflow_dispatch existe, pero no hay acción connector para dispatch directo.
- Se ampliará el workflow para copiar únicamente los ocho PNG al artifact, con manifiesto SHA-256, permiso contents:read y timeout de job de 30 minutos. El trigger push del propio workflow ejecutará la extracción en la rama de trabajo.
- No se asignarán alt hasta inspeccionar visualmente los ocho archivos.


### MAN-UX-IMG-116 — inspección visual de ocho imágenes sin alt
- Run de extracción: 46716821513, conclusión success; artifact fuentes-extraidas (146 MB). Se extrajeron los ocho PNG seleccionados y web_assets_manifest.tsv; los hashes/tamaños coinciden con los archivos copiados.
- Inspección visual completada:
  1. M3 m1_inspeccion_de_vehiculo_21.png: vista frontal de camioneta con etiquetas de puntos de inspección exterior.
  2. M3 m1_inspeccion_de_vehiculo_22.png: vista posterior de camioneta con etiquetas de componentes/paneles exteriores.
  3. M4 m2_empalmes_3.png: secuencia ilustrada para realizar empalme Wester corto, desde pelar y cruzar conductores hasta enrollar/ajustar la unión.
  4. M4 m2_empalmes_6.png: caja de fusibles bajo tablero; flecha verde señala empalme expuesto en cable del arnés.
  5. M4 m2_uso_de_terminales_remachables_2.png: conector azul de relé, cables multicolor y nota manuscrita sobre conexiones de bloqueo L200.
  6. M4 m2_uso_de_terminales_remachables_4.png: conector de empalme prensado que une dos conductores bajo el tablero.
  7. M4 m2_uso_de_terminales_remachables_7.png: vista superior de batería con bornes positivo/negativo y arnés junto a ella.
  8. M7 m2_configuracion_del_relee_4.png: misma fotografía que la imagen 5.
- Las imágenes 5 y 8 son byte-idénticas (SHA-256 cb44a0b5bf8d357707c3057efb145d313bd9af2e4cc26a7d59165dc3f392d629); se propone el mismo alt en ambos usos. El texto alternativo describe lo que realmente aparece, no afirma que sea una terminal de remache.
- Alt propuestos:
  - M3 21: "Vista frontal de una camioneta con etiquetas que señalan las partes exteriores que deben revisarse durante la inspección del vehículo."
  - M3 22: "Vista posterior de una camioneta con etiquetas que identifican los componentes y paneles que deben revisarse durante la inspección exterior."
  - M4 empalmes 3: "Secuencia ilustrada del empalme Wester corto: se pelan los extremos de dos cables, se cruzan y se enrollan los conductores hasta formar la unión."
  - M4 empalmes 6: "Caja de fusibles bajo el tablero; una flecha verde señala un empalme expuesto en uno de los cables del arnés."
  - M4 terminales 2 / M7 relé 4: "Conector azul de un relé con cables de varios colores y una nota manuscrita sobre las conexiones de bloqueo de una L200."
  - M4 terminales 4: "Detalle de un conector de empalme prensado que une dos conductores del arnés debajo del tablero."
  - M4 terminales 7: "Vista superior de la batería del vehículo, con los bornes positivo y negativo conectados y el arnés de cables junto a ella."
- Estado: inspección visual y propuestas completadas; implementación HTML pendiente.


### MAN-UX-IMG-117 — implementación de alt
- Se añadieron ocho atributos alt basados en la inspección visual documentada en MAN-UX-IMG-116.
- M3: dos imágenes de inspección exterior del vehículo.
- M4: secuencia de empalme Wester corto, caja de fusibles con empalme señalado, conector azul de relé con nota L200, conector de empalme prensado y batería con bornes.
- M7: conector azul de relé con nota L200; archivo idéntico al utilizado en M4 y con el mismo alt.
- Pruebas estáticas: 8/8 imágenes objetivo con alt no vacío; src sin cambios; cero imágenes objetivo sin alt.
- No se alteraron tamaños, clases, orden, enlaces ni texto técnico.


### MAN-UX-IMG-118 — Code Review de alt
- Se revisó el diff del commit 4bd0bddb2d19fcc69cbf2c2bde41e8a196c73eca.
- Los ocho atributos describen el contenido visual observado y el contexto técnico; no se alteró src.
- El duplicado exacto M4/M7 tiene texto alternativo idéntico.
- No se modificaron dimensiones, clases, orden ni contenido.
- **Resultado:** Code Review favorable. Prueba real de lector de pantalla pendiente.


### MAN-UX-SEM-077 — auditoría de jerarquía de encabezados
**Archivos y respaldos (blob SHA en rama antes de implementar):**
| Archivo | SHA | Hallazgo |
|---|---|---|
| modulos/modulo2.html | 103f9a67a1f4c0771c2fabde1b06311ca871d645 | 7 encabezados h3 directamente bajo el h1 del módulo; deben ser h2. |
| modulos/modulo3.html | 22238001a35d9e85830ca86a57ae01e90fdadeea | 2 h3 de secciones y 7 h4 de secciones principales; «Formulario de Tracklink» es subsección. Siete h4 contienen descripciones/subtítulos dentro del heading. |
| modulos/modulo4.html | d530e79fa164ca2646d441929431fbefdfa27de2 | 3 h3 principales directamente bajo h1; deben ser h2. |
| modulos/modulo5.html | 08167ae34b7251336370d72b1ff2a04cd3f31f32 | 7 h4 de herramientas/materiales directamente bajo h1; deben ser h2. |
| modulos/modulo7.html | c813ee8f2d2d0a685e61b668136ac553dcaede06 | 4 h3 principales, 3 h4 numerados y 3 h5 subordinados; niveles deben desplazarse a h2/h3/h4. |
| modulos/modulo8.html | 6538e5b338e09a0fa711b27e0f50e44d8c8080d0 | «Tabla de Fallas Comunes» usa h4 directamente bajo h1; debe ser h2. |
| assets/js/navigation.js | 3b2681613b854a33dafb8076311ebaefe1626c6d | Selector del sub-TOC M3 solo detecta h3/h4; al convertir los dos h3 actuales a h2, debe admitir h2 para no perder sus enlaces. |
**Hallazgo específico M3 (líneas del snapshot auditado):**
- L101 «2. Formulario de Orden de Trabajo» incluye el subtítulo «Datos de la orden de instalación:».
- L141 «3. Recepción del Vehículo» incluye «Disponibilidad del Vehículo para la Instalación:».
- L150 «4. Aproximación Inicial con el Cliente» incluye un párrafo descriptivo y «Saludo y Presentación Personal:».
- L164 «6. Procedimiento estándar de Inspección» incluye un párrafo introductorio y «I. Confirmación de Identidad del Vehículo:».
- L237 «7. Inspección Física del Interior del Vehículo» incluye «I. Condiciones Generales del Interior:».
- L275 «8. Inspección Física del Exterior del Vehículo» incluye «1. Revisión de la Carrocería:».
- L295 «9. Comunicación de Resultados al Cliente» incluye «I. Informe de Observaciones:».
- «Formulario de Tracklink» (L117) es una subsección limpia y debe conservar nivel h3 tras la normalización.
**Dependencia de navegación:** navigation.js líneas 228–243 genera diez subenlaces de M3 desde headings con id y data-toc-label en paneles. La consulta actual es `.panel h3[id][data-toc-label], .panel h4[id][data-toc-label]`; incluir h2 es necesario al promover las dos secciones h3 a h2.
**CSS:** style.css define jerarquía visual global h1/h2/h3/h4; no contiene reglas específicas de heading para módulos ni exige conservar niveles incorrectos. No se requiere cambio CSS.
**Restricciones:** conservar literalmente textos, IDs y data-toc-label; no modificar contenido técnico ni procedimientos eléctricos. No hay cotejo editorial/OEM disponible para reescribir títulos.


### MAN-UX-SEM-120 — resultado de normalización de headings
- M2: 7 secciones principales pasan de h3 a h2.
- M3: 2 headings principales h3→h2; 7 headings principales h4→h2; «Formulario de Tracklink» h4→h3. Se separan siete subtítulos a h3 y dos descripciones introductorias a párrafos.
- M4: 3 secciones principales h3→h2.
- M5: 7 secciones de herramientas/materiales h4→h2.
- M7: 4 secciones principales h3→h2, 3 subsecciones h4→h3 y 3 subapartados h5→h4.
- M8: «Tabla de Fallas Comunes» h4→h2.
- navigation.js amplía el selector del sub-TOC M3 a h2/h3/h4.
- Pruebas estáticas PASS: texto visible idéntico en los seis HTML; IDs y data-toc-label preservados; tags heading balanceados; 10/10 headings M3 siguen identificables para el sub-TOC; no se modificó CSS.
- M3 mantiene el orden original de lectura; las descripciones se trasladaron fuera del elemento heading sin reescritura.
- Code Review y validación de navegador/lector de pantalla pendientes.


### MAN-UX-SEM-121 — Code Review de normalización semántica
- Revisión del commit: 7103856e7747aa32ab7a9daf241ef865aab0ae2c.
- **Blocking issues:** ninguno detectado en diff.
- **Non-blocking:** prueba real de navegación por headings y lector de pantalla pendiente por falta de navegador/lector autorizado.
- **Nitpicks:** ninguno que requiera cambio; el CSS global ya distingue h1–h4 y no contiene reglas de nivel específicas de módulo.
- M2/M4/M5/M8: los encabezados principales quedan h2 debajo del h1 del módulo.
- M3: las secciones principales quedan h2 y los subtítulos h3; las dos descripciones introductorias pasan a párrafos; el texto visible no se reescribe. Los diez IDs/data-toc-label se conservan.
- M7: niveles h2/h3/h4 respetan la relación de sección, subsección y procedimiento subordinado.
- navigation.js ahora consulta h2/h3/h4 en el sub-TOC M3; no se cambia la lógica de creación ni navegación de enlaces.
- Comparación contra blobs de respaldo: solo tags heading, separación de nodos de texto en M3 y selector TOC. No hay cambios de CSS ni contenido técnico.
- Pruebas: texto visible normalizado idéntico; IDs/data-toc-label idénticos; tags balanceados; cero saltos de nivel en secuencia de headings de main; cero IDs duplicados; diez headings M3 detectables.
- GitHub Pages build/deploy run 46722001446: success.
- **Resultado:** Code Review favorable. La tarea puede avanzar; la validación runtime queda registrada como pendiente transversal UX013.


### MAN-UX-SEM-080 — auditoría de contenedores vacíos y activos sin referencia
**Respaldos (blob SHA):**
- modulos/modulo2.html: 9f1eddc84869067b0fa7b3e48a9ba32941a7be60
- modulos/modulo5.html: bbe944894028125ea4d1ddc103b6a3d866b16bbc
- assets/images/intro_manual_borrador_i_1.png: 5fa839ee32a4824a3bf0deff6cd08198eee15549 (35,379 bytes)
- assets/images/tracklink_logo.png: edb1904e3faba5bbe11601f6a2dd030dad4ce012 (2,883 bytes)
**Contenedores vacíos confirmados:**
| Archivo | Línea | Elemento | Contexto |
|---|---:|---|---|
| modulos/modulo2.html | 300 | `<div class="text-block"></div>` vacío | Después de la última imagen del panel de modelos GV; antes del cierre del panel. |
| modulos/modulo5.html | 166 | `<div class="text-block"></div>` vacío | Después de imagen de prevención de accidentes; antes de back-to-top. |
| modulos/modulo5.html | 289 | `<div class="text-block"></div>` vacío | Después de imagen de desmontaje del tablero; antes de back-to-top. |
- Los tres elementos contienen solo espacios/saltos de línea y no tienen hijos, texto, atributos adicionales ni contenido oculto.
- style.css aplica `.text-block { margin: 12px 0; }` y clearfix mediante `.panel:after,.text-block:after`; los bloques vacíos agregan margen y clearfix sin aportar contenido.
- En M5, back-to-top ya dispone de `margin:20px 0`; la imagen anterior conserva su margen base. No se requiere CSS nuevo.
**Activos:**
- `tracklink_logo.png` sí tiene cuatro referencias HTML en Capacitacion_Tecnica_GPS.html y Plantilla.html (dos por archivo), con ruta `../images/tracklink_logo.png`. El directorio raíz `images/` no existe; el activo está en `assets/images/`. No es un activo huérfano; el defecto de ruta pertenece a MAN-UX-AUD-039.
- `intro_manual_borrador_i_1.png` no tiene referencias en index, módulos M1–M10, CSS, JS ni las dos presentaciones activas; aparece solo en registros de auditoría/gestión. No hay evidencia suficiente para eliminarlo ni atribuirle una función actual. Se conserva.
- Se inspeccionaron los 60 archivos de texto versionados (HTML/CSS/JS/Markdown/TXT/YML) para localizar ambas cadenas; no se encontraron usos activos adicionales.
**Decisión:** eliminar únicamente los tres contenedores vacíos; no modificar, mover ni borrar imágenes. Corregir la ruta del logo queda fuera de alcance y continúa en MAN-UX-AUD-039.


### MAN-UX-SEM-123 — implementación de limpieza de contenedores vacíos
- M2: se elimina el único `.text-block` vacío posterior a la imagen final del panel de modelos GPS.
- M5: se eliminan los dos `.text-block` vacíos ubicados antes de los enlaces back-to-top de los paneles de prevención y desmontaje.
- Verificación por archivo: M2 1/1; M5 2/2 eliminados. Cero coincidencias de los bloques vacíos objetivo restantes.
- Texto visible normalizado idéntico; secuencia de imágenes, enlaces e IDs idéntica antes/después.
- No se modificó CSS, contenido, activos ni otros contenedores.
- Code Review y Pages build pendientes.


### MAN-UX-SEM-124 — Code Review de limpieza de contenedores
- Commit revisado: 208d6061d17c682a71985a184b8815fb8e508807.
- Blocking issues: ninguno.
- Non-blocking: ninguno funcional.
- Nitpick: quedan líneas en blanco con espacios donde estaban los contenedores; no afectan el DOM ni la presentación, se pueden limpiar en una futura normalización de formato.
- Diff funcional: únicamente tres elementos `.text-block` vacíos eliminados (M2 1, M5 2).
- Comparación contra blobs de respaldo: texto visible, src, href e IDs preservados.
- CSS y activos sin cambios. No se alteró el espaciado de los enlaces back-to-top ni de las imágenes.
- GitHub Pages build/deploy run 46723172392: success.
- **Resultado:** Code Review favorable. No requiere cambios funcionales.


### MAN-UX-RESP-125 / MAN-UX-A11Y-076 — auditoría de tablas y contraste
**Respaldos:**
- M1 `modulos/modulo1.html`: 6082ce69a9eec70fcb6188b0da012853d9fd7fa3
- M8 `modulos/modulo8.html`: edd42d335e336298392c93bc72ee5c87fc104ff9
- `assets/css/style.css`: 11b273d85907ab75691270c8bd03335db22991b4
**Tablas:**
- Solo existen dos tablas en M1–M10: M1 «Control de Versiones» (4 columnas, 3 filas de datos) y M8 «Tabla de Fallas Comunes» (2 columnas, 2 filas).
- M1 no tiene wrapper de overflow; con el ancho interno aproximado de 272 px a viewport 320 y 327 px a viewport 375, cuatro columnas y padding de 9 px por celda pueden exceder el espacio disponible. Requiere contenedor horizontal accesible y ancho mínimo de tabla.
- M8 tiene dos columnas; las celdas contienen texto con espacios y pueden ajustarse por wrapping. No se justifica forzar scroll horizontal sin evidencia de desbordamiento.
- CSS actual define `.control-table { width:100%; border-collapse:collapse; margin:16px 0; font-size:.9rem }`; no existe overflow/wrapper de tabla.
**Estados/contraste (cálculo WCAG sRGB, colores de style.css):**
| Estado / combinación | Ratio | Resultado |
|---|---:|---|
| Texto principal #25282b / blanco | 14.82:1 | AA/AAA |
| Texto secundario #646a70 / blanco | 5.47:1 | AA |
| Enlace #333b42 / blanco | 11.38:1 | AA/AAA |
| Enlace hover #111 / #f7f8f8 | 17.75:1 | AA/AAA |
| Acordeón #25282b / #f7f8f8 | 13.93:1 | AA/AAA |
| Acordeón activo #25282b / #e7e9eb | 12.18:1 | AA/AAA |
| Foco #60666c / blanco | 5.81:1 | ≥3:1 |
| Encabezado tabla #202326 / #eceeef | 13.57:1 | AA/AAA |
| Aviso #25282b / #f5f5f3 | 13.58:1 | AA/AAA |
| Borde de aviso #777 / #f5f5f3 | 4.10:1 | ≥3:1 |
| Aviso TOC #51452f / #faf7ef | 8.75:1 | AA/AAA |
| CTA #fff / #39444d | 9.96:1 | AA/AAA |
| CTA hover #fff / #202a33 | 14.58:1 | AA/AAA |
| Botón módulo #fff / #454b50 | 8.84:1 | AA/AAA |
| Hover tarjeta: borde #92989d / fondo #f6f7f7 | 2.72:1 | Inferior a 3:1 si el borde comunica el estado |
- Mejora delimitada: cambiar solo el borde hover de tarjeta a #7d8389 (3.57:1 frente a #f6f7f7); texto y fondo se mantienen.
- No hay atributos disabled ni aria-disabled en index/M1–M10; la hoja no define estilo :disabled. No se inventa un estado visual deshabilitado.
- Los bordes base #d8dadd son separadores decorativos; no se usan como indicador único de foco/estado.
**Limitaciones:** el contraste se calcula sobre colores declarados, no sobre capturas/composición renderizada. Falta revisión visual de texto incrustado en imágenes y prueba de navegador/lector de pantalla.


### MAN-UX-RESP-126 — implementación de tabla M1 y contraste hover
- M1: la tabla de cuatro columnas queda dentro de `.table-scroll.table-scroll--wide`, región accesible con nombre y tabindex=0.
- CSS: overflow-x auto, overscroll-behavior-inline contain, momentum scrolling y min-width 520px para la tabla ancha; foco visible de 2px.
- `.module-card:hover` conserva fondo y cambia únicamente border-color a #7d8389; contraste calculado 3.57:1 sobre #f6f7f7.
- M8 no se modifica y conserva su tabla fluida de dos columnas.
- Pruebas estáticas PASS: texto M1 idéntico, IDs/hrefs/src preservados, una sola tabla dentro de wrapper; M8 no envuelta; CSS braces balanceados; no hay reglas duplicadas.
- Contraste tras cambio: hover tarjeta 3.57:1; combinaciones restantes conservan ratios documentados en MAN-125.
- Pages build/deploy y Code Review pendientes. Prueba real 320/375/768/851/1280 y lector de pantalla pendiente.


### MAN-UX-A11Y-127 — Code Review de tabla responsive y contraste
- Commit revisado: 1d5d12922c32cb0fbef874677cd04c5076dc3707.
- Blocking issues: ninguno.
- Non-blocking: prueba real en 320/375/768/851/1280 px y lector de pantalla pendiente; no se sustituye con build de Pages.
- Nitpicks: ninguno que requiera corrección.
- M1: wrapper `.table-scroll` con role=region, aria-label, tabindex=0, overflow-x:auto y ancho mínimo de 520px para cuatro columnas.
- M8 permanece sin wrapper por ser tabla de dos columnas.
- El foco del wrapper tiene outline de 2px; no se depende solo del scroll táctil.
- Hover de tarjeta cambia únicamente borde a #7d8389; ratio calculado 3.57:1 frente a #f6f7f7.
- Texto, imágenes, links e IDs M1 preservados; CSS balanceado y sin reglas duplicadas.
- GitHub Pages build/deploy run 46724558028: success.
- **Resultado:** Code Review favorable. No requiere cambios adicionales de código.


### MAN-UX-A11Y-128 — preparación de inspección visual de imágenes con texto
- El inventario de `assets/images/` contiene 84 PNG, 34,768,748 bytes en total.
- La auditoría de color CSS ya cubre estados de interfaz; quedan gráficos y texto incrustado en imágenes, que requieren inspección de los originales.
- El workflow `.github/workflows/extraccion-fuentes.yml` (blob e4458224038fe1da4569e4bd7dcd5cb92385fd8b) actualmente copia ocho PNG seleccionados y genera manifiesto SHA-256. Se ampliará temporalmente la extracción a los 84 PNG para inspección completa.
- El artifact existente incluye extracción DOCX/PDF y medios; sumar 34.8 MB de PNG mantiene el alcance razonable. El artifact se conserva cinco días y no altera archivos fuente.
- Plan de inspección: crear hojas de contacto por módulo/categoría, revisar individualmente diagramas con texto, tablas incrustadas, etiquetas de cables, advertencias y gráficos; registrar legibilidad a escala, contraste y contexto.
- No se editarán, recomprimirán, reemplazarán ni eliminarán imágenes durante la inspección. Las recomendaciones se separarán de cambios que requieren aprobación técnica/editorial.
- No se puede confirmar legibilidad a 320/375 px sin navegador; se registrará como límite de la inspección de archivo.


### MAN-UX-A11Y-129 — extracción dinámica de PNG
- El workflow deja de usar una lista fija de ocho nombres y enumera todos los PNG presentes en `assets/images/`.
- Cada original se copia sin transformación a `extraccion/web_assets/`; el manifiesto TSV registra nombre, bytes, SHA-256 y estado de copia/error.
- Se conserva la extracción DOCX/PDF, el artifact `fuentes-extraidas` y su retención de cinco días.
- La ejecución por push se activará al modificar el propio workflow. La revisión visual queda pendiente del artifact.


### MAN-UX-A11Y-130 — corrección del formato TSV
- Run MAN-129: 46725421732 completó success y copió los 84 PNG (34.8 MB).
- La inspección del artifact detectó que el manifiesto contenía los separadores `\\t` y `\\n` como texto literal en lugar de tabuladores/saltos de línea reales. Los datos y hashes podían recuperarse, pero el archivo no era TSV estándar.
- Se corrige el workflow para construir el manifiesto con `chr(9)` y `chr(10)`, evitando problemas de escape en YAML/Python.
- Se regenerará el artifact y se validará con lector TSV estándar y SHA-256 84/84 antes de inspeccionar.


## MAN-CP-UX-AUD-131 / MAN-UX-NAV-131 — incidencia del botón Contenido en la portada
**Fecha:** 2026-12-01. **Rama:** `redesign/manual-ux-2026-11-30`. **Commit base:** `1ac7aa8e94079b4181aefbc7b755464722f55bd0`.

- **Reporte:** en la página de inicio, el botón «Contenido» no despliega la barra lateral.
- **HTML — `index.html`:** el botón `#manual-nav-toggle` declara `aria-controls="manual-sidebar"` y `aria-expanded="false"`; el panel `#manual-sidebar` y el contenedor `.manual-layout.portal-layout` existen. El script `assets/js/navigation.js` se carga con `defer`.
- **JavaScript — `assets/js/navigation.js`:** la inicialización ocurre en DOMContentLoaded; exige sidebar, TOC, toggle y layout. Registra click en toggle y click delegado en layout. `openMenu` añade `is-open`/ `nav-open`, actualiza atributos ARIA y enfoca el primer enlace. `closeMenu` retira clases y sincroniza ARIA. En la portada `currentModule=0`, por lo que `updateToggleState` conserva el texto «Contenido».
- **CSS — `assets/css/style.css`:** existen reglas específicas para ocultar `.portal-sidebar`, mostrar `.portal-sidebar.is-open`, capa de fondo `.portal-layout.nav-open:after` y posicionamiento del botón/panel. Debe verificarse el orden completo de cascada y los estilos genéricos heredados.
- **Hipótesis a verificar, no conclusiones:** propagación del click hacia el listener de layout; diferencias de target cuando se pulsa el SVG/span; conflicto de cascada/visibilidad/z-index; estado de inicialización o selección DOM. El listener de layout contiene una exclusión `toggle.contains(event.target)`, por lo que el cierre inmediato no debe afirmarse sin reproducirlo.
- **Impacto:** bloquea el acceso al índice de módulos desde la portada, tanto en la navegación táctil como con puntero si el fallo es general.
- **Dependencias:** estructura del portal en index, estilos compartidos y script de navegación usado también por módulos.
- **Riesgo de regresión:** afectar menú lateral de los módulos, foco, Escape, clic exterior, carga asíncrona del TOC y comportamiento responsive.
- **Estado:** auditoría estática preliminar; no se ha reproducido en navegador ni se ha modificado código. La organización bloqueó previamente Chromium/localhost; se respetará esa restricción.
- **Siguiente:** completar inspección de reglas genéricas y líneas exactas, crear respaldos íntegros y harness aislado antes de cualquier modificación.


### MAN-UX-NAV-132 — resultado de auditoría estática y harness del botón Contenido
- Revisión de `index.html`: `#manual-nav-toggle`, `#manual-sidebar`, `#manual-toc` y `.manual-layout.portal-layout` existen una sola vez; el script `assets/js/navigation.js` está enlazado con `defer`.
- Revisión de `navigation.js`: selectores coinciden con los IDs/clases; listener de click del botón llama a `openMenu/closeMenu`; el listener delegado del layout excluye explícitamente los clicks cuyo target está dentro del botón. Click en SVG/span interno no debe cerrar inmediatamente.
- Revisión de estado: `openMenu` aplica `is-open` y `nav-open`, actualiza `aria-hidden=false` y `aria-expanded=true`, y enfoca el primer enlace. `closeMenu` retira clases y sincroniza ARIA; Escape y click exterior tienen rutas de cierre.
- Revisión CSS: `.portal-sidebar` inicia con `display:none`; `.portal-sidebar.is-open` tiene mayor especificidad y declara `display:block`. La capa `.portal-layout.nav-open:after` usa z-index 55, panel 60 y botón abierto 65. No se encontró una regla posterior que anule la visibilidad del panel.
- Harness determinista de flujo (lógica de apertura/cierre y propagación replicada): PASS para click en botón, click en descendiente SVG, cierre por segundo click, click exterior, sincronización ARIA y restauración de foco.
- No se detectó una causa estática que explique la incidencia; no se atribuye el fallo a propagación ni a z-index sin reproducción real.
- No se modificó código. Sigue pendiente probar el DOM/CSS renderizado en navegador autorizado, incluyendo consola y errores de carga del script.


### MAN-UX-A11Y-133 — inspección visual de texto incrustado y mejora de alt
**Extracción verificada:**
- Run 46726135924, conclusión success; artifact ID 15528437913.
- 84 PNG presentes en `web_assets/`; manifiesto TSV parseado con 84 filas y cuatro columnas; todos los estados COPIADA.
- Verificación independiente de tamaño y SHA-256: 84/84 correctos.
- El run anterior 46725421732 contenía escapes literales; el workflow fue corregido en MAN-130 y el artifact posterior sí es TSV válido.
- GitHub Pages run 46726134231: build/deploy success.
**Inspección visual:**
- Se generaron hojas de contacto para los 84 PNG y se ampliaron imágenes con tablas de pines, mapas de cableado, relés, posiciones de llave, testigos, diagramas de habitáculo, formularios y secuencias de empalme.
- `m1_inspeccion_de_vehiculo_12.png`: el alt anterior omitía rejilla de ventilación, control de parabrisas, guantera, alfombra, freno de mano, palanca de cambios y encendedor. MAN-133 amplía el alt con los rótulos visibles; no cambia la imagen ni contenido técnico.
- `m1_modelos_de_gps_y_sus_funciones_8.png`: discrepancia GV58LAU entre tabla incrustada (naranja IN1/OUT3, amarillo OUT2, verde OUT1, blanco IGN, negro GND, rojo VIN) y lista HTML contigua (naranja Pánico, amarillo Apertura, verde Bloqueo, blanco Ignición, rojo Positivo, negro Negativo). Requiere validación técnica/OEM por variante; no se modifica.
- `m1_modelos_de_gps_y_sus_funciones_11.png`: el gráfico GV75W incluye señales VIN, GND, IN1, IGN, OUT, LATCH_OUT, TXD, RXD, USB_VBUS, USB_DM y USB_DP; la lista HTML cercana refleja solo parte. Cotejo pendiente.
- `m1_modelos_de_gps_y_sus_funciones_6.png`: tabla de pines GV310LAU; listado textual posterior debe cotejarse para confirmar cobertura de todas las señales.
- `m1_inspeccion_de_vehiculo_7.png`: posiciones Lock, Accesorios, Ignición y Start; alt y procedimiento cercano cubren los estados.
- `m1_inspeccion_de_vehiculo_11.png`: testigos y aviso de registrar testigos activos; alt enumera testigos y el texto HTML cercano cubre la acción.
- `m1_inspeccion_de_vehiculo_14.png`: alt recoge las seis funciones rotuladas.
- `m1_inspeccion_de_vehiculo_4.png`, `_5.png`, `_21.png`, `_22.png`: formularios/etiquetas exteriores; verificar equivalencia textual completa antes de considerar accesible el contenido.
- `m2_empalmes_3.png`: secuencia visual con pasos y rótulos; alt resume, no sustituye instrucciones. Requiere cotejo con fuente antes de descripción larga.
- `m2_configuracion_del_relee_3.png`, `_4.png`, `_5.png` y `m2_empalmes_1.png`: diagramas de relé/polaridad y nota manuscrita L200; bloqueo técnico MAN-SRC-007. No transcribir ni alterar.
**Límite:** la inspección de archivo no confirma legibilidad a 320/375 px ni conformidad WCAG de texto rasterizado. Requiere navegador autorizado y medición por región.


### MAN-UX-A11Y-134 — Code Review del alt del diagrama de habitáculo
- Commit revisado: `4d5fc5e528ebfe093889fffa391d9b093a8327cf`.
- Blocking issues: 0. Non-blocking de código: 0. Nitpicks: 0.
- El alt actualizado describe los rótulos visibles principales sin añadir instrucciones técnicas.
- Comparación contra respaldo: al retirar la sustitución del alt, el HTML vuelve a ser idéntico al archivo base; src, IDs, hrefs, orden de imágenes y texto visible preservados.
- El atributo nuevo aparece una sola vez; el anterior ya no aparece.
- GitHub Pages run 46728047756: build/deploy success.
- **Resultado:** Code Review favorable. No requiere cambios adicionales.
- Lector de pantalla y vista a escala móvil siguen pendientes de navegador autorizado.


### MAN-UX-IMG-135 — implementación de rutas de imágenes en presentaciones
- Respaldos de inicio: `presentaciones/Capacitacion_Tecnica_GPS.html` blob SHA `1554c1a404ed27b1e8b994b6a2972ac40089a8ba`; `presentaciones/Plantilla.html` blob SHA `020d97192811589dadfd2f861b31c187e7edad8c`.
- Capacitacion_Tecnica_GPS.html: 11 referencias antiguas `../images/` (2 logotipos y 9 imágenes didácticas).
- Plantilla.html: 2 referencias antiguas al logotipo.
- Las 13 referencias tienen archivo equivalente existente en `assets/images/`; no existe directorio raíz `images/`.
- Se reemplazó únicamente el prefijo por `../assets/images/`; nombres de archivo y demás atributos quedan intactos.
- Pruebas estáticas: 13/13 rutas nuevas existen en el árbol Git; 0/13 prefijos antiguos; atributos alt, IDs, hrefs y texto visible preservados; al revertir el prefijo, ambos HTML coinciden con sus respaldos.
- Code Review y Pages build/deploy pendientes.


### MAN-UX-IMG-136 — Code Review de rutas de presentaciones
- Commit revisado: `f7f0b096316c7e62ff0cf5dab2be8a41c6513203`.
- Blocking issues: 0. Non-blocking funcionales: 0. Nitpicks: 0.
- Capacitacion_Tecnica_GPS.html: 11/11 rutas ahora apuntan a `../assets/images/`.
- Plantilla.html: 2/2 rutas ahora apuntan a `../assets/images/`.
- Las 13 rutas resuelven a archivos versionados; los 13 recursos originales se conservan.
- Al revertir únicamente el prefijo en ambos archivos, el contenido coincide exactamente con los respaldos.
- Texto, alt, IDs, hrefs, clases y estructura preservados.
- GitHub Pages run 46728537038: build/deploy success.
- **Resultado:** Code Review favorable; no requiere cambios adicionales.
- Visualización real en navegador de las presentaciones sigue pendiente de entorno autorizado.


### MAN-UX-EDT-137 — corrección acotada del glosario M1
- Respaldo: `modulos/modulo1.html`, blob `4fa1344f4ef3ff9a2d82d9f6158cea9616b3bdfe`.
- El glosario HTML contiene 18 entradas; la secuencia omitía 15 y repetía 17. Se corrige a 1–18: «Pruebas manuales» pasa a 15 y «Pruebas» a 16; «Orden de Trabajo» conserva 17 y «Datos de Orden de Trabajo» conserva 18.
- Errata `aLTErnativo` corregida a `alternativo`.
- Cotejo de fuente: el PDF fuente disponible (Parte I, p. 8) contiene 14 términos con redacción/orden distintos. No es una equivalencia completa del glosario web de 18 entradas; por eso no se reescriben ni eliminan definiciones. Los términos añadidos y diferencias terminológicas permanecen pendientes de validación editorial.
- Pruebas estáticas: secuencia 1–18 continua; errata anterior 0; nueva forma 1; texto restante, IDs, hrefs, src y estructura preservados.
- Alcance exclusivamente editorial/ordinal; sin cambios técnicos.


### MAN-UX-EDT-138 — Code Review del glosario M1
- Commit revisado: `a5acbcee9ae8ae72e9e6c89b6910c71c4e681da3`.
- Blocking issues: 0. Non-blocking de código: 0. Nitpicks: 0.
- Numeración de 18 entradas consecutiva 1–18; la errata `aLTErnativo` ya no aparece.
- Comparación inversa de los tres cambios de texto coincide exactamente con el respaldo: dos ordinales y una errata.
- Definiciones, estructura, IDs, hrefs y src preservados.
- GitHub Pages run 46729186813: build/deploy success.
- **Resultado:** Code Review favorable. No requiere cambios adicionales.
- Pendiente editorial separado: cotejar los cuatro términos añadidos y diferencias de definiciones con fuente aprobada; no se cierra la revisión terminológica integral.


### MAN-UX-EDT-138 — Code Review del glosario M1
- Commit revisado: `a5acbcee9ae8ae72e9e6c89b6910c71c4e681da3`.
- Blocking issues: 0. Non-blocking de código: 0. Nitpicks: 0.
- Numeración de 18 entradas consecutiva 1–18; la errata `aLTErnativo` ya no aparece.
- Comparación inversa de los tres cambios de texto coincide exactamente con el respaldo: dos ordinales y una errata.
- Definiciones, estructura, IDs, hrefs y src preservados.
- GitHub Pages run 46729186813: build/deploy success.
- **Resultado:** Code Review favorable. No requiere cambios adicionales.
- Pendiente editorial separado: cotejar los cuatro términos añadidos y diferencias de definiciones con fuente aprobada; no se cierra la revisión terminológica integral.


### MAN-CP-UX-AUD-139 — continuación de trazabilidad visual de preinstalación y limpieza
**Fecha:** 2026-12-01. **Rama:** redesign/manual-ux-2026-11-30. **Commit base:** 0b17e79e2d56c6cf183e6fc9a9ff36f6dd4ae4ce.

- Se retoma MAN-UX-IMG-072 como siguiente actividad indicada por MAN-CP-UX-AUD-138.
- El árbol Git actual confirma 84 PNG en assets/images/; las imágenes 8 y 10 de M3 están colocadas en los bloques de baterías serie/paralelo y selección de relé. Los métodos de verificación de voltaje continúan sin figura específica verificada.
- M5 contiene recursos de arnés/conector/cables trenzados (imágenes 7/9/10), pero no se confirma una figura comparativa coaxial/fibra óptica.
- Los recursos intro_manual_borrador_i_1.png y tracklink_logo.png siguen sin referencia HTML localizada según inventario previo. No se puede deducir su contenido/uso desde sus nombres; no se asignan ni eliminan.
- presentaciones/Modulo 1.pdf existe en el árbol. El PPTX Modulo1_Presentacion_3_Pre_Instalacion.pptx citado en auditorías históricas no está versionado en el árbol actual.
- El conector GitHub rechaza los blobs PNG/PDF/PPTX binarios al intentar decodificarlos como UTF-8. No se obtuvo inspección visual nueva ni hash visual de candidatos. No se cambió HTML, CSS, JS ni ningún activo.
- **Riesgo:** añadir/reutilizar una figura sin inspección podría asociarla a un procedimiento incorrecto; incorporar limpieza final sin cotejar la fuente podría omitir instrucciones o alterar el flujo de entrega.
- **Resultado:** avance de inventario y trazabilidad; la tarea permanece abierta. Plan UX031 creado. No se presenta como prueba completada.


### MAN-CP-UX-AUD-140 — auditoría de higiene y limpieza final
**Fecha:** 2026-12-01. **Rama:** redesign/manual-ux-2026-11-30. **Commit base:** 50bcd427a984104a9e084e67e7110ad7d92ea73b.

- Fuente primaria: `documentos/fuentes/Manual Borrador_parte III.docx`, apartado 4.4 «Higiene y Limpieza Durante y Después de la Instalación»; cotejada con `Manual Borrador.pdf`, página impresa 37 (página renderizada 37 del PDF).
- Fuente cruzada: `Manual Borrador_parte VII.docx` remite explícitamente a «Unidad VI, sección 4.4», confirmando el destino dentro de la unidad de desmontaje.
- Hallazgo: `modulos/modulo6.html` (líneas 1–116) presenta apartados 6.1, 6.2 y 6.3; no contiene higiene/limpieza ni verificación final del área de trabajo.
- Estructura auditada: tres botones `.accordion`, tres paneles con ID, una sección principal y un solo `<main>`. La corrección se limitará a añadir el apartado 6.4 dentro de la sección existente; no requiere cambios JS/CSS.
- Respaldo exacto previo: blob SHA `3e1cb5c85845d0cb7c74ae3f41ec55d654949a52` (contenido íntegro de `modulos/modulo6.html`, antes de cualquier edición). No se versiona el respaldo temporal.
- Hallazgo visual paralelo: `Manual Borrador_parte III.docx_media/image22.png` es una comparación coaxial/fibra (865×594; 415,107 bytes; SHA-256 `a92f9b69a90833e5d70aa74e70767246d11922c24eb822d2d5af550d0c337d93`), pero contiene marca de agua «teachoo». No se reutiliza ni se recorta para publicación mientras no se confirme licencia/derechos. La foto de cable del mismo documento tampoco se incorpora sin trazabilidad de derechos.
- Riesgo: reproducir una figura con marca de agua o sin licencia puede introducir material de terceros no autorizado; omitir la limpieza final deja incompleto el cierre de la unidad.
- M6: 116 líneas; sección principal de desmontaje, tres botones .accordion (6.1–6.3), tres paneles con ID único y un único <main>. CSS compartido y main.js gestionan acordeones; la adición se limitará a un cuarto par botón/panel 6.4 dentro de la misma sección.
- **Decisión:** se autoriza únicamente la incorporación textual del contenido de higiene/limpieza respaldado por la fuente, como 6.4 en M6. Las figuras coaxial/fibra y voltaje quedan abiertas hasta verificar derechos y localizar un recurso apto.


### MAN-CP-UX-AUD-141 — implementación y Code Review de higiene final
**Fecha:** 2026-12-01. **Rama:** redesign/manual-ux-2026-11-30. **Commit base:** e5f8d171c31357b60e5f78865d882b8a78ce180d.

- Se implementa MAN-UX-EDT-140 en `modulos/modulo6.html`: acordeón 6.4 y panel `m6-higiene-limpieza`.
- El texto se coteja con DOCX Parte III sección 4.4 y PDF p.37; DOCX Parte VII confirma su ubicación en Unidad VI.
- Code Review: favorable. No se detectan cambios fuera del alcance; 6.1–6.3, sus IDs y contenido permanecen intactos. No se modifican CSS/JS ni otros módulos.
- Pruebas estáticas: {"accordionCount":4,"panelCount":4,"ids":["m6-herramientas-desmontaje","m6-procedimiento-general-desmonte","m6-prevencion-danos-esteticos","m6-higiene-limpieza"],"mainCount":1,"closingMainCount":1,"insertedOnce":true,"priorContentPreserved":true,"requiredPhrases":true}.
- La figura coaxial/fibra se mantiene excluida por marca de agua Teachoo y derechos no confirmados. No se añade imagen.
- Browser test real no ejecutado; queda pendiente de entorno autorizado.
- **Resultado:** MAN-UX-EDT-140 completada en código y revisión estática; MAN-UX-IMG-072 permanece parcialmente abierta por las figuras pendientes.


### MAN-CP-UX-AUD-142 — cotejo del glosario M1 con fuente Parte I
**Fecha:** 2026-12-01. **Rama:** redesign/manual-ux-2026-11-30. **Commit base:** fed85c94397c76252f43557513a24ca5a53186f0.

- Fuente primaria: `Manual Borrador_parte I.docx`, sección 3 «Términos y conceptos claves», y `Manual Borrador.pdf`, página impresa 8. Ambas contienen 14 términos.
- `modulos/modulo1.html`, acordeón «3. Glosario de Términos y Conceptos Claves» (líneas 241–371), contiene 18 entradas numeradas. La numeración 1–18 ya fue corregida en MAN-UX-EDT-137.
- Correspondencia: HTML 1–4 ↔ fuente 1–4; HTML 6–10 ↔ fuente 5–9; HTML 15 ↔ fuente 11; HTML 17 ↔ fuente 13. Las etiquetas coinciden en lo esencial, con variaciones de redacción.
- Diferencias de denominación/alcance: HTML 11 «Ubicación y Telemática» amplía/combina fuente 10 «Ubicación (Pooling)»; HTML 16 «Pruebas» generaliza fuente 12 «Pruebas de Plataforma»; HTML 18 «Datos de Orden de Trabajo» cambia el alcance de fuente 14 «Datos de instalación».
- Entradas web adicionales: HTML 5 «Homologación», 12 «GSM/LTE», 13 «LBS (Location Based Services)» y 14 «Plataforma de Monitoreo». GSM/LTE y Plataforma de Monitoreo aparecen como conceptos en la introducción de DOCX/PDF Parte I, aunque no forman parte de la lista de 14 términos; Homologación y LBS no se localizaron en el texto extraído de DOCX I–VII ni en el PDF consultado.
- El material fuente no autoriza a eliminar automáticamente las cuatro entradas añadidas ni a reemplazar las definiciones web: varias se apoyan en conceptos explicados fuera del glosario. Tampoco permite considerar equivalentes las entradas 11, 16 y 18 sin validación editorial.
- **Decisión:** no modificar el glosario. Mantener las entradas suplementarias temporalmente y solicitar validación editorial de las cuatro incorporaciones y de las tres diferencias de alcance antes de normalizar. La corrección de numeración/errata sigue válida.
- Code Review del contenido no aplica porque no hubo cambios funcionales. No se ejecutaron pruebas de navegador.


### MAN-CP-UX-AUD-143 — auditoría comparativa de densidad M6/M8/M9/M10
**Fecha:** 2026-12-01. **Rama:** redesign/manual-ux-2026-11-30. **Commit base:** 01860c8a2c8de49e1db7399abaa24461ba7c42c0.

**Fuentes:** artifact `fuentes-extraidas`, GitHub Actions run `46716821513`, head `78da443f32c95a52ef95002c202da40ff3630279`; textos DOCX de Partes II–VII. Se citan títulos y apartados, no números de página DOCX que el extracto no conserva.

| Módulo | Estado HTML | Fuente pertinente | Hallazgo |
|---|---|---|---|
| M6 Desmontaje | 158 líneas; 4 acordeones; 0 imágenes. 6.1: tres herramientas; 6.2: tres pasos; 6.3: un párrafo; 6.4: limpieza añadida. | Parte II: «Durante el desmontaje»/«Precaución de uso»; Parte III: 1.2–1.6 (herramientas plásticas, clips/tornillos ocultos, fuerza gradual, desconexión y almacenamiento); Parte VII: 8.8 «Verificación Post Instalación». | **Cobertura parcial.** La fuente describe más técnicas y controles de reinstalación/inspección que los tres apartados iniciales de M6. 6.4 ya cubre limpieza, no la secuencia de desmontaje/reinstalación. |
| M8 Configuración y diagnóstico | 89 líneas; 1 acordeón; tabla con dos fallas («Sin GPS», «No reporta»); 0 imágenes; 1 párrafo. | Parte VII: «2. Fallas comunes de la instalación», flujo de diagnóstico, «El vehículo no enciende después de realizar el corte», causas, diagnóstico, fusibles y fallas de periféricos. | **Omisión sustancial.** La fuente contiene diagnóstico mucho más amplio que la tabla web de dos filas. Los pasos de intervención de relay/corte/fusibles requieren revisión técnica. |
| M9 Casos especiales | 89 líneas; 2 acordeones; una imagen decorativa HV; una advertencia HV y un caso breve de parabrisas térmico. | Parte V: Push Start y bombas; Parte VI: 6.5.6 vehículos no aptos y restricciones de bloqueo; Parte VII: 11 «Instalaciones en vehículos no convencionales». | **Cobertura insuficiente.** Las fuentes cubren restricciones y factibilidad de vehículos no convencionales que no están desarrolladas en M9. Priorizar seguridad y revisión técnica. |
| M10 Fabricantes | 79 líneas; 3 acordeones; 3 párrafos breves VAG, Toyota/Lexus y BMW/Mini; 0 imágenes. | Partes V–VI contienen menciones puntuales a VW/Audi/BMW y vehículos de alta gama, pero no se localizó procedimiento OEM específico que sustente las afirmaciones actuales para las tres agrupaciones. | **Soporte OEM insuficiente.** No se confirman las notas sobre reposo, gestión de energía o batería híbrida con documentación por modelo/año/mercado. |

**Riesgos y decisiones**
- M6: ampliar flujo de desmontaje/reinstalación con Parte III y checklist 8.8, sin duplicar recepción/entrega.
- M8: estructurar por síntoma, causa, verificación y solución; separar diagnóstico no invasivo de intervención eléctrica.
- M9: distinguir seguridad general, factibilidad de instalación y autorización de bloqueo; no omitir restricciones.
- M10: verificar cada afirmación con manual/boletín OEM por modelo, año, versión y mercado; no generalizar por marca.
- No se trasladan pasos de relay, corte, Smart Key, fusibles o HV sin aprobación técnica/OEM.

**Resultado:** la brevedad no se confirma como intencional en M6/M8/M9. M10 requiere trazabilidad OEM específica. Auditoría comparativa completada; sin cambios HTML ni contenido técnico. MAN-UX-CONT-089 permanece abierta hasta aprobación, implementación y pruebas.


### MAN-CP-UX-AUD-144 — recuperación verificable de fuentes y cotejo de periféricos Parte VII
**Fecha:** 2026-12-01. **Rama:** redesign/manual-ux-2026-11-30. **Commit base:** f37123fcad4656cefda68ac94d4282db8487256f.

**Artefacto:** GitHub Actions `fuentes-extraidas`, artifact ID `15526130421`; ZIP 140 MiB, 280 entradas, SHA-256 `f0e44a537446c75d1db232f9c276a20c5492662c583f104bfc87e60f6536f820`. Contiene texto de DOCX Partes I–VII, medios gráficos DOCX, texto del PDF y 40 páginas renderizadas (PNG), 8 PNG de `web_assets` y `web_assets_manifest.tsv`. Medios DOCX por parte: I 15, II 33, III 60, IV 36, V 31, VI 25, VII 23; total 223. Extracción íntegra de contenido binario verificada por inventario, no se afirma que los 223 medios hayan sido inspeccionados visualmente.

**Cotejo de Parte VII con módulos web:**
| Tema fuente | Evidencia de Parte VII | Módulos consultados | Hallazgo / riesgo |
|---|---|---|---|
| Micrófono: conexión, ubicación y servicio | Soldadura/aislamiento; ubicaciones sugeridas; servicio a solicitud del cliente y confidencialidad | M2, M4, M5, M7, M9, M10 | M2 solo indica compatibilidad general de audio; M4 menciona micrófono en lista de componentes. No hay apartado de instalación/privacidad. Requiere revisión de consentimiento, política interna y seguridad respecto de airbags/cortinas antes de definir contenido publicable. |
| Parlante | GV300W/GV310LAU; rojo +, negro GND; blanco→pin 9 morado, azul→pin 10 morado/negro | M2 y M4 | M2 menciona pines 9/10 como audio; M4 describe el arnés, pero no el cableado del parlante. Falta detallar la conexión periférica; no se valida pinout solo por el texto fuente. |
| Buzzer | Negro GND; rojo a salida programable; referencia habitual pin 7/café | M2 y M4 | No aparece el periférico ni pin 7 en los fragmentos consultados. Requiere confirmar modelo, firmware, función programable, capacidad de salida y documentación OEM. |
| Sensor de temperatura | Requiere módulo adicional; ambos deben configurarse/asociarse | M2 y M4 | No hay procedimiento de conexión en módulos; la frase fuente «La conexión con el arnés del será descrita según la programación...» está incompleta. No inventar pines ni conexión. |
| Sensor de nivel de combustible | Compatible en GV300W/GV310LAU, pero depende del sensor; fuente remite a documentación específica | M2 y M4 | No hay procedimiento genérico seguro; conservar la remisión a manual del sensor/módulo y verificación de compatibilidad. |
| Requisitos generales, sección 7 | 13 grupos: seguridad, identificación, alimentación, GND, empalmes, tendido, GPS, antena, accesorios, relés/bloqueo, no convencionales, pruebas y condición final | M2/M4/M5/M7/M9/M10 | Criterios distribuidos entre módulos; no existe checklist único completo. Parte de los puntos se solapan con 8.8 «Verificación Post Instalación» de Parte VII. Proponer checklist único evitando duplicación. |

**Decisión:** auditoría inicial completada; sin cambios HTML. No se transcriben ubicaciones sensibles ni instrucciones de audio/micrófono hasta confirmar autorización, privacidad y política de servicio. No se añaden pinouts ni procedimientos de sensores sin documentación OEM. MAN-SRC-091 permanece abierta para cotejo integral de medios y contenido; MAN-SRC-096 queda abierta para revisión técnica/editorial y propuesta de checklist.


### MAN-CP-UX-AUD-145 — inicio de matriz de cobertura de requisitos generales
**Fecha:** 2026-12-01. **Rama:** redesign/manual-ux-2026-11-30. **Commit base:** 61e044a6d996bdbc9e180cd4f7169448138fdc69.

Se inicia MAN-SRC-097 / UX035. Auditoría estructural de M1–M10 realizada mediante headings y acordeones; fuente Parte VII extraída y revisada en secciones 7, 8.8 y 8.9. La sección 7 define 13 grupos; 8.8 contiene un checklist final de cinco bloques (pruebas manuales, dispositivo/componentes, reinstalación de paneles, inspección visual, herramientas/limpieza); 8.9 desarrolla requisitos de aceptación y se solapa con la sección 7. La propuesta deberá conservar 8.8 como checklist operativo y no duplicar casillas en módulos; mapear enseñanza detallada a los módulos temáticos y registrar brechas. Sin cambios HTML.


### MAN-CP-UX-AUD-146 — matriz de cobertura de los 13 requisitos de instalación
**Fecha:** 2026-12-01. **Rama:** redesign/manual-ux-2026-11-30. **Commit base:** 31ae406c6ed998fd0256cf00f55254d7872b8a3f.

Se completó el cotejo de los 13 grupos de Parte VII sección 7 con los headings y acordeones de M1–M10. Resultado: 11 grupos con cobertura parcial; grupo 7 (instalación del GPS) y grupo 8 (antena GPS) con cobertura insuficiente; grupo 10 (relés/bloqueo) presente con reserva técnica/OEM. La matriz documenta correspondencia y brecha individual por requisito.

**Hallazgo de checklist:** Parte VII 8.8 contiene cinco bloques de verificación final; no se encontró una copia equivalente en la web. M4 sección 20 «Estándares de Calidad y Protocolo de Entrega» actualmente solo contiene tres fotografías de certificación. Se recomienda alojar 8.8 una sola vez en M4 sección 20; 8.9 se tratará como fuente de criterios que complementa la sección 7, sin publicarlo como segunda lista. M3 conserva documentación; M6 limpieza; M8 diagnóstico; M5 seguridad; M7 relés; M9/M10 casos especiales.

Sin cambios HTML. No se añadieron procedimientos ni valores técnicos. La auditoría no incluye inspección visual completa de imágenes ni validación OEM. La matriz y secuencia editorial quedan en documentos de gestión para aprobación.


### MAN-CP-UX-AUD-147 — inicio de ampliación editorial M3/M4
**Fecha:** 2026-12-01. **Rama:** redesign/manual-ux-2026-11-30. **Commit base:** 562809f8ce38682efa168a821d0979414c6b4412.

Auditoría de M3/M4 frente a Parte VII §7.6, §7.7 y §8.3. M4 sección 10 planifica ubicación del GPS para calcular longitud y agrupar el arnés, pero no desarrolla tendido/sujeción/protección ni fijación y condiciones de ubicación del equipo. M4 sección 13 ya aborda terminales de anillo/horquilla, contacto directo con metal del chasis y efecto de recubrimientos; se conserva sin duplicar. M3 describe la orden de trabajo y contiene el rótulo «Información del dispositivo GPS», pero no enumera de forma textual IMEI, SIM, funciones instaladas, observaciones y condiciones particulares. Respaldos previos: M3 blob 96196b4985c0036f831562b8489dd6993e2b1477; M4 blob d4e5876d1f2097e914269c9d26768298b7fd3f36. Sin cambios HTML en este checkpoint.


### MAN-CP-UX-AUD-148 — implementación editorial M3/M4 y revisión estática
**Fecha:** 2026-12-01. **Rama:** redesign/manual-ux-2026-11-30. **Commit de implementación:** bc394856634b3378a86ce170c02f17e98fc5a1a3.

Se añaden en M4 dos subsecciones basadas en Parte VII §7.6–7.7: distribución/tendido/protección del cableado y ubicación/fijación de la unidad GPS. Se añaden en M3 los campos de registro enumerados en Parte VII §8.3: IMEI, SIM, funciones instaladas, observaciones y condiciones particulares para futuras intervenciones. M4 sección 13 de terminales/tierra no se modificó ni duplicó.

**Respaldo y comparación:** M3 original blob 96196b4985c0036f831562b8489dd6993e2b1477; M4 original blob d4e5876d1f2097e914269c9d26768298b7fd3f36. Al retirar únicamente los bloques añadidos, ambos documentos coinciden exactamente con sus respaldos. Se verificaron 0 IDs duplicados; M3 conserva 15 IDs y M4 8; comprobación de etiquetas HTML sin desbalances ni elementos abiertos. Sin cambios CSS/JS/medios/navegación.

**Estado:** revisión estática favorable; build Pages y prueba real de navegador responsive/teclado pendientes.


### MAN-CP-UX-AUD-149 — inicio del checklist único 8.8
**Fecha:** 2026-12-01. **Rama:** redesign/manual-ux-2026-11-30. **Commit base:** c27be2dcf99386a7b709f9122b955d5e83c129ed.

Se audita M4 sección 20 «Estándares de Calidad y Protocolo de Entrega»: actualmente contiene únicamente el bloque «Fotos de Certificación» con tres elementos (toma de energía, corte de motor y tierra chasis). La Parte VII §8.8 define un checklist de cinco bloques y no se encontró una copia completa en M1–M10. Se decide documentar la propuesta de incorporarlo una sola vez en M4 sección 20, manteniendo las explicaciones temáticas en sus módulos y evitando duplicar el checklist. Respaldo M4: blob cb10dc735cd2bd3e010e082a5e8247b8af39cf01. Sin cambios HTML en este checkpoint.


### MAN-CP-UX-AUD-150 — implementación del checklist único 8.8
**Fecha:** 2026-12-01. **Rama:** redesign/manual-ux-2026-11-30. **Commit de implementación:** be42bd44d32db158ce4baa97ad37340b2263bcd4.

Se incorpora en M4 sección 20 «Estándares de Calidad y Protocolo de Entrega», después de «Fotos de Certificación», el checklist de Parte VII §8.8 con cinco bloques: pruebas manuales (6 puntos), dispositivo/componentes (6), reinstalación de paneles (5), inspección visual (5), herramientas/limpieza (5); total 27 puntos. Se conserva la condición «cuando aplique» para bloqueo, apertura, botón de pánico y periféricos. No se añaden métodos de prueba ni criterios fuera de la fuente.

**Respaldo y revisión:** M4 original blob cb10dc735cd2bd3e010e082a5e8247b8af39cf01. Al retirar únicamente el bloque nuevo, el archivo coincide exactamente con el respaldo. Se verifican 8 IDs, 0 duplicados, 0 desbalances de etiquetas, cinco encabezados de bloque y 27 elementos de lista. CSS, JS, imágenes, IDs y navegación no se modifican.

**Estado:** revisión estática favorable; GitHub Pages y prueba real de navegador responsive/teclado pendientes.


### MAN-CP-UX-AUD-151 — verificación de GitHub Pages M3/M4
**Fecha:** 2026-12-01. **Rama:** redesign/manual-ux-2026-11-30. **Commit de código:** 3a3ad3205a936cd668036052b94b1f65ab3fb787.

GitHub Actions run 46740883106 «pages build and deployment»: conclusión `success` para el commit que contiene las modificaciones de M3/M4 y el checklist 8.8. El commit posterior 226253dbfa938eb07dc04968a1b34ca26396d298 solo actualiza documentación, sin modificar código web. La comparación contra el commit base 562809f8ce38682efa168a821d0979414c6b4412 confirma que el diff funcional se limita a M3 y M4, y los demás cambios corresponden a trazabilidad/planes/checkpoints. No se ejecutó prueba real en navegador, responsive ni teclado; permanece pendiente.


### MAN-CP-UX-AUD-152 — inicio de triage no invasivo M8
**Fecha:** 2026-12-01. **Rama:** redesign/manual-ux-2026-11-30. **Commit base:** 9ecffbf5aeca8517110bd67b542a407ed9f1cc97.

Auditoría de M8: el módulo contiene únicamente dos filas de fallas («Sin GPS», «No reporta») dentro de una tabla; no presenta flujo de diagnóstico ni otras categorías de síntomas. Parte VII incluye proceso general (identificar problema, inspeccionar instalación, realizar pruebas manuales, consultar monitoreo, determinar origen e intervenir solo cuando corresponda), además de fallas de arranque tras bloqueo, periféricos, movimiento con vehículo apagado, botón de pánico, descarga de batería y ruido de relay.

**Límites técnicos:** no trasladar todavía procedimientos de corte/relay/fusibles, restauración de circuitos originales, medición de corriente parasitaria con multímetro en serie, prueba temporal de alimentación a ignición ni procedimientos de batería. La fuente presenta numeración duplicada «2.4» y menciona ±0,60 mA en un contexto que también advierte que no existe un umbral universal; no convertirlo en criterio de aceptación.

**Respaldo M8:** blob edd42d335e336298392c93bc72ee5c87fc104ff9. Sin cambios HTML en este checkpoint.


### MAN-CP-UX-AUD-153 — implementación de triage no invasivo M8
**Fecha:** 2026-12-01. **Rama:** redesign/manual-ux-2026-11-30. **Commit:** 16fc2c17847c038eb76d9da43443361f0fa00438.

Se incorpora en M8 un flujo inicial de seis pasos (confirmación/registro del síntoma, inspección visual sin alterar circuitos, observación de indicadores, consulta con monitoreo, evaluación de evidencia y escalamiento bajo procedimiento autorizado). La tabla se amplía de dos a ocho síntomas, con primera verificación segura para no arranque tras bloqueo, accesorio sin respuesta, movimiento con vehículo apagado, botón de pánico, descarga de batería y zumbido/vibración de relé.

No se publican procedimientos de fusibles, relés, cortes, restauración de circuitos, medición de corriente en serie, alimentación temporal por ignición ni pruebas de batería. Se conserva el límite de no atribuir automáticamente la falla al GPS.

**Respaldo:** M8 original blob edd42d335e336298392c93bc72ee5c87fc104ff9. Revisión estática: 5 IDs, 0 duplicados, 0 desbalances de etiquetas, tabla con 9 filas (encabezado + 8 síntomas). CSS/JS/medios/navegación intactos. GitHub Pages y navegador real pendientes.


### MAN-CP-UX-AUD-154 — GitHub Pages M8
GitHub Actions run 46742053769 «pages build and deployment» concluyó `success` para el commit 16fc2c17847c038eb76d9da43443361f0fa00438, que contiene la ampliación de M8. La revisión real de navegador responsive/teclado no se ejecutó y permanece pendiente.


### MAN-CP-UX-AUD-155 — inicio de factibilidad de vehículos especiales M9
**Fecha:** 2026-12-01. **Rama:** redesign/manual-ux-2026-11-30. **Commit base:** 05b46cca11f3b0aeaf87363504b079e0aae31eff.

M9 actual contiene únicamente una advertencia de no tocar cables naranjas de alto voltaje y un caso sobre interferencia por parabrisas térmico. Parte VII §11 exige evaluación adicional para motocicletas, camiones, autobuses, vehículos refrigerados, híbridos, eléctricos y de alta gama; si no existe información técnica suficiente, se debe detener y consultar el método autorizado. Parte VI §6.5.6 distingue aptitud de instalación GPS y aptitud de bloqueo, y establece que no debe improvisarse un método de inmovilización sin respaldo. Parte V §6.5.1–6.5.2 contiene procedimientos Push Start y corte a bomba con riesgos y restricciones que no se trasladarán sin validación técnica/OEM.

**Decisión:** añadir solo una evaluación general de factibilidad y criterios de suspensión/escalamiento; no publicar conexiones, cortes, pinouts, voltajes, modelos restringidos ni procedimientos de alto voltaje. Respaldo M9: blob 67a5f7872ec32f4f658a6fb7ea8ab835b10a932a. Sin cambios HTML en este checkpoint.


### MAN-CP-UX-AUD-156 — inicio de normalización de M10
**Fecha:** 2026-12-01. **Rama:** redesign/manual-ux-2026-11-30. **Commit base:** 61ba35d91de85e16a7cd24e0879c18119f8aeafe.

Auditoría de M10 y cotejo con fuentes Partes V–VII. M10 afirma: (10.1) que muchos modelos VAG tienen gestión de energía y que la conexión directa a batería puede impedir el modo sleep por detección del sensor de corriente; (10.2) que Toyota/Lexus híbridos usan convertidor DC/DC y que no se debe arrancar otro vehículo desde la batería 12V; (10.3) que la mayoría de circuitos de accesorios BMW/Mini permanecen activos 15–20 minutos. No se localizó respaldo OEM específico para esas afirmaciones.

Parte V solo menciona una configuración de bomba de combustible temporizada en algunos vehículos europeos (Audi/VW/Mercedes/BMW), sin respaldar las afirmaciones de sleep o el intervalo 15–20 minutos. Parte VI §6.5.6 advierte que determinados vehículos de alta gama requieren método de bloqueo comprobado, pero no respalda el dato DC/DC ni instrucciones de arranque auxiliar. Parte VII §11 exige evaluación de factibilidad y consulta de método autorizado cuando falte información.

**Decisión:** reemplazar afirmaciones concretas no verificadas por advertencias generales de consulta OEM por modelo/año/versión y no generalización. No introducir instrucciones eléctricas nuevas. Respaldo M10: blob 1b85816a3525fa4df7f8284d0270ea34745cf688. Sin cambios HTML en este checkpoint.


### MAN-CP-UX-AUD-157 — implementación y Pages de factibilidad M9
**Fecha:** 2026-12-01. **Commit de código:** 61ba35d91de85e16a7cd24e0879c18119f8aeafe.

M9 incorpora evaluación de factibilidad antes de intervenir, criterios de suspensión y categorías de revisión adicional. No se añadieron métodos de bloqueo, pinouts, valores, conexiones Push Start ni procedimientos HV. Comparación inversa contra blob 67a5f7872ec32f4f658a6fb7ea8ab835b10a932a PASS; 6 IDs, 0 duplicados y 0 desbalances de etiquetas. GitHub Pages run 46742798746: SUCCESS. Navegador real pendiente.

### MAN-CP-UX-AUD-158 — normalización editorial de M10
**Fecha:** 2026-12-01. **Commit de código:** 5828ffa0c760f8d182377117331f84cae02bf0d3.

Se reemplazan las afirmaciones no respaldadas de VAG (gestión de energía/sensor de corriente/sleep), Toyota/Lexus (DC/DC y arranque auxiliar) y BMW/Mini (15–20 minutos de accesorios) por cautelas generales de consulta OEM por modelo/año/versión y no generalización. Comparación inversa contra blob 1b85816a3525fa4df7f8284d0270ea34745cf688 PASS; 7 IDs, 0 duplicados y 0 desbalances de etiquetas. No se añaden procedimientos técnicos. Pages y navegador real pendientes.


### MAN-CP-UX-AUD-159 — GitHub Pages M10
GitHub Actions run 46743132684 «pages build and deployment» concluyó `success` para el commit 5828ffa0c760f8d182377117331f84cae02bf0d3, que contiene la normalización editorial de M10. El commit documental c49b22611859968e0fa8198374ae6b0f7390dea7 no altera HTML. La prueba real de navegador responsive/teclado sigue pendiente.


### MAN-CP-UX-AUD-160 — inicio de precisión de desmontaje M6
**Fecha:** 2026-12-01. **Rama:** redesign/manual-ux-2026-11-30. **Commit base:** aa3c1c0a4d2d9bd5b599d1b285cb39f771ddb24b.

M6 ya cubre herramientas de nylon/fibra, tornillos ocultos, conectores periféricos, protección de bordes y limpieza. Se detecta que §6.2 indica «Aplique fuerza firme y constante», mientras que Parte II «Durante el desmontaje» y Parte III §1.4 recomiendan fuerza controlada, presión suave y uniforme, comenzando por una esquina/borde y avanzando alrededor del panel. Parte III §1.5 recomienda revisar orientación del conector, apagar el vehículo antes de desconectar y tomar fotografías para facilitar el armado; §1.6 indica almacenar piezas ordenadamente y guardar tornillos/clips en recipientes. La fuente también pide informar inmediatamente daños accidentales a un superior.

**Decisión:** ajustar únicamente el procedimiento mecánico de desmontaje y manejo de conectores; añadir almacenamiento/registro de daños. No incluir desconexión de batería ni intervención eléctrica. Respaldo M6: blob ea5f17faaf0a8752d6092e9fdc2f385e300fa42e. Sin cambios HTML en este checkpoint.


### MAN-CP-UX-AUD-161 — implementación de desmontaje M6
**Fecha:** 2026-12-01. **Rama:** redesign/manual-ux-2026-11-30. **Commit:** 61588526cfedc667cd3fcfbe404b8b47a175eb61.

Se corrigió M6 §6.2: la fuerza sobre paneles ahora se describe como suave, uniforme y gradual, comenzando por una esquina/borde y revisando fijaciones si no cede. Se amplió la desconexión de periféricos con vehículo apagado, revisión de orientación/seguro, referencia fotográfica y prohibición de tirar de los cables. Se añadió acordeón 6.5 para almacenamiento ordenado de piezas/tornillos/clips y reporte inmediato de daños.

Comparación inversa contra M6 blob ea5f17faaf0a8752d6092e9fdc2f385e300fa42e PASS; 9 IDs, 0 duplicados, 0 desbalances de etiquetas. No se modificaron CSS/JS/medios/IDs existentes/navegación y no se incluyó desconexión de batería. GitHub Pages pendiente.


### MAN-CP-UX-AUD-162 — normalización de continuaciones de tareas
**Fecha:** 2026-12-01. **Rama:** redesign/manual-ux-2026-11-30. **Base:** b059ea0bcc2106bfc318d85a73fd99bde8a0d518.

Se corrigió la distribución de registros de tareas: Tareas_activas_4.md se restauró exactamente desde su blob original 9a1c9e135ae2235c9ea2848aee6f2c21c946d00e (9,827 caracteres); Tareas_activas_3.md se reconstruyó desde su versión base y se añadieron una sola vez MAN-UX-EDT-141/142 (6,096 caracteres); las tareas MAN-UX-CONT-089 y UX038/UX039 se distribuyeron entre Tareas_activas_5.md (5,382 caracteres) y Tareas_activas_6.md (4,274 caracteres). Se eliminaron secciones duplicadas y se preservaron los registros. No se modificó contenido de módulos en este commit.


### MAN-CP-UX-AUD-163 — GitHub Pages M6
GitHub Actions run 46744136947 «pages build and deployment» concluyó `success` para el commit 61588526cfedc667cd3fcfbe404b8b47a175eb61, que contiene la corrección de desmontaje M6. La prueba real responsive/teclado en navegador no se ejecutó y permanece pendiente.


### MAN-CP-UX-AUD-164 — precisión de referencia del build M6
Se corrige la referencia del despliegue: el run 46744136947 ejecutó sobre el commit `b059ea0bcc2106bfc318d85a73fd99bde8a0d518`, que incluye como ancestro el cambio funcional M6 `61588526cfedc667cd3fcfbe404b8b47a175eb61`. El commit `615885...` tuvo un run anterior cancelado; el build SUCCESS corresponde al commit desplegado `b059...`. No cambia el resultado del código, solo se precisa el SHA del despliegue.


### MAN-UX-INTRO-IMG-001 — auditoría inicial de introducción e imágenes (2026-12-01)
- **Rama:** `redesign/manual-ux-2026-11-30`. **Alcance auditado:** `index.html`, `modulos/modulo1.html`, `assets/css/style.css`, registro de tareas y checkpoint; fuentes `Manual Borrador.pdf` y `Manual Borrador_parte I.docx` mediante el artifact `fuentes-extraidas` (ID 15430556642).
- **Respaldos exactos previos:** `documentos/gestion/respaldo/2026-12-01_MAN-UX-INTRO-IMG/` (seis archivos: index, M1, CSS, Auditoría, Tareas_activas y checkpoint). Los blobs fuente fueron registrados antes de cualquier edición funcional.
- **Hallazgo A — introducción omitida:** `index.html` solo presenta un resumen de una frase en el sidebar y un enlace. `modulos/modulo1.html` no contiene la introducción fuente de la página 5 del PDF; comienza con un acordeón «Control documental y presaberes». Por tanto, el contenido completo no está disponible como lectura inicial visible.
- **Hallazgo B — jerarquía M1 incompleta:** el DOCX Parte I estructura Introducción, I-Presaberes (1.1–1.4 y conocimientos para instalación), II-Modelos GPS, III-Herramientas, etc. El HTML M1 mezcla control documental y presaberes y presenta ordinales visibles 1, 3 y 5, con secciones intermedias ausentes/no representadas.
- **Hallazgo C — imágenes:** el artifact contiene 15 referencias de imagen del DOCX Parte I y 14 medios gráficos recuperados (más un medio WDP). El M1 HTML no presenta esas figuras. No se moverán ni publicarán imágenes por nombre de archivo solamente: cada medio debe cotejarse visualmente con su leyenda, sección fuente y módulo destino. Los recursos de terceros con marca de agua se excluyen hasta verificar derechos.
- **Hallazgo D — alcance global:** los registros MAN-UX-005 y MAN-UX-IMG-072/073 dejan pendiente el cotejo imagen por imagen y la correspondencia entre fuentes y módulos. El presente registro no declara completa la auditoría de las 79 figuras del inventario general.
- **Impacto:** pérdida de contexto formativo, introducción incompleta, estructura confusa y figuras ausentes/descontextualizadas; afecta comprensión, navegación y legibilidad responsive.
- **Dependencias:** extracción íntegra del artifact; inventario visual de medios; matriz DOCX/PDF ↔ módulo/sección ↔ archivo web; derechos/licencia; estilos responsive existentes.
- **Siguiente acción autorizada:** restaurar la introducción textual de la página 5 en una sección visible y semántica de M1, conservando literalmente el contenido fuente; después continuar cotejo de figuras antes de mover o incorporar medios.


### MAN-UX-INTRO-IMG-001 — primera corrección aplicada
- **Commit:** `f0154bb2cd4a4cae7ff2438feacfb36ac84ceec3`.
- Se incorporaron en `modulos/modulo1.html` los cuatro párrafos íntegros de la introducción del PDF maestro, p. 5, dentro de una sección semántica visible antes del primer acordeón. No se reescribió ni resumió el texto fuente.
- Verificación estática posterior: sección presente; frase inicial y cierre de fuente presentes; ubicada antes del primer acordeón; 0 IDs duplicados. El conteo global de párrafos M1 incluye los párrafos previos y no se usa como conteo aislado de la introducción.
- La prueba visual real en navegador y la revisión responsive siguen pendientes; la tarea no se cierra.


## MAN-UX-PRESABERES-002 — cotejo de presaberes M1 con DOCX Parte I — 2026-12-01
| Archivo | Líneas / sección | Hallazgo | Dependencias | Impacto |
|---|---|---|---|---|
| modulos/modulo1.html | 113–247; acordeón «1. Control documental y presaberes» | El encabezado de presaberes existe, pero el HTML omite las secciones fuente 1.1 «¿Qué es el Sistema de Rastreo GPS?», 1.2 «Fundamentos de Funcionamiento», 1.3 «Componentes del Sistema en el Vehículo» y 1.4 «Diferenciación de Usos». El contenido comienza directamente con ejemplos SMS y material suplementario, sin desarrollar esos cuatro apartados fuente. | DOCX «Manual Borrador_parte I.docx.txt», secciones I, 1.1–1.4; estructura actual del panel M1. | Brecha de cobertura formativa y pérdida de secuencia conceptual inicial. La incorporación debe conservar el material adicional ya existente y no alterar procedimientos eléctricos. |
| documentos/gestion/respaldo/2026-12-01_MAN-UX-PRESABERES-002/modulos__modulo1.html | Archivo completo | Respaldo exacto previo a la implementación; blob original `d43cc6d5cd886573de047c7fa82b4ed67e538f44`. | MAN-UX-PRESABERES-002 | Permite comparación inversa y reversión controlada. |

**Alcance autorizado:** incorporar únicamente el texto fuente 1.1–1.4 dentro del panel de presaberes, antes del material suplementario actual. Mantener sin cambios la tabla de versiones, SMS, GPS vs. rastreador, glosario y demás módulos. No añadir afirmaciones técnicas nuevas.


### Verificación MAN-UX-PRESABERES-002 — 2026-12-01
- Implementación: commit `27ad18edce2881f300659e97d0f72a7cf6a4367f`, M1 blob `6930f0d7d15e40e23e0407bec4931270306ec667`.
- Comparación contra respaldo exacto `d43cc6d5cd886573de047c7fa82b4ed67e538f44`: el cambio funcional corresponde a la incorporación de los cuatro apartados 1.1–1.4; la tabla de versiones, introducción, contenido SMS y material complementario permanecen.
- Verificación estática: cuatro títulos presentes y ordenados; 0 IDs duplicados; etiquetas HTML con balance correcto; IDs nuevos únicos.
- Code Review estático: 0 blocking issues detectados; 0 non-blocking issues detectados; 0 nitpicks detectados dentro del alcance.
- No se afirma prueba de navegador ni build Pages. La verificación visual responsive/teclado permanece para QA final.
- Estado de MAN-UX-PRESABERES-002: implementación y revisión estática completadas; pendiente QA de navegador global.


## MAN-UX-TOOLS-003 — cotejo de herramientas y figuras de Parte I — 2026-12-01
| Archivo / recurso | Líneas / sección | Hallazgo | Dependencias | Impacto |
|---|---|---|---|---|
| modulos/modulo5.html | 30–118; panel m1_herramientas_necesarias | M5 presenta desarmadores, probador de línea y herramientas manuales. La sección no incluye el multímetro digital ni una figura de este instrumento, aunque el DOCX Parte I, capítulo III, lo presenta como la primera herramienta especializada. | DOCX Parte I capítulo III; recursos image13.png (multímetro) y image14.jpeg (probador de línea); assets m1_herramientas_necesarias_1.png–_6.png. | Cobertura visual/textual incompleta en el apartado de herramientas. |
| assets/images/ | Inventario de assets | Seis recursos m1_herramientas_necesarias_1.png–_6.png existen y M5 los referencia: el primero es probador de línea; los restantes cubren desarmadores y herramientas manuales. No se encontró un archivo con nombre de multímetro ni una referencia de imagen de multímetro en los diez módulos. | M5 HTML y listado real de assets/images en la rama. | La figura de multímetro fuente no está integrada en el sitio; no debe sustituirse por una imagen de herramienta distinta. |
| modulos/modulo3.html | 180–210 | M3 describe medición de voltaje con multímetro y probador de línea en la inspección del vehículo, pero la figura de multímetro pertenece temáticamente al apartado de herramientas de M5; no se debe duplicar sin justificación. | M3 preparación/inspección; M5 herramientas; DOCX Parte I capítulos III y V. | Riesgo de dispersar la misma herramienta en secciones no correspondientes. |

**Alcance autorizado:** recuperar la presentación del multímetro digital en M5 y asociar la figura original image13.png solo cuando el recurso pueda incorporarse sin alterar su integridad. La imagen image14.jpeg representa un probador de línea, ya cubierto por el recurso existente m1_herramientas_necesarias_1.png; se mantiene como referencia comparativa, no se duplica. La descripción funcional debe cotejarse y redactarse sin reproducir indicaciones de medición potencialmente peligrosas sin revisión técnica; en particular, no añadir instrucciones de medición de corriente en serie ni pruebas sobre circuitos energizados. No se modifica M3 en esta tarea.


### MAN-UX-TOOLS-003A — restauración textual segura del multímetro en M5
- El apartado de herramientas carece de una descripción del multímetro digital. Se autoriza añadir una descripción general basada en DOCX Parte I, capítulo III: medición de voltaje, resistencia y continuidad, sin reproducir procedimientos operativos riesgosos.
- Precaución de alcance: no incluir medición de corriente en serie, selección de puntas/terminales, medición sobre circuitos energizados ni valores de referencia; conservar la advertencia de no usar resistencia/corriente sobre circuitos con tensión.
- La figura original image13.png queda separada en MAN-UX-TOOLS-003B, pendiente de verificación de derechos e incorporación binaria. No crear referencia a asset inexistente.


### Verificación MAN-UX-TOOLS-003A — 2026-12-01
- M5 añade una descripción general del multímetro digital antes del probador de línea y una advertencia que impide usar las escalas de resistencia/corriente en circuitos energizados.
- Comparación inversa contra respaldo exacto e09da122aa34692ce3a8252077be9fc3196543c6: el bloque nuevo es la única diferencia funcional; las seis imágenes y el resto del contenido se conservan.
- Verificación estática: heading/ID único; 0 IDs duplicados; etiquetas HTML balanceadas; recurso de probador existente preservado; no se creó una referencia a la figura ausente.
- Code Review estático favorable: 0 blocking issues, 0 non-blocking issues, 0 nitpicks dentro del alcance.
- La subfase visual MAN-UX-TOOLS-003B sigue abierta por incorporación de image13.png y verificación de derechos. No se afirma QA de navegador ni build Pages.


## MAN-UX-IMG-MATRIX-004 — matriz de correspondencia de figuras DOCX Parte I — 2026-12-01
| Fuente | Destino observado | Estado / hallazgo | Dependencias / riesgo |
|---|---|---|---|
| Parte I image1.jpeg (vehículos) | No se localiza referencia inequívoca en M1–M5 | Pendiente de verificar si corresponde a portada/imagen de contexto o si debe excluirse. | No insertar sin propósito editorial y autorización de uso. |
| Parte I image2.jpeg (logotipo Tracklink) | Existen logo_tracklink.png y tracklink_logo.png en assets | Duplicidad de variantes/nombres; falta determinar cuál corresponde a la fuente y dónde se usa. | Riesgo de duplicar marcas y archivos. |
| Parte I image3.png/image5.png (familia y modelos GPS) | M2 usa imágenes m1_modelos_de_gps_y_sus_funciones_1–_8 y _11 | Correspondencia general aparente; requiere cotejo individual por sección y figura, no por nombre. | No reordenar hasta validar visualmente cada figura. |
| Parte I image6.png/image7.png (etiquetas y pinout GV300) | M2 usa figuras _6 y _5 en secciones de pines/conector | Correspondencia parcial; debe verificarse cuál es la etiqueta lateral y cuál es el diagrama del conector. | Riesgo de asignar pinout a modelo equivocado. |
| Parte I image8.png/image9.png (vistas de conector 16 pines) | M2 solo contiene una figura con alt de conector 16 pines (asset _5) | Pendiente confirmar si la figura publicada es una composición que ya representa ambas vistas o si falta una vista fuente. No se concluye omisión sin inspección comparativa. | El pinout no puede alterarse ni reconstruirse. |
| Parte I image10.png (advertencia) | warning_icon.png aparece en módulos | Equivalencia temática probable; falta verificar si es la misma figura y si su uso corresponde a la fuente. | No duplicar sin necesidad. |
| Parte I image11.png/image12.png (GV58LAU/leyenda de cableado) | M2 asset _8 y contenido de GV58LAU | Correspondencia aparente; verificar figura y ubicación exacta. | Evitar mezclar diagramas de modelos. |
| Parte I image13.png (multímetro) | No existe asset ni referencia en M1–M10; MAN-UX-TOOLS-003B | Pendiente por derechos y transferencia binaria. | No enlazar archivo inexistente. |
| Parte I image14.jpeg (probador de línea) | M5 usa m1_herramientas_necesarias_1.png | Cobertura temática existente; no duplicar hasta comprobar si la imagen es la misma o una alternativa autorizada. | Evitar duplicación visual. |

**Criterio de cierre:** matriz completa con revisión visual individual de cada figura, sección destino, correspondencia de modelo y derechos/autoría. Los casos ambiguos quedan como pendientes y no se resuelven por similitud de nombre.


### MAN-UX-IMG-MATRIX-004A — verificación visual de recursos M2/Parte I — 2026-12-01
La inspección visual comparativa corrigió y precisó las correspondencias preliminares:

| Medio fuente DOCX | Recurso publicado | Resultado visual | Decisión |
|---|---|---|---|
| image8.png | assets/images/m1_modelos_de_gps_y_sus_funciones_5.png | Coincidencia exacta de la composición de las dos vistas del conector de 16 pines, numeradas 1–8 y 9–16. | Correspondencia confirmada; no falta una segunda imagen de conector. |
| image9.png e image10.png | assets/images/warning_icon.png | Las dos imágenes fuente muestran el mismo triángulo de advertencia; el icono publicado es visualmente equivalente. | Cobertura confirmada; evitar duplicados. |
| image6.png | assets/images/m1_modelos_de_gps_y_sus_funciones_6.png | Coinciden el modelo GV310LAU, su etiqueta lateral y la tabla de pines. | Correspondencia confirmada. |
| image7.png | assets/images/m1_modelos_de_gps_y_sus_funciones_3.png / _6.png | El recurso _3 muestra el GV300W con su etiqueta y _6 el GV310LAU con la tabla de pines. La imagen fuente image7.png es una vista más amplia del lateral GV300W; no se ha localizado una reproducción individual equivalente. | Correspondencia parcial; queda pendiente decidir si la figura _3 es suficiente o si debe recuperarse image7 original. No alterar pinouts. |
| image3.png | assets/images/m1_modelos_de_gps_y_sus_funciones_1.png + _2.png | La composición de familia incluye GV55/GV100, GV300 y CalAmp; _2 aporta el GMT100 que aparece en la composición fuente. | Cobertura temática distribuida en dos imágenes; no se requiere duplicar. |
| image4.png | assets/images/m1_modelos_de_gps_y_sus_funciones_4.png | Coincidencia visual del dispositivo GV75W para motocicleta. | Correspondencia confirmada. |
| image5.png | assets/images/m1_modelos_de_gps_y_sus_funciones_3.png | Coinciden los tres dispositivos GV300W, GV310LAU y GV58LAU. | Correspondencia confirmada. |
| image11.png | assets/images/m1_modelos_de_gps_y_sus_funciones_8.png | Coincidencia visual de GV58LAU y su tabla de colores. | Correspondencia confirmada. |
| image12.png | assets/images/m1_modelos_de_gps_y_sus_funciones_11.png | Coinciden el diagrama de colores de cableado y el equipo GV75W. | Correspondencia confirmada. |
| image2.jpeg | assets/images/logo_tracklink.png | Coincidencia exacta del logotipo fuente; index.html lo utiliza. | Correspondencia confirmada. tracklink_logo.png es una variante adicional no referenciada en index.html; no eliminar sin auditoría específica de uso global. |
| image13.png | Sin asset equivalente | Multímetro digital original no localizado en assets ni referenciado en módulos. | Sigue MAN-UX-TOOLS-003B; no enlazar archivo inexistente. |
| image14.jpeg | assets/images/m1_herramientas_necesarias_1.png | Ambas imágenes representan un probador de línea; no se confirmó identidad exacta de fotografía. | Cobertura funcional existente; conservar pendiente la decisión de sustituir/añadir fotografía fuente. |
| image1.jpeg y hdphoto1.wdp | Sin destino inequívoco | La imagen de vehículos y el archivo WDP no cuentan con correspondencia visual confirmada en el HTML inspeccionado. | Pendiente inspección del contenido WDP y validación editorial/derechos para image1. |

**Corrección explícita del registro anterior:** image8 es la composición de conectores; image9 y image10 son advertencias. Se rectifica cualquier lectura previa que haya asociado image9 a un conector. La inspección visual se realizó sobre los archivos fuente extraídos y los assets publicados en la rama de trabajo. No se modificaron recursos ni código durante esta subfase.


## MAN-UX-CUT-METHODS-005 — brecha de cobertura de métodos de apagado en M7/M9 — 2026-12-01
| Fuente / archivo | Sección | Hallazgo | Dependencias | Impacto |
|---|---|---|---|---|
| Manual Borrador_parte V.docx.txt | 6.5.1–6.5.5 | La fuente incluye señal directa al botón Push Start (señal única, doble y positiva), corte de bomba de combustible, corte de ignición, bloqueo de arranque y métodos para motocicletas (ignición, Kill Switch, shock y bomba EFI). | Parte V DOCX; inventario de 31 medios de Parte V. | Contenido técnico sustancial de instalación y apagado remoto que debe cotejarse con la versión publicada. |
| modulos/modulo7.html | Paneles 11 y 16; subsección 7.1–7.3 | M7 presenta configuración general de relés y una sección de identificación de conductores, pero no contiene los apartados fuente 6.5.1–6.5.5 ni sus variantes de corte. | M7 actual blob 8528e30a87b3c39cb6c3cc044be77feefb50db56. | Brecha de cobertura editorial: faltan métodos de apagado descritos en la fuente. |
| modulos/modulo9.html | 18. Casos Especiales | M9 contiene criterios generales de factibilidad para híbridos, eléctricos, Smart Key, motocicletas y vehículos especiales; no sustituye los procedimientos fuente detallados 6.5.1–6.5.5. | M9 actual blob bef3fddd9d9c16334f266d02fc1c73a805a8ebb6. | El lector carece de una ubicación consolidada para consultar los métodos y sus restricciones. |
| assets/images/ | Inventario de imágenes Parte V | Parte V incluye 31 medios: fotografías de fusileras/conectores, diagramas de relé, motocicletas, códigos QR, advertencias y casos de campo. M7 solo referencia 7 imágenes; falta cotejar cada medio y su destino. | Parte V media: image1–image31. | Posibles figuras sin integrar o colocadas en sección distinta; no insertar por nombre ni orden de archivo. |

**Restricciones de seguridad y alcance:** no copiar mecánicamente instrucciones de intervenir circuitos de encendido, bomba de combustible, BCM, botón Push Start o CDI. La fuente contiene procedimientos que pueden provocar apagado inesperado, daños a módulos o riesgo vial si se aplican fuera del vehículo/configuración validados. Antes de integrar cada procedimiento, realizar revisión técnica de seguridad y compatibilidad; conservar advertencias, criterios de suspensión y limitaciones por modelo. No añadir valores, pinouts ni conexiones nuevas. No publicar indicaciones genéricas que puedan inducir a cortar una línea sin diagrama y verificación autorizada. La matriz visual de Parte V se llevará como subfase separada.


## MAN-UX-PARTV-IMG-006 — matriz preliminar de figuras Parte V — 2026-12-01
| Medio fuente | Recurso/ubicación publicada | Estado de cotejo | Acción pendiente |
|---|---|---|---|
| image4.png, image18.png, image23.png | M7 usa m2_configuracion_del_relee_3.png y _5.png | Diagramas de relé relacionados, pero no se confirmó identidad visual ni equivalencia funcional; image4 trata de señal positiva Push Start, image18/23 muestran otra disposición de terminales. | No tratarlos como intercambiables. Requiere validación de la configuración eléctrica antes de asignar. |
| image17.png, image31.png, image16.png | Sin referencia específica verificada en M7 | Fotografías de fusileras y tablas/diagramas de fusibles. | Cotejar con 6.5.2 (bomba) y 6.5.3 (ignición), sin asignar hasta identificar modelo/circuito. |
| image19.png, image20.jpg, image21.jpg, image22.png, image25.png, image27.png, image28.png, image30.jpg | Sin correspondencia individual confirmada | Fotografías de cableado, componentes y motocicletas/vehículos con anotaciones. | Determinar sección, contexto y derechos; evitar insertar collages sin pie explicativo. |
| image26.png | M7 usa m2_empalmes_2.png (foto de mando de motocicleta) | Ambas son imágenes de mando/manillar, pero no son la misma fotografía. | No sustituir la fuente sin justificar; revisar si el asset actual es ilustrativo y si la fuente original corresponde al caso tratado. |
| image18.png y image23.png | Assets de diagrama de relé disponibles | Fuente y assets difieren en textos/colores/terminales. | Revisión técnica obligatoria; no utilizar la similitud gráfica como validación de conexión. |
| image10.png, image11.png, image12.png, image29.png | No hay QR de Parte V referenciados en M7 | Son códigos QR de recursos externos en el DOCX. | Identificar destino/validez y permiso antes de publicar. No crear enlaces a destinos no comprobados. |
| image13.png, image14.png, image24.png | warning_icon.png y otros recursos comunes | Iconos de bloqueo/advertencia en el contacto visual; no hay equivalencia de uso confirmada para cada uno. | Verificar propósito en el texto circundante y evitar duplicación. |

**Inventario:** 31 medios visuales en Parte V; contacto visual creado para inspección. M7 referencia actualmente 7 imágenes. Esta diferencia no demuestra por sí sola que falten 24 imágenes: varios recursos pueden ser QR, duplicados, material auxiliar o corresponder a otras secciones. Se requiere cotejo uno a uno y verificación de contexto.


### MAN-UX-PARTV-IMG-006A — decodificación de códigos QR fuente
Se decodificaron localmente cuatro QR del DOCX Parte V. Todos contienen destinos de YouTube, pero el contenido, vigencia y autorización de uso de cada recurso no han sido verificados:
- image10.png → https://www.youtube.com/watch?v=gukqmK_ywoU&list=PL_WdHAZ-tPPBbJ4qfnJ1VIa6ctnNPfBoc&index=6
- image11.png → https://youtu.be/Cn7qpCiL9WU?si=B57HKXcJMvaLt-jK
- image12.png → https://www.youtube.com/watch?v=qtF-RcteLsk&list=PL_WdHAZ-tPPBbJ4qfnJ1VIa6ctnNPfBoc&index=2
- image29.png → https://youtu.be/IfSSr1jprfs?si=5DtpX2IAdShgsib6
**Decisión:** no insertar los QR ni sus enlaces todavía. Se requiere comprobar que cada vídeo sigue disponible, corresponde al tema cercano del manual y está autorizado para distribución interna. Conservar los enlaces exactos como evidencia de origen, sin acortar ni reescribir destinos.


## MAN-UX-TOOLS-DETAIL-007 — cobertura de uso correcto y precauciones en herramientas M5 — 2026-12-01
| Fuente / archivo | Sección | Hallazgo | Dependencias | Impacto |
|---|---|---|---|---|
| Manual Borrador_parte II.docx.txt | Herramientas: desarmadores, navaja/cutter, pelacables y remachadora | La fuente contiene función en campo, uso correcto y precauciones para cada herramienta. | DOCX Parte II, líneas de contenido 1–109. | Contenido formativo sobre manejo seguro y prevención de daños que no se encuentra desarrollado en M5. |
| modulos/modulo5.html | 38–104 | M5 describe las cuatro herramientas, pero omite la mayoría de los apartados de uso correcto y precauciones: selección de tamaño/cavidad, fuerza controlada, prevención de cortes a arneses y conductores, inspección de filamentos y calidad del crimpeado. | M5 blob cdc34271f74f29273bce366b814ca4bfd3cdc565. | La explicación actual identifica las herramientas, pero no comunica los cuidados básicos de uso que sí están en la fuente. |

**Alcance autorizado:** añadir bloques breves de «Uso correcto» y «Precauciones» para desarmadores, cutter, pelacables y remachadora, basados únicamente en la fuente. Mantener la descripción existente y los recursos visuales. No añadir técnicas nuevas ni instrucciones eléctricas. Reforzar la advertencia de no cortar profundamente guardas/arneses sin conocer la ubicación del cableado, no usar herramientas metálicas sobre acabados visibles sin protección, no dañar filamentos y no reutilizar terminales crimpeados. La sección del multímetro queda fuera de esta tarea.


### Verificación MAN-UX-TOOLS-DETAIL-007 — 2026-12-01
- Implementación funcional en M5: commit inicial `d9602de1af204e228323fd00f19d7f8b9ce24728`; corrección del bloque específico de pelacables: `47584f0f5c8674529c7a6b0d86ad8586a96a9b9d`; blob final M5 `b6117bed414812f3879e522b51dc37dec3d2d249`.
- Se incorporan bloques separados de uso correcto y precauciones para desarmadores, cutter, pelacables y remachadora. La descripción del pelacables fue corregida para referirse al calibre/grosor del cable y al retiro controlado del aislamiento; la remachadora mantiene selección de cavidad según calibre y terminal.
- Comparación inversa: retirar los cuatro bloques agregados restaura exactamente el respaldo M5 `cdc34271f74f29273bce366b814ca4bfd3cdc565` (PASS).
- Verificación estática: 0 IDs duplicados; etiquetas HTML balanceadas; seis imágenes existentes preservadas; no se añadieron procedimientos eléctricos ni rutas de imágenes.
- Code Review estático: 0 blocking issues, 0 non-blocking issues y 0 nitpicks dentro del alcance.
- No se afirma QA real de navegador ni build Pages. Pendiente QA global al cierre de implementación.


## MAN-UX-RECEPTION-008 — omisiones en recepción del vehículo M3 — 2026-12-01
| Fuente / archivo | Sección | Hallazgo | Dependencias | Impacto |
|---|---|---|---|---|
| Manual Borrador_parte II.docx.txt | V. Recepción del vehículo, apartados 1–8 | La fuente solicita al cliente las llaves/control y documentos de identificación del vehículo (revisión vehicular o permiso de tránsito); incluye asegurar el área de trabajo; y distingue el encendido con llave mecánica del procedimiento Smart Key. | DOCX Parte II, apartados 1–8. | Datos previos incompletos y ausencia de pasos explícitos de seguridad del área y de operación Smart Key. |
| modulos/modulo3.html | 157–185 | La aproximación al cliente pide la llave, pero no los documentos del vehículo; no se localiza un paso explícito para asegurar el área de trabajo; el procedimiento de encendido describe la llave mecánica, sin distinguir Smart Key. | M3 blob effac4bb0a0086f22d79bf775b9fd8a3912ff59b. | El protocolo publicado no refleja tres instrucciones operativas de recepción presentes en la fuente. |
| modulos/modulo3.html | 175–240 | M3 sí incluye confirmación de identidad, verificación general del vehículo, testigos, funciones eléctricas y aspectos/funcionalidades con figuras; estos bloques se conservan. | M3 actual y DOCX Parte II. | Evitar duplicar contenido ya cubierto. |

**Alcance autorizado:** complementar la aproximación con solicitud de documentos, añadir un bloque breve de aseguramiento del área antes de inspeccionar y distinguir el encendido con llave mecánica y Smart Key. No solicitar retener documentos originales ni agregar datos no previstos. En Smart Key, seguir la indicación de la fuente (freno y embrague si corresponde) sin improvisar pasos de activación. Conservar el contenido existente de inspección y testigos.


### Verificación MAN-UX-RECEPTION-008 — 2026-12-01
- Implementación en M3: commit `983a17eeae5af89225a95ffaa54a24f0de42e04b`; blob final `b8fbcc451c257f4f72717790eb32787bea5bc7bd`.
- Se añade solicitud de llaves/control y documentos de identificación del vehículo; un paso de aseguramiento del área de trabajo; y la distinción entre encendido con llave mecánica y Smart Key.
- Comparación inversa: PASS; al revertir exactamente las tres modificaciones, M3 coincide byte por byte con el respaldo `effac4bb0a0086f22d79bf775b9fd8a3912ff59b`.
- Verificación estática: 0 IDs duplicados, etiquetas HTML balanceadas, imágenes de inspección existentes preservadas y contenido de testigos/funciones eléctricas mantenido.
- Code Review estático favorable: 0 blocking, 0 non-blocking, 0 nitpicks.
- No se afirma prueba de navegador ni build Pages; QA global queda pendiente.


## MAN-UX-RECEPTION-IMG-009 — matriz preliminar de imágenes Parte II — 2026-12-01
| Fuente DOCX Parte II | Asset publicado / sección | Estado visual | Pendiente |
|---|---|---|---|
| image1.png (puntas de desarmadores) | M5 m1_herramientas_necesarias_2.png | Correspondencia temática directa; composición de puntas. | Confirmar identidad de archivo y texto alternativo. |
| image2.png (cutter) | M5 m1_herramientas_necesarias_4.png | Correspondencia temática directa. | Confirmar identidad y uso. |
| image3.png (pelacables/crimpadora tipo Stanley) | M5 m1_herramientas_necesarias_5.png | Correspondencia probable con la herramienta de pelado. | Verificar visualmente modelo y función exacta. |
| image4.jpeg (pinza de corte) | M5 m1_herramientas_necesarias_6.png | Correspondencia temática directa con pinza de corte diagonal. | Confirmar que la herramienta y el alt text coinciden. |
| image5.png (ratchet, llaves y palanca) | M5 m1_herramientas_necesarias_3.png | Correspondencia visual/temática directa. | Verificar que todos los elementos de la composición están descritos. |
| image6.png (adhesivo) | M3 m1_inspeccion_de_vehiculo_3.png | Coincidencia visual de adhesivo tipo Super Bonder/Loctite. | Confirmar ubicación editorial en materiales. |
| image7.png (terminales) | M3 m1_inspeccion_de_vehiculo_2.png | Coincidencia visual de terminales hembra, unión y redondo. | Confirmar contexto y alt text. |
| image8.jpeg (relé Bosch) | M7 m2_configuracion_del_relee_1.png | Coincidencia visual directa del relé Bosch. | Revisar que la descripción de pines del texto sea consistente con la imagen. |
| image9.jpg (cinta, fajillas y doble cara) | M3 m1_inspeccion_de_vehiculo_1.png | Coincidencia visual directa de los tres materiales. | Confirmar ubicación en preparación de materiales. |
| image10.png (advertencia) | warning_icon.png | Equivalencia visual. | Confirmar si se reutiliza como icono y no como figura independiente. |
| image11.jpeg, image12.png, image13.png (formularios/orden) | M3 m1_inspeccion_de_vehiculo_4.png y _5.png | Cobertura parcial probable; las fuentes muestran variantes/formularios distintos y los assets son composiciones anotadas. | Comparar campos y legibilidad; no sustituir formularios oficiales sin validar vigencia. |
| image14.png (infografía de recepción) | Sin asset equivalente localizado en M3. | No se encontró figura equivalente. | Valorar incorporación si está autorizada y no duplica el texto. |
| image15.png (identidad del vehículo: marca/modelo/color/año/placa/VIN) | M3 tiene el procedimiento en texto; no se localizó infografía equivalente. | Brecha visual probable. | Determinar si conviene incorporar la figura fuente. |
| image16.png y image17.png (estado/inspección del vehículo) | M3 contiene texto y varias fotos, sin correspondencia exacta confirmada. | Cobertura parcial. | Cotejar con las imágenes de inspección interior/exterior. |
| image25.png (testigos del tablero) | M3 m1_inspeccion_de_vehiculo_11.png | Coincidencia temática y visual directa. | Confirmar que la lista de testigos está completa. |
| image26.png (mapa de habitáculo) | M3 m1_inspeccion_de_vehiculo_12.png | Coincidencia visual del habitáculo y sus controles. | Confirmar ubicación en inspección interior. |
| image27.png–image30.jpg (collages de controles y pruebas) | M3 m1_inspeccion_de_vehiculo_14.png y _15.png | Cobertura temática similar, sin coincidencia exacta confirmada. | Comparar cada control/prueba y evitar perder elementos. |
| image18.wmf, image21.emf, hdphoto1–3.wdp | Sin previsualización en la matriz actual. | Formatos vectoriales/propietarios no inspeccionados. | Convertir/inspeccionar en entorno compatible antes de decidir su destino. |

**Inventario:** 33 medios fuente; 28 previsualizados en contacto visual, 5 no previsualizados por WMF/EMF/WDP. La matriz es preliminar y no autoriza mover, eliminar ni duplicar recursos. M3/M5/M7 conservan sus imágenes actuales hasta completar cotejo.


### MAN-UX-RECEPTION-IMG-009A — confirmación visual de formularios y testigos
- image11.jpeg coincide visualmente con el asset publicado `m1_inspeccion_de_vehiculo_4.png` (orden de instalación/facturación anotada). La imagen incluye datos de ejemplo aparentemente ficticios; antes de cualquier nueva publicación o redistribución debe confirmarse que no contiene datos personales reales.
- image12.png e image13.png son duplicados visuales del mismo formulario de recepción anotado; coinciden con `m1_inspeccion_de_vehiculo_5.png`. No hace falta crear dos assets separados.
- image25.png (testigos del tablero) coincide temáticamente con `m1_inspeccion_de_vehiculo_11.png`; image26.png (diagrama del habitáculo) coincide con `m1_inspeccion_de_vehiculo_12.png`.
- image14.png (procedimiento de recepción) e image15.png (identificación del vehículo) no tienen equivalentes exactos en M3. El texto cubre parte de la secuencia, pero no se ha confirmado que las infografías estén incorporadas.
- image19.png (llave/control), image20.jpeg (pedal de freno), image22.jpeg (selector) e image24.jpeg (botón Smart Key) son imágenes de apoyo independientes. No se localizó equivalencia exacta entre las figuras publicadas inspeccionadas; la cobertura textual no sustituye estas fotografías.
- image27–image30 contienen collages de comprobaciones y controles; los assets `m1_inspeccion_de_vehiculo_14.png` y `_15.png` cubren varias funcionalidades, pero no se ha confirmado equivalencia completa de todos los elementos.


### MAN-UX-RECEPTION-IMG-009B — inspección de medios vectoriales y WDP
Se convirtieron copias de trabajo de los formatos que no podían previsualizarse directamente, sin alterar los originales:
- image18.wmf: muestra una mano accionando la llave y el tablero de instrumentos; aporta apoyo visual al procedimiento de encendido, pero no tiene una figura equivalente individual confirmada en M3.
- image21.emf: muestra la mano accionando el selector de cambios; no se localizó una fotografía equivalente específica en M3.
- hdphoto1.wdp: fotografía de un relé automotriz; la imagen publicada m2_configuracion_del_relee_1.png es otro relé (Bosch), por lo que no se considera la misma fotografía.
- hdphoto2.wdp: triángulo de advertencia; coincide visualmente con warning_icon.png y es redundante como asset separado.
- hdphoto3.wdp: copia de la hoja de recepción anotada; coincide con image12/image13 y m1_inspeccion_de_vehiculo_5.png.
**Decisión:** no añadir assets duplicados. image18.wmf, image21.emf y hdphoto1.wdp quedan como figuras fuente no representadas de forma exacta; su incorporación dependerá de pertinencia, permisos y capacidad de carga binaria. hdphoto2/3 quedan cubiertos por recursos existentes.


## MAN-UX-RECEPTION-IMG-009C — cotejo visual de figuras restantes de Parte II — 2026-12-01
| Medio fuente | Contenido visual verificado | Cobertura M3 | Decisión |
|---|---|---|---|
| image14.png | Infografía de procedimiento de recepción del vehículo, en cinco pasos. | M3 tiene flujo de trabajo y protocolo en texto, sin infografía equivalente confirmada. | Figura pertinente; integración condicionada a derechos y transferencia binaria. |
| image15.png | Lista visual de identidad del vehículo: marca, modelo, color, año, placa/VIN y datos de servicio. | M3 contiene confirmación de identidad en texto; no se confirma figura equivalente. | Figura pertinente junto a confirmación de identidad; integración condicionada a derechos. |
| image16.png | Criterios visuales de inspección del vehículo: estacionamiento, apertura de puertas, seguridad personal, actividad y encendido. | M3 contiene parte de esos criterios y fotografías independientes; no se confirma equivalencia completa. | Cobertura parcial; comparar elementos individualmente antes de sustituir o añadir. |
| image17.png | Infografía de inspección visual interior obligatoria con puntos de revisión y fotografías. | M3 incluye texto, mapa del habitáculo y fotografías; la cobertura visual no se confirma completa. | Pertinente para inspección interior; requiere matriz de elementos y derechos. |
| image19.png | Entrega/uso de llave o control del vehículo. | M3 solicita llaves/control en texto. | Apoyo visual opcional, no bloqueante. |
| image20.jpeg | Accionamiento del pedal de freno. | M3 describe Smart Key y pedal en texto. | Apoyo visual opcional para el procedimiento de encendido. |
| image22.jpeg | Selector de cambios. | M3 contiene verificaciones de transmisión y posición neutral. | Apoyo visual opcional; no reemplaza advertencias de seguridad. |
| image24.jpeg | Botón de encendido Smart Key. | M3 distingue llave mecánica y Smart Key en texto. | Apoyo visual opcional y directamente contextual. |
| image18.wmf | Llave mecánica y tablero de instrumentos. | M3 ya contiene un diagrama de posiciones de encendido. | No integrar por ahora; evitar redundancia. |
| image21.emf | Selector de cambios. | El mapa del habitáculo y el texto ya ubican el selector. | No integrar por ahora. |
| hdphoto1.wdp | Fotografía de un relé distinto del relé Bosch publicado en M7. | La recepción M3 no es el destino editorial adecuado; M7 ya contiene una imagen de relé. | No duplicar en M3; evaluar en la tarea visual de Parte V/M7. |
| hdphoto2.wdp / hdphoto3.wdp | Icono de advertencia y formulario de recepción duplicados. | Cubiertos por warning_icon.png y m1_inspeccion_de_vehiculo_5.png. | No crear duplicados. |

**Resultado:** se inspeccionó el artefacto fuentes-extraidas (artifact 15526130421), incluyendo los 28 medios raster previsualizables de Parte II y las copias convertidas ya documentadas de WMF/EMF/WDP. Las figuras image14, image15 e image17 aportan ayudas visuales diferenciadas; image16 tiene cobertura parcial; image19, image20, image22 e image24 son apoyos contextuales opcionales. No se encontró información de licencia/autoría que permita confirmar derechos de redistribución. El artefacto permite recuperar los bytes, pero la ruta de escritura GitHub disponible en esta sesión no ofrece una transferencia binaria práctica para estos PNG/formatos originales de gran tamaño. No se modifican ni se publican imágenes sin resolver esos dos puntos.

**Estado:** MAN-UX-RECEPTION-IMG-009 permanece abierta. Próximo: continuar con tareas editoriales y estructurales no bloqueadas; reanudar la integración visual cuando se confirme autorización y exista un flujo de carga binaria verificable.


### Verificación MAN-UX-EDT-147 — normalización de encabezados M3
- Se corrigen cuatro ordinales de sección en modulos/modulo3.html: 6→5 (Procedimiento estándar), 7→6 (Inspección interior), 8→7 (Inspección exterior) y 9→8 (Comunicación de resultados).
- Se actualizan en paralelo los cuatro atributos data-toc-label para que el panel de navegación muestre los mismos ordinales que los encabezados; los IDs y nombres semánticos permanecen intactos.
- Comparación inversa contra el respaldo exacto: PASS; revertir los cuatro pares de ordinales restaura el archivo byte por byte.
- Verificación estática: secuencia de encabezados h2 1–8; 15 IDs únicos, 0 duplicados; etiquetas HTML balanceadas (114 aperturas y 114 cierres); sin cambios en imágenes, CSS, JS ni estructura.
- Code Review estático: 0 blocking issues, 0 non-blocking issues y 0 nitpicks dentro del alcance.
- No se declara prueba visual real de navegador. La tarea queda implementada y revisada; QA responsive/teclado global permanece pendiente.


### MAN-UX-AUD-037 — verificación de numeración interior M3
- Archivo: modulos/modulo3.html, sección «7. Inspección Física del Interior del Vehículo».
- Hallazgo: después de «I. Condiciones Generales del Interior» aparece «III. Revisión de Herramientas», sin subsección II.
- Fuente primaria verificada: Manual Borrador.pdf, página impresa 30. La sección 9.1 corresponde a Condiciones Generales del Interior y 9.2 corresponde a Revisión de Herramientas. La secuencia interna debe ser I/II en el HTML.
- Impacto: ordinal visible incorrecto; no afecta el contenido técnico, IDs ni navegación global.
- Alcance mínimo: sustituir solo «III. Revisión de Herramientas» por «II. Revisión de Herramientas». No reescribir el párrafo ni modificar imágenes, IDs, atributos, CSS o JS.
- Dependencias: ninguna; fuente PDF incluida en artifact fuentes-extraidas (artifact 15526130421).

### Verificación MAN-UX-AUD-037 — ordinal de herramientas M3
- Se sustituye únicamente «III. Revisión de Herramientas» por «II. Revisión de Herramientas», conforme a la sección fuente 9.2 del PDF p.30.
- Comparación inversa contra el respaldo exacto: PASS; restaurar III devuelve el archivo byte por byte.
- Verificación estática: secuencia interna I/II, 0 IDs duplicados (15 IDs únicos), HTML balanceado (114/114); no se alteran imágenes, estructura, CSS, JS ni navegación.
- Code Review estático: 0 blocking issues, 0 non-blocking issues y 0 nitpicks.
- No se ejecutó navegador real ni Beta; QA global queda pendiente.


### MAN-UX-AUD-036 — comunicación de anomalías eléctricas en M3
- Archivo: modulos/modulo3.html, bloque «V. Verificación de Funciones Eléctricas», junto a la ilustración del habitáculo.
- Hallazgo: el texto solicita revisar los componentes eléctricos y registrarlos en la orden de trabajo, pero no indica comunicar las anomalías al cliente, a un superior o al encargado.
- Fuente primaria: Manual Borrador.pdf, página impresa 28, advertencia bajo la ilustración de verificación de funciones eléctricas.
- Impacto: omisión de una instrucción de comunicación durante la inspección; no requiere cambios de imagen ni procedimiento eléctrico.
- Alcance mínimo: ampliar la frase existente «Importante» para incluir el reporte de anomalías al cliente/superior/encargado y mantener el registro en la orden. No modificar imágenes, IDs, CSS, JS ni contenido técnico distinto.

### Verificación MAN-UX-AUD-036 — comunicación de anomalías M3
- Se amplía la frase «Importante» asociada a la verificación de funciones eléctricas para indicar que cualquier anomalía debe comunicarse al cliente, a un superior o al encargado y registrarse en la orden de trabajo.
- Fuente: Manual Borrador.pdf, página impresa 28.
- Comparación inversa contra el respaldo exacto: PASS; restaurar la frase anterior devuelve M3 byte por byte.
- Verificación estática: frase de comunicación presente, 15 IDs únicos, 0 duplicados, HTML balanceado (114/114); sin cambios de imágenes, estructura, CSS, JS o navegación.
- Code Review estático: 0 blocking, 0 non-blocking y 0 nitpicks.
- QA real de navegador y Beta no ejecutados; quedan para fase global final.


### MAN-UX-AUD-032 — cotejo de inspección visual interior y secuencia de recepción
- Archivo: modulos/modulo3.html, entre «4. Aproximación Inicial con el Cliente» y «Procedimiento estándar de Inspección».
- Fuente primaria: Manual Borrador.pdf, página impresa 26, sección 4. Se revisó también la secuencia visual de páginas 24–32.
- Omisiones confirmadas: ocho componentes del habitáculo (tablero de instrumentos; paneles/cubiertas plásticas; empaques de puertas; asientos/alfombrado; consola central/revestimientos; tapicería del techo; palanca de cambios; parabrisas interior); registro de pertenencias visibles (dispositivos electrónicos/accesorios, carteras/billeteras/objetos personales, herramientas/otros artículos); y evidencia fotográfica obligatoria de anomalías, daños o faltantes en la orden.
- M3 ya contiene parte de la identidad del vehículo, aseguramiento del área, encendido, testigos, funciones, revisión física interior/exterior y comunicación de resultados. No duplicar esos bloques.
- Hallazgo de secuencia: la sección fuente 4 está ausente entre la aproximación inicial y el procedimiento estándar. Por tanto, la sección nueva debe ser el ordinal principal 5; el procedimiento estándar y los encabezados posteriores vuelven a 6–9. La numeración 1–8 creada por MAN-UX-EDT-147 fue prematura y se corrige aquí con nueva evidencia documental.
- La fuente incluye una infografía de inspección interior (image17); no se confirma licencia/autoría ni se dispone de carga binaria verificable para publicarla en este commit. Se implementará el contenido textual fiel, dejando la figura como pendiente explícito.
- Riesgo: confundir inspección visual previa con la revisión física interior posterior (PDF p.30). Mantener ambas etapas diferenciadas.


### Verificación MAN-UX-AUD-032 — sección visual interior M3
- Se incorpora la sección principal 5 «Protocolo de Inspección Visual Interior del Vehículo» entre aproximación inicial y procedimiento estándar.
- Se incluyen los ocho componentes de PDF p.26, el registro de pertenencias visibles del cliente y la documentación de anomalías/daños/faltantes en la orden con evidencia fotográfica.
- Se restituye la secuencia principal del manual a 1–9: el procedimiento estándar queda como 6, la inspección física interior 7, exterior 8 y comunicación 9; los cuatro data-toc-label se actualizan en paralelo.
- Comparación inversa contra el respaldo exacto: PASS; retirar la sección y revertir los cuatro pares de ordinales restaura M3 byte por byte.
- Pruebas estáticas: 8 componentes presentes; pertenencias y evidencia fotográfica presentes; 16 IDs únicos, 0 duplicados; encabezados h2 1–9; HTML balanceado (131/131); Code Review 0 blocking, 0 non-blocking, 0 nitpicks.
- No se incorpora la infografía image17 por derechos no confirmados y ausencia de transferencia binaria verificable. No se modifican otros assets, CSS o JS. QA real de navegador pendiente.


### MAN-UX-AUD-033 — cotejo de inspección física exterior M3
- Archivo: modulos/modulo3.html, sección 8 «Inspección Física del Exterior del Vehículo», junto a los assets m1_inspeccion_de_vehiculo_21.png y _22.png.
- Fuente primaria: Manual Borrador.pdf, página impresa 31, sección 10.2 e infografía.
- Contenido ya presente: revisión general de carrocería por abolladuras/rayones/piezas faltantes; verificación general de faros delanteros/traseros; retrovisores, insignias y llantas incluida la de repuesto; registro de detalles en orden.
- Omisiones: parabrisas delantero y trasero, VIN, faros antiniebla, defensas delantera/trasera, guardafangos, copas, esquinas del vehículo, inspección de cada panel por rayones/golpes y verificación de luces de freno y reversa.
- Decisión: ampliar el bloque existente a una lista verificable junto a las imágenes frontales y posteriores. No crear ni mover imágenes; las vistas ya están presentes y describen los componentes de carrocería.
- Riesgo: no convertir la inspección visual en diagnóstico mecánico ni añadir pruebas fuera de la fuente.

### Verificación MAN-UX-AUD-033 — lista de inspección exterior M3
- Se amplía el bloque de «Aspectos a considerar» de M3 §8 con los elementos omitidos de PDF p.31 §10.2: parabrisas delantero/trasero, VIN, faros antiniebla, defensas delantera/trasera, guardafangos, copas, esquinas/paneles por rayones/golpes/abolladuras y luces de freno/reversa.
- Se conserva la revisión de carrocería, faros, retrovisores, insignias, neumáticos incluida la llanta de repuesto y el registro en la orden de trabajo.
- Comparación inversa contra respaldo exacto: PASS; al restaurar el bloque anterior, M3 coincide byte por byte.
- Verificación estática: todos los criterios de fuente presentes; 16 IDs únicos, 0 duplicados; HTML balanceado (139/139); imágenes existentes sin cambios.
- Code Review estático: 0 blocking, 0 non-blocking y 0 nitpicks. No se modifican CSS, JS ni navegación.
- No se ejecutó QA real de navegador ni Beta; quedan para la etapa global.


### MAN-UX-AUD-034 — higiene y limpieza durante/después de la instalación
- Fuente primaria: Manual Borrador.pdf, página impresa 37, apartado 4.4.
- Revisión de M1–M10: M4 contiene un checklist parcial de herramientas y limpieza en «Verificación Post Instalación», pero no desarrolla las medidas de higiene durante el trabajo ni el procedimiento completo de limpieza antes de entregar el vehículo.
- Destino seleccionado: modulos/modulo4.html, sección «Verificación Post Instalación» → «5. Herramientas y limpieza». Es el punto de control natural para verificar presentación y limpieza antes de la entrega, y evita duplicar seguridad general de herramientas de M5.
- Faltantes fuente: manos limpias/guantes; protección de asientos, alfombras, paneles y superficies delicadas; herramientas organizadas y fuera de superficies vulnerables; no dejar tornillos/clips/conectores sobre asientos/tablero; no consumir alimentos/bebidas; retirar residuos inmediatamente; inspección y limpieza final; retiro de herramientas y residuos; limpieza de huellas/polvo/suciedad; revisión de tablero, puertas, asientos, alfombras, consola y zonas intervenidas; retiro de adhesivos/materiales temporales; conservación de condiciones previas; productos adecuados para cada superficie; entrega limpia, ordenada y libre de residuos.
- Alcance: completar el bloque M4 conservando su checklist existente. No añadir técnicas químicas ni productos específicos no nombrados en la fuente.

### Verificación MAN-UX-AUD-034 — higiene y limpieza M4
- Se amplía «Verificación Post Instalación» → «5. Herramientas y limpieza» con medidas de higiene durante la instalación y limpieza antes de la entrega, basadas en PDF p.37 §4.4.
- Se incorporan manos limpias/guantes; protectores para superficies delicadas; herramientas organizadas; prevención de daños por piezas sueltas; prohibición de alimentos/bebidas; retiro inmediato de residuos.
- Se añade inspección y limpieza final: retiro de herramientas/residuos, limpieza de huellas/polvo/suciedad, revisión de tablero/puertas/asientos/alfombras/consola/zonas intervenidas, retiro de adhesivos/protectores temporales y comprobación de condiciones similares a las iniciales.
- Se incluyen productos y métodos adecuados por superficie y entrega limpia/ordenada/libre de residuos. Se conserva íntegro el checklist previo de cinco puntos.
- Comparación inversa contra respaldo exacto: PASS. Verificación estática: 8 IDs únicos, 0 duplicados; HTML balanceado (173/173); Code Review 0 blocking, 0 non-blocking, 0 nitpicks.
- No se modifican imágenes, CSS o JS. No se ejecutó QA real de navegador ni Beta.


### MAN-UX-AUD-038 — decisión de jerarquía para prevención M5
- Archivo: modulos/modulo5.html, acordeones «8. Medidas de Seguridad Personal y Vehicular», «9. Prevención de Accidentes» y «8.1. Prevención de Cortocircuito y Manejo de Herramientas».
- El apartado 8 trata espacio de trabajo, información del modelo, guantes/gabacha y vestimenta. El apartado 9 trata prevención de accidentes y evaluación del estado de las herramientas, con una indicación explícita de prestar atención a la sección siguiente.
- El contenido actualmente rotulado 8.1 desarrolla prevención de cortocircuitos, aislamiento de herramientas, manejo seguro, identificación de cables sensibles, coaxiales/fibra óptica y técnicas de desmontaje. Su relación temática es directa con el apartado 9, no con el apartado 8 de medidas personales/vehiculares.
- Decisión: no mover el bloque ni cambiar su ID; renombrarlo como «9.1. Prevención de Cortocircuito y Manejo de Herramientas». Así se conserva la secuencia actual y se alinea la jerarquía con su contenido y con la referencia «siguiente sección» del apartado 9.
- No se dispone en el artefacto fuente recuperado de una correspondencia documental verificable para estos títulos; la decisión se limita a coherencia interna del contenido publicado. No reescribir contenido técnico.

### Verificación MAN-UX-AUD-038 — numeración del bloque de prevención M5
- Se renombra el acordeón «8.1. Prevención de Cortocircuito y Manejo de Herramientas» a «9.1. Prevención de Cortocircuito y Manejo de Herramientas», manteniéndolo inmediatamente después de «9. Prevención de Accidentes».
- La decisión conserva la jerarquía temática: el bloque 9.1 desarrolla cortocircuitos, herramientas, identificación de cables sensibles y desmontaje; el apartado 8 cubre espacio, vestimenta y medidas personales/vehiculares.
- Se conserva íntegro el contenido, las imágenes, el orden, el ID m2_prevencion_de_corto_circuito, CSS y JS.
- Comparación inversa contra respaldo exacto: PASS. Verificación estática: secuencia 6/8/9/9.1, 4 IDs de panel únicos, HTML balanceado (136/136).
- Code Review estático: 0 blocking, 0 non-blocking, 0 nitpicks. No se ejecutó QA real de navegador ni Beta.


### MAN-UX-AUD-035 — auditoría de reglas duplicadas del título de portada
- Archivo: assets/css/style.css, blob cce907add5832016b6f8cc1b518729c05addc6e1; HTML: index.html, blob eedfca97895088f3e4faf336c5336bcd350f5caf.
- Se identifican redefiniciones de .cover-copy h1 en líneas 53, 64, 97 y 102, y de .cover-copy .portal-subtitle en líneas 54, 65 y 99.
- Cascada final actual: H1 centrado, max-width none, desktop clamp(2rem,5vw,3.3rem), line-height 1.12, letter-spacing -.025em, margin 0 auto 18px; móvil clamp(1.85rem,8vw,2.65rem). Subtítulo centrado, clamp(1rem,1.5vw,1.15rem), line-height 1.65, max-width 48ch, margin 0 auto y color muted. El H1 conserva su span inline-block y el HTML incluye un br explícito entre las dos líneas.
- La regla móvil antigua text-align:left del subtítulo queda sobrescrita por la regla base posterior; el valor efectivo es center también en móvil. La regla max-width del H1 queda sobrescrita por max-width:none.
- Decisión: consolidar el estilo final efectivo en las reglas base y dejar únicamente el ajuste móvil del tamaño H1; retirar duplicados que no cambian el resultado computado.
- QA: Chromium disponible en el entorno. Se prepararán capturas comparativas de escritorio, tablet y móvil antes/después; la captura se limitará al área de portada para aislar el cambio.

### Verificación MAN-UX-AUD-035 — consolidación de estilos de portada
- Se consolidan las reglas base de .cover-copy h1 y .cover-copy .portal-subtitle, se elimina la regla móvil sobrescrita del subtítulo y el límite max-width obsoleto del H1, y se conserva un único ajuste móvil posterior para el tamaño del H1.
- Se conserva el H1 centrado y el salto explícito «Manual de capacitación / Técnica», así como el subtítulo centrado en todos los tamaños.
- Comparación inversa contra el respaldo exacto: PASS. El CSS pasa comprobación estática de llaves y conserva la estructura de media queries; 2 reglas H1 (base/móvil) y 1 regla de subtítulo.
- Chromium/Playwright, comparación antes/después en harness aislado de portada (HTML de título y CSS equivalente, figura representada por placeholder):
  - Escritorio 1440×900: H1 52.8px/59.136px, subtítulo 18.4px/30.36px; 0 píxeles distintos.
  - Tablet 768×1024: H1 38.4px/43.008px, subtítulo 16px/26.4px; 0 píxeles distintos.
  - Móvil 390×844: H1 31.2px/34.944px, subtítulo 16px/26.4px; 0 píxeles distintos.
- Las capturas antes/después fueron generadas y comparadas en los tres tamaños; el resultado es pixel-identical en el harness. La prueba no sustituye una revisión en el sitio desplegado con la imagen real de portada.
- Code Review estático: 0 blocking, 0 non-blocking, 0 nitpicks. QA en sitio publicado y Beta permanecen pendientes.


### MAN-UX-AUD-031 — asegurar el área de trabajo antes de inspección M3
- Fuente primaria: Manual Borrador.pdf, página impresa 25, sección 3 «Asegurar el área de trabajo» e infografía de cinco verificaciones. Se recupera el PDF desde el artefacto fuentes-extraidas (artifact 15526130421).
- M3 ya contiene una indicación general de despejar el área, abrir puertas y confirmar disponibilidad, pero no explicita todos los cinco controles de la fuente.
- Controles fuente: (1) verificar que el vehículo esté correctamente estacionado; (2) comprobar que las puertas puedan abrirse completamente; (3) trabajar en un lugar sin tránsito de personas para mantener privacidad; (4) confirmar que el vehículo no esté siendo reparado mecánicamente, lavado o intervenido para instalar accesorios; (5) comprobar que el vehículo pueda encenderse.
- Destino: M3 §3 «Recepción del Vehículo», bajo «Preparación y aseguramiento del área de trabajo», antes de la inspección visual inicial §5. El bloque de disponibilidad ya contiene parte del control de trabajos simultáneos; se ajustará para coincidir con la fuente.
- La infografía fuente de PDF p.25 no está publicada en M3. No se encontró un asset equivalente confirmado en el directorio actual; la figura queda pendiente de derechos y carga binaria verificable.
- Alcance: añadir una lista breve de cinco verificaciones y ajustar la frase de disponibilidad. No reordenar las secciones ni duplicar el contenido de inspección visual §5.

### Verificación MAN-UX-AUD-031 — cinco controles de aseguramiento del área M3
- Se actualiza el párrafo de disponibilidad para reflejar trabajos simultáneos de reparación mecánica, lavado o instalación de accesorios.
- Se añade bajo «Preparación y aseguramiento del área de trabajo» una lista de cinco controles de PDF p.25: estacionamiento correcto; apertura completa de puertas; área sin tránsito de personas para preservar privacidad; ausencia de trabajos simultáneos; capacidad de encendido.
- Comparación inversa contra el respaldo exacto: PASS; al retirar la lista y restaurar la frase anterior, M3 coincide byte por byte.
- Verificación estática: 5 controles presentes; 16 IDs únicos, 0 duplicados; HTML balanceado (146/146); imágenes y demás secciones sin cambios.
- Code Review estático: 0 blocking, 0 non-blocking y 0 nitpicks.
- La infografía fuente de cinco pasos de PDF p.25 permanece pendiente por derechos y carga binaria; no se publica un recurso no verificado. QA real de navegador y Beta pendientes.


### MAN-UX-CUT-METHODS-005 — revisión de seguridad de métodos de apagado (Parte V)
- Fuente primaria: Manual Borrador, Parte V, secciones 6.5.1–6.5.5.
- Se revisaron las cinco familias: señal directa Push Start; corte a bomba de combustible; corte de ignición; bloqueo de arranque; apagado remoto en motocicletas.
- La fuente contiene procedimientos de identificación, pruebas de conductores energizados, conexiones y cortes específicos. No son universales ni pueden trasladarse a M7 sin diagramas eléctricos OEM por marca/modelo/año y aprobación técnica.
- M7 §7.3 actualmente advierte no cortar señales Push Start sin diagrama, pero recomienda genéricamente cortar bomba o Main Relay. Esta recomendación es contradictoria y se elimina.
- M7 §11 contiene un esquema genérico de relé de cinco pines; se añadirá una advertencia explícita de que es ilustrativo y no universal, y requiere validación por vehículo.
- M9 ya incluye una evaluación de factibilidad para vehículos especiales (MAN-UX-EDT-144); se mantiene como filtro y se agrega referencia desde M7.
- Decisión: incorporar solo resumen de alto nivel de las cinco familias, restricciones y criterios de detención/escalamiento. No incluir pines, colores, ubicaciones, pasos de corte ni pruebas en conductores energizados. No activar apagado remoto con vehículo en movimiento.
- Los procedimientos específicos permanecen bloqueados hasta obtener diagramas OEM y autorización técnica. Las figuras se gestionan por separado en MAN-UX-PARTV-IMG-006.

### Verificación MAN-UX-CUT-METHODS-005 — resumen seguro en M7
- M7 §11 recibe una advertencia de que el esquema de relé es ilustrativo, requiere diagrama/validación por marca-modelo-año y no debe intervenir sistemas críticos. Se elimina la afirmación de que el relé es una solución ideal/universal y se aclara que la polaridad de bobina debe verificarse.
- M7 §7.3 cambia de «Señales en Sistemas Push Start» a «Métodos de Apagado Remoto: Criterios y Restricciones». Se resumen las cinco familias fuente: Push Start, bomba de combustible, ignición, bloqueo de arranque y motocicletas.
- Se eliminó la recomendación genérica de cortar bomba/Main Relay. Se añaden restricciones, criterios de detención/escalamiento y referencia a la evaluación de factibilidad de M9.
- No se publican pines, colores, ubicaciones, pasos de cableado/corte ni pruebas en conductores energizados. Los procedimientos específicos de Parte V quedan bloqueados hasta disponer de diagramas OEM por modelo y aprobación técnica.
- Comparación inversa contra respaldo exacto: PASS. Verificación estática: 9 IDs únicos, 0 duplicados; HTML balanceado (157/157); las cinco familias, stop conditions y referencia M9 presentes.
- Code Review estático: 0 blocking, 0 non-blocking y 0 nitpicks. No se modifican M9, CSS, JS ni imágenes.


### MAN-UX-INTRO-IMG-001 — legibilidad responsive de la introducción M1
- Se vuelve a comprobar M1 §Introducción contra PDF maestro p.5: los cuatro párrafos completos están presentes en el HTML, antes del primer acordeón, y el texto coincide con la fuente recuperada.
- El harness Chromium/Playwright previo (1440×1000, 768×1024, 390×844) no detectó recorte, desbordamiento horizontal ni pérdida de texto; sin embargo, el bloque heredaba justificación y una línea de lectura demasiado ancha en escritorio.
- Mejora propuesta: limitar el ancho del bloque a 90ch, alinear el texto a la izquierda y separar los párrafos, manteniendo el texto literal y el orden.
- No añadir ni mover imágenes en esta etapa; la matriz de medios de Parte I sigue pendiente.

### Verificación de legibilidad M1 — MAN-UX-INTRO-IMG-001
- Se añade CSS específico para #m1-introduccion: max-width 90ch, text-align left, line-height 1.7 y separación entre párrafos. No se cambia el HTML ni el texto fuente.
- Chromium/Playwright con el texto literal de los cuatro párrafos y los estilos de contenedor/text-block, en 1440×1000, 768×1024 y 390×844:
  - Escritorio: bloque 824px de ancho, 612px de alto; sin overflow horizontal.
  - Tablet: bloque 720px de ancho, 694px de alto; sin overflow horizontal.
  - Móvil: bloque 358px de ancho, 1292px de alto; sin overflow horizontal.
- En las tres vistas se mantienen cuatro párrafos, la frase inicial y el cierre completos; alineación izquierda confirmada. Capturas revisadas visualmente en Chromium.
- La prueba usa un harness aislado con la sección real y estilos relevantes; no equivale a QA del sitio desplegado completo.
- Comparación inversa del CSS contra el respaldo: PASS; llaves balanceadas (148/148). No se alteran otros módulos ni estilos globales.


### MAN-UX-IMG-MATRIX-004 — auditoría de medios Parte I y Parte II
- Se revisan visualmente los 14 medios raster y el WDP de Parte I, además de los recursos relevantes de Parte II.
- image1.jpeg (collage de vehículos) ya está representado en portada por intro_manual_borrador_i_2.png; image2.jpeg por logo_tracklink.png. No duplicar.
- image3–image5, image8, image11 e image12 tienen correspondencia funcional en imágenes actuales de M2. image9, image10 y hdphoto1.wdp son iconos de advertencia repetidos; conservar el icono existente.
- image6.png muestra etiqueta GV300LAU (no GV310LAU) y rango 8–32 V; image7.png muestra etiqueta GV300W y un IMEI/código de barras visible. Se añadirán ambas etiquetas a M2; el IMEI de GV300W se difumina.
- Discrepancia crítica: el texto actual de M2 y la fuente textual indican 8–36 V, mientras las etiquetas GV300LAU/GV300W muestran 8–32 V. No publicar 8–36 V como rango universal; indicar verificación OEM por versión.
- image13.png multímetro presenta marca de agua Depositphotos; no publicar sin licencia. image14.jpeg probador incandescente ya está representado por el recurso equivalente existente en M5; no duplicar.
- Parte II image16.png es la infografía de cinco controles de área de trabajo (estacionamiento, puertas, tránsito, trabajos simultáneos, encendido). Está recuperada pero aún no publicada en M3. Parte II image17.png tiene correspondencia semántica con el recurso que M3 ya referencia; identidad binaria pendiente.
- El respaldo M2 y el Plan UX053 se registran antes de editar.

### Verificación MAN-UX-IMG-MATRIX-004 — etiquetas de la serie GV300 en M2
- Se incorporan las etiquetas GV300LAU y GV300W como WebP en M2. El identificador IMEI/código de barras de GV300W se difumina antes de publicar; no se expone el identificador único.
- Se corrige el texto de alimentación para no presentar 8–36 V como rango universal. Se documenta la discrepancia entre la fuente textual (8–36 V) y las etiquetas recuperadas (8–32 V), y se exige confirmar la ficha OEM de la versión exacta antes de conectar.
- Comparación inversa contra respaldo M2: PASS. Verificación estática: ambos recursos referenciados, nota de discrepancia presente, 8 IDs únicos, 0 duplicados, HTML balanceado (156/156).
- No se añaden image13 por marca de agua Depositphotos ni image14 por duplicidad funcional con el probador existente en M5. image1 y logo ya están representados en portada; los iconos WDP/image9/image10 son duplicados.
- Parte II image16 (infografía de aseguramiento del área) continúa pendiente de publicación en M3; el recurso M3 image17 tiene correspondencia semántica pero no se verificó identidad binaria.
- Code Review estático: 0 blocking, 0 non-blocking y 0 nitpicks. QA visual del sitio desplegado pendiente.


### MAN-UX-IMG-MATRIX-004B — auditoría de disponibilidad de infografía de área de trabajo M3
- Se consulta el árbol completo de la rama de trabajo (345 entradas) y el directorio assets/images. No existe un archivo publicado identificable como la infografía Parte II image16.
- M3 ya contiene los cinco controles de aseguramiento del área incorporados desde PDF p.25; el pendiente es exclusivamente el recurso gráfico, no el contenido textual.
- La fuente Parte II DOCX está en el repositorio (blob ca4b40a7f713224b93b77fc8923445afa6a94cf0; 23,084,740 bytes), pero el flujo de lectura textual disponible no permite inspeccionar/extraer de forma fiable sus medios binarios. No se declara que el recurso haya sido recuperado en esta sesión ni se inventa un equivalente.
- Decisión: no modificar M3 ni publicar una imagen aproximada. Recuperar el binario mediante descarga/extracción compatible, inspeccionar su contenido y confirmar derechos/uso antes de optimizar y referenciarlo. Mantener image17 sin cambios hasta verificar su identidad binaria.
- Resultado: auditoría estática de disponibilidad completada; implementación gráfica bloqueada por acceso al binario. Sin cambios HTML/CSS/JS.


### Inventario estático de rutas de medios M1–M10 — MAN-UX-IMG-MATRIX-004B-INV
- Se inspeccionan los diez HTML de módulos y el árbol completo de recursos de la rama.
- Todas las rutas locales src/data-src de los módulos resuelven contra archivos existentes: 0 referencias rotas detectadas. El conteo incluye scripts compartidos.
- assets/images contiene 86 archivos; 84 presentan referencias directas desde HTML. intro_manual_borrador_i_1.png y tracklink_logo.png no muestran referencias directas en los HTML inspeccionados. No se clasifican como huérfanos porque podrían ser variantes o estar gestionados por otros mecanismos.
- La infografía Parte II image16 no existe como asset publicado identificable. La identidad binaria de image17 y la sustitución autorizada del multímetro con marca de agua continúan pendientes.
- Resultado: inventario estático PASS para rutas; no se modifica código ni se elimina ningún recurso.


### MAN-UX-IMG-MATRIX-004B-EXT — auditoría de vía de extracción binaria
- Se confirma que fetch_file admite encoding Base64 y recupera el DOCX Parte II (31,292,651 caracteres codificados; blob ca4b40a7f713224b93b77fc8923445afa6a94cf0). El orquestador no permite escribir ese contenido binario directamente en el contenedor local.
- Existe workflow .github/workflows/extraccion-fuentes.yml con trigger push restringido a su propia ruta, extracción de word/media/* y artifact fuentes-extraidas (retención 5 días). No se altera su lógica de extracción ni permisos; solo se añade comentario de identificación para activar la ejecución por el trigger existente.
- Respaldo exacto: blob anterior fb f18e43d66099596b29e4ab8e5284224b5f16a0 (SHA exacto: fbf18e43d66099596b29e4ab8e5284224b5f16a0).
- Criterio: verificar run y artifact antes de dar por extraído el medio; revisar logs de CRC/lectura. No publicar imagen sin inspección visual y cotejo con PDF p.25.


### MAN-UX-IMG-MATRIX-004C-RETRY — dependencia faltante en integración
- El run 46790857886 extrajo correctamente el DOCX/PDF; el paso de integración terminó en error `ModuleNotFoundError: No module named 'PIL'` porque Pillow no estaba incluido en el pip install del workflow.
- No se produjo modificación de M3/CSS ni commit funcional; el script se detuvo antes de escribir los archivos. Corrección de alcance mínimo: añadir pillow a las dependencias del workflow.


### MAN-UX-IMG-MATRIX-004C-RETRY2 — comparación inversa HTML
- El run 46790984562 superó instalación y extracción, pero el script detuvo la integración al detectar diferencia fuera del alcance. La causa fue que el bloque INSERT incluía el cierre </ul> preexistente, por lo que la operación inversa no podía reconstruir el HTML original byte por byte.
- No se escribieron M3/CSS ni se creó commit funcional. Se ajusta INSERT para contener exclusivamente el div de imagen y preservar el cierre </ul> en la ancla; se mantiene comparación inversa exacta.


### MAN-UX-IMG-MATRIX-004C-RETRY3 — salto de línea del comparador
- Run 46791139797: la extracción y la instalación de Pillow finalizaron correctamente; el comparador volvió a detenerse porque la secuencia usada para reconstruir el cierre UL contenía dos caracteres literales (barra invertida y n) en vez de salto de línea.
- No se modificó M3/CSS ni se creó commit funcional. Se corrige la reconstrucción mediante chr(10) y se hace idempotente la validación cuando el bloque ya exista.


### MAN-UX-IMG-MATRIX-004C-RETRY4 — persistencia del resultado de integración
- Run 46791315608: extracción y paso de integración completados, pero revisión del script confirmó que faltaba el bloque git commit/push; los archivos generados solo permanecían en el runner efímero. No se declara publicación hasta comprobar el commit en GitHub.
- Se añade commit/push explícito a la rama de trabajo con los archivos del alcance y los registros de continuidad. El token del workflow dispone de contents: write.


### MAN-UX-IMG-MATRIX-004C-CLOSE — commit funcional y verificación GitHub
- Commit funcional: b92122d4f21f9e8a18b24aae8fb183c7765a3a4e. Run GitHub Actions 46791508512: SUCCESS, incluidos extracción, integración y upload-artifact.
- Asset WebP presente en GitHub: blob 1d18362f106989747527ef2bc2da527ad0391a1b. M3 contiene una única referencia y alt text descriptivo.
- Commit contiene exactamente M3 (+3 líneas), CSS (+4 líneas), WebP nuevo y los registros de auditoría/gestión/plan/checkpoint. Comparación inversa exacta registrada por el script; no se alteró el texto ni la lista fuente.
- Comparación rama vs main: 968 ahead / 1 behind; rama base protegida sin escrituras.
- Estado: implementación visual completada; despliegue Pages y QA real móvil/escritorio pendientes.


### MAN-UX-IMG-MATRIX-004D — auditoría de image17
- Fuente Parte II image17.png (2398×3198; SHA-256 95ea05805a1dd07ea80b10f4109e0a5242c2d566bb9bd77c868977fb1722666a) es una infografía de inspección visual interna.
- El archivo existente m1_inspeccion_de_vehiculo_17.png es una fotografía panorámica de tablero (640×287), por lo que no corresponde a la fuente. Se conserva.
- La sección M3 §5 ya incluye los tres bloques textuales que resume la infografía; se insertará tras el bloque y antes de §6.
- Respaldo M3 blob 76706eae96505d6960956ca0259583ff071d00f6; CSS blob ae70cabb782335060e7dd8def30f897cfd3e06e1.


### MAN-UX-IMG-MATRIX-004D-CLOSE — cierre funcional de image17
- Commit funcional 848b1ab512f16047f9d64874b0239851f23c78a0; GitHub Actions 46792208614 SUCCESS.
- Asset WebP nuevo publicado y referenciado una sola vez en M3 §5. Se mantiene la fotografía m1_inspeccion_de_vehiculo_17.png intacta y separada de la infografía fuente.
- Comparación inversa exacta, IDs únicos, CSS balanceado, alt descriptivo y hash de fuente verificado por el script.
- QA de despliegue móvil/escritorio y teclado pendiente.


### MAN-UX-RECEPTION-IMG-009C — auditoría de image14/image15
- M3 §4, líneas 170–187: texto de aproximación y recepción del cliente; destino de Parte II image14.
- M3 §6, líneas 206–220: encabezado «I. Confirmación de Identidad del Vehículo»; destino de Parte II image15.
- image14 (842×1264) describe saludo/presentación, acercamiento cordial, solicitud de llaves/control y acompañamiento. image15 (1047×1203) describe marca, modelo, color, año, placa y VIN, con cotejo contra OT.
- Los recursos _14/_15 publicados son collages de controles interiores, por lo que no corresponden a los originales. No reemplazarlos.
- Respaldos exactos: M3 blob 2b82bb408120abbfb103b0d564bd90bf1bd02cdd; CSS blob 768775763d6f0d1e9dae2d1640388a7f6e4b12bc.


### MAN-UX-RECEPTION-IMG-009C-CLOSE — cierre funcional
- Commit funcional b9e65ce5e82d1e18f241893bc6d9a727abd6ac9d; GitHub Actions 46793170362 SUCCESS.
- Dos WebP nuevos publicados y referenciados en M3 §4 y §6. Los collages _14/_15 permanecen intactos.
- Comparación inversa exacta HTML/CSS, IDs únicos, alt text, referencias únicas y tamaños WebP dentro del límite.
- QA visual real responsive y teclado pendiente.


### MAN-UX-RECEPTION-IMG-009C-CLOSE — cierre funcional y despliegue
- Commit funcional b9e65ce5e82d1e18f241893bc6d9a727abd6ac9d; GitHub Actions 46793170362 SUCCESS.
- GitHub Pages 46793317799 SUCCESS (build y deploy).
- Dos WebP nuevos publicados y referenciados en M3 §4 y §6. Los collages _14/_15 permanecen intactos.
- Comparación inversa exacta HTML/CSS, IDs únicos, alt text, referencias únicas y tamaños WebP dentro del límite.
- QA visual real responsive y teclado pendiente.


### MAN-UX-RECEPTION-IMG-009D — auditoría de image19/image20/image22/image24
- Parte II image19: freno de estacionamiento (600×400; SHA-256 721a736a085ed612cb4cc0f8a1b65ed3807c7598326fbed967e8e8779dbf99d0).
- image20: pedal de freno (768×576; SHA-256 a6eab392e1c7ad09a28f1f54addd7d825e7cd81d0a6a2f80de882e5960c69c1e).
- image22: selector de cambios (1200×675; SHA-256 b1d2e34748d3e06abaa2aa37051ef8b0b34245e18ae393b10b8215d85545d1e6).
- image24: botón Start/Stop (626×417; SHA-256 1ed9c92b1e658ca9714c45219f9a279886e4572554e30f964a62751ebe469150).
- Los assets existentes _19/_22 son diagramas distintos; se conservan. Destino M3 §6, tras el texto de encendido.
- Respaldos: M3 blob 2b5a82f0154bb3a72f25bd380082306e5fe453c5; CSS blob 2a91a4a187ed7b7d0c5e4846366860bbdf28e589.


### MAN-UX-RECEPTION-IMG-009D-RETRY — corrección de idempotencia
- Run 46793962389: extracción PASS. Script image16/17 generó un commit documental duplicado (93e6cafd82b5be8d2b6dbc344ee7f58971cb7d9e) porque la guarda no estaba en el archivo versionado. Script image14/15 se detuvo al intentar comparar contra una base que ya contenía esas imágenes. No se produjeron cambios funcionales nuevos en M3/CSS.
- Se incorporan guardas idempotentes a ambos scripts para omitir los commits previos cuando los recursos ya están presentes y permitir que continúe el siguiente paso.


### MAN-UX-RECEPTION-IMG-009D-CLOSE — cierre de imágenes de seguridad/encendido
- Commit funcional 80b045d9f45723a2b89b8584b751998cbc3724c6; GitHub Actions 46794312159 SUCCESS.
- Cuatro WebP publicados en M3 §6; grid 2 columnas escritorio / 1 móvil. Pruebas estáticas y comparación inversa HTML/CSS PASS.
- Se cotejan recursos restantes: image23 coincide píxel a píxel con web _7; image25 con _11; image27/29 con _14; image28/30 con _15. Se mantienen referencias existentes y no se generan duplicados.
- El multímetro fuente image13 contiene marca de agua Depositphotos; no se identifica recurso autorizado equivalente entre 214 medios fuente y 86 assets web inspeccionados. Se conserva el original sin publicarlo.
- Próximo: auditoría image18 WMF, image21 EMF, image26 y restantes; buscar una fuente con licencia clara para el multímetro. QA visual real pendiente.


### MAN-UX-RECEPTION-IMG-009E — auditoría WMF/EMF
- image18.wmf: giro de llave y tablero con testigos (SHA-256 eb367414c3b65a8a695abbd4725ce5fe6cd461d87530aee4369fcece2e44ff52).
- image21.emf: operación de palanca de cambios manual (SHA-256 5ec2c1aecd8210204db816b8fddec8d3cfe8ff2ad7ee92dccfbedaf56aa92540).
- No se detectan equivalentes exactos entre los assets web. Se convertirán con LibreOffice Draw y PyMuPDF, recortando márgenes blancos, sin modificar el contenido vectorial.
- Destino: M3 §6, grid complementario que reutiliza la clase responsive existente. Respaldos M3 blob 2b5a82f0154bb3a72f25bd380082306e5fe453c5; CSS blob 2a91a4a187ed7b7d0c5e4846366860bbdf28e589.


### MAN-UX-RECEPTION-IMG-009E-CLOSE — cierre de WMF/EMF
- Commit funcional 48af679c1223a6dda15f52b7ead14c3d9a0eeb35; GitHub Actions 46795675689 SUCCESS, incluida instalación de LibreOffice Draw y conversión de los dos vectores.
- Se publican m3_giro_llave_y_testigos.webp (1226×356; 33,908 bytes) y m3_cambio_manual_velocidades.webp (580×389; 29,114 bytes) en un grid complementario M3 §6. Se reutiliza CSS existente sin cambios.
- Comparación inversa HTML exacta, IDs únicos, referencias/alt únicos y WebP válidos. image23/25/26 y collages 27–30 cotejados como assets existentes.
- Pendiente: QA visual real responsive/teclado; multímetro image13 sin licencia verificada.


### Corrección de metadatos MAN-UX-RECEPTION-IMG-009E
- Se cotejan los valores exactos desde el checkpoint de ejecución 46795675689: m3_giro_llave_y_testigos.webp 1226×356, 33,908 bytes, SHA-256 2a11fcf5a80e08aee0a0ecf5cf8e5b5d69e4c9c17d1c2c59eff52c156e48b36c; m3_cambio_manual_velocidades.webp 628×437, 17,064 bytes, SHA-256 77b2a1332a4e72d3b65e5c71e77c379dfb151d21185595e4b9b9efaa8b4cdf37.
- Se corrigen metadatos resumidos del checkpoint de cierre; los assets y el commit funcional no cambian.


### MAN-UX-RECEPTION-IMG-009F — auditoría de formato de orden
- image12.png e image13.png son duplicados exactos (1294×1112; SHA-256 97e8f40d7ff0be8aa553656f4145e8e87608e668c43591ab0e348457a64d68e8). Se usa una sola copia.
- Contenido: formato de orden de trabajo anotado con número de orden, instalación, cliente, datos del vehículo, servicio, herramientas, funcionalidades, estado, firmas y observaciones.
- Destino: M3 §4 después de la infografía de recepción y antes de §5. No se detecta equivalente directo en assets web.
- Respaldos M3 blob 2b5a82f0154bb3a72f25bd380082306e5fe453c5; CSS blob 2a91a4a187ed7b7d0c5e4846366860bbdf28e589.


### MAN-UX-RECEPTION-IMG-009F-CLOSE — cierre funcional
- Commit funcional 4233a598943d819bf6a2fbb687e594784abff682; GitHub Actions 46796496850 SUCCESS.
- image12/image13 duplicadas exactamente; se publica una sola copia WebP en M3 §4. Referencia, alt, IDs y CSS validados; comparación inversa exacta.
- QA visual desplegado y legibilidad de campos pequeños en móvil pendientes.


### MAN-UX-TOOLS-IMG-001 — auditoría de M5
- _4 muestra un cutter; _5 muestra una pinza crimpeadora, pero su alt decía pelacables. Se propone mover cada recurso a su encabezado correspondiente y corregir el alt de _5.
- Parte II image4.jpeg (1200×1147; SHA-256 be4bd3be4fdfb9660ebe85c850ea47cc5e0145f0fd8e72c9c5cfbf751b931708) muestra un pelacables auténtico; no se detecta equivalente exacto en assets.
- _3 (ratchet/llaves) y _6 (corte diagonal) permanecen bajo Otras Herramientas.
- Respaldo M5 blob 9e07dc4ce1bbaefa64ef8d5db847d305a6a92fef; CSS blob 36f0d49b9f61afe5a3c4707f0f3840c5525ef1ab.


### MAN-UX-TOOLS-IMG-001-RETRY — precondición de reubicación
- Run 46797573520: los pasos previos PASS; script M5 bloqueó erróneamente porque detectó _4/_5 en su ubicación original, en lugar de reconocer que debía moverlos. No se produjo commit funcional ni cambios de HTML.
- Se ajusta la guarda para bloquear solo una integración parcial (nuevo pelacables o alt de crimpadora ya corregido) y permitir los bloques antiguos en el grupo inicial.


### MAN-UX-IMG-RECOVERY-002 — lista de imágenes y extractor local
- **Archivos nuevos:** `documentos/gestion/IMAGENES_PENDIENTES_EXTRAER.md` y `scripts/extraer_imagenes_fuentes_local.py`.
- **Evidencia de origen:** Actions run 46874465522 SUCCESS. Se procesó el PDF de 115 páginas: 302 imágenes incrustadas y 24 páginas renderizadas como fallback; siete DOCX: 223 medios auditados; 549 filas de inventario y 0 errores bloqueantes.
- **Pendientes de cotejo visual:** Parte I image7; Parte II image16; Parte V image4/image18/image23 (diagramas de relé diferentes), image5/image6/image7, image15/image16/image17 y image31.
- **No solicitar de nuevo:** Parte I image14 ya tiene cobertura; Parte I image13 tiene marca de agua y fue sustituida por ilustración SVG original en M5; medios ya integrados en M3/M5/M7 se reutilizan.
- **PDF fallback:** 24 páginas sin objeto raster independiente cuentan con PNG completo; solo se requiere recorte manual si se necesita aislar una figura.
- **Riesgo:** los esquemas de relé, fusibles y CDI no son instrucciones universales; no publicar ni asignar sin identificar aplicación y validar con documentación OEM.
- **Limitación:** el script local nuevo requiere ejecución en el equipo del usuario para validar dependencias/entorno; PyMuPDF es necesario para PDF. El bypass CRC reproduce la compatibilidad histórica de los DOCX del repositorio.


### MAN-UX-IMG-RECOVERY-002 — revisión del script local
- El script local conserva todos los medios DOCX y no depende de Word instalado; incluye el bypass CRC ya utilizado por los scripts de fuente del repositorio.
- Se amplía el recorrido XML para considerar párrafos dentro de tablas, además de párrafos directos.
- PDF: extrae XObjects e imágenes detectadas por página; si no hay imagen recuperable, genera render PNG completo a 2×.
- El TSV registra documento, tipo, página/párrafo, contexto, formato, bytes y SHA-256.
- Revisión estática: sin cambios sobre documentos fuente; los formatos WMF/EMF/WDP se conservan. La prueba local queda pendiente por depender del entorno del usuario.


### MAN-UX-IMG-RECOVERY-003 — comparación PDF/Word y deduplicación
- Se compararon 302 imágenes raster del PDF con 214 imágenes raster de los DOCX de las siete partes.
- La comparación por píxeles RGBA detectó seis coincidencias cruzadas, aun con codificaciones distintas:
  - PDF p30 xref344 = Parte III image4.
  - PDF p65 xref549/xref550 = Parte V image10/image11.
  - PDF p66 xref561 = Parte V image12.
  - PDF p72 xref610 = Parte V image29.
  - PDF p85 xref698 = Parte VI image25.
- También se detectaron 45 repeticiones internas PDF y 26 internas DOCX; la unión de ambas fuentes tiene 439 imágenes visualmente únicas.
- Se actualizan extractor de Actions y script local para indexar DOCX primero y hacer que PDF reutilice la copia Word. Las repeticiones quedan en TSV como DUPLICADO_REUTILIZADO, conservando página/contexto.
- El usuario pidió que las instrucciones estén en el mismo MD de la lista; ya están integradas en IMAGENES_PENDIENTES_EXTRAER.md.
- Nueva ejecución Actions 46877648153 pendiente de conclusión.


### MAN-UX-IMG-RECOVERY-003 — resultado final
- Actions run 46878861942 SUCCESS; artifact 15602995648.
- Inventario 549 filas; PDF: 302 apariciones, 251 archivos únicos y 51 referencias reutilizadas; fallback: 24 páginas; DOCX: 223 medios auditados y 27 duplicados identificados (26 raster y 1 WDP); cero errores.
- Prueba real del script local: 549 referencias, 447 archivos únicos y 78 referencias duplicadas reutilizadas.
- Validación del artefacto: cero coincidencias visuales PDF↔DOCX restantes en el directorio PDF; cero duplicados internos en los 251 archivos PDF; cero desajustes hash/ruta canónica.
- Las seis coincidencias PDF↔Word están registradas apuntando al medio DOCX original; las 45 repeticiones internas PDF se refieren a su primera copia.
- Se mantienen los medios Word originales y su nomenclatura imageN para compatibilidad con integradores; el script local crea una salida física consolidada sin duplicados.


### MAN-UX-IMG-RECOVERY-003 — ajuste de documentación
- El MD principal queda sincronizado con el resultado final Actions #29 / artifact 15602995648 y con la prueba local real (447 únicos, 78 reutilizaciones).
- Se precisa el recuento DOCX: 27 duplicados en total, 26 raster y un WDP; los originales se preservan por compatibilidad de referencias.


### MAN-UX-IMG-WARNING-ICON-001 — requisito global de reutilización
- Se registra la solicitud de mantener una sola copia del icono triangular con signo de admiración usado en notas importantes/advertencias.
- El recurso conocido es `assets/images/warning_icon.png`; Parte V image24 fue identificado previamente como duplicado exacto.
- La auditoría pendiente debe revisar referencias HTML/CSS y archivos físicos; cualquier aviso debe reutilizar la ruta canónica. Solo se retirarán duplicados idénticos tras comprobar dependencias. Iconos triangulares con significado/diseño distinto quedan fuera del alcance.
- Estado: requisito registrado; auditoría e implementación pendientes.

### MAN-UX-IMG-WARNING-ICON-001 — auditoría de referencias y hallazgo M7
- Se revisaron los diez módulos, la portada, CSS y JavaScript compartidos y el inventario de assets.
- 11 cuadros `.warning-box` en M1, M2, M3, M4, M5 y M9 ya apuntan al mismo archivo `../assets/images/warning_icon.png`; no hay copias adicionales con nombre de advertencia en `assets/images/` (101 recursos en total).
- La clase CSS `.warning-icon` ya fija 24×24 px y evita que el icono se comprima; `.warning-box` usa flex. No se requiere cambio de estilos.
- Parte V image24 es un duplicado píxel a píxel identificado en la auditoría de fuentes, pero no está publicado como asset separado.
- Hallazgo: M7, línea 35, presenta una «Advertencia técnica» explícita fuera de `.warning-box`; no muestra el icono común. Se corrige únicamente ese bloque para que use el componente existente.
- Archivos auditados: `modulos/modulo1.html` a `modulos/modulo10.html`, `index.html`, `assets/css/style.css`, `assets/js/image-layout.js`, `assets/js/main.js`, `assets/js/navigation.js`, listado de `assets/images/`.
- Plan: `documentos/gestion/Plan_implementacion_UX075.md`.

### Resultado MAN-UX-IMG-WARNING-ICON-001 — implementación y validación
- M7: el aviso «Advertencia técnica» se integró al componente `.warning-box` y reutiliza `../assets/images/warning_icon.png`; texto íntegro.
- Conteo final: 12 cuadros de advertencia y 12 iconos, todos con la misma ruta canónica, distribuidos en M1, M2, M3, M4, M5, M7 y M9. Cero rutas alternativas en las clases `.warning-icon`.
- `assets/images/`: 101 archivos, una sola copia de `warning_icon.png`; el duplicado Parte V image24 no se publica como asset.
- CSS intacto; clases existentes `.warning-box` y `.warning-icon` reutilizadas. M7 mantiene 28 div de apertura y 28 de cierre.
- Code Review favorable: diff limitado al bloque objetivo; sin incidencias bloqueantes ni regresiones detectadas.
- GitHub Pages run 46884015283: SUCCESS, build y deploy.
- Commit funcional: `baff87ba61f7626b3022f9f660574037d7ba526e`. Tarea completada.


### MAN-UX-IMG-MATRIX-004E — cotejo de Parte I image7 (GV300W)
- Fuente: Parte I `word/media/image7.png`, párrafo 240; 449 × 318 px, RGBA, 154,078 bytes; SHA-256 `5f71d25795d8be11d2df666946ae45cdd46c4aa8f630cd041fbc6caea9125fb2`.
- La figura muestra la etiqueta GV300W, el conector lateral y la tabla impresa de asignación de pines. El mapa de contexto identifica la familia GV300; la etiqueta de la figura permite precisar que el dispositivo fotografiado es GV300W.
- Se cotejó visualmente con `assets/images/m2_etiqueta_gv300w_redacted.webp` (blob `fb80558b04a2058a8e5ef1e608a4fb3e1c75a305`). Corresponde a la misma fotografía y al mismo detalle técnico; la versión publicada difumina el código de barras y el IMEI.
- M2 ya contiene una única referencia al asset dentro de «Identificación de etiquetas GV300LAU y GV300W», con alt descriptivo y pie de imagen que identifica la variante y advierte que sus especificaciones son propias del modelo.
- Hallazgo resuelto por reutilización: no publicar el archivo fuente con el identificador legible, no duplicar el asset y no modificar HTML/CSS.
- Verificación: fuente/asset cotejados visualmente; ubicación correcta; identificador oculto en el recurso publicado; sin cambios funcionales. Plan UX076.


### MAN-UX-IMG-MATRIX-004F — cierre de matriz visual de Parte I
- `image1.jpeg` (920 × 495; SHA-256 `3ccd9f915d5449c2c99a7f256c86924663939d0d5e51ea748b86d9606ce8f481`) es el collage de cinco vehículos y coincide visualmente con `assets/images/intro_manual_borrador_i_2.png`, ya usado como portada en `index.html`; no se duplica.
- `image14.jpeg` (225 × 225; SHA-256 `31a3ba734c00b56d93871ccb1b338a37937a9eb5d83bc5d7feab20a02281bc8e`) muestra un probador de línea y coincide visualmente con `assets/images/m1_herramientas_necesarias_1.png`, ya insertado en M5 con texto y alt correspondientes.
- `hdphoto1.wdp` (612 × 612; SHA-256 `8bc29505ea87bb8c6b759b513c9e41aa89b4a45598773f846fa717b026e3cebf`) se inspeccionó mediante conversión de una copia de trabajo; contiene el mismo símbolo triangular de advertencia amarillo/negro que `assets/images/warning_icon.png`. Se conserva la imagen maestra única; el WDP fuente no se publica como segundo asset.
- `image7.png` ya está cubierta por `m2_etiqueta_gv300w_redacted.webp` en M2; el asset oculta el código de barras y el IMEI.
- `image13.png` muestra una fotografía de multímetro con marca de agua «pngtree» y se excluye. M5 ya dispone de `m5_multimetro_digital.svg`, ilustración original genérica.
- Las correspondencias de image2–image6, image8–image12 ya constan en MAN-UX-IMG-MATRIX-004A. Los recursos se mantienen en sus destinos existentes; no se modifica HTML/CSS/JS ni se añaden assets.
- Aceptación: los 14 medios raster y el WDP tienen destino o exclusión documentada; inspección visual de los elementos pendientes PASS; sin duplicados nuevos. Tarea completada. Plan UX077.


### MAN-UX-PARTV-IMG-006D — asignación contextual de los 31 medios
- Fuente inspeccionada: artifact `fuentes-extraidas.zip`, ID 15596249451, run 46871152142. Mapa `docx_image_context.tsv`: 31 referencias para Parte V, todas con estado OK y con párrafo/contexto/bytes/SHA-256. Se revisaron visualmente los 31 medios raster.
- Asignación: image1–4 → M7 señal/encendido; image5–9, image15–17 e image19 → M7 bomba/fusilera; image10–12 e image29 → QR/video; image13 → Sleep Mode (ya integrada); image14 → testigo (ya integrada); image18, image20–23 → ignición/BCM/arranque; image25–28, image30–31 → motocicletas/CDI.
- image4 se referencia en dos párrafos (p31/p269) pero corresponde al mismo archivo físico; evitar duplicación. image13 aparece en p98/p100 y se mantiene una sola referencia publicada. image24 aparece en p229/p260 y es duplicado exacto del icono maestro `assets/images/warning_icon.png`; no publicarlo de nuevo.
- La inspección de `assets/images/` no encontró equivalentes exactos adicionales para las fotografías/diagramas específicos pendientes. Los assets M7 image13/image14 existentes se reutilizan.
- Restricciones: diagramas de relay, fusilera, BCM y CDI dependen del modelo/año/configuración; no validar terminales, polaridad ni método por similitud visual. Requieren documentación OEM legible y aprobación técnica antes de incorporarse como instrucciones. QR no se publica sin verificación de destino, contenido y permiso.
- Resultado de auditoría: mapeo editorial PASS; publicación técnica de diagramas y QR bloqueada correctamente; cero cambios funcionales/assets. Plan UX078.


### MAN-UX-PARTV-QR-010 — decodificación de QR Parte V
- Artifact inspeccionado: 15596249451, run 46871152142. Se extrajeron los cuatro PNG originales y se decodificaron con lector QR independiente.
- image10 (p69; SHA-256 `12a4bfbdf13946ebc4a16c73f81d3701da10bf319928144db7ed58324048f8aa`) codifica `https://www.youtube.com/watch?v=gukqmK_ywoU&list=PL_WdHAZ-tPPBbJ4qfnJ1VIa6ctnNPfBoc&index=6`; contexto DOCX: comportamiento de alimentación de bomba tradicional.
- image11 (p78; SHA-256 `53c4ab90801f06268ea3135f47d48e747a2f8f1304951328561e9bdf69ed6599`) codifica `https://youtu.be/Cn7qpCiL9WU?si=B57HKXcJMvaLt-jK`; el texto inmediato indica «Escanea este código QR para ver el video», antes de bomba tipo ignición.
- image12 (p96; SHA-256 `dd9d6f3e71a6e8eeae06652d1fb1ed0fc4b977d6468a1c25b2e7cc74b55fbd13`) codifica `https://www.youtube.com/watch?v=qtF-RcteLsk&list=PL_WdHAZ-tPPBbJ4qfnJ1VIa6ctnNPfBoc&index=2`; contexto: identificación de línea, multímetro y puertas cerradas. El encabezado de sección requiere cotejo completo.
- image29 (p253; SHA-256 `2b255c6cd7fa59c2b314efb41be449b9f61d56c749b9bfaaf654acb77f03a8`) codifica `https://youtu.be/IfSSr1jprfs?si=5DtpX2IAdShgsib6`; contexto: consideraciones del método de apagado en motocicletas.
- Resultado: decodificación 4/4 PASS; contexto fuente 4/4 recuperado; sintaxis HTTPS/YouTube 4/4 PASS. No se pudo consultar YouTube desde el entorno de trabajo; títulos, disponibilidad actual, contenido real y derechos de redistribución permanecen sin verificar. Se evita atribuir metadatos no observados y no se publican enlaces activos.
- Sin cambios de código ni assets. Plan UX079.


### MAN-UX-SAFETY-011 — auditoría de riesgo de identificación de ignición en M7
- **Archivo:** `modulos/modulo7.html`, línea 361 (bloque «Prueba de confirmación de Ignición»).
- **Hallazgo:** el texto indica cortar el cable sospechoso con el vehículo apagado e intentar encenderlo; si no arranca o se apaga, lo presenta como identificación correcta.
- **Riesgo/impacto:** intervención invasiva sobre un conductor sin identificación confirmada; puede producir averías, activar fallas o afectar módulos/circuitos. La respuesta del vehículo no constituye una validación segura ni universal de la función del conductor.
- **Dependencias:** diagrama OEM por marca/modelo/año/versión/mercado, procedimiento de servicio y aprobación del responsable técnico. No se dispone de esa evidencia para autorizar una alternativa concreta.
- **Evidencia relacionada:** Auditoría.md (registros previos) líneas 735, 871, 1149 y 1659; Consolidacion_prioridades_UX.md clasifica el retiro/sustitución como P0 y prohíbe editar procedimientos eléctricos sin aprobación OEM/técnica.
- **Respaldo:** blob de M7 `f2a07294533cfc709e2d1d330e17dbede6c4c94d`; se verificó que el SHA coincide con el blob actual.
- **Decisión de auditoría:** registrar como bloqueo P0. No modificar el contenido durante esta fase. No publicar un método de medición alternativo, pinout, color, conexión o punto de corte sin validación.
- **Plan:** Plan_implementacion_UX080.md.


### MAN-UX-RECEPTION-012 — auditoría de identidad documental y posición de transmisión
- **Archivo:** `modulos/modulo3.html`, sección 3 «Recepción del Vehículo» y sección 6 «Procedimiento estándar de Inspección».
- **Hallazgo 1:** la lista textual de identidad compara marca, modelo, placa y color; año y VIN aparecen en la infografía/alt y campos de formulario, pero no en la instrucción textual.
- **Hallazgo 2:** no se explicita la acción ante discrepancia entre documentos/orden y vehículo. La presentación 1 contiene ejercicio de discrepancia de placa con detención y reporte.
- **Hallazgo 3:** la verificación actual menciona neutral para vehículos mecánicos y freno de emergencia, pero no especifica P para transmisión automática. La presentación 2 indica neutral o P según transmisión.
- **Evidencia:** registros de Auditoría.md líneas 1188, 1637 y 1758; fragmento M3 líneas 150–260 auditado en la rama actual.
- **Impacto:** identificación incompleta en texto y ambigüedad en el estado de transmisión antes de la inspección.
- **Dependencias/riesgos:** conservar la contradicción Smart Key ya documentada; no resolverla en esta tarea. La acción ante discrepancia se limita a detener y reportar, conforme al ejercicio fuente; no se añaden requisitos de retención de documentos ni datos nuevos.
- **Respaldo:** blob exacto M3 `8de683ab8aeb659e42b17751678a50761a1ce767`.
- **Plan:** Plan_implementacion_UX081.md.


### Resultado MAN-UX-RECEPTION-012 — cambio mínimo M3
- Se modifican tres fragmentos: identidad incluye año/VIN; discrepancias documentales se detienen y reportan al supervisor; posición de transmisión manual/automática se distingue como neutral/P, con freno de estacionamiento.
- Evidencia: presentaciones 1 y 2, previamente trazadas en Auditoría.md líneas 1188, 1637 y 1758.
- Comparación inversa contra blob M3 `8de683ab8aeb659e42b17751678a50761a1ce767`: PASS.
- Validación estática: div balanceados; IDs únicos; sin cambios CSS/JS/assets, formularios ni Smart Key.
- Pendientes: Code Review independiente, Actions/Pages y QA navegador/teclado real.


### MAN-UX-RECEPTION-012 — Code Review y despliegue
- Diff del commit `45ae8d9702acdcc3108cf758a584823679122126` revisado: solo tres fragmentos textuales de M3 más registros; sin cambios en estructura HTML, IDs, formularios, imágenes, CSS o JS.
- La lista de identidad incluye los seis campos fuente; la discrepancia detiene la recepción y se reporta al supervisor; transmisión manual/automática queda diferenciada como neutral/P.
- No se resolvió ni alteró la contradicción Smart Key.
- Code Review: 0 incidencias bloqueantes; alcance y correspondencia fuente aprobados.
- GitHub Pages run 46899989411: build SUCCESS, deploy SUCCESS y report-build-status SUCCESS.
- QA visual/responsive, teclado y lector de pantalla en navegador real permanecen pendientes.


### MAN-SRC-011-O — auditoría de sincronización de matriz Parte III
- **Archivo:** `documentos/gestion/Matriz_trazabilidad_fuentes_web.md`, secciones MAN-SRC-011-I/J/L/M/N y tabla de Parte III (líneas 393–485).
- **Hallazgo:** la matriz conserva estados previos que no reflejan todas las implementaciones recientes: higiene/limpieza se desarrolló en M6 §6.4; desmontaje y almacenamiento se ampliaron en M6; M3 incorporó recepción/inspección, imágenes, año/VIN, respuesta ante discrepancias y posición P; M4 recibió criterios de tendido/registro. Algunas filas antiguas todavía dicen «no aparece», «pendiente» o «sin alt» sin reflejar el cierre posterior.
- **Estado que debe conservarse como pendiente:** política de batería y excepciones OEM; procedimientos de identificación de cables y probador; diagramas/relés 85/86 y L200; calibres/colores; derechos de imagen coaxial/fibra; QA real responsive/teclado; privacidad/consentimiento del audio.
- **Evidencia de cambios recientes:** MAN-UX-RECEPTION-012 commit `45ae8d9702acdcc3108cf758a584823679122126` / Pages run 46899989411 SUCCESS; MAN-UX-EDT-146 commit `61588526cfedc667cd3fcfbe404b8b47a175eb61`; registros de auditoría e integración existentes.
- **Respaldo:** blob exacto `4bf5d928dc99d0d0abe14e5614a0dab00218d512`.
- **Decisión:** añadir una actualización fechada y trazable al final de la matriz, sin borrar ni reescribir hallazgos históricos. La actualización distingue cubierto, parcial, bloqueado y pendiente de QA.

### MAN-SRC-011-O — actualización de matriz de trazabilidad
- Se agrega una sección fechada a Matriz_trazabilidad_fuentes_web.md que actualiza la cobertura de Parte III con las implementaciones verificadas en M3/M4/M6 y los bloqueos vigentes de M5/M7.
- Se distingue texto implementado de cobertura parcial, dependencias OEM, derechos de imagen y QA visual pendiente.
- La sección conserva los registros previos sin borrar hallazgos históricos; no se modificó HTML/CSS/JS/assets.
- Comparación: el contenido anterior de la matriz permanece íntegro como prefijo exacto.


### MAN-SRC-011-P — revisión cruzada de seguridad Partes IV–VI (2026-12-02)
- **Fuentes:** DOCX Parte IV (2.9, 3–6); Parte V (6.5.1–6.5.5); Parte VI (6.5.6–6.10), extraídos en artifact 15602995648. SHA-256 ZIP: `a0a66e1644477cd272bea430ed4e591263d592e7c645402b8115e5c8051e34a4`.
- **M7 actual:** blob `f2a07294533cfc709e2d1d330e17dbede6c4c94d`. Contiene configuración básica de relé y caso L200 con instrucciones históricas de pines; también conserva sección de relé para motocicletas (líneas 168–180), prueba invasiva de corte en identificación IGN (línea 361) y advertencias generales posteriores para Push Start, bomba, ignición, bloqueo de arranque y motocicletas (líneas 421–435). Las advertencias no neutralizan por sí solas los pasos antiguos.
- **M9 actual:** blob `bef3fddd9d9c16334f266d02fc1c73a805a8ebb6`. Incluye evaluación de factibilidad, consulta de documentación autorizada, separación entre ubicación y bloqueo y criterios generales para EV/HV, Push Start, pesados, motocicletas y alta gama. No reproduce la lista detallada de modelos de Parte VI; mantener la decisión de no añadir listas por año/versión sin verificación.
- **M4 actual:** blob `5a265bad08b99fcd3a85c0040a976faa5343e710`. Contiene arnés, terminales, empalmes y checklist; calibres, pinouts y conexiones concretas siguen condicionados a dispositivo/vehículo y documentación técnica.
- **M2 actual:** blob `aff9be2533c5a0c5d62c740740e974f6b0f64c66`. Contiene pines generales de micrófono/audio; no debe asumirse que ello valida automáticamente MICP/AGND de otra versión de arnés.
- **Hallazgos dirigidos:** (1) relé de motocicleta/CDI depende del tipo de CDI y del diagrama; (2) Push Start de Parte V propone aplicar señales en conductores del botón, con riesgo de BCM/Smart Key y apagado inesperado; M7 actualmente advierte no intervenir sin diagrama OEM; (3) corte de bomba y BCM no son universales y pueden afectar motores/sistemas distintos; (4) bloqueo de arranque se distingue como método que no debe detener un vehículo en movimiento; (5) Parte VI clasifica vehículos no aptos y separa instalación de ubicación de función de bloqueo; (6) terminales, alimentación/fusibles, IGN y seguros requieren validar calibre, carga, circuito, BCM y documentación; (7) antena GNSS no equivale a cobertura GSM; (8) micrófono requiere pinout por modelo y política de consentimiento/aviso, acceso y retención.
- **Decisión:** mantener la matriz K como parcial/bloqueada según dependencia. No se cambian HTML/CSS/JS/assets ni se publica un nuevo procedimiento. La revisión no equivale a aprobación OEM.

### MAN-SRC-011-P — resultado de revisión cruzada Partes IV–VI
- Se cotejaron secciones de relés/motocicletas, empalmes, terminales, botón de pánico, IGN/ACC/START, Push Start, bomba, BCM, bloqueo de arranque, vehículos no aptos, alimentación, seguros, antena y micrófono.
- M7 contiene instrucciones heredadas de relés/L200/motocicletas y prueba invasiva de corte, además de advertencias nuevas. Las advertencias no sustituyen la retirada/revisión de los pasos anteriores.
- M9 tiene criterios generales de factibilidad; no se añade la lista de modelos fuente sin validación de año/versión/mercado.
- M2/M4 contienen pines y periféricos generales, pero no validan automáticamente variantes de arnés. Privacidad/consentimiento de audio sigue pendiente.
- No se modificó código. Los bloqueos P0 requieren documentación OEM y aprobación técnica.

### MAN-SRC-011-D-PRIVACY — privacidad y audio: revisión complementaria
- Parte VII indica que el micrófono es un servicio adicional a solicitud del cliente y exige confidencialidad del técnico, pero no define consentimiento/aviso a ocupantes, finalidad, acceso, retención o eliminación de audio.
- Parte VI §6.10 aporta compatibilidad/pinout para GV300W/GV310LAU; esto no cubre la gobernanza del audio.
- M2 solo documenta señales/pines de micrófono/audio; M4 menciona micrófonos en la integración del arnés. No se localizó política de consentimiento, aviso, acceso, retención o eliminación.
- La discreción/confidencialidad no debe confundirse con autorización para grabación encubierta. No publicar instrucciones que promuevan ocultar la captación sin consentimiento informado.
- Estado: brecha P0 de privacidad confirmada. Requiere política corporativa aprobada antes de redactar o integrar un procedimiento de audio.
- Evidencia fuente: artifact 15602995648; SHA-256 ZIP a0a66e1644477cd272bea430ed4e591263d592e7c645402b8115e5c8051e34a4.

### MAN-SRC-011-D — cierre de auditoría de privacidad (bloqueo de implementación)
- Se confirma que la fuente solo establece servicio a solicitud del cliente y confidencialidad del técnico; no define consentimiento/aviso a ocupantes, finalidad, activación, acceso, retención ni eliminación.
- M2/M4 no contienen política equivalente. El pinout de micrófono no cubre gobernanza de audio.
- Se bloquea cualquier procedimiento de captación/ocultamiento hasta recibir política corporativa aprobada. No se declara cumplimiento legal ni se inventa política.
- Matriz y plan UX084 actualizados; sin cambios HTML/CSS/JS/assets.

### MAN-SRC-011-F — verificación estática de navegación M8/M9/M10
- M8/M9/M10 tienen 1/2/3 acordeones respectivamente; navigation.js les asigna IDs deterministas tema-mN-index y genera enlaces al módulo correspondiente.
- IDs actuales únicos: M8=5, M9=6, M10=7. Los hashes internos declarados existen; M8/M9/M10 enlazan al índice con ../index.html.
- style.css, main.js, navigation.js e image-layout.js existen en sus rutas relativas. warning_icon.png es un recurso binario y no puede validarse con fetch de texto; no se marca como ausente.
- Resultado: no se detectan anchors rotos ni una corrección estática justificada. Navegador/teclado/lector de pantalla real pendiente.

### MAN-SRC-011-F — resultado de verificación estática de navegación
- No se detectan anchors internos rotos en M8/M9/M10; IDs únicos y enlaces de retorno presentes.
- navigation.js genera los IDs de acordeones y enlaces del índice de forma dinámica.
- La verificación estática no sustituye QA de navegador, teclado, foco, lector de pantalla o red lenta.
- No se modifica código.

### MAN-SRC-011-G-M8-M10 — recuperación segura de contenido M8–M10
- M8: triage inicial de seis pasos y ocho síntomas; la primera respuesta es visual/no invasiva y deriva a monitoreo o procedimiento autorizado. No se publican pasos de fusibles, relés, cortes, restauración, corriente en serie ni batería.
- M9: evaluación previa de factibilidad para EV/HV, Push Start/Smart Key, pesados/refrigerados, motocicletas y alta gama; separa ubicación GPS de bloqueo y exige detener si no hay procedimiento aprobado.
- M10: se sustituyen afirmaciones no respaldadas sobre VAG, Toyota/Lexus y BMW/Mini por cautelas de consulta OEM por modelo/año/versión.
- Commits: M8 16fc2c17847c038eb76d9da43443361f0fa00438; M9 61ba35d91de85e16a7cd24e0879c18119f8aeafe; M10 5828ffa0c760f8d182377117331f84cae02bf0d3.
- **Resultado:** recuperación editorial segura completada para el alcance autorizado. Valores, mediciones, pinouts y procedimientos técnicos permanecen bloqueados por OEM. QA real de navegador pendiente.

### MAN-SRC-011-G — resultado de reconciliación M8–M10
- Se confirma cobertura segura implementada en M8/M9/M10 mediante commits ya registrados.
- M8 no incorpora procedimientos eléctricos invasivos; M9 suspende cuando falta método autorizado; M10 no generaliza comportamientos por fabricante.
- Los procedimientos detallados de diagnóstico eléctrico/batería, valores de consumo y modelos específicos permanecen bloqueados.
- La matriz se actualiza con estados actuales. Sin cambios de código.

### MAN-SRC-011-E-BATTERY — batería y consumo parasitario: revisión complementaria
- Se revisa Parte VII (diagnóstico de consumo parasitario, prueba comparativa GPS conectado/desconectado, prueba temporal de alimentación, batería interna, batería y alternador).
- Hallazgos: ±0,60 mA no es límite universal; el tiempo de reposo depende del vehículo; corriente con multímetro en serie requiere protección y puede fundir el fusible/causar daño; alimentación temporal a ignición puede afectar funciones que requieren alimentación permanente; desconectar batería 24–48 h no es procedimiento universal; tensión de reposo no determina por sí sola capacidad de arranque.
- M8 actual solo registra el reclamo de descarga de batería y deriva a evaluación técnica; no publica valores ni procedimientos de medición.
- Decisión: conservar el triage seguro y no trasladar procedimientos de batería/alternador sin aprobación técnica/OEM, especificación del vehículo e instrumento adecuado.
- Artifact fuente 15602995648; SHA-256 ZIP a0a66e1644477cd272bea430ed4e591263d592e7c645402b8115e5c8051e34a4.

### MAN-SRC-011-E — resultado de auditoría de batería/consumo
- M8 se limita correctamente a registrar el reclamo de descarga y derivar a evaluación técnica.
- No se trasladan los valores ±0,60 mA, medición en serie, prueba temporal de alimentación, desconexión 24–48 h ni criterios de voltaje como límites universales.
- Se documentan dependencias OEM, especificación de dispositivo/firmware, instrumento y aprobación del responsable técnico.
- Matriz actualizada; sin cambios de código.

### MAN-SRC-011-G-TOOLS — inspección de medios y cotejo M5
- Se inspeccionaron visualmente los 33 medios de Parte II: 28 raster y 5 WDP/WMF/EMF convertidos localmente para inspección. Se identificaron herramientas, formularios, infografías de recepción, controles del vehículo, iconos, terminales, materiales y relé.
- M5 contiene descripciones de desarmadores, multímetro básico, probador de línea, cutter, pelacables y remachadora; «Otras Herramientas» solo tiene imágenes y «Otros materiales utilizados» está vacío.
- Brechas: falta checklist de preparación logística; probador incandescente sin advertencias SRS/BCM/ECU/CAN; multímetro sin límites de medición de corriente/continuidad; image7 terminales, image9 materiales, image6 adhesivo sin integración textual; image8 relé gris sin identidad técnica confirmada.
- Se mantiene el bloqueo de edición M5 hasta cerrar auditoría global. No se publican pinouts ni procedimientos eléctricos. Se preservan duplicados y assets existentes.
- Artifact 15602995648; SHA-256 ZIP a0a66e1644477cd272bea430ed4e591263d592e7c645402b8115e5c8051e34a4.

### MAN-SRC-011-G-TOOLS — cierre de cotejo visual/textual M5
- Se inspeccionan los 33 medios de Parte II, incluidos 3 WDP, 1 WMF y 1 EMF convertidos localmente para inspección. Se distinguen imágenes de herramientas, formularios, controles, materiales, terminales y relé.
- M5 describe herramientas principales; faltan descripción de Otras Herramientas, inventario de Otros materiales y checklist logístico.
- Multímetro/probador quedan parciales por límites de medición y riesgo de circuitos SRS/BCM/ECU/CAN. No copiar procedimientos de sondeo/corriente sin aprobación.
- Image8 relay gris permanece bloqueada por identidad técnica insuficiente; image6/7/9 requieren contexto antes de integrar.
- Matriz actualizada; sin cambios de código/assets.

### MAN-SRC-011-A-MASTER — diferencia de versión PDF/DOCX
- El usuario había confirmado que el PDF es compilación de los siete DOCX; la comparación textual confirma solapamiento sustancial, pero no identidad de contenido/versiones.
- DOCX Parte VII contiene un diagnóstico ampliado de consumo parasitario (pruebas A/B con GPS conectado/desconectado, reposo, interpretación, batería/alternador) que no aparece en el PDF de 115 páginas. PDF p.109/impresa 34 sí incluye parte de batería interna, por lo que es una versión relacionada pero no completa/idéntica.
- El criterio ±0,60 mA y la prueba comparativa del DOCX VII no aparecen en el PDF. Esta diferencia afecta la trazabilidad y la aprobación técnica.
- Se conservan ambas fuentes; no se determina cuál es normativa ni se reemplaza una por otra sin confirmación del responsable.
- Blobs: PDF 2fb4f9e24421a53108803d5e1a4c140c560a8def; DOCX VII a1804cb21d53d25f32bb5affb9dc0c79935a5c12. Partes I–VI también identificadas en Tareas_activas_2.md.

### MAN-SRC-011-A-MASTER — conclusión de comparación de fuentes
- El PDF de 115 páginas es una compilación relacionada con las siete partes DOCX, pero la comparación revela diferencias de contenido/versiones.
- La diferencia más significativa está en Parte VII: el DOCX contiene diagnóstico ampliado de consumo parasitario y prueba comparativa con GPS conectado/desconectado, ausentes del texto PDF; el PDF conserva parte de batería interna.
- No puede determinarse cuál es la revisión aprobada solo por la comparación. Se requiere confirmación del responsable; ambas fuentes se conservan.

### MAN-SRC-011-E-PRESABERES — auditoría de presaberes y glosario M1
- Parte I §§1–3 y PDF p.2 cotejados con M1. M1 conserva introducción y fundamentos 1.1–1.4 con reorganización; no traza una por una las siete competencias fuente.
- Glosario web tiene 18 entradas frente a 14 fuente; hay términos añadidos, renumerados y ausentes (Ubicación/Pooling, pruebas manuales, pruebas de plataforma, OT y datos de instalación).
- Diferencia editorial: fuente ©2026, M1/footer ©2025; dedicatoria, agradecimientos y datos editoriales del PDF no están en el sitio.
- Definición «Triangulación» reproduce fuente pero es técnicamente imprecisa para posicionamiento GNSS; revisar como trilateración antes de publicar corrección.
- Búsqueda en DOCX I–VII: no se encontró respaldo para comandos SMS genéricos AT+APN/AT+SERVER/AT+REPORT, A-GPS, LBS, GLONASS, ICCID ni PWM que aparecen en M1; exigir fuente de fabricante/procedencia.
- No se modifica M1 durante auditoría global.

### MAN-SRC-011-E-PRESABERES — conclusión de auditoría inicial M1
- Se documentan front matter/copyright, siete competencias no trazadas una a una, glosario fuente 14 vs M1 18 y contenido web sin respaldo localizado en DOCX I–VII.
- La definición «Triangulación» requiere corrección técnica; no se corrige sin resolver jerarquía de fuentes.
- No se modifica M1. Se mantiene como pendiente de auditoría global y aprobación editorial.

### MAN-UX-WARN-ICONS-001 — auditoría previa (2026-12-02)
- Archivos: M1–M10 y assets/images/warning_icon.png / warning_icon1.png.
- Inventario por líneas: M1 474 (1); M2 245, 300 (2); M3 69, 119, 313 (3); M4 362 (1); M5 65, 158, 355 (3); M6 0; M7 36 (1); M8 0; M9 56 (1); M10 0. Total 12.
- Clasificación: M1 «Regla de fusibles» = nota; M2 orden de conexión negativa = advertencia eléctrica; M2 eliminación de conector/conexión directa = advertencia por posible daño de arnés/equipo (procedimiento no aprobado); M3 neutro/freno antes de pruebas = advertencia por movimiento accidental; M3 completar orden y registrar anomalías = notas; M4 riesgos de soldadura en automoción = advertencia por fractura/sobrecalentamiento/falla; M5 medición de resistencia/corriente en circuito energizado = advertencia; M5 mantenimiento de herramientas = nota; M5 riesgos de desconexión de batería = advertencia por pérdida de ajustes/DTC/recalibración; M7 esquema de relé = advertencia OEM/circuitos críticos; M9 alto voltaje = peligro de electrocución.
- Assets existentes: warning_icon.png blob 31a64c3601f644cda91b3b2b2358d28c7f5de32e; warning_icon1.png blob fe1e9f005f0c9e44abd81290afbd5bfae349ae30.
- Riesgo: cambiar icono no valida el procedimiento de conexión directa en M2 ni los procedimientos eléctricos existentes. No editar texto.
- Respaldos exactos de trabajo (blobs no versionados): M1 6930f0d7d15e40e23e0407bec4931270306ec667; M2 aff9be2533c5a0c5d62c740740e974f6b0f64c66; M3 1e4119f09c6d62ceaf49702e729f957d2e367665; M4 5a265bad08b99fcd3a85c0040a976faa5343e710; M5 f880c96558f45b3a05744afe1866a7957ea5cfba; M6 709dd75e01f5a711083acc9c2812618200983020; M7 f2a07294533cfc709e2d1d330e17dbede6c4c94d; M8 78824c38e93bd0ce2136b8c8575353c564f18222; M9 bef3fddd9d9c16334f266d02fc1c73a805a8ebb6; M10 e362eaf4e9f084e38571280fea91176b6361e1b3.
- No HTML modificado durante auditoría. Revisión estática; QA navegador real pendiente.

### MAN-UX-WARN-ICONS-001 — implementación y revisión
- Se clasifican 12 bloques de advertencia/nota de M1–M10 mediante consecuencia técnica.
- Cambios aplicados: M2 dos, M3 una (neutro/freno), M4 una (soldadura), M5 dos (medición y desconexión de batería), M7 una (relé), M9 una (alto voltaje) a warning_icon1.png.
- Se mantienen como warning_icon.png: M1 regla general de fusibles, M3 completar orden y registrar anomalías, M5 mantenimiento de herramientas.
- Commit funcional: 655b0180aeb09b6cb0e0f0f55cc3c20b9a95cd87. Diff revisado: solo ocho atributos src cambiados; seis módulos; ningún cambio de contenido/CSS/JS.
- Recuento estático final: 12 bloques; 8 iconos de precaución/peligro y 4 de nota importante. Assets y rutas relativos existentes.
- Code Review: PASS para el alcance visual. QA navegador real pendiente.


### MAN-SRC-011-F — revisión complementaria de modelos GPS, etiquetas y pinouts (2026-12-02)
- **Alcance auditado:** `modulos/modulo2.html` líneas 54–312; blob `a4b85de49a4edf5442ddbcbd9f71f19bb8aaefd`. Inspección visual de nueve imágenes publicadas `m1_modelos_de_gps_y_sus_funciones_1–8.png` y `_11.png`, además de etiquetas `m2_etiqueta_gv300lau.webp` y `m2_etiqueta_gv300w_redacted.webp`. Los SHA de los recursos se conservan en GitHub; no se modificaron.
- **GV300W/GV300LAU:** ambas etiquetas examinadas muestran 8–32 V; M2 registra una discrepancia con el rango textual 8–36 V. La etiqueta es evidencia del equipo fotografiado, no sustituto de la ficha OEM por modelo, revisión y mercado. Mantener ambos valores como discrepancia sin recomendar un rango general.
- **GV300W/GV310LAU:** las etiquetas distinguen entradas y salidas (IN1, OUT1, OUT2 y, en GV310LAU, funciones AD/IN/OUT adicionales). M2 asigna a OUT2 apertura, IN1 pánico y OUT1 bloqueo como funciones fijas. La etiqueta por sí sola no acredita esa programación; requiere configuración documentada del dispositivo/firmware y ficha de la variante. AGND en pin 2 no debe reinterpretarse automáticamente como retorno negativo dedicado del micrófono.
- **GV58LAU:** la etiqueta visible asigna naranja a IN1/OUT3, amarillo a OUT2 y verde a OUT1; blanco IGN, negro GND y rojo VIN. M2 presenta naranja=pánico, amarillo=apertura y verde=bloqueo sin documentar programación. Clasificación: discrepancia funcional crítica; no validar esas funciones fijas sin plantilla de configuración y manual OEM.
- **GV75W:** la etiqueta visual muestra once conductores: rojo VIN, negro GND, amarillo IN1, blanco IGN, verde OUT, azul LATCH_OUT, morado TXD, gris RXD, naranja USB_VBUS, marrón USB_DM y rosado USB_DP. M2 solo describe cuatro (rojo, negro, blanco y azul); por tanto el desglose es parcial y no debe presentarse como pinout completo. No inferir el uso de los siete restantes sin documentación oficial.
- **GV75W, IP67 y conector:** el material visual examinado no demuestra por sí solo clasificación IP67 ni la supuesta falla del conector. La recomendación existente de eliminarlo y hacer conexiones directas carece de respaldo verificable y puede comprometer sellado, integridad del arnés y garantía. No aplicar ni ampliar esa recomendación.
- **GV300 audio y señales:** los rótulos MICP/AGND y EARP/EARN distinguen micrófono, tierra de audio y salidas de audio. El texto web simplifica el pin 2 como micrófono negativo y agrupa los pines 9/10 como parlante sin explicar la nomenclatura. Requiere cotejo con manual de hardware exacto.
- **Imágenes:** las nueve imágenes web y las dos etiquetas permiten identificar modelos y parte de las leyendas; no constituyen por sí mismas documentación de instalación aprobada. La revisión de los 14 medios originales de Parte I no se declara cerrada: los medios no publicados o sin fuente OEM verificable permanecen pendientes.
- **Riesgo:** una función de salida mal asignada, una entrada confundida con salida, tensión incorrecta o modificación del conector puede causar daño al GPS, al arnés o a sistemas del vehículo. No trasladar estas asignaciones a instalaciones reales sin validación.
- **Investigación externa:** el conector GitHub disponible permite inspeccionar el repositorio, pero no proporcionó acceso verificable a fichas oficiales OEM para las variantes/revisiones concretas. No se inventan enlaces, números de documento ni confirmaciones del fabricante.
- **Resultado:** auditoría complementaria estática y visual completada para los recursos publicados; hallazgos críticos documentados. Sin cambios en M2, imágenes, CSS, JS ni pinouts. Code Review de cambios funcionales no aplica porque no hubo cambios de código.
- **Pendientes de desbloqueo:** fichas oficiales por SKU/revisión/mercado; tabla de pines completa y orientación del conector; límites eléctricos; configuración/firmware de IO; definición de audio; clasificación IP y procedimiento de reparación del conector; revisión de los 14 medios originales.
- **Plan:** `documentos/gestion/Plan_implementacion_UX092.md`.


### MAN-SRC-011-P-MEDIA — revisión visual de medios Parte V y cotejo de seguridad (2026-12-02)
- **Fuente verificable:** artifact GitHub Actions 15602995648, ZIP SHA-256 `a0a66e1644477cd272bea430ed4e591263d592e7c645402b8115e5c8051e34a4`; texto extraído Parte V SHA-256 `c57d5d12f2c518ebcd81b22a4cfdac38b5e0ce51f724d59e03cf46d2831aaabe`; 31 medios visuales inspeccionados.
- **Alcance:** Parte V §§6.5.1–6.5.5 y sus 31 imágenes; cotejo dirigido con el contenido existente de M7, incluida la «Prueba de confirmación de Ignición» en líneas 357–362 (M7 blob `622e043025055337ba38c38b72907c027f60ba12`).
- **Inventario visual:** image1–3 muestran acceso y cableado de botones Push Start; image4/18/23 contienen esquemas de relé; image5–7, 15–17 y 31 muestran diagramas/etiquetas de fusibles y cajas; image8–9 y 19–21 son fotografías de arneses/interiores; image10–12 y 29 son QR; image13 iconos de seguros; image14 testigo de motor; image22 cable mecánico de apagado; image24 icono de precaución; image25–28 y 30 muestran motocicletas, fusilera, mando/arnés y cableado de apagado.
- **Hallazgos de seguridad del texto:** Parte V contiene instrucciones de apagado remoto por señal directa Push Start, señales dobles/positivas, corte de bomba, ignición, BCM, bloqueo de arranque y circuitos de motocicleta/CDI/Kill Switch. Los procedimientos dependen de arquitectura, modelo, año, versión, mercado y configuración electrónica. Una asignación genérica o prueba invasiva puede detener el motor inesperadamente, impedir el arranque, dañar módulos o afectar la seguridad de ocupantes y terceros.
- **M7, hallazgo P0 reconfirmado:** línea 361 recomienda cortar un cable sospechoso e intentar arrancar el vehículo para identificarlo. La fuente Parte V y las imágenes no validan esa prueba como método universal. No se debe tratar como procedimiento seguro ni compensar con advertencias genéricas.
- **Diagramas de relé:** image4/18/23 representan variantes de circuitos de control; no constituyen un pinout universal ni prueban compatibilidad de terminales 85/86/30/87 para cualquier vehículo. Mantener bloqueo de instrucciones de corte/relé hasta ficha OEM y aprobación técnica.
- **Fusibles y bomba:** image5–7, 15–17 y 31 son diagramas/fotos específicos; sus referencias no se pueden extrapolar a otros vehículos. No convertir las figuras en una guía genérica de localización/corte.
- **Motocicletas:** image22 y image25–28/30 se relacionan con cable mecánico, caja de fusibles, Kill Switch y arnés. La intervención en circuitos de apagado/CDI/ECU tiene riesgo de detención durante la marcha; no publicar secuencias de identificación o corte sin validación del fabricante y aprobación técnica.
- **QR y derechos:** image10, 11, 12 y 29 coinciden con destinos decodificados previamente; la disponibilidad, contenido actual, título, correspondencia completa y derechos de publicación siguen sin verificarse. No publicar enlaces ni atribuir títulos. El resto de imágenes tampoco cuenta con licencia/procedencia de publicación documentada en esta revisión.
- **Riesgos editoriales:** el texto mezcla métodos, variantes y afirmaciones generales; incluye duplicación de numeración «6.5.2» en la subsección de ignición y referencias a modelos sin ficha OEM. No normalizar ni reescribir procedimientos durante auditoría.
- **Decisión:** auditoría visual de los 31 medios y revisión de seguridad del texto completadas para el alcance extraído. No se integra ningún medio ni se modifica M7/M2/M4. Se mantienen bloqueados procedimientos de corte, relé, bomba, BCM, Push Start, CDI, fusibles y señales positivas/negativas hasta documentación OEM específica y aprobación técnica. La validación externa de QR y licencias permanece pendiente.
- **Code Review/pruebas:** no hubo cambios funcionales; revisión estática del texto y contacto visual de 31 medios. No se ejecutaron pruebas eléctricas ni se declara validación OEM o visual del sitio desplegado.
- **Siguiente:** priorizar resolución formal del bloqueo P0 de M7 y documentación OEM; continuar auditoría de cobertura Parte V sin publicar procedimientos de intervención no validados.



### MAN-SRC-011-G-TOOLS — actualización de cotejo M5 y herramientas (2026-12-02)
- **Fuente:** Parte I DOCX blob `49f85292df0ae2eabe6e7ec538f9025ef462ce84`; texto extraído del artifact 15602995648, ZIP SHA-256 `a0a66e1644477cd272bea430ed4e591263d592e7c645402b8115e5c8051e34a4`; texto Parte I SHA-256 `c3d43a71bc9890c220b361665e502fcb41e5ddff4d2c7d476add07c59d9900b6`.
- **Archivo web:** `modulos/modulo5.html`, blob `1cf9ad6ae0aaf4e52c698738e7e3456d48fa2ca7`, líneas 31–180 y 184–300.
- **Corrección del registro previo:** el M5 actual SÍ contiene una sección «Multímetro digital» en líneas 58–68. La cobertura es básica/parcial (descripción general y precaución), no ausente. El registro anterior que indicaba que no había sección debe entenderse actualizado por el estado actual del archivo.
- **Multímetro:** M5 advierte no usar escalas de resistencia/corriente en circuitos energizados. La fuente Parte I describe sondeo/pinchado de conductores y medición de consumo directamente desde la batería, pero no define procedimiento seguro, límites del instrumento, protección del circuito ni condiciones del vehículo. Decisión: no trasladar esos pasos ni añadir mediciones invasivas; mantener el contenido web general hasta validación técnica.
- **Probador de línea:** M5 describe verificación general de voltaje y señales; el texto fuente diferencia probadores LED e incandescentes y advierte riesgos de carga sobre SRS, BCM, ECU y CAN. M5 contiene cautelas posteriores sobre cables sensibles/SRS, pero la sección de herramienta no caracteriza claramente las limitaciones del probador incandescente. Cobertura parcial; no copiar una recomendación general de usarlo en vehículos modernos.
- **Otras herramientas:** M5 muestra ratchet/juego de llaves y pinza de corte diagonal en «Otras Herramientas», sin descripción individual de uso y límites. El contenido fuente extraído no ofrece fichas completas para estos elementos.
- **Materiales y logística:** el encabezado «Otros materiales utilizados» está vacío en M5. La fuente contiene en su índice «Otros materiales utilizados» y «Preparación logística y materiales», pero no se localizó un inventario desarrollado en el texto extraído. El checklist de GPS, arnés, OT, cinta, fajillas, terminales, relé y botón SOS sigue sin cobertura completa.
- **Seguridad relacionada:** M5 líneas 219 y 272–300 contiene cautelas sobre aislamiento según OEM, SRS/airbag, líneas de comunicación, coaxial y fibra óptica. Estas advertencias no equivalen a un procedimiento de medición autorizado.
- **Resultado:** cotejo M5 actualizado. Hallazgo corregido: multímetro parcial, no ausente. Persisten brechas en limitaciones del probador, descripciones de otras herramientas y lista de materiales/preparación logística. No se modificó M5.
- **Restricciones:** no publicar procedimientos de medición de corriente, sondeo/pinchado, continuidad sobre circuitos conectados ni uso de probador incandescente en circuitos no identificados sin procedimiento aprobado. No completar inventarios con supuestos.
- **Plan:** `documentos/gestion/Plan_implementacion_UX094.md`.


### MAN-SRC-011-E-PRESABERES — búsqueda literal exhaustiva de contenido sin fuente (2026-12-02)
- **Fuentes:** siete textos extraídos DOCX I–VII y texto extraído del PDF, artifact 15602995648; ZIP SHA-256 `a0a66e1644477cd272bea430ed4e591263d592e7c645402b8115e5c8051e34a4`. SHA de textos: I `c3d43a71bc9890c220b361665e502fcb41e5ddff4d2c7d476add07c59d9900b6`; II `a69519d52a0826ca0db1ed57b53eae0f679dd93913fcf35e05bc42f8f2ce38f8`; III `215cc414945e13b2d3dd21a45d4839852ff1c25f7960d46c5d6fdcce995a9898`; IV `89587ee3d840af36b4c9c05c26147db9d697224cec1e85927dd40f88536d046e`; V `c57d5d12f2c518ebcd81b22a4cfdac38b5e0ce51f724d59e03cf46d2831aaabe`; VI `fe8a41738686738b652d411d2fb1537af253e452f154b1a9b2772e8cb9218c7c`; VII `d103081fe30272908ffe1a054e28e8f747b1839f3e77ce1cb0159804277e28d6`; PDF `17da1ea2c971bba8231047963ac091b3948f8a931bd9d62424e266e5cb94fd87`.
- **M1:** blob `6930f0d7d15e40e23e0407bec4931270306ec667`; líneas 120, 153, 162, 171, 195, 199, 212, 229, 241, 360, 468, 480 y 494.
- **Búsqueda literal en los ocho textos extraídos:** no se encontraron `AT+APN`, `AT+SERVER`, `AT+REPORT`, `A-GPS`, `LBS`, `GLONASS`, `ICCID`, `PWM`, `Micro2` ni `Add-a-Fuse`. «Triangulación» sí aparece en Parte I y PDF; «Trilateración» no aparece. Esto confirma ausencia literal en los documentos extraídos, no una validación técnica ni una prueba de inexistencia de fuentes externas.
- **Riesgo y tratamiento:** los comandos SMS genéricos no identifican marca/modelo/firmware y no deben presentarse como comandos universales. «Use siempre Add-a-Fuse» es una regla absoluta sin respaldo localizado y no aplica necesariamente a toda arquitectura de fusilera/circuito. PWM y su restricción para ignición requieren fuente y contexto; no inferir universalidad. GLONASS, A-GPS, LBS e ICCID necesitan fuente aprobada para el alcance formativo.
- **Terminología GNSS:** la definición fuente de «Triangulación» describe cálculo por diferencias de tiempo; la búsqueda no halló una corrección a «Trilateración» en los documentos. Mantener hallazgo técnico abierto y no corregir la fuente ni M1 silenciosamente.
- **Estado:** verificación literal de procedencia completada para estos términos. M1 no se modifica. La jerarquía de fuentes, aprobación editorial y revisión técnica continúan pendientes.


### MAN-UX-PARTV-QR-010 — destinos QR y embeds
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Commit base: caa2ee6499bbc6314bfa47d0d1ba429009a3c668.
- Se decodifican 4/4 QR originales de Parte V: image10 → gukqmK_ywoU; image11 → Cn7qpCiL9WU; image12 → qtF-RcteLsk; image29 → IfSSr1jprfs. Las URL completas se conservan en Tareas_activas_7.md.
- El usuario confirma que los videos son de su propiedad. Se insertan como iframes YouTube Privacy Enhanced Mode en M7 junto a sus temas de origen, con CSS 16:9 responsive. No se modifican procedimientos técnicos.
- Verificación estática: cuatro IDs insertados y anclajes encontrados. Reproducción efectiva, privacidad, disponibilidad y restricciones de embed pendientes de QA real; el contenido audiovisual no se declara revisado.


### MAN-UX-096 — registro y clasificación de nuevas tareas (2026-12-02)
- **Solicitud:** ocho tareas nuevas (numeración original 1–6 y 8–9) sobre uniformidad/tamaño de imágenes, composición de imágenes en párrafos, orden pedagógico, presaberes BUS/CAM/HighCam/LowCam, inventario de imágenes faltantes, persistencia del sidebar al volver al índice, electrónica automotriz por fabricante y módulo de herramientas/OBD-II.
- **Registro:** documentos/gestion/Tareas_activas_7.md; plan documentos/gestion/Plan_implementacion_UX096.md.
- **IDs:** MAN-UX-IMG-HEIGHT-002; MAN-UX-IMG-FLOW-003; MAN-UX-STRUCTURE-004; MAN-UX-PRESABERES-BUSCAM-001; MAN-UX-IMG-GAPS-001; MAN-UX-NAV-INDEX-001; MAN-UX-ELEC-VEHICLE-001; MAN-UX-OBD2-TOOLS-001.
- **Dependencias y riesgos:** las reglas de imagen requieren inventario DOM/CSS; la reordenación requiere mapa de anchors/TOC/sidebar; CAM debe verificarse frente a CAN y HighCam/LowCam no se asumirán universales; los datos de gestión energética/IPDM requieren manual OEM por modelo/año/mercado; Steren SCAN-03 requiere identificar variante, radio/protocolo y app; borrar DTC no repara la causa.
- **Limitación:** se registraron tareas y plan, no se realizó todavía investigación web ni auditoría de implementación de cada tarea; no se modificó HTML/CSS/JS ni contenido del manual.
- **README:** la ruta raíz README.md no pudo recuperarse desde la rama (404); no se presume su contenido ni se reemplaza por otro archivo.
- **Numeración:** se conserva el salto del punto 6 al 8; no se inventa un punto 7.
- **Siguiente:** continuar la siguiente tarea previa abierta indicada por checkpoint, manteniendo bloqueos OEM/P0; después auditar los paquetes UX096 por separado.


### MAN-SRC-011-P — verificación de persistencia de hallazgos en módulos web (2026-12-02)
- **Módulos cotejados:** M2 blob a4b85de49a4edf5442ddbcbd9f71f19bb8aaefd6 (452 líneas); M4 blob 1aa942c0a612b0ceed59c624167cb3a2368cbd8b (416 líneas); M7 blob bf7fd0a20bc2fe62a8ad62bf11101c6636723ed8 (485 líneas); M9 blob 22653569d97293906736d7496c9dea1a9f8a1650 (109 líneas).
- **M7 P0 persistente:** el procedimiento «Prueba de confirmación de Ignición» sigue indicando cortar el cable sospechoso e intentar encender el vehículo; el bloque está ahora en líneas 367–370 (la referencia histórica de línea 361 quedó desplazada). No se modifica por falta de aprobación técnica/OEM; debe retirarse o sustituirse por método no invasivo aprobado antes de publicar como procedimiento.
- **M7 relé/L200:** líneas 120–139 describen estados de relé, puenteado y configuración específica L200 2025, e incluyen instrucción de retirar aislante para identificar conductores. La advertencia técnica en línea 38 no neutraliza esos pasos. Mantener bloqueado hasta diagrama OEM por variante y aprobación del responsable.
- **M7 motocicletas:** líneas 168–180 describen pulso negativo, bobina de alta y toma de negativo de batería; no se puede generalizar a CDI/EFI ni a todos los modelos. Requiere validación OEM por modelo.
- **Afirmación de seguridad:** la lista «Corte de Motor de Arranque: El más seguro en carretera» permanece en el bloque de relés. Es una afirmación comparativa no demostrada y potencialmente engañosa; no mantener como regla universal sin evidencia técnica aprobada.
- **M7 contenido nuevo de Parte V:** las secciones Push Start (líneas 429–430) incluyen una cautela explícita contra cortar/empalmar sin diagrama; los embeds de videos se mantienen como material complementario, no como validación técnica.
- **M9:** contiene evaluación general de factibilidad y criterio de suspensión (líneas 33–49); no presenta una lista específica de marcas/modelos restringidos. La cobertura es general y no sustituye ficha OEM.
- **M2/M4:** M2 mantiene descripciones de pines de audio; M4 identifica micrófonos/relés como componentes del arnés, pero ninguno establece consentimiento/aviso, acceso, retención o eliminación de audio. La brecha de privacidad permanece independiente del pinout.
- **Resultado:** confirmación directa de que las filas de matriz K reflejan los estados principales; se añade actualización de líneas y hallazgos no resueltos. No se modifica HTML/CSS/JS ni procedimientos. No se ejecutan pruebas eléctricas ni se declara aprobación OEM.
- **Siguiente:** mantener P0 abierto; solicitar aprobación técnica y diagramas OEM para L200/relés/motocicletas y sustitución de la prueba invasiva; continuar con tareas editoriales/UX no bloqueadas.


### MAN-UX-IMG-HEIGHT-002 / MAN-UX-IMG-FLOW-003 — auditoría estática inicial (2026-12-02)
- **Archivos:** assets/css/style.css blob 0da2d27279463351894c93e0ebb66f84249e75ae; M1 6930f0d7d15e40e23e0407bec4931270306ec667; M2 a4b85de49a4edf5442ddbcbd9f71f19bb8aaefd; M3 67cc1b96601f64e9dde4b16d3e5f046977bcfdf3; M4 1aa942c0a612b0ceed59c624167cb3a2368cbd8b; M5 1cf9ad6ae0aaf4e52c698738e7e3456d48fa2ca7; M6 709dd75e01f5a711083acc9c2812618200983020; M7 bf7fd0a20bc2fe62a8ad62bf11101c6636723ed8; M8 78824c38e93bd0ce2136b8c8575353c564f18222; M9 22653569d97293906736d7496c9dea1a9f8a1650; M10 e362eaf4e9f084e38571280fea91176b6361e1b3.
- **Inventario:** 108 etiquetas img; 12 iconos warning y 96 figuras/recursos no-warning. Distribución por módulo: M1 1, M2 17, M3 33, M4 16, M5 30, M6 0, M7 10, M8 0, M9 1, M10 0.
- **CSS:** img global max-width:100%/height:auto; figuras en .img-container max-height 340px escritorio/280px móvil. No hay altura uniforme efectiva. warning-icon 24×24 px. Existen clases de float y secuencia, pero no se usan en los módulos auditados.
- **DOM:** no se detectaron img dentro de elementos p; las figuras usan .img-container, pero su posición intercalada en .text-block aún requiere evaluación contextual. M6/M8/M10 no tienen figuras descriptivas.
- **Estado:** auditoría estática inicial; no se modifican HTML/CSS/assets. Orientación, proporción y QA visual pendientes.


### MAN-UX-IMG-GAPS-001 — inventario preliminar de imágenes faltantes (2026-12-02)
- **Archivos auditados:** M1, M6, M8, M9 y M10; revisión estática de contenido completo de M6/M8/M10 y recuento global de imágenes M1–M10.
- **Resultado:** M6, M8 y M10 no contienen etiquetas img. M1 y M9 solo contienen iconos de advertencia; no disponen de figuras contextuales. Se identifican oportunidades de apoyo visual para presaberes GNSS/CAN, desmontaje y limpieza, diagnóstico no invasivo, factibilidad de vehículos especiales y arquitecturas por fabricante.
- **Inventario:** documentos/gestion/IMAGENES_FALTANTES_MODULOS.md. Incluye recurso propuesto, propósito, prioridad y condición de fuente/licencia.
- **Riesgos:** los diagramas de gestión energética e IPDM E/R dependen de modelo/año/mercado; no representar pines ni conexiones. Las figuras de diagnóstico no deben sugerir intervenciones no autorizadas.
- **Estado:** lista preliminar; no se crean ni integran imágenes. Investigación OEM y cotejo visual pendientes.


### MAN-UX-NAV-INDEX-001 — sidebar del índice principal (2026-12-02)
- **Archivos auditados:** index.html blob eedfca97895088f3e4faf336c5336bcd350f5caf; assets/css/style.css blob 0da2d27279463351894c93e0ebb66f84249e75ae; assets/js/navigation.js blob 70c01ebb3c4fe39e18f6f2eb83f516c7ea73b806; assets/js/main.js blob 86320c08cb439c053dff8c8008c7a2b435e1d559.
- **Causa:** .portal-sidebar tenía display:none como estado base y display:block solo con .is-open. El enlace «Volver al Índice Principal» carga index.html; el estado .is-open no sobrevive a la navegación y el panel reaparece cerrado. El sidebar de los módulos tiene reglas separadas y no presenta esta misma condición.
- **Solución aplicada:** regla CSS exclusiva para escritorio (min-width:851px): índice en dos columnas, sidebar visible/sticky y toggle oculto; la regla móvil del panel desplegable se conserva.
- **Alcance:** solo assets/css/style.css; no se cambió navigation.js ni index.html. Respaldo exacto previo blob 0da2d27279463351894c93e0ebb66f84249e75ae.
- **Pendiente:** verificar desktop, tablet y móvil en navegador; comprobar overflow del TOC, orden del grid y que el drawer móvil conserve su funcionamiento. No se declara QA visual completado.


### MAN-UX-NAV-INDEX-001 — revisión estática posterior
- Commit funcional: 3701611cfe381638eb5b58170d3ce4d8d533b7e7.
- Comparación inversa: el contenido anterior de style.css se conserva íntegro como prefijo (14,061 caracteres); diff limitado a ocho líneas CSS añadidas.
- Code Review estático: balance de llaves, breakpoint, grid, visibilidad/sticky del sidebar, toggle escritorio, conservación de reglas móviles, presencia de markup y enlace de retorno PASS. Cero blocking, non-blocking y nitpicks.
- **Limitación:** sin navegador real ni despliegue no se puede declarar QA visual/responsive.


### MAN-UX-STRUCTURE-004 — auditoría inicial de orden pedagógico (2026-12-02)
- **Módulos actuales:** M1 Introducción; M2 Sistemas GPS; M3 Preparación; M4 Arnés y conexiones; M5 Seguridad y herramientas; M6 Desmontaje; M7 Señales y relés; M8 Configuración y diagnóstico; M9 Casos especiales; M10 Fabricantes.
- **Glosario:** M1 contiene el acordeón «Términos y Conceptos Claves» con 18 entradas, situado antes de «Fundamentos de Electrónica Vehicular». Por tanto, no está al final del manual como solicita el usuario.
- **Navegación:** assets/js/navigation.js construye el índice de diez módulos mediante una lista fija de 1 a 10 y genera enlaces desde los acordeones. Trasladar a M10 conserva esa arquitectura, pero exige verificar ID/anchors y orden de navegación. Crear módulo adicional requiere cambiar el cargador y conteo fijo.
- **Resultado:** hallazgo de glosario confirmado; secuencia de módulos inventariada. No se altera HTML/JS ni se cambia la numeración. Propuesta de orden y análisis de prerrequisitos pendientes.


### Corrección MAN-UX-IMG-FLOW-003 — descubrimiento de distribución dinámica (2026-12-02)
- El script assets/js/image-layout.js aplica clases dinámicamente: cada imagen individual flota alternando izquierda/derecha, sin comprobar proporción; grupos consecutivos se convierten en .image-sequence.
- Esto corrige la conclusión estática previa: las clases float/secuencia sí se usan en runtime, aunque no aparecen en HTML fuente.
- **Hallazgo principal:** el script no diferencia imágenes horizontales, cuadradas o verticales y no analiza la continuidad semántica del párrafo; por ello puede flotar una figura horizontal junto al texto. El cambio solicitado debe basarse en orientación y contexto, no en alternancia.
- No se modifica JS/CSS/HTML. Pendiente revisar orientación y layout real de cada imagen, respaldar archivos y validar desktop/móvil.


### MAN-UX-IMG-FLOW-003 — auditoría específica previa a implementación (2026-12-02)
- **Archivos:** assets/js/image-layout.js (23 líneas; blob 792c1bef4e2147064ce4437831836cc64d0d8adf) y assets/css/style.css (blob a077900c17f23e0d65807337bbf0a531b206be46; hoja compartida, reglas de layout en bloque MAN-UX-005 y media queries responsive).
- **Lógica actual:** el script recorre hijos directos de `.panel` y `.text-block`; agrupa `.img-container` consecutivos y los convierte en `.image-sequence`; si hay una sola figura, añade `.figure-float` y alterna `.figure-float-left` / `.figure-float-right` usando `data-figure-side`. No consulta `naturalWidth`, `naturalHeight`, `data-*` ni la proporción de la imagen.
- **Estructura HTML:** las figuras se encuentran normalmente como hijos directos de `.panel` o intercaladas con bloques `.text-block`; algunos apartados usan contenedores de grupo específicos (`.img-grid-ignition`) o clases semánticas propias. No se detectaron `<img>` dentro de `<p>` en el muestreo anterior. Existen casos de imágenes horizontales insertadas entre bloques de texto y grupos de figuras consecutivas.
- **CSS vigente:** `.img-container.figure-float` y `.figure-float-right` aplican float; `.image-sequence` organiza figuras en flex; en tablet/móvil se anulan los floats. La regla general `.img-container img` mantiene `height:auto` y `max-height` variable. Hay excepciones semánticas que usan `max-height:none` y grids propios; no deben ser sobrescritas.
- **Riesgo:** clasificar en `DOMContentLoaded` sin esperar a que las imágenes carguen no permite conocer dimensiones intrínsecas fiables. Un algoritmo basado solo en alternancia puede flotar diagramas panorámicos; una secuencia debe seguir siendo bloque, y una imagen sin dimensiones debe degradar a bloque, nunca asumir orientación.
- **Diseño de cambio mínimo:** procesar cada grupo una sola vez; esperar a `load` cuando `naturalWidth/naturalHeight` no estén disponibles; grupo múltiple = bloque `.image-sequence`; figura individual con ratio >=1.25 = bloque horizontal con `clear:both`; ratio <1.25 = float alternado cuadrado/vertical. Respetar imágenes cargadas/errores, no mover nodos, no alterar orden DOM, no procesar grids de imágenes anidados ni iconos `.warning-icon`. El CSS del bloque horizontal será específico y móvil mantendrá floats desactivados.
- **Dependencias:** el JS se carga desde los diez módulos; CSS compartido también gobierna portada, tablas, embeds, warning boxes, secuencias y excepciones de infografías. Alcance de código previsto: solo `assets/js/image-layout.js` y un selector CSS específico.
- **Respaldo previo:** copias íntegras de ambos archivos en `documentos/gestion/respaldo/2026-12-02_MAN-UX-IMG-FLOW-003/` (creadas antes de modificar código). Blobs originales arriba indicados.
- **Criterios de aceptación:** sin float para horizontales; cuadradas/verticales con alternancia lateral solo en escritorio; secuencias sin float; imagen sin dimensiones queda en bloque; no se reordenan nodos; en móvil no hay floats; iconos warning, grids especiales y excepciones existentes permanecen intactos.
- **Estado:** auditoría completada; respaldos creados; implementación pendiente.


### MAN-UX-IMG-FLOW-003 — implementación inicial y revisión estática (2026-12-02)
- **Código:** assets/js/image-layout.js blob 04021c128187bb7d2a619d5e628af8f6432af02c; assets/css/style.css blob d9949a5e5872f3ba00458223ddd9e3a00021cc9a.
- El algoritmo espera `load`/`error` y clasifica por proporción intrínseca: ratio <1.25 = cuadrada/vertical con float alternado; ratio >=1.25 = bloque horizontal; sin dimensiones = bloque seguro; grupos consecutivos permanecen en `.image-sequence`.
- CSS añadido: regla aislada para bloques horizontales/desconocidos. Respaldo exacto comparado; hoja CSS original íntegra como prefijo y 238 caracteres añadidos. No se tocaron reglas existentes.
- **Pruebas:** sintaxis JS `node --check` PASS; simulación DOM de seis condiciones PASS; balance CSS PASS; respaldo y diff PASS; los diez módulos incluyen el script.
- **Code Review:** no se identifican defectos bloqueantes en la lógica implementada. Sin navegador real no se declara QA visual.
- **Pendiente:** revisión manual del contexto/párrafo en cada caso, floats con listas/advertencias, desktop/tablet/móvil. La clasificación por proporción no sustituye el juicio editorial para cada imagen.


### MAN-UX-IMG-HEIGHT-002 — auditoría específica de dimensiones y excepciones (2026-12-02)
- **Cobertura HTML:** M1–M10 suman 108 etiquetas img: 96 figuras/recursos y 12 iconos `warning-icon`. Las 96 figuras no-warning están dentro de `.img-container` o grids que contienen `.img-container`; no se identifican clases independientes para iconos de notas importantes. Las 12 advertencias/notas usan `.warning-box` y `.warning-icon`.
- **Regla actual:** `.img-container img` usa `width:auto;height:auto;max-width:100%;max-height:340px`; en móvil baja el límite a 280px. Esto no uniforma altura efectiva. Secuencias tienen límites 320/280px; grids de encendido 360px; cuatro infografías y el formato de orden de trabajo anulan `max-height` y usan `height:auto`/`width:100%`.
- **Iconos:** `.warning-icon` usa 24×24px y `flex:0 0 24px`; aparecen 12 veces en M1–M5, M7 y M9. Los avisos «IMPORTANTE» y «NOTA DE SEGURIDAD CRÍTICA» comparten `warning-box`/`warning-icon`; no existe una clase separada para icono de nota.
- **Decisión de diseño:** fijar una altura editorial común de 260px para figuras dentro de `.img-container`, con `width:auto`, `max-width:100%` y `object-fit:contain`, sin recorte ni deformación; aplicar el mismo alto a secuencias, grids y clases especiales, conservando sus límites de ancho cuando existan. La restricción de ancho puede reducir la altura renderizada de recursos panorámicos para evitar overflow; esto debe documentarse como limitación proporcional.
- **Excepciones:** los iconos `warning-icon` quedan fuera de la regla general y se aumentan de 24 a 30px (incluido flex-basis); los bloques de aviso/nota mantienen su layout. No se alteran imágenes de portada fuera de `.img-container` ni embeds.
- **Riesgo/QA:** una altura uniforme puede reducir legibilidad de diagramas muy panorámicos; revisar especialmente infografías M3, secuencias de empalmes y grids. Se mantiene proporción y no se recorta contenido; QA visual desktop/móvil pendiente.
- **Respaldo previo:** copia íntegra de `assets/css/style.css` creada en `documentos/gestion/respaldo/2026-12-02_MAN-UX-IMG-HEIGHT-002/` antes de editar; blob original `d9949a5e5872f3ba00458223ddd9e3a00021cc9a`.


### MAN-UX-IMG-HEIGHT-002 — implementación CSS y Code Review estático (2026-12-02)
- **Archivo:** assets/css/style.css blob e536a078c4cb0cfbeee62ff4c37c80761e8d0f8f.
- `.img-container img`: altura común 260px, ancho automático, máximo 100%, sin max-height limitante y `object-fit:contain`. Armonizados estilos específicos de infografías M3, grid de encendido, secuencias y formato de orden de trabajo.
- `.warning-icon`: 30×30px y flex-basis 30px (antes 24×24px); avisos y notas importantes mantienen caja/estructura existente.
- **Respaldo y comparación:** copia exacta previa con blob d9949a5e5872f3ba00458223ddd9e3a00021cc9a. Reconstrucción inversa de los cambios CSS coincide byte por byte con el respaldo. Diff restringido a las declaraciones esperadas.
- **Pruebas:** balance CSS PASS; selectores base/especiales/grid/secuencia/formulario verificados; límites móviles redundantes retirados. Code Review estático: sin blocking detectados.
- **Limitación:** sin navegador real no se valida legibilidad de panorámicas ni altura efectiva en todos los viewports; QA visual pendiente.


### MAN-UX-STRUCTURE-004 — auditoría de dependencias para mover el glosario (2026-12-02)
- **M1:** tres acordeones: «1. Control documental y presaberes», «3. Glosario de Términos y Conceptos Claves» y «5. Fundamentos de Electrónica Vehicular». El glosario tiene 18 términos dentro del panel `m1_terminos_y_conceptos_claves`.
- **M10:** tres acordeones: 10.1 Grupo VAG, 10.2 Toyota/Lexus y 10.3 BMW/Mini; el módulo termina tras esos apartados y el pie. No contiene glosario.
- **Referencias:** búsqueda directa en M1–M10 encuentra el id `m1_terminos_y_conceptos_claves` solo en M1. `navigation.js` genera TOC leyendo los diez HTML, enumera los acordeones por posición y conserva diez módulos fijos; añadir 10.4 no requiere cambiar el cargador ni el índice global.
- **Dependencias:** `main.js` asocia cada botón con el panel hermano siguiente; el bloque botón+panel debe trasladarse íntegro. El TOC se genera dinámicamente y actualizará el enlace al módulo 10. No se identifican enlaces internos desde otros módulos al id del glosario.
- **Hallazgo de numeración:** al retirar el acordeón 3, M1 quedaría con 1 y 5; renumerar el apartado de fundamentos como 2 restablece continuidad sin crear contenido. M10 recibirá «10.4. Glosario de Términos y Conceptos Claves».
- **Orden macro:** la progresión M1–M10 existente va de introducción/presaberes y sistemas GPS a preparación, arnés, seguridad/herramientas, desmontaje, señales/relés, diagnóstico, casos especiales y fabricantes. No se reordenan módulos sin una matriz de prerrequisitos adicional; este cambio atiende la ubicación explícita del glosario.
- **Respaldo:** copias íntegras de M1 y M10 en `documentos/gestion/respaldo/2026-12-02_MAN-UX-STRUCTURE-004/` antes de editar. Blobs originales M1 `6930f0d7d15e40e23e0407bec4931270306ec667`, M10 `e362eaf4e9f084e38571280fea91176b6361e1b3`.


### MAN-UX-STRUCTURE-004 — glosario reubicado al final (2026-12-02)
- **Archivos:** modulos/modulo1.html blob 1b77c0285a77eb50ac15bb1996e30ed774624645; modulos/modulo10.html blob 1045550a7f5388f7372789d87c22e750d1182ef5.
- El bloque completo de glosario (18 entradas) se movió de M1 a final de M10, como acordeón 10.4; panel id `m10-glosario-terminos`.
- M1 conserva introducción/presaberes y fundamentos; títulos renumerados 1 y 2. M10 conserva orden de fabricantes y añade glosario al final.
- **Pruebas:** M1 sin glosario; M10 último acordeón 10.4; 18 entradas; id antiguo ausente en M1–M10; botón inmediatamente asociado a panel; navigation.js sigue generando 10 módulos; main.js sin cambios. PASS.
- **Code Review:** diff limitado a mover el bloque y renumerar títulos; sin cambios en las 18 definiciones ni en JS. Sin hallazgos bloqueantes en revisión estática.
- **Limitación:** no se prueba el TOC en navegador real; búsquedas de repositorio solo confirman ausencia de referencias en M1–M10, no en enlaces externos guardados.
- **Estructura macro:** secuencia M1–M10 permanece; el mapa completo de prerrequisitos/orden pedagógico queda pendiente.


### MAN-UX-PRESABERES-BUSCAM-001 — auditoría interna de cobertura (2026-12-02)
- M2, sección 17, contiene una explicación mínima de redes CAN/LIN: red multiplexada, par trenzado H/L y una descripción breve de BCM. La frase «fuente ideal de señales de seguros» es demasiado general y no debe tratarse como recomendación universal.
- M5 describe pares trenzados, coaxial y fibra óptica; no desarrolla la función de CAN-H/CAN-L.
- M7 menciona líneas CAN como conductores de comunicación que no deben intervenirse, sin explicar arquitectura ni relación con sistemas de seguridad/GPS.
- Búsqueda directa M1–M10: no aparecen «HighCam», «LowCam», «BUS CAM», «CAN-H» ni «CAN-L» como cadenas literales (las apariciones de «CAN» están en M2/M3/M4/M5/M6/M7/M8/M10).
- **Investigación externa:** no se dispone de herramienta de búsqueda web externa en esta sesión. GitHub code search devolvió resultados incompletos y no sirve para validar ausencia ni identificar la nomenclatura. No se citan fuentes oficiales no consultadas.
- **Bloqueo:** aclarar si «CAM» debe ser «CAN» y qué dispositivo/fabricante utiliza HighCam/LowCam; obtener documentación oficial antes de redactar. No añadir diagramas de pines ni recomendaciones de conexión.


### MAN-UX-ELEC-VEHICLE-001 — auditoría interna M10
- M10 tiene tres fichas breves (VAG, Toyota/Lexus, BMW/Mini) y advertencias generales; no desarrolla IBS/sensor en borne negativo, gestión energética Mercedes-Benz ni IPDM E/R Nissan. No hay contenido técnico específico de Mitsubishi L200 o ZNA Rich 6/7.
- «Gestión de energía» aparece una vez en M10; «IBS» aparece una vez en M5 sin desarrollo. «IPDM», «sensor de batería» y «terminal negativo» no aparecen en módulos.
- Investigación OEM no disponible en esta sesión; sin afirmaciones por marca/modelo ni nuevas instrucciones.

### MAN-UX-OBD2-TOOLS-001 — auditoría interna M5
- M5 incluye apartado multímetro digital y una mención genérica a scanner/códigos; no hay desarrollo de OBD-II, DTC, freeze frame/readiness ni procedimientos de conexión de adaptadores.
- No aparecen SCAN-03, Torque ni EOBD Facile en M1–M10. «OBD-II/OBD2» tampoco aparece como término.
- No se valida compatibilidad ni emparejamiento sin manual oficial del adaptador y documentación oficial de apps; investigación web externa no disponible en esta sesión.


### 2026-12-02 — registro de requisitos adicionales de imágenes y control documental
- MAN-UX-IMG-LOCK-001: dos iconos inline diferenciados para cierre/apertura; los PNG indicados no existen aún en el árbol del HEAD, por lo que no se inventan recursos.
- MAN-UX-INDICATORS-001: reutilizar testigo de motor y EPC solo con equivalencia semántica demostrada; el testigo de motor existente está en M7 y no se localizó un asset EPC dedicado en la búsqueda de nombres.
- MAN-UX-WARN-CLASS-002: revisión global de notas por consecuencia técnica; warning_icon.png = nota importante, warning_icon1.png = precaución/advertencia/peligro. La clasificación previa de 12 bloques no se presume exhaustiva.
- MAN-UX-DOC-CONTROL-001: trasladar control documental al final y conservar exactamente cuatro registros (1.0 PDF, 1.5 web, 1.6 rediseño web, 1.7 expansión web) con el alcance descrito por el usuario.
- Evidencia inicial: árbol Git recursivo del HEAD c5612a7; README.txt y M1–M10 según auditorías existentes. No se modificó contenido funcional.
- Limitación de investigación: en esta sesión no hay canal de búsqueda web externa disponible; no se inventan fuentes técnicas, compatibilidades ni especificaciones OEM. Las tareas de iconos requieren recuperar los PNG originales.


### MAN-UX-DOC-CONTROL-001 — auditoría previa de ubicación y navegación
- M1 líneas 38–91: el acordeón «1. Control documental y presaberes» contiene la tabla de versiones (1.0.0, 2.0.0, 3.0.0) y después el contenido de presaberes. La tabla actual incluye fecha/autor, campos que el nuevo registro no debe inventar.
- M10 líneas 65–210: el glosario ya ocupa 10.4 y es el último acordeón; hay espacio estructural para añadir 10.5 inmediatamente después, antes del cierre de la sección.
- navigation.js genera TOC a partir de los acordeones de los diez módulos; main.js enlaza cada botón con el panel siguiente. No se requiere editar JS ni ampliar el contador de módulos.
- Respaldo exacto M1: blob 1b77c0285a77eb50ac15bb1996e30ed774624645. Respaldo exacto M10: blob 1045550a7f5388f7372789d87c22e750d1182ef5. Ambos SHA coinciden con los blobs originales.
- Diseño: conservar ID del panel de presaberes; retirar solo la tabla y renombrar el botón a «1. Presaberes»; agregar acordeón 10.5 al final con dos columnas y exactamente cuatro versiones 1.0, 1.5, 1.6 y 1.7. Sin fechas/autores ni registros adicionales.
- Auditoría estática completada; no se modifica código en este commit.


### MAN-UX-DOC-CONTROL-001 — resultado de implementación estática
- M1: retirada solo la tabla antigua y renombrado el acordeón a «1. Presaberes»; ID `intro_manual_borrador_i` y contenido de presaberes conservados.
- M10: añadido el acordeón 10.5 después del glosario 10.4 y antes del cierre de sección.
- Tabla final: exactamente cuatro filas (1.0, 1.5, 1.6, 1.7) y dos columnas; sin fechas, autores ni versiones adicionales.
- navigation.js y main.js sin cambios; TOC y acordeones usan detección dinámica.
- Pruebas estáticas y revisión del diff PASS. QA visual responsive/navegación real pendiente.


### MAN-UX-IMG-FLOW-003 — auditoría de contexto de flotación
- image-layout.js selecciona `.panel, .text-block` y procesa hijos directos de ambos. Las figuras que son hijas directas del panel reciben float y pueden compartir espacio con el siguiente bloque de texto hermano, aunque el texto pertenezca a otro apartado.
- En `.text-block`, la clasificación actual por proporción no considera la etiqueta del siguiente hermano; una figura seguida de un heading puede quedar flotando junto al título de una sección distinta.
- Se define como corrección segura: automatizar solo figuras internas de `.text-block`; aplicar float únicamente cuando el contenedor está entre párrafos hermanos del mismo bloque; imágenes directas del panel, figuras junto a headings y grupos consecutivos se mantienen como bloques/secuencias.
- Se conservan 260px de altura uniforme, ancho automático, proporción y warning-icon 30×30px. No se cambian imágenes ni orden DOM.
- Respaldo exacto JS: 04021c128187bb7d2a619d5e628af8f6432af02c; CSS: e536a078c4cb0cfbeee62ff4c37c80761e8d0f8f. Sin cambios de código en esta fase.


### MAN-UX-IMG-FLOW-003 — resultado de corrección contextual
- image-layout.js ahora procesa únicamente `.text-block`; las figuras directas de `.panel` no reciben float automático.
- Float reservado a imágenes cuadradas/verticales entre dos párrafos hermanos; heading/otros contextos se muestran como bloque mediante `.figure-block-context`.
- Se conservan grupos consecutivos como secuencias, horizontales como bloque y dimensiones desconocidas como bloque seguro.
- CSS agrega una sola clase al selector de bloque. Altura 260px, ancho auto, object-fit contain, warning-icon 30px y breakpoints preservados.
- Diff limitado a image-layout.js y style.css; sin cambios HTML, recursos, contenido ni orden DOM. Pruebas estáticas de invariantes PASS; QA navegador pendiente.


### MAN-UX-IMG-FLOW-003 — verificación local de JavaScript
- `node --check` sobre image-layout.js: PASS.
- Harness DOM simulado: PASS en seis escenarios (float vertical entre párrafos, bloque junto a heading, bloque horizontal, bloque sin dimensiones, grupo consecutivo y figura directa de panel no procesada).
- QA visual real desktop/tablet/móvil continúa pendiente.


### MAN-UX-IMG-LOCK-001 — auditoría de menciones a botones del control remoto
- M7 §16, paso 5: «presionar dos (2) veces el botón de cierre de seguros»; requiere el icono pequeño de candado cerrado junto al texto.
- M7, Nota técnica adicional en identificación de apertura: «presionar dos veces el botón de apertura de seguros»; requiere el icono de candado abierto junto a la instrucción.
- Las menciones de M2 sobre señales/pines, M3 sobre registro/inspección y M4 sobre checklist no instruyen pulsar botones del control remoto; no se insertan iconos allí.
- El WebP combinado actual aparece como imagen de bloque después del procedimiento de cierre. El árbol actual no contiene los PNG individuales `m7_sleep_mode_locks.png` y `m7_sleep_mode_unlocks.png`; la integración se bloquea hasta disponer de los originales.
- Diseño de integración: clase inline compacta, altura visual pequeña, ancho auto, alineación central con la línea de texto y margen mínimo; no alterar párrafo ni línea base.

### MAN-UX-INDICATORS-001 — auditoría contextual de testigos
- M3 ya incluye `m3_giro_llave_y_testigos.webp` en referencias de encendido y `m1_inspeccion_de_vehiculo_11.png` en el apartado de inspección de testigos (Check Engine, estabilidad, presión, ABS, airbag, batería y aceite).
- M7 ya incluye `m7_testigo_motor.webp` junto a una nota referencial de testigo de avería del motor y variación por vehículo.
- No se encontró EPC literal en M1–M10 ni archivo EPC dedicado en el árbol. No equiparar EPC con Check Engine ni generar un recurso sin fuente/licencia.
- Decisión: mantener los recursos existentes; sin cambios de HTML/assets.


### MAN-UX-WARN-CLASS-002 — auditoría global de notas y riesgo
- Inventario actual: 12 cuadros de aviso. M1 (warning_icon: regla de fusibles); M2 (warning_icon1: orden de conexión y riesgo de conexión directa); M3 (warning_icon1: seguridad crítica; warning_icon: formulario y registro de anomalías); M4 (warning_icon1: soldadura); M5 (warning_icon1: medición y desconexión de batería; warning_icon: mantenimiento de herramientas); M7 (warning_icon1: relé no universal); M9 (warning_icon1: alto voltaje).
- Los cuatro cuadros con `warning_icon.png` son notas importantes/observaciones; los ocho con `warning_icon1.png` describen riesgo eléctrico, daño, seguridad o procedimiento no universal.
- Hallazgos: M2 tiene una discrepancia de alimentación 8–36 V frente a etiquetas 8–32 V dentro de un párrafo sin icono; requiere warning_icon1. M5 tiene cautela sobre desconexión de batería y nota de cables SRS/airbag fuera de warning-box; ambas deben destacarse como advertencia. En M3, dos cuadros con etiqueta «PRECAUCIÓN» llevan warning_icon.png y se refieren a integridad del formulario/registro; renombrar «IMPORTANTE» para que etiqueta e icono coincidan.
- No cambiar el texto técnico de las advertencias, no aprobar Add-a-Fuse como regla universal ni modificar procedimientos OEM.
- Respaldos exactos: M2 a4b85de49a4edf5442ddbcbd9f71f19bb8aaefd6; M3 67cc1b96601f64e9dde4b16d3e5f046977bcfdf3; M5 1cf9ad6ae0aaf4e52c698738e7e3456d48fa2ca7.


### MAN-UX-WARN-CLASS-002 — resultado
- M2: discrepancia 8–36 V vs 8–32 V destacada con warning_icon1.
- M3: dos notas de formulario/registro etiquetadas IMPORTANTE con warning_icon.
- M5: cautela de batería y nota SRS/airbag destacadas con warning_icon1.
- Comparación inversa byte por byte M2/M3/M5 PASS; QA visual responsive pendiente.


### MAN-UX-WARN-CLASS-002 — verificación de inventario final
- Conteo M1–M10: 15 cuadros; 11 con warning_icon1 (advertencia/peligro) y 4 con warning_icon (nota importante). Distribución por módulo: M1 1; M2 3; M3 3; M4 1; M5 5; M7 1; M9 1.
- M3 ya no tiene etiquetas PRECAUCIÓN en sus dos cuadros de nota importante; ambos dicen IMPORTANTE.
- Sin errores de referencias en el inventario estático. QA navegador pendiente.


### Consolidación de continuidad 2026-12-02
- La altura uniforme y la lógica de flujo de imágenes cuentan con implementación y pruebas estáticas/simuladas; falta QA visual responsive real.
- Los iconos de seguros quedan pendientes por falta de los dos PNG originales en la rama.
- Los indicadores de motor existentes ya están ubicados en M3/M7; EPC no está mencionado ni tiene recurso propio.
- Clasificación de notas/advertencias actualizada y contada: 15 cuadros, 11 de riesgo y 4 notas importantes.
- Control documental trasladado al final del manual con cuatro versiones exactas; TOC dinámico sin cambios JS.
- No hay evidencia de ejecución de workflow Pages/Actions asociada a los últimos commits (consulta de runs push sin resultados).

## Auditoría inicial — MAN-UX-NUMBERING-001 / MAN-UX-SIDEBAR-INTRO-001 / MAN-SRC-CONTENT-008 (2026-12-02)

### Numeración de módulos y secciones
- Rama auditada: redesign/manual-ux-2026-11-30; HEAD de inicio 30cd5639ec02e9e94cfcdb0d519dfa076e7cb5e4; main verificada separadamente en ea538e965c6e4d250b698b8281b37019390afdb2 y sin modificaciones.
- M1 acordeones: 1. Presaberes y 2. Fundamentos de Electrónica Vehicular; subsecciones 1.1–1.4 en el primer bloque.
- M2: acordeones numerados 2, 4, 14 y 17.
- M3: acordeón 7; headings internos 1–9 y subheadings romanos/1.
- M4: acordeones 10, 12, 13 y 20; subheadings 1–5 en checklist final.
- M5: acordeones 6, 8, 9 y 9.1.
- M6: acordeones 6.1–6.5 (ya coherentes).
- M7: acordeones 11, 16, 7.1, 7.2 y 7.3; headings internos 1–3.
- M8: acordeón 19.
- M9: acordeones 18 y 21.
- M10: acordeones 10.1–10.5 (ya coherentes).
- Dependencia: navigation.js construye el nombre del grupo TOC con prefijo numérico a partir del H1; al numerar H1 se debe evitar duplicación.

### Introducción del panel lateral
- index.html línea 15 contiene el párrafo de introducción del panel.
- assets/css/style.css línea 77 estiliza .portal-sidebar .sidebar-intro p pero no establece alineación; se limita a tamaño, color y margen.
- El texto general de .text-block ya está justificado; el párrafo del sidebar no hereda esa clase.

### Cotejo de contenido Word
- Se recuperó el artifact fuentes-extraidas ID 15596249451 del workflow 46871152142. Se extrajeron y revisaron los siete textos de Parte I–VII; no se editaron los DOCX.
- Parte VII §§VIII–IX no tienen equivalentes identificables en M6–M10: desinstalación y reactivación.
- Parte VII §X solo está representada parcialmente por el triage seguro actual de M8. Los procedimientos de cableado/relé, restauración eléctrica, mediciones y batería no se copiarán sin validación OEM/empresa.
- M4 ya incluye el checklist postinstalación derivado de §8.8; no duplicarlo. M6 ya desarrolla higiene/limpieza; no duplicarla.
- El capítulo VII §7 y §8 contiene material parcialmente incorporado en M3/M4/M5/M6/M7; se conserva la trazabilidad previa y no se replica de forma indiscriminada.
- No existe archivo separado de pruebas Beta en el árbol de gestión; la validación local se registrará como estática/simulada y el QA navegador quedará explícitamente pendiente.

### Respaldos exactos previos a implementación
- index.html: eedfca97895088f3e4faf336c5336bcd350f5caf
- assets/css/style.css: 6ec4f06884bc53f35a9eeacb5bfdd98ba2e1d32f
- assets/js/navigation.js: 70c01ebb3c4fe39e18f6f2eb83f516c7ea73b806
- M1–M10: 434da312fcd69662b1cea3ce826f70f3ed2fcba8, e2c64433ed1df15ea8905033aead35d005ec2292, a6721bfc0955212a2dcc1ab3aacffdcf11fb3038, 1aa942c0a612b0ceed59c624167cb3a2368cbd8b, 0cb9a1adec34729aa1ea74ec27db1b2aacd2b255, 709dd75e01f5a711083acc9c2812618200983020, bf7fd0a20bc2fe62a8ad62bf11101c6636723ed8, 78824c38e93bd0ce2136b8c8575353c564f18222, 22653569d97293906736d7496c9dea1a9f8a1650, 21efc87bfa58b4410372e66e748f1953157ac20d.
- Los hashes corresponden a archivos leídos en el HEAD de inicio; se conservan como blobs Git y no se versionan copias temporales.

### Hallazgos y plan
- La numeración de acordeones usa un esquema global anterior, no el número de módulo; la navegación automática necesita ajuste para evitar «2. 2. Sistemas GPS».
- La justificación del párrafo lateral requiere una sola declaración CSS local.
- Se incorporarán primero secciones no presentes de desinstalación/reactivación y contenido de diagnóstico no invasivo. El material técnico sensible de Parte VII permanece bloqueado por las dependencias OEM ya registradas.

## Code Review y cierre estático — MAN-UX-NUMBERING-001 / MAN-UX-SIDEBAR-INTRO-001 / MAN-SRC-CONTENT-008
- **Blocking issues:** ninguno identificado en el alcance implementado.
- **Non-blocking:** QA visual responsive/navegación real pendiente; cotejo editorial global de las siete partes Word continúa abierto.
- **Nitpicks:** títulos conservan el estilo y puntuación editorial existente; se normalizó solo el prefijo numérico.
- **Revisión estructural:** diez H1 con prefijo 1–10; secciones por módulo con secuencia decimal; grupos de acordeón/panel equilibrados; IDs únicos en los diez módulos; TOC conserva su contador de diez módulos.
- **Revisión de contenido:** M6 6.6/6.7 y M8 8.2/8.3 trazados a Parte VII §§VIII–X. No se copiaron procedimientos eléctricos detallados pendientes de aprobación.
- **Comparación:** cambios de numeración limitados a encabezados; CSS limitado al párrafo del sidebar; JS limitado a prevención de prefijo duplicado; M6/M8 solo reciben contenido nuevo y sus títulos. No se alteraron los DOCX ni assets.

## MAN-SRC-CONTENT-008-A — Parte I, sección 2.1
- **Brecha:** M1 contenía fundamentos eléctricos y conocimientos generales, pero no el bloque explícito de siete competencias del técnico descrito en Parte I §2.1.
- **Cambio:** se incorpora M1 1.3 con resumen de las siete competencias, manteniendo enlaces conceptuales a M3/M5/M7/M8 y evitando reproducir sus procedimientos.
- **Criterio editorial:** síntesis fiel, sin añadir valores, pinouts ni comandos; se aclara que el bloque no sustituye procedimientos específicos.
- **Pruebas estáticas:** acordeón/panel añadido con ID único; contenido cotejado contra los siete puntos de Parte I §2.1.

## Auditoría de cobertura preliminar — Partes I–VII (2026-12-02)
- **Parte I:** §2.1 «Conocimientos y Habilidades Básicas» no tenía bloque equivalente completo; se incorporó M1 §1.3 con las siete competencias resumidas. El glosario se conserva al final de M10.
- **Parte II:** la estructura de modelos GPS está representada en M2; los apartados de formulario y recepción están representados en M3. Se confirmó en M3 la presencia de verificación de funciones eléctricas y de elementos de inspección como claxon, limpiaparabrisas y luces de emergencia.
- **Parte III:** inspección interior/exterior y comunicación se representan en M3; tipos de cable coaxial/fibra óptica se mencionan en M5/M7; higiene/limpieza se desarrolla en M6; instalación del arnés en M4/M7. La frase de inicio de instalación aparece en M3.
- **Partes IV–VI:** la estructura de empalmes, encintado, terminales, señales, relés, bloqueo y periféricos está representada en M4/M7. Los procedimientos técnicos sensibles permanecen sujetos a validación OEM/empresa y no se modifican en esta fase.
- **Parte VII:** M4 conserva el checklist postinstalación; M6 desarrolla higiene, desinstalación y reactivación; M8 incluye triage, fallas de ubicación/reporte y atención de reclamos. La parte eléctrica detallada de X no se incorpora por bloqueo P0.
- Esta es una comparación inicial de encabezados y términos clave, no un cotejo exhaustivo de cada párrafo, tabla e imagen. Se registra MAN-SRC-CONTENT-009 para cerrar la trazabilidad granular.


## MAN-SRC-CONTENT-009 — cotejo textual de Partes II–VI (2026-12-02)
- **Parte II:** herramientas descritas en M5; preparación de materiales, orden de trabajo, recepción del cliente, llaves, identidad del vehículo, área de trabajo, inspección y verificación inicial representadas en M3. Botón de pánico en M2 §2.3.
- **Parte III:** inspecciones interior/exterior y comunicación en M3; consideraciones de voltaje y batería ya aparecen en M3 y no se duplican; tipos de cable en M5/M7; higiene en M6/M4; desmontaje en M6; arnés en M4/M7.
- **Parte IV:** empalmes, derivaciones, encintado y terminales cubiertos en M4; botón de pánico en M2. La identificación de líneas, cortes y configuraciones de relé se mantiene en M7 bajo las restricciones técnicas ya registradas.
- **Parte V:** contiene métodos de corte de ignición, bomba, bloqueo de arranque y motocicletas. Se verifica su presencia temática en M7, pero no se copian ni amplían procedimientos sin validación OEM/empresa.
- **Parte VI:** terminales de unión cubiertas en M4; alimentación, señal de ignición y apertura de seguros en M7; categorías generales de vehículos no aptos en M9. La lista específica de modelos del borrador no se incorpora porque carece de año/versión/mercado y respaldo OEM.
- **Brecha confirmada y corregida:** M2 §2.3 se amplía con 2.3.2 «Antena GPS externa» y 2.3.3 «Servicio de micrófono», a partir de Parte VI §6.10. Se explicita compatibilidad condicionada (GV310LAU/GV300W según fuente), protección del cable, ubicación y verificación final; se excluyen pinouts y asignaciones de color no confirmadas por ficha técnica.
- **Respaldo previo M2:** blob `177a6da1a63e869db12c0eb93868aeb35d61388e`. No se modifican los DOCX fuente.
- **Alcance de esta fase:** cotejo textual por secciones y palabras clave; la matriz de figuras/tablas sigue pendiente y no se declara auditoría integral de medios.


## MAN-UX-IMG-LOCK-001 — integración de iconos inline de seguros (2026-12-02)
- **Rama:** `redesign/manual-ux-2026-11-30`. **HEAD inicial:** `156381a1f7003c106f5e8ecc5f0c136c3a3b4daa`.
- **Archivos auditados:** `modulos/modulo7.html`, `assets/css/style.css`, PNG originales de cierre/apertura y `Plan_implementacion_UX097.md`.
- **Hallazgo actualizado:** los dos PNG, ausentes en el checkpoint anterior, ya están presentes en el árbol de la rama. Ambos son RGBA de 385 × 496 px; blobs cierre `3fddedb439eec12475725e66aa8ce292cfea5b01`, apertura `1ef42c5543ada7d9be67a98716709639e3c96e12`.
- **Ubicaciones confirmadas:** M7 §7.2.1, instrucción de pulsar dos veces cierre; M7 §7.2.2, nota técnica, instrucción de pulsar dos veces apertura. No se detectaron otras instrucciones equivalentes en el inventario M1–M10 registrado.
- **Respaldos previos:** M7 `74e794426bb5c16a39da6c4b5facb50269df5b25`; CSS `e1efe44adac3b36d2bd9802852b71079e64ece43`. Copias exactas conservadas durante la ejecución en memoria de trabajo; no se versionan temporales.
- **Implementación:** se agregan dos imágenes inline con alt contextual y clase `.remote-control-icon`. Se conserva el WebP combinado de Sleep Mode como referencia visual independiente.
- **CSS:** altura 24 px, ancho automático, object-fit contain, alineación vertical, margen lateral y fondo oscuro discreto para contraste; no se alteran reglas globales.
- **Comparación:** contenido final M7/CSS coincide exactamente con los cambios preparados sobre los respaldos; sin cambios ajenos al alcance.
- **Pruebas:** dos iconos y referencias correctas; WebP preservado; regla CSS única; div balanceados; IDs duplicados 0. Resultado estático PASS.
- **Limitación:** no se dispone de navegador real en esta ejecución; QA visual desktop/móvil y comprobación de legibilidad permanecen pendientes.


## MAN-SRC-CONTENT-009 — cotejo visual de imágenes y tablas de Partes II–VI (2026-12-02)
- **Evidencia:** artifact 15602995648, workflow 46878861942, mapa `docx_image_context.tsv`. El mapa contiene 260 referencias de imagen en siete DOCX; 260 están resueltas y 0 presentan relaciones rotas.
- **Alcance II–VI:** 202 referencias, 179 nombres de medios, 159 huellas SHA visualizadas a nivel de archivo; se identificaron cuatro grupos de duplicados exactos entre partes. Se inspeccionaron hojas de contacto de todos los medios raster y se contrastaron con las imágenes y textos alternativos de M1–M10.
- **Parte II:** herramientas/materiales y formularios/recepción están representados principalmente en M3/M4/M5; imagen10 del DOCX es un icono de advertencia aunque su alt mencione un relé. No se importa duplicado.
- **Parte III:** inspección, baterías y verificación están representadas en M3; herramientas en M5; hay candidatos de desmontaje para M6, sin publicación por falta de verificación de derechos y contexto. Diagramas eléctricos/relés quedan bloqueados.
- **Parte IV:** empalmes, encintado y terminales están representados en M4; botón de pánico en M2. Diagramas de corte/ignición y motocicletas quedan sujetos a P0/OEM.
- **Parte V:** se conserva la matriz individual existente. Fusileras, relés, BCM y motocicletas específicos no se generalizan.
- **Parte VI:** M2 §2.3 cubre antena y micrófono con redacción segura; las fotos de producto image20/image22 son candidatas solo tras verificar derechos y compatibilidad. Las figuras de circuitos, alarmas y pinouts no se publican sin ficha OEM de modelo/revisión exactos.
- **Duplicados entre partes:** (1) Parte V image18/Parte VI image2, diagrama de relé; (2) icono de advertencia compartido entre III/IV/V/VI; (3) Parte V image13/Parte VI image9, hoja de candados; (4) Parte III image52/Parte IV image14, fotografía repetida. Mantener un solo recurso canónico si se autoriza.
- **Tablas:** los TXT extraídos de Partes II–VI no contienen bloques `[TABLA]` y el mapa no ubica imágenes dentro de tablas nativas. Sí se identifican figuras rasterizadas tabulares: Parte V image15–16 (fusibles Ford Territory 2025) y Parte VI image24–25 (conector/pines y micrófono). No recrear ni publicar sus valores sin validación OEM.
- **Decisión:** no se agregan imágenes ni se modifica HTML/CSS. La matriz `Matriz_imagenes_Partes_II_III_IV_VI.md` registra el detalle de grupos y decisiones.
- **Pendiente:** derechos/licencias, validación OEM, extracción/revisión de tablas rasterizadas y QA responsive real. La auditoría visual contextual no equivale a aprobación técnica.


## MAN-UX-IMG-GAPS-001 — auditoría visual de M1/M6/M8/M9/M10 (2026-12-02)
- **M1:** solo icono de advertencia; no hay ilustración contextual GNSS/CAN adecuada en el corpus revisado.
- **M6:** sin figura contextual previa. Se reutilizó el asset ya publicado `m2_prevencion_de_corto_circuito_11.png` bajo M6 §6.1, con alt descriptivo. Respaldo M6 blob `3bdb9289348d85b46fd73d4b9b6a372ae968165e`; commit funcional `3664380d8038fb174ebd91bc4fab4c02cae70315`.
- **M8:** contiene una tabla HTML de fallas comunes, pero no imágenes descriptivas. Parte VII image20–23 son candidatos de fusibles; no se integran sin validar derechos, valores y compatibilidad con las indicaciones OEM.
- **M9:** solo icono de advertencia; no se encontró iconografía genérica autorizada para las categorías propuestas.
- **M10:** sin figuras; no se encontraron recursos OEM válidos para IBS, gestión energética o IPDM E/R. Se mantiene bloqueo por marca/modelo/año/versión/mercado.
- **QA estática M6:** PASS; una referencia de imagen nueva, clase `.img-container`, div 19/19, IDs únicos y comparación exacta del cambio preparado. CSS y assets sin modificaciones.
- **Decisión:** una integración segura por reutilización; no se crean archivos ni se publican imágenes de origen/licencia inciertos.
- **Pendiente:** derechos y exactitud de image20–23, ilustraciones originales/licenciadas para M1/M9 y fuentes OEM para M10; QA visual responsive en navegador real.


## MAN-UX-STRUCTURE-004 — verificación estructural estática global (2026-12-02)
- **Alcance:** `index.html`, `assets/js/navigation.js` y M1–M10.
- **H1:** un encabezado principal por módulo, numerado correctamente del 1 al 10.
- **Acordeones/paneles:** conteos M1–M10 [3,4,1,4,4,7,5,3,2,5], emparejamiento exacto y prefijo de módulo correcto en todos los acordeones.
- **HTML:** div balanceados e IDs únicos en los diez módulos; todos conservan enlace de retorno al índice.
- **TOC:** navegación dinámica genera diez grupos; utiliza H1 ya numerado sin duplicar prefijo y crea enlaces por acordeón. `index.html` contiene sidebar, nav TOC y carga de `navigation.js`.
- **Glosario:** no aparece en M1; aparece en M10 §10.4 antes de Control documental §10.5.
- **Sidebar:** el selector de justificación está limitado a `.portal-sidebar .sidebar-intro p`.
- **Hallazgo editorial abierto:** M4 (arnés/conexiones) precede a M5 (seguridad/herramientas) y M6 (desmontaje). Se documenta para decisión editorial porque cualquier reordenamiento afecta numeración, referencias, enlaces y anchors; no se cambian módulos en esta ejecución.
- **Resultado:** revisión estructural estática PASS. No sustituye QA de navegación visual en navegador real.


## MAN-UX-PRESABERES-BUSCAM-001 — verificación terminológica interna (2026-12-02)
- Búsqueda en fuentes internas: siete TXT DOCX y PDF extraído. No se encuentran las cadenas `HighCam`, `LowCam` ni `BUS CAM`.
- CAN aparece como referencia general a red de comunicación multiplexada en Parte I/II y PDF; M2 §2.4 ya cubre CAN/LIN y M7 advierte no intervenir líneas CAN.
- No existe evidencia interna para interpretar HighCam/LowCam ni para corregir CAM→CAN. No se modifica el contenido.
- **Pendiente:** identificación de fuente original, fabricante/contexto o documentación oficial. La investigación externa y validación técnica siguen abiertas.


## MAN-UX-WARN-CLASS-002 — verificación estática de alt e iconos de advertencia (2026-12-02)
- Revisión de M1–M10: 108 etiquetas img; 17 con alt vacío, todas corresponden a iconos decorativos de advertencia. No se detectan imágenes de contenido sin alt en esta revisión.
- `warning_icon.png` (amarillo) y `warning_icon1.png` (rojo) son variantes visuales distintas, no duplicados. Se conservan ambas; no se unifican por similitud de forma.
- No se modifica HTML, CSS ni assets. Pendiente QA visual de contraste/legibilidad y verificación con lector de pantalla en navegador real.


## Revisión de marcado de reproductores M7 — MAN-UX-PARTV-QR-010 (2026-12-02)
- **Hallazgo:** el bloque del video «identificación de líneas y Sleep Mode» contenía un `div` dentro de un párrafo y dos contenedores `.video-embed-block` anidados. La estructura no era HTML válido y podía producir cierres automáticos del párrafo por el parser del navegador.
- **Corrección:** se cerró el párrafo de contexto anterior al reproductor; se eliminó el contenedor duplicado; el texto introductorio y el reproductor quedan dentro de una sola tarjeta con título y wrapper 16:9.
- **Preservación:** no cambian el ID de video, el título accesible, la URL `youtube-nocookie.com`, carga diferida, permisos de iframe, reglas CSS ni contenido técnico. Los otros tres reproductores permanecen intactos.
- **Commit:** `9377bb99421f03d5d6035aac343d96128d0ea430`.
- **Resultado:** corrección puntual de marcado registrada. Validación HTML integral y QA visual de navegador desktop/móvil pendientes; la disponibilidad del video y la posibilidad de embed no se han comprobado.


## Barrido estático de marcado M1–M10 tras corrección M7 (2026-12-02)
- Se revisaron los diez archivos `modulos/modulo1.html` a `modulo10.html` después del ajuste del reproductor M7.
- Resultado: etiquetas `div` balanceadas en los diez módulos; pila de etiquetas no vacía = 0; anidación de `div` dentro de `p` = 0; IDs duplicados = 0.
- Conteo de div por módulo (apertura/cierre): M1 12/12, M2 47/47, M3 62/62, M4 39/39, M5 61/61, M6 19/19, M7 36/36, M8 12/12, M9 11/11, M10 15/15.
- El análisis excluyó comentarios y bloques script/style para evitar interpretar contenido fuente como marcado. Es una comprobación estática de anidación básica, no reemplaza un validador HTML5 ni pruebas interactivas.
- Resultado PASS dentro del alcance descrito; QA visual y accesibilidad de navegador pendientes.


## Reconciliación del inventario de iconos de advertencia (2026-12-02)
- Se repitió el inventario sobre M1–M10 para contrastar el resultado histórico de MAN-UX-WARN-ICONS-001 con el estado actual de los archivos.
- **Resultado actual: 17 bloques**: 13 usan `warning_icon1.png` (precaución/peligro) y 4 usan `warning_icon.png` (nota importante).
- Distribución: M1 1 nota; M2 3 precauciones; M3 1 precaución + 2 notas; M4 1 precaución; M5 4 precauciones + 1 nota; M6 1 precaución; M7 1 precaución; M8 1 precaución; M9 1 precaución; M10 0.
- La diferencia respecto del inventario previo de 12 bloques se debe a bloques de advertencia incorporados posteriormente; no se deben eliminar ni revertir para forzar el recuento antiguo.
- M2 conserva un texto que recomienda eliminar un conector defectuoso y hacer conexiones directas. El icono rojo no constituye aprobación técnica; el contenido sigue sujeto a MAN-SRC-011-P y validación OEM.
- No se realizaron cambios en HTML/CSS/assets. QA visual de navegador pendiente.


## Auditoría previa — MAN-UX-IMG-HEIGHT-002 (2026-12-02)
- **Alcance:** normalización de altura de figuras editoriales y tamaño independiente de iconos de advertencia, sin reemplazar recursos ni modificar contenido HTML.
- **Inventario:** 116 etiquetas `img` en M1–M10; 17 iconos de advertencia (13 `warning_icon1.png`, 4 `warning_icon.png`), 2 iconos de control remoto y 97 imágenes editoriales. No se detectaron atributos `style` inline en las imágenes de los módulos.
- **CSS actual:** `.img-container img` ya define altura de 260px, ancho automático, máximo ancho 100% y `object-fit:contain`. Hay reglas repetidas con la misma altura en las clases `.img-area-aseguramiento`, `.img-protocolo-inspeccion-visual`, `.img-procedimiento-recepcion`, `.img-identificacion-vehiculo`, `.img-grid-ignition img` y `.img-formato-orden-trabajo`. Estas duplicaciones elevan el riesgo de divergencia futura.
- **Excepciones:** iconos de advertencia están fuera de `.img-container` dentro de `.warning-box`; iconos de control remoto usan `.remote-control-icon`; portada usa `.cover-visual img`. Se mantienen reglas independientes para esas categorías. Los videos no forman parte del inventario de imágenes editoriales.
- **Riesgo de la altura fija:** no debe aplicarse a iconos, logos, portada ni reproductores; `object-fit:contain` es obligatorio para no recortar diagramas ni capturas.
- **Cambio delimitado propuesto:** centralizar 260px en una variable CSS de figuras editoriales, retirar solo las declaraciones duplicadas de altura en selectores específicos conservando sus límites de ancho; aumentar iconos de advertencia de 30px a 34px con flex-basis equivalente. Mantener las reglas responsive actuales y no modificar HTML/assets.
- **Respaldo:** se creará copia exacta del CSS antes de editarlo. Después se comparará el diff contra el respaldo y se retirará el archivo temporal.


## Resultado de implementación y revisión — MAN-UX-IMG-HEIGHT-002 (2026-12-02)
- **Archivo modificado:** `assets/css/style.css`.
- **Cambio:** altura editorial centralizada mediante `--manual-editorial-image-height:260px`; `.img-container img` conserva ancho automático, límite de ancho y `object-fit:contain`. Se retiraron declaraciones repetidas de altura fija en cinco grupos de reglas específicas, manteniendo restricciones de ancho y responsive.
- **Excepción de advertencias:** `.warning-icon` aumenta de 30px a 34px en ancho, alto y base flex; conserva `object-fit:contain`. Los iconos remotos, imágenes de portada y reproductores mantienen reglas separadas.
- **Comparación:** respaldo exacto temporal de 14,861 caracteres frente al CSS final de 14,418; patch limitado a 9 adiciones y 9 eliminaciones. No hubo cambios HTML ni assets. Respaldo retirado después de la comparación.
- **Pruebas estáticas:** balance de llaves y cadenas CSS; variable definida y consumida; una sola regla general de altura 260px (mediante variable); reglas duplicadas de altura eliminadas; media queries y excepciones conservadas.
- **Code review:** Blocking issues: 0. Non-blocking: QA visual de navegador real pendiente. Nitpicks: ninguno que justifique ampliar el alcance.
- **Conclusión:** implementación CSS completada; la tarea no se declara visualmente validada hasta revisar escritorio/tablet/móvil y dimensiones calculadas en navegador.
- **Commit funcional:** `9eb7e1c9b27c529ee2ec98513d455eb9085d17c6`.


### MAN-SRC-011-O — cierre de sincronización de matriz (2026-12-02)
- **Archivo actualizado:** `documentos/gestion/Matriz_trazabilidad_fuentes_web.md`; commit de matriz `51524729d0e305ef049fa989d49911a9d170a6f6`.
- Se añadió una sección fechada que sincroniza el estado de M1 §1.3, M2 §2.3, M3 recepción, M4 tendido/registro, M6 desmontaje/higiene y M8 fallas/reclamos.
- La sección distingue cobertura editorial de validación técnica; conserva restricciones OEM, derechos y QA navegador. No borra ni reescribe entradas históricas.
- **Comparación:** la actualización se agregó al final del archivo; el contenido previo se conserva como prefijo exacto. Sin cambios HTML/CSS/JS/assets.
- **Code Review documental:** sin inconsistencias bloqueantes detectadas en la nueva sección; las afirmaciones se limitan a estados ya documentados. Pendiente cotejo editorial global y QA visual real de los módulos.


## Resolución de secuencia pedagógica — MAN-UX-STRUCTURE-004 (2026-12-02)

- **Archivos revisados:** `index.html`, `assets/js/navigation.js` y `modulos/modulo1.html` a `modulo10.html`.
- **Secuencia constatada:** M1 introducción/presaberes; M2 sistemas GPS; M3 preparación y recepción; M4 arnés e instalación; M5 seguridad y herramientas; M6 desmontaje/desinstalación; M7 señales/relés; M8 configuración/diagnóstico; M9 casos especiales; M10 fabricantes/glosario/control documental.
- **Dependencias:** M3 ya incluye preparación de materiales y herramientas antes de M4; M5 amplía su uso y precauciones como referencia. M7 remite explícitamente a M9 para evaluar vehículos no convencionales. M10 mantiene glosario §10.4 antes de control documental §10.5.
- **Navegación:** `navigation.js` construye el TOC con M1–M10 en orden numérico, carga las páginas por sus rutas actuales y genera anchors dinámicos `tema-mN-X`. Los enlaces de retorno al índice y los IDs deben conservarse.
- **Hallazgo:** no se demuestra una dependencia pedagógica rota que justifique renumerar o mover páginas. Una migración podría romper enlaces directos, referencias, anchors y destinos del TOC.
- **Decisión:** preservar los identificadores y la secuencia M1–M10 en esta fase; documentar la secuencia existente y no realizar cambios de código que alteren URLs/anchors sin mapa de migración y aprobación editorial.
- **Pruebas:** revisión estática de títulos, encabezados, estructura y referencias explícitas; no se ejecutó navegador real. No se afirma QA funcional visual, teclado ni móvil.
- **Plan:** `documentos/gestion/Plan_implementacion_UX099.md`.

## MAN-UX-IMG-FLOW-003 — auditoría semántica por módulo (2026-12-02)

- Alcance: inspección estática de las 97 figuras .img-container en M1–M10, su padre DOM inmediato, contexto .text-block y elementos hermanos; lectura de image-layout.js y reglas CSS asociadas.
- Inventario: M1 0; M2 15; M3 30; M4 15; M5 27; M6 1; M7 9; M8 0; M9 0; M10 0. Total: 97 figuras.
- Distribución DOM: 14 figuras son hijas directas de .text-block (M3: 6, M5: 5, M6: 1, M7: 2); 6 están anidadas en descendientes de .text-block (M3); 77 están fuera de .text-block. El script solo procesa figuras que son hijas directas de .text-block; las demás conservan el flujo de bloque definido por CSS.
- Guardas actuales: solo aplica float a imágenes cuadradas/verticales con ratio <1.25 cuando sus dos hermanos inmediatos son párrafos. Las imágenes horizontales, sin dimensiones o sin ese contexto quedan en bloque. Los grupos consecutivos directos dentro de .text-block se envuelven en .image-sequence.
- Hallazgo puntual: M5, sección Multímetro digital, contiene m5_multimetro_digital.svg entre un párrafo descriptivo y otro párrafo en cursiva: Ilustración referencial; el diseño y las funciones pueden variar según el modelo. La condición actual la clasifica como candidata a float y puede separar visualmente la leyenda de la figura. Debe permanecer en bloque.
- Hallazgos no bloqueantes: M3 incluye seis figuras directas y seis anidadas; sus contextos inmediatos incluyen listas, encabezados y contenedores, por lo que no cumplen la guarda de float. M6 figura entre párrafo y lista; M7 las dos figuras directas aparecen junto a listas/párrafos o encabezado. No se identificó otra candidata por el patrón estricto actual.
- Riesgo residual: inspección estática; no verifica renderizado calculado ni viewports. No se declara QA visual.
- Acción delimitada: añadir una guarda para reconocer un párrafo de leyenda adyacente con EM y mantener la figura en bloque. No mover nodos ni alterar texto, rutas, orden DOM o CSS.

## MAN-UX-IMG-FLOW-003 — implementación y revisión (2026-12-02)
- Archivo: assets/js/image-layout.js. Se identifica un párrafo hermano inmediato anterior o posterior que contenga EM; si existe, la figura no recibe float y se clasifica como figure-block-context.
- Alcance: una única guarda y una condición ampliada; no se modifica HTML, CSS, texto, assets, rutas, orden DOM ni breakpoints.
- Respaldo exacto: blob SHA d645db8af11fbcfd521971dc37901199414f2400.
- Pruebas: node --check PASS; harness DOM 6/6 PASS (leyenda, float normal, horizontal, dimensiones desconocidas, lista/heading y secuencia).
- Code Review estático: Blocking 0; Non-blocking 0. Heurística conservadora: cualquier párrafo adyacente con EM bloquea el float, incluso si el énfasis no fuera una leyenda.
- Mockup WeasyPrint escritorio/móvil: leyenda permanece bajo la figura; float lateral de escritorio y apilado móvil en la maqueta. No equivale a navegador real.
- Chromium headless no completó render en este entorno (timeout y errores zygote/DBus); QA visual real pendiente.


## MAN-UX-EDITORIAL-001 — requisitos editoriales y auditoría piloto M3 (2026-12-02)

### Requisitos técnicos incorporados
1. Cada hallazgo debe identificar módulo y sección/ID HTML exactos.
2. Crear y revisar un mockup por módulo, en escritorio y móvil, antes de aprobar la presentación final.
3. Auditar redundancias entre títulos, subtítulos, párrafos, listas, formularios e imágenes; detectar títulos repetidos en el texto, dobles títulos, contenido duplicado y recursos visuales repetidos.
4. Para imágenes duplicadas o casi idénticas, comparar contenido visual, brillo/contraste y utilidad; conservar una sola versión, seleccionando la visualmente correcta. No eliminar archivos ni referencias sin verificar identidad visual y dependencias.
5. Evitar títulos excesivamente detallados, genéricos o que describan el propósito de la imagen en vez del tema. Los títulos deben ser breves, específicos y orientados al contenido.
6. Eliminar encabezados explicativos como «Referencias visuales para…» o «Referencias visuales adicionales». Integrar cada imagen inmediatamente después del paso o explicación que representa; no crear galerías separadas sin razón didáctica.
7. Los formularios y documentos escaneados deben tener una excepción explícita a la altura editorial normalizada de 260px. Deben poder ampliarse en escritorio y móvil, conservar proporción, ser legibles y no desbordar el viewport. Definir la excepción por clase/rol semántico.
8. Las infografías de procesos (por ejemplo, recepción del vehículo) deben conservar legibilidad, jerarquía y tamaño suficiente; colocarlas junto al procedimiento asociado.
9. No utilizar «imagen para referencia visual» ni variantes como título, subtítulo, texto de apoyo o texto alternativo. El alt debe describir objetivamente el contenido visual.
10. La composición debe tener jerarquía editorial consistente, espacios controlados y relación directa texto-imagen; no parecer una acumulación desordenada de material.

### Auditoría piloto — módulo 3, Preparación
- Archivo: modulos/modulo3.html (blob e824064f4badf9eecc31262de9cd7dac9ba65631).
- Sección 3.1.2, «Formulario de Orden de Trabajo» (#m3-formulario-orden-trabajo): aparecen m1_inspeccion_de_vehiculo_4.png y m1_inspeccion_de_vehiculo_5.png, con descripciones/funciones diferentes en alt (ejemplo de orden y formulario Tracklink). Además, aparece un tercer formulario/orden en 3.1.3 (m3_formato_orden_trabajo_recepcion.webp). No se puede afirmar que sean duplicados solo por el nombre o el tema; comparar visualmente para decidir si uno es repetido o si representan documentos distintos.
- Ninguna de estas tres rutas se repite literalmente dentro de M3. La posible duplicidad es semántica/visual, no una repetición exacta de src.
- En 3.1.6, «Procedimiento estándar de Inspección», hay dos encabezados H3 consecutivos «Referencias visuales para el procedimiento de encendido» y «Referencias visuales adicionales» que agrupan imágenes en .img-grid-ignition. Esto contradice el requisito de colocar las imágenes junto al paso que explican.
- El H3 «Formulario de Tracklink» funciona como subtítulo del bloque de orden; evaluar si aporta identificación necesaria o duplica el encabezado de sección.
- La regla central .img-container img aplica height:var(--manual-editorial-image-height) (260px), width:auto y object-fit:contain. El formulario M3 usa .img-container.img-formato-orden-trabajo img con max-width:min(100%,760px), pero no se encontró una excepción explícita de altura: el límite global de 260px sigue activo.
- La infografía m3_procedimiento_recepcion_vehiculo.webp se encuentra después del texto de aproximación al cliente, seguida por el formulario de recepción; comprobar si ambas imágenes corresponden a los pasos y si su agrupación visual necesita separación/ubicación más precisa.
- Conteo estático M3: 31 etiquetas IMG, 29 recursos de contenido y 2 iconos de advertencia; no hay rutas src de contenido repetidas dentro del archivo.
- Limitación: los binarios de imagen no pudieron inspeccionarse mediante el conector GitHub; SHA/tamaño demuestran que los archivos son distintos, pero no determinan brillo ni equivalencia visual. No borrar ni sustituir recursos hasta disponer de comparación visual.
- No se modificó HTML, CSS ni assets durante esta auditoría.

### Plan y pruebas pendientes
- Plan de fase: documentos/gestion/Plan_implementacion_UX101.md.
- Siguiente: preparar mockup editorial de M3 y mapa módulo/sección/imagen; inspección visual de los tres formularios; determinar la imagen correcta y sus dimensiones de presentación; diseñar el nuevo flujo de imágenes de encendido.
- Después: aplicar cambios mínimos con respaldos exactos, pruebas HTML/DOM, comparación inversa y revisión de código. Extender la misma auditoría y mockup a M1–M10.


## MAN-UX-EDITORIAL-001 — barrido estructural M1–M10 (2026-12-02)

### Inventario estático de encabezados e imágenes
| Módulo | Encabezados H1–H6 | Etiquetas IMG | Observación inicial |
|---|---:|---:|---|
| M1 | 12 | 1 | Sin candidatos detectados por los filtros de títulos genéricos ni src repetido. |
| M2 | 13 | 18 | Tres referencias al mismo warning icon; repetición funcional de icono, no duplicado editorial. |
| M3 | 29 | 33 | Dos encabezados genéricos «Referencias visuales…»; tres recursos de formularios/órdenes por cotejar visualmente. |
| M4 | 13 | 16 | Sin candidatos detectados por los filtros de títulos genéricos ni src repetido. |
| M5 | 18 | 32 | Cuatro referencias al warning icon; repetición funcional de icono, no duplicado editorial. |
| M6 | 7 | 2 | Sin candidatos detectados por los filtros de títulos genéricos ni src repetido. |
| M7 | 22 | 12 | Sin candidatos detectados por los filtros de títulos genéricos ni src repetido. |
| M8 | 9 | 1 | Sin candidatos detectados por los filtros de títulos genéricos ni src repetido. |
| M9 | 4 | 1 | Sin candidatos detectados por los filtros de títulos genéricos ni src repetido. |
| M10 | 4 | 0 | Sin imágenes en el módulo; verificar si la ausencia es intencional según el contenido. |

- El barrido es estático y basado en patrones; no demuestra que no existan redundancias semánticas o visuales en los demás módulos.
- No se encontraron rutas src de contenido repetidas dentro de un mismo módulo. Las únicas rutas repetidas por el conteo automatizado son iconos de advertencia compartidos en M2/M3/M5.
- No se verificó duplicidad visual entre archivos distintos ni diferencias de brillo; requiere inspección de los binarios/hojas de contacto.
- El mockup visual por módulo aún no se ha generado; la matriz de contenido/imagen y el cotejo de formularios M3 son el siguiente paso.



## 2026-12-02 — MAN-UX-EDITORIAL-001: implementación M3 §3.1.6
- **Archivo:** `modulos/modulo3.html`; sección `#m3-procedimiento-estandar-inspeccion`, bloque de preparación y encendido.
- **Hallazgo corregido:** dos encabezados H3 de galería «Referencias visuales…» separaban seis imágenes de los pasos que representan.
- **Cambio:** se reorganizó el bloque en confirmación de identidad, preparación del vehículo y procedimiento de encendido. Se integraron las imágenes de freno de estacionamiento, selector, cambios manuales, llave/testigos, posiciones de encendido, pedal y botón Start Stop en el flujo de instrucciones. Se conservaron los recursos y sus rutas.
- **Archivo:** `assets/css/style.css`; reglas específicas `.img-container.img-formato-orden-trabajo img`, `.img-container.img-procedimiento-recepcion img` y `.img-container.img-paso-inspeccion img`.
- **Cambio:** excepción de altura para formulario e infografía de recepción, proporción natural, ancho limitado y altura natural en móvil. Las reglas globales de 260px permanecen intactas para otras imágenes.
- **Mockup:** `documentos/gestion/mockups/mockup_editorial_m3.html`; incluye recursos reales y media query móvil.
- **Respaldos:** HTML e824064f4badf9eecc31262de9cd7dac9ba65631; CSS fc9239b2db78ca46db9d46d9a6ac29a4cc6cdc99.
- **Verificación estática:** div 60/60; IDs duplicados 0; alt ausentes 0; las seis imágenes originales de preparación/encendido permanecen con una referencia cada una; los dos encabezados genéricos ya no existen.
- **Riesgos/pendientes:** no se compararon los binarios de formularios ni brillo/contraste; no se eliminan recursos. El mockup no sustituye QA de navegador real. Revisar si el formato de orden usado en 3.1.2 requiere la misma clase específica, después de confirmar el propósito de cada documento.



## 2026-12-02 — MAN-UX-EDITORIAL-001: formularios de M3 §3.1.2
- **Archivo:** `modulos/modulo3.html`; sección `#m3-formulario-orden-trabajo`.
- **Hallazgo:** dos imágenes de formularios se mostraban bajo la altura global de 260px. Los textos alternativos identifican propósitos distintos: ejemplo de orden de instalación y formulario Tracklink.
- **Cambio:** los contenedores reciben la clase `.img-formulario-orden`; CSS establece altura natural, ancho máximo de 760px y elimina el límite de altura en móvil.
- **Respaldo:** HTML bfc001597ab256593d96d748380e3b20930dd841; CSS 5c2e03b53b3186175cadb6cfb100d28478f15a9b.
- **Decisión conservadora:** conservar ambos recursos y sus referencias hasta inspeccionar visualmente contenido, campos, brillo y dependencias. No se confirma que sean duplicados ni que uno deba eliminarse.
- **QA:** cambio de clase y selector CSS verificados estáticamente; inspección visual real pendiente.



## 2026-12-02 — MAN-UX-EDITORIAL-001: auditoría piloto M1
- **Archivo:** `modulos/modulo1.html`; sección `#m1-introduccion`, encabezado `#m1-introduccion-titulo`.
- **Hallazgo:** el H1 del módulo «1. Introducción» queda seguido inmediatamente por un H2 «Introducción», repitiendo el mismo título y sin aportar una distinción temática.
- **Impacto:** jerarquía editorial redundante en la apertura de M1; el H2 también es el nombre accesible de la sección mediante `aria-labelledby`.
- **Acción delimitada:** sustituir únicamente el texto visible del H2 por «Propósito del manual», conservando H1, IDs, estructura, párrafos y relación ARIA.
- **Imagen:** la única etiqueta IMG del módulo es `warning_icon.png`, con alt vacío dentro de un bloque de advertencia; se clasifica como icono decorativo y no como imagen de contenido.
- **Respaldo previo a edición:** se registrará el blob exacto de M1 antes de modificarlo.



## 2026-12-02 — MAN-UX-EDITORIAL-001: barrido estructural M2
- **Archivo:** `modulos/modulo2.html`; inventario estático H1–H6 e IMG.
- **Resultado:** 13 encabezados y 18 imágenes. El filtro no detecta títulos repetidos ni encabezados genéricos de galería.
- **Rutas repetidas:** `warning_icon1.png` aparece tres veces en bloques de advertencia; son iconos funcionales compartidos, no duplicados de contenido.
- **Alt vacío:** tres etiquetas, todas corresponden a `.warning-icon` con `warning_icon1.png`; se consideran decorativas porque el bloque adyacente contiene el texto de advertencia. No se cambia el alt.
- **Alcance:** auditoría estructural automatizada; no confirma redundancias semánticas ni similitud visual entre archivos distintos.
- **Acción:** sin cambio HTML/CSS en este barrido; continuar inspección de contenido y jerarquía por sección antes de editar.
- **Respaldo:** no aplica; no se modificó código.



## 2026-12-02 — MAN-UX-EDITORIAL-001: auditoría M3 y M4
### M3 — revisión posterior a la primera implementación
- Inventario actualizado: 29 encabezados y 33 imágenes.
- No se detectan encabezados duplicados por comparación textual normalizada ni títulos «Referencias visuales…».
- Tres alt vacíos corresponden a iconos decorativos `warning_icon.png`; se conservan como decorativos.
- Dos usos de `warning_icon.png` se clasifican como iconos funcionales compartidos, no imágenes de contenido duplicadas.
- El análisis estático no detecta duplicados de títulos; no descarta redundancia semántica ni equivalencia visual entre archivos distintos.
### M4 — auditoría estructural y semántica inicial
- Inventario: 13 encabezados y 16 imágenes.
- No se detectan títulos repetidos por filtro normalizado ni encabezados genéricos de «Referencias visuales…».
- Un alt vacío corresponde a `warning_icon1.png`, icono decorativo en un bloque de advertencia.
- **Hallazgo editorial:** en el panel `#m2_uso_de_terminales_remachables`, el acordeón ya se titula «4.3. Uso de Terminales Remachables» y el primer H2 interno repite «Uso de Terminales Remachables» inmediatamente antes del mismo texto introductorio.
- **Acción:** retirar solo el H2 repetido, manteniendo el título del acordeón y el contenido explicativo.
- Los encabezados de «Fotos de Certificación» describen evidencia que el técnico debe registrar; no se concluye que falten recursos sin confirmar el propósito de las fotos.
- **Respaldo M4 antes de corrección:** ffe8b205e182ba7f759c81cc07193dc43b168252.



### Corrección de precisión — hallazgo M4 §4.3
- La revisión del HTML completo confirmó que «Uso de Terminales Remachables» no es un H2 interno: es texto plano al inicio del primer `.text-block`, repetido respecto al título del acordeón.
- Se corrige la clasificación del hallazgo: redundancia de texto introductorio, no duplicación de encabezados semánticos.
- La acción sigue siendo retirar solo esa frase repetida y conservar el párrafo explicativo siguiente.



### Resultado de implementación — M4 §4.3
- Se eliminó la frase repetida del inicio del bloque de texto y se convirtió la introducción en párrafo.
- Se conservó el título del acordeón, la explicación técnica y todas las imágenes.
- Se creó un mockup responsive para la estructura del módulo.
- La auditoría inicial se corrigió para describir el hallazgo como repetición de texto plano, no duplicación de H2.


## 2026-12-02 — MAN-UX-EDITORIAL-001: auditoría estructural M5
- **Archivo:** `modulos/modulo5.html`.
- **Inventario:** 18 encabezados y 32 imágenes.
- **Títulos repetidos:** «Uso correcto» y «Precauciones» se repiten en los apartados de distintas herramientas. La repetición responde a una estructura paralela por herramienta; no se marca como redundancia para eliminar. Se recomienda mantener consistencia visual entre cada par.
- **Alt vacío:** cinco etiquetas, todas con clase `.warning-icon` y recursos `warning_icon.png`/`warning_icon1.png`; se clasifican como iconos decorativos de advertencia.
- **Rutas repetidas:** `warning_icon1.png` aparece cuatro veces; son iconos funcionales compartidos, no imágenes de contenido.
- **Títulos genéricos de galería:** no detectados.
- **Duplicidad visual:** el inventario de rutas no detecta recursos de contenido repetidos dentro del módulo; no descarta similitud entre archivos diferentes.
- **Alcance:** barrido estructural y lectura de jerarquía; comparación visual de imágenes y QA navegador pendientes.



## 2026-12-02 — MAN-UX-EDITORIAL-001: auditoría estructural M6
- **Archivo:** `modulos/modulo6.html`.
- **Inventario:** 7 encabezados y 2 imágenes.
- **Títulos repetidos:** no detectados por comparación textual normalizada.
- **Alt vacío:** una etiqueta, correspondiente a `warning_icon1.png` dentro de `.warning-box`; icono decorativo acompañado por el texto «PRECAUCIÓN», se conserva.
- **Títulos de galería:** no detectados.
- **Observación de alcance:** M6 contiene desmontaje, desinstalación y reactivación del servicio GPS. La estructura separa los procedimientos mediante acordeones; no se cambia el orden ni las instrucciones técnicas en esta fase.
- **Alcance:** barrido estructural y revisión de jerarquía; comparación visual y QA navegador pendientes.



## 2026-12-02 — MAN-UX-EDITORIAL-001: auditoría estructural M7
- **Archivo:** `modulos/modulo7.html`.
- **Inventario:** 22 encabezados y 12 imágenes.
- **Títulos duplicados:** no detectados por comparación textual normalizada. Los rótulos «Video: …» se repiten con descriptores diferentes para distinguir procedimientos; se conservan.
- **Alt vacío:** un recurso `warning_icon1.png` con clase `.warning-icon`, decorativo dentro de una advertencia.
- **Candidato de similitud visual:** `m7_sleep_mode_locks.png` y `m7_sleep_mode_locks.webp` comparten base nominal y podrían ser exportaciones del mismo recurso. No se confirma identidad ni diferencia de brillo sin inspeccionar ambos binarios. Mantener los dos archivos y las referencias hasta cotejo visual y comprobación de dependencias.
- **Títulos genéricos de galería:** no detectados.
- **Alcance:** barrido estructural; mapa imagen→paso, comparación de recursos y QA navegador pendientes.



## 2026-12-02 — MAN-UX-EDITORIAL-001: auditoría estructural M8–M10
### M8 — Configuración y diagnóstico
- Inventario: 9 encabezados y 1 imagen.
- Sin títulos duplicados ni encabezados genéricos de galería detectados.
- El único alt vacío pertenece a `warning_icon1.png` con clase `.warning-icon` dentro de una advertencia; se conserva como icono decorativo.
- El contenido incluye una tabla de fallas con verificaciones iniciales seguras; el mockup debe conservar su legibilidad y ancho adaptable.
### M9 — Casos especiales
- Inventario: 4 encabezados y 1 imagen.
- Sin títulos duplicados ni encabezados genéricos de galería detectados.
- El alt vacío corresponde al icono decorativo `warning_icon1.png` en el aviso de alto voltaje.
- La sección «Experiencia de Campo y Casos Reales» contiene el encabezado «Caso 1» sin imagen asociada en el bloque visible; no se modifica hasta confirmar si el caso está incompleto o se desarrolla solo en texto.
### M10 — Fabricantes
- Inventario: 4 encabezados y 0 imágenes.
- **Redundancia detectada:** acordeón «10.4. Glosario de Términos y Conceptos Claves» seguido por H3 «10.4.1. Términos y Conceptos Claves»; y acordeón «10.5. Control documental y versiones» seguido por H3 «10.5.1. Control documental». Los H3 repiten el título inmediato del acordeón.
- **Acción:** retirar los dos H3 redundantes y conservar el contenido, IDs no afectados (los H3 no tienen ID).
- La ausencia de imágenes se registra como condición actual, no como defecto: el módulo es principalmente textual y contiene tablas/definiciones.



### Resultado de implementación — M10
- Se retiraron los dos H3 que repetían inmediatamente los títulos de los acordeones 10.4 y 10.5.
- Se conservaron las definiciones del glosario, la tabla de versiones y la estructura de navegación.
- Mockup responsive agregado: `documentos/gestion/mockups/mockup_editorial_m10.html`.
- Respaldo HTML previo: `99aef2dfa1fc4fa4e4fea3572b813354b007e3dd`; commit de corrección: `2414e78782f7663cfee386356fd4d883591958d6`.



## 2026-12-02 — Auditoría transversal de recursos gráficos M1–M10
- Se revisaron las referencias `<img>` de los diez módulos: **99 usos, 98 rutas únicas** (se excluyeron iconos `warning_icon*` de la comparación de contenido).
- **Reutilización exacta entre módulos:** `m2_prevencion_de_corto_circuito_11.png` aparece en M5 y M6. No es una duplicación de archivo dentro del repositorio; se conserva porque acompaña contextos distintos. Se debe comprobar que el pie/alt describa la misma imagen correctamente en ambos lugares.
- **Candidato de exportación duplicada:** M7 referencia `m7_sleep_mode_locks.png` y `m7_sleep_mode_locks.webp`. La coincidencia de nombre base indica posible conversión de formato, pero no prueba igualdad de contenido, brillo ni calidad. Ambos recursos se conservan hasta comparar binarios y verificar todas las dependencias.
- **Rutas idénticas repetidas dentro del mismo conjunto de módulos:** la imagen `m2_prevencion_de_corto_circuito_11.png` se usa dos veces, en módulos diferentes. No se encontró otra ruta de contenido repetida en el inventario.
- **Límite de verificación:** el conector GitHub utilizado devuelve texto UTF-8 y no admite descargas binarias; por tanto, esta pasada no puede certificar similitud visual, brillo, resolución o calidad. No se han eliminado ni reemplazado imágenes.
- **CSS global:** se confirmó que existe una regla editorial común para imágenes dentro de `.img-container` basada en `--manual-editorial-image-height`, junto con excepciones semánticas para formularios e infografías M3. Hay varias reglas y media queries históricas que se solapan; antes de consolidarlas se requiere revisar la cascada completa y validar cada tipo de imagen en navegador para evitar regresiones.


## MAN-UX-EDITORIAL-001 — auditoría de trazabilidad imagen→paso M3 (2026-12-02)

**Base verificada:** rama redesign/manual-ux-2026-11-30, HEAD 8bfc98b5ab1c56e4f8b61c8dfe436a4aba141ae5; módulo 3 blob 7e3794e80d4183348fe5fd1e4c972df34048f8aa; CSS assets/css/style.css blob 3b86ddeac0e75a077b34548c65d5791f00c14799; mockup M3 blob 6c9da5450a2fd83f620a1398fc73a9f2bddbcf45.

### Inventario y asociaciones
- M3 contiene 33 referencias IMG: 30 imágenes informativas con alt no vacío y tres iconos de advertencia con alt vacío, tratados como decorativos porque el texto de la advertencia ya aporta el significado.
- §3.1.1: tres imágenes de materiales/terminales/adhesivo; asociación contextual correcta con preparación de materiales.
- §3.1.2: dos documentos diferentes (m1_inspeccion_de_vehiculo_4.png y m1_inspeccion_de_vehiculo_5.png), ambos con clase .img-formulario-orden; no hay evidencia binaria para declararlos duplicados.
- §3.1.3: m3_aseguramiento_area_trabajo.webp acompaña la lista de verificaciones del área.
- §3.1.4: m3_procedimiento_recepcion_vehiculo.webp y m3_formato_orden_trabajo_recepcion.webp acompañan la aproximación al cliente y el registro de recepción.
- §3.1.5: m3_protocolo_inspeccion_visual_interior.webp acompaña componentes, pertenencias y evidencia fotográfica.
- §3.1.6: 14 imágenes: identificación (1), preparación/estacionamiento/transmisión (3), encendido manual/Smart Key (4) y revisión posterior de baterías, relés, testigos y funciones del habitáculo (6). Las primeras ocho imágenes están asociadas con pasos identificables; las seis últimas aparecen tras contenido de voltaje/testigos/funciones que está agrupado en párrafos extensos y contiene rótulos romanos incrustados, por lo que la asociación exacta por instrucción requiere reestructuración editorial controlada.
- §3.1.7–§3.1.9: siete imágenes en total: inspección interior (4), exterior (2) y comunicación al cliente (1), según sus subtítulos y alt; no se detectó pérdida de alt en este barrido.

### Hallazgos verificables
1. M3-EDT-IMG-01 (P1): la infografía de identificación está colocada antes de la lista que contiene la comparación de marca, modelo, color, año, placa y VIN. La imagen describe esa verificación; se recomienda situarla inmediatamente después del texto/lista o integrarla en el bloque del paso para respetar la secuencia lectura→figura.
2. M3-EDT-IMG-02 (P1): el bloque posterior a Smart Key combina «Identificación del Voltaje de operación», explicación de baterías, método de probador de línea por brillo, selección de relé, testigos y funciones eléctricas dentro de párrafos extensos y rótulos romanos sin jerarquía semántica. Las seis imágenes correspondientes no quedan vinculadas individualmente a cada instrucción. Requiere separar secciones y mapear imagen por imagen; no alterar ni validar contenido eléctrico sin aprobación técnica/OEM.
3. M3-EDT-IMG-03 (P2): el mockup M3 es una maqueta parcial centrada en recepción/identificación/preparación/encendido y formulario. No representa todas las 14 imágenes de §3.1.6 ni las secciones §3.1.7–§3.1.9; no debe considerarse mockup completo del módulo.
4. M3-EDT-IMG-04 (P2): el CSS contiene reglas específicas para .img-procedimiento-recepcion en más de un bloque y excepciones para formularios/infografías; no se consolidan porque el alcance actual es editorial y no hay QA real de navegador que descarte regresiones.
5. M3-EDT-IMG-05 (P0, bloqueo de contenido técnico): el texto actual incluye una inferencia del voltaje por brillo de probador de línea y una explicación de conexiones de baterías que requiere revisión técnica. No se modifica ni se presenta como validado; mantener bloqueado hasta fuente OEM/experto.

### Límites de la auditoría
- El conector permitió leer HTML/CSS, pero no recuperar los binarios de imagen para cotejo visual o SHA de medios. No se declara equivalencia, duplicidad ni diferencia de brillo entre formularios.
- El mockup es HTML estático; no sustituye QA de navegador real.
- No se modificó código, texto técnico, CSS, imágenes ni rutas durante esta auditoría.

### Próxima acción
Actualizar el mockup M3 para cubrir el flujo completo de §3.1.6 y los apartados §3.1.7–§3.1.9, usando únicamente imágenes ya referenciadas y texto actual; después auditar semánticamente el contenido por sección. La reestructuración de contenido eléctrico permanece condicionada a aprobación técnica/OEM.


## MAN-UX-EDITORIAL-001 — ampliación del mockup M3 (2026-12-02)
- Se amplía mockup_editorial_m3.html para representar el flujo M3 §3.1.1–§3.1.9 y las 30 imágenes informativas ya referenciadas por modulo3.html; se excluyen únicamente los tres iconos decorativos de advertencia.
- Se integran los 14 medios de §3.1.6, las cuatro imágenes interiores, dos exteriores y una de comunicación de §3.1.7–§3.1.9, además de los recursos de preparación y recepción.
- Se coloca la infografía de identidad después del texto que explica el cotejo. Los documentos conservan proporción natural y el layout usa dos columnas en escritorio y una en móvil.
- El mockup etiqueta los bloques eléctricos como sujetos a revisión técnica; no altera el HTML del manual ni valida instrucciones eléctricas.
- Validación estática de la maqueta: 30 IMG, alt presentes, sin IDs duplicados. No equivale a QA de navegador ni confirma la existencia binaria de los recursos.


## MAN-UX-EDITORIAL-001 — mockup completo y auditoría semántica M3 (2026-12-02)
- Mockup M3 actualizado para §3.1.1–§3.1.9. Comparación de rutas normalizada: 30/30 imágenes informativas del módulo incluidas exactamente una vez; 0 extras, 0 faltantes, 0 duplicadas; 0 alt ausentes; 0 IDs duplicados.
- Revisión de encabezados: 29 encabezados HTML de M3, sin títulos duplicados exactos tras normalización. §3.1.5 (protocolo general) y §3.1.7 (revisión detallada interior) se consideran complementarios, no redundantes.
- M3-EDT-TXT-01 (P1): §3.1.7 concentra varias verificaciones en un único párrafo, mezcla numeración romana con viñetas y presenta errata de capitalización «faLTEn»; conviene separar paneles, parabrisas, tapizados/asientos y herramientas/llanta en una lista semántica.
- M3-EDT-TXT-02 (P1): §3.1.8 repite en dos viñetas la búsqueda de rayones/golpes/abolladuras en carrocería, paneles y esquinas; consolidar en una sola viñeta sin eliminar criterios.
- M3-EDT-TXT-03 (P1): §3.1.9 mezcla informe, solicitud de contacto y firma dentro de un párrafo con numeración romana; «10. Inicio del Procedimiento de Instalación» está incrustado en el mismo párrafo y debe convertirse en encabezado independiente, conservando el texto.
- M3-EDT-TXT-04 (P2): «Aspectos a considerar» es genérico; sustituir por un encabezado que identifique la revisión exterior.
- M3-EDT-IMG-01 continúa pendiente en HTML productivo: la infografía de identificación precede a la lista que explica el cotejo; moverla tras la lista.
- Los cambios propuestos para §3.1.7–§3.1.9 y la posición de la infografía son editoriales/estructurales. El bloque eléctrico de §3.1.6 (voltaje, baterías, brillo del probador y selección de relé) permanece fuera de alcance por bloqueo P0 OEM/técnico.
- Sin QA real de navegador; el mockup es una validación estructural estática.


## MAN-UX-EDITORIAL-001 — implementación editorial M3 §3.1.6–§3.1.9 (2026-12-02)
- Se reubica la infografía de identificación después de la lista de cotejo; se estructura §3.1.7 en lista semántica (paneles, parabrisas, tapizados/asientos, herramientas/llanta), se corrige la errata «faLTEn», se consolida la viñeta redundante de §3.1.8 y se separan en §3.1.9 el informe, contacto y firma.
- El texto «10. Inicio del Procedimiento de Instalación» pasa a encabezado H2 3.1.10 con ID único. Se conserva el sentido y la información de origen.
- Respaldo exacto previo de modulo3.html: blob no versionado 7e3794e80d4183348fe5fd1e4c972df34048f8aa.
- Comparación estática: 33 referencias IMG y rutas sin cambios; IDs duplicados 0; alt ausentes 0 (tres iconos decorativos permanecen sin alt); divs balanceados; nueva ID única; errata y viñeta repetida retiradas.
- Sin cambios CSS/JS/assets. La sección eléctrica §3.1.6 no se modifica por bloqueo P0. QA navegador pendiente.


## MAN-UX-EDITORIAL-001 — revisión de implementación M3 (2026-12-02)
- Code Review estático del commit 244f284ef90d9fda7098dc283716a584a0ec12bb: cambios limitados a modulo3.html y registros; sin modificaciones CSS/JS/assets. Diff conserva las 33 referencias IMG y todo el contenido eléctrico bloqueado.
- Integridad: IDs únicos; nuevo H2 incluye id y data-toc-label. navigation.js incluye selectores de h2/h3/h4 con id y data-toc-label para construir el subíndice; no se requiere cambio JS.
- Pruebas estáticas: imágenes y rutas preservadas, alt no vacíos nuevos 0, IDs duplicados 0, divs balanceados 60/60, encabezado 3.1.10 único. No se observaron defectos bloqueantes en el diff.
- GitHub Actions push: sin runs asociados; status checks: sin estados publicados. No equivale a prueba aprobada. QA navegador responsive/teclado pendiente.


## MAN-UX-EDITORIAL-001 — auditoría semántica M1–M2 (2026-12-02)

### M1 — modulos/modulo1.html
- Inventario: 12 encabezados HTML contando el encabezado del panel lateral; 11 encabezados de contenido; una imagen informativa con alt; IDs duplicados 0; títulos duplicados exactos 0.
- «Configuración via SMS (Ejemplos Estándar)» presenta errata ortográfica («vía») y capitalización inconsistente; además, no tiene ID/data-toc-label, a diferencia de los cuatro subtemas previos.
- «GPS vs. Rastreador (Tracker)» no duplica literalmente «¿Qué es el Sistema de Rastreo GPS?» ni «Diferenciación de Usos»; aporta una comparación adicional, por lo que no se elimina.
- Los encabezados 1.2.1 y 1.2.2 son hermanos dentro del acordeón 1.2; no se detecta salto de jerarquía en ese bloque.
- No se modifica contenido de funcionamiento GPS, magnitudes, señales o comandos SMS: cualquier corrección técnica requiere cotejo de fuente.

### M2 — modulos/modulo2.html
- Inventario: 13 encabezados HTML contando panel lateral; 12 de contenido; 18 imágenes informativas con alt; IDs duplicados 0; títulos duplicados exactos 0.
- M2-EDT-TXT-01 (P1): «retirados del catálogo para nuevas instalaciones en instalaciones nuevas» repite la misma idea.
- M2-EDT-HEAD-02 (P2): «Unidades En uso» presenta capitalización inconsistente; normalizar a «Unidades en uso».
- M2-EDT-HEAD-03 (P1): bajo «Unidades en uso», «Funcionalidades», «Serie GV300», «Modelo GV58LAU» y «Modelo GV75W» aparecen todos como H2; el contenido muestra que son apartados subordinados al grupo de unidades en uso. Revisar jerarquía para mantener H2 de grupo y H3 de subapartados; conservar H4 para identificación de etiquetas dentro de GV300.
- M2-EDT-HEAD-04 (P2): «Configuración de Instalación Estándar» está dentro del desarrollo de 2.3.1 Botón de pánico, pero usa H2; debe bajar a H4 como subapartado del procedimiento, sin cambiar su contenido.
- No se detectan títulos duplicados exactos ni imágenes sin alt. La frase sobre retirar el conector del GV75W, las diferencias de tensión GV300LAU/GV300W y los pinouts se mantienen bloqueados para revisión OEM/técnica; no reescribir ni aprobar en esta pasada.

### Decisión y siguiente paso
- M1: corrección editorial segura de «vía SMS»; evaluar anclas solo si el alcance de navegación lo requiere.
- M2: corregir frase redundante y jerarquía de encabezados de unidades en uso/instalación estándar. No tocar contenido técnico, pinouts, tensión, cableado ni imágenes.


## MAN-UX-EDITORIAL-001 — implementación editorial M1–M2 (2026-12-02)
- M1: «Configuración via SMS (Ejemplos Estándar)» pasa a «Configuración vía SMS (ejemplos estándar)»; no se cambian comandos ni contenido técnico.
- M2: se elimina la repetición «nuevas instalaciones en instalaciones nuevas»; se normaliza «Unidades en uso»; «Funcionalidades», «Serie GV300», «Modelo GV58LAU» y «Modelo GV75W» pasan a H3 bajo el grupo H2; «Identificación de etiquetas GV300LAU y GV300W» pasa a H4 bajo Serie GV300; «Configuración de instalación estándar» pasa a H4 dentro de 2.3.1.
- Respaldos exactos previos (blobs no versionados): M1 c0974159592674506539841a475bac6cd102e96e; M2 73e90b006127151dcbbc1a5b446dd9292b08c7ec.
- Pruebas estáticas: imágenes/rutas e IDs sin cambios en ambos módulos; número de encabezados conservado; contenido eléctrico, pinouts, voltajes y conexiones no modificados.


## MAN-UX-EDITORIAL-001 — revisión de implementación M1–M2 (2026-12-02)
- Code Review estático del commit 8097878ffb145fdaa242578e0456887f5a8e5273: cambios limitados a texto editorial M1/M2 y registros; imágenes, rutas e IDs conservados; número de encabezados sin cambios.
- M2: la jerarquía queda H2 «Unidades en uso», H3 para funcionalidades/serie/modelos, H4 para etiquetas de GV300 y configuración estándar dentro de 2.3.1. No hay saltos de nivel dentro de estos bloques.
- GitHub Actions push: sin runs asociados; status checks sin estados publicados. QA de navegador pendiente. No se modifican pinouts, voltajes ni procedimientos.


## MAN-UX-EDITORIAL-001 — auditoría semántica y cobertura de mockups M4–M7 (2026-12-02)
- M4: 12 encabezados de contenido, 15 imágenes informativas (16 IMG total, un icono decorativo), sin títulos duplicados exactos, IDs duplicados ni alt ausentes. Mockup incluye 8/15 imágenes informativas. «Fotos de Certificación» es genérico; sugerido «Evidencia fotográfica de la instalación».
- M5: 17 encabezados de contenido, 27 imágenes informativas (32 IMG total, cinco iconos decorativos), sin IDs duplicados ni alt ausentes. «Uso correcto» y «Precauciones» se repiten deliberadamente por herramienta y no son redundancia que deba eliminarse. Mockup incluye 7/27 imágenes informativas. Hallazgos P2 de nomenclatura: «Pela Cable o Desguarnizador» y «Navaja o Cutter» requieren normalización ortográfica/terminológica.
- M6: 6 encabezados de contenido, 1 imagen informativa y un icono decorativo; sin títulos/IDs duplicados ni alt ausentes. Mockup cubre 1/1 imagen informativa; no se detecta defecto editorial estructural en este barrido.
- M7: 21 encabezados de contenido, 11 imágenes informativas (12 IMG total, un icono decorativo), sin títulos/IDs duplicados ni alt ausentes. Mockup incluye 4/11 imágenes informativas. «Operación Detallada del Relé (Relay) de 5 Pines» repite el término en español e inglés; simplificar a «Funcionamiento del relé de 5 pines».
- En M7 se conserva como bloqueo P0 la instrucción invasiva de cortar un cable sospechoso e intentar arrancar el vehículo. No modificarla ni crear una alternativa sin aprobación técnica/OEM. Las variantes m7_sleep_mode_locks.png y .webp se mantienen hasta comparación visual/binaria.
- M4/M5/M7 requieren ampliar sus mockups para incluir todas las imágenes informativas ya publicadas y asociarlas a sus pasos; no se borran recursos ni se declaran duplicados sin cotejo binario.
- Sin cambios de código en esta auditoría.


## MAN-UX-EDITORIAL-001 — verificación de cobertura mockups M4/M5/M7 y auditoría M8–M10 (2026-12-02)
- Commit de mockups: 61abfe0f836f92ea002c39cd0f80d4fa4ec3c36a. Verificación posterior: M4 15/15, M5 27/27 y M7 11/11 imágenes informativas incluidas exactamente una vez; faltantes 0, extras 0, duplicadas 0, alt ausentes 0.
- M8: 8 encabezados de contenido, sin duplicados ni imágenes informativas; posible rótulo 8.3 repetido como texto dentro del flujo de diagnóstico y como botón acordeón (P1).
- M9: 2 encabezados de contenido, sin duplicados ni imágenes informativas; sin redundancia clara.
- M10: 1 encabezado de contenido, cinco acordeones de fabricantes/glosario/control documental; sin imágenes ni títulos duplicados.
- M8/M9/M10 no requieren ampliación de mockup por cobertura de imágenes. Contenido de híbridos/alto voltaje y particularidades OEM queda sin cambios.
- No se ejecutó QA de navegador; solo validación estática de referencias y alt.


## MAN-UX-EDITORIAL-001 — verificación M8 y delimitación del rótulo 8.3 (2026-12-02)
- Respaldo exacto previo de `modulos/modulo8.html`: blob `d25710dd172932ac0b31ee4191dd6be1df4e9213`; mockup previo: `306f8309e0afc7d4b7e8c369bd1ed8e1e65b6d12`.
- Relectura completa de M8: «8.3. Atención de reclamos y revisión de la instalación» aparece una sola vez, como texto del botón acordeón. No existe una segunda copia del rótulo dentro del panel. El hallazgo P1 anterior queda corregido como falso positivo/desactualizado; no se modifica el HTML productivo.
- El mockup M8 anterior representaba 8.1 y 8.3 de forma resumida y omitía el flujo 8.2. Se amplía para representar 8.1–8.3, tabla de fallas, tres subcasos de diagnóstico, registro del reclamo, conclusión y precaución.
- Validación estática del nuevo mockup: 3 secciones, 0 IDs duplicados, 0 títulos duplicados, media query móvil presente; no usa imágenes ni recursos externos. No equivale a QA de navegador.
- Code Review documental: el rótulo 8.3 no se duplica; la estructura del mockup mantiene una sola instancia por sección. Se conservan los textos de seguridad y no se agregan procedimientos eléctricos.


## MAN-UX-EDITORIAL-001 — ampliación de cobertura del mockup M2 (2026-12-02)
- Respaldo exacto previo del mockup: blob `1dfa84c6f92c39fb6f9b40c48ef7b911c011df05`; módulo productivo auditado: `modulos/modulo2.html`, blob `e7a45ecd639fc13c6a1eb9ee2d6b1ded6a0f95aa`.
- El mockup anterior incluía 5 de las 15 imágenes informativas del módulo. Se amplía a las 15, agrupadas en modelos/familias, etiquetas, conectores/funciones y botón de pánico.
- Se conservan las rutas y descripciones alt originales de las 15 imágenes. No se copian iconos decorativos warning ni se alteran pinouts, colores, tensiones o instrucciones del módulo.
- Validación estática del nuevo mockup: 15 IMG, 0 alt ausentes, 0 IDs duplicados, 0 títulos duplicados, media query móvil presente. Recursos referenciados contra el árbol Git en el commit base.
- Code Review: la organización es exclusivamente visual/editorial; no introduce instrucciones eléctricas ni afirma compatibilidad universal. QA de navegador pendiente.


## MAN-UX-EDITORIAL-001 — auditoría e implementación editorial M1 (2026-12-02)
- Respaldo exacto de `modulos/modulo1.html`: blob `0d77e2fcf8bf1205eb4de0444c61d36840e9beed`; mockup previo: `def47833f17260737e617403ffb998a3b779b5b8`.
- El H3 «Fundamentos y Conocimientos Previos (Presaberes)» repetía semánticamente el título del acordeón «1.1. Presaberes». Se sustituye por «Conceptos básicos del rastreo GPS», que identifica el contenido subordinado y mantiene la jerarquía.
- Se corrige «configurar via SMS» a «configurar vía SMS». Comparación inversa: dos sustituciones exactas; no se modifican comandos SMS, datos técnicos, identificadores, enlaces, imágenes ni estructura funcional.
- Mockup M1 ampliado para cubrir propósito, 1.1 Presaberes, 1.2 Fundamentos de electrónica vehicular y 1.3 Conocimientos/habilidades. 4 secciones, 0 títulos/IDs duplicados y responsive móvil presente.
- **Bloqueo técnico conservado:** el término «triangulación» para posicionamiento y la regla universal «Use siempre Add-a-Fuse» requieren validación técnica/fuente; no se reescriben ni aprueban en esta tarea.
- Code Review estático: PASS en alcance editorial; QA navegador pendiente.


## MAN-UX-EDITORIAL-001 — Code Review y verificación del mockup M5 (2026-12-02)
- Mockup M5 posterior a la reorganización: blob `add848af5a208441bf0fe260af6d0beae99abd26`; módulo productivo M5: blob `d7f79cd95f2bb925d3b0906426a67c7f43752186`.
- Cobertura: 27/27 imágenes informativas del módulo, todas con alt; 0 faltantes, extras, duplicadas o rutas inexistentes en el árbol Git.
- IDs duplicados: 0. Las repeticiones de «Uso correcto» y «Precauciones» permanecen como subtítulos paralelos de cada herramienta y no son redundancia semántica.
- Los encabezados genéricos «Recurso preventivo 1–14» y duplicados de protección/prevención fueron retirados en la reorganización anterior.
- CSS responsive presente. Code Review estático: PASS; sin cambios en M5 productivo ni en instrucciones técnicas. QA de navegador pendiente.


## MAN-UX-EDITORIAL-001 — Code Review y verificación de mockups M6/M7 (2026-12-02)
- M6: módulo blob `e7bf2f0c0cfbed71edb98d7424b4f8d871d2cf18`; mockup blob `3b5856cf9b59b464354563de8866de4cfa83d73c`. Cobertura 1/1 imagen informativa, 0 faltantes/extras/duplicadas, 0 alt ausentes, 0 IDs/títulos duplicados, ruta existente y responsive presente.
- M7: módulo blob `09ceea65610b0c8a432665f7a461b53d7e1dff8c`; mockup blob `5286da630ca33d4a5debc92c864fe50a4c962324`. Cobertura 11/11 imágenes informativas, 0 faltantes/extras/duplicadas, 0 alt ausentes, 0 IDs/títulos duplicados, rutas existentes y responsive presente.
- Code Review estático de ambos mockups: PASS. No se modifica contenido productivo ni procedimientos eléctricos. La prueba invasiva de corte y los métodos de relé/motocicleta de M7 siguen bloqueados P0. QA de navegador pendiente.


## MAN-UX-EDITORIAL-001 — matriz final de verificación estática M1–M10 (2026-12-02)

| Módulo | Imágenes informativas en módulo | Imágenes incluidas en mockup | Resultado |
|---|---:|---:|---|
| M1 | 0 | 0 | PASS; mockup cubre propósito y secciones 1.1–1.3 |
| M2 | 15 | 15 | PASS |
| M3 | 30 | 30 | PASS |
| M4 | 15 | 15 | PASS |
| M5 | 27 | 27 | PASS; «Uso correcto» y «Precauciones» son subtítulos paralelos deliberados |
| M6 | 1 | 1 | PASS |
| M7 | 11 | 11 | PASS; los procedimientos eléctricos P0 siguen bloqueados |
| M8 | 0 | 0 | PASS; mockup cubre 8.1–8.3 |
| M9 | 0 | 0 | PASS; mockup cubre las dos áreas del módulo |
| M10 | 0 | 0 | PASS; mockup cubre fabricantes, glosario y control documental |

**Resultado agregado:** 99/99 imágenes informativas representadas una sola vez en los mockups; 0 faltantes, 0 extras, 0 duplicadas y 0 alt ausentes. Todos los mockups declaran media query responsive móvil. IDs duplicados: 0 en los diez mockups. No se detectan títulos duplicados salvo «Uso correcto» y «Precauciones» en M5, repetidos intencionalmente por herramienta. Las rutas de los medios se cotejaron con el árbol Git para M2–M7; los módulos sin medios informativos no requieren rutas de imagen.

**Alcance:** pruebas estáticas de texto/HTML y referencias; no equivalen a validación visual en navegador, teclado, lector de pantalla ni certificación técnica. El QA de navegador permanece pendiente de un entorno autorizado.


## MAN-UX-EDITORIAL-001 — fidelidad de mockups M3, M9 y M10 (2026-12-02)
- M3: el mockup anterior omitía 3.1.10. Se incorpora el encabezado y el párrafo exacto de «Inicio del procedimiento de instalación»; la imagen de comunicación al cliente queda después de esa sección.
- M9: el mockup anterior omitía la categoría Motocicletas y el caso 1; además resumía/alteraba parte de las categorías. Se alinea con los cinco pasos y las cinco categorías de la fuente, incluye el criterio de suspensión y el aviso de alto voltaje. El caso «Interferencia por parabrisas térmicos (malla metálica)» solo está nombrado en la fuente; se indica que no tiene desarrollo ni conclusión, sin inventar procedimientos.
- M10: el mockup anterior representaba 6 de los 18 términos del glosario. Se amplía a los 18 términos y cuatro filas del control documental; los tres apartados de fabricante se alinean con el texto fuente y se agrupan bajo «Particularidades por fabricante».
- Validación estática M3/M9/M10: 30 imágenes informativas M3 conservadas; M9/M10 sin imágenes; alt ausentes 0; IDs duplicados 0; rutas inexistentes 0; balance de etiquetas principales correcto; viewport y media query móvil presentes; recursos externos 0.
- Code Review del commit adba876d9aa2c348c985371bc109131618c7b07e: cambios limitados a mockups y checkpoint, sin modificaciones en módulos productivos ni instrucciones OEM. Sin bloqueantes estáticos.
- QA de navegador, teclado, lector de pantalla y comparación binaria no ejecutados. El caso 1 de M9 queda registrado como contenido fuente incompleto pendiente de información validada.


## MAN-UX-EDITORIAL-001 — normalización de títulos M4/M5/M7 (2026-12-02)
- Respaldos exactos: M4 `a1c4e9f317f18ba2b060d149ce654c16d3afec73`; M5 `d7f79cd95f2bb925d3b0906426a67c7f43752186`; M7 `09ceea65610b0c8a432665f7a461b53d7e1dff8c`; mockup M7 `5286da630ca33d4a5debc92c864fe50a4c962324`.
- M4: «Fotos de Certificación» pasa a «Evidencia fotográfica de la instalación».
- M5: «Navaja o Cutter» pasa a «Navaja o cúter»; «Pela Cable o Desguarnizador» a «Pelacables»; «Otras Herramientas» a «Otras herramientas»; se retira el colon redundante de «Desarmadores:».
- M7: «Operación Detallada del Relé (Relay) de 5 Pines» pasa a «Funcionamiento del relé de 5 pines»; el mockup se alinea con el mismo rótulo.
- Comparación inversa: seis sustituciones exactas; no se alteran IDs, enlaces, imágenes, párrafos técnicos ni procedimientos. Code Review editorial estático PASS; QA navegador pendiente.
- El bloqueo P0 de M7 (prueba invasiva de corte y procedimientos de relé/motocicleta) permanece sin cambios.


## MAN-UX-EDITORIAL-001 — cotejo visual de candidatos a duplicidad (2026-12-02)
- **M3 formularios:** `m1_inspeccion_de_vehiculo_4.png` (blob `1e49fbff999af3258977ffbf8bceb41b7e1bca4e`) y `m1_inspeccion_de_vehiculo_5.png` (blob `997a546bbfc89463195466fd067229fac23f5669`) se inspeccionan visualmente. Son documentos distintos: el primero es una orden de instalación/facturación con datos de cliente, vehículo, instalación y servicio; el segundo es un formulario físico de recepción con estado del vehículo, accesorios, observaciones y firmas. No son duplicados ni variantes de brillo. Se conservan ambos.
- **M7 iconos Sleep Mode:** `m7_sleep_mode_locks.png` (blob `3fddedb439eec12475725e66aa8ce292cfea5b01`) es un icono individual utilizado inline junto a la instrucción del botón de cierre; `m7_sleep_mode_unlocks.png` (blob `1ef42c5543ada7d9be67a98716709639e3c96e12`) es el icono individual de apertura; `m7_sleep_mode_locks.webp` (blob `a7062af6dd386e51166145d3f8e4afb3cce49c56`) es una secuencia de varios estados de candados colocada después del procedimiento. Los tres recursos cumplen funciones visuales distintas; no son duplicados. Se conservan todos.
- El WebP de secuencia mantiene el origen Parte V image13; su PNG de origen tiene SHA-256 `b01100d5f330dd39faa5d6d8d5f0161bd9ca431b57fc84a08a67941ca664dbc0`. El PNG individual del repositorio tiene otro contenido/función.
- **Reutilización M5/M6:** `m2_prevencion_de_corto_circuito_11.png` (blob `6b7b60a070ffa691f9deef9f0def7e62173eeaeb`) es un conjunto de herramientas plásticas para desmontar molduras. Se reutiliza en ambos módulos con el mismo alt descriptivo; M5 lo usa al explicar el retiro gradual de paneles y M6 en la sección de herramientas Trim Tools. Reutilización intencional, no duplicación.
- **Decisión:** no borrar ni sustituir ninguno de estos recursos. La inspección visual resuelve los candidatos indicados; cualquier otro cotejo de medios queda pendiente.


## MAN-UX-EDITORIAL-001 — verificación post-implementación mockups M2/M4 (2026-12-02)
- M2 mockup blob `552f8a859b69bc9040894bdd67bec857c99d1327`: 15/15 imágenes informativas, 0 faltantes/extras/duplicadas, 0 alt ausentes, 0 IDs/títulos duplicados, responsive presente. Se confirman 2.3.1, 2.3.2 Antena GPS externa y 2.3.3 Servicio de micrófono, con jerarquía de periféricos normalizada.
- M4 mockup blob `6dc7b8e163a741441abf2892ae836560b9a0c9c2`: 15/15 imágenes informativas, 0 faltantes/extras/duplicadas, 0 alt ausentes, 0 IDs/títulos duplicados, responsive presente. Se confirman distribución/tendido/protección, ubicación/fijación, referencia GV300 sin pinouts, evidencia fotográfica y checklist 4.4.1–4.4.5.
- Code Review estático: PASS. No se modifica contenido de los módulos productivos ni procedimientos OEM; los cambios recientes son de mockup/estructura editorial. QA navegador pendiente.


### MAN-UX-EDITORIAL-001 — resolución del hallazgo M8 8.3 (2026-12-02)
- Revisión directa de `modulos/modulo8.html`, líneas 136–138: «8.3. Atención de reclamos y revisión de la instalación» aparece únicamente como texto del botón acordeón; inmediatamente después comienza el panel `#m8-atencion-reclamos`. No hay una segunda copia del rótulo dentro del texto del panel ni una etiqueta de heading duplicada.
- El hallazgo provisional M8 registrado en la auditoría M4–M10 se clasifica como falso positivo de lectura estructural. No se modifica M8 ni el mockup M8.
- La sección 8.3 se mantiene correctamente representada como acordeón; no hay corrección de código pendiente para este hallazgo.

### MAN-UX-RECEPTION-012 — Code Review independiente y Pages
- Diff `45ae8d9702acdcc3108cf758a584823679122126` revisado: únicamente tres fragmentos de texto en M3 (identidad, discrepancias, posición de transmisión) y registros; sin cambios en CSS/JS, imágenes, formularios, IDs ni Smart Key.
- Comparación contra respaldo M3 `8de683ab8aeb659e42b17751678a50761a1ce767`: PASS. Verificación estática: 16 IDs, 0 duplicados; div 62/62; p 28/28; ul 4/4; requisitos año/VIN, detener/reportar y neutral/P presentes.
- GitHub Pages run `46899989411`: build SUCCESS, deploy SUCCESS y report-build-status SUCCESS. QA visual de navegador/teclado sigue pendiente.


### MAN-UX-IMG-073 — inspección visual y resolución de alt (2026-12-02)
- Se abrieron visualmente los siete recursos web antes señalados: M3 `m1_inspeccion_de_vehiculo_21.png` y `_22.png`; M4 `m2_empalmes_3.png`, `m2_empalmes_6.png`, `m2_uso_de_terminales_remachables_2.png`, `_4.png`, `_7.png`; M7 `m2_configuracion_del_relee_4.png`.
- En HEAD `df928a23e7941795c5f7f8c785936ddde55b53d6` todos los siete ya tenían alt no vacío; se mejoran tres descripciones para enumerar elementos visibles sin depender del texto incrustado: M3 imágenes 21/22 y M4 empalmes_3. Las otras descripciones se consideran adecuadas tras inspección.
- `m2_uso_de_terminales_remachables_2.png` (M4) y `m2_configuracion_del_relee_4.png` (M7) son idénticos a nivel binario: Git blob SHA `5a9a5f992da4bab600eced5a6e48d886cb6a952b`. Se conservan ambos nombres/rutas por su uso contextual; no se elimina ningún recurso. La imagen contiene una nota específica de L200; el alt no reproduce pinouts.
- Activos sin referencia HTML: `intro_manual_borrador_i_1.png` (logo Tracklink cuadrado, SHA `5fa839ee32a4824a3bf0deff6cd08198eee15549`) y `tracklink_logo.png` (logo Tracklink horizontal, SHA `edb1904e3faba5bbe11601f6a2dd030dad4ce012`). Son variantes distintas, no duplicados; se conservan por posible uso de marca/documentación histórica. No borrar.
- Cotejo visual de fuente: PPTX de preinstalación, diapositivas 6/8/9, y PDF pp. 33–36. M5 `_7` es arnés con conductores expuestos; `_9` conector amarillo; `_10` cables entrelazados. Ninguno es la comparación coaxial/fibra del PDF p.35. La figura comparativa sigue sin equivalente web y queda pendiente de autorización de reutilización; no se importa en esta fase.
- Estado: alt de los siete recursos verificados y completos; 3 mejorados. Warning icons con `alt=""` permanecen decorativos correctamente.


### MAN-UX-IMG-073 — Code Review estático de alt M3/M4 (2026-12-02)
- Commit revisado: `d54a3f022bd9f509fe53e45a0738dff0b1bdb76b`. Diff de producción limitado a tres atributos alt: M3 imágenes 21/22 y M4 empalmes_3; sin cambios en rutas, contenido técnico, imágenes, CSS, JS, IDs ni orden DOM.
- Comparación con respaldos exactos: M3 `b3a0307cbd330d101fb39d994cfe64f156977a11`; M4 `e4eb7233b3241049a34a503a7aac3f571be8048d`. PASS.
- Recuento post-commit: M3 33 imágenes (0 alt ausentes, 3 alt vacíos decorativos); M4 16 imágenes (0 alt ausentes, 1 alt vacío decorativo); M7 12 imágenes (0 alt ausentes, 1 alt vacío decorativo); IDs duplicados 0 en los tres módulos.
- Estado: PASS estático. GitHub Pages run `46993867774` estaba en progreso al momento de esta revisión; validar despliegue después.


### MAN-UX-IMG-072 — cotejo visual de fuente M1 preinstalación (2026-12-02)
- Se localizó en la biblioteca de archivos el original `Modulo1_Presentacion_3_Pre_Instalacion.pptx` (12 diapositivas) y `Modulo 1.pdf` (17 páginas). No están añadidos al repositorio; se materializaron solo para análisis local y no se alteraron.
- Revisión visual PPTX: diapositiva 6 muestra métodos de verificación de voltaje (indicador del tablero, toma de encendedor y brillo del probador de línea); diapositiva 7 presenta una secuencia de selección de relé 12/24 V; diapositiva 8 contiene una comparación gráfica de cable coaxial y fibra óptica; diapositiva 9 advierte sobre cortar/probar líneas sensibles y muestra ejemplos de cableado.
- Cotejo PDF pp. 33–36: confirma el material sobre medición/indicadores, relés, coaxial/fibra y advertencias. El contenido M3 ya recoge el método del probador de línea; M7 ya cubre selección/uso de relés; M5 ya describe coaxial/fibra y advierte sobre cables sensibles. La figura comparativa coaxial/fibra no tiene equivalente visual en la web; las imágenes M5 `_7`, `_9`, `_10` son arnés, conector amarillo y conductores entrelazados, no esa comparación.
- Decisión: no importar la figura coaxial/fibra ni añadir imágenes de relés/medición en esta fase; el origen se ha identificado, pero la autorización de reutilización y la validación OEM del contenido siguen pendientes. El brillo del probador de línea se considera indicativo, no medición cuantitativa; no se reescribe sin aprobación técnica.
- Los logos Tracklink cuadrados/horizontales no referenciados se conservan. No se borran ni se añaden a la interfaz.


### MAN-UX-IMG-074 — auditoría de iconos de cierre/apertura M7 (2026-12-02)
**Rama:** `redesign/manual-ux-2026-11-30` · **HEAD de auditoría:** `52bd6b90b5592dbfd8d2493a0ddf8f0bef2a8b50`

| Archivo | Ubicación | Hallazgo | Impacto / acción |
|---|---|---|---|
| `modulos/modulo7.html` | §7.2.1, línea 218 | El botón de cierre ya usa `m7_sleep_mode_locks.png` inline con alt descriptivo. | Conservar junto a la acción de pulsar cierre para Sleep Mode. |
| `modulos/modulo7.html` | §7.2.1, líneas 227–230 | Un contenedor independiente presenta `m7_sleep_mode_locks.webp` como secuencia de candados abiertos/cerrados. El WebP contiene múltiples iconos en dos filas y no corresponde al recurso individual que se debe usar como referencia de botón. | Retirar solo el contenedor de presentación; no borrar el archivo binario todavía. |
| `modulos/modulo7.html` | §7.2.2, línea 320 | El botón de apertura ya usa `m7_sleep_mode_unlocks.png` inline con alt descriptivo. | Conservar junto a la acción de pulsar apertura. |
| `documentos/gestion/mockups/mockup_editorial_m7.html` | línea 9 | El unlock se muestra como medio aislado; lock y WebP compuesto se muestran en una fila de medios. | Cambiar a iconos inline en el texto/acción correspondiente; retirar el medio compuesto. |
| `assets/css/style.css` | regla `.remote-control-icon` | Ya dispone de tamaño compacto (24 px), alineación vertical y padding. | Sin cambio CSS necesario. |
| `assets/images/m7_sleep_mode_locks.png` | recurso individual | Imagen inspeccionada: candado cerrado, icono de botón lock. SHA Git blob `3fddedb439eec12475725e66aa8ce292cfea5b01`. | Recurso correcto para acción de cierre. |
| `assets/images/m7_sleep_mode_unlocks.png` | recurso individual | Imagen inspeccionada: candado abierto, icono de botón unlock. SHA Git blob `1ef42c5543ada7d9be67a98716709639e3c96e12`. | Recurso correcto para acción de apertura. |
| `assets/images/m7_sleep_mode_locks.webp` | recurso compuesto | Imagen inspeccionada: contiene varias representaciones de candados, no un único icono de botón. SHA Git blob `a7062af6dd386e51166145d3f8e4afb3cce49c56`. | Retirar referencias del módulo y mockup; conservar el archivo hasta una búsqueda global completa. |

**Dependencias y riesgos:** la clase CSS inline existente evita introducir reglas nuevas. La edición no debe cambiar las instrucciones de medición, señales, relés, alimentación, bomba, ignición ni los pasos OEM. El WebP puede tener referencias fuera de los dos archivos auditados; no eliminarlo sin rastreo global. El README.md no se encuentra en la raíz de esta rama, por lo que no se presume su contenido ni se reemplaza por otro documento.

**Criterio de revisión:** cambios limitados a M7 y su mockup; 1 icono lock y 1 unlock en contexto; 0 referencias al WebP compuesto; rutas/alt/estructura válidos; CSS y contenido técnico sin cambios.


### MAN-UX-IMG-074 — resultados de implementación y Code Review (2026-12-02)
- `modulos/modulo7.html`: comparación inversa exacta contra blob `8d3088da73860355d4e0289c9c12fe357413016a`; única diferencia: eliminación del contenedor WebP de §7.2.1. Blob resultante `d8eb475cafe7e4bb69c6bfda485c84c9adacc006`.
- `documentos/gestion/mockups/mockup_editorial_m7.html`: comparación inversa exacta; cambios limitados a la regla compacta `.remote-control-icon` y sustitución de los medios aislados por iconos inline en las acciones de cierre/apertura. Blob resultante `75329fa4abcfe4ab5a3ed84397125c5cc4d5592b`.
- Recuento: módulo 1 lock / 1 unlock / 0 WebP compuesto; mockup 1 lock / 1 unlock / 0 WebP compuesto. Rutas PNG verificadas en el árbol; alt descriptivos presentes; IDs duplicados 0. Viewport y media query móvil presentes en mockup.
- CSS productivo mantiene blob `3b86ddeac0e75a077b34548c65d5791f00c14799`; no hubo cambios de estilo productivo.
- Code Review estático: blocking 0, non-blocking 0. Sin cambios técnicos fuera de alcance. QA navegador real no ejecutada; no se declara aprobación visual.
- El WebP se conserva físicamente hasta completar búsqueda global de referencias. `main` no se modificó.


### MAN-UX-IMG-074 — rastreo global y limpieza del recurso compuesto (2026-12-02)
- Rastreo en `index.html`, `modulos/modulo1.html`–`modulo10.html`, mockups M1–M10, `assets/css/style.css`, `assets/js/main.js`, `navigation.js` e `image-layout.js`: 0 referencias restantes a `m7_sleep_mode_locks.webp`.
- Se elimina el WebP huérfano de `assets/images/` en commit `786431b9712167b1e1303ae3e864eaca59a8b180`. Se mantienen los PNG individuales; no se elimina ningún otro recurso.
- La búsqueda no incluyó binarios fuente ni documentos históricos como destinos ejecutables; la eliminación se limita al recurso no referenciado por el sitio y los mockups.


### MAN-UX-INDICATORS-001 — auditoría complementaria de EPC (2026-12-02)
- **Recurso:** `assets/images/EPC_CHECK.png`, blob `611ba93b95f1ba3e7086ea00b5059d7ac1826f16`; PNG RGBA, 1303 × 539 px. La inspección visual confirma las letras EPC en ámbar sobre fondo oscuro; no muestra el pictograma de Check Engine.
- **Contexto fuente:** `modulos/modulo3.html` §3.1.6, bloque «IV. Verificación de Testigos en el Tablero» (líneas 284–291), que ya indica inspeccionar y registrar testigos y contiene `m1_inspeccion_de_vehiculo_11.png` con Check Engine y otros indicadores.
- **Separación semántica:** `modulos/modulo7.html` contiene `m7_testigo_motor.webp` junto a la nota de ejemplo de testigo de avería del motor (líneas 433–435). No se sustituye por EPC ni se afirma equivalencia.
- **Decisión de diseño:** incorporar EPC como figura adicional inmediatamente después del panel general de testigos en M3, con alt literal («Indicador EPC iluminado en color ámbar sobre fondo oscuro») y nota cautelar: ejemplo sujeto a equipamiento del vehículo; consultar el manual del fabricante. No añadir diagnóstico, causas, pasos de prueba ni significado universal.
- **Respaldos exactos:** M3 `8809f21f0ed8df5df57b6d7aee75722b379ab5b9`; mockup M3 `187a7cb13431afa99542eb8617101825ca14d588`; CSS `3b86ddeac0e75a077b34548c65d5791f00c14799` (solo lectura).
- **Riesgo/dependencia:** la imagen no identifica por sí sola el significado de activación para todas las marcas/modelos; por ello el texto queda limitado a identificación visual y consulta OEM. No modificar M7, procedimientos de motor, ni CSS.


### MAN-UX-INDICATORS-001 — implementación y Code Review estático (2026-12-02)
- M3 blob previo `8809f21f0ed8df5df57b6d7aee75722b379ab5b9`; blob posterior `cf730edcf6e64b3eb1be68512ab4933a6b7ee18c`. Comparación inversa exacta: una figura `EPC_CHECK.png` insertada inmediatamente después de `m1_inspeccion_de_vehiculo_11.png`, con alt descriptivo y nota de variación por vehículo/consulta OEM.
- Mockup M3 blob previo `187a7cb13431afa99542eb8617101825ca14d588`; blob posterior `9942bd4b213ba0306c6c8a728649cc9dddc3f9c7`. Comparación inversa exacta: una figura EPC añadida a la misma agrupación de testigos.
- Recuento: 1 referencia EPC en M3 y 1 en mockup; Check Engine permanece en el panel original; M7 conserva el ejemplo de testigo de motor. Alt EPC presentes; IDs duplicados 0; div balance M3 0; viewport/media query mockup presentes.
- CSS productivo sin cambios (blob `3b86ddeac0e75a077b34548c65d5791f00c14799`). Code Review estático: 0 blocking, 0 non-blocking. No se añadió diagnóstico ni procedimiento.
- QA navegador real pendiente. La nota indica que la presencia/interpretación depende del vehículo y remite al manual del fabricante.


### MAN-SRC-011-P — revalidación estática de seguridad M2/M4/M7/M9 (2026-12-02)
- Se releyeron los cuatro módulos en la rama de trabajo y se sincronizaron las referencias de línea con sus blobs actuales.
- M2: la recomendación de conexiones directas en línea 294 permanece; los pines de audio aparecen en 77/129/135/166, sin gobernanza de privacidad. M4: mención general de micrófono/arnés en 34–40, sin política de audio.
- M7: L200 2025 en 129–134; corte de motor de arranque «más seguro» en 153–155; motocicletas en 166–178; prueba invasiva en 355–358. Todo permanece sin modificar y sujeto a revisión OEM/técnica.
- M9: factibilidad general en 33–41, sin lista específica de modelos.
- Code Review de alcance: no se recomienda edición funcional sin fuente OEM. Se mantienen los bloqueos P0; no se realizaron pruebas eléctricas ni se declara validación técnica.


### MAN-SRC-CONTENT-009 — reconciliación de la figura de candados (2026-12-02)
- Aclaración del usuario: la imagen compuesta con filas de candados procede de una extracción completa incorrecta; la figura fuente estaba recortada para mostrar un único icono. No representa una secuencia didáctica ni un conjunto de botones.
- Se actualiza la decisión de Parte V image13 y la huella repetida V image13/VI image9: no publicar ni reutilizar como lámina compuesta; mantener el archivo fuente original intacto.
- Los recursos correctos en la web son los PNG individuales lock/unlock, ubicados inline en M7 junto a las acciones correspondientes. El WebP compuesto ya fue retirado del módulo, mockup y repositorio tras búsqueda de referencias.


### MAN-UX-IMG-GAPS-001 — flujo de factibilidad M9, Code Review y pruebas (2026-12-02)
- Respaldos: M9 `9831847eeeefcf320926f9bf7f5d01ff554776e8`; CSS `3b86ddeac0e75a077b34548c65d5791f00c14799`; mockup M9 `c87ba098253a81fea008b721d204bd0715ea2d43`.
- Resultados: M9 blob `ed7b946f19eaffd140031546a530591d02b888f5`; CSS `8b3a430cf817e3928369bbc55a8eda0f81dc7f81`; mockup `1c3e853f6afeb4cd6e2c830a6c5facd9dd4cfd4c`.
- Comparación inversa exacta en los tres archivos. M9 solo añade clase a la lista; CSS añade una regla aislada; mockup sustituye clase/estilo anterior. Los cinco pasos, texto y orden permanecen idénticos.
- Pruebas: 5 li en producción y mockup; 0 IDs duplicados; CSS braces balance 0; clase definida una vez; viewport y media query presentes. No se añaden imágenes ni rutas.
- Code Review estático: 0 blocking / 0 non-blocking. Sin cambios en contenido técnico, procedimientos OEM, módulos vecinos o assets. QA navegador real pendiente.


### MAN-UX-IMG-GAPS-001 — flujo inicial de diagnóstico M8, Code Review y pruebas (2026-12-02)
- Respaldos: M8 `d25710dd172932ac0b31ee4191dd6be1df4e9213`; CSS previo a M8 `8b3a430cf817e3928369bbc55a8eda0f81dc7f81`; mockup M8 `86ef1022f7badb0a61bc1e652e52a705092c52d8`.
- Resultados: M8 `54c5362e63116ecd9832e91fe6930c6042e52c7b`; CSS `3ec0df0f1906f71b9dfeb8f7ac33a737acdb4916`; mockup `3a90a0c2bc580c8eb4ddbc8700e68853005e9623`.
- Comparación inversa exacta: M8 añade solo clase a la lista inicial; CSS amplía las tres reglas existentes para compartir estilo entre M8/M9; mockup reemplaza lista resumida de cinco pasos por los seis pasos exactos de producción y aplica estilo. El resto del mockup y la lista de reclamos permanecen intactos.
- Pruebas: 6 pasos en producción y mockup; 0 IDs duplicados; div balance M8 0; CSS braces balance 0; viewport y media query móvil presentes. Code Review estático: 0 blocking / 0 non-blocking.
- Sin cambios en tabla de fallas, reclamos, contenido técnico, relés, conexiones o assets. QA navegador real pendiente.


### Regresión estática global posterior a UX096-A — 2026-12-02
- M1–M10: div de apertura/cierre balanceados en los diez módulos; IDs duplicados 0 en todos; imágenes sin atributo alt 0 en todos.
- Conteos de imágenes: M1 1, M2 18, M3 34, M4 16, M5 32, M6 2, M7 11, M8 1, M9 1, M10 0.
- Revisión focalizada: EPC_CHECK en M3 = 1; lock/unlock en M7 = 1/1; referencia al WebP compuesto = 0; lista diagnostic-flow M8 = 6 pasos; feasibility-flow M9 = 5 pasos; CSS braces balance = 0 y selector compartido definido una vez.
- Resultado: PASS estático dentro del alcance descrito. No se ejecutó validador HTML5 completo ni QA visual de navegador.


### MAN-UX-IMG-LOCK-001 — extensión de referencias a M3/M4 (2026-12-02)
- M3 blob previo `cf730edcf6e64b3eb1be68512ab4933a6b7ee18c`; posterior `01164f22af7367038ec88d84877c3d8140f6a7e9`. Comparación inversa exacta: leyenda lock/unlock insertada bajo la figura de controles `m1_inspeccion_de_vehiculo_15.png`.
- Mockup M3 previo `9942bd4b213ba0306c6c8a728649cc9dddc3f9c7`; posterior `9ef3300ff7271484a02cf74a49802178416ff783`. Comparación inversa exacta: figcaption ampliado con la misma referencia y estilo inline.
- M4 blob previo `3d5e18f4ecc31617200b123123d01262273acf52`; posterior `572902ba01bf0504fda5e02af348e5bbb52e97de`. Comparación inversa exacta: lock y unlock añadidos solo a las dos filas correspondientes del checklist 4.4.1.
- Mockup M4 previo `6dc7b8e163a741441abf2892ae836560b9a0c9c2`; posterior `5fca4b08cbbacae84fbc2d22c4cfbf366db74342`. Comparación inversa exacta: filas y estilo de iconos alineados.
- Pruebas: 1 lock/1 unlock en M3 y M4; 0 IDs duplicados; div balance 0; CSS productivo sin cambios. Code Review estático 0 blocking / 0 non-blocking.
- No se asocian iconos a bomba/ignición sin procedimiento específico OEM; QA navegador pendiente.


### MAN-UX-IMG-LOCK-001 — regresión ampliada tras M3/M4 (2026-12-02)
- M3/M4/M7: cada módulo contiene exactamente una referencia al PNG lock y una al PNG unlock, con alt descriptivo. Contextos: leyenda del control remoto M3, filas de verificación M4, acciones de cierre/apertura M7.
- M1–M10: 120 imágenes; 0 alt ausentes; 0 IDs duplicados; div balanceados en los diez módulos.
- M7 no contiene referencia al WebP compuesto; el CSS productivo conserva la regla `.remote-control-icon`.
- La relación entre apertura de seguros y alimentación de bomba/ignición se mantiene específica por modelo y requiere evidencia OEM; no se generaliza.


### MAN-UX-PARTV-IMG-006E — reconciliación de matriz Parte V (2026-12-02)
- Se detectó una divergencia documental: image14 figuraba como pendiente pese a estar integrada en M7 como `assets/images/m7_testigo_motor.webp` en MAN-UX-PARTV-IMG-006C.
- image13 aparecía descrita como extracción compuesta; la aclaración del usuario y el registro MAN-UX-IMG-LOCK-001 confirman que esa lámina es errónea y que los iconos individuales lock/unlock son los recursos correctos.
- Se actualiza la matriz para marcar image13 compuesta como excluida e image14 como integrada. No se altera el DOCX fuente ni se modifican módulos, estilos o assets.
- Los cuatro QR están insertados como reproductores, pero reproducción/disponibilidad y restricciones de inserción no están verificadas en navegador real. Se mantiene el pendiente.
- El resto de figuras eléctricas, fusileras, BCM y motocicletas continúa sujeto a identificación exacta, revisión OEM/técnica y derechos. La actualización no autoriza su publicación.
- **Respaldo:** matriz original blob `99617afbdb2034d50403377a183c097d451a2657`. **Plan:** `Plan_implementacion_UX103.md`.
- **Resultado:** corrección documental puntual; QA visual responsive permanece pendiente.


### MAN-UX104 — auditoría para habilitar Chromium en QA visual (2026-12-02)
- HEAD auditado: `42c22eb1ef7d82b24b1dca24c6af222e51983e30`, rama `redesign/manual-ux-2026-11-30`.
- Confirmados diez mockups M1–M10 en `documentos/gestion/mockups/`; revisión estática global previa consta en `Plan_QA_visual_UX101.md`.
- Workflow existente `.github/workflows/extraccion-fuentes.yml` confirma Actions disponible; no existe workflow Playwright ni package.json raíz.
- Riesgo: embeds/recursos externos; se registran errores de consola, se separan fallos locales y externos; recursos locales fallidos sí bloquean.
- No se requieren cambios productivos para habilitar Chromium. La limitación de «entorno autorizado» era demasiado restrictiva: Actions puede provisionar el navegador.


### MAN-UX104 — resultados reales de Chromium, ronda 1 (2026-12-02)
- Run GitHub Actions `47004581380`, Chromium headless instalado y ejecutado con Playwright; job terminó tras las 40 combinaciones M1–M10 × 4 viewports.
- Artefacto `qa-visual-manual-1`, ID `15670963673`, contiene 40 PNG y reportes JSON/Markdown; artefacto descargado e inspeccionado.
- Incidencias: M5 overflow horizontal a 360 y 390 (documento 937 px) y 768 (951 px). Las otras 37 combinaciones sin overflow. 0 imágenes rotas, 0 alt ausentes y 0 errores JS.
- Captura 360 px muestra el contenido M5 reducido por un elemento de ancho intrínseco dentro de `.tool .media`; la regla CSS anterior solo cubría `.tool-media img` y `.safety img`.
- Corrección M5 en mockup: limitar `.tool .media img` al ancho disponible y conservar proporción. No tocar módulo productivo ni contenido.
- Ronda 2 pendiente; la primera ejecución no es PASS.


### MAN-UX105 — instrumentación de QA de navegación (2026-12-02)
- Inspección directa de `index.html`, `assets/js/navigation.js` y `assets/js/main.js`.
- La portada construye el índice dinámicamente mediante fetch de M1–M10; el menú implementa aria-expanded/aria-hidden, foco inicial, Escape, envoltura Tab/Shift+Tab y cierre con restauración de foco.
- Se implementa smoke test Chromium independiente del visual: carga del TOC, enlaces profundos, expansión de acordeón, aria-current, retorno al índice y foco/teclado en móvil.
- No se cambia lógica productiva; cualquier defecto se documentará con evidencia antes de corregir.


### MAN-UX105 — corrección del harness de navegación (2026-12-02)
- Primera ejecución run `47005115410`: instalación y carga correctas, pero el script falló al tratar un nodo DOM devuelto por `page.evaluate()` como un objeto Element; Playwright serializa los nodos y no expone métodos DOM al proceso Node.
- Se corrige el harness para evaluar `aria-expanded` y `display` dentro del navegador y devolver booleanos. No es un defecto confirmado del manual.
- Repetir ejecución antes de valorar resultados de navegación.


### MAN-UX105 — segundo ajuste del harness (2026-12-02)
- Run `47005343455`: el flujo móvil, TOC, foco, Escape, Tab/Shift+Tab y enlace profundo M1 avanzaron hasta la comprobación de acceso directo M3. El script volvió a fallar por el mismo patrón de serialización DOM, ahora en M3.
- Se sustituye la devolución de nodos DOM por estados booleanos calculados dentro del navegador. La ejecución anterior no confirma un fallo funcional del manual.
- Repetir y revisar informe completo antes de emitir conclusión sobre navegación.


### MAN-UX104 — cierre de QA responsive automatizada (2026-12-03)
- Run `47005493436` SUCCESS; 40/40 combinaciones M1–M10 × 360/390/768/1366 px aprobadas con Chromium. 0 overflow, 0 imágenes rotas, 0 alt ausentes, 0 errores JS, 0 HTTP/recursos locales fallidos.
- La primera ejecución run `47004581380` detectó 3 overflow M5; se corrigió el CSS del mockup y se verificó PASS en runs `47004977577` y `47005493436`.
- Artefacto final `qa-visual-manual-5` ID `15672181056`. M5 móvil inspeccionado visualmente tras corrección.
- UX104 queda cerrada para QA responsive automatizada de mockups. No incluye lector de pantalla ni revisión manual WCAG.


### MAN-UX105 — QA de navegación/teclado (2026-12-03)
- Run `47005493436`, job Chromium navegación SUCCESS: **21/21 checks PASS**.
- TOC 10 módulos / 60 enlaces; carga sin avisos; menú móvil ARIA; foco inicial; Tab/Shift+Tab; Escape/restauración; enlaces profundos M1/M3; acordeón abierto; aria-current; retorno al índice; 0 excepciones JS en 360 y 1366 px.
- Artefacto `qa-navigation-manual-5` ID `15671821388` con capturas e informe.
- Dos ejecuciones previas fallaron únicamente por serialización incorrecta de nodos DOM en el harness; corregido sin modificar la aplicación. La ejecución final completa pasó.
- MAN-UX105 queda cerrada para los controles automatizados descritos. Lector de pantalla y evaluación WCAG siguen pendientes manualmente.


### MAN-UX-IMG-FLOW-003 — prueba de navegador real de figura/leyenda en M5
- La matriz general M1–M10 cubre mockups; para cerrar la única regla productiva afectada se añade prueba específica a `modulos/modulo5.html`.
- Se inspecciona el SVG `m5_multimetro_digital.svg` y su leyenda en cursiva en tres viewports; se comprueba clase contextual, adyacencia, orden vertical, float, carga y overflow.
- La prueba se integra al mismo workflow Chromium y conserva capturas diferenciadas del módulo productivo. Pendiente ejecución.


### MAN-UX-IMG-FLOW-003 — ajuste del criterio de aceptación del test (2026-12-03)
- Run `47005956821` ejecutó 43 comprobaciones; las 40 de mockups pasaron y las tres pruebas de M5 productivo detectaron que el SVG se clasifica como `figure-block-horizontal` por su relación de aspecto.
- El test inicial exigía solo `figure-block-context`, condición demasiado restrictiva: la figura horizontal también permanece en bloque, con float `none`, y su leyenda sigue inmediatamente debajo. Las métricas confirmaron caption adyacente/debajo, SVG cargado y sin overflow a 360/768/1366 px.
- Se corrige el criterio automatizado para aceptar `figure-block-context` o `figure-block-horizontal`, manteniendo como bloqueantes la leyenda fuera de posición, float distinto de none, imagen sin carga, overflow y errores JS.
- No se modifica la aplicación ni el algoritmo de distribución; nueva ejecución pendiente.


### MAN-UX-IMG-FLOW-003 — cierre tras Chromium real (2026-12-03)
- Run `47006495244` SUCCESS. Suite responsive: 43/43 PASS (40 mockups + 3 pruebas del M5 productivo).
- `m5_multimetro_digital.svg`: cargado en 360/768/1366 px; clase `figure-block-horizontal`, float none; párrafo de leyenda inmediato debajo; sin overflow ni errores JS.
- Captura móvil 360 px inspeccionada visualmente: la ilustración y su leyenda aparecen consecutivas y legibles. Artefacto `qa-visual-manual-9`, ID `15671372944`.
- El test admite `figure-block-context` o `figure-block-horizontal`; ambos son layouts de bloque. No se cambia la aplicación.
- Tarea MAN-UX-IMG-FLOW-003 cerrada dentro del alcance probado. Lector de pantalla y WCAG siguen fuera de este cierre.


### MAN-UX105 — ampliación de cobertura de navegación
- El smoke test pasa de enlaces profundos M1/M3 a M1–M10, con validación de HTTP, hash, expansión ARIA y panel visible.
- Añadidas pruebas de teclado Enter/Space en acordeón M1 y click de retorno al índice. Se conserva el alcance de lector de pantalla como pendiente manual.


### MAN-UX105 — cierre ampliado de QA navegación/teclado (2026-12-03)
- Run `47007025735` SUCCESS: **45/45 checks PASS**.
- TOC 10 módulos/60 enlaces sin avisos; menú móvil ARIA, foco inicial, Tab/Shift+Tab y Escape; M1 Enter/Space y retorno real al índice; enlaces profundos M1–M10 10/10 HTTP 200 con hash y acordeón expandido; 0 excepciones JS.
- Artefacto `qa-navigation-manual-10`, ID `15671498014`, con 10 capturas deep-link y reportes.
- MAN-UX105 cerrada en el alcance automatizado. Lector de pantalla/WCAG permanece pendiente manualmente.


### MAN-UX106 — instrumentación axe-core
- Se crea una auditoría automatizada en Chromium de portada y módulos M1–M10 en móvil/escritorio, expandiendo acordeones para escanear contenido.
- Se registran reglas WCAG A/AA, best-practice, impacto, nodos afectados e incomplete; las críticas/serias bloquean, las restantes requieren triage.
- No se realizan cambios de aplicación antes de revisar evidencia. Lector de pantalla manual permanece necesario.


### MAN-UX106 — primer barrido axe-core y corrección M6 (2026-12-03)
- Run `47007561701`: axe-core completó 22 escaneos (index + M1–M10 × 390/1366 px). Sin violaciones críticas/serias confirmadas. Se detectó una violación moderada `heading-order` en M6 a ambos viewports: el primer h3 de 6.6 y 6.7 saltaba desde h1 sin h2.
- M6 corregido: «Preparación y localización» y «Evaluación inicial» pasan a h2 con clase visual aislada que conserva el tamaño de h3; los subtítulos siguientes permanecen h3. Texto y orden sin cambios.
- El reporte inicial marcó `color-contrast` y `frame-tested` como incomplete en algunas páginas móviles/embeds. Se amplía el script para registrar nodos/targets y poder triagear esas comprobaciones; incomplete no se considera PASS.
- Sin cambios de procedimiento técnico, cableado ni contenido.


### MAN-UX106 — resultados axe-core y corrección M6 (2026-12-03)
- Run `47008111448`: 22 escaneos; sin violaciones críticas/serias; una moderada `heading-order` M6. Corregidos los primeros subtítulos de 6.6 y 6.7 a h2 con tamaño visual conservado.
- Run `47008019213`: 22 escaneos posteriores; 0 violaciones confirmadas en index y M1–M10 en 390/1366 px. La regla heading-order de M6 desapareció.
- `color-contrast` incompleto en M5/M7/M9/M10 móvil por fondo indeterminado debido a superposición; `frame-tested` incompleto para cuatro iframes YouTube M7 por contenido cross-origin. No se clasifican como fallos confirmados.
- Se añade retorno al top antes de axe y verificación explícita de títulos de iframes; pendiente repetir.


### MAN-UX106 — resultado axe-core tras corrección M6 (2026-12-03)
- Run `47008489517` SUCCESS; 22 escaneos index/M1–M10 × 390/1366 px; 0 violaciones axe confirmadas en todos los impactos.
- La violación moderada `heading-order` M6 desapareció al elevar a h2 las primeras subsecciones 6.6/6.7, con tamaño visual preservado mediante clase CSS específica.
- Los incomplete de contraste M5/M7/M9 desaparecen al devolver el scroll al inicio antes de axe. M10 móvil conserva incomplete en cuatro celdas de la tabla; estilos declarados calculan 14.82:1 para texto y 13.57:1 para encabezado, pero requiere verificación renderizada manual.
- M7 conserva `frame-tested` incomplete en cuatro iframes YouTube; los cuatro tienen title descriptivo/no vacío, pero el contenido cross-origin requiere revisión manual.
- Artefacto `qa-accessibility-manual-15`, ID `15673022955`. La auditoría queda en REVIEW; no es certificación WCAG ni reemplaza lector de pantalla.


### MAN-UX107 — instrumentación de responsive de módulos productivos
- Se añade a la suite Chromium una pasada completa sobre M1–M10 productivos a 390/1366 px, con acordeones expandidos e imágenes decodificadas.
- Se validan desbordamientos, recursos, alt ausente, estado de acordeones y errores JS. Alt vacío se acepta para iconos decorativos.
- No se alteran módulos en esta fase; implementar únicamente si la ejecución revela un defecto verificable.


### MAN-UX107 — cierre de QA responsive de producción M1–M10 (2026-12-03)
- Run `47009179316` SUCCESS; suite ampliada 63/63 PASS: 40 mockups, 3 pruebas M5 productivo y 20 módulos productivos.
- M1–M10 producción a 390/1366 px, acordeones expandidos: 0 overflow, 0 imágenes rotas, 0 alt ausentes, 0 excepciones JS, 0 fallos locales. Alt vacío de iconos decorativos permitido.
- Artefacto `qa-visual-manual-16`, ID `15673493511`, con 63 capturas/reportes.
- MAN-UX107 cerrada para responsive automatizado; revisión humana/lector de pantalla sigue separada.


### MAN-UX108 — instrumentación de dimensiones de imágenes
- Se añaden mediciones Chromium para validar altura 260px de figuras estándar, excepciones auto de formularios/infografías, warning-icon 34×34 y remote-control-icon 24px.
- Las mediciones se realizan en los diez módulos productivos a 390/1366 px con acordeones abiertos. No se altera CSS antes de revisar métricas.


### MAN-UX-IMG-HEIGHT-002 — defecto detectado en iconos inline M3 (2026-12-03)
- Run `47010051794`: 20 escaneos productivos M1–M10 a 390/1366. Alturas estándar 260 px y warning icons 34×34 correctos; solo fallaron dos `remote-control-icon` en M3, renderizados 203×260 px.
- Causa: `.img-container img` tiene mayor especificidad que `.remote-control-icon`; los iconos lock/unlock inline dentro del contenedor heredan altura 260px.
- Corrección: regla específica `.img-container img.remote-control-icon` restituye inline-block, height/max-width 24px, alineación y márgenes compactos. Se excluyen iconos remotos/advertencia de la métrica de altura editorial estándar.
- Repetir QA completa antes de cerrar.


### MAN-UX-IMG-HEIGHT-002 / MAN-UX108 — cierre dimensional (2026-12-03)
- Run `47010605291` SUCCESS; suite 63/63 PASS.
- Imágenes editoriales estándar M1–M10: 260 px, object-fit contain; excepciones de formularios/infografías mantienen auto.
- Warning icons: 34×34. Lock/unlock inline M3: 20×24, corregidos con selector específico `.img-container img.remote-control-icon` tras detectar cascada de `.img-container img`.
- 0 discrepancias, overflow, imágenes rotas, alt ausentes, errores JS o fallos locales. Artefacto `qa-visual-manual-18`, ID `15675376137`.
- Tareas MAN-UX108 y MAN-UX-IMG-HEIGHT-002 cerradas en el alcance medido.


## MAN-UX109 — auditoría inicial de búsqueda en panel lateral (2026-12-02)

- **Requisito:** barra de búsqueda en la parte superior del panel lateral, solicitada para el manual.
- **Archivos revisados:** index.html, assets/js/navigation.js, assets/js/main.js, assets/css/style.css; inventario de módulos M1–M10 y estructura de navegación.
- **Hallazgo A — ubicación:** index.html contiene #manual-sidebar; la introducción y el encabezado «Tabla de contenido» preceden a #manual-toc. No hay campo de búsqueda en la estructura observada.
- **Hallazgo B — generación:** assets/js/navigation.js crea dinámicamente diez grupos y carga encabezados/acordeones mediante fetch/DOMParser; M3 también incorpora subtemas con data-toc-label.
- **Hallazgo C — responsive:** assets/css/style.css muestra el panel como drawer fijo en móvil (≤850px) y como columna sticky en escritorio (≥851px). El control debe caber en ambos estados sin overflow.
- **Hallazgo D — accesibilidad:** la navegación actual gestiona aria-expanded, aria-hidden, foco inicial/restauración, ciclo Tab y Escape. El nuevo control debe integrarse en el orden de foco y no romper el ciclo.
- **Dependencias/riesgos:** carga asíncrona de los diez módulos, rutas relativas portada/módulo, deep links, expansión de acordeones, estado de carga/error del TOC y rendimiento en móvil.
- **Estado:** auditoría inicial, no exhaustiva. No se modificó código. Antes de implementar se completará el análisis línea por línea de los diez módulos y se definirá búsqueda por título/tema frente a texto completo.
- **Respaldo:** los blobs de origen están preservados en el historial del commit de inicio; respaldos específicos de código se registrarán antes de la fase de implementación.


## MAN-UX106 — triage manual de elementos incomplete (2026-12-02)

- **Artefacto revisado:** GitHub Actions run 47008489517, artefacto 15673022955 (`qa-accessibility-manual-15`); SHA-256 del ZIP `10f9016c5395c0eeeaf0c2858a3c35cbe23bdc02df550de55e639ee4b264b7e5`.
- **M10 / color-contrast:** axe-core dejó cuatro celdas de la tabla como incomplete porque no pudo determinar el fondo al detectar superposición/scroll horizontal. La inspección del CSS productivo confirma texto heredado `#25282b` sobre superficie blanca `#ffffff`; relación calculada 14.82:1, superior a WCAG AA para texto normal. Los encabezados `#202326` sobre `#eceeef` dan 13.57:1. La captura M10-390 del artefacto muestra la tabla dentro de su contenedor desplazable, sin evidencia visual de texto superpuesto. Se considera **triage resuelto por estilos declarados y captura**, no certificación completa de contraste renderizado.
- **M7 / frame-tested:** cuatro iframes de YouTube tienen títulos descriptivos y no vacíos: identificación de líneas/Sleep Mode, bomba de combustible (método tradicional), bomba de combustible (método tipo ignición) y métodos de apagado en motocicletas. Los cuatro usan youtube-nocookie.com. axe-core no puede auditar su documento interno por ser cross-origin; no se afirma revisión de subtítulos, controles, contenido audiovisual ni accesibilidad del reproductor.
- **Resultado automatizado:** 22/22 escaneos HTTP 200, 0 violaciones axe-core, 0 errores JS; M7 conserva 1 regla incomplete por viewport y M10 móvil 1 regla incomplete con cuatro nodos. El estado global permanece REVIEW.
- **Pendiente:** revisar manualmente reproductores y subtítulos; probar con lector de pantalla real (NVDA/VoiceOver/TalkBack) y teclado. No hay evidencia para cerrar estos puntos desde el artefacto automatizado.
- **Decisión:** no modificar CSS ni HTML; no hay violación confirmada que justifique un cambio de producto. Continuar con la validación manual cuando exista entorno de lector de pantalla y revisión de medios.


### MAN-UX109 — auditoría estructural ampliada M1–M10 (2026-12-02)

- Se inspeccionan los diez HTML productivos y la navegación compartida.
- **Consistencia del panel:** M1–M10 contienen un único #manual-sidebar y #manual-toc, con el mismo botón #manual-nav-toggle y aria-controls correspondiente. En la portada index.html el panel es #manual-sidebar.portal-sidebar, con introducción y TOC.
- **Estructura de módulos:** los diez HTML contienen botones .accordion con panel .panel adyacente. navigation.js asigna IDs sintéticos tema-mN-i a cada botón al construir el TOC; por ello los resultados pueden navegar al inicio del acordeón sin editar los diez HTML.
- **Subsecciones:** M3 tiene encabezados h2/h3/h4 con ID y data-toc-label; los demás módulos tienen encabezados internos de varios niveles, pero no todos disponen de ID. La primera versión puede dirigir al acordeón contenedor sin crear anchors nuevos.
- **Carga:** navigation.js carga los módulos restantes mediante fetch + DOMParser y construye el índice con Promise.all. Desde index usa rutas modulos/moduloN.html; desde un módulo usa moduloN.html. Los resultados deben reutilizar esta diferencia de rutas.
- **Accesibilidad:** el foco inicial del drawer actualmente se envía al primer enlace; el ciclo Tab/Shift+Tab no incluye input. La integración de búsqueda exige que el input sea primer control enfocable y que el ciclo incluya inputs, sin alterar Escape ni restauración de foco.
- **CSS:** style.css centraliza el layout del sidebar (280px en escritorio, drawer hasta 340/360px en móvil) y breakpoints 850/700px. El buscador debe ocupar ancho disponible, permitir min-width:0 y no ampliar el panel.
- **Scripts QA:** scripts/qa/navigation-manual.cjs ya prueba el índice, foco, teclado, deep links M1–M10 y errores JS; se ampliará con coincidencias, resultados vacíos, navegación desde resultados y teclado.
- **Investigación externa:** no se dispone de una herramienta de búsqueda web general en esta sesión. Se registra la limitación y no se atribuyen fuentes externas ni recomendaciones no verificadas. La solución se basará en la arquitectura estática existente y pruebas automatizadas.
- **Decisión de diseño propuesta:** búsqueda local de texto completo del contenido de módulos, organizada por acordeón; cada resultado muestra módulo/sección y un fragmento, y navega al acordeón que contiene la coincidencia. Los detalles finales se validarán en implementación y QA.
- **Riesgos restantes:** contenido fuera de acordeones (p. ej. introducción M1), carga fallida parcial, coincidencias múltiples, normalización de tildes, consulta vacía, resultados limitados y foco en drawer.
- **Sin cambios de código en esta auditoría.**


## MAN-UX109 — respaldo e implementación inicial (2026-12-02)

- Antes de modificar se preservan los blobs originales exactos: navigation.js `7b957f4602792be39a7fc58cb56101daa70f6ae3`; style.css `9ebd45672f0674e2f9db372f644449d23376e031`; navigation-manual.cjs `6a049aa5a5fc848fe73fd2d1a4e938e7c3729f5d`.
- Cambios limitados a los tres archivos: formulario/resultados de búsqueda inyectados en sidebar, índice de texto por panel, CSS específico y pruebas de navegación.
- No se modifican index.html, módulos M1–M10, contenido técnico, assets ni flujos de acordeones.
- Revisión pendiente de la comparación inversa y ejecución de Chromium; no declarar PASS antes de Actions.


### MAN-UX109 — revisión del primer run Chromium (2026-12-02)
- Run 47012765030: job navegación falla con browser.newPage: Target page, context or browser has been closed en la línea 92 del harness. La nueva prueba se había insertado después de finally { await browser.close(); }.
- Causa raíz: orden incorrecto del script de prueba; no se atribuye a la aplicación.
- Corrección: mover la prueba de navegación por búsqueda antes del cierre del navegador. Se aprovecha para indexar el título de cada módulo y centrar el fragmento en la coincidencia.
- Responsive y axe-core aún estaban ejecutándose en el momento de la revisión; resultado pendiente.


### MAN-UX109 — resultados Chromium run 47013127136
- Navegación/búsqueda/teclado 52/52 PASS. Búsqueda sin tildes devuelve tres resultados en M2/M4; deep link desde portada llega a M2 y expande acordeón.
- Responsive 63/63 PASS: cero incidencias automatizadas en páginas productivas/mockups de la matriz.
- axe-core: 0 violaciones confirmadas; M7 frame-tested y M10 color-contrast incomplete siguen como limitaciones de revisión previa, no hallazgos nuevos de búsqueda.
- Pages build/deploy SUCCESS.
- Captura desktop `index-1366.png` inspeccionada y buscador correctamente situado. Pendiente screenshot focal del drawer móvil con resultados.


## MAN-UX109 — cierre y verificación final (2026-12-02)

- Commit de implementación: `e3cc3ad1a2c21a028ea0e0c209e62e308ca645d9`; corrección de harness: `e75b2e0bada08a85b56fc9041a2f6643424142a6`; verificación focal móvil: `9b800286bd42a8fcb078e0d28f7062989e99ee7a`.
- Run final 47013527856: SUCCESS. Navegación 53/53 PASS; responsive 63/63 PASS; axe-core 22 escaneos, 0 violaciones; Pages build/deploy SUCCESS.
- Captura desktop `index-1366.png` y móvil `search-open-390.png` inspeccionadas. En móvil se confirma campo y resultados dentro del drawer, tres resultados y cero overflow.
- Búsqueda “microfono”: tres resultados en M2/M4 sin tilde. El clic desde portada navega a M2, conserva hash y expande el acordeón.
- Cierre aprobado para MAN-UX109. No quedan modificaciones funcionales pendientes.
- Nota de accesibilidad: axe-core conserva estado REVIEW por incomplete previos de M7 (reproductores cross-origin) y M10 (tabla móvil); no son violaciones nuevas del buscador. Continuar MAN-UX106 para evaluación manual.


## Consolidación de tareas QA — run 47013527856 (2026-12-02)

- Run SUCCESS: navegación 53/53, responsive 63/63, axe-core 22 escaneos con 0 violaciones confirmadas, Pages build/deploy SUCCESS.
- Matriz visual: 40 mockups M1–M10 en 4 viewports, 3 pruebas figura/leyenda M5, 20 páginas productivas M1–M10 en 390/1366 px.
- M2/M4: ambos mockups incluidos en la matriz; cero incidencias.
- Producción M3: dos iconos remotos lock/unlock 20×24 px; tres iconos de advertencia 34×34 px; cero discrepancias.
- Producción M7: dos iconos remotos lock/unlock 20×24 px; un icono de advertencia 34×34 px; cero discrepancias. Captura `production-module-m7-390.png` inspeccionada; el contenido inline se mantiene ordenado.
- Diez módulos: cero overflow, imágenes rotas, alt ausentes, discrepancias de tamaño editorial, errores JS o fallos de recursos locales en la matriz.
- Se cierran MAN-UX104/105/107/108 y MAN-UX-HEIGHT-002 en su alcance automatizado; MAN-UX-IMG-074 queda validada visualmente en su alcance.
- MAN-UX106/UX101 y MAN-UX-EDITORIAL-001 conservan solo las pruebas manuales de lector de pantalla/reproductores; no cerrar accesibilidad integral.


## MAN-UX110–MAN-UX117 — auditoría inicial editorial y visual (2026-12-03)

**HEAD auditado:** `86ad6b2a5861f49e6869ae47b8916d2e01c3da8c` — rama `redesign/manual-ux-2026-11-30`.  
**Alcance:** M3/M7, CSS global, algoritmo de distribución de imágenes, navegación al final de módulos, gestión de fuentes Word y registro previo UX101.

### Hallazgos confirmados
1. **EPC sobredimensionado — P1.** `modulos/modulo3.html` líneas 286–296: `EPC_CHECK.png` se presenta en un `.img-container` genérico. El asset mide 1280×520 (relación 2.46:1) y la regla global de `assets/css/style.css` asigna 260 px de alto a imágenes dentro de `.img-container`. No existe excepción de tamaño específica para EPC. Resultado: puede ocupar unos 640 px de ancho en su relación natural y destaca desproporcionadamente frente a los demás testigos.
2. **Secuencia de preparación/encendido fragmentada — P0.** M3 líneas 224–252: texto de preparación seguido por tres figuras sueltas; el procedimiento de encendido separa cada `<ol>` y coloca las figuras en contenedores independientes, sin encapsularlas dentro del `<li>` al que corresponden. La lectura depende de proximidad visual y puede percibirse como galerías.
3. **Algoritmo de imágenes no semántico — P0.** `assets/js/image-layout.js` líneas 1–82 agrupa contenedores de imagen adyacentes en `.image-sequence`; no conoce pasos, captions ni relación semántica. Para figuras aisladas alterna floats solo si existen párrafos antes y después; no detecta `li` ni el contenido del paso. Dependencia directa para MAN-UX110/111/117.
4. **Lock/Unlock con fondo añadido — P1.** `assets/css/style.css` regla base `.remote-control-icon` y override `.img-container img.remote-control-icon`: `background:#3f454b`, `padding:2px` y `border-radius:3px`. M3/M7 usan los PNG individuales inline. La presentación CSS añade un fondo que no forma parte del archivo.
5. **Títulos y retorno — P1.** M3 línea 34 usa «Flujo de Trabajo Profesional»; M3 línea 383 «↑ Volver al inicio del módulo». Otros módulos tienen retorno inconsistente o ausente. Revisar diez módulos antes de normalizar.
6. **Navegación secuencial ausente/inconsistente — P1.** No se observa un componente compartido anterior/siguiente al final de los módulos. M1, M2, M3, M9 y M10 muestran distintas formas de retorno; M4–M8 no muestran un control equivalente al final del HTML inspeccionado. Confirmar la estructura completa de cada archivo durante la auditoría de MAN-UX113.
7. **Párrafos justificados y figuras — P1.** CSS global `.text-block{text-align:justify}`; títulos h1–h4 tienen color/line-height pero no regla explícita de alineación. El script de imágenes solo flota imágenes cuadradas con párrafos antes/después; cuando el grupo contiene varios contenedores consecutivos crea una fila flex. Esto no cubre bien imágenes junto a pasos `li` ni asegura buena justificación en columnas estrechas.
8. **Orden de trabajo/formulario — P0.** M3 líneas 180–184 usa clases específicas para `m3_procedimiento_recepcion_vehiculo.webp` y `m3_formato_orden_trabajo_recepcion.webp`; la regla CSS permite máximos distintos (680 px y 760 px respectivamente). Debe medirse la primera en navegador y unificarse el tamaño visible solicitado.
9. **Paridad Word/HTML — P0.** Existen siete DOCX fuente (Partes I–VII) y un PDF compilado. El workflow `.github/workflows/extraccion-fuentes.yml` extrae texto, tablas, medios y contexto de párrafo. Las matrices existentes trazan medios, pero no demuestran paridad completa de todos los párrafos/listas/tablas. Se necesita matriz de contenido sección por sección; no reintroducir material inseguro o específico de modelo sin validar.
10. **BMW/EPC — P1, pendiente técnico.** La nota EPC actual está en M3 junto a testigos de tablero. El usuario propone relacionarla con BMW y Check Engine; no hay evidencia OEM disponible en esta auditoría que confirme esa nomenclatura para BMW. No publicar esa afirmación hasta verificar modelo/año y documentación del fabricante; puede tratarse de un testigo distinto como EML.
11. **Infografías pequeñas/fuera de contexto — P0.** Los registros previos MAN-UX-EDITORIAL-001 y matrices de imágenes describen cobertura estática de 99/99 imágenes informativas, pero la cobertura estática no prueba legibilidad, tamaño ni correspondencia contextual. Requiere inspección visual completa, no solo contar etiquetas o medir altura.
12. **Restricción de investigación externa.** Se revisaron las normas, README, código, scripts y matrices del repositorio. No hay herramienta web externa habilitada en esta sesión; las fuentes OEM y referencias externas se registran como pendientes, sin inventar citas.

### Archivos y dependencias
- `modulos/modulo3.html`: líneas 34–35, 180–184, 224–252, 286–296, 380–385.
- `modulos/modulo7.html`: líneas 218–229, 317–320 y estructura final de contenido.
- `assets/css/style.css`: reglas globales de imagen (incluida altura 260 px), `.remote-control-icon`, floats, `.image-sequence`, excepciones de M3 y media queries.
- `assets/js/image-layout.js`: agrupación de contenedores y decisión float/bloque.
- `assets/js/navigation.js`: panel/TOC compartidos; no contiene todavía navegación secuencial entre módulos.
- `scripts/qa/visual-manual.cjs`, `scripts/qa/navigation-manual.cjs`: harnesses de Chromium ampliables para tamaños, asociación de figuras y navegación.
- `documentos/fuentes/Manual Borrador_parte I.docx`–`VII.docx` y `scripts/mapear_imagenes_docx.py`: fuentes y extracción.
- `documentos/gestion/Plan_QA_visual_UX101.md`, `IMAGENES_FALTANTES_MODULOS.md`, matrices de imágenes: evidencia previa parcial.

### Riesgos
- Cambiar altura global puede descomponer figuras ya validadas (M3/M5/M7); preferir clases específicas por función.
- Reubicar figuras dentro de listas puede afectar estructura semántica, sangría y accesibilidad; conservar listas y usar figuras con caption o flex de paso.
- Dividir infografías compuestas puede eliminar contexto, leyendas o advertencias; solo recortar con paneles visualmente independientes y comparación con fuente.
- Quitar fondo CSS de iconos requiere confirmar que el pictograma se distingue sobre la superficie real y que el PNG conserva alpha.
- Añadir navegación debe respetar rutas relativas y límites M1/M10; no crear enlaces circulares por defecto.
- Recortar títulos no debe modificar IDs/hash, labels TOC ni significado técnico.
- La comparación DOCX/HTML debe evitar volver a incorporar procedimientos que auditorías anteriores bloquearon por seguridad/OEM/derechos.

### Respaldo de auditoría
Blobs originales en HEAD `86ad6b2a5861f49e6869ae47b8916d2e01c3da8c` disponibles en Git para `assets/css/style.css`, `modulos/modulo3.html`, `modulos/modulo7.html`, `assets/js/image-layout.js` y `assets/js/navigation.js`; se registrarán hashes exactos en el checkpoint antes de cada cambio. No se modificó código en esta fase.


### MAN-UX110/111 — cambio controlado M3 (2026-12-03)
- Respaldos exactos previos a la edición: `modulos/modulo3.html` blob `01164f22af7367038ec88d84877c3d8140f6a7e9`; `assets/css/style.css` blob `dbc4b97219c5247c99c1b913650d36121c5710ec`; `scripts/qa/visual-manual.cjs` blob `b4ce6953c539718160d9dd18763076464cba4d34`.
- Se cambian solo los bloques de preparación/encendido M3 y la escala de imágenes asociada a formulario/procedimiento/EPC; se amplía el harness visual.
- Las figuras de cada paso quedan anidadas en su `li`, evitando que `image-layout.js` las agrupe como galería de contenedores hermanos.
- Se conserva el contenido de seguridad de preparación; la instrucción se ordena en acciones con medios vinculados. No se alteran procedimientos eléctricos ni instrucciones OEM.
- Code Review previo al workflow: el selector QA espera 5 pasos y verifica la secuencia de 7 imágenes; las rutas coinciden con los assets presentes en el árbol. El CSS es específico de las clases nuevas, sin alterar la regla global de 260 px.
- Comparación con respaldo: el diff esperado se limita al bloque de preparación/encendido, clase EPC, límites de formulario/procedimiento, reglas nuevas de pasos y aserciones QA.
- Pendiente de confirmar mediante Chromium: dimensiones renderizadas y ausencia de overflow en 390/1366 px.


### MAN-UX112 — corrección de PNG transparentes (2026-12-03)
- Respaldo exacto CSS antes del cambio: `45e781867c0aec2d9f73214fcaaad17c831d0ce1`; harness: `a1c13fdff9553297c956f25a99082a2ece73c6cb`.
- Se eliminan `background:#3f454b`, `padding:2px` y `border-radius:3px` tanto de la regla base como del override específico en `.img-container`. Se fijan valores transparent/0 para evitar herencia.
- No se modifican los dos PNG ni el texto de M3/M7. La prueba automatizada ahora falla si detecta fondo opaco, padding o radio aplicado.
- Pendiente inspección visual en capturas de M3/M7 y PASS del workflow.


### Revisión de diff MAN-UX110/111 — ajuste preventivo
- Code Review detectó una regla posterior que mantenía `max-height:1100px` para el formulario, aunque el bloque inicial se había normalizado. Se corrige a `min(82vh,900px)`.
- Se amplía la aserción para comparar ambos límites calculados. No hubo cambios adicionales de contenido.


### MAN-UX113 — implementación de navegación entre módulos (2026-12-03)
- Respaldo exacto: `assets/js/navigation.js` blob `f640dcc5d44ecdd8afb43e557f358ddec1c87acd`; CSS `2ae8d12962b20dfe66cb7e50fab742498eddba49`; QA `feb98bb0a972278659bde7c4f08a9b6bd8a0323b`.
- La navegación se construye dinámicamente solo cuando `currentModule > 0`, se añade al final de `main` y reemplaza todos los bloques legacy `.back-to-top`.
- Los destinos se calculan por número de módulo; M1 y M10 no generan enlaces a módulos inexistentes ni ciclos.
- Se amplía QA para validar labels, hrefs, ubicación semántica y click M5→M6→M5.
- Pendiente workflow, capturas móviles y Code Review final.


### MAN-UX110/111 — triage de QA visual run 47021246910
- Fallos: M3/390 una imagen no estándar contabilizada como imagen editorial de 260px (EPC); M3/390 límites CSS calculados distintos entre procedimiento/formulario; M3/1366 mismo desajuste del test por clase EPC.
- Capturas M3/390 y M3/1366 inspeccionadas. La nueva secuencia mantiene las imágenes dentro de cada paso y sin overflow visual observado.
- Corrección limitada al selector de excepción del harness y a reglas finales compartidas para las dos infografías. No se debilitan los criterios; se alinea el CSS y se conserva la medición.
- Repetición Chromium pendiente.


### MAN-UX112/113 — resultados de verificación final (2026-12-03)
- Run 47021804830: QA visual 63/63 PASS; navegación/teclado 105/105 PASS; axe-core 22 escaneos, 0 violaciones confirmadas; Pages build/deploy SUCCESS.
- Lock/Unlock: todos los controles de estilo calculado pasan (24px, fondo transparente, padding 0, radio 0).
- Navegación: barra al final de main en M1–M10; anterior/siguiente correcto, retorno «Volver al inicio»; M5→M6→M5 PASS; no quedan bloques legacy.
- Capturas M3/390 y M3/1366 inspeccionadas: imágenes vinculadas a los pasos, EPC reducido, barra de navegación al final con distribución responsive correcta.
- MAN-UX112 y MAN-UX113 cerradas.


### MAN-UX112/113 — resultados de verificación final (2026-12-03)
- Run 47021804830: QA visual 63/63 PASS; navegación/teclado 105/105 PASS; axe-core 22 escaneos, 0 violaciones confirmadas; Pages build/deploy SUCCESS.
- Lock/Unlock: 24px, fondo transparente, padding 0, radio 0. PNG originales intactos.
- Navegación: barra al final de main en M1–M10; labels/hrefs correctos; M5→M6→M5 PASS; no quedan bloques legacy.
- Capturas M3/390 y M3/1366 inspeccionadas; navegación móvil con «Volver al inicio», «Anterior» y «Siguiente» correctamente distribuida.
- MAN-UX112 y MAN-UX113 cerradas.

### MAN-UX114/117 — segunda ronda (2026-12-03)
- Respaldos exactos antes del cambio: M4 `572902ba01bf0504fda5e02af348e5bbb52e97de`; M7 `d8eb475cafe7e4bb69c6bfda485c84c9adacc006`; M8 `54c5362e63116ecd9832e91fe6930c6042e52c7b`; M9 `ed7b946f19eaffd140031546a530591d02b888f5`; CSS `92eea816c395bdc24fb25d6972f1319b4ae7dd25`; QA `34dc551252d5a15c343d0766021a2cd0d0b4fcd9`.
- Se acortan títulos de M4/M7/M8/M9 sin modificar el cuerpo técnico, IDs o numeración.
- Captura M9/390 previa mostró distribución excesiva de espacios en tarjetas de cinco pasos; se alinea el texto de tarjetas de flujo/diagnóstico a la izquierda. También se aplica a los textos compactos de paso M3; párrafos largos siguen justificados.
- El harness comprueba títulos a la izquierda, párrafos justificados con hyphenation y tarjetas de pasos alineadas a la izquierda.
- Run 47022490483 aprobó la primera ronda M3: 63/63 responsive, 105/105 navegación, axe 22 escaneos/0 violaciones, Pages SUCCESS. El commit 23d1ce4 tiene ejecución pendiente.


### MAN-UX114/117 — resultados de QA (2026-12-03)
- Run 47023437636: responsive 63/63 PASS; navegación/teclado 105/105 PASS; axe-core 22 escaneos, 0 violaciones confirmadas.
- Pages run 47023560829 SUCCESS sobre commit descendiente 1c653366 que incluye el código de 23d1ce4.
- Capturas M3/390 y M9/390 inspeccionadas: imágenes de pasos dentro de su texto, título M9 simplificado y tarjetas con alineación izquierda. La lectura de párrafos sigue justificada.
- MAN-UX114/117 siguen abiertas hasta completar revisión de todo el manual.

### MAN-UX115 — paridad documental
- Respaldos DOCX verificados: los siete blobs de Partes I–VII coinciden entre commit fuente c3307d8 y la rama actual; los archivos Word originales no han cambiado.
- Artefacto de extracción #29 (run 46878861942, commit c3307d8) contiene TXT de siete DOCX y PDF; se usa como evidencia previa porque los SHA de los siete DOCX son idénticos a los actuales.
- Nuevo comparador añadido. Primera ejecución falló en el integrador de infografía M3 antes de ejecutar la auditoría; no falló la extracción (549 filas, 0 errores). Modo parity-only incorporado; ejecución pendiente.


### MAN-UX115 — auditoría de comparador y pipeline (2026-12-03)
- En run 47030790947 la extracción DOCX/PDF terminó y el mapa registró 260 referencias; inventario de medios: 549 filas, 251 imágenes PDF únicas nuevas, 24 páginas fallback, 223 medios DOCX, 78 duplicados reutilizados y 0 errores.
- La auditoría Word→HTML falló al concatenar un índice entero con cadenas al construir el resumen Markdown.
- Respaldo del comparador antes de corrección: 4d5d594555b9a07da4312e957f9ae368ea82b4d2; respaldo del workflow: dbc7a1bb3abcaf5d86e9e8092ed79aec6eba3b6a.
- Corrección: conversión explícita del índice a string; commit parity-only para omitir integradores ajenos. Run 47031072302 pendiente.


### MAN-UX115 — resultado del comparador Word→HTML (2026-12-03)
- Run 47031072302 SUCCESS: extracción DOCX/PDF, mapeo de 260 referencias, inventario de 549 filas/0 errores, comparador y artefacto completados.
- Se evaluaron 1,649 bloques: 79 exactos, 327 probablemente presentes, 464 requieren revisar paráfrasis y 779 posibles omisiones según similitud textual.
- Distribución por parte (exacto/probable/paráfrasis/posible omisión): I 11/67/56/73; II 4/50/48/28; III 20/36/40/57; IV 20/19/32/26; V 0/13/31/81; VI 0/15/37/69; VII 24/127/220/445.
- Artefacto 15683977547 incluye word_html_parity.tsv y word_html_parity.md. Se inspeccionó el inicio del reporte: hay falsos positivos de índices, dedicatorias, direcciones, encabezados y contenido antiguo. No se permite importar automáticamente.
- Próximo paso: revisión humana contextual y técnica de candidatos relevantes, empezando por procesos y seguridad de las partes III/VI/VII; clasificar cada candidato antes de cualquier modificación.


### MAN-UX-MIC-001 — corrección del criterio de autorización del micrófono
- Archivo: `modulos/modulo2.html`, apartado 2.3.3, párrafo de autorización.
- Hallazgo: la redacción anterior trasladaba al técnico la obligación de gestionar información/consentimiento individual de cada persona que pudiera utilizar el vehículo y presentaba la instalación como una autorización personal del conductor.
- Criterio corregido: el servicio se solicita y autoriza por el titular del contrato o su representante formalmente autorizado; el técnico coordina el trabajo exclusivamente con esa persona y verifica que el periférico figure en la orden de trabajo.
- Alcance: se elimina la exigencia de solicitar autorizaciones individuales a cada conductor/usuario. No se añaden instrucciones para ocultar el micrófono ni para realizar captación encubierta, de acuerdo con las restricciones editoriales vigentes.
- Respaldo íntegro previo: `documentos/gestion/respaldo/2026-12-03_MAN-UX-MIC-001/modulo2.html` (commit `c179341d99bc5db3a106a44145732dcd125d8601`).
- Implementación: commit `828ed9c6fcd1fd294a8cd21331ba07e6717d5b18`. QA de publicación pendiente.


### MAN-EDITORIAL-NOLEGAL-001 — norma de fidelidad al contenido del manual
- Hallazgo: la redacción incorporada previamente en M2 convirtió una instrucción operativa sobre el micrófono en una explicación de privacidad, consentimiento y base legal no solicitada ni establecida por el texto del manual.
- Riesgo: introducir obligaciones o términos legales ajenos al alcance editorial puede alterar el procedimiento, generar interpretaciones incorrectas y contradecir la instrucción original.
- Norma acordada: no agregar términos, obligaciones o interpretaciones legales que no estén expresamente escritos en el manual o solicitados por el responsable. Las ampliaciones técnicas sí están permitidas cuando aclaran el procedimiento y respetan sus términos y sentido.
- Micrófono: el técnico trata el servicio únicamente con el titular del vehículo/contrato o contratante indicado y no comunica el micrófono a personas ajenas al contrato. No incorporar requisitos individuales ni explicaciones legales adicionales.
- Alcance de aplicación: todas las futuras revisiones, ampliaciones, correcciones y nuevas secciones del manual.

### MAN-PROCESS-FIDELITY-001 — prevalencia de procesos sobre explicaciones
- Nueva norma: las explicaciones técnicas pueden aclarar conceptos, pero nunca contradecir, sustituir ni alterar los procesos, pasos o restricciones establecidos en el manual.
- Si una explicación parece entrar en conflicto con un proceso, prevalece el proceso escrito y la discrepancia debe señalarse para consulta; no se improvisa una alternativa.
- Ejemplo de batería: el manual recomienda no desconectarla porque en ciertos modelos puede provocar que se enciendan testigos al reconectarla. En algunos Honda, los testigos solo se apagan al conducir; el técnico no tiene permitido conducir el vehículo. La explicación no debe sugerir desconectar la batería ni conducir para apagar los testigos. El ejemplo no se generaliza a todos los modelos.
- Alcance: criterio editorial/operativo permanente. Esta actualización solo registra la norma; no altera el procedimiento del módulo.

### MAN-UX115 — auditoría QA M2 y continuidad de Parte VI/VII
- Commit de M2 probado: `828ed9c6fcd1fd294a8cd21331ba07e6717d5b18`; workflow `47036520778` SUCCESS.
- Los tres jobs de Chromium (axe-core, navegación/teclado y responsive) terminaron SUCCESS. Reporte axe: M2/390 y M2/1366 con HTTP 200, cero violaciones y cero incomplete. El estado global continúa REVIEW por cuatro iframes de vídeo externos de M7 y un incomplete en M10; estos hallazgos no corresponden a M2.
- Artefacto visual M2/390 inspeccionado; no se observó overflow horizontal. Esto no valida compatibilidad OEM ni funcionamiento de audio en vehículo real.
- M2/2.3.3 mantiene la coordinación del servicio de micrófono exclusivamente con el titular del contrato o representante indicado; no añadir obligaciones legales ni autorizaciones individuales. M2/2.3.4 limita el parlante a compatibilidad y diagramas oficiales por variante.
- Criterio de continuidad: las explicaciones no pueden contradecir los procesos. En las revisiones de batería, mantener la recomendación del manual de no desconectarla; considerar el ejemplo Honda documentado en MAN-PROCESS-FIDELITY-001 sin generalizarlo.
- Pendiente: revisión contextual exhaustiva de Parte VI (106 candidatos) y Parte VII (665 candidatos); mantener bloqueado el procedimiento P0 MAN-UX-SAFETY-011. No se cambia contenido productivo en esta fase.

### MAN-UX115 — hallazgos de auditoría de Parte VI/VII y contradicción de batería
- Se revisó el índice de candidatos del artefacto `15683977547` con filtro exacto por documento fuente: Parte VI = 121 bloques/106 candidatos; Parte VII = 816 bloques/665 candidatos.
- Parte VI, bloques 1–16: contienen instrucciones específicas de corte CDI/bobina de alta y listas de vehículos no aptos. Se mantienen bloqueadas por falta de fichas OEM y validación por variante. Los criterios generales de aptitud para ubicación GPS y bloqueo remoto ya están reflejados en M7; evitar duplicación.
- Parte VI, bloques 18–20 y 42–44: la distinción entre ubicación y bloqueo ya tiene cobertura en M7; no importar repetición. Bloques 139/142 sobre micrófono contienen conexión/pines/colores no importables sin ficha OEM exacta.
- Parte VII, bloques 2, 6, 8, 10–15: incluyen soldadura, ubicación oculta y confidencialidad del micrófono. No importar objetivos de ocultamiento. Aplicar el criterio operativo ya registrado: comunicación solo con titular/contratante indicado, sin revelar el servicio a terceros ajenos al contrato; no introducir términos legales.
- Parte VII, bloque 18: presenta el parlante como comunicación entre operador y conductor. No asumir bidireccionalidad; M2 conserva una descripción de mensajes de voz hacia la cabina y exige confirmar compatibilidad y procedimiento por variante.
- Hallazgo de proceso: Parte VII, bloque 828 indica dejar la batería desconectada entre 24 y 48 horas para repetir una medición. Se clasifica BLOQUEADO porque contradice la recomendación/proceso del manual de no desconectar la batería. No incorporar esa prueba ni proponer conducir el vehículo para apagar testigos; el caso Honda es un ejemplo específico, no una regla universal.
- Estado: auditoría parcial de candidatos; sin cambios productivos. Pendiente seguir clasificando los restantes bloques de Parte VI/VII, sin cerrar MAN-UX115.

### MAN-UX115 — revisión de batería/consumo parasitario de Parte VII
- Candidatos de Parte VII relacionados con batería y consumo parasitario revisados: bloques 662–829 y 830–855, además de 894.
- Bloque 828 propone desconectar la batería durante 24–48 horas para diagnosticar su estado; se bloquea por contradecir el proceso vigente del manual.
- Bloques 830–855 describen medición de consumo parasitario, conexión de multímetro en serie, rangos orientativos y valores esperados. No se importan: no hay procedimiento OEM/experto validado para los vehículos cubiertos, y los valores no deben convertirse en límites universales.
- Bloques 747–789 y 894 proponen comparar consumo con GPS conectado/desconectado. Esta operación no es equivalente a desconectar la batería; solo podría ejecutarse conforme a procedimiento autorizado por vehículo y equipo. No se incorpora en bloque.
- Contraste de procesos: M4 línea 256 recomienda una conexión que no requiera desconectar terminal de batería/chasis; M8 prohíbe pruebas genéricas de desconexión de batería y mediciones sin procedimiento aprobado. No se detecta contradicción en los pasajes actuales.
- Aplicar el ejemplo Honda de MAN-PROCESS-FIDELITY-001 sin generalizar: no conducir el vehículo para apagar testigos. Sin cambios en HTML productivo.


### MAN-UX115 — revisión contextual adicional de Partes VI/VII (2026-12-03)
- Evidencia: artefacto Word→HTML `15683977547`, archivo `word_html_parity.tsv`; revisión por índice de bloque y contraste con encabezados/contenido actual de M4, M6 y M8. Los estados del comparador son heurísticos, no prueban omisiones.
- Parte VI, bloques 21–44: los métodos de corte CDI/bobina, restricciones por modelo y criterios de bloqueo continúan BLOQUEADOS sin documentación OEM exacta. No añadir listas de vehículos ni métodos de corte por similitud textual.
- Parte VI, bloques 45–52: recomendaciones de terminales, empalmes y disposición de uniones son material de instalación ya relacionado con M4; no importar duplicados ni convertir una recomendación de acabado en un nuevo requisito.
- Parte VI, bloques 54–101: identificación de alimentación permanente/ignición y calibre de conductores. La cobertura general se encuentra en M4; cualquier afirmación por calibre, punto de conexión o comportamiento de una línea requiere validación por vehículo/variante. No inferir que +12 V identifica por sí solo una alimentación apta.
- Parte VI, bloques 67 y 107–109: propone retirar/desconectar sensores de puerta o simular el cierre mediante manipulación del mecanismo. BLOQUEADO: no importar la manipulación genérica de sensores, pestillos o mecanismos; requiere procedimiento OEM específico y puede despertar módulos o alterar el comportamiento del vehículo.
- Parte VI, bloques 102–129: identificación y conexión de señales de apertura de seguros, incluidos ensayos aplicando señal de prueba y referencias a colores/salidas. BLOQUEADO sin diagrama y procedimiento oficial de la variante exacta; no aplicar señales de prueba a circuitos desconocidos ni asumir polaridad, resistencia o pinout.
- Parte VI, bloques 130–134: afirmaciones de compatibilidad/latencia y uso recomendado de antena externa para GV310LAU/GV300W. Pendiente de ficha oficial de cada equipo y condiciones GNSS; no universalizar ni incorporar la afirmación de latencia como hecho sin evidencia.
- Parte VII, bloques 21–56: cableado de parlante, buzzer, sensor de temperatura y sensor de combustible. Los pines, colores, salidas programables y compatibilidades quedan BLOQUEADOS hasta disponer de fichas exactas de equipo/periférico. La nota fuente que limita el sensor de combustible a documentación específica sí es coherente como criterio de validación, pero no justifica importar pinouts no verificados. La instalación/ubicación del parlante no debe asumir bidireccionalidad ni contradecir la descripción vigente de M2.
- Parte VII, bloques 57–366: requisitos generales de instalación, cableado, fijación, pruebas, documentación y aceptación. Presentan solapamiento temático importante con M4/M5 y otros módulos; no importar en bloque. Revisar solo posibles criterios concretos no cubiertos, preservando los procesos actuales y sin duplicar listas de comprobación.
- Parte VII, bloques 368–486: desinstalación, restauración de circuitos, reactivación y cierre. M6 ya contiene preparación/localización, retiro/verificación/documentación, evaluación inicial, reprogramación/reemplazo y cierre; queda pendiente el cotejo detallado bloque a bloque para separar cobertura suficiente de brechas reales.
- Parte VII, bloques 487–660: diagnóstico de fallas de GPS/instalación, fusibles, relés, bloqueo y reportes del cliente. M8 contiene diagnóstico inicial, fallas comunes, registro del reclamo y comunicación; M7 contiene procedimientos de bloqueo. No importar secuencias de recuperación/corte ni sustitución de fusibles sin verificar que no contradigan el proceso y los límites de M5/M7. P0 MAN-UX-SAFETY-011 sigue bloqueado.
- Sin cambios en HTML productivo. Esta revisión amplía el triage contextual, pero no completa la clasificación de los 106 candidatos de VI ni los 665 de VII.

### MAN-UX115 — cotejo de diagnóstico y desinstalación, Parte VII (2026-12-03)
- Bloques 368–486: el contenido fuente desarrolla localización, identificación de conexiones, retiro, restauración de circuitos, pruebas posteriores, documentación y reactivación. M6 ya cubre preparación/localización, retiro/verificación/documentación, evaluación inicial, reprogramación/reemplazo y cierre. La coincidencia es temática, no suficiente para marcar cada bloque como cubierto; la matriz detallada de subpasos queda pendiente.
- Bloques 487–523: diagnóstico de pérdida de ubicación, retrasos de comunicación, fallas físicas y secuencia general de diagnóstico. M8 ya dispone de diagnóstico inicial, fallas comunes, registro del reclamo y conclusión/comunicación. No importar recomendaciones de reprogramación, antenas o reemplazo REC sin confirmar inventario, compatibilidad y procedimiento vigente.
- Bloques 524–576: el diagnóstico de vehículo que no arranca incluye comprobación de fusibles y relé. La sustitución por fusible del mismo tipo/amperaje coincide con principios generales de M5; no importar pruebas de circuito, asignaciones de terminales ni inversión genérica de conexiones del relé. En particular, el bloque 570 que propone invertir extremos del circuito no es una corrección universal y queda BLOQUEADO sin diagrama OEM y configuración exacta.
- Bloques 578–592: revisión de periféricos y accesorios presenta solapamiento con los procedimientos de M2/M4. Las verificaciones de alimentación, tierra, conectores y compatibilidad pueden ser criterios de diagnóstico, pero los pinouts y señales deben seguir la ficha del equipo; no crear pasos duplicados.
- Bloques 593–634: proceso de atención de reclamos y diagnóstico de no arranque. Los bloques 603–605 separan la desconexión del GPS de la batería del vehículo; no son equivalentes. Cualquier prueba de desconexión del GPS/restauración de arnés debe conservar el procedimiento aprobado del módulo y no convertirse en autorización para desconectar la batería. La restauración del circuito original (619–621) es un principio de diagnóstico, pero no habilita improvisar conexiones o cortes.
- Bloques 635–660: diagnóstico de señal de ignición y botón de pánico. Existe cobertura temática en M4/M7; los colores/pines específicos y puntos de conexión no se incorporan sin respaldo de equipo/vehículo. Los criterios visuales de fijación/cableado pueden cotejarse con M2/M4 sin duplicar.
- Resultado: se identifican solapamientos y bloqueos; no se confirma todavía una omisión que justifique editar M6/M8. MAN-UX115 sigue abierta.

### MAN-UX115 — hallazgo implementable en M6 (2026-12-03)
- Archivo: `modulos/modulo6.html`, sección 6.6 «Desinstalación del dispositivo GPS», párrafo/lista «Retiro, verificación y documentación».
- Respaldo previo: blob SHA `2e0fcb424be91cb8ed4b38c5224a1ad2a3bb02b3` (contenido íntegro recuperable en Git antes del cambio).
- Evidencia fuente: Parte VII, bloques 421–430 del artefacto Word→HTML `15683977547`. La fuente enumera verificaciones posteriores a la restauración: encendido/arranque cuando corresponda, circuito intervenido, accesorios relacionados y conexiones restauradas.
- Estado actual: M6 solo indica de forma general comprobar los sistemas relacionados; no hace explícito que las verificaciones se limiten a los circuitos/funciones realmente intervenidos.
- Cambio acotado propuesto: precisar el criterio de verificación con ejemplos condicionales (arranque/ignición, función intervenida, accesorios relacionados y ausencia de conexiones sueltas/expuestas), siempre conforme al procedimiento específico del vehículo.
- Restricciones: no crear un procedimiento eléctrico nuevo; no ordenar desconectar batería; no conducir el vehículo; no añadir pruebas de corte ni manipulación de relés; no alterar la secuencia de desinstalación.
- Dependencias/impacto: M6 sección 6.6; contenido de Parte VII 421–430. Impacto limitado a claridad de cierre de desinstalación.

### Resultado de implementación MAN-UX115-M6-POSTCHECK-01 (2026-12-03)
- Commit productivo: `0879c8a3c19cb8ac373193345faf5a4a3e422479`.
- Archivo: `modulos/modulo6.html`, sección 6.6. Se agregó un único elemento de lista para hacer explícito que la verificación posterior se limita a las funciones afectadas: ignición/arranque, seguros u otros accesorios, según corresponda.
- Se incluyó el límite operativo solicitado: no efectuar pruebas de corte, no desconectar la batería y no conducir el vehículo durante esa verificación.
- Comparación GitHub base `d5679ad469b3e717f6eea9dc6d4c6b4b68321823` → commit de cambio: únicamente `modulos/modulo6.html` recibió modificación productiva (+1 línea); los otros cinco cambios son gestión documental previamente registrados.
- Code Review: cambio acotado, sin alterar estructura, IDs, navegación, estilos ni secuencia de desinstalación. Sin hallazgos blocking en la revisión manual.
- Verificación estructural del HTML descargado desde el commit: un solo contenedor `m6-desinstalacion-gps`, nuevo texto una vez, etiquetas balanceadas (0 desajustes; 0 abiertas).
- QA GitHub Actions: run `47093600136` en ejecución al registrar este resultado; Chromium responsive, navegación/teclado y axe-core WCAG pendientes. No marcar aprobado hasta que concluya.


### MAN-UX115 — cotejo Parte VII bloques 135–366 y cierre QA de M6 — 2026-12-03
- Se revisaron los bloques 135–366 del comparador Word→HTML. Los requisitos de arnés, tensión de conectores, protección, reinstalación de paneles, limpieza, checklist y documentación presentan cobertura en M4/M5/M6; el cambio M6 6.6 cubre la comprobación condicional de las funciones afectadas al desmontar.
- No se importan pruebas manuales con probador incandescente, asignaciones de cable por color/modelo, pinouts ni pruebas de bloqueo/apagado remoto de la fuente: requieren validación del dispositivo/vehículo exactos y pueden alterar circuitos o procesos. Tampoco se incorpora como regla general ocultamiento o discreción que no sea necesario para la protección técnica.
- Los bloques 203–227 sobre OT, registro de funciones y coordinación con monitoreo se mantienen para cotejo posterior con el flujo vigente; no se amplía ahora porque el texto fuente contiene instrucciones operativas adicionales y mensajes de coordinación que requieren verificar canales y proceso vigente.
- QA del commit productivo `0879c8a3c19cb8ac373193345faf5a4a3e422479`: run `47093600136` SUCCESS. Jobs Chromium responsive, navegación/teclado y axe-core WCAG completados con éxito.
- Estado: implementación M6 verificada; MAN-UX115 sigue abierta para completar cotejo del resto de candidatos de Partes VI/VII y las demás partes.


### MAN-UX115-M4-MONITORING-01 — auditoría de documentación y pruebas con monitoreo
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`. HEAD de inicio: `ad152f5668f1a3a9fd065d48b3d72336ad4c8f0e`.
- Fuente: artefacto Word→HTML `15683977547`, Parte VII, bloques 203–227.
- M3 `modulos/modulo3.html`, líneas 135–144: la Orden de Trabajo ya registra IMEI, SIM cuando corresponde, funciones y datos de instalación; líneas 187–203 documentan inspección y evidencia fotográfica del estado inicial.
- M4 `modulos/modulo4.html`, líneas 269–280: existe evidencia fotográfica; líneas 285–294: pruebas manuales de alimentación, ignición, bloqueo, apertura, pánico y periféricos. No se describe la entrega de evidencias a monitoreo ni el ciclo completo de confirmación.
- M6 `modulos/modulo6.html`, líneas 205–211: la coordinación con monitoreo aparece para reactivación, no como cierre de instalación nueva. M8 contiene consultas a monitoreo para diagnóstico, no el flujo de validación de instalación.
- Hallazgo: los bloques 205–227 aportan un flujo específico parcialmente ausente: remisión de datos/evidencias por canal autorizado, confirmación de recepción, coordinación de pruebas remotas, disponibilidad del técnico, registro de resultados e incidencias.
- Decisión: implementar una subsección acotada `4.4.6. Pruebas con el centro de monitoreo` en M4, después de la lista de calidad. Reutilizar los datos existentes de M3 y evitar duplicar la inspección o la lista de pruebas manuales.
- Restricciones: no imponer WhatsApp/Telegram como canal; usar el canal autorizado vigente. No detallar pinouts ni comandos. Bloqueo/apagado remoto solo podrá probarse bajo procedimiento autorizado y validado para el vehículo; no improvisar cortes ni pruebas con el vehículo en movimiento. No alterar la recomendación ni el proceso sobre desconexión de batería. La privacidad del micrófono y las normas editoriales vigentes prevalecen.
- Beta: no se localizó una lista independiente de pruebas Beta en los registros consultados; se conserva la limitación y no se declara validación Beta.
- Respaldo exacto M4: blob SHA `ff493182d81487365f6f6826bff366ae4ea37e48`. No se modificó código en esta fase.


### MAN-UX115-M4-MONITORING-01 — implementación y revisión estática
- Se añade 4.4.6. Pruebas con el centro de monitoreo al cierre de calidad de M4, después de 4.4.5.
- La sección integra documentación y evidencias, canal autorizado, confirmación de recepción, coordinación con monitoreo, verificación de funciones instaladas y registro de incidencias.
- Se excluyen canales de mensajería concretos, instrucciones de micrófono, pinouts, comandos específicos y métodos de corte. Las pruebas de bloqueo/apagado remoto quedan condicionadas a procedimiento autorizado y se prohíbe probar inmovilización con el vehículo en movimiento.
- Comparación contra respaldo ff493182d81487365f6f6826bff366ae4ea37e48: inserción localizada en sección 4.4; no se modifica el resto del archivo.
- Revisión estática: encabezado único; sin cambios en el balance relativo de etiquetas; IDs únicos. El archivo base ya presentaba una etiqueta p sin cierre en el conteo estático simple; la inserción añade dos párrafos correctamente balanceados y no agrava la diferencia. Sin hallazgos blocking nuevos en revisión estática.
- QA Chromium/axe pendiente; no cerrar la tarea hasta obtener el workflow y revisar sus artefactos.


### MAN-UX115-M4-MONITORING-01 — QA y cierre de la tarea atómica
- Commit probado: ab23ecb963c200378f8d7c63675ff18cd43097ed.
- Workflow QA visual run 47096601308: SUCCESS. Responsive Chromium 63/63 PASS, sin overflow, imágenes rotas, alt ausentes ni incidencias reportadas; M4 productivo comprobado a 390 y 1366 px.
- Navegación/teclado: 105/105 PASS; deep links M1–M10, controles anterior/siguiente y buscador verificados. Artefacto 15712749749.
- axe-core: 22 escaneos (11 páginas × 2 viewports), 0 violaciones, 0 críticas/serias/moderadas/menores. M4 390/1366 sin incomplete. Reporte global REVIEW por un iframe cross-origin en M7 a ambos anchos y un elemento incomplete M10 a 390 px; se conservan como pendientes manuales, no atribuibles al cambio M4. Artefacto 15713950933.
- Inspección visual: capturas M4 móvil y escritorio revisadas; la subsección 4.4.6 se integra al flujo de calidad sin overflow observado.
- Pages build/deploy run 47096599254: SUCCESS.
- Resultado: MAN-UX115-M4-MONITORING-01 COMPLETADA. MAN-UX115 global permanece EN CURSO.


### MAN-UX115-POWER-PERIPH-01 — auditoría de Parte VII 1–134
- Fuente: artefacto Word→HTML 15683977547; bloques 1–56 y 57–134.
- M2 ya cubre botón de pánico, antena GPS externa, servicio de micrófono y parlante (2.3.1–2.3.4). No se importan ubicaciones/ocultamiento ni reglas de confidencialidad del micrófono desde bloques 6–16, porque las normas vigentes limitan su comunicación al titular/contratante.
- M2 no contiene una explicación general de buzzer/zumbador ni de sensores de temperatura y nivel de combustible (bloques 40–56). Los pinouts, colores, salidas, modelos compatibles y configuraciones concretas de buzzer/sensores quedan BLOQUEADOS sin ficha OEM exacta; sí es válida una descripción general y advertencia de compatibilidad.
- M2 ya contiene pautas de instalación de antena externa, micrófono y parlante; no duplicar ni importar pinouts del parlante (bloques 21–31).
- M4 4.1 ya describe ensamble y líneas principales de alimentación, pero no expresa con claridad que no deben usarse líneas de sensores/circuitos críticos como fuente ni exige comprobar la capacidad del circuito para la carga del GPS y accesorios (bloques 70–71).
- Bloques 57–68 y 72–106: cobertura en M4/M7/M9 para identificación, protección del cableado, fijación, antena y aptitud de vehículos especiales. No duplicar.
- Bloques 107–123: M2 cubre accesorios principales; M7/M9 cubren relés, circuitos críticos y suspensión por falta de método validado. No importar secuencias o pinouts.
- Bloques 124–134: M9 cubre vehículos no convencionales; M4 4.4.1 y 4.4.6 cubren pruebas manuales y validación con monitoreo. La verificación de accesorios se realiza solo si están instalados y admitidos.
- Decisión: implementar contenido general sin pinouts/modelos en M2 2.3.5–2.3.6 y una advertencia de selección de alimentación en M4 4.1. No modificar procesos de batería ni introducir métodos de corte.
- Respaldos exactos: M2 blob d1c61890d32d340c7894edc1d0590d63b52617bb; M4 blob 05f9b280b73493a714e48b52605eabcffcd28623.


### MAN-UX115-POWER-PERIPH-01 — implementación y Code Review
- M2: se añaden 2.3.5 Buzzer o zumbador y 2.3.6 Sensores de temperatura y nivel de combustible. El contenido describe función, compatibilidad requerida, documentación técnica y límites; no incorpora pinouts, colores, números de pin ni compatibilidad por modelo.
- M4: se añade en 4.1 el criterio de selección de fuente: no alimentar desde líneas de sensores/circuitos críticos y comprobar la capacidad del circuito según especificaciones del equipo y vehículo.
- Comparación con respaldos: M2 d1c61890d32d340c7894edc1d0590d63b52617bb; M4 05f9b280b73493a714e48b52605eabcffcd28623. Cambios limitados a las inserciones previstas.
- Code Review estático: encabezados únicos; no se introducen pinouts ni colores; no se altera el proceso de batería; no se importa contenido de ocultamiento/confidencialidad del micrófono; los nuevos párrafos y listas se integran en las secciones existentes.
- Pendiente: validar balance relativo de etiquetas/IDs, QA Chromium responsive, navegación/teclado, axe-core y Pages.


### MAN-UX115-POWER-PERIPH-01 — QA y cierre
- Commit probado: 3e17ddf9b3a6d87f6b2cb7020f5852314325eb40.
- QA visual run 47097659924 SUCCESS: responsive 63/63; M2 y M4 productivos a 390/1366 px sin overflow, imágenes rotas, alt ausentes ni incidencias.
- Navegación/teclado: 105/105 PASS.
- axe-core: 22 escaneos, 0 violaciones y 0 hallazgos críticos/serios. M2/M4 sin incomplete en 390/1366. El reporte global permanece REVIEW por un iframe de M7 y un elemento incomplete de M10 móvil, ajenos a este cambio.
- Pages build/deploy run 47097657166 SUCCESS. Capturas M2 móvil/escritorio inspeccionadas; contenido y jerarquía se integran sin overflow.
- Resultado: MAN-UX115-POWER-PERIPH-01 COMPLETADA. No se certifica accesibilidad integral ni Beta real.


### MAN-UX115-M6-RESTORE-FINISH-01 — auditoría de Parte VII 368–486
- Fuente: artefacto Word→HTML 15683977547, bloques 368–486.
- M6 6.6, líneas 165–183: ya cubre identificación del GPS/accesorios, consulta de OT/fotos, restauración mediante diagrama y procedimiento autorizado, verificación condicional de circuitos intervenidos, registro IMEI/SIM/funciones, fotografías y notificación a monitoreo.
- M6 6.7, líneas 192–211: cubre evaluación del equipo/soporte, reprogramación autorizada o reemplazo compatible, no rehacer una instalación correcta por rutina, pruebas con monitoreo y actualización de OT.
- Omisión puntual: bloques 404–406 piden retirar elementos exclusivos de la instalación y asegurar conductores originales, evitando cables expuestos o conectados innecesariamente. M6 menciona no dejar conductores sueltos, pero no distingue elementos de fijación de aislamiento/protección original ni menciona cables expuestos.
- Omisión puntual: bloque 430 propone confirmar con monitoreo, cuando el proceso lo requiera, que el dispositivo quedó retirado del servicio. M6 indica notificar el retiro, pero no explicita esa confirmación condicional.
- Decisión: añadir una indicación limitada en 6.6 para retirar solo fijaciones exclusivas del GPS que no formen parte del aislamiento/protección original, asegurar conductores y comprobar ausencia de cables expuestos/sueltos/innecesarios; precisar confirmación con monitoreo cuando corresponda.
- No importar: método de localización siguiendo cable del botón de pánico (374), pasos genéricos de restauración de relés/cortes (409–412), método de bloqueo (439), periodo de vencimiento de un mes (466), sustitución REC por falta de tiempo (478) ni pinouts/procedimientos no validados. No cambiar procesos de batería ni introducir pruebas de corte/conducción.
- Respaldo exacto M6: 124812e0d48df4da139b7601f4c1dd6f2dc6b7a1.


### MAN-UX115-M6-RESTORE-FINISH-01 — implementación y Code Review
- Se actualiza M6 6.6 con una indicación para retirar solo elementos de fijación exclusivos del GPS que no formen parte del aislamiento/protección del arnés original; asegurar conductores originales y evitar cables sueltos, expuestos o conectados innecesariamente.
- Se precisa que, cuando el proceso lo requiera, se confirme con monitoreo que el equipo quedó retirado del servicio en la plataforma.
- Comparación contra respaldo M6 124812e0d48df4da139b7601f4c1dd6f2dc6b7a1: inserción y ajuste acotados a los dos puntos auditados.
- Code Review estático: estructura de etiquetas sin cambios relativos, IDs únicos; no se añadieron instrucciones de restauración eléctrica, pinouts, pruebas de corte, desconexión de batería ni conducción.
- QA Chromium responsive, navegación/teclado, axe-core y Pages pendiente.


### MAN-UX115-M6-RESTORE-FINISH-01 — QA y cierre
- Commit probado: 4e7400fbfc4a29002284a75be04ca069a193605b.
- QA visual run 47098438059 SUCCESS: responsive 63/63; M6 productivo a 390/1366 px sin overflow, imágenes rotas, alt ausentes ni incidencias.
- Navegación/teclado: 105/105 PASS.
- axe-core: 22 escaneos, 0 violaciones; M6 sin incomplete en 390/1366. El informe global permanece REVIEW por iframe M7 y un elemento incomplete M10 móvil, ajenos al cambio.
- Pages build/deploy run 47098435074 SUCCESS. Captura móvil M6 390 px inspeccionada; 6.6 se integra sin overflow.
- Resultado: MAN-UX115-M6-RESTORE-FINISH-01 COMPLETADA.


### MAN-UX115-M8-POWER-01 — auditoría de Parte VII 487–660
- Fuente: artefacto Word→HTML 15683977547, bloques 487–660.
- M8 8.2.1, líneas 115–122: cubre equipo descontinuado, daño físico, recepción GNSS, registro de indicadores, consulta a monitoreo y soporte. No menciona interrupción de alimentación como causa posible de ausencia de ubicación.
- Decisión: añadir una causa general de posible interrupción de alimentación y derivar cualquier comprobación eléctrica a personal autorizado y procedimiento aprobado para el vehículo. No dar instrucciones para reconectar, puentear o manipular conductores durante el triage.
- M8 8.1.2 y 8.2.3 ya limitan la primera revisión a observación y derivación técnica. M8 8.3 cubre reclamos; su tabla cubre no arranque tras bloqueo, accesorios, movimiento con vehículo apagado, botón de pánico, descarga de batería y relé con ruido.
- Bloques 506–510 (transmisión/cobertura/GNSS) ya tienen cobertura en M8 8.2.2. Bloques 578–592 y 645–660 tienen cobertura inicial en M8/M2/M4.
- No importar: reubicación oculta del equipo (501), sustitución REC o lista de modelos sin proceso validado (493, 496, 513–514), pruebas con probador/multímetro en fusibles (543–547), inversión de relés y terminales (570), desconectar GPS y volver a arrancar (603–605), pines 30/87a y activación manual de relés (609–611), cortes o reconexiones genéricas (619–634), colores/pines de ignición y botón de pánico (638–660).
- Riesgo cruzado: M8 8.1.2 remite la revisión de señal de ignición a M7; M7 conserva el procedimiento de prueba de corte marcado por MAN-UX-SAFETY-011 P0. No desbloquear ni usar ese método; mantenerlo registrado para revisión separada.
- Resultado: una omisión general segura para M8 8.2.1; los demás candidatos están cubiertos o bloqueados por falta de documentación OEM/procedimiento aprobado.


### MAN-UX115-M8-POWER-01 — implementación y Code Review
- Se actualiza M8 8.2.1: se añade la interrupción de alimentación como posible causa de ausencia de ubicación y una indicación para registrar indicadores y derivar la comprobación eléctrica a personal autorizado/procedimiento aprobado.
- No se incluyen pasos de conexión, reconexión, puentes ni manipulación de circuitos durante el triage. No se importa la recomendación de reubicar el GPS en un lugar oculto ni duración de batería interna.
- Comparación contra respaldo M8 f1bdb3292a86b14774ab601f0d1fa37e6bb0036c: ajuste de una frase e inserción de un único punto de lista en 8.2.1.
- Code Review estático: etiquetas balanceadas en relación con el respaldo, IDs únicos; no se modifican tablas de no-arranque ni la referencia de señal de ignición a M7.
- Pendiente: QA Chromium responsive, navegación/teclado, axe-core y Pages.


### MAN-UX115-M8-POWER-01 — QA y cierre
- Commit probado: 81ee45ff502419ccc6c3aebcd7aa8d171e801404.
- QA visual run 47099228637 SUCCESS: responsive 63/63; M8 productivo 390/1366 px sin overflow, imágenes rotas, alt ausentes ni incidencias.
- Navegación/teclado: 105/105 PASS.
- axe-core: 22 escaneos, 0 violaciones y 0 hallazgos críticos/serios; M8 sin incomplete en 390/1366. El reporte global permanece REVIEW por iframe M7 y un elemento incomplete M10 móvil.
- Pages build/deploy run 47099227142 SUCCESS. Captura móvil M8 inspeccionada.
- Resultado: MAN-UX115-M8-POWER-01 COMPLETADA.


### MAN-UX115-M8-BATTERY-CAUSES-01 — auditoría de Parte VII 856–924
- Fuente: artefacto Word→HTML 15683977547, bloques 856–924.
- M8 8.1.2/8.3 ya indica que una descarga de batería requiere evaluación técnica y que no debe atribuirse al GPS sin evidencia. No presenta una lista breve de causas alternativas.
- Bloques 881–893 ofrecen causas generales que pueden describirse sin instruir pruebas: batería deteriorada, estacionamiento prolongado, trayectos cortos, luces/accesorios activos, módulos que no entran en reposo, sistema de carga y consumo de otros circuitos.
- Decisión: añadir un párrafo breve en M8 8.3 que enumere estas posibilidades y recuerde que son hipótesis, no conclusiones. Mantener la atribución causal basada en evaluación técnica.
- Bloques 856–880 (alternador, regulador, corriente de carga, tensiones) y 904/913–924 (tablas de mA y voltajes) no se importan: requieren condiciones de prueba y especificaciones del vehículo; no usar rangos universales.
- Bloque 894 (comparar GPS conectado/desconectado y aislamiento temporal) queda BLOQUEADO sin procedimiento OEM/autorizado. No importar desconexión de batería, pruebas de corriente, pinzas, conexiones de multímetro ni secuencias de aislamiento.
- Bloques 895–901 sobre evaluación general y no atribuir sin evidencia están cubiertos por M8 8.1/8.3. No añadir pasos eléctricos.
- Respaldo M8 para la nueva tarea se generará antes de editar.


### MAN-UX115-M8-BATTERY-CAUSES-01 — implementación y Code Review
- Se añade un párrafo breve en M8 8.3 con causas alternativas de descarga: estado de batería, estacionamiento prolongado, trayectos cortos, luces/accesorios activos, módulos que no entran en reposo, sistema de carga y consumo de otros circuitos.
- Se aclara que son posibilidades, no conclusiones, y que la coincidencia temporal con la instalación no demuestra responsabilidad del GPS.
- Comparación contra respaldo M8 68a9233af7265ae80a1127e831520446c5fca9df: inserción de un único párrafo en 8.3; no se modifican listas, tablas ni advertencias.
- Code Review estático: IDs únicos; sin instrucciones de medición, voltajes/mA, alternador, multímetro, pinza, desconexión de batería ni comparación GPS conectado/desconectado.
- QA Chromium responsive, navegación/teclado, axe-core y Pages pendiente.


## Cierre de clasificación humana MAN-UX115 — 2026-12-03
- Cobertura clasificada: Parte VI, bloques 1–142; Parte VII, bloques 1–924. Los candidatos fueron cotejados contra los módulos, con decisión explícita de implementar, reconocer cobertura existente o bloquear por falta de evidencia OEM/procedimiento aprobado.
- Omisiones seguras implementadas:
  - M4 4.4.6: coordinación de pruebas de instalación con monitoreo.
  - M2 2.3.5–2.3.6: buzzer y sensores de temperatura/nivel de combustible, sin pinouts ni compatibilidades no verificadas.
  - M4 4.1: selección de fuente de alimentación y capacidad del circuito.
  - M6 6.6: retiro de fijaciones GPS sin afectar aislamiento original y confirmación condicional con monitoreo.
  - M8 8.2.1: interrupción de alimentación como posible causa de ausencia de ubicación.
  - M8 8.3: causas alternativas de descarga de batería sin atribución automática al GPS.
- Pruebas de los cinco commits de implementación: todos los workflows QA visual responsive, navegación/teclado, axe-core y Pages terminaron SUCCESS. Cada ejecución: 63/63 responsive, 105/105 navegación, 22 escaneos axe con 0 violaciones. Los módulos modificados no presentan incomplete en 390/1366 px.
- Estado global axe: REVIEW por un iframe cross-origin en M7 y un elemento incomplete de M10 en móvil. No se declara conformidad WCAG integral; no se ejecutó lector de pantalla ni Beta con usuarios.
- No se localizó una lista de pruebas Beta en el árbol del repositorio; no se inventa ni se declara Beta.
- README.md no existe en la rama; se leyó README.txt como documento de orientación disponible.
- Bloqueos mantenidos: MAN-UX-SAFETY-011 P0, pinouts/colores/compatibilidades por modelo sin ficha OEM, procedimientos de corte/relés/fusibles, mediciones y valores eléctricos universales, pruebas GPS conectado/desconectado y reglas de reubicación oculta.
- No se modificó main. Todos los commits de esta continuación se realizaron en redesign/manual-ux-2026-11-30 e incluyeron checkpoint.md.
- Estado MAN-UX115: clasificación e implementaciones seguras completadas; queda pendiente validación Beta externa y resolución documentada de los bloqueos OEM/P0.


### MAN-UX110/111-M3-CHROMIUM-01 — auditoría de maqueta visual
- Archivos revisados: `modulos/modulo3.html`, `documentos/gestion/mockups/mockup_editorial_m3.html`, `scripts/qa/visual-manual.cjs`, `.github/workflows/qa-visual-manual.yml`, `assets/css/style.css`.
- M3 productivo contiene 36 imágenes, frente a 33 en el mockup. La diferencia corresponde a tres iconos de advertencia omitidos, no a imágenes técnicas de instalación.
- Avisos omitidos: (1) nota de seguridad crítica antes de encendido/pruebas en transmisión manual; (2) importancia de completar correctamente el formulario Tracklink; (3) registrar anomalías en los componentes interiores en la orden de trabajo.
- El mockup no reproduce los tres contenedores `.warning-box` ni la escala CSS de iconos 34×34.
- El workflow Chromium ya captura 10 mockups en cuatro viewports (360, 390, 768, 1366) y 20 páginas productivas. El script valida HTTP, overflow, imágenes rotas, alt y errores JS, pero no comprueba avisos faltantes, correspondencia de activos ni alineación de los pasos M3.
- Riesgo: maqueta visual incompleta puede inducir aprobación visual con contenido/avisos no representados.
- Decisión: completar solo el mockup y los asserts de QA; no modificar M3 productivo ni alterar procedimientos. Registrar pruebas Beta posteriores al despliegue como seguimiento no bloqueante.

### Resultado de implementación — MAN-UX110/111-M3-CHROMIUM-01
- Se incorporan al mockup los tres avisos faltantes con sus iconos decorativos: 36 imágenes en total, coincidentes con el conteo de producción M3.
- Se incorpora estilo específico de avisos, con icono 34×34, texto legible y alineación flexible.
- Se amplía `scripts/qa/visual-manual.cjs` con asserts de cantidad de avisos/medios, carga y dimensión de iconos, alineación de avisos y centrado de medios.
- Se corrige el control de accesibilidad automatizado para admitir imágenes decorativas vacías solo si están marcadas `aria-hidden=true` o `role=presentation`.
- Respaldos: mockup `9ef3300ff7271484a02cf74a49802178416ff783`; script `2481e380c1c0eaf5accbfb59e269f936154ab53f`.
- No se modifica `modulos/modulo3.html`. Pendiente QA Chromium y revisión de capturas.

### Iteración de QA — MAN-UX110/111-M3-CHROMIUM-01
- Primera ejecución `47102387912`: 63 páginas/maquetas capturadas; axe-core y navegación SUCCESS; responsive falló en cuatro viewports M3 por el mismo falso positivo.
- Evidencia JSON: las únicas cuatro incidencias son iconos `.remote-control-icon` inline incluidos por error en la aserción de centrado de figuras; no son imágenes de contenido independientes. No hay imágenes rotas, alt ausentes ni overflow en M3.
- Capturas M3 móvil 390 y escritorio 1366 inspeccionadas. Tres avisos completos, iconos 34×34 y contenido dentro del viewport.
- Ajuste limitado a excluir iconos inline y decorativos de la aserción de centrado; el test de iconos de advertencia sigue activo. No se cambia mockup ni producción.


### Cierre visual MAN-UX110/111 y hallazgo siguiente MAN-UX114/117 — 2026-12-03
- Chromium run 47103048251: responsive PASS (63 ejecuciones/0 fallos); navegación PASS (105/105); axe 22 escaneos/0 violaciones.
- Se inspeccionaron capturas de los mockups M1–M10 en móvil/escritorio y producción M3/M8/M10.
- M3 mockup ahora representa los 36 medios de producción y los tres avisos, sin imágenes rotas, alt ausentes ni overflow en 360/390/768/1366.
- Se detecta una brecha visual concreta en M8: la tabla «Fallas comunes» no usa el contenedor `.table-scroll.table-scroll--wide`; en 390 px las columnas quedan demasiado estrechas para la cantidad de texto.
- M10 ya utiliza correctamente un contenedor `.table-scroll.table-scroll--wide` con `role=region`, etiqueta accesible y `tabindex=0`. CSS compartido define `overflow-x:auto` y ancho mínimo de 520 px para tablas anchas.
- Acción siguiente: envolver únicamente la tabla M8 8.1.2 con el patrón existente, sin alterar filas ni contenido técnico; ampliar QA Chromium para validar overflow interno, región accesible y teclado en M8/M10.
- axe REVIEW: M7 contiene cuatro iframes externos sin prueba axe cross-origin; M10 móvil conserva un incomplete de contraste por celdas parcialmente cubiertas en el área desplazable. No hay violaciones axe ni se declara conformidad integral.
- Beta post-despliegue no bloquea tareas.


### Implementación MAN-UX114/117-M8-TABLE-01 — tabla responsive
- Se aplica a M8 8.1.2 el patrón ya existente en M10 10.5: `.table-scroll.table-scroll--wide`, `role=region`, `aria-label` descriptiva y `tabindex=0`.
- Se preservan las 8 filas y 2 columnas; no cambia texto técnico.
- QA ampliado para medir el ancho de tabla y wrapper, confirmar scroll interno, comprobar región accesible y foco, y conservar estructura M8 (8×2) y M10 (4×2).
- Respaldos: M8 `4e960b9956eff66b37b9257403ce4f460553e5e0`; script `54695a79c0673b87b06d9cfcb47038c7091bf7ed`.
- QA Chromium pendiente.


### Cierre MAN-UX114/117-M8-TABLE-01 y siguiente recurso gráfico
- M8 8.1.2 se ajusta al patrón accesible de tabla desplazable ya usado en M10. QA run 47104311419 PASS: 63/63 ejecuciones; M8/M10 conservan estructura y foco, sin overflow de página.
- Pages run 47104308657 SUCCESS. Navegación 105/105; axe 22 escaneos, 0 violaciones.
- axe REVIEW mantiene incomplete M7 (4 iframes externos no auditables desde origen) y M8/M10 móvil (celdas parcialmente cubiertas por región de scroll). No hay violaciones axe.
- Higiene y limpieza ya están cubiertas: M4 4.4.5 (resumen) y M6 6.4 (desarrollo completo). No duplicar contenido.
- La comparación coaxial/fibra de la fuente PDF p. 35 no está presente como figura en M5; el texto descriptivo sí existe. Se incorpora como activo gráfico extraído de la fuente, con alt y pie, sin modificar instrucciones.
- Fuente verificada: `documentos/fuentes/Manual Borrador.pdf`, blob SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`; extracción run 47031072302 SUCCESS; figura de página 35.
- Los métodos de medición de voltaje de la fuente no se importan: el uso de probadores incandescentes y criterios de brillo requieren validación por circuito/vehículo y podrían afectar módulos sensibles. M4/M5 ya conservan criterios generales y advertencias seguras.

### Implementación MAN-UX-AUD-128-M5-COAXIAL-FIGURE-01
- Se extrajo el diagrama comparativo de la página 35 de la fuente PDF verificada y se guardó como activo independiente WebP.
- M5 incorpora la figura en la sección «Identificación de Cables», con texto alternativo descriptivo y pie.
- Respaldo M5: `4567cf12684361ed6737a382c11ee020ae505a16`.
- No se modificaron párrafos técnicos ni advertencias. No se importaron pruebas de voltaje/probador incandescente.
- Pendiente QA Chromium 360/390/768/1366, revisión visual de capturas y Pages.

### Mockup M5 y QA específico — MAN-UX-AUD-128-M5-COAXIAL-FIGURE-01
- Se amplía mockup M5 con sección de identificación de cables y diagrama fuente para validar presentación editorial.
- QA Chromium verifica el activo en mockup y producción: exactamente una imagen, carga, alt no vacío y figcaption.
- Respaldos: mockup 3c42a233004870e362c107d947f769629290f8e4; QA 75b6b7705963fa01d8096a44435fb868f52ca783.
- La primera ejecución del commit de producción se mantiene separada; la nueva ejecución tras el mockup/script confirmará la versión final.


### MAN-UX114/117-AXE-TABLE-CONTRAST — incomplete de axe en tablas desplazables
- QA run 47108360094 reporta 0 violaciones axe y 0 hallazgos críticos/serios confirmados; M7 tiene cuatro iframes cross-origin con title, no auditables desde el origen del manual.
- M8 móvil y M10 móvil conservan un incomplete de color-contrast: axe no puede determinar el fondo porque las celdas están parcialmente recortadas por los wrappers horizontales accesibles.
- No se modifica el patrón de scroll ni se desactiva axe. Se añade cálculo explícito en Chromium del color computado de texto y fondo opaco efectivo para cada celda; umbral 4.5:1.
- Cobertura esperada: M8 18 celdas (8×2 + encabezados), M10 10 celdas (4×2 + encabezados), en 390 y 1366 px.
- Los incomplete originales se conservan en el reporte; el cálculo adicional aporta evidencia independiente y falla si alguna celda queda bajo umbral.


### Cierre MAN-UX114/117-AXE-TABLE-CONTRAST — 2026-12-03
- La instrumentación de Chromium calcula contraste de texto frente al fondo opaco efectivo en todas las celdas de las tablas M8/M10.
- Resultados: M8 18/18 celdas; M10 10/10; en 390 y 1366 px, todas superan 4.5:1. Ratio mínimo 13.57:1 y máximo 14.82:1.
- QA run 47109886548 SUCCESS: 0 violaciones axe, responsive 67/67, navegación 105/105; Pages SUCCESS.
- El incomplete axe móvil se conserva por el recorte horizontal que impide al algoritmo determinar el fondo; la verificación computada independiente confirma que no hay problema de contraste.
- Los cuatro iframes de M7 incluyen title, pero el contenido externo no puede inspeccionarse desde el origen del manual.
- No se modificó HTML/CSS ni se deshabilitó el scroll accesible.


### MAN-UX114/117-TABLE-SCROLL-HINT — indicación de desplazamiento en tablas móviles
- Capturas Chromium M8/M10 a 390 px muestran scroll horizontal correcto, pero la segunda columna aparece parcialmente recortada sin instrucción visible para deslizar.
- Se añade una indicación breve debajo de la tabla: «Desliza horizontalmente para ver todas las columnas.»
- Se replica en mockups M8/M10 y se amplía QA Chromium para comprobar visibilidad a 390 px y ocultamiento a 1366 px.
- No se cambia contenido, min-width, colores, contraste, wrappers ni accesibilidad de teclado.
- Respaldos exactos registrados en checkpoint MAN-CP-MAN-UX114-117-TABLE-SCROLL-HINT-START.
- QA pendiente.


### Cierre MAN-UX114/117-TABLE-SCROLL-HINT — 2026-12-03
- Se añadió «Desliza horizontalmente para ver todas las columnas.» bajo la tabla de fallas M8 8.1.2 y la tabla de versiones M10 10.5.
- La pista se muestra solo hasta 700 px; en escritorio permanece oculta.
- Se replicó en mockups M8/M10.
- QA run 47111390734 SUCCESS: 67/67 ejecuciones, 0 incidencias; navegación 105/105; axe 0 violaciones; Pages run 47111388237 SUCCESS.
- Capturas móvil de M8/M10 inspeccionadas; la pista queda debajo de la tabla, alineada a la derecha, sin superposición ni overflow.
- Se conserva scroll horizontal, contraste y foco de teclado.


### MAN-UX114/117 — cierre de inspección visual comparativa M1–M10 — 2026-12-03
- Rama: `redesign/manual-ux-2026-11-30`; HEAD base verificado: `98eba40cfd1dc2fcd06c37430ee015c5dee11f51`.
- Evidencia: Chromium run 47111390734, artefacto 15722008638; responsive 67/67 PASS, navegación/teclado 105/105 PASS, axe sin violaciones; Pages run 47111388237 SUCCESS.
- Revisión visual: mockups M1–M10 y páginas productivas M1–M10, viewports 390 y 1366 px. Se inspeccionaron hojas de contacto del conjunto y capturas individuales de los módulos representativos; las imágenes conservan relación con sus apartados, los encabezados se alinean a la izquierda, las tarjetas/avisos no se superponen y no se observan recortes generales ni overflow.
- Métricas productivas: 0 imágenes rotas, 0 alt ausentes, 0 errores JS/locales y 0 desbordamientos horizontales en los 20 escenarios M1–M10 × 390/1366.
- M8/M10: la pista «Desliza horizontalmente para ver todas las columnas» aparece en móvil y no en escritorio; se conserva el scroll accesible.
- Se descarta como falso positivo la aparente estrechez de M2–M5 en el visor de capturas: los PNG son de 1366 px y las reglas de sus contenedores establecen max-width de 1120 px.
- M7: cuatro iframes YouTube-nocookie titulados se ven negros en las capturas de Chromium. No se atribuye una causa ni se modifica su código; el contenido externo requiere validación de reproducción en Beta posterior al despliegue.
- Resultado: MAN-UX114/117 global COMPLETADA. No se justifican cambios HTML/CSS/JS; no se alteró contenido técnico ni se intentó resolver los iframes cross-origin desde axe.


### Cierre MAN-UX-PRESABERES-002 — QA Chromium M1 — 2026-12-03
- La estructura fuente 1.1–1.4 se conserva en orden; los cuatro encabezados tienen IDs únicos y el contenido suplementario existente permanece.
- QA run 47111390734: M1 HTTP 200 en 390/1366; sin overflow, imágenes rotas, alt ausentes, errores JS/consola ni fallos locales. Capturas móvil/escritorio inspeccionadas.
- Resultado: implementación + QA responsive/teclado aprobados; tarea COMPLETADA.

### Cierre MAN-UX-TOOLS-MULTIMETER-001 — QA Chromium M5 — 2026-12-03
- El recurso `m5_multimetro_digital.svg` carga en M5 y se presenta con alt descriptivo y nota «Ilustración referencial»; la fotografía original image13 con marca de agua se mantiene excluida.
- QA run 47111390734: M5 HTTP 200 en 390/1366; sin imágenes rotas, alt ausentes, overflow ni errores JS/consola/locales. Capturas móvil/escritorio inspeccionadas.
- Resultado: tarea COMPLETADA; no se modificó el SVG ni el HTML durante QA.

### Cierre MAN-UX-IMG-HEIGHT-002 — QA dimensional Chromium M1–M10 — 2026-12-03
- QA run 47111390734, 20 escenarios productivos (M1–M10 × 390/1366): cero imágenes editoriales fuera de 260 px, cero warning icons fuera de 34×34 px y cero remote icons fuera de 24 px.
- No se detectan imágenes rotas, alt ausentes ni overflow. Resultado: tarea COMPLETADA sin cambios CSS adicionales.

### MAN-UX-RECEPTION-012 — QA parcial M3 — 2026-12-03
- Chromium run 47111390734 valida M3 en 390/1366; capturas inspeccionadas, HTTP 200, sin overflow, imágenes rotas, alt ausentes ni errores JS/consola/locales.
- Navegación/teclado global 105/105 PASS. Lector de pantalla no ejecutado; se mantiene como pendiente explícito, sin bloquear tareas independientes.

### MAN-UX-IMG-FLOW-003 — auditoría visual inicial — 2026-12-03
- Revisión del JS confirma reglas conservadoras de layout: solo figuras dentro de `.text-block`; floats únicamente entre párrafos hermanos y sin captions adyacentes; horizontales, desconocidas o sin contexto quedan en bloque; grupos contiguos pasan a `.image-sequence`.
- El artefacto Chromium 15722008638 aporta 120 registros de contexto de imagen en producción M1–M10 a 390 px; no se encontraron gaps negativos ni solapamientos generales en capturas.
- Estado: QA visual responsive inicial PASS; revisión semántica individual pendiente. Sin cambios de código.


### Cierre MAN-UX-IMG-FLOW-003 — revisión semántica M1–M10 — 2026-12-03
- Se inspeccionaron los 120 registros imageContext del reporte Chromium para M1–M10 a 390 px y se contrastaron con capturas de producción móvil/escritorio.
- M2: modelos GPS, etiquetas, símbolos y botón de pánico aparecen junto al contenido correspondiente; M3: recepción, formulario, inspección y pasos visuales se mantienen en sus secciones; M4: lock/unlock inline dentro de los puntos de prueba; M5: herramientas, multímetro y figuras de seguridad bajo sus encabezados; M7: icono unlock inline en el texto de la instrucción; advertencias conservan su caja y contexto.
- Figuras horizontales/desconocidas/contextuales permanecen en bloque; secuencias M3 se mantienen agrupadas; figuras directas del panel no reciben floats; no se interrumpe texto ni se altera el orden DOM.
- Cero gaps negativos y cero solapamientos generales en capturas. No se encontró una incidencia reproducible; no se modificaron JS/CSS.
- Resultado: MAN-UX-IMG-FLOW-003 COMPLETADA.

### Cierre MAN-UX-STRUCTURE-004 — QA de estructura/navegación — 2026-12-03
- La decisión estructural mantiene M1–M10 sin migrar URLs/IDs; introducción en M1 y glosario en M10 §10.4 antes del control documental §10.5.
- Chromium navigation run 47111390734: 105/105 PASS; índice 360/1366 HTTP 200; TOC 10/10 grupos, enlaces generados y sin avisos; deep links M1–M10 abren acordeones y conservan hash; retorno al índice y paginación anterior/siguiente PASS.
- Capturas de índice de escritorio y drawer móvil revisadas. Resultado: tarea COMPLETADA sin cambios de código.

### Cierre MAN-UX-NUMBERING-001 — QA — 2026-12-03
- H1 M1–M10 presentan prefijos 1–10; acordeones mantienen numeración subordinada correcta.
- Chromium navigation run 47111390734: 105/105 PASS; 10 deep links y grupos TOC correctos. Tarea COMPLETADA.

### Cierre MAN-UX-SIDEBAR-INTRO-001 — QA visual — 2026-12-03
- Capturas index-1366 y search-open-390 revisadas; el párrafo de introducción del sidebar aparece justificado en escritorio y en drawer móvil, sin overflow.
- Navegación 105/105 PASS. Tarea COMPLETADA.

### MAN-UX-NAV-INDEX-001 — pendiente de prueba de retorno en escritorio
- El script actual valida el retorno al índice desde el drawer móvil y la carga inicial del índice en 360/1366; no verifica explícitamente que, tras volver desde un módulo en escritorio, el sidebar permanezca visible.
- Se prepara una aserción Playwright específica para el retorno de escritorio. No se modifica código productivo.


### MAN-UX-NAV-INDEX-001 — auditoría del hueco de prueba desktop — 2026-12-03
- Se inspeccionó scripts/qa/navigation-manual.cjs y el artefacto qa-navigation-manual-51 del run 47111390734.
- La suite actual prueba retorno al índice en viewport móvil (360 px), índice inicial en 1366 px, TOC 10/10, deep links M1–M10, búsqueda, teclado y paginación; resultado 105/105 PASS.
- Hueco confirmado: no hay aserción que navegue desde un módulo al índice en viewport 1366 y compruebe que el sidebar queda visible y el TOC se vuelve a cargar.
- Respaldo exacto del script: blob 6fc876b9bd3a50d511445c7ef6483f8e29074a6a.
- Alcance autorizado: añadir una prueba Playwright específica; no modificar HTML/CSS/JS productivo. El workflow qa-visual-manual.yml se activa con push del script.


### MAN-CP-MAN-UX-NAV-INDEX-001-IMPLEMENTED
- Fecha: 2026-12-03. HEAD base de implementación: f0e9934efeb48b636ecbe107da0e12aa30be9844.
- Se añade únicamente una prueba Playwright desktop en scripts/qa/navigation-manual.cjs; la aserción verifica retorno desde M1 al índice, sidebar visible, TOC 10 grupos/enlaces, sin overflow y sin errores JS.
- Respaldo exacto del script anterior: blob 6fc876b9bd3a50d511445c7ef6483f8e29074a6a.
- Código productivo sin cambios; workflow automático pendiente de ejecución.


### Cierre MAN-UX-NAV-INDEX-001 — retorno al índice en escritorio — 2026-12-03
- Se añadió una aserción Playwright en scripts/qa/navigation-manual.cjs. Chromium run 47120405152: 110/110 PASS.
- Desde M1 a 1366 px, el enlace de retorno abre /index.html; sidebar display:block/visible, width 280 px, aria-hidden=false; TOC busy=false, 10 grupos y 60 enlaces; scrollWidth=viewport=1366; cero errores JS.
- Captura index-return-desktop-1366.png inspeccionada. La tarea queda COMPLETADA.
- Workflow completo: responsive 67/67 PASS; navegación 110/110 PASS; Pages run 47120403215 SUCCESS. axe-core 0 violaciones/0 fatales, estado REVIEW por 3 nodos incomplete (iframes M7, tablas M8/M10); revisión manual de esos nodos permanece abierta.

### Cierre MAN-UX-INDICATORS-001 — QA visual de EPC y testigo de motor — 2026-12-03
- M3 390/1366 muestra EPC_CHECK.png junto al apartado de verificación de testigos, con alt y nota de variación por vehículo.
- M7 390/1366 muestra m7_testigo_motor.webp junto a su nota referencial; no se equipara EPC con Check Engine.
- Chromium run 47120405152: 0 imágenes rotas, alt ausentes, overflow o errores JS en M3/M7. Tarea COMPLETADA.

### MAN-UX-IMG-LOCK-001 — omisión visual M7 detectada — 2026-12-03
- En M7 §7.2.1 paso 4, «Accione el cierre remoto» no tiene icono lock; en §7.2.2 sí existe el icono unlock. El mockup M7 contiene ambos.
- Asset original lock disponible: blob 3fddedb439eec12475725e66aa8ce292cfea5b01; M7 respaldo actual: blob 1f5a34cc3cefe10ab0b044b89ae8c2e44e1da971.
- Se autoriza insertar únicamente el PNG lock inline junto a la acción existente. No modificar el texto ni el procedimiento.


### Implementación MAN-UX-IMG-LOCK-001 — icono lock M7 — 2026-12-03
- Cambio de un único punto en modulos/modulo7.html: se inserta assets/images/m7_sleep_mode_locks.png después de «Accione el cierre remoto» en §7.2.1 paso 4.
- Alt: «Icono del botón de cierre de seguros»; clase remote-control-icon. La instrucción de apertura de §7.2.2 mantiene m7_sleep_mode_unlocks.png.
- Comparación contra respaldo: M7 blob 1f5a34cc3cefe10ab0b044b89ae8c2e44e1da971; asset lock original blob 3fddedb439eec12475725e66aa8ce292cfea5b01.
- No se cambia texto, procedimiento ni CSS; QA Chromium responsive queda pendiente.


### Cierre QA MAN-UX-IMG-LOCK-001 / MAN-UX-PARTV-IMG-006C — 2026-12-03
- Chromium run 47121400697, M7 390/1366: lock PNG visible junto a «Accione el cierre remoto» en §7.2.1; unlock PNG permanece junto a la instrucción de apertura en §7.2.2; Sleep Mode y testigo de motor visibles.
- Ambas imágenes tienen alt contextual; 0 imágenes rotas, alt ausentes, overflow o errores JS. Capturas M7 móvil/escritorio inspeccionadas. Tareas COMPLETADAS.

### Cierre MAN-UX-WARN-CLASS-002 — inventario y QA — 2026-12-03
- Conteo actual en M1–M9: 17 cuadros, 13 con warning_icon1 (advertencia/peligro) y 4 con warning_icon (nota importante). El registro anterior de 12/15 cuadros queda supersedido por las incorporaciones posteriores.
- Chromium run 47121400697: cero desajustes de iconos, imágenes rotas, alt ausentes u overflow en 20 escenarios productivos. Clasificación visual conservada; no se cambió texto técnico.

### Cierre MAN-UX-DOC-CONTROL-001 — QA M10 — 2026-12-03
- M1: tabla histórica retirada; el acordeón de presaberes se conserva.
- M10 §10.5: una tabla, dos columnas y exactamente cuatro registros (1.0, 1.5, 1.6, 1.7); sin fechas ni autores. El glosario permanece en §10.4.
- Chromium run 47121400697: M10 390/1366 sin overflow, imágenes rotas ni errores; capturas móvil/escritorio revisadas. Tarea COMPLETADA.

### Cierre MAN-UX-RECEPTION-012 — Beta no bloqueante — 2026-12-03
- M3 responsive/teclado PASS en Chromium; lector de pantalla se traslada a la lista Beta posterior al despliegue. La validación Beta no bloquea la siguiente tarea.

### MAN-UX-RECEPTION-IMG-009F — hallazgo de legibilidad móvil — 2026-12-03
- El formulario m3_formato_orden_trabajo_recepcion.webp (1200×1031) se renderiza a 308×265 px en viewport 390; los campos pequeños no son cómodos de leer a tamaño de vista previa.
- Se propone un enlace accesible «Ver formulario ampliado» al recurso original, en una pestaña nueva; no se editará ni redibujará el formulario.
- Respaldo M3: blob 346443f3b66d5a981fe65b30f7b9004f885bc64a.


### Implementación MAN-UX-RECEPTION-IMG-009F — acceso ampliado — 2026-12-03
- Se mantiene la imagen WebP original y se añade un enlace visible «Ver formulario ampliado» en el mismo contenedor.
- El enlace abre el asset original en pestaña nueva con noopener/noreferrer y nombre accesible; no se transforma ni se altera el formulario.
- Se agrega una prueba Playwright en navigation-manual.cjs para verificar link, atributos, popup, HTTP/content-type y dimensiones naturales 1200×1031.
- Respaldo M3: blob 346443f3b66d5a981fe65b30f7b9004f885bc64a. Respaldo script: blob af219ab22cced139d88d802169071763f5f5b032.


### MAN-UX-RECEPTION-IMG-009F — corrección axe label-content-name-mismatch — 2026-12-03
- El enlace «Ver formulario ampliado» abre el WebP y navigation QA 115/115 PASS; responsive 67/67 PASS.
- axe-core detecta dos violaciones serias label-content-name-mismatch en M3, una por viewport (390/1366), porque aria-label «Abrir el formulario de orden de trabajo en tamaño original» no incluye el texto visible «Ver formulario ampliado».
- Se corrige retirando aria-label redundante; el texto visible del enlace será el nombre accesible nativo. No se altera el formulario ni su contenido.
- Respaldo M3: blob 85a70a233bb11c0ed68ca42606d6e1a406c7288c. Respaldo script: blob df14e15148b60b40c1a4941fb41369f695b1f9d9.


### MAN-UX-RECEPTION-IMG-009F — corrección axe aplicada — 2026-12-03
- Se elimina aria-label redundante del enlace «Ver formulario ampliado»; el texto visible se utiliza como nombre accesible nativo y coincide con el nombre anunciado.
- Se refuerza la prueba Playwright para comprobar visibilidad efectiva, texto, foco nativo, atributos de apertura segura y popup del WebP original.
- Backups anteriores al ajuste: M3 85a70a233bb11c0ed68ca42606d6e1a406c7288c; script df14e15148b60b40c1a4941fb41369f695b1f9d9.
- La auditoría anterior registró 2 violaciones serias label-content-name-mismatch en M3; se requiere nueva ejecución para confirmar 0.


### Cierre MAN-UX-RECEPTION-IMG-009F — formulario ampliado M3 — 2026-12-03
- Se conserva la vista previa y se añade enlace accesible al WebP original. El texto visible «Ver formulario ampliado» es el nombre accesible nativo; se retiró aria-label discordante.
- Navigation run 47125309976: 115/115 PASS; popup HTTP 200, image/webp, 1200×1031.
- Responsive run: 67/67 PASS, 0 imágenes rotas, alt ausentes, overflow, errores JS o consola.
- axe-core: 0 violaciones/0 críticas/serias; REVIEW por 3 incomplete (iframes M7, tablas M8/M10), incluidos en Beta post-despliegue.
- Pages run 47125307949 SUCCESS. Tarea COMPLETADA.


### Cierre QA visual M3/M5 — 2026-12-03
- M3 009C: m3_procedimiento_recepcion_vehiculo.webp y m3_identificacion_vehiculo.webp cargan y aparecen en el procedimiento y confirmación de identidad.
- M3 009E: m3_giro_llave_y_testigos.webp, m3_pedal_freno_arranque.webp y m3_boton_start_stop.webp aparecen junto a sus pasos de encendido/arranque.
- M3 IMG-MATRIX-004D: m3_protocolo_inspeccion_visual_interior.webp queda después del protocolo de inspección y antes de la siguiente sección.
- M3 009D: responsive validado; el cotejo de image23/image25 y collages 27–30 sigue pendiente de fuente, por lo que no se declara cerrado.
- M5 TOOLS-IMG-001: m1_herramientas_necesarias_1/2/3/5/6, m5_pelacables.webp, m5_multimetro_digital.svg y m5_cable_coaxial_fibra_optica.webp cargan en sus apartados. QA responsive cerrado; origen/licencia del multímetro y relación de relay image8 con M7 siguen pendientes.
- Run 47125309976: 67/67 responsive PASS; cero imágenes rotas, alt ausentes, overflow o errores JS/consola.


### Cierre MAN-UX-TOOLS-IMG-001 y transferencia image8 — 2026-12-03
- M5 responsive PASS en run 47125309976. `m5_multimetro_digital.svg` es original del proyecto (commit 18f5897e9b86a722294870d9f81e062262629f6f), sin recursos externos; la imagen con marca de agua no se publica.
- image8.jpeg de Parte V muestra la parte posterior de la caja de fusibles/conector y conductores; no es un relé. El contexto es bomba/fusilera. Se asigna a M7 en MAN-UX-PARTV-IMG-006D como medio complementario, no como pinout universal; su publicación permanece sujeta a OEM/derechos.
- La tarea M5 queda COMPLETADA. La revisión de image8 se mantiene en la tarea M7 006D.


### MAN-UX-SOURCE-EXTRACT-TRIGGER-001 — inicio — 2026-12-03
- Los cuatro archivos nuevos (Dashcam JC371 Manual v2 y GPS Tracker ST, DOCX/PDF) se añadieron en commit 8279f285. El workflow de extracción no se disparó porque el filtro de rutas no incluye `documentos/fuentes/**`.
- Se añadirá ese patrón a `on.push.paths` y un artefacto secundario solo con texto/TSV para revisar el contenido y trazabilidad sin descargar el paquete completo de medios.
- La ejecución debe preservar el estado ya integrado de M3/M5/M7; los integradores deben reconocer los recursos existentes y no crear duplicados.


### Implementación MAN-UX-SOURCE-EXTRACT-TRIGGER-001 — 2026-12-03
- `.github/workflows/extraccion-fuentes.yml` incluye `documentos/fuentes/**` en el filtro de push.
- Se mantiene el paquete completo y se añade un artefacto ligero `fuentes-texto-trazabilidad` con TXT/TSV.
- La modificación permite extraer los documentos Dashcam JC371 Manual v2 y GPS Tracker ST añadidos en commit 8279f285.
- Backup workflow anterior: blob 9ae4722228b0f88e2a257ccbb61dd721c211e51b. Nuevo blob: 52476c81308b1f460aefac23f302eb1448edabe4.
- Pendiente: verificar Actions, artefactos y que las integraciones idempotentes no modifiquen M3/M5/M7.



## Registro inicial de nuevas solicitudes — 2026-12-03
Rama auditada: redesign/manual-ux-2026-11-30. HEAD previo: d2d2b2e262ece745dd898411d863627e30ada3c6.
- Se registran ocho tareas atómicas en documentos/gestion/Tareas_activas_26.md: retirada de comandos SMS/programación interna GPS; módulo ST-907; módulo Dashcam JC371; normalización de tamaño de cuatro imágenes; sustitución del formulario duplicado; altura de dos imágenes; retirada de una frase redundante lock/unlock; alineación horizontal de imágenes 21/22 sin reducir tamaño.
- Fuentes declaradas presentes: documentos/fuentes/GPS Tracker ST.docx/.pdf y Dashcam_JC371_Manual_v2.docx/.pdf. La extracción en run 47129713277 confirmó TXT y carpetas de medios para ambos pares, con 15 páginas PDF JC371 y 2 páginas PDF ST; los artefactos no se publicaron porque un integrador posterior falló.
- No se cambia aún contenido productivo. Las dimensiones, ubicación exacta del texto SMS, consumidores de imágenes y duplicados se auditarán antes de editar.
- Requisito de seguridad de contenido: no convertir comandos de un modelo en instrucciones universales; el futuro módulo ST-907 deberá expresar separación física de la unidad principal y alimentación constante/segura, con cada detalle contrastado con la fuente.
- El README.md indicado no se encuentra en la raíz de la rama; existe README.txt. Se debe revisar README.txt en la siguiente lectura de contexto.
- Evidencia: run 47129713277, job extract. Extracción textual, mapa de imágenes (296 referencias) e inventario de medios (645 filas, 0 errores) PASS; bloqueo posterior en scripts/integrar_imagenes_seguridad_m3.py: ancla de encendido ausente o duplicada.


## Auditoría MAN-IMG-ALIGNMENT-001 — 2026-12-03
- Auditoría detallada, dimensiones nativas, hashes, selectores CSS, referencias y propuestas: documentos/gestion/Auditoria_MAN-IMG-ALIGNMENT-001.md.
- MAN-IMG-SIZE-ALIGN-001: las cuatro infografías M3 tienen dimensiones nativas distintas; tres heredan altura fija 260 px y la infografía de recepción usa altura automática limitada a 82vh/900px. Se requiere unificar límites de presentación con el formulario de referencia sin modificar archivos raster.
- MAN-IMG-FORM-REPLACE-001: el PNG 1294×1112 y WebP 1200×1031 muestran el mismo formulario; PNG referenciado una vez en M3 §3.1.2 y WebP una vez en §3.1.4 más enlace ampliado. Se propone una sola presentación WebP canónica en §3.1.2 y retirar la segunda presentación. PNG histórico no se elimina hasta descartar consumidores externos a M1–M10.
- MAN-IMG-HEIGHT-001: tres imágenes de encendido usan la misma regla CSS (120px escritorio/100px móvil); solo falta una aserción automatizada, no un cambio CSS.
- MAN-REMOTE-ICON-COPY-001: párrafo redundante único en M3 §3.1.7; los iconos operativos de M4/M7 se conservan.
- MAN-IMG-PAIR-001: imágenes 21/22 son contenedores separados; .image-sequence apila en móvil. Requiere wrapper horizontal dedicado con scroll interno accesible y altura 260px sin escalar.
- La búsqueda M1–M10 posterior a la retirada SMS encontró 0 comandos AT/APN/servidor/frecuencia.


### Implementación MAN-IMG-SIZE-ALIGN-001 — 2026-12-03
- assets/css/style.css: las cuatro clases de infografía M3 comparten límites del formulario de referencia (ancho máximo 680px, alto máximo min(82vh,900px), width/height auto y object-fit contain); en móvil max-width 100% y max-height none.
- Se eliminan reglas individuales redundantes de esas infografías, el bloque duplicado MAN-UX110 y el bloque específico previo de recepción. Archivos raster y HTML no se modifican.
- scripts/qa/visual-manual.cjs agrega aserciones de igualdad de límites CSS calculados para las cuatro infografías y de alturas 120px escritorio/100px móvil para las tres imágenes de encendido.
- Backups CSS/QA: a7076183714c802902c3f299ed63e776a26b400f / 1e53bb4bc8d60ffcf894f3b54405f1351be21dd2. Nuevos blobs: 0cd0b0234e753299c4b30c4996bf9842fde4487c / 3ff566ba35a06e8062d097662fc6da14b9c1732f.
- Pendiente: Code Review final, Actions responsive, inspección de capturas y Pages.


### Implementación MAN-IMG-FORM-REPLACE-001 — 2026-12-03
- M3 §3.1.2 reemplaza el PNG m1_inspeccion_de_vehiculo_5.png por el WebP canónico m3_formato_orden_trabajo_recepcion.webp y mantiene alt contextual.
- El enlace «Ver formulario ampliado» se ubica junto a la única presentación; target=_blank y rel=noopener noreferrer.
- Se retira la presentación repetida de §3.1.4; se conserva la infografía de procedimiento de recepción.
- El PNG antiguo se conserva físicamente; búsqueda M1–M10 no encuentra referencias, pero no se declara libre de consumidores fuera de esos módulos.
- QA añade aserción de una única instancia WebP, imagen cargada y enlace de ampliación visible/seguro. Pendiente Actions.
- Backup M3 e445333b34cfc45a1f748b9c9d60444e18684ef9; QA 3ff566ba35a06e8062d097662fc6da14b9c1732f. Nuevos blobs M3 3625f223092bdc9211638132e4445e0601ca365a; QA 78a6d85be735b5b67832c5186a0a7584de2a7a2f.


### Implementación MAN-IMG-PAIR-001 — 2026-12-03
- M3 §3.1.8.1 incorpora una región .inspection-image-pair con tabindex=0 y etiqueta accesible; contiene las imágenes 21/22 en una sola fila.
- CSS usa flex-wrap:nowrap, overflow-x:auto interno, altura 260px, width:auto y max-width:none; en móvil se desplaza la región, no el documento.
- QA verifica carga de ambas imágenes, altura 260px, misma coordenada vertical, foco de teclado, scroll interno móvil y ausencia de overflow del documento.
- Backups M3/CSS/QA: 3625f223092bdc9211638132e4445e0601ca365a / 0cd0b0234e753299c4b30c4996bf9842fde4487c / 78a6d85be735b5b67832c5186a0a7584de2a7a2f.
- Nuevos blobs: b9bf3c675b9d3d40b552ac479a4bc1f43d8b3d35 / 5172b4f0e377c4dd7f9dcdfc189add51d5444111 / 5df3cf8725e84a81de0b453cf9735673baff1820. QA pendiente.


### Implementación MAN-REMOTE-ICON-COPY-001 — 2026-12-03
- M3 elimina el único párrafo redundante «Referencia del control remoto: …» con las dos imágenes inline lock/unlock.
- Se conservan la fotografía de controles y las referencias operativas independientes en M4/M7. Verificación estática confirma que los recursos lock/unlock continúan presentes en ambos módulos.
- QA visual agrega aserción para impedir que el párrafo vuelva a aparecer en M3. Pendiente Actions.
- Backups M3/QA: b9bf3c675b9d3d40b552ac479a4bc1f43d8b3d35 / 5df3cf8725e84a81de0b453cf9735673baff1820. Nuevos blobs: 382f94d2f58d7b66da6ef01460c7ffb4f41078fa / 9ad8b6752275227046cd6316b39ffa08d16d45db.


### Corrección del test MAN-IMG-FORM-REPLACE-001 — 2026-12-03
- Run 47137406802 detectó que la aserción contaba también m1_inspeccion_de_vehiculo_4.png, un ejemplo de orden distinto que debe conservarse, por compartir la clase img-formulario-orden.
- La producción está correcta: existe una sola imagen objetivo m3_formato_orden_trabajo_recepcion.webp y un único enlace ampliado. La aserción se ajusta para filtrar por nombre de archivo canónico y no clasificar el otro ejemplo como duplicado.
- Se aplica el mismo filtro al selector de métricas de límites para que mida solo el formulario consolidado.
- Backup QA: 9ad8b6752275227046cd6316b39ffa08d16d45db. Nuevo blob QA: 0365a00272e827116b0f13a7238a481db8e6098b.


### Resultado de QA del bloque MAN-IMG-ALIGNMENT — 2026-12-03
- GitHub Actions run 47138604866: 67/67 PASS; suites navegación/teclado y axe-core SUCCESS; Pages run 47138598679 SUCCESS.
- Cuatro infografías con límites iguales al formulario en 390/1366 px; archivos raster intactos.
- Formulario canónico: una imagen WebP, cargada, enlace ampliado con target _blank y rel noopener noreferrer.
- Tres imágenes de encendido: alturas 100px móvil/120px escritorio.
- Pareja 21/22: región accesible, ambas cargadas en la misma fila, 260px de alto; en móvil scrollWidth 812px frente a clientWidth 308px, sin overflow del documento.
- Frase redundante de control remoto: 0 apariciones M3; M4/M7 mantienen sus iconos operativos.
- Capturas M3 390/1366 inspeccionadas. Se agrega hint móvil de scroll con aria-describedby; QA de esta mejora pendiente.


### Cierre MAN-IMG-ALIGNMENT-001 — 2026-12-03
- Run final 47139830559: 67/67 PASS; navegación/teclado y axe-core SUCCESS; Pages 47139825964 SUCCESS.
- Hint de desplazamiento móvil validado: texto visible solo móvil, aria-describedby correcto; scrollWidth 812/clientWidth 308 a 390px; imágenes 21/22 cargadas en una fila de 260px. En 1366px ambas aparecen juntas y hint oculto.
- Cierra el bloque: MAN-IMG-SIZE-ALIGN-001, MAN-IMG-FORM-REPLACE-001, MAN-IMG-HEIGHT-001, MAN-REMOTE-ICON-COPY-001 y MAN-IMG-PAIR-001.


### Cierre MAN-UX-005 — inspección de ocho figuras pendientes (2026-12-04)
- Se inspeccionaron en Chromium las ocho figuras pendientes: M3 `m1_inspeccion_de_vehiculo_21/22.png`; M4 `m2_empalmes_3/6.png` y `m2_uso_de_terminales_remachables_2/4/7.png`; M7 `m2_configuracion_del_relee_4.png`.
- M3 _21/_22 están en una región horizontal accesible en móvil con hint visible. M4 empalmes y terminales restantes están en contexto correcto.
- M4 `m2_uso_de_terminales_remachables_2.png` y M7 `m2_configuracion_del_relee_4.png` son el mismo blob; la foto muestra un ejemplo L200 2025. Se retiró la referencia duplicada de M4 y se conservó en M7, donde el texto anterior identifica el modelo.
- Commit funcional: d71fa0c684ed08ae26cd0af8fa1ad1be09ceff90. QA 47327144457 SUCCESS: 71/71 responsive, 129/129 navegación/teclado, 0 violaciones axe; Pages 47327142626 SUCCESS.
- MAN-UX-005 queda cerrada con 79/79 figuras técnicas inspeccionadas y 10 iconos warning decorativos preservados.

### Cierre QA MAN-UX-TOOLS-DETAIL-007 y MAN-UX-RECEPTION-008 (2026-12-04)
- M5 uso correcto/precauciones y M3 recepción/inspección superan QA global: responsive 71/71, navegación 129/129, axe 0 violaciones; Pages SUCCESS.
- M3 contiene solicitud de llaves y documentos (revisión vehicular/permiso de tránsito), aseguramiento del área y procedimientos diferenciados de llave mecánica/Smart Key.

### Auditoría MAN-UX-003 — arquitectura actual suficiente (2026-12-04)
- Árbol de 558 archivos, sin truncamiento. Raíz con solo index.html y README.txt; assets/css, assets/js, assets/images; documentos/fuentes y documentos/gestion; 12 módulos; presentaciones; scripts y workflows separados.
- Los dos PDFs `documentos/Manual Borrador.pdf` y `documentos/fuentes/Manual Borrador.pdf` comparten blob SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`. Se conservan ambas rutas por referencias históricas no auditadas.
- Pages y QA de rutas/nav/responsive pasan en la estructura actual. No se recomienda mover archivos; MAN-UX-003 se cierra sin migración.


### MAN-UX-PARTV-IMG-006E — correlación de QR con videos ya embebidos en M7 (2026-12-04)
- Se cotejaron los cuatro IDs decodificados en Parte V contra los `iframe src` de `modulos/modulo7.html`; coincidencia exacta 4/4:
  - image10 / `gukqmK_ywoU`: bomba de combustible, método tradicional; contexto DOCX describe comportamiento de línea tradicional.
  - image11 / `Cn7qpCiL9WU`: bomba de combustible, tipo ignición.
  - image12 / `qtF-RcteLsk`: identificación de líneas y Sleep Mode; contexto DOCX describe alimentación temporizada y reposo de módulos.
  - image29 / `IfSSr1jprfs`: métodos de apagado en motocicletas; contexto DOCX describe consideraciones de botón de apagado/alternativas.
- Los cuatro videos ya están representados en M7 por bloques titulados; no insertar QR ni duplicar enlaces.
- Esta comprobación valida correspondencia de ID y contexto, no disponibilidad actual, contenido íntegro, licencia ni autorización de distribución. El QA axe mantiene `frame-tested` incomplete para iframes de terceros; no se declara validación externa.
- Decisión: mantener los embeds actuales sin cambios; solicitar/obtener confirmación de disponibilidad, contenido y autorización antes del cierre final.


### Aclaración de alcance MAN-UX-CUT-METHODS-005 — M7 §7.1 frente a §7.5 (2026-12-04)
- Se detectaron en M7 §7.1 descripciones y asignaciones de terminales del relé de cinco pines, incluida una configuración específica Mitsubishi L200 2025. No deben confundirse con los métodos nuevos de Parte V 6.5.1–6.5.5.
- La fuente Parte IV, párrafos 106–107, ya contiene una conexión específica de conductores blanco/café a terminales 85 y 30; M7 §7.1 conserva contenido fuente previo y presenta una advertencia visible: esquema ilustrativo/no universal, validar diagrama del fabricante por marca-modelo-año y no intervenir sistemas críticos. El caso L200 está identificado como ejemplo particular.
- M7 §7.5, que corresponde al resumen seguro de Parte V, contiene solo criterios generales para Push Start, bomba, ignición, bloqueo de arranque y motocicletas; no incorpora pinouts, colores, ubicaciones ni pasos de corte. Incluye condiciones de detención/escalamiento y referencia a M9.
- Decisión: no retirar contenido de Parte IV dentro de la tarea de Parte V. Mantener la distinción de alcance; cualquier revisión futura del pinout fuente de Parte IV requiere una tarea técnica/OEM separada. No se añaden conexiones nuevas.
- QA run 47327144457: M7 0 violaciones axe en 390/1366; queda un `frame-tested` incomplete por iframes externos. No equivale a validación del contenido de los videos.

### Cierre QA MAN-UX-PRESABERES-002 y MAN-UX-TOOLS-003A (2026-12-04)
- M1 presaberes: los cuatro apartados fuente permanecen en orden; axe 0 violaciones y 0 incomplete en 390/1366; responsive y navegación global PASS. MAN-UX-PRESABERES-002 queda COMPLETADA.
- M5 multímetro 003A: descripción segura y advertencia sobre escalas de resistencia/corriente en circuitos energizados están presentes; QA global responsive/axe PASS. 003A queda COMPLETADA. La figura original image13 con marca de agua sigue excluida; 003B permanece bloqueada por derechos/procedencia.


### Corrección de estado MAN-UX-IMG-MATRIX-004B — infografía M3 image16 (2026-12-04)
- La auditoría histórica 004B afirmaba que la infografía Parte II image16 no estaba publicada. La revisión actual de `modulos/modulo3.html` confirma que sí está integrada en la línea 172 como `assets/images/m3_aseguramiento_area_trabajo.webp`, con alt que describe las cinco verificaciones.
- El asset se incorporó en commit `b92122d4f21f9e8a18b24aae8fb183c7765a3a4e` («feat(MAN-UX-IMG-MATRIX-004C): publicar infografía original en M3»), por lo que la limitación de acceso binario registrada en 004B quedó resuelta posteriormente.
- QA posterior del sitio completo: run 47332026121 SUCCESS; jobs de responsive, navegación/teclado y axe-core completados con éxito. No se afirma revisión manual de cada detalle visual del arte original.
- Estado corregido: image16 está publicada; no crear una segunda copia ni mantenerla como pendiente. La matriz 004B queda supersedida por la integración 004C y este registro de corrección.


### Cierre de QA de navegador — MAN-UX-RECEPTION-008 (2026-12-04)
- HEAD probado: `d71fa0c684ed08ae26cd0af8fa1ad1be09ceff90`.
- Run `47327144457` SUCCESS: responsive 71 ejecuciones PASS/0 incidencias; navegación/teclado 129/129 PASS; axe-core 26 escaneos, 0 violaciones y 0 hallazgos críticos/serios.
- M3 a 390 y 1366 px: HTTP 200, 0 violaciones y 0 incomplete. El informe global queda REVIEW por incomplete en M2, M7, M8, M10 y M12; no se declara cerrada la accesibilidad global.
- Pages build/deployment del HEAD probado: run `47327142626` SUCCESS.
- Se cierra la aceptación automatizada de MAN-UX-RECEPTION-008. La prueba física de recepción y la comprobación manual con lector de pantalla permanecen en Beta; no se simularon.


### Cierre QA de navegador — MAN-UX-EDT-140 (2026-12-04)
- HEAD productivo probado: `0f434938ca3cb1b274941217bec7e3bc6193f18b`; el archivo M6 contiene el acordeón 6.4 `m6-higiene-limpieza` y conserva los apartados 6.1–6.3.
- QA run `47332026121` SUCCESS: responsive 83 ejecuciones, 0 incidencias; M6 a 390/768/1366 px, HTTP 200, sin overflow, imágenes rotas, alt ausentes ni errores JS.
- axe-core: M6 a 390/1366 px con 0 violaciones, 0 hallazgos críticos/serios y 0 incomplete. El informe global permanece REVIEW por incomplete en M2/M7/M8/M10/M12.
- Navegación/teclado del mismo run: SUCCESS; Pages build/deployment `47332023819` SUCCESS.
- Se cierra la validación automatizada del acordeón 6.4. No se declara completada la prueba física de limpieza ni lector de pantalla; permanecen en Beta.


### Cierre QA de navegador — MAN-UX-IMG-073 (2026-12-04)
- Run `47332026121` SUCCESS: responsive 83 ejecuciones, 0 incidencias; M3/M4/M7 incluidos a 390/768/1366 px, sin imágenes rotas ni atributos alt ausentes.
- axe-core: M3/M4 sin incomplete en 390/1366; M7 sin violaciones ni hallazgos críticos/serios, pero mantiene 1 `frame-tested` incomplete por iframe externo. No declarar accesibilidad global cerrada.
- Navegación/teclado SUCCESS; Pages `47332023819` SUCCESS.
- Se cierra la validación automatizada de presencia de alt y rutas. La prueba manual con lector de pantalla permanece pendiente de Beta.
# Auditoría de correspondencia — MAN-SRC-074

- Fecha: 2026-12-04.
- Rama: redesign/manual-ux-2026-11-30; HEAD auditado: f767fc7dbf974493f7c6466b8d7fa5b666c750eb.
- Fuente: Modulo1_Presentacion_2_Recepcion_e_Inspeccion.pptx, diapositivas 5–13, recuperada desde Library y renderizada para inspección visual.
- Destino correcto: modulos/modulo3.html (M3 «Preparación/Recepción»). modulos/modulo2.html es «Sistemas GPS» y no es el destino de este flujo; la referencia anterior a M2 en la auditoría preliminar era una asignación equivocada.
- M3 SHA: 7604d76307f9be1e535455397e0528713b431339.

## Cotejo fuente → M3

| Fuente PPTX | Contenido confirmado | M3 actual | Estado |
|---|---|---|---|
| Diap. 5 — Paso 3, asegurar área | Vehículo estacionado; puertas abren completamente; sin tránsito de personas; sin reparación/lavado/instalación simultánea; capacidad de encendido | Líneas 161–170: preparación del área y cinco verificaciones enumeradas | COMPLETO 5/5 |
| Diap. 6 — Paso 4, inspección interior | Tablero, paneles/cubiertas, empaques de puertas, asientos/alfombrado, consola, tapicería del techo, palanca de cambios y parabrisas interior | Líneas 193–206: lista con los ocho elementos; añade comprobación de limpieza/movimiento/ajuste de asientos | COMPLETO 8/8 |
| Diap. 7 — pertenencias/evidencia | Pertenencias visibles; daños/faltantes; documentar anomalías y conservar evidencia | Líneas 207–214: pertenencias visibles, registro obligatorio en orden y evidencia fotográfica | COMPLETO |
| Diap. 8 — procedimiento de encendido | Freno de parking; transmisión neutral o P; freno/embrague cuando corresponda; encendido; observar testigos | Líneas 232–267: preparación, parking, P/neutral, freno/embrague, llave mecánica/Smart Key y registro de testigos | COMPLETO en estructura |
| Diap. 9 — testigos | Registrar los testigos que permanecen encendidos | M3 incluye paso de observación y registro de testigos | PRESENTE |
| Diap. 10 — funciones eléctricas | Revisar funciones disponibles y registrar anomalías | M3 conserva el apartado de funciones e imágenes correspondientes | PRESENTE |
| Diap. 11–12 — inspección física | Interior/exterior y condición inicial | M3 contiene inspección interior/exterior y registro de daños/faltantes | PRESENTE |
| Diap. 13 — comunicación/firma | Informar observaciones, contacto, firma y autorización para iniciar | M3 contiene comunicación, contacto, firma e inicio | PRESENTE |

## Revisión Smart Key

- La presentación PPTX, diapositiva 8, indica una pulsación del botón de arranque manteniendo el freno y el embrague si corresponde.
- El PDF fuente de recepción describe además la activación del modo de ignición mediante dos pulsaciones sin pisar pedales antes de revisar testigos.
- M3 distingue ambas acciones: activar modo de ignición para revisar testigos y luego arrancar con freno/embrague. No se detecta una instrucción inventada por el HTML, pero los pasos exactos pueden variar según el sistema Smart Key.
- **No se declara validación OEM.** Mantener la advertencia de seguir el procedimiento del fabricante y solicitar confirmación técnica para el modelo concreto antes de usar la secuencia como instrucción universal.

## Decisión

1. No añadir contenido duplicado a M2; el destino correcto es M3.
2. No modificar HTML: todos los puntos editoriales de diapositivas 5–13 ya están representados en M3.
3. Corregir la asignación histórica M2→M3 en el registro.
4. Cerrar la correspondencia editorial de MAN-SRC-074; mantener abierta únicamente la confirmación OEM/autoridad técnica de Smart Key, coordinada con MAN-SRC-079.


### MAN-UX-PARTV-IMG-006E — cierre de cotejo visual
- En HEAD `f6cb59368b3bf4b1bfd8de382350e7e994df2642`, 31 medios de Parte V quedan cotejados individualmente con su contexto DOCX y destino potencial; decisiones y restricciones en `Matriz_imagenes_Parte_V.md`.
- QR integrados: QA `47347303505` SUCCESS, cuatro frames HTTP 200/cargados/playerReady; reproducción audiovisual no certificada. Pages `47347302631` SUCCESS.
- image13 compuesta excluida; lock/unlock ya representados por iconos individuales. image14 ya publicada como `m7_testigo_motor.webp`; image24 duplicado exacto del warning existente.
- Fusileras, relés, BCM y CDI no se publican sin OEM/modelo/configuración y derechos. Sin cambios HTML/assets.



### MAN-UX-PARTV-IMG-006E — cotejo Parte V
- Auditoría visual individual y contexto DOCX de los 31 medios completados; QR integrados y verificados por QA runtime (run `47347303505` SUCCESS, 84/84, HTTP 200/frame cargado). Reproducción audiovisual manual no certificada.
- image13 compuesta excluida; iconos lock/unlock individuales ya existentes. image14 ya publicada como `m7_testigo_motor.webp`. image24 duplicado de warning existente.
- Diagramas/fotografías de fusileras, relés, BCM/CDI permanecen retenidos hasta validación OEM por modelo/configuración y procedencia/derechos. No cambiar HTML/assets por inferencia.
- Próxima: `MAN-UX-INTRO-IMG-001`, continuar auditoría global Parte I y correspondencia de fuentes/módulos.



### MAN-UX-INTRO-IMG-001 — reauditoría M1 posterior a restauración (2026-12-04)
- HEAD auditado: `18f09da543c6cb1b840c5ad25624bc57b88726b8`; archivo `modulos/modulo1.html`, blob `c0ec5194ab0e29665bf486b0b08f08e5cee2def6`.
- La introducción ocupa una sección semántica visible antes del primer acordeón: cuatro párrafos, `h2` con `aria-labelledby` e ID único. El texto coincide con la restauración registrada contra PDF maestro p. 5; no requiere otra inserción.
- Presaberes 1.1.1–1.1.4 aparecen en orden dentro del acordeón 1.1. El material suplementario posterior se conserva; la subfase específica MAN-UX-PRESABERES-002 ya fue implementada y revisada estáticamente.
- M1 contiene una única imagen: `warning_icon.png` en el bloque de advertencia de 1.2.2. Es decorativa (`alt=""`), no hay imagen informativa pendiente dentro de M1. No crear una figura en M1 por el solo hecho de que existan medios en Parte I; los destinos de los 14 medios fueron asignados a portada/M2/M5 o excluidos por privacidad, duplicidad, marca de agua o derechos.
- QA navegador del run `47349228619` (workflow SUCCESS): M1 producción HTTP 200 a 390/768/1366 px; ancho de documento igual al viewport, cero overflow horizontal, cero imágenes rotas, cero alt ausentes, cero errores de página/consola. Un alt vacío corresponde al icono decorativo de advertencia. Pages run `47349227199` SUCCESS.
- Evidencia visual más reciente: artifact `15849896060`, reporte `qa-visual-manual-150/report.json`; suite global 84 ejecuciones PASS, 0 incidencias.
- No se modifica HTML/CSS ni assets. Pendiente: lector de pantalla manual/Beta y cotejo global restante de fuentes/módulos. La revisión de M1 no cierra MAN-UX-INTRO-IMG-001.



### MAN-UX-GLOBAL-IMG-009 — inventario inicial M9–M12
- M9: un icono decorativo; M10: cero imágenes; M11: dos recursos ST-907; M12: 26 referencias Dashcam JC371 con al menos una repetición de asset.
- Próxima fase: recuperar relaciones/medios de `GPS Tracker ST` y `Dashcam_JC371_Manual_v2`, cotejar cada imagen única, alt, derechos y datos personales.
- No se modifica producción hasta confirmar una brecha. Auditoría/plan en `Auditoria_MAN-UX-GLOBAL-IMG-009.md` y `Plan_MAN-UX-GLOBAL-IMG-009.md`.



### MAN-UX-DASHCAM-AI-010 — revisión de medios con advertencia IA
- M12 publica imágenes que en el DOCX llevan alt con «El contenido generado por IA puede ser incorrecto», incluidas figuras asociadas a OBD2, masa, fusibles y cámara adicional. No se toman como evidencia técnica hasta cotejar PDF/manual oficial.
- Duplicados exactos image26/image28 y image27/image29; la segunda pareja aparece dos veces en M12. No retirar sin validar contexto.
- Auditoría/plan: `Auditoria_MAN-UX-DASHCAM-AI-010.md`, `Plan_MAN-UX-DASHCAM-AI-010.md`. Sin cambios de producción.



### MAN-UX-DASHCAM-ALT-011 — corrección puntual M12
- Respaldo M12: `ee311e8ac661061c3700653f7f47529b6123284d`; blob original `ee311e8ac661061c3700653f7f47529b6123284d`.
- Se eliminará una figura consecutiva duplicada (image27/image29 SHA idéntico), se corregirán los alt de carretera/indicadores LED y se retirará una cadena OCR que no existe en el párrafo DOCX.
- Sin cambios de assets ni contenido técnico. Auditoría/plan en `Auditoria_MAN-UX-DASHCAM-ALT-011.md` y `Plan_MAN-UX-DASHCAM-ALT-011.md`.



### MAN-UX-GLOBAL-IMG-009 — avance M11 (ST-907)
- El PDF fuente muestra cinco recursos; M11 publica dos: referencia de unidad/arnés y formulario de orden de trabajo.
- La imagen de arnés está asociada a una tabla de pines/colores específica ST-907; no generalizar a otros trackers.
- El formulario de orden de trabajo se conserva como figura ilustrativa dentro de la sección M11.
- M11 corregido y validado en MAN-UX-ST907-IMG-014. Auditoría: `Auditoria_MAN-UX-GLOBAL-IMG-009.md`.



### Cierre MAN-UX-DASHCAM-ALT-011 — M12 verificación celular
- Se elimina una figura duplicada exacta image27/image29; se corrigen alt de la vista de carretera y del diagrama de LEDs; se retira del párrafo la cadena OCR no presente en el DOCX.
- Comparación contra respaldo exacto y revisión estática PASS; solo M12 cambia (+4/-4).
- QA run `47355223257` SUCCESS: 84 ejecuciones/0 incidencias; M12 390/768/1366 HTTP 200, sin overflow, imágenes rotas, alt ausentes ni errores JS. Navegación SUCCESS; axe 0 violaciones (M12 móvil conserva 1 incomplete no concluyente de contraste en celdas parcialmente cubiertas); Pages `47355222269` SUCCESS.
- Las advertencias automáticas en alt del DOCX no prueban por sí solas que el medio sea generado por IA; se requiere revisión visual/procedencia y validación técnica independiente.



### Formulario de orden de trabajo M12
- La figura se conserva como formulario ilustrativo en su sección del manual.
- El texto alternativo describe la función del formulario y no transcribe sus campos.


### MAN-UX-IMG-LOCK-001 — cierre verificado (2026-12-04)
- M7 usa `m7_sleep_mode_locks.png` junto a la instrucción de cierre y `m7_sleep_mode_unlocks.png` junto a la instrucción de apertura; recursos presentes, alts contextuales y una referencia de cada uno.
- No se utiliza el WebP combinado. QA responsive/navegación/axe y Pages verificados en run `47365727349`.


### MAN-UX-DOC-CONTROL-001 — cierre verificado (2026-12-04)
- M1 conserva `intro_manual_borrador_i` y su acordeón de presaberes; la tabla de versiones se retiró de M1.
- M10 incorpora el acordeón 10.5 después de 10.4, con exactamente las versiones 1.0, 1.5, 1.6 y 1.7 en dos columnas, sin fechas/autores.
- Chromium QA run `47365727349`: M10 HTTP 200 en 390/768/1366, sin overflow, imágenes rotas, alt ausentes ni errores; navegación 156/156 PASS; Pages SUCCESS.


### MAN-UX-WARN-CLASS-002 — ampliación de inventario (2026-12-04)
- Se revisaron 21 cuadros `.warning-box` de M1–M10. Clasificación: 17 advertencias y 4 notas importantes.
- Se detectan dos cuadros de M4 sin icono: batería/sistemas de seguridad y advertencia técnica de CDI/ECU/bobina. Ambos requieren `warning_icon1.png`.
- No se modifican textos ni procedimientos. Respaldo M4 blob `51a23c246381778f6809b887f563bc4ca528f403`.


### MAN-UX-WARN-CLASS-002 — implementación (2026-12-04)
- M4 incorpora `warning_icon1.png` en sus dos cuadros de riesgo que carecían de icono.
- Sin cambios de texto, procedimientos, CSS ni otros módulos. QA pendiente.


### MAN-UX-NAV-INDEX-001 — cierre verificado (2026-12-04)
- Run `47365727349`: 156/156 comprobaciones PASS. El retorno al índice desde M1 conserva sidebar y TOC visibles en escritorio; captura revisada. Móvil mantiene drawer responsive.
- Deep links M1–M12, búsqueda, foco/teclado, anterior/siguiente y retorno al índice sin excepciones JS.


### MAN-UX-WARN-CLASS-002 — cierre (2026-12-04)
- M1–M10: 21/21 cuadros con icono; 17 advertencias y 4 notas importantes.
- Code Review: diff de producción limitado a dos inserciones de icono en M4; contenido técnico y estilos intactos.
- Chromium responsive 84/84 PASS; M4 390/768/1366 sin overflow, imágenes rotas, alt ausentes ni errores; iconos 34×34 px.
- Navegación/teclado 156/156 PASS. Axe: 26 escaneos, 0 violaciones y 0 fatales; REVIEW por incomplete en M2/M7/M8/M10/M12, no en M4.
- Pages build/deploy HEAD `9222beb` SUCCESS. Tarea completada.


### MAN-SRC-CONTENT-008 — cierre QA (2026-12-04)
- M6 §§6.6–6.7 y M8: QA Chromium a 390/768/1366, HTTP 200, cero overflow, imágenes rotas, alt ausentes o errores.
- Suite responsive 84/84 PASS; navegación 156/156 PASS; axe 0 violaciones/0 fatales (REVIEW por incomplete en otros módulos); Pages `47373390626` SUCCESS.
- Cierre de la fase de contenido seguro incorporado; continúa el cotejo global de fuentes en MAN-SRC-CONTENT-009.


### MAN-SRC-011-G-TOOLS — implementación editorial (2026-12-04)
- M5 añade los nombres de tres herramientas complementarias identificadas explícitamente en el medio de fuente: ratchet, llaves fijas milimétricas y palanca saca seguros. La pinza de corte diagonal permanece descrita únicamente en el alt de su imagen independiente.
- Cambio limitado a un párrafo y una lista de cuatro elementos; sin procedimientos ni especificaciones no respaldadas.


### MAN-SRC-011-G-TOOLS — cierre editorial y QA (2026-12-04)
- M5 lista las tres herramientas etiquetadas en la fuente bajo «Otras herramientas». El diff de producción es un párrafo y una lista; sin cambios de imágenes, CSS, JS o contenido técnico previo.
- QA responsive 84/84 PASS; M5 390/768/1366 sin overflow/recursos rotos/alt ausentes/errores. Axe M5 0 violaciones/0 incomplete; navegación 156/156; Pages SUCCESS.
- MAN-SRC-011-G-TOOLS COMPLETADA.

### MAN-UX-IMG-GAPS-001 — subfases M8/M9 cerradas (2026-12-04)
- M8 diagnóstico seis pasos y M9 factibilidad cinco pasos verificados en mockups 360/390/768/1366 y producción 390/768/1366. Sin overflow, imágenes rotas, alt ausentes o errores.
- Responsive 84/84 y navegación 156/156 PASS; axe 0 violaciones/0 fatales. M8 conserva incomplete de contraste en celdas de tabla móvil; M9 sin incomplete. La tarea general continúa parcial por recursos pendientes de procedencia/validación.


### MAN-SRC-CONTENT-009 — cierre de cotejo II–VI (2026-12-04)
- 202 referencias de imagen mapeadas; 179 medios por nombre, 159 huellas SHA y cuatro grupos de duplicados exactos entre partes.
- Se actualiza el cotejo de Parte II: M5 incorpora tres nombres de herramientas etiquetados en fuente; no se añade adhesivo ni modelo/voltaje de relé no generalizable.
- Las decisiones de reutilización/exclusión de Partes II–VI quedan documentadas en la matriz. La auditoría editorial se cierra; las verificaciones OEM/derechos de medios específicos siguen por separado.

### MAN-UX-IMG-FLOW-003 — cierre de revisión semántica (2026-12-04)
- 120 contextos productivos M1–M10 revisados con capturas móvil/escritorio; sin gaps negativos ni solapamientos generales.
- Figuras, secuencias, captions y orden de lectura coherentes; sin cambios JS/CSS por ausencia de defecto confirmado. Tarea completada.


### MAN-UX-IMG-GAPS-001 — cierre de brechas visuales aprobadas (2026-12-04)
- M1: medios existentes suficientes; no se requieren figuras informativas adicionales.
- M6: se reutiliza la imagen de herramientas plásticas existente; figuras candidatas de desmontaje no se integran sin procedencia/licencia confirmada.
- M8/M9: flujos de diagnóstico (6 pasos) y factibilidad (5 criterios) con QA responsive PASS; M10 sin necesidad de imágenes.
- QA run `47374643241`: responsive 84/84, navegación 156/156, axe 0 violaciones/0 fatales; M8 incomplete de contraste en tabla móvil, no en el flujo; M9 sin incomplete. Pages `47374639636` SUCCESS.
- Tarea completada para el alcance visual aprobado; candidatos sin procedencia/licencia o validación técnica siguen en matrices específicas.


### MAN-UX-DASHCAM-ALT-011 — cierre revalidado (2026-12-04)
- La referencia duplicada de carretera está retirada; la única figura restante tiene alt descriptivo. El diagrama LED identifica la unidad JC371 y los tres colores; OCR ajeno retirado.
- QA run `47374643241`: M12 responsive 390/768/1366 PASS; suite 84/84, navegación 156/156; axe 0 violaciones/0 fatales con una comprobación incompleta de contraste en tabla móvil; Pages SUCCESS.


### MAN-UX-DASHCAM-AI-010 — cierre de auditoría interna (2026-12-04)
- DOCX/PDF y 33 medios raster revisados; los duplicados y advertencias de generación automática están mapeados.
- image27/image29 conserva una sola referencia web tras MAN-UX-DASHCAM-ALT-011; alt de carretera y LED corregidos. Figuras técnicas sin cambios.
- Validación OEM independiente no disponible en el paquete fuente; se mantiene como seguimiento externo. Auditoría interna completada.


### MAN-UX-PARTV-IMG-006C — cierre de integridad M7 (2026-12-04)
- Workflow de extracción `47132382449` SUCCESS; `py_compile` del script, extracción de fuente y ejecución del auditor de integridad completados.
- Confirmación del log: lock/unlock PNG y testigo motor WebP válidos; imagen compuesta ausente como referencia y archivo; auditor sin escritura.


### MAN-UX-CUT-METHODS-005 — cierre verificado (2026-12-04)
- M7 §7.5 resume las cinco familias de Parte V sin publicar instrucciones de corte, pines, colores, ubicaciones o pruebas en conductores energizados. Se eliminó la recomendación genérica de cortar bomba/Main Relay y se incluyeron criterios de detención/escalamiento.
- M7 §11 califica el esquema de relé como ilustrativo/no universal; M9 aporta evaluación de factibilidad. M7 §7.1 (contenido de Parte IV) se mantiene diferenciado.
- QA `47349228619`: responsive 84/84, navegación SUCCESS, axe 0 violaciones y 0 críticos/serios; un incomplete por iframe externo. Pages `47349227199` SUCCESS. Runtime embeds `47347303505`: cuatro frames cargados y reproductores listos; playback no certificado.
- Tarea completada para el alcance editorial seguro.


### Revalidación MAN-UX-TOOLS-DETAIL-007 / MAN-UX-RECEPTION-008 (2026-12-04)
- M5 uso correcto/precauciones y M3 recepción/inspección revalidados en QA `47374643241`: responsive global 84/84; ambos módulos 390/768/1366 sin overflow, imágenes rotas, alt ausentes ni errores.
- Navegación 156/156 PASS; axe M3/M5 0 violaciones y 0 incomplete en 390/1366; Pages `47374639636` SUCCESS.
- Ambas tareas completadas para alcance editorial y QA automatizado.


### MAN-UX-INTRO-IMG-001 / MAN-UX-PRESABERES-002 — cierre de M1 (2026-12-04)
- Introducción completa visible antes del primer acordeón; presaberes I.1.1–I.1.4 completos y en orden.
- Los 14 medios de Parte I fueron cotejados; M1 no requiere figuras informativas adicionales.
- QA `47374643241`: M1 390/768/1366 HTTP 200, sin overflow, imágenes rotas, alt ausentes ni errores; axe 390/1366 0 violaciones/0 incomplete; navegación 156/156; responsive 84/84; Pages `47374639636` SUCCESS.
- Ambas tareas COMPLETADAS para alcance editorial/automatizado; Beta manual se mantiene global.


### MAN-UX-EDT-137 / MAN-142 — cierre de cotejo terminológico M1 (2026-12-04)
- Se cotejó el glosario vigente de `modulos/modulo1.html` contra el apartado «3. Términos y conceptos claves» del PDF fuente Parte I, p. 8, y el DOCX Parte I.
- Conteo vigente: 14 filas de términos en HTML y 14 términos en fuente. Correspondencia conceptual 14/14 y mismo orden; el registro histórico de 18 entradas/cuatro suplementarias ya no describe el HEAD actual.
- Correspondencias con normalización: «Bloqueo de Motor (Corte)» → «Bloqueo de motor» (se conserva el concepto con definición condicionada a autorización y compatibilidad); «Ubicación (Pooling)» → «Consulta de ubicación» (se elimina la expresión impropia y se describe la posición reportada por la plataforma). Mayúsculas y estilo se normalizan en el resto.
- No se modificó HTML ni definiciones durante este cotejo. No se detectan entradas suplementarias que deban eliminarse.
- QA run `47374643241`: M1 responsive 390/768/1366 PASS, sin overflow, imágenes rotas, alt ausentes ni errores; axe M1 0 violaciones/0 incomplete a 390/1366; responsive global 84/84, navegación 156/156. Pages run `47374639636` SUCCESS.
- Resultado: MAN-UX-EDT-137 / MAN-142 COMPLETADAS para el glosario vigente.


### Cierre MAN-SRC-074 — recepción y evidencia (2026-12-04)
- Diapositivas 5–13 cotejadas y asignadas a M3; no se duplica contenido en M2.
- M3 cubre preparación del área, ocho componentes interiores, pertenencias visibles, daños/faltantes, evidencia fotográfica, P/neutral, testigos, funciones eléctricas, inspección exterior y comunicación/firma.
- Se retiró la secuencia Smart Key de pulsaciones fijas; el procedimiento remite al fabricante. Validación OEM específica permanece en MAN-SRC-079.
- QA del commit posterior pendiente.


### Cierre MAN-UX-IMG-072 — figuras de preinstalación (2026-12-04)
- PDF p.35: diagrama coaxial/fibra integrado en M5 como recurso fuente con alt y pie; DOCX image22 con marca de agua Teachoo excluido.
- PDF p.34: imágenes de tablero/toma son ejemplos de vehículo específico; M3 ya explica las referencias y confirma con multímetro. No se incorpora un visual genérico ni se publica la técnica de brillo del probador incandescente.
- PDF p.37: higiene/limpieza cubierta en M6 §6.4.5.
- QA run `47391789303`: responsive 84/84 PASS, 0 incidencias; M3/M5/M6 390/768/1366 sin overflow, imágenes rotas, alt ausentes o errores; navegación 156/156 PASS; axe 0 violaciones y M3/M5/M6 0 incomplete. Pages `47391786791` SUCCESS.
- MAN-UX-IMG-072 COMPLETADA sin cambios adicionales de código.


### MAN-UX-IMG-073 — avance QA automatizado (2026-12-04)
- Los ocho atributos alt previamente aplicados permanecen en HEAD.
- Chromium run `47391789303`: responsive 84/84 PASS, 0 incidencias; páginas productivas M1–M12 390/768/1366 sin overflow, imágenes rotas, alt ausentes ni errores JS.
- Axe-core: 0 violaciones y 0 hallazgos críticos/serios. Los incomplete restantes corresponden a M2/M7/M8/M10/M12; no hay incompletos en las páginas de foco M3/M5/M6.
- Navegación/teclado 156/156 PASS. Pages `47391786791` SUCCESS.
- Revisión de referencias en index, módulos M1–M12, CSS y JS: `intro_manual_borrador_i_1.png` y `tracklink_logo.png` no se usan desde el código del sitio. No se eliminan hasta revisar documentación/material de marca.
- Pendiente: prueba manual de lector de pantalla y decisión final de conservar/archivar los dos activos.


### MAN-SRC-009 — cotejo documental actualizado (2026-12-04)
- Se recuperó `Texto pegado.txt` desde la Biblioteca: 28.244 bytes, SHA-256 `f96628a786c73a87978442685c399811e95d9a10d38ef71551a3719430a19754`.
- Se cotejó con `Manual Borrador_parte VII.docx` (blob `a1804cb21d53d25f32bb5affb9dc0c79935a5c12`), cuyo texto y 23 medios fueron extraídos por el workflow `46878861942` (artifact `15602995648`). La coincidencia conceptual es alta, pero `Texto pegado.txt` no es copia exacta ni tiene relación de versión/procedencia demostrada.
- La Parte VII DOCX contiene el bloque de diagnóstico de consumo parasitario y sistema de carga (secciones 2.5.6–2.5.8), batería interna, ejemplo de 0,58 mA, referencias 20–50 mA y 13,8–14,7 V, tabla de tensión en reposo y ejemplo de 180 mA/35 mA. El PDF compilado no contiene ese bloque equivalente en la extracción; no asignar páginas del PDF a este material.
- Diferencias relevantes: `Texto pegado.txt` añade el umbral de 20 % que no aparece en Parte VII DOCX; presenta ±0,60 mA como regla de descarte. El DOCX, en cambio, dice que ±0,60 mA no debe usarse como criterio universal, aunque luego incluye una frase ambigua que requiere revisión técnica. No utilizarlo como criterio de aceptación ni descarte.
- M8 vigente ya contiene 8.4.1–8.4.6 con los conceptos principales, ejemplos y límites no universales; omite el umbral 20 % y la regla de descarte ±0,60 mA. La auditoría histórica que afirmaba que el HTML solo tenía dos filas está obsoleta.
- Contact sheet de los 23 medios Parte VII revisada: no hay figura específica de diagnóstico de batería/consumo; no se añade imagen por ahora.
- Pendiente exclusivamente validación técnica por modelo/firmware y OEM: capacidad y carga de batería interna, corriente externa, tiempos de reposo, medición en serie/pinza DC y prueba temporal bajo ignición.


### MAN-SRC-010 — cierre de acceso a fuentes maestras (2026-12-04)
- Se verificó la presencia de PDF y DOCX Parte I–VII en la rama de trabajo.
- Workflow `46878861942` SUCCESS; artifact `15602995648` descargado y revisado. Incluye texto extraído, páginas PDF renderizadas y medios DOCX/PDF para inspección visual.
- Parte VII DOCX y PDF compilado se pueden cotejar desde el artifact. Se elimina la limitación anterior de lectura binaria como impedimento de investigación.
- MAN-SRC-010 COMPLETADA. MAN-SRC-009 sigue abierta por validación técnica, no por acceso a las fuentes.


### MAN-SRC-011 — revalidación del HEAD (2026-12-04)
- M3 §3.1.6: no determina voltaje por brillo de probador; utiliza multímetro DC y documentación del vehículo. M5 conserva la prevención visual y la figura coaxial/fibra de la fuente; M7 enumera coaxial, par trenzado, fibra óptica y CAN como conductores que no deben intervenirse.
- M6 §6.4.5 cubre limpieza final y §6.5 almacenamiento temporal con bandejas/recipientes; se prohíbe dejar herramientas, tornillos, clips, cables o residuos en el vehículo.
- M7 §7.3 aún contiene «Puntee el cable sospechoso» y prueba ON/START. No hay validación OEM por modelo en la evidencia revisada; mantenerlo como hallazgo abierto y no ampliar su uso como método general.
- M1 no contiene una instrucción expresa de desconexión de batería; el aislamiento debe validarse con el procedimiento OEM correspondiente.
- No se cambia código en esta revisión. La validación técnica para M7 §7.3 y aislamiento permanece pendiente.


### MAN-UX-NAV-075 — ampliación de pruebas de foco (2026-12-04)
- La revisión estática de `navigation.js` encontró manejo existente para cerrar el drawer, enfocar el destino de hash, conservar foco en el control elegido al hacer clic fuera y responder a `hashchange`/`popstate`.
- La batería previa 156/156 no comprobaba el foco real del destino ni el estado oculto del sidebar después de la navegación. El nombre «enfoca destino» era más amplio que la aserción existente (solo comprobaba hash, visibilidad y panel abierto).
- Se amplió `scripts/qa/navigation-manual.cjs` para exigir foco real, drawer oculto, recarga, atrás/adelante, clic fuera y aviso de fetch fallido con `role=status`.
- No se cambió `navigation.js` todavía. QA del nuevo harness pendiente.


### Ajuste del test de clic exterior (2026-12-04)
- La primera ejecución de MAN-UX-NAV-075 falló porque Playwright intentó pulsar un acordeón detrás del overlay modal; el sidebar y el backdrop interceptaron correctamente el puntero. No fue un fallo de la aplicación.
- El drawer móvil mide hasta 340 px y el overlay cubre el resto del viewport. La interacción exterior real es pulsar el backdrop, que debe cerrar el menú y devolver foco al toggle.
- Se corrigió el harness para hacer clic en el área libre del backdrop y verificar `aria-hidden=true`, `aria-expanded=false`, drawer cerrado y foco restaurado al toggle. La rama de conservar foco en otro control no es alcanzable mientras el overlay modal está activo y el foco permanece dentro del drawer.


### Ajuste final de aserción de foco exterior (2026-12-04)
- La segunda ejecución obtuvo 160/161 PASS. El único fallo era una aserción demasiado estricta: el drawer cerró y el foco salió del sidebar, pero no necesariamente regresó al toggle; el clic en el backdrop puede activar un control externo que recibe el evento.
- La aceptación se ajustó al comportamiento solicitado: el drawer debe quedar oculto y el foco no debe permanecer dentro del panel oculto ni caer en `body`. No se fuerza el toggle cuando otro control ha recibido el clic.
- No se modificó `navigation.js`; solo la aserción del harness.


### MAN-UX-NAV-075 — corrección real de foco en backdrop (2026-12-04)
- La ejecución Chromium 160/161 mostró un defecto real: el drawer se cerraba, pero el foco terminaba en `body`. El clic en una zona no enfocable del backdrop hace que el navegador retire el foco del control del sidebar antes del evento `click`; por ello, la lectura de `document.activeElement` dentro del listener era tardía.
- Se añadió un listener `pointerdown` que registra si el foco estaba dentro del sidebar antes del clic exterior. El listener `click` combina ese estado con el foco actual; si el clic no selecciona otro control, devuelve el foco al toggle. Si sí selecciona un control, mantiene el foco en ese control.
- El test Playwright vuelve a exigir foco en el toggle para clic en backdrop no enfocable. QA pendiente.


### MAN-SRC-079 — implementación editorial (2026-12-04)
- Se confirmó en el PDF fuente pp. 23–32 que el flujo de seis pasos de M3 no corresponde a recepción: incluye etapas de instalación, pruebas y cierre. Se renombró como «Resumen general del proceso de instalación» y se aclaró su relación con el protocolo detallado.
- El título del acordeón se ajustó a «3.1. Recepción y preparación para la instalación».
- La fuente PDF enumera 1–6 y 8–11; no aparece un paso 7 en el índice ni en las páginas revisadas. No se inventa contenido ni se renumera la secuencia propia 3.1.1–3.1.10 de M3.
- La identificación ya incluía año y VIN; se reforzó el tratamiento de discrepancias: detener, registrar en OT, reportar al supervisor y no iniciar hasta confirmar.
- Respaldo M3 previo: `documentos/gestion/respaldo/2026-12-04_MAN-SRC-079/modulos__modulo3.html`, blob `e568325e00eb16035003b532f7911a9bc81f8d2b`.
- QA pendiente.


### MAN-UX-NAV-075 — cierre Chromium (2026-12-04)
- Fix de foco en backdrop: el estado previo se captura en `pointerdown`; el cierre devuelve foco al toggle cuando el clic no selecciona otro control y conserva el foco en el control elegido cuando corresponde.
- QA run `47396555872`: navegación/teclado 161/161 PASS. Se verificaron subenlaces M3, drawer oculto, foco real fuera del panel, hash directo, recarga, atrás/adelante, clic en backdrop y aviso de fetch fallido `role=status`.
- Responsive 84/84 PASS, 0 incidencias; index y M1–M12 sin overflow, imágenes rotas, alt ausentes ni errores JS.
- Axe-core: 0 violaciones y 0 hallazgos críticos/serios. Incomplete restantes en M2, M7, M8, M10 y M12; M3 no tiene incomplete.
- Pages run `47396552532` SUCCESS.
- MAN-UX-NAV-075 COMPLETADA.


### MAN-SRC-079 — cierre QA (2026-12-04)
- M3: flujo general de instalación renombrado y diferenciado del protocolo de recepción; discrepancias de identidad se detienen, registran en OT y reportan al supervisor antes de iniciar.
- QA run `47397117165`: responsive 84/84 PASS, 0 incidencias; navegación/teclado 161/161 PASS; axe 0 violaciones y 0 hallazgos críticos/serios. M3 0 incomplete a 390/1366.
- Axe global mantiene incomplete en M2, M7, M8, M10 y M12; no afecta el resultado de M3.
- Pages run `47397382305` SUCCESS.
- MAN-SRC-079 COMPLETADA.


### MAN-UX-NAV-078 — ampliación de QA por módulo (2026-12-04)
- Revisión estática M1–M12: cada módulo tiene un enlace «Volver al Índice Principal» con `href="../index.html"`, sin fragmento. El conteo vigente es 12 enlaces, no los 16 históricos del registro.
- M1 conserva tres anclas `#inicio-modulo` para volver al inicio del propio módulo; no se modifican.
- Se amplió `scripts/qa/navigation-manual.cjs` para abrir cada módulo M1–M12, comprobar HTTP/href/etiqueta/visibilidad, pulsar el retorno y verificar que el portal cargue con TOC listo. QA pendiente.
- No se cambia CSS ni se crea `#contenido-manual`.


### MAN-UX-SEM-077 — verificación de jerarquía (2026-12-04)
- M2: 18 headings; M3: 31; M4: 28; M5: 19; M7: 21; M8: 17. Cada módulo tiene un h1, ningún heading vacío, IDs de heading únicos y ninguna omisión de nivel.
- M3 conserva «Formulario de Tracklink» como h3; sub-TOC M3 12 enlaces, IDs únicos y orden fuente.
- M5 sin h4; M7 sin h5; M8 sin heading «Tabla de Fallas Comunes» ni h4 pendiente. Las cifras/tareas históricas de esos elementos quedaron obsoletas en el HEAD.
- QA run `47397117165`: navegación 161/161 PASS, responsive 84/84 PASS, axe 0 violaciones/0 críticos/serios; incomplete en M2/M7/M8/M10/M12. M3/M4/M5/M6 sin incomplete.
- La prueba manual de lector de pantalla sigue pendiente en Beta; no se declara completada.


### MAN-UX-A11Y-093 — auditoría runtime reduced-motion (2026-12-04)
- `main.js:openSection` y `navigation.js:navigateToHash` consultan `prefers-reduced-motion` y seleccionan `auto` para `reduce`, `smooth` para `no-preference`.
- La suite Playwright de navegación no instrumenta `scrollIntoView`; no hay evidencia runtime específica de los dos modos ni de ambos puntos de entrada.
- Se autoriza ampliar solo `scripts/qa/navigation-manual.cjs`, con instrumentación que registre opciones y delegue la llamada nativa. Producción intacta.
- Auditoría/plan: `Auditoria_MAN-UX-A11Y-093.md`, `Plan_MAN-UX-A11Y-093.md`. QA pendiente.


### MAN-UX-A11Y-093 — diagnóstico de QA inicial (2026-12-04)
- Run `47428754043`: navegación 187/191; los tres fallos de M1/M11/M12 corresponden a expectativas obsoletas del harness, no a rutas o etiquetas rotas.
- La llamada inicial de `navigateToHash` para no-preference no quedó aislada de la carga previa; se ajusta la prueba para verificar `matchMedia`, limpiar el registro y disparar `hashchange` controlado.
- Reduce validado en navegación y `openSection`; no-preference validado en `openSection`. Sin cambios de producción.


### MAN-UX-A11Y-093 — segunda iteración de QA (2026-12-04)
- Run `47429150097`: 190/191 comprobaciones. `navigateToHash` y `openSection` pasan para reduce; `openSection` pasa para no-preference. `navigateToHash` también produce `smooth` correctamente, pero la aserción HTTP no recibe Response al repetir URL idéntica.
- Se diferencia la URL por modo en el harness; no se identifica defecto de producción.


### MAN-UX-A11Y-093 — cierre de validación reduced-motion (2026-12-04)
- El harness Chromium verifica ambos puntos de entrada con `reduce` y `no-preference`; los cuatro casos confirman `auto`/ `smooth` según preferencia.
- Run `47429477778`: navegación 191/191 PASS; responsive 84/84 PASS, 0 incidencias; axe 26 escaneos, 0 violaciones y 0 fatales. Incomplete en M2/M7/M8/M10/M12 conserva estado REVIEW, sin violaciones confirmadas.
- Pages run `47429475369`: build/deploy SUCCESS. Code Review favorable; solo se modifica el harness. MAN-UX-A11Y-093 COMPLETADA.


### MAN-UX-A11Y-094 — decisión sobre openSection (2026-12-04)
- No se encontraron llamadas internas en index, M1–M12 ni scripts productivos, pero la función se declara globalmente y puede tener consumidores externos desconocidos.
- Decisión: conservar `openSection(id)` como superficie de compatibilidad. Ya cumple `prefers-reduced-motion` y pasó sus pruebas runtime en MAN-UX-A11Y-093.
- Sin cambios de código. MAN-UX-A11Y-094 COMPLETADA por decisión documentada.


### MAN-UX-PERF-083 — auditoría runtime de carga progresiva (2026-12-04)
- Los listeners esenciales de toggle, TOC, Escape, foco y resize se registran antes de iniciar `loadTOC()`.
- El TOC crea sus 12 grupos antes de esperar fetch; los resultados se insertan por módulo conforme responden; `aria-busy` se libera al completar todos. Cada fetch tiene timeout de 10 s.
- El harness cubre ruta fallida, pero falta comprobar apertura/cierre durante un fetch lento. Se autoriza prueba Playwright con retraso controlado, sin modificar producción.
- Auditoría/plan: `Auditoria_MAN-UX-PERF-083.md`, `Plan_MAN-UX-PERF-083.md`. QA pendiente.


### MAN-UX-PERF-083 — cierre de prueba de carga lenta (2026-12-04)
- Run `47430611393`: 197/197 navegación/teclado PASS; drawer abre/cierra durante fetch M12 retrasado 2.5 s; Escape restaura foco; 12 grupos cargados, cero avisos y cero excepciones.
- Responsive 84/84 PASS, 0 incidencias. Axe 26 escaneos, 0 violaciones/0 fatales; incomplete en M2/M7/M8/M10/M12 conserva estado REVIEW.
- Code Review favorable, harness únicamente. MAN-UX-PERF-083 COMPLETADA.


### MAN-UX-SEM-082 — auditoría de ARIA runtime (2026-12-04)
- M6/M7/M10 contienen 17 acordeones con paneles adyacentes y IDs: 7, 5 y 5 respectivamente.
- `main.js` asigna `aria-controls` al ID del panel y actualiza `aria-expanded`; la cobertura automatizada aún no verifica las relaciones reales en Chromium.
- Se autoriza prueba runtime en harness para 17 pares, sin cambios de producción. Auditoría/plan: `Auditoria_MAN-UX-SEM-082.md`, `Plan_MAN-UX-SEM-082.md`.


### MAN-UX-SEM-082 — cierre de relaciones ARIA (2026-12-04)
- Run `47431552425`: 200/200 navegación/teclado PASS; 17 acordeones de M6/M7/M10 con IDs únicos, `aria-controls`, `aria-expanded`, tipo y transiciones correctas.
- Responsive 84/84 PASS, 0 incidencias. Axe 26 escaneos, 0 violaciones/0 fatales; incomplete en M2/M7/M8/M10/M12, status REVIEW.
- Solo se modifica harness; Code Review favorable. MAN-UX-SEM-082 COMPLETADA.


## MAN-CP-MAN-UX-TEST-086 — inventario estático actualizado (2026-12-04)
- HEAD auditado: `0d7f3b01c6e6c199fb195091ee7b934517cfa0c9`; index + M1–M12 inspeccionados.
- 219 referencias locales, 0 archivos faltantes; 23 fragmentos, 0 hashes rotos; 0 IDs duplicados; 0 imágenes sin alt; 0 botones sin type; 13/13 páginas con un h1.
- La ruta de M11 con `%20` se resuelve al nombre de archivo con espacio tras decodificación URL; no es fallo.
- UX013-A/B siguen parciales por validador formal HTML5/CSS; responsive CI actual 360/390/768/1366 y requiere 320/375/851/1280; lector de pantalla manual pendiente.
- GitHub Actions Chromium remoto se acepta como entorno autorizado para pruebas automáticas; no se elude política local. Auditoría: `Auditoria_MAN-UX-TEST-086-ESTATICA.md`.


### MAN-UX-TEST-087 — auditoría formal HTML5 (2026-12-04)
- El parseo `lxml/libxml2` anterior no acredita conformidad HTML5. Se autoriza Nu HTML Checker en runner GitHub Actions, temporal y sin dependencia de producción.
- Validar index y M1–M12; conservar JSON con errores/warnings por archivo/línea; repetir node --check y tinycss2 en HEAD actual.
- Auditoría/plan: `Auditoria_MAN-UX-TEST-087.md`, `Plan_MAN-UX-TEST-087.md`. Ejecución pendiente.


### MAN-UX-TEST-087 — hallazgos formales y tareas derivadas (2026-12-04)
- Nu HTML Checker 26.11.28 detectó M3 línea 276 (p sin apertura), M11 línea 91 (div sobrante con cascada) y warnings section sin encabezado en M10/M11.
- 153 mensajes informativos corresponden principalmente a trailing slash en elementos vacíos. JS syntax 3/3 PASS; CSS tinycss2 0 errores.
- Tareas creadas: MAN-UX-HTML-095, MAN-UX-HTML-096, MAN-UX-SEM-097. El parser del informe se corrige porque Nu emite JSON por stderr; rerun pendiente.


### MAN-UX-TEST-087 — cierre de validador HTML5 (2026-12-04)
- Nu HTML Checker 26.11.28 ejecutado en GitHub Actions run `47433424179`; JSON estructurado archivado.
- 5 errores, 2 warnings y 153 mensajes informativos. Se crean tareas atómicas para M3, M11 y semántica de secciones; no se corrige HTML automáticamente.
- JS 3/3 PASS; CSS tinycss2 0 errores. QA Chromium autorizado: navegación 200/200, responsive 84/84, axe 0 violaciones/0 fatales.
- MAN-UX-TEST-087 COMPLETADA como proceso de validación; UX013-A sigue parcial hasta cerrar tareas derivadas.


### MAN-UX-HTML-095 — inicio de corrección estructural M3 (2026-12-04)
- Hallazgo: cierre </p> sin apertura en modulos/modulo3.html:276.
- Cambio autorizado y delimitado a insertar <p> antes del texto «III. Identificación del Voltaje de operación»; sin modificar texto técnico.
- Auditoría/plan: Auditoria_MAN-UX-HTML-095.md, Plan_MAN-UX-HTML-095.md. QA pendiente.


### MAN-UX-HTML-095 — implementación editorial M3 (2026-12-04)
- Se añade únicamente apertura `<p>` para emparejar el cierre existente en M3. Texto visible intacto; respaldo SHA blob `36f884520687de73ebb1d05f8ae4b97ddf72cbd8`.
- QA pendiente.


### MAN-UX-HTML-096 y MAN-UX-SEM-097 — auditoría complementaria (2026-12-04)
- M11: un cierre `</div>` no emparejado después del panel 11.3 genera cuatro errores Nu en cascada; se autoriza retirar solo ese cierre. Respaldo `fd7af99cff8a2b56e9e419f5ad950e29017169e9`.
- M10/M11: los dos `section.text-block` son wrappers introductorios sin heading propio; se autoriza sustituir section por div sin añadir texto. Respaldos M10 `b8ab67a707390d746a98ff8184701ea6b9f08b11`, M11 `fd7af99cff8a2b56e9e419f5ad950e29017169e9`.
- Auditorías y planes específicos registrados para ambas tareas.


### MAN-UX-HTML-096 — implementación (2026-12-04)
- M11: eliminado un único cierre div extra antes de main; sin cambios en texto, paneles o tablas. QA pendiente.


### MAN-UX-SEM-097 — implementación semántica (2026-12-04)
- M10/M11: dos wrappers introductorios sin heading pasan de section a div; sin nuevos títulos ni cambios textuales. QA pendiente.


### Cierre MAN-UX-HTML-095/096 y MAN-UX-SEM-097 (2026-12-04)
- Nu HTML Checker 26.11.28 run 47434486639: 0 errores y 0 warnings. Se resuelven los errores de M3/M11 y las dos advertencias de M10/M11.
- QA Chromium run 47434486806: navegación 200/200 PASS, responsive 84/84 PASS/0 incidencias, axe 26 escaneos/0 violaciones/0 fatales. Incomplete en M2/M7/M8/M10/M12 requiere revisión manual.
- Pages run 47434485175 build/deploy SUCCESS. Code Review favorable: cambios estructurales mínimos, sin texto técnico alterado.


### MAN-UX-RESP-098 — auditoría de viewports pendientes (2026-12-04)
- QA actual cubre producción M1–M12 en 390/768/1366; UX013-D solicita también 320/375/851/1280.
- M5 específico cubre 360/768/1366; mockups 360/390/768/1366; presentaciones 390/1366.
- Se autoriza ampliar solo el harness y corregir los metadatos del reporte; no modificar producción.


### MAN-UX-RESP-098 — implementación QA (2026-12-04)
- Se amplía el harness responsive a 320/375/851/1280 px en M5 y M1–M12; se conservan los anchos existentes y aserciones. QA pendiente.


### MAN-UX-A11Y-100 — cierre de medición independiente (2026-12-04)
- Run `47438358708`, artifact axe `15896740058`: 26 escaneos, 0 violaciones, 0 fatales. Estado REVIEW por incomplete M2/M7/M8/M10/M12.
- Contraste runtime: dos leyendas M2 por viewport 14.82:1; tablas M8 44, M10 10, M12 119 celdas por viewport con mínimo 13.57:1; 0 centros cubiertos. Todas superan 4.5:1.
- Artifact responsive `15897020398`: 136/136 PASS, 0 incidencias. Navegación artifact `15895759572`: PASS.
- El contraste de elementos medidos queda verificado por cálculo independiente; M7 cross-origin y lector de pantalla siguen manuales. Sin cambio de producción.


### MAN-UX-CONSOLE-101 — trazabilidad de errores de consola (2026-12-04)
- Run base `47438358708`: 136 ejecuciones, 0 fallos y 0 pageErrors; un mensaje `compute-pressure` en M7/768.
- El harness almacena solo texto de console y no conserva ubicación; el caso M5 no captura eventos console. No se atribuye el mensaje a un frame externo hasta obtener URL/origen.
- Cambio autorizado: guardar tipo, texto, URL, línea y columna sin filtrar mensajes ni cambiar criterios de fallo. Sin cambios productivos.


### MAN-ELECTRICAL-CONTENT-102 — lote 1, fundamentos M1 (2026-12-04)
- Se cotejaron los bloques de presaberes de Parte I con M1 y las secciones de batería/relé ya presentes en M3/M4, además de la herramienta de medición de M5 y los procedimientos de M7.
- Se detectó que M1 resumía voltaje/corriente/resistencia y señales, pero no explicaba el funcionamiento integrado del sistema eléctrico ni la función y ubicación orientativa de sus componentes.
- Se amplía M1 1.2 con conceptos básicos de circuito, batería, alternador/sistema de carga, fusileras/fusibles, relés, masa y líneas BAT+/ACC/IGN. Se conserva el detalle operativo en sus módulos respectivos y se evita duplicarlo.
- Respaldo exacto de M1: blob previo `c0ec5194ab0e29665bf486b0b08f08e5cee2def6`, archivo `respaldo_MAN-ELECTRICAL-CONTENT-102/modulo1.html.bak`. QA y Code Review pendientes.

### MAN-ELECTRICAL-CONTENT-102 — cierre de lote 1 M1 (2026-12-04)
- Implementación M1 1.2.3–1.2.10 revisada contra respaldo exacto; diff productivo limitado al bloque de fundamentos.
- QA: Nu HTML Checker 0 errores/0 warnings; JS 3/3; CSS tinycss2 0 errores; Chromium responsive 136/136 sin incidencias; navegación 200/200 PASS.
- axe-core: 26 escaneos, 0 violaciones y 0 críticos/serios. M1 móvil/escritorio sin violaciones, incomplete ni pageErrors; el reporte global mantiene 7 incomplete en M2/M7/M8/M10/M12.
- Code Review manual favorable. Lote 1 completado; la migración integral continúa abierta.

### MAN-ELECTRICAL-CONTENT-102 — lote 2 M8, inicio de migración (2026-12-04)
- Fuente Parte VII, apartados 2.5.6 y 2.5.7, contrastada con M8 8.4.4–8.4.6. Se detectan omisiones puntuales en condiciones de reposo (sensor del capó, accesos, luces y reactivación de módulos) y secuencia de medición del sistema de carga.
- Se autoriza ampliar únicamente M8 con esos elementos. No se migrará el procedimiento en serie que requiera desconectar la batería, por prevalencia de la norma del manual.
- Respaldo exacto M8 blob `720367fd99a606bc47e2a974603a27166c9cd171`; QA pendiente.

### MAN-ELECTRICAL-CONTENT-102 — cierre de lote 2 M8 (2026-12-04)
- Se completa la migración de los detalles faltantes de Parte VII 2.5.6–2.5.7 a M8 8.4.4 y 8.4.6.
- QA: HTML5 0 errores/0 warnings; JS 3/3; CSS 0 errores; responsive 136/136 sin incidencias; navegación 200/200; axe 26 escaneos, 0 violaciones/0 críticas-serias. M8 móvil conserva 1 incomplete de contraste en tabla ancha preexistente; escritorio sin incomplete.
- Code Review manual favorable; backup comparado exactamente y eliminado.
- Lote 2 completado. Pendiente migración documental integral y auditoría de imágenes/medios.

### MAN-ELECTRICAL-CONTENT-102 — lote 3 M4, inicio (2026-12-04)
- Parte III / PDF p. 40 muestra en el esquema GV300 una salida amarilla para apertura de seguros, no listada en M4. Se incorpora su función con advertencia de variación por modelo y sin inventar número de pin; se remite a M7 7.2.2.
- Las fotografías específicas del arnés GV58LAU/GV300 quedan pendientes de cotejo con los assets actuales para evitar duplicaciones.

### MAN-ELECTRICAL-CONTENT-102 — cierre de lote 3 M4 (2026-12-04)
- Se incorpora al apartado Unidades GV300 la salida amarilla de apertura de seguros que aparece en Parte III/PDF p. 40, sin fijar pin ni polaridad no confirmados.
- QA: HTML5 0 errores/0 warnings; JS 3/3; CSS 0 errores; responsive 136/136; navegación 200/200; axe 26 escaneos, 0 violaciones y 0 críticos/serios. M4 390/1366 sin incomplete ni errores.
- Code Review manual favorable; backup exacto comparado y eliminado. Lote 3 completado; pendiente migración de M7 y auditoría de imágenes específicas.

### MAN-ELECTRICAL-CONTENT-102 — lote 4 M7, inicio (2026-12-04)
- Parte V bloques 60, 75, 90, 125, 129 y 132 comparados con M7 7.5. Se detectan omisiones de tiempos orientativos del corte de bomba, avisos/códigos, persistencia de sistemas tras corte de ignición y detalles condicionados de vehículos pesados/motocicletas.
- Se amplía M7 con cautelas y referencias de seguridad, sin introducir pines, colores ni procedimientos universales. QA pendiente.

### MAN-ELECTRICAL-CONTENT-102 — cierre de lote 4 M7 (2026-12-04)
- Se completan en M7 7.5 las notas faltantes de Parte V sobre retraso del corte de bomba, avisos/códigos, persistencia de sistemas tras corte de ignición, vehículos pesados y señales Shock/CDI/EFI.
- QA: HTML5 0 errores/0 warnings; CSS 0 errores; responsive 136/136; navegación 200/200; axe 26 escaneos, 0 violaciones/0 críticas-serias. M7 mantiene 1 incomplete por viewport debido a iframes YouTube preexistentes.
- Code Review favorable; backup exacto comparado y eliminado. Lote 4 completado.

### MAN-ELECTRICAL-CONTENT-102 — lote 5 M12, inicio (2026-12-04)
- Se detectó que Consideraciones finales estaba repetida dos veces dentro del panel de registro de IMEI y una tercera vez en el acordeón final.
- Se conserva una sola versión completa en el cierre y se traslada allí el logotipo Tracklink; el panel de registro queda sin el contenido ajeno a su función. QA pendiente.

### MAN-ELECTRICAL-CONTENT-102 — cierre de lote 4 M7 (2026-12-04)
- Se completan en M7 7.5 las notas faltantes de Parte V sobre retraso del corte de bomba, avisos/códigos, persistencia de sistemas tras corte de ignición, vehículos pesados y señales Shock/CDI/EFI.
- QA: HTML5 0 errores/0 warnings; CSS 0 errores; responsive 136/136; navegación 200/200; axe 26 escaneos, 0 violaciones/0 críticas-serias. M7 mantiene 1 incomplete por viewport debido a iframes YouTube preexistentes.
- Code Review favorable; backup exacto comparado y eliminado. Lote 4 completado.

### MAN-ELECTRICAL-CONTENT-102 — cierre de lote 5 M12 (2026-12-04)
- Se elimina la duplicación de Consideraciones finales en el panel de registro de IMEI; el texto se conserva íntegro una sola vez y el logotipo Tracklink se traslada al cierre.
- QA: HTML5 0 errores/0 warnings; CSS 0 errores; responsive 136/136; navegación 200/200; axe 26 escaneos, 0 violaciones/0 críticas-serias. M12 móvil mantiene 1 incomplete por contraste no determinable en tabla LED preexistente; escritorio sin incomplete.
- Code Review favorable; backup exacto comparado y eliminado. Lote 5 completado.

### MAN-ELECTRICAL-CONTENT-102 — lote 6 M7, localización documental (2026-12-04)
- Parte V confirma brecha de contenido en M7: no existía una guía clara para localizar y distinguir fusibles/relés de bomba e ignición ni para documentar señales administradas por BCM.
- Se añade orientación de consulta OEM, nomenclaturas de leyenda y validación no invasiva. Se excluyen cortes exploratorios, puentes y aplicación de tensión a líneas electrónicas.
- Las figuras de Parte V se mantienen en revisión de procedencia/precisión; no se incorporan diagramas de autoría dudosa ni se presentan ejemplos específicos como universales.


### MAN-ELECTRICAL-CONTENT-102 — cierre lote 6 M7 (2026-12-05)
- Se verificó que el respaldo de M7 coincide con el archivo del HEAD de inicio; el diff contiene únicamente la nueva guía documental de M7 7.5.
- QA: HTML5 0 errores/0 warnings; responsive 136/136, navegación/teclado PASS; axe 0 violaciones y 0 críticos/serios. Incomplete externos y de otros módulos siguen identificados.
- Code Review favorable. Lote 6 completado.

### MAN-ELECTRICAL-CONTENT-102 — auditoría preliminar de medios Parte V (2026-12-05)
- Inventario: 31 medios únicos, 34 contextos y tres referencias repetidas; se revisó hoja de contacto y seis medios en alta resolución.
- Se detectaron QR audiovisuales, avisos de generación IA y ejemplos específicos de vehículos. Los candidatos Ford Territory, Toyota Tacoma, Buick Envision y Honda Twin Africa no se generalizan ni se publican sin verificación OEM y procedencia/licencia.
- Sin cambios en producción. Continúa matriz individual de medios y validación documental.


### MAN-ELECTRICAL-CONTENT-102 — cierre de auditoría visual Parte V (2026-12-05)
- La matriz `Matriz_imagenes_Parte_V.md` ya contiene la revisión individual de 31 medios y 34 contextos. Se confirma su estado: cuatro QR integrados como embeds con carga verificada (no reproducción completa); image14 integrada; image13 excluida como lámina compuesta; image24 reutiliza un icono existente.
- Los demás medios técnicos específicos permanecen retenidos por validación OEM, variante, procedencia o derechos. No se modifica producción.

### MAN-ELECTRICAL-CONTENT-102 — inicio de cotejo textual actualizado (2026-12-05)
- Se inicia Parte V 6.5.1–6.5.5 contra M2/M4/M7. La matriz de paridad anterior no se considera vigente para los módulos modificados después de su generación.
- Próximo paso: verificar bloque por bloque las omisiones candidatas y registrar decisiones antes de editar.


### MAN-ELECTRICAL-CONTENT-102 — hallazgos de paridad textual Parte V/VI (2026-12-05)
- M7 7.2.2 cubre apertura en ambos estados, pero requiere aclarar tipos de señal y salida UNLOCK dedicada en alarmas postventa.
- M2 2.4 califica al BCM como «fuente ideal» de señales de seguros; se reemplazará por una descripción condicional.
- M7 7.5 ya contiene la mayor parte de bomba, ignición, bloqueo de arranque y motocicletas; se agregan criterios y advertencias no invasivas.
- Backups exactos de M2/M7 creados antes de editar. Sin cambios de producción en este checkpoint.


### MAN-ELECTRICAL-CONTENT-102 — implementación lote 8 M2/M7 (2026-12-05)
- Se corrige en M2 la generalización del BCM como fuente ideal de seguros.
- Se amplía M7 con arquitectura de señales de apertura, alarma postventa UNLOCK, criterios relé/fusible y separación entre señal de control BCM y alimentación del módulo.
- Backups exactos M2/M7 creados antes de editar. Sin instrucciones de corte exploratorio ni pines/colores no verificados.
- QA y Code Review pendientes.


### MAN-ELECTRICAL-CONTENT-102 — cierre lote 8 e inicio lote 9 (2026-12-05)
- Lote 8: HTML5 0 errores/0 warnings, CSS 0 errores, responsive 136/136 PASS, navegación/teclado PASS, axe 0 violaciones/0 críticos-serios; incomplete M2/M7 y otros módulos.
- Se confirma la omisión de que la entrada IGN del GPS debe ser independiente del circuito de bloqueo.
- La fuente fija 10 A o superior no se adopta sin validar especificación del equipo y calibre. Se prepara actualización M7 7.2.1/7.2.3 con backup previo.

 
### MAN-ELECTRICAL-CONTENT-102 — lote 9, auditoría e implementación M7 (2026-12-05)
- Auditoría de M7 7.2.1/7.2.3: faltaba criterio de protección de alimentación dimensionada por fabricante y conductor, y separar la entrada IGN del GPS del circuito que se interrumpe por el bloqueo.
- Se añade únicamente esa aclaración en los dos apartados. No se adopta un fusible fijo de 10 A ni se modifican procedimientos/pines/colores.
- Backup exacto M7 previo: `d1b7ef798978879a17c8c863e2d85d8d0c896bfc`. Verificación y QA pendientes.

 
### MAN-ELECTRICAL-CONTENT-102 — addendum lote 9, ubicaciones IGN (2026-12-05)
- Se detecta en Parte VI 6.8 una omisión de ubicaciones orientativas de señal IGN. M7 incorpora tablero/odómetro, posapié, fusilera interna y arnés de infoentretenimiento como ejemplos sujetos a diagrama OEM.
- No se incluyen procedimientos de desmontaje ni ubicaciones universales. Backup exacto previo M7: `48386a484baf2c82f9b4015d03371945ea77b7a7`. QA pendiente.

 
### MAN-ELECTRICAL-CONTENT-102 — cierre lote 9 M7 (2026-12-05)
- Se completa la aclaración de protección de alimentación e independencia de la entrada IGN en M7 7.2.1/7.2.3, junto con ubicaciones orientativas sujetas a diagrama OEM.
- Diff limitado a tres párrafos añadidos; backups exactos comparados; Code Review favorable.
- HTML5/CSS sin errores; responsive 136/136 y navegación 200/200 PASS; axe 0 violaciones/0 críticos-serios, 7 incomplete documentados; Pages SUCCESS.
- Lote 9 completado; continúa la migración global de fuentes.


### MAN-ELECTRICAL-CONTENT-102 — lote 10 Parte I (2026-12-05)
- M2 «Unidades Descontinuadas» solo definía los equipos retirados del catálogo; Parte I §II.1.2 añade el criterio de reporte a Central de Monitoreo y superior y reemplazo por modelo vigente ante fallas de comunicación, reinicios constantes o daños físicos.
- M1 y los demás bloques de M2 cotejados sin omisión adicional confirmada; «Pooling» queda como ambigüedad de fuente, no se fuerza su uso.
- Backup exacto M2 previo: 114b1b08eaabbf52754737103224598bab58ec37. Auditoría/plan específicos del lote 10.

 
- Implementación lote 10: un párrafo añadido a M2 bajo «Unidades Descontinuadas»; reporte y reemplazo según fuente. QA pendiente.

 
- **Cierre lote 10 (2026-12-05):** M2 incorpora protocolo de unidades descontinuadas; una inserción y cero eliminaciones frente al backup. HTML5 0 errores/0 warnings, CSS 0 errores, responsive 136/136, navegación 200/200, axe 0 violaciones/0 críticas-serias (7 incomplete) y Pages deploy SUCCESS. Code Review favorable. Beta manual pendiente.


### MAN-ELECTRICAL-CONTENT-102 — lote 11 Parte II (2026-12-05)
- M3 ya contiene las láminas de funciones eléctricas, pero falta la instrucción explícita de comunicar anomalías al cliente/superior/encargado y registrarlas en la OT. Se respalda M3 antes de implementar un párrafo acotado.
- Backup M3: 31a34c1272da78ceb85c32c813a76628cc1856f4; auditoría y plan lote 11.

 
- Implementación lote 11: un párrafo añadido en M3 para comunicar anomalías de funciones eléctricas y registrarlas en la OT. QA pendiente.


### MAN-ELECTRICAL-CONTENT-102 — lote 12 Parte III (2026-12-05)
- M4 ya cubre tendido y fijación, pero falta la recomendación de distribución de componentes para evitar concentrarlos en un solo punto. Se crea backup antes de editar; el alcance propuesto excluye instrucciones de ocultamiento encubierto y ubicaciones concretas.
- Backup M4: 384074acaf23c57fd5f9e322203ec141c1005c9f; auditoría/plan específicos del lote 12.

 
- **Cierre lote 11 (2026-12-05):** M3 incorpora el criterio de comunicar anomalías de funciones eléctricas y registrarlas en la OT. Diff: una inserción, cero eliminaciones. HTML5 0 errores/0 warnings, CSS 0 errores, responsive 136/136, navegación 200/200, axe 0 violaciones/0 críticas-serias y Pages SUCCESS. Code Review favorable.

 
- Implementación lote 12: M4 recibe una nota de distribución de componentes en el bloque de tendido. QA pendiente.


### MAN-ELECTRICAL-CONTENT-102 — lote 19 / Parte V: bomba e ignición (2026-12-05)
- Fuente textual: `Manual Borrador_parte V.docx`, §§6.5.2–6.5.3; artifact de extracción 15596249451, run 46871152142.
- Destino auditado: `modulos/modulo7.html`, panel 7.5. El texto existente resumía el corte a bomba, pero no distinguía claramente los tres comportamientos de alimentación descritos en la fuente ni explicitaba el ejemplo de fusible/relé de ignición.
- Medios inspeccionados: image5 (1291×718) y image6 (927×550) presentan marcas de agua de terceros y se excluyen; image7 (583×1090) muestra una leyenda Kia con «FUEL PUMP», sin modelo/año identificable; image15 (745×232) identifica RY02 como relé de encendido n.º 1; image16 (1581×946) identifica F29 de 10 A como fusible principal de encendido bajo el capó; image17 (755×947) es una fotografía de la caja física en el contexto Ford Territory 2025. image8 e image9 no se generalizan por no disponer de identificación suficiente para el procedimiento.
- Cambio: se añadieron criterios de reconocimiento para bomba tradicional, tipo ignición y alimentación temporizada; se amplió la lectura de IG1/IG2/IGN y se delimitó el ejemplo Ford Territory 2025. No se incorporaron procedimientos de corte, puentes, pinouts ni asignaciones de color.
- Respaldo M7: blob `ac6d43ff76d4df4b62e4322c9800601fd9c7e358`.
- Revisión: lectura del DOCX extraído, inspección visual de los activos seleccionados, dimensiones y revisión focalizada del HTML. No se ejecutaron suites automatizadas locales ni GitHub Actions.
- Estado: texto complementario implementado; publicación de imágenes y previsualización responsive pendientes de validación de procedencia/variante e integración binaria.


### MAN-ELECTRICAL-CONTENT-102 — lote 20 / Parte V: bloqueo de arranque y motocicletas (2026-12-05)
- Fuente: Parte V DOCX §§6.5.4–6.5.5; artifact 15596249451 / run 46871152142.
- M7 ya describía que el bloqueo de arranque impide un nuevo encendido y que las motocicletas pueden utilizar ignición, Kill Switch, Shock o EFI. Faltaban la distinción conceptual entre señal START y alimentación del switch, los criterios de localización orientativa de fusilera, el tratamiento específico del Kill Switch y las precauciones de acceso.
- Cambio: se amplió el contenido sin convertirlo en instrucciones de conexión. Se añadió la advertencia de no conectar directamente la salida GPS a la señal Shock por el riesgo de apagado durante la marcha; se documentó el ejemplo Honda Africa Twin 2022 con referencia FUEL PUMP de 10 A, limitado a ese modelo/año.
- Medios revisados: image22 cable mecánico (modelo no identificado); image25 fusilera con IGNITION 15 A (modelo no identificado); image26–27 Kill Switch y sus conductores (modelo no identificado); image28 arnés Yamaha WR155 (colores no generalizables); image30 señal Shock (no generalizar color); image31 fusilera Honda Africa Twin 2022 con FUEL PUMP 10 A. image23 excluida como diagrama genérico de terminales; image29 QR sin contenido verificable.
- Backup M7: `f19f802ea64c3a9162c35d0151750b1a33384887`; blob previo: `f19f802ea64c3a9162c35d0151750b1a33384887`.
- Revisión estática/manual y visual de fuentes. Sin suites automatizadas locales ni GitHub Actions.
- Estado: texto complementario integrado; imágenes pendientes de procedencia/variante e integración binaria.


### MAN-ELECTRICAL-CONTENT-102 — lote 21 / Parte VII: desinstalación y reactivación (2026-12-05)
- Fuente: Parte VII DOCX, secciones VIII (desinstalación 1.1–1.11) y IX (reactivación); artifact 15596249451 / run 46871152142.
- La matriz identificaba ambas secciones como ausentes. Se añadieron en M9 §9.4–9.5 para conservar la arquitectura de doce módulos y agruparlas como procedimientos especiales de servicio.
- Desinstalación: localización mediante OT/fotos y apoyo técnico, inventario de unidad/accesorios, retiro ordenado, restauración de circuitos originales, pruebas de funciones afectadas, registro, evidencia, notificación obligatoria a Monitoreo y cierre.
- Reactivación: servicio vencido/suspendido ≥1 mes, evaluación de modelo/soporte, reemplazo de unidad descontinuada, preferencia REC, reprogramación de unidades vigentes por personal autorizado, excepción con autorización superior, pruebas y actualización documental.
- Privacidad: IMEI/SIM y fotografías identificables solo en sistemas internos autorizados; no se publican datos reales en el repositorio.
- Backup exacto M9: `ed8624efcdf9fee70fe7e8ede50201e3a66aa15a`; blob previo: `ed8624efcdf9fee70fe7e8ede50201e3a66aa15a`.
- Revisión estática del HTML, cotejo de fuente y actualización de matriz. No se ejecutaron suites locales ni Actions.
- Estado: texto implementado; Beta manual y revisión de agrupación editorial pendientes.


### MAN-ELECTRICAL-CONTENT-102 — lote 22 / Parte VII: pruebas manuales y Monitoreo (2026-12-05)
- Fuente: Parte VII DOCX, «6. Pruebas de funcionamiento» y «8.4 Pruebas con Monitoreo»; artifact 15596249451 / run 46871152142.
- M4 §4.4.1 ya cubría alimentación, IGN, bloqueo, apertura, pánico y periféricos; faltaba comunicación y GNSS como pruebas explícitas y la distinción de estado por función instalada.
- Cambio: se amplió el checklist con comunicación, posicionamiento GNSS, periféricos específicos y registro correcto/con incidencia/no aplicable. Se aclaró que LEDs no prueban ubicación y que la prueba manual no reemplaza la validación de Monitoreo.
- M4 §4.4.6 ya cubre canal autorizado, confirmación, coordinación y validación remota; queda pendiente actualizar la matriz para reflejarlo.
- Backup exacto M4: `61aea080354dadb416cf184643d9bcfb6a28a70e`.
- Revisión estática y cotejo documental. Sin suites locales ni Actions; Beta manual pendiente.


### MAN-ELECTRICAL-CONTENT-102 — lote 23 / Parte VII: autodescarga de batería (2026-12-05)
- Fuente: Parte VII DOCX, estado de batería/autodescarga (806–829); artifact 15596249451 / run 46871152142.
- Auditoría M8: ya estaban presentes el cálculo acumulado de 0,58 mA, la comparación de consumo 180/35/145 mA, la tabla de tensión de 12 V, la comparación de consumo parasitario, las referencias de carga y las causas externas. No se repitieron.
- Cambio: M8 §8.4.5 ahora describe la comprobación de autodescarga de 24–48 h solo como método de banco autorizado, advierte sobre los efectos de desconectar la batería del vehículo y evita concluir un diagnóstico a partir de una sola lectura.
- Backup exacto M8: `a41e830800a0b30c1c651598170ba647b1de8835`.
- Revisión estática y cotejo de fuente. Sin suites locales ni Actions.
- Estado: texto implementado; matriz pendiente de reconciliación.


### MAN-ELECTRICAL-CONTENT-102 — lote 24 / Parte VII: protección, tendido y reinstalación (2026-12-05)
- Fuente: Parte VII DOCX §§8.5–8.7; artifact 15596249451 / run 46871152142.
- M4 ya cubría ocultamiento, sujeción, reinstalación de paneles, clips/tornillos e inspección visual. Se identificaron omisiones en tendido del arnés, puntos de aplastamiento, protección de conectores, reconexión y holgura de mecanismos.
- Cambio: M4 §§4.4.2–4.4.4 amplía ruta y protección del arnés, acceso de mantenimiento, presión sobre conectores, reinstalación y comprobación de funciones/mecanismos.
- Backup exacto M4: `315762ce25d713a671e284dd79a3651b2311b290`.
- Revisión estática y cotejo de fuente; sin suites locales ni Actions. Beta física pendiente.


### MAN-ELECTRICAL-CONTENT-102 — lote 25 / Parte VII: criterio de aceptación (2026-12-05)
- Fuente: Parte VII DOCX §§8.8–8.9; artifact 15596249451 / run 46871152142.
- M4 ya contenía los checklists parciales de pruebas, componentes, paneles, higiene, evidencias y monitoreo. Faltaba un criterio consolidado y una condición clara de no aceptación ante pruebas obligatorias pendientes.
- Cambio: M4 §4.4.8 reúne seguridad, instalación eléctrica, arnés, componentes, integridad física, pruebas, documentación y limpieza. M4 §4.4.6 ya no permite interpretar una incidencia pendiente como instalación aprobada.
- Backup exacto M4: `b981d70b70d94340698d1b2260f199ce4b148c62`.
- Revisión estática y cotejo de fuente; sin suites locales ni Actions. Matriz/Beta pendientes.


### MAN-ELECTRICAL-CONTENT-102 — lote 26 / Parte VII: vehículo no arranca después de bloqueo (2026-12-05)
- Fuente: Parte VII DOCX, fallas de instalación 515–592, «El vehículo no enciende después de realizar el corte»; artifact 15596249451 / run 46871152142.
- M8 ya cubría el relé con zumbido, accesorios y registro de reclamos; faltaba un flujo específico de parada y diagnóstico inicial para el no-arranque posterior a una prueba de bloqueo.
- Cambio: M8 §8.3 añade parada de pruebas, registro, inspección visual, consulta OEM, verificación de fusibles según estado eléctrico, reemplazo solo con mismo tipo/amperaje y escalamiento.
- No se trasladó el pinout 87a ni la instrucción de invertir terminales de la fuente por depender de configuración específica no validada.
- Backup exacto M8: `8722422c83ceaaca129bb32cd65b138585027cc1`.
- Revisión estática y cotejo de fuente; sin suites locales ni Actions.


### MAN-ELECTRICAL-CONTENT-102 — lote 27 / PDF páginas 63–68: localización de bomba e ignición (2026-12-05)
- Fuente: Manual Borrador.pdf, páginas 63–68, cotejadas con Parte V DOCX §§6.5.2–6.5.3.
- M7 ya describía etiquetas y ejemplos de fusibles/relés; faltaba el flujo de localización documental y la distinción entre fusible, relé y módulo de control de bomba.
- Cambio: M7 §7.5 añade referencias Fuel Pump/Fuel PMP y Fuel Pump Relay/R Fuel Pump, consulta de tapa/manual, identificación OEM por variante, acceso a fusilera y recorrido de arnés no universal; continuidad solo con circuito desenergizado y procedimiento OEM.
- Se excluyen pruebas en vivo sobre cables desconocidos, corte por color/calibre, pinouts y simulación de pestillo de puerta.
- Backup exacto M7: `59c854809cce87b335cd90d36982e9db141d9267`.
- Revisión documental y estática; sin suites locales ni Actions. Imágenes pendientes.


### MAN-ELECTRICAL-CONTENT-102 — lote 28 / PDF páginas 74–76: motocross 2T (2026-12-05)
- Fuente: Manual Borrador.pdf páginas 74–76, cotejadas con Parte V DOCX §§6.5.5–6.5.6.
- M9 ya mencionaba motocicletas de competición con servicio alternativo; faltaba identificar el caso de motocross 2T sin sistema DC/batería adecuada para GPS convencional.
- Cambio: M9 §9.1 aclara que no se debe forzar la instalación estándar y que debe evaluarse/ofrecerse GPS Móvil según disponibilidad y compatibilidad.
- Backup exacto M9: `f8db617f565e57ed347842ab50292078033c467f`.
- No se añadieron pinouts, colores, terminales ni cortes de CDI/bobina de alta.
- Revisión documental/estática; sin suites locales ni Actions.


### MAN-ELECTRICAL-CONTENT-102 — lote 29 / PDF páginas 97–98: coordinación con Monitoreo (2026-12-05)
- Fuente: Manual Borrador.pdf páginas 97–98; Parte VII §8.4.
- M4 §4.4.6 ya describía coordinación, canal autorizado, confirmación y permanencia del técnico; faltaba un mensaje modelo y la referencia de ubicación/puntos cercanos para la prueba GNSS.
- Cambio: M4 §4.4.6 incorpora mensaje con campos editables y solicitud de ubicación física/puntos de referencia para comparar con plataforma.
- Privacidad: no se incluyen datos reales ni se permite compartir IMEI/SIM, ubicación o fotos identificables en canales no autorizados.
- Backup exacto M4: `242098d632d9e2191f8aaa772e7485853db687fa`.
- Revisión estática y cotejo documental; sin suites locales ni Actions.


### MAN-ELECTRICAL-CONTENT-102 — lote 30 / PDF páginas 109–115: revisión por falla (2026-12-05)
- Fuente: Manual Borrador.pdf páginas 109–115; Parte VII sección X.
- M8 ya cubría ubicación, retrasos, relé, accesorios y no-arranque tras bloqueo. Se añadieron: reemplazo preferente por REC tras confirmar equipo descontinuado/dañado; movimiento falso por señal IGN; diagnóstico físico y funcional del botón de pánico; causas externas de arranque y derivación a taller competente.
- El aislamiento del GPS/restauración del circuito se mantiene condicionado a procedimiento autorizado. No se añadieron pinouts, colores ni reparación mecánica fuera de competencia.
- Backup exacto M8: `f82d7cb91f7a60a4257d41ca9872334552fae297`.
- Revisión documental/estática; sin suites locales ni Actions.
