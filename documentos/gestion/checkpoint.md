

### MAN-CP-MAN-UX-EDITORIAL-001-M2-M4-MOCKUP-START
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`. HEAD base: `876863b47d75767587967b9b0c33860d0fc1c049`.
- Auditoría previa registrada en `Auditoria_UX101_M2_M4.md`; M2 mockup omite 2.3.2/2.3.3 y M4 mockup omite tendido/ubicación/protocolo/evidencia/checklist 4.4.1–4.4.5.
- Próximo: ampliar mockups M2/M4. Respaldos exactos antes de editar; comparación inversa y Code Review estático.
- Restricciones: no modificar pinouts, tensiones, señales, relés, cableado, métodos de corte ni instrucciones OEM. QA navegador real no disponible.


### MAN-CP-MAN-SRC-011-P-START — revisión cruzada Partes IV–VI
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`. Commit base: 282fd0d89e59c928821c6183aa41cca354163bb9.
- Se inicia la revisión cruzada P0 de Partes IV–VI usando artifact 15602995648 (ZIP SHA-256 `a0a66e1644477cd272bea430ed4e591263d592e7c645402b8115e5c8051e34a4`).
- Se cotejan M2/M4/M7/M9. M7 conserva instrucciones históricas de relés/motocicletas y la prueba invasiva de corte, además de advertencias nuevas; estas advertencias no equivalen a retirar/validar las instrucciones antiguas.
- M9 contiene criterios generales de suspensión; modelos específicos, pines, cortes, señales, fusibles y procedimientos de micrófono siguen sujetos a OEM/experto y privacidad.
- No se modifica código ni contenido técnico. Plan UX083 y registros de auditoría/checkpoint/tarea/changelog en este commit.


### MAN-CP-MAN-SRC-011-O-START — sincronización de matriz de trazabilidad
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`. Commit base: 7db335e0c19566fba94d2a13780aee446b37f915.
- Se inicia la sincronización documental de la matriz con los commits recientes; no se reabre código ni tareas cerradas.
- Respaldo exacto de `Matriz_trazabilidad_fuentes_web.md`: blob `4bf5d928dc99d0d0abe14e5614a0dab00218d512` (113,242 caracteres; SHA coincide con origen).
- Se verifican los estados recientes: M6 §6.4 higiene/limpieza; M6 desmontaje/almacenamiento; M3 recepción y visualización; M4 tendido/registro. Permanecen bloqueos OEM, derechos de imagen y QA navegador.
- Plan UX082, auditoría, tarea y changelog registrados en este commit documental.
- Siguiente: añadir una sección de actualización de estado con referencias exactas, sin eliminar los registros históricos.


### MAN-CP-MAN-UX-RECEPTION-012-START — identidad documental y posición P
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`. Commit base: 12549fd117508469a18a56c44f723b220b03a043.
- Se inicia MAN-UX-RECEPTION-012, prioridad P1. Auditoría de M3 confirma que la instrucción textual omite año/VIN y respuesta ante discrepancias; también falta P para transmisión automática.
- Evidencia fuente ya documentada en Auditoría.md líneas 1188, 1637 y 1758: presentación 1 (detener/reportar discrepancia de placa) y presentación 2 (neutral o P según transmisión).
- Respaldo exacto M3: blob `8de683ab8aeb659e42b17751678a50761a1ce767` (contenido íntegro, 27,657 caracteres).
- Alcance: añadir solo año/VIN, detención y reporte ante discrepancia, y P/neutral según transmisión. No alterar Smart Key, imágenes, formulario, CSS ni JavaScript.
- Plan UX081 y registros de inicio incluidos en este commit documental. Siguiente: implementación mínima, comparación inversa y revisión estática.


### MAN-CP-MAN-UX-SAFETY-011-START — auditoría de prueba de corte peligrosa en M7
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`. Commit base: 2361b4148d2c88fc07da730c06cea1f3c8d862cf.
- Siguiente prioridad P0 recuperada de `Consolidacion_prioridades_UX.md`: retirar o sustituir la instrucción de cortar un cable sospechoso e intentar arrancar el vehículo.
- Auditoría de `modulos/modulo7.html`: línea 361 (bloque «Prueba de confirmación de Ignición») instruye cortar el cable con el vehículo apagado e intentar encenderlo; el texto presenta el resultado como confirmación del cable de corte. El procedimiento es invasivo y no identifica de forma segura una señal.
- Evidencia previa concordante: `Auditoría.md` líneas 735, 871, 1149 y 1659; la consolidación P0 indica que la edición requiere aprobación técnica/OEM.
- Respaldo exacto de M7: blob `f2a07294533cfc709e2d1d330e17dbede6c4c94d` (coincide con el blob de origen; contenido íntegro, 23,003 caracteres).
- No se modifica HTML/CSS/JS ni se altera ningún procedimiento. La sustitución queda bloqueada hasta aprobación del responsable técnico/OEM; no se inventa un método alternativo ni valores de medición.
- Plan UX080 y auditoría/tarea/checkpoint/changelog registrados en este commit documental.
- Siguiente: obtener aprobación técnica y fuente OEM aplicable; en paralelo, continuar tareas editoriales/UX que no requieran alterar procedimientos eléctricos.
### MAN-CP-MAN-IMG-RECOVERY-001 — extracción ampliada DOCX/PDF
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Commit base: caa1c6ab6210efec78dbd42c1707f1b42b246afb.
- Hallazgo: el workflow previo extraía directamente los medios DOCX, pero para PDF solo guardaba texto y renderizaba las primeras 40 páginas; no extraía sistemáticamente imágenes incrustadas.
- Se añade scripts/extraer_medios_fuentes.py y un paso dedicado en extraccion-fuentes.yml.
- PDF: extrae imágenes XObject por página, intenta recuperar máscaras de transparencia, detecta xrefs adicionales y conserva render completo de páginas sin objetos raster recuperables.
- DOCX: audita cada medio ya extraído, valida formatos raster/SVG y marca WMF/EMF para conversión; el mapa existente indica párrafo/tabla y contexto.
- Genera extraccion/inventario_medios_fuentes.tsv con documento, página, apartado/contexto, nombre de archivo, formato, bytes, SHA-256, estado y alternativa de extracción manual con nombre recomendado.
- Los fallos bloquean el workflow con ubicación y nombre esperado; no se solicita al usuario subir una imagen si el extractor ya la recuperó.
- Pendiente: ejecutar Actions, revisar el artefacto y validar con PDFs reales del repositorio.

### MAN-CP-MAN-UX-TOOLS-MULTIMETER-001-COMMIT — ilustración publicada
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- Commit: 18f5897e9b86a722294870d9f81e062262629f6f.
- GitHub Pages run 46873616679: SUCCESS.
- M5 incorpora assets/images/m5_multimetro_digital.svg, ilustración original sin marca ni modelo, bajo el apartado Multímetro digital.
- Parte I image13 con marca «pngtree» no se publicó.
- SVG XML/render PASS; 3,311 bytes; referencia única; alt descriptivo; nota referencial; comparación inversa HTML PASS; CSS sin cambios.
- Pendiente: QA visual responsive en navegador real.

### MAN-CP-MAN-UX-RECEPTION-IMG-009D-REVIEW-26 — duplicados de medios Parte II
- image25.png coincide píxel a píxel con assets/images/m1_inspeccion_de_vehiculo_11.png (889×523).
- image26.png coincide píxel a píxel con assets/images/m1_inspeccion_de_vehiculo_12.png (923×635).
- image27/image29 coinciden píxel a píxel con asset _14 (979×567); image28/image30 coinciden con asset _15 (711×403).
- Los recursos ya están publicados en M3; no duplicar ni crear nuevos assets. Se cierra el cotejo de estos medios.

### MAN-CP-MAN-UX-TOOLS-MULTIMETER-001 — ilustración original integrada
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- Se descarta Parte I image13 por marca de agua «pngtree»; no se copia ni publica.
- Se crea assets/images/m5_multimetro_digital.svg: ilustración vectorial original genérica, sin marca/modelo ni conexiones de vehículo.
- Se inserta en M5 bajo «Multímetro digital», con alt descriptivo y nota de variación por modelo. CSS sin cambios.
- Validación local: XML SVG parse PASS; render PNG PASS; SVG 3,311 bytes, viewBox 800×600, sin recursos externos. Comparación inversa HTML exacta y referencia única PASS.
- Pendiente: revisión visual en navegador y despliegue Pages.

### MAN-CP-MAN-UX-TOOLS-MULTIMETER-001-START — sustituir recurso con marca de agua
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Commit base: e056c5d48900d24804b3ee7a68a28a4cf5ad603e.
- Parte I image13.png (2500×1663; SHA-256 fe18865ae39566c9633405eb6375157963eee8f7abff09e4e11dd8e4fe8e24bd) es una fotografía de multímetro con marca de agua repetida «pngtree»; no se publicará.
- M5 ya tiene la sección «Multímetro digital» con texto y advertencia, pero sin imagen. La búsqueda de nombres de assets no encontró alternativa limpia identificable.
- Decisión: crear una ilustración SVG original, genérica y sin marca/modelo ni pinout, insertarla después del párrafo descriptivo; añadir nota de que es referencial.
- Respaldo exacto de modulos/modulo5.html creado en documentos/gestion/respaldo/2026-12-02_MAN-UX-TOOLS-MULTIMETER-001/.
- Plan UX071. CSS sin cambios previstos.

### MAN-CP-MAN-UX-PARTV-IMG-006C-COMMIT — integración M7 confirmada
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- Commit funcional: 4e7433d5067d6299032367927d17ea72e7918f33.
- GitHub Actions run 46872428782: SUCCESS; GitHub Pages build/deployment run 46872549985: SUCCESS.
- M7 incorpora m7_sleep_mode_locks.webp (450×225, 20,612 bytes) y m7_testigo_motor.webp (1280×1024, 8,902 bytes, transparencia preservada).
- image13 se ubica tras la lista Central Lock y antes de la explicación Sleep Mode; image14 después de la advertencia de corte a bomba, identificada como ejemplo de testigo variable por vehículo.
- Comparación inversa exacta, IDs únicos, referencias únicas y alt descriptivos PASS. CSS sin cambios.
- Pendiente: QA visual responsive en navegador real.

### MAN-CP-MAN-UX-PARTV-IMG-006C — iconos de M7 integrados
- Fecha: 2026-12-02. GitHub Actions run: 46872428782.
- Parte V image13.png (b01100d5f330dd39faa5d6d8d5f0161bd9ca431b57fc84a08a67941ca664dbc0) se convierte a m7_sleep_mode_locks.webp; insertada tras la lista de cierre centralizado y antes de la explicación Sleep Mode.
- Parte V image14.png (3da6cbfde92a672a03ce04536e8ff1b7357a7dcc648601ac26315b3270a85010) se convierte a m7_testigo_motor.webp con transparencia preservada; insertada tras la advertencia de corte a bomba con nota de ejemplo y variación por vehículo.
- WebP lossless: locks 20612 bytes (e6a33b48aecd9a298489f50f732205557c07cad6590abbe1ebaf8ea78f0d1348); testigo 8902 bytes (f78793b7fe14cb73a70d77a75df1f41bd51a9fca8d7ed384c023ebdf14a5bf1d).
- Comparación inversa exacta del HTML; IDs únicos; dos referencias únicas con alt descriptivo. CSS sin cambios.
- Pendiente: QA visual responsive y revisión de legibilidad en navegador real.

### MAN-CP-MAN-UX-PARTV-IMG-006C-IMPLEMENT — integrador de iconos M7 preparado
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Commit base: 4a598b525051bc60412ddad3f8c6163152b587d0.
- Se añade scripts/integrar_iconos_sleep_mode_m7.py y un paso en extraccion-fuentes.yml después de las integraciones existentes.
- El script verifica SHA/dimensiones de image13/image14, convierte a WebP lossless, preserva transparencia, inserta en los dos anchors auditados y aplica comparación inversa/validaciones.
- Se añade guard idempotente: estado final completo y válido se omite; estado parcial bloquea.
- Pendiente: GitHub Actions y verificación de commit/artefactos.
 
### MAN-CP-MAN-UX-PARTV-IMG-006C-START — integración de iconos M7
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Commit base: 39c88425ba7c7e7611312d4e296b06ec0bdb820a.
- Auditoría de origen confirma image13 en p98/p100 para bloqueo/desbloqueo de seguros en Sleep Mode e image14 en p108 para testigo de motor en consideraciones de corte de bomba.
- M7 ya contiene el procedimiento de cierre centralizado/Sleep Mode y la advertencia de posibles testigos por corte a bomba. CSS dispone de .img-container responsive.
- Respaldo exacto de M7 y workflow creado en documentos/gestion/respaldo/2026-12-02_MAN-UX-PARTV-IMG-006C/.
- Alcance: insertar solo los dos iconos, convertir a WebP lossless y conservar transparencia; sin cambiar CSS ni procedimientos técnicos.
- Siguiente: implementar con comparación inversa, validar referencias/alt/IDs y ejecutar Actions.

### MAN-CP-MAN-UX-PARTV-IMG-006B-VALIDATED — mapa XML DOCX validado
- Fecha: 2026-12-02. Run 46871152142: SUCCESS. Artifact 15596249451.
- El mapa extraccion/docx_image_context.tsv contiene 260 referencias de imagen entre las siete fuentes DOCX; 260 con estado OK y cero relaciones no resueltas.
- El mapa conserva documento, índice de párrafo/tabla, medio, alt disponible, texto anterior/actual/siguiente, bytes y SHA-256.
- Prueba sintética inline/tabla y relación no resuelta PASS; el bypass CRC replica el comportamiento ya usado por el extractor.
- El integrador M5 reconoce el estado completo, valida bloques/ubicaciones/IDs/referencias/alt y omite sin escribir ni crear commit. Log: «M5 ya está integrada y validada».
- Integraciones M3 previas se reconocieron como existentes y omitieron commits duplicados. GitHub Pages run 46871150181: SUCCESS.
- Siguiente: usar el mapa para completar la matriz de Parte V; no publicar diagramas/QR/modelos específicos sin validación.

### MAN-CP-MAN-UX-AUTO-IMG-RETRY-FIX — ejecución de correcciones validada
- Run 46871152142: SUCCESS; el paso de mapeo produjo 260 filas; integrador M5 idempotente PASS; upload artifact SUCCESS.
- El fallo anterior 46870198451 queda resuelto por las correcciones de CRC e idempotencia.
 
### MAN-CP-MAN-UX-AUTO-IMG-RETRY-FIX — correcciones de reejecución
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Commit base: f887fa28bd6c6ecefb3ca69617541f793c4c244d.
- Se replica en el mapa DOCX el bypass CRC ya usado por el extractor existente.
- El integrador M5 reconoce el estado final completo, verifica bloques, ubicaciones, IDs, referencias y alt, y termina con éxito sin escribir ni crear commit. Los estados parciales siguen bloqueados.
- Pruebas sintéticas previas: DOCX inline/tabla PASS; relación no resuelta PASS; py_compile PASS. Repetir Actions para validar CRC real e idempotencia real.
- Run anterior 46870198451 falló por ambos problemas; no se declara PASS hasta validar la nueva ejecución.

### MAN-CP-MAN-UX-PARTV-IMG-006B-RETRY-CRC-START — corregir CRC de DOCX
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Commit base: a3f5053df8c938dee1b4cf9a64433082c3792471.
- Run 46870198451: extracción y paso de mapeo se ejecutan, pero ZipFile lanza Bad CRC-32 al leer medios. El workflow de extracción ya desactiva la verificación CRC por una anomalía conocida de las fuentes; el script nuevo debe usar el mismo comportamiento para poder leer los XML/media.
- Respaldo exacto del script creado en documentos/gestion/respaldo/2026-12-02_MAN-UX-PARTV-IMG-006B/scripts__mapear_imagenes_docx.py.
- Alcance: importar zipfile y aplicar el mismo bypass CRC existente antes de abrir DOCX. No modificar los archivos fuente.
- Siguiente: repetir pruebas sintéticas y Actions; comprobar que el TSV real contiene referencias.

### MAN-CP-MAN-UX-TOOLS-IMG-001-IDEMPOTENCY-START — corregir reejecución del integrador M5
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Commit base: a3f5053df8c938dee1b4cf9a64433082c3792471.
- Run 46870198451: el workflow llega al integrador M5 y falla porque el script trata el estado completamente integrado como una integración parcial.
- Respaldo exacto del script creado en documentos/gestion/respaldo/2026-12-02_MAN-UX-TOOLS-IMG-001-IDEMPOTENCY/scripts__integrar_herramientas_m5.py.
- Alcance: validar el estado final completo y salir con éxito sin crear commit cuando ya están presentes exactamente una vez la imagen nueva, cutter, crimpadora corregida y grupo restante. Mantener bloqueo para estados parciales o inconsistentes.
- Siguiente: probar estado original, estado final y estado parcial sintéticos; reejecutar Actions.

### MAN-CP-MAN-UX-PARTV-IMG-006B-IMPLEMENT — mapa de contexto DOCX incorporado
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- Se añade scripts/mapear_imagenes_docx.py y un paso del workflow antes de las integraciones; el TSV queda dentro del artifact temporal.
- El parser recorre párrafos y tablas en orden, resuelve a:blip y v:imagedata internos, captura contexto textual anterior/actual/siguiente, alt disponible, bytes y SHA-256; relaciones no resueltas se registran sin detener el lote.
- Prueba sintética local PASS: dos referencias (imagen inline y en tabla), contexto anterior/siguiente, hash de 64 caracteres y número de tabla. py_compile PASS.
- Pendiente: ejecución GitHub Actions y revisión del TSV real de Parte V; no se modifican fuentes ni contenido publicado.
 
### MAN-CP-MAN-UX-PARTV-IMG-006B-START — inicio del mapa de contexto DOCX
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Commit base: 0126de82a7396299d4881d7353b4787677fa3e09.
- Hallazgo: el workflow extrae medios y texto DOCX por separado, sin asociar cada medio con el párrafo/tabla y contexto textual de origen.
- Se limita la tarea a generar un TSV temporal para auditoría; no se modificarán fuentes ni contenido del manual.
- Respaldo exacto del workflow creado en documentos/gestion/respaldo/2026-12-02_MAN-UX-PARTV-IMG-006B/. Plan UX065 y tarea registrados.
- Siguiente: implementar parser XML DOCX, probar con archivos sintéticos y conectar el resultado al artifact existente.

### MAN-CP-MAN-UX-PARTV-IMG-006A — inventario visual inicial de Parte V
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Artifact: 15565065767.
- Se inspeccionan visualmente los 31 medios extraídos del DOCX Parte V (contact sheet y archivos individuales); se registran dimensiones y SHA-256 para trazabilidad en Auditoría.md.
- image24.png coincide píxel a píxel con assets/images/warning_icon.png; se conserva el asset existente y no se duplica.
- image10/image11/image12/image29 son QR ya decodificados en el registro anterior; no se publican mientras no se verifiquen disponibilidad, contenido y autorización.
- image4/image18/image23 son diagramas de relé diferentes entre sí y no equivalentes a los diagramas actuales de M7; no reemplazar ni mezclar sin validar cada variante.
- Las figuras de fusileras/diagramas (image5/image6/image7/image15/image16/image17/image31) y las fotografías de cableado/vehículos requieren identificar modelo, contexto y destino exactos antes de publicarse.
- image13 (iconos de bloqueo) e image14 (testigo de motor) quedan sin destino confirmado.
- Sin cambios de código ni assets. La matriz Parte V continúa abierta; QA responsive global pendiente.

### MAN-CP-MAN-UX-TOOLS-IMG-001-CLOSE — commit funcional verificado
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- Commit funcional: 44eeb578808f4e14b3b82ce4d3013750c90a1e6e.
- GitHub Actions run 46797782679: SUCCESS; artifact fuentes-extraidas 15565065767 disponible.
- M5 incorpora m5_pelacables.webp; cutter _4 y crimpeadora _5 están bajo sus encabezados; alt de _5 corregido. Comparación inversa y validaciones estáticas PASS.
- Pendiente: QA visual responsive y revisión separada del relay de Parte II image8.

### MAN-CP-MAN-RELAY-IMG-002-AUDIT — auditoría de correspondencia de relay
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Commit base: 44eeb578808f4e14b3b82ce4d3013750c90a1e6e.
- Se inspecciona visualmente Parte II image8.png desde el artifact 15565065767 (fuente 264×392) y se compara con las imágenes actualmente publicadas en M7.
- La imagen fuente muestra un relé gris distinto del relé Bosch negro de assets/images/m2_configuracion_del_relee_1.png; no es duplicado visual.
- La fotografía fuente no permite confirmar con suficiente legibilidad el número/modelo de terminales ni verificar que corresponda al relé de cinco pines descrito en el checklist de materiales. M7 ya contiene imágenes de relé y diagramas 30/85/86/87/87a; insertar image8 junto a ellos podría inducir a confundir variantes.
- Decisión: no publicar ni mover image8 en esta fase. Mantener el recurso fuente sin cambios hasta cotejar marcado/modelo y pinout con una fuente legible/OEM. No inferir conexiones ni convertir la imagen en instrucción.
- Resultado: auditoría visual completada; integración bloqueada por identidad técnica insuficiente. Próximo trabajo: continuar la matriz visual con recursos no ambiguos y conservar el QA responsive pendiente.
 
### MAN-CP-MAN-UX-TOOLS-IMG-001 — correspondencia de herramientas M5 corregida
- Fecha: 2026-12-02. GitHub Actions run: 46797782679.
- Parte II image4.jpeg (1200×1147; SHA-256 be4bd3be4fdfb9660ebe85c850ea47cc5e0145f0fd8e72c9c5cfbf751b931708) es un pelacables/desguarnizador de mangos rojos; se publica m5_pelacables.webp (1200×1147; 32482 bytes; SHA-256 d1921fc1cf340b219d3595e9977d1ebf9fc3cfa5dbe11ff6ee03d58098d621ff).
- Se reubica m1_herramientas_necesarias_4.png (cutter) bajo «Navaja o Cutter» y m1_herramientas_necesarias_5.png bajo «Remachadora». Se corrige el alt de _5: la imagen muestra una pinza crimpeadora, no un pelacables.
- Se mantiene _3 (ratchet/llaves) y _6 (corte diagonal) bajo «Otras Herramientas».
- Comparación inversa exacta del HTML reconstruido; IDs únicos; referencias únicas; texto sin cambios.
- Respaldo M5: blob 9e07dc4ce1bbaefa64ef8d5db847d305a6a92fef. CSS sin cambios: blob 36f0d49b9f61afe5a3c4707f0f3840c5525ef1ab.
- Pendiente: QA visual responsive y revisión de imágenes de herramientas/relay restantes.

### MAN-CP-MAN-UX-TOOLS-IMG-001-RETRY — corregir precondición de reubicación
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Commit base: a5fddefd2e5feeb887a168ad1ae4ce779c1e63a9.
- Run 46797573520: extracción y todos los pasos previos PASS; el script M5 se detuvo porque la comprobación previa rechazaba los bloques _4 y _5 que todavía estaban en su grupo original (precisamente los que debía mover).
- No se generó commit funcional ni se alteró M5. Se corrige la precondición: solo bloquear si la imagen nueva o el bloque _5 ya corregido aparecen parcialmente; se permite que _4/_5 antiguos permanezcan en el grupo inicial.
- Siguiente: volver a ejecutar el flujo y verificar la comparación inversa del HTML.
 
### MAN-CP-MAN-UX-TOOLS-IMG-001-START — auditoría de herramientas M5
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Commit base: 82d16e00b431105fc116d8b832a1f030c905a114.
- En M5, _4 muestra un cutter y _5 muestra una pinza crimpeadora aunque su alt actual la describe como pelacables. Ambos están agrupados bajo «Otras Herramientas» en lugar de sus secciones.
- Parte II image4.jpeg (1200×1147; SHA-256 be4bd3be4fdfb9660ebe85c850ea47cc5e0145f0fd8e72c9c5cfbf751b931708) es un pelacables auténtico sin equivalente en assets actuales.
- Se reubicarán _4 y _5 bajo Cutter/Remachadora, se corregirá el alt de _5 y se añadirá image4 bajo Pela Cable. _3/_6 se conservarán en Otras Herramientas.
- Respaldo M5 blob 9e07dc4ce1bbaefa64ef8d5db847d305a6a92fef; CSS blob 36f0d49b9f61afe5a3c4707f0f3840c5525ef1ab.
- Siguiente: generar WebP, reorganizar referencias y comparar inversamente el HTML.

### MAN-CP-UX-RECEPTION-IMG-009F-CLOSE — formato de orden publicado
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- Commit funcional: 4233a598943d819bf6a2fbb687e594784abff682.
- GitHub Actions run 46796496850: SUCCESS; los pasos anteriores image16/17, image14/15, image19/20/22/24 y WMF/EMF fueron omitidos correctamente por guardas idempotentes.
- Se publica m3_formato_orden_trabajo_recepcion.webp (1200×1031; 127,448 bytes; SHA-256 5db7b2a40fe21809ecd3cadb461a4f0cd9d618f5828f754e72295a36eda60bb7) a partir de image12/image13 duplicadas exactamente.
- Se inserta en M3 §4 después de la infografía de recepción y antes de §5. CSS específico con máximo 760px.
- Comparación inversa HTML/CSS PASS; IDs únicos; referencia y alt únicos; recursos anteriores preservados.
- Pendiente: QA visual desplegado y legibilidad de campos pequeños en móvil.
- Siguiente: continuar inventario de recursos de Parte II y III, resolver multímetro image13 Parte I con licencia y ejecutar QA responsive/teclado.
 
### MAN-CP-UX-RECEPTION-IMG-009F — formato de orden de trabajo integrado
- Fecha: 2026-12-02. GitHub Actions run: 46796496850.
- Parte II image12.png e image13.png son duplicados exactos (1294×1112; SHA-256 97e8f40d7ff0be8aa553656f4145e8e87608e668c43591ab0e348457a64d68e8); se utiliza una sola copia.
- Se publica m3_formato_orden_trabajo_recepcion.webp (1200×1031; 127448 bytes; SHA-256 5db7b2a40fe21809ecd3cadb461a4f0cd9d618f5828f754e72295a36eda60bb7).
- Se inserta después de la infografía de recepción en M3 §4 y antes del protocolo de inspección visual interior §5.
- El alt describe el formato y sus campos; CSS dedicado con ancho fluido y máximo 760px.
- Comparación inversa HTML/CSS exacta; IDs únicos; referencia única; infografías previas preservadas.
- Pendiente: QA visual desplegado móvil/escritorio y revisión de legibilidad de campos pequeños.

### MAN-CP-UX-RECEPTION-IMG-009F-START — auditoría de formato de orden de trabajo
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Commit base: 9efb21c8135b816c19e2a03379eaaafc2a365b81.
- Parte II image12.png e image13.png son duplicados exactos (1294×1112; SHA-256 97e8f40d7ff0be8aa553656f4145e8e87608e668c43591ab0e348457a64d68e8). El contenido es un formato anotado de orden de trabajo para recepción del vehículo.
- El recurso no tiene equivalente directo identificado en los assets web actuales. Su ubicación funcional es M3 §4, después de la infografía de recepción y antes de §5.
- Respaldo M3 blob 2b5a82f0154bb3a72f25bd380082306e5fe453c5; CSS blob 2a91a4a187ed7b7d0c5e4846366860bbdf28e589.
- Siguiente: publicar una sola copia WebP optimizada, validar referencia/alt/responsividad y registrar commit/checkpoint.

### MAN-CP-UX-RECEPTION-IMG-009E-CLOSE — recursos vectoriales confirmados
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- Commit funcional: 48af679c1223a6dda15f52b7ead14c3d9a0eeb35.
- GitHub Actions run 46795675689: SUCCESS (instalación LibreOffice Draw, extracción, pasos idempotentes previos, conversión WMF/EMF, integración y artifact upload).
- Se publican m3_giro_llave_y_testigos.webp (1226×356; 33,908 bytes; SHA-256 2a11fcf5a80e08aee0a0ecf5cf8e5b5d69e4c9c17d1c2c59eff52c156e48b36c) y m3_cambio_manual_velocidades.webp (628×437; 17,064 bytes; SHA-256 77b2a1332a4e72d3b65e5c71e77c379dfb151d21185595e4b9b9efaa8b4cdf37).
- M3 §6 incluye un segundo grid complementario para llave/testigos y transmisión manual; se reutiliza el CSS responsive existente.
- image23, image25, image26 y collages 27–30 permanecen cubiertos por assets existentes con coincidencia píxel a píxel.
- Siguiente: resolver image13 (multímetro con marca de agua, sin licencia verificable), revisar recursos de otras partes y ejecutar QA visual móvil/escritorio/teclado.
 
### MAN-CP-UX-RECEPTION-IMG-009E — WMF/EMF convertidos e integrados
- Fecha: 2026-12-02. GitHub Actions run: 46795675689.
- image18.wmf (SHA-256 eb367414c3b65a8a695abbd4725ce5fe6cd461d87530aee4369fcece2e44ff52) contiene giro de llave y testigos del tablero; convertido mediante LibreOffice/PyMuPDF, recortando solo márgenes blancos.
- image21.emf (SHA-256 5ec2c1aecd8210204db816b8fddec8d3cfe8ff2ad7ee92dccfbedaf56aa92540) contiene operación de palanca de cambios manual; convertido mediante LibreOffice/PyMuPDF, recortando solo márgenes blancos.
- Se publican {'m3_giro_llave_y_testigos.webp': ((1226, 356), 33908, '2a11fcf5a80e08aee0a0ecf5cf8e5b5d69e4c9c17d1c2c59eff52c156e48b36c'), 'm3_cambio_manual_velocidades.webp': ((628, 437), 17064, '77b2a1332a4e72d3b65e5c71e77c379dfb151d21185595e4b9b9efaa8b4cdf37')}; se agregan como grid complementario en M3 §6 tras el grid de seguridad/encendido y antes del diagrama del interruptor.
- Comparación inversa HTML exacta; IDs únicos; referencias únicas y alt text descriptivos; CSS existente .img-grid-ignition reutilizado sin cambios.
- Pendiente: QA visual desplegado móvil/escritorio y teclado/navegador real.

### MAN-CP-UX-RECEPTION-IMG-009E-START — auditoría WMF/EMF
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Commit base: cc49a588ed73da677fc13a5d3fd6ddf9722f016d.
- Parte II image18.wmf (SHA-256 eb367414c3b65a8a695abbd4725ce5fe6cd461d87530aee4369fcece2e44ff52) contiene giro de llave y testigos del tablero; image21.emf (SHA-256 5ec2c1aecd8210204db816b8fddec8d3cfe8ff2ad7ee92dccfbedaf56aa92540) contiene una palanca de cambios manual.
- No se identifican assets web equivalentes; son complementarios a los diagramas y fotos ya publicados.
- Conversión local de prueba: LibreOffice Draw a PDF, PyMuPDF a raster y recorte de márgenes blancos. Se confirma que ambos medios son legibles.
- Respaldo M3 blob 2b5a82f0154bb3a72f25bd380082306e5fe453c5; CSS blob 2a91a4a187ed7b7d0c5e4846366860bbdf28e589.
- Siguiente: incorporar LibreOffice Draw al runner, convertir a WebP, añadir grid complementario M3 §6 y registrar commit/checkpoint.

### MAN-CP-UX-RECEPTION-IMG-009D-CLOSE — controles de seguridad y encendido confirmados
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- Commit funcional: 80b045d9f45723a2b89b8584b751998cbc3724c6.
- GitHub Actions run 46794312159: SUCCESS (extracción, scripts idempotentes previos, integración image19/20/22/24 y artifact upload).
- Se publican cuatro WebP independientes en M3 §6, agrupados en grid 2 columnas escritorio / 1 columna móvil.
- Auditoría de medios restantes: image23 coincide píxel a píxel con m1_inspeccion_de_vehiculo_7.png; image25 coincide píxel a píxel con m1_inspeccion_de_vehiculo_11.png; image27/29 coinciden píxel a píxel con m1_inspeccion_de_vehiculo_14.png; image28/30 coinciden píxel a píxel con m1_inspeccion_de_vehiculo_15.png. No se duplican.
- image13 de Parte I es un multímetro con marca de agua Depositphotos. En las 214 imágenes fuente y 86 assets del inventario no se identifica un sustituto autorizado equivalente. No se elimina marca de agua ni se publica sin licencia.
- Siguiente: continuar auditoría de medios restantes (image18 WMF, image21 EMF, image26 y recursos de otras partes) y resolver recurso autorizado de multímetro; QA visual desplegado móvil/escritorio pendiente.
 
### MAN-CP-UX-RECEPTION-IMG-009D — controles de seguridad y encendido ilustrados
- Fecha: 2026-12-02. GitHub Actions run: 46794312159.
- Parte II image19: freno de estacionamiento; image20: pedal de freno; image22: selector de cambios; image24: botón Start/Stop. Se verifican hashes fuente y dimensiones en el script.
- Se publican cuatro WebP independientes: {'m3_freno_estacionamiento.webp': (38086, '90f8e4cb136c83aa3a69cc98d2cba8b17c1a28f02d440f4e56e7ce58ef938ef6'), 'm3_pedal_freno_arranque.webp': (40452, '9c4843dd916cb76ef77006b679f1728a03cd0bc06a5b22e1329316259fec1dea'), 'm3_selector_cambios.webp': (83754, 'cfdb47d57f4984eb4a7b7ac848cbcdda0b7cf51317798d30f09aee664e3ac736'), 'm3_boton_start_stop.webp': (18418, '06b9301e8b3eb9396dddefbbe32e2cad727234339c5340375c72ffb605483f39')}.
- Se agrupan en M3 §6 tras el procedimiento textual de encendido, antes del diagrama de posiciones del interruptor. Diseño 2 columnas en escritorio y 1 columna en móvil.
- Comparación inversa HTML/CSS exacta; IDs únicos; referencias únicas y alt descriptivos; imágenes _19/_22 existentes y recursos image14–image17 conservados.
- Pendiente: QA visual desplegado móvil/escritorio y teclado/navegador real.

### MAN-CP-UX-RECEPTION-IMG-009D-RETRY — guardas idempotentes de integración
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Commit base: 93e6cafd82b5be8d2b6dbc344ee7f58971cb7d9e.
- Run 46793962389: extracción PASS; el script de image16/17 creó un commit documental repetido porque la guarda de idempotencia no quedó incluida en el archivo versionado. El script image14/15 se detuvo en comparación inversa al encontrar las imágenes ya integradas en HEAD; no hubo modificaciones funcionales nuevas.
- Se incorporan ahora guardas idempotentes reales en ambos scripts: si los bloques HTML, reglas CSS ya existen, se omite el commit duplicado y se continúa con la siguiente etapa.
- Commit documental adicional generado por el primer script: 93e6cafd82b5be8d2b6dbc344ee7f58971cb7d9e. Solo repite registros de continuidad; no modifica M3/CSS/assets.
- Siguiente: ejecutar nuevamente el workflow; los dos scripts previos deben omitir cambios y el script de seguridad/encendido debe completar image19/20/22/24.
 
### MAN-CP-UX-IMG-MATRIX-004D — imagen17 identificada e integrada en M3
- Fecha: 2026-12-02. GitHub Actions run: 46793962389.
- DOCX Parte II image17.png: 2398×3198; SHA-256 95ea05805a1dd07ea80b10f4109e0a5242c2d566bb9bd77c868977fb1722666a. Coincide con la infografía «Procedimiento obligatorio de inspección visual interna al recibir el vehículo».
- El recurso existente m1_inspeccion_de_vehiculo_17.png es una fotografía panorámica de tablero (640×287 en el inventario); no corresponde a image17 de la fuente. Se conserva sin modificación y sin renombrar.
- Se crea assets/images/m3_protocolo_inspeccion_visual_interior.webp (1200×1600; 228274 bytes; SHA-256 1ddf47d9e5ef3a3cf26dddd9d5611a74995cd8f51026a459167be51b877e0b0f; WebP quality 88).
- Se inserta después del bloque de texto del apartado 5 «Protocolo de Inspección Visual Interior» y antes del apartado 6 «Procedimiento estándar de Inspección».
- Se conserva el contenido textual existente; la infografía complementa componentes, pertenencias y registro fotográfico.
- Comparación inversa HTML/CSS exacta para la nueva inserción/regla; IDs únicos; referencias únicas y alt text descriptivos; la fotografía previa _17 permanece referenciada una vez.
- Pendiente: revisión visual desplegada móvil/escritorio y teclado/navegador real.

### MAN-CP-UX-RECEPTION-IMG-009D-START — auditoría de imágenes de seguridad y encendido
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Commit base: 548c47d1535ac8065eb93d0e1624d2646f93737a.
- Parte II image19 (600×400) muestra freno de estacionamiento; image20 (768×576) pedal de freno; image22 (1200×675) selector de cambios; image24 (626×417) botón Start/Stop.
- Los recursos _19/_22 publicados en M3 son diagramas distintos y se conservan; no hay archivos web _20/_24 equivalentes.
- Destino: M3 §6, después del procedimiento textual y antes del diagrama del interruptor. Se propone grid responsive 2 columnas escritorio / 1 móvil.
- Respaldo M3 blob 2b5a82f0154bb3a72f25bd380082306e5fe453c5; CSS blob 2a91a4a187ed7b7d0c5e4846366860bbdf28e589.
- Siguiente: verificar hashes, generar WebP, integrar y registrar commit/checkpoint.

### MAN-CP-UX-RECEPTION-IMG-009C-CLOSE — commit image14/image15 confirmado
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- Commit funcional: b9e65ce5e82d1e18f241893bc6d9a727abd6ac9d.
- GitHub Actions run 46793170362: SUCCESS (extracción, integración, artifact upload).
- GitHub Pages run 46793317799: SUCCESS (build, report-build-status y deploy).
- Se publican m3_procedimiento_recepcion_vehiculo.webp y m3_identificacion_vehiculo.webp en M3 §4 y §6.
- Los assets _14/_15 existentes se conservan porque son collages de controles interiores, no las infografías originales.
- Commit incluye M3, CSS, dos WebP, auditoría, tareas, changelog, plan y checkpoint.
- Siguiente: continuar cotejo de medios restantes de Parte II (llave/control, pedal, selector, botón Smart Key y collages); verificar multímetro autorizado; QA visual desplegado móvil/escritorio.
 
### MAN-CP-UX-RECEPTION-IMG-009C-CLOSE — commit de image14/image15 confirmado
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- Commit funcional: b9e65ce5e82d1e18f241893bc6d9a727abd6ac9d.
- GitHub Actions run 46793170362: SUCCESS (extracción, scripts de integración, artifact upload).
- Se publican m3_procedimiento_recepcion_vehiculo.webp y m3_identificacion_vehiculo.webp en M3 §4 y §6.
- Los assets _14/_15 existentes se conservan porque son collages de controles interiores, no las infografías originales.
- Commit incluye M3, CSS, dos WebP, auditoría, tareas, changelog, plan y checkpoint.
- Siguiente: continuar cotejo de medios restantes de Parte II (llave/control, pedal, selector, botón Smart Key y collages); verificar multímetro autorizado; QA visual desplegado móvil/escritorio.
 
### MAN-CP-UX-RECEPTION-IMG-009C — infografías de recepción e identidad integradas
- Fecha: 2026-12-02. GitHub Actions run: 46793170362.
- Parte II image14.png (842×1264; SHA-256 28a7d985507adacaa669a43eb303ea7d59d95796bbf2d428f3723e8c208950a0) es el procedimiento de recepción: acercamiento cordial, saludo/presentación, solicitud de llaves/control y acompañamiento.
- Parte II image15.png (1047×1203; SHA-256 3be90545ca18e2fae785c240b3384671308d2721b20f3c1ee37f910ccba312e3) es la infografía de identificación: marca, modelo, color, año, placa y VIN, con regla de cotejo contra la OT.
- Los assets existentes m1_inspeccion_de_vehiculo_14.png y _15.png son collages de controles interiores, no equivalentes; se conservan intactos.
- Se publican m3_procedimiento_recepcion_vehiculo.webp (153478 bytes; SHA-256 6dbc5a4c11282086ef1475306dda14672882eb5c55471033e69ab1c4f8d89960) y m3_identificacion_vehiculo.webp (120130 bytes; SHA-256 e7041f09f26bb3ed2eef1b2166ffb4e2c8923ea02a5566b607e5038b1cdd8a63).
- image14 se ubica después del texto de §4 «Aproximación Inicial con el Cliente»; image15 debajo de «I. Confirmación de Identidad del Vehículo» en §6.
- Comparación inversa exacta HTML/CSS; IDs únicos; referencias únicas y alt text descriptivos; recursos _14/_15 e infografías image16/image17 preservados.
- Pendiente: QA visual desplegado móvil/escritorio y teclado/navegador real.

### MAN-CP-UX-IMG-MATRIX-004D — imagen17 identificada e integrada en M3
- Fecha: 2026-12-02. GitHub Actions run: 46793170362.
- DOCX Parte II image17.png: 2398×3198; SHA-256 95ea05805a1dd07ea80b10f4109e0a5242c2d566bb9bd77c868977fb1722666a. Coincide con la infografía «Procedimiento obligatorio de inspección visual interna al recibir el vehículo».
- El recurso existente m1_inspeccion_de_vehiculo_17.png es una fotografía panorámica de tablero (640×287 en el inventario); no corresponde a image17 de la fuente. Se conserva sin modificación y sin renombrar.
- Se crea assets/images/m3_protocolo_inspeccion_visual_interior.webp (1200×1600; 228274 bytes; SHA-256 1ddf47d9e5ef3a3cf26dddd9d5611a74995cd8f51026a459167be51b877e0b0f; WebP quality 88).
- Se inserta después del bloque de texto del apartado 5 «Protocolo de Inspección Visual Interior» y antes del apartado 6 «Procedimiento estándar de Inspección».
- Se conserva el contenido textual existente; la infografía complementa componentes, pertenencias y registro fotográfico.
- Comparación inversa HTML/CSS exacta para la nueva inserción/regla; IDs únicos; referencias únicas y alt text descriptivos; la fotografía previa _17 permanece referenciada una vez.
- Pendiente: revisión visual desplegada móvil/escritorio y teclado/navegador real.

### MAN-CP-UX-RECEPTION-IMG-009C-START — auditoría de image14/image15
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Commit base: 59b4f1899d5620e1985cd840bcd7768e4bb8f746.
- Parte II image14.png (842×1264; SHA-256 28a7d985507adacaa669a43eb303ea7d59d95796bbf2d428f3723e8c208950a0) es la infografía del procedimiento de recepción; image15.png (1047×1203; SHA-256 3be90545ca18e2fae785c240b3384671308d2721b20f3c1ee37f910ccba312e3) resume la identificación del vehículo.
- Los assets existentes m1_inspeccion_de_vehiculo_14.png y _15.png son collages de controles interiores y no corresponden a estas fuentes; se conservan.
- Destinos auditados: M3 §4 (recepción) y M3 §6 (confirmación de identidad). Respaldo M3 blob 2b82bb408120abbfb103b0d564bd90bf1bd02cdd; CSS blob 768775763d6f0d1e9dae2d1640388a7f6e4b12bc.
- Siguiente: generar WebP independientes, insertar, comparar inversamente y registrar commit/checkpoint.

### MAN-CP-UX-IMG-MATRIX-004D-CLOSE — commit image17 confirmado
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- Commit funcional: 848b1ab512f16047f9d64874b0239851f23c78a0.
- GitHub Actions run 46792208614: SUCCESS (extracción, integración, artifact upload).
- Se publica assets/images/m3_protocolo_inspeccion_visual_interior.webp (1200×1600; 228,274 bytes; hash registrado en el checkpoint de implementación).
- M3 sección 5 incorpora la infografía después de componentes/pertenencias/evidencia y antes de la sección 6.
- Se confirma que el asset preexistente m1_inspeccion_de_vehiculo_17.png es una fotografía panorámica del tablero, distinta de la infografía original; se conserva sin alteración.
- El commit incluye M3, CSS, WebP, auditoría, tareas, changelog, plan y checkpoint.
- Siguiente: revisar el recurso autorizado de multímetro y continuar el cotejo de medios restantes de Parte II; QA Pages/responsive/teclado queda pendiente de ejecución visual.
 
### MAN-CP-UX-IMG-MATRIX-004D — imagen17 identificada e integrada en M3
- Fecha: 2026-12-02. GitHub Actions run: 46792208614.
- DOCX Parte II image17.png: 2398×3198; SHA-256 95ea05805a1dd07ea80b10f4109e0a5242c2d566bb9bd77c868977fb1722666a. Coincide con la infografía «Procedimiento obligatorio de inspección visual interna al recibir el vehículo».
- El recurso existente m1_inspeccion_de_vehiculo_17.png es una fotografía panorámica de tablero (640×287 en el inventario); no corresponde a image17 de la fuente. Se conserva sin modificación y sin renombrar.
- Se crea assets/images/m3_protocolo_inspeccion_visual_interior.webp (1200×1600; 228274 bytes; SHA-256 1ddf47d9e5ef3a3cf26dddd9d5611a74995cd8f51026a459167be51b877e0b0f; WebP quality 88).
- Se inserta después del bloque de texto del apartado 5 «Protocolo de Inspección Visual Interior» y antes del apartado 6 «Procedimiento estándar de Inspección».
- Se conserva el contenido textual existente; la infografía complementa componentes, pertenencias y registro fotográfico.
- Comparación inversa HTML/CSS exacta para la nueva inserción/regla; IDs únicos; referencias únicas y alt text descriptivos; la fotografía previa _17 permanece referenciada una vez.
- Pendiente: revisión visual desplegada móvil/escritorio y teclado/navegador real.

### MAN-CP-UX-IMG-MATRIX-004D-START — auditoría de image17 y nuevo recurso M3
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Commit base: 369ab7529c2472fecfba4ac18b5ef430d8e74ef7.
- Se inspecciona Parte II image17.png (2398×3198; SHA-256 95ea05805a1dd07ea80b10f4109e0a5242c2d566bb9bd77c868977fb1722666a). Es la infografía «Procedimiento obligatorio de inspección visual interna al recibir el vehículo».
- Se compara con assets/images/m1_inspeccion_de_vehiculo_17.png (640×287; fotografía panorámica del tablero). No son equivalentes; el asset existente se conserva.
- M3 §5 ya contiene componentes, pertenencias del cliente y evidencia fotográfica; se audita su ubicación para añadir la infografía después del bloque textual y antes de §6.
- Respaldo exacto M3 blob 76706eae96505d6960956ca0259583ff071d00f6; CSS blob ae70cabb782335060e7dd8def30f897cfd3e06e1.
- Siguiente: generar WebP 1200×1600, insertar con CSS dedicado, comparar inversamente y registrar commit/checkpoint.

### MAN-CP-UX-IMG-MATRIX-004C-CLOSE — commit funcional confirmado
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- Commit funcional: b92122d4f21f9e8a18b24aae8fb183c7765a3a4e.
- GitHub Actions run 46791508512: SUCCESS (extracción, integración, artifact upload).
- Se publica assets/images/m3_aseguramiento_area_trabajo.webp y se integra en M3 tras «Verificaciones previas del área de trabajo».
- M3/CSS, WebP, auditoría, tareas, changelog, plan y checkpoint quedaron incluidos en el commit funcional.
- Confirmación GitHub: asset existe (blob 1d18362f106989747527ef2bc2da527ad0391a1b), una referencia en M3 y alt descriptivo presente.
- Comparación contra main: rama de trabajo 968 commits adelante y 1 detrás; main no se modificó.
- Siguiente: confirmar GitHub Pages SUCCESS para este contenido, revisar el recurso desplegado en móvil/escritorio y continuar con identidad image17, multímetro autorizado y resto de matriz visual.
 
### MAN-CP-UX-IMG-MATRIX-004C — infografía de aseguramiento publicada en M3
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- GitHub Actions run de extracción: 46790304439; run de integración: 46791508512.
- Se recupera Parte II image16.png (1090×1042; SHA-256 61bbbe5d18d6e31b8d20f9fed98c3b05b566862716d0fbc34e9e651282433cad) y se coteja visualmente con PDF p.25: coincidencia de los cinco controles y fotografías.
- Se publica assets/images/m3_aseguramiento_area_trabajo.webp (163410 bytes; SHA-256 c2e9c2c1fbafffafeaf2a20bde0c33879429b3ce042443ec21c9acb83389da13; WebP quality 90).
- M3 inserta la infografía inmediatamente después de «Verificaciones previas del área de trabajo» y antes de «4. Aproximación Inicial con el Cliente». Se conserva el texto de los cinco controles.
- CSS específico responsive: ancho 100%, máximo 680px, altura automática y sin límite heredado de 340px.
- Comparación inversa: al retirar el bloque de imagen, M3 coincide byte por byte con el original; CSS coincide con el original al retirar la única regla añadida.
- Code Review estático: 0 IDs duplicados; una referencia a la imagen; alt text descriptivo; CSS balanceado; WebP válido y menor de 250 KB.
- Pendiente: revisión visual desplegada en móvil/escritorio y QA real de teclado/navegador. No se declara Beta final.

### MAN-CP-UX-IMG-MATRIX-004C-RETRY4 — registrar commit automático
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Commit base: 00ce69ed07b8d04ef3631134988e4f506ce12b2d.
- Run 46791315608: extracción, optimización y pruebas estáticas PASS. Sin embargo, el script aún no incluía el paso de commit/push; los cambios generados solo existieron en el runner efímero y no llegaron a la rama.
- Se añade git config, git add de los ocho archivos del alcance, commit con mensaje de tarea y push no forzado a la rama de trabajo. El checkpoint/auditoría/tareas/changelog/plan se incorporan al mismo commit funcional.
- La rama base main no se modifica. La subida utiliza el token de GitHub Actions con contents: write ya concedido en el workflow.
- Siguiente: verificar que el run genere el commit, confirmar archivos y hashes desde GitHub y revisar Pages.
 
### MAN-CP-UX-IMG-MATRIX-004C-RETRY3 — normalización de salto de línea
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Commit base: d5f02a42b1d49f4fcb667751cb29f9c122418ebb.
- Run 46791139797: extracción y Pillow PASS; comparación inversa falló porque la línea de reconstrucción contenía el literal \n en vez de un salto de línea real.
- No se escribieron archivos del sitio ni se generó commit funcional. Se sustituye la secuencia escapada por chr(10), y se hace explícita la idempotencia del control para no duplicar la imagen si ya está en HEAD.
- Siguiente: reejecutar workflow y verificar integración y push automático.
 
### MAN-CP-UX-IMG-MATRIX-004C-RETRY2 — ajuste de comparación inversa HTML
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Commit base: b7f33bdd66772dcbb5f06ad66c985653665066f1.
- Run 46790984562: extracción PASS y dependencia Pillow resuelta; integración bloqueada por comparación inversa demasiado estricta: el bloque de inserción incluía también el cierre </ul> existente.
- Diagnóstico: no se modificaron archivos del sitio ni se generó commit funcional. Se corrige el bloque de inserción para conservar el cierre original y comparar exactamente solo el nuevo div de imagen.
- Se conserva el requisito de coincidencia byte por byte al retirar el bloque agregado. Se dispara nuevo run mediante cambio documental en el workflow.
 
### MAN-CP-UX-IMG-MATRIX-004C-RETRY — corrección de dependencia de optimización
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Commit base: a083eabc5a99e2e4643a68fa686b19b499b3c466.
- La extracción DOCX/PDF del run 46790857886 finalizó correctamente, pero el paso de integración falló al importar PIL: la instalación existente no incluye Pillow.
- Diagnóstico confirmado en logs: ModuleNotFoundError: No module named 'PIL'. La imagen fuente se extrajo sin error; no se modificaron M3/CSS ni se creó commit funcional.
- Corrección mínima: añadir pillow a la instalación de dependencias del workflow. No se modifica el script de integración ni la fuente original.
- Siguiente: reejecutar el workflow, validar optimización, pruebas estáticas, commit automático y despliegue.
 
### MAN-CP-UX-IMG-MATRIX-004B-EXT-START — extracción binaria automatizada de fuentes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: be993d0251964263df445b82e087ebf805bd8725.
- Recuperación GitHub en Base64 confirmada para DOCX Parte II (blob ca4b40a7f713224b93b77fc8923445afa6a94cf0; 31,292,651 caracteres Base64), pero el entorno de orquestación no ofrece un canal directo de escritura de bytes al contenedor.
- Se inspecciona .github/workflows/extraccion-fuentes.yml (blob previo fb f18e43...); workflow existente extrae medios word/media/* y publica artifact fuentes-extraidas con retención de 5 días.
- Se modifica solo comentario de identificación del workflow para activar su trigger existente por push a la propia ruta; lógica de extracción y permisos permanecen intactos. El blob anterior constituye respaldo exacto.
- Próximo: verificar ejecución GitHub Actions, descargar artifact, inspeccionar image16, validar integridad/CRC y cotejar visualmente con PDF p.25. No publicar hasta confirmar identidad.
### MAN-CP-UX-IMG-MATRIX-004B-INV — inventario de referencias de medios M1–M10
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 17153e850d4c8b06fd7868400b925e9999574f4b.
- Se recorren los diez HTML de módulos y el árbol de recursos de la rama.
- Resultado de integridad de rutas: 102 referencias src/data-src entre M1–M10, 0 rutas de medios/recursos rotas tras resolver rutas relativas. (El conteo incluye scripts compartidos; las imágenes de cada módulo resuelven correctamente.)
- Inventario assets/images: 86 archivos; 84 referenciados desde HTML de módulos/portada; 2 sin referencia directa detectada: intro_manual_borrador_i_1.png y tracklink_logo.png. No se declaran huérfanos hasta revisar si son variantes/respaldo o recursos usados por otros mecanismos.
- image16 de Parte II no aparece como asset publicado; el DOCX sigue siendo fuente binaria no inspeccionable por el conector textual. No se crea sustituto ni se altera image17.
- Sin cambios HTML/CSS/JS. La auditoría de rutas no detecta roturas de recursos en los diez módulos.
- Siguiente: continuar el cotejo de recursos pendientes y localizar un flujo verificable para extraer medios DOCX; conservar como pendientes image16, identidad de image17 y multímetro autorizado.
 
### MAN-CP-UX-IMG-MATRIX-004B-START — recuperación de infografía de aseguramiento del área M3
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base verificado: c28effbb61325d32f3374ce5067b59998fa07b2b.
- Se confirma que la rama apunta a c28effbb61325d32f3374ce5067b59998fa07b2b; el último commit es documental MAN-CP-UX-IMG-MATRIX-004-CLOSE y su padre es el commit funcional 16dca4af6199a47223bce4b3ca177bc69619339b.
- Se revisa el árbol completo (345 entradas) y el directorio assets/images: no existe un archivo publicado que pueda identificarse como la infografía Parte II image16. M3 contiene los cinco controles textuales ya implementados, pero el recurso visual sigue sin publicarse.
- La fuente DOCX Parte II está versionada (blob ca4b40a7f713224b93b77fc8923445afa6a94cf0; 23,084,740 bytes). La transferencia binaria/extracción verificable no está disponible mediante la lectura de texto del conector; no se debe sustituir por una imagen inferida ni afirmar identidad sin inspección.
- Auditoría estática: se confirma que no hay asset image16 en assets/images; no se modifica HTML/CSS/JS ni se duplica la imagen existente image17. No se crea respaldo de código porque no habrá modificación de código en esta subfase.
- Plan UX054 registrado: recuperar el binario de image16 desde el DOCX fuente, verificar contenido/derechos/legibilidad y solo entonces optimizar, publicar y referenciar en M3. Si no se puede recuperar el binario, continuar con auditoría de otros recursos sin inventar sustitutos.
- Estado: subfase bloqueada por acceso binario al medio fuente; tarea global MAN-UX-IMG-MATRIX-004 permanece abierta. Siguiente: intentar recuperación mediante flujo de descarga/extracción compatible; en paralelo continuar inventario visual de recursos pendientes.
 


### MAN-CP-UX-AUD-036-START — inicio de recuperación de comunicación de fallas M3
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 62e2bad94168a032c897bc56eade60be2ed6ab01.
- Se retoma MAN-UX-AUD-036, ya registrada; no se crea un ID duplicado.
- PDF p.28 confirma que las anomalías de los componentes eléctricos deben reportarse al cliente, superior o encargado y registrarse en la orden.
- M3 ya contiene la ilustración funcional y la frase «Importante»; el cambio se limitará a ampliar esa frase.
- Respaldo exacto creado en documentos/gestion/respaldo/2026-12-01_MAN-UX-AUD-036/modulos__modulo3.html (blob original 6e8fa68873509f8a1333f31bb1af975a125bf2bb). Plan UX044 y auditoría registrados. Sin cambio de código en este commit.
- Siguiente: actualizar la frase, comparar contra respaldo y revisar estáticamente.


### MAN-CP-UX-AUD-036 — implementación y revisión estática M3
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit funcional: se registra con SHA en checkpoint documental siguiente.
- Se amplía la frase «Importante» de Verificación de Funciones Eléctricas para recuperar el reporte de anomalías al cliente, superior o encargado y su registro en la orden de trabajo.
- Fuente: PDF p.28. Comparación inversa PASS; 15 IDs únicos, 0 duplicados; HTML balanceado; Code Review 0/0/0.
- MAN-UX-AUD-036 implementada y revisada. Navegador real/Beta pendientes de QA global.
- Siguiente: continuar MAN-UX-AUD-032 (inspección visual interior y evidencia fotográfica), ya registrada.


### MAN-CP-UX-AUD-036-CLOSE — commit funcional registrado
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- Commit funcional MAN-UX-AUD-036: a7c27eb4aca5be5fa9ee2c3921654737acce461a.
- Se recupera la instrucción fuente de comunicar las anomalías al cliente, superior o encargado y registrarlas en la orden de trabajo.
- Comparación inversa PASS; 15 IDs únicos, 0 duplicados; HTML balanceado; Code Review estático 0/0/0.
- MAN-UX-AUD-036 completada en código y revisión estática. QA responsive/teclado real queda para la etapa global.
- Siguiente: MAN-UX-AUD-032, completar inspección visual interior y evidencia fotográfica cotejando PDF p.26 y M3.


### MAN-CP-UX-AUD-032-START — recuperación de sección visual interior omitida
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: dd6ab4e13642dae368bac3c04609daee5bd2f8ad.
- Fuente PDF pp.24–32 revisada visualmente. PDF p.26 confirma la sección 4 «Protocolo de inspección visual interior», con ocho componentes, pertenencias visibles y registro fotográfico obligatorio.
- La sección falta en M3; se insertará como nueva sección principal 5 entre aproximación inicial y procedimiento estándar. Los encabezados existentes vuelven a 6–9; la numeración 1–8 aplicada por MAN-UX-EDT-147 se corrige por evidencia fuente nueva.
- MAN-UX-AUD-032 existente se amplía; no se crea ID duplicado. La infografía image17 queda pendiente por derechos y carga binaria.
- Respaldo exacto creado en documentos/gestion/respaldo/2026-12-01_MAN-UX-AUD-032/modulos__modulo3.html. Plan UX045 y auditoría registrados. Sin cambios de código en este commit.
- Siguiente: insertar la sección 5, restituir encabezados 6–9 y validar el contenido y la comparación inversa.


### MAN-CP-UX-AUD-032 — implementación textual y revisión estática M3
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit funcional: se registra con SHA en el checkpoint documental siguiente.
- Se inserta la sección principal 5 «Protocolo de Inspección Visual Interior del Vehículo» con los ocho componentes de PDF p.26, registro de pertenencias visibles y evidencia fotográfica de anomalías/daños/faltantes.
- Se restituyen los encabezados existentes a 6–9 y se alinean sus data-toc-label. Secuencia h2 1–9.
- Comparación inversa PASS; 16 IDs únicos, 0 duplicados; HTML balanceado; Code Review estático 0/0/0.
- La infografía image17 sigue pendiente por derechos y carga binaria. QA responsive/teclado real pendiente; no se ejecuta Beta.
- MAN-UX-AUD-032 implementada en texto; siguiente: continuar con MAN-UX-AUD-033 (inspección física exterior) usando PDF p.31.


### MAN-CP-UX-AUD-032-CLOSE — commit funcional registrado
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- Commit funcional MAN-UX-AUD-032: 2c09b2017ddecc950294b3242c3007425c124196.
- M3 incorpora la sección 5 de inspección visual interior con los ocho componentes fuente, pertenencias visibles y evidencia fotográfica obligatoria; los apartados siguientes quedan numerados 6–9.
- Comparación inversa PASS; 16 IDs únicos, 0 duplicados; HTML balanceado; Code Review estático 0/0/0.
- MAN-UX-AUD-032 completada en texto. La infografía image17 y QA responsive/teclado real permanecen pendientes; Beta no se ejecuta.
- Siguiente: MAN-UX-AUD-033, completar inspección física exterior con PDF p.31.


### MAN-CP-UX-AUD-033-START — inicio de ampliación de inspección exterior M3
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 685729376417e99d3c0480254b7151b67035be3b.
- Se coteja Manual Borrador.pdf p.31 §10.2 con M3 §8. Las vistas frontal/trasera ya están publicadas; la descripción actual omite varios componentes concretos de la fuente.
- Alcance: ampliar la lista existente con parabrisas delantero/trasero, VIN, faros antiniebla, defensas, guardafangos, copas, esquinas, paneles y luces de freno/reversa; conservar imágenes y registro en orden.
- MAN-UX-AUD-033 existente se actualiza; no se crea ID duplicado. Respaldo exacto creado en documentos/gestion/respaldo/2026-12-01_MAN-UX-AUD-033/modulos__modulo3.html.
- Plan UX046 y auditoría registrados. Sin cambios de código en este commit.
- Siguiente: completar la lista exterior y verificar contra la fuente y el respaldo.


### MAN-CP-UX-AUD-033 — implementación y revisión estática M3
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit funcional: se registra con SHA en el checkpoint documental siguiente.
- Se amplía M3 §8 con los criterios exteriores faltantes de PDF p.31: parabrisas delantero/trasero, VIN, faros antiniebla, defensas, guardafangos, copas, esquinas/paneles, luces de freno y reversa, manteniendo llanta de repuesto y registro en OT.
- Comparación inversa PASS; todos los criterios presentes; 16 IDs únicos, 0 duplicados; HTML balanceado; imágenes preservadas; Code Review 0/0/0.
- MAN-UX-AUD-033 implementada y revisada. QA responsive/teclado real pendiente; no se ejecuta Beta.
- Siguiente: revisar el registro de pertenencias/evidencia fotográfica y la secuencia de recepción restante; continuar con la próxima tarea pendiente del registro.


### MAN-CP-UX-AUD-033-CLOSE — commit funcional registrado
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- Commit funcional MAN-UX-AUD-033: c391d8f7bdf57d2b62332be190c1ce5f7d603beb.
- M3 §8 ahora incluye los criterios de inspección exterior de PDF p.31, con revisión de parabrisas, VIN, faros antiniebla, defensas, guardafangos, copas, esquinas/paneles y luces de freno/reversa.
- Comparación inversa PASS; 16 IDs únicos, 0 duplicados; HTML balanceado; imágenes preservadas; Code Review 0/0/0.
- MAN-UX-AUD-033 completada en código y revisión estática. QA real de navegador y Beta pendientes.
- Siguiente: MAN-UX-AUD-034, recuperar protocolo de higiene y limpieza desde PDF p.37.


### MAN-CP-UX-AUD-034-START — inicio de higiene y limpieza M4
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: aa51796bd70b378dd832079f2302d54a145458e3.
- PDF p.37 §4.4 revisado. M4 ya tiene un checklist parcial «Herramientas y limpieza» dentro de Verificación Post Instalación; faltan las medidas completas de higiene durante el trabajo y limpieza antes de la entrega.
- Se amplía M4 en ese punto, conservando los controles existentes y sin añadir productos o técnicas no descritos en la fuente.
- MAN-UX-AUD-034 existente se actualiza; no se crea ID duplicado. Respaldo exacto creado en documentos/gestion/respaldo/2026-12-01_MAN-UX-AUD-034/modulos__modulo4.html.
- Plan UX047 y auditoría registrados. Sin cambios de código en este commit.
- Siguiente: ampliar el bloque M4, comparar contra respaldo y validar las medidas fuente.


### MAN-CP-UX-AUD-034 — implementación y revisión estática M4
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit funcional: se registra con SHA en checkpoint documental siguiente.
- Se amplía M4 «Verificación Post Instalación» → «5. Herramientas y limpieza» con higiene durante la instalación y protocolo completo de limpieza previo a la entrega, conforme a PDF p.37 §4.4.
- Se conserva el checklist original de herramientas y limpieza; se añaden guantes/protectores, orden de herramientas, prevención de derrames/daños, retiro de residuos, limpieza de superficies y entrega limpia/ordenada.
- Comparación inversa PASS; 8 IDs únicos, 0 duplicados; HTML balanceado; Code Review estático 0/0/0.
- MAN-UX-AUD-034 implementada y revisada. QA responsive/teclado real pendiente; no se ejecuta Beta.
- Siguiente: continuar con la siguiente tarea pendiente de implementación en los registros, priorizando cobertura fuente y dependencias.


### MAN-CP-UX-AUD-034-CLOSE — commit funcional registrado
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- Commit funcional MAN-UX-AUD-034: 6d5d9b019044a914f369fc79a3c2d4ca8986a0a4.
- M4 incorpora el protocolo de higiene durante la instalación y limpieza antes de la entrega, conforme a PDF p.37 §4.4; el checklist previo se conserva.
- Comparación inversa PASS; 8 IDs únicos, 0 duplicados; HTML balanceado; Code Review estático 0/0/0.
- MAN-UX-AUD-034 completada en código y revisión estática. QA real de navegador y Beta pendientes.
- Próximo: revisar registros activos para continuar con el siguiente bloque de implementación de mayor prioridad y dependencia.


### MAN-CP-UX-AUD-038-START — inicio de normalización de prevención M5
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 3c30d0bd9a281fdd8e6b13039530a7dd595e5d23.
- Se revisan los acordeones 8, 9 y 8.1 de M5. El contenido 8.1 corresponde a una ampliación de prevención de accidentes (cortocircuitos, herramientas, cables sensibles y desmontaje), y el apartado 9 remite a la sección siguiente.
- Decisión: mantener la ubicación y renombrar 8.1 a 9.1. No mover ni reescribir contenido; conservar ID.
- MAN-UX-AUD-038 existente se actualiza. Respaldo exacto creado en documentos/gestion/respaldo/2026-12-01_MAN-UX-AUD-038/modulos__modulo5.html.
- Plan UX048 y auditoría registrados. Sin cambios de código en este commit.
- Siguiente: cambiar el rótulo, verificar secuencia y comparar contra respaldo.


### MAN-CP-UX-AUD-038 — implementación y revisión estática M5
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit funcional: se registra con SHA en checkpoint documental siguiente.
- Se normaliza el rótulo 8.1 a 9.1 en el acordeón «Prevención de Cortocircuito y Manejo de Herramientas», manteniéndolo después de «9. Prevención de Accidentes» por su relación temática y la referencia contextual.
- Se preservan contenido, imágenes, orden e ID. Comparación inversa PASS; 4 IDs de panel únicos; HTML balanceado; Code Review estático 0/0/0.
- MAN-UX-AUD-038 implementada y revisada. QA responsive/teclado real pendiente; no se ejecuta Beta.
- Siguiente: continuar con la siguiente tarea activa según prioridad y dependencias; QA global sigue pendiente.


### MAN-CP-UX-AUD-038-CLOSE — commit funcional registrado
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- Commit funcional MAN-UX-AUD-038: b6a393d58eb223ddeed376d2fc20d8b0062cba8a.
- El acordeón «Prevención de Cortocircuito y Manejo de Herramientas» queda como 9.1, inmediatamente después de «9. Prevención de Accidentes», conforme a su contenido y referencia contextual.
- Comparación inversa PASS; contenido/ID/imágenes preservados; 4 IDs de panel únicos; HTML balanceado; Code Review 0/0/0.
- MAN-UX-AUD-038 completada en código y revisión estática. QA real de navegador y Beta pendientes.
- Próximo: continuar con MAN-UX-AUD-035 (consolidación de estilos del título de portada) o la siguiente tarea de mayor prioridad tras revisar dependencias activas.


### MAN-CP-UX-AUD-035-START — inicio de consolidación CSS portada
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: f781a7037d308a89786873d1c82d55772d9e55f5.
- Se auditan assets/css/style.css e index.html. H1/subtítulo tienen redefiniciones duplicadas, pero se identifica el resultado efectivo de cascada y se confirma el salto de línea explícito del H1.
- Se consolidarán únicamente los selectores H1/subtítulo, manteniendo tamaños y alineación efectivos. Chromium disponible para capturas 1440×900, 768×1024 y 390×844.
- MAN-UX-AUD-035 existente se actualiza. Respaldo exacto creado en documentos/gestion/respaldo/2026-12-01_MAN-UX-AUD-035/assets__css__style.css (blob cce907add5832016b6f8cc1b518729c05addc6e1).
- Plan UX049 y auditoría registrados. Sin cambios CSS en este commit.
- Siguiente: consolidar reglas y ejecutar comparación visual/computada en Chromium.


### MAN-CP-UX-AUD-035 — implementación y QA comparativa de portada
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit funcional: se registra con SHA en checkpoint documental siguiente.
- Se consolidan reglas de H1/subtítulo en assets/css/style.css, conservando la cascada efectiva y el salto de línea del H1.
- Comparación inversa PASS. Chromium/Playwright antes/después: 1440×900, 768×1024 y 390×844; estilos computados coincidentes y 0 píxeles distintos en cada viewport del harness aislado.
- El harness usa un placeholder para la imagen; la comparación no sustituye QA en el sitio desplegado con la imagen real.
- MAN-UX-AUD-035 implementada y revisada. QA del sitio publicado/Beta pendientes.
- Siguiente: continuar con la siguiente tarea pendiente de implementación según prioridad; conservar QA global para la etapa final.


### MAN-CP-UX-AUD-035-CLOSE — commit funcional registrado
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- Commit funcional MAN-UX-AUD-035: 0a35d56c8817dde011f37631053b9596b6a0f617.
- CSS consolidado; comparación inversa PASS; dos reglas H1 (base/móvil), una regla de subtítulo; el H1 conserva dos líneas.
- Chromium/Playwright antes/después en 1440×900, 768×1024 y 390×844: estilos computados coincidentes y 0 píxeles distintos por viewport en harness aislado.
- MAN-UX-AUD-035 completada en código y QA comparativa. QA en sitio desplegado con la imagen real y Beta pendientes.
- Próximo: continuar con las tareas activas de implementación que no dependen de QA global; revisar pendientes del registro.


### MAN-CP-UX-AUD-031-START — recuperación de aseguramiento del área M3
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: cc6f934b022fd43f861225b8e772c6ece021e83e.
- Se recupera el PDF fuente p.25 del artefacto fuentes-extraidas (artifact 15526130421). La sección 3 exige cinco controles: estacionamiento, apertura completa de puertas, lugar sin tránsito, ausencia de trabajos simultáneos y capacidad de encendido.
- M3 contiene una preparación general, pero omite los cinco controles explícitos. Se incorporarán bajo «Preparación y aseguramiento del área de trabajo» en M3 §3.
- La infografía fuente queda pendiente; no hay asset equivalente confirmado ni carga binaria verificable.
- MAN-UX-AUD-031 existente se actualiza; no se crea ID duplicado. Respaldo exacto creado en documentos/gestion/respaldo/2026-12-01_MAN-UX-AUD-031/modulos__modulo3.html.
- Plan UX050 y auditoría registrados. Sin cambios de código en este commit.
- Siguiente: incorporar las cinco verificaciones y validar contra la fuente y el respaldo.


### MAN-CP-UX-AUD-031 — implementación textual y revisión estática M3
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit funcional: se registra con SHA en checkpoint documental siguiente.
- M3 §3 incorpora los cinco controles de PDF p.25: estacionamiento correcto, puertas con apertura completa, zona sin tránsito de personas, ausencia de trabajos simultáneos y capacidad de encendido.
- La frase de disponibilidad se alinea con reparación mecánica, lavado e instalación de accesorios.
- Comparación inversa PASS; 16 IDs únicos, 0 duplicados; HTML balanceado; Code Review estático 0/0/0.
- La infografía fuente de PDF p.25 sigue pendiente por derechos y carga binaria. MAN-UX-AUD-031 completada en texto; QA real/Beta pendientes.
- Siguiente: continuar con la siguiente tarea pendiente de implementación, manteniendo pendientes visuales registrados.


### MAN-CP-UX-AUD-031-CLOSE — commit funcional registrado
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- Commit funcional MAN-UX-AUD-031: c76505d8d63a6241eab4f98ff4129d5cf12345d1.
- M3 §3 contiene los cinco controles de aseguramiento del área de PDF p.25 y el párrafo de disponibilidad actualizado.
- Comparación inversa PASS; 16 IDs únicos, 0 duplicados; HTML balanceado; Code Review estático 0/0/0.
- MAN-UX-AUD-031 completada en texto. La infografía fuente y QA real/Beta permanecen pendientes.
- Siguiente: revisar tareas de implementación activas con mayor prioridad y dependencias; no iniciar Beta mientras haya implementación pendiente.


### MAN-CP-UX-CUT-METHODS-005-START — revisión segura de métodos de apagado
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 440a9afe285037381374c1f3d53e8e42880bb67a.
- Fuente Parte V §§6.5.1–6.5.5 revisada. Los métodos Push Start, bomba, ignición, bloqueo de arranque y motocicletas incluyen pasos de corte y pruebas eléctricas que requieren diagramas OEM por vehículo y aprobación técnica.
- M7 §7.3 contradice su propia advertencia al recomendar genéricamente bomba/Main Relay; se eliminará esa recomendación. M7 §11 recibirá advertencia de aplicación específica. M9 conserva la evaluación de factibilidad ya implementada.
- Alcance seguro: resumen de métodos, restricciones, condición de detención y referencia a M9. No se publicarán conexiones, pines, colores ni pasos de corte sin validación.
- Respaldo exacto M7 creado en documentos/gestion/respaldo/2026-12-01_MAN-UX-CUT-METHODS-005/modulos__modulo7.html (blob 8528e30a87b3c39cb6c3cc044be77feefb50db56). Plan UX051 y auditoría registrados.
- La matriz visual de Parte V queda separada en MAN-UX-PARTV-IMG-006. No se inicia Beta.


### MAN-CP-UX-CUT-METHODS-005 — resumen seguro implementado; detalle bloqueado
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit funcional: se registra con SHA en checkpoint documental siguiente.
- M7 §11 incorpora advertencia de que el esquema de relé es ilustrativo y requiere validación por vehículo; M7 §7.3 resume cinco familias de método y sus límites.
- Se elimina la recomendación genérica de corte de bomba/Main Relay. No se publican pines, colores, ubicaciones, conexiones ni pasos de corte; se añaden criterios de detención y referencia a M9.
- Comparación inversa PASS; 9 IDs únicos, 0 duplicados; HTML balanceado; Code Review 0/0/0.
- La tarea queda parcialmente abierta hasta disponer de diagramas OEM por marca/modelo/año y aprobación técnica para procedimientos específicos. MAN-UX-PARTV-IMG-006 sigue pendiente para figuras.
- No se encontró un archivo dedicado de lista Beta en el árbol del repositorio. No iniciar Beta mientras queden tareas de implementación pendientes.
- Siguiente prioridad: MAN-UX-INTRO-IMG-001 y matriz de imágenes, por el problema reportado de introducción ilegible e imágenes ausentes/mal ubicadas.


### MAN-CP-UX-CUT-METHODS-005-CLOSE — commit funcional registrado
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- Commit funcional MAN-UX-CUT-METHODS-005 (implementación segura parcial): 5f6f314dd3e39e7ede7aa33df76efa6257e09f35.
- M7 §11 y §7.3 incorporan límites de seguridad, resumen de cinco métodos, stop conditions y referencia a M9. Se elimina la recomendación genérica de corte de bomba/Main Relay.
- Comparación inversa PASS; 9 IDs únicos, 0 duplicados; HTML balanceado; Code Review 0/0/0.
- Procedimientos específicos permanecen bloqueados por falta de diagramas OEM y aprobación técnica. MAN-UX-PARTV-IMG-006 pendiente para figuras. No iniciar Beta.
- Siguiente: MAN-UX-INTRO-IMG-001 y matriz de imágenes para corregir la introducción ilegible y completar/ubicar recursos visuales.


### MAN-CP-UX-INTRO-READABILITY-START — ajuste responsive de introducción M1
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 8493cff9431145848afab484aa4adb55f4143f4a.
- Se confirma que los cuatro párrafos de PDF p.5 están completos y visibles en M1 antes del primer acordeón. El texto no se reescribe.
- Prueba inicial Chromium/Playwright a 1440×1000, 768×1024 y 390×844: sin overflow ni recorte. Se detecta que la justificación y anchura heredadas pueden dificultar la lectura.
- Se ajustará solo #m1-introduccion: max-width 90ch, alineación izquierda y espaciado entre párrafos.
- Respaldos exactos de M1 y CSS creados en documentos/gestion/respaldo/2026-12-01_MAN-UX-INTRO-READABILITY/. Plan UX052 y auditoría registrados. Sin cambios funcionales en este commit.
- Siguiente: aplicar el ajuste y volver a comprobar las tres vistas.


### MAN-CP-UX-INTRO-READABILITY — mejora responsive implementada
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit funcional: se registra con SHA en checkpoint documental siguiente.
- Se añade CSS específico a #m1-introduccion: max-width 90ch, alineación izquierda, line-height 1.7 y separación entre párrafos. El HTML y los cuatro párrafos fuente permanecen intactos.
- Chromium/Playwright en 1440×1000, 768×1024 y 390×844: cuatro párrafos completos, texto inicial/final presente y cero overflow horizontal; capturas revisadas en harness aislado.
- Comparación inversa CSS PASS; llaves balanceadas 148/148.
- El objetivo 1 de MAN-UX-INTRO-IMG-001 queda implementado; la tarea global sigue abierta por presaberes, imágenes y cotejo de los diez módulos. No se inicia Beta.
- Siguiente: continuar matriz de imágenes DOCX/PDF y verificar correspondencia por contenido antes de incorporar o mover recursos.


### MAN-CP-UX-INTRO-READABILITY-CLOSE — commit funcional registrado
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- Commit funcional de legibilidad M1: 18dcfcadd8337d3553321cd2e54302df38f96162.
- CSS #m1-introduccion: 90ch, alineación izquierda, line-height 1.7 y espaciado entre párrafos; HTML y texto fuente intactos.
- Chromium/Playwright 1440×1000, 768×1024 y 390×844: cuatro párrafos completos, cero overflow horizontal, capturas revisadas en harness aislado.
- Objetivo 1 de MAN-UX-INTRO-IMG-001 completado. Objetivos de presaberes/imágenes/cotejo global permanecen abiertos. No iniciar Beta.
- Siguiente: MAN-UX-IMG-MATRIX-004 para cotejo sistemático de medios de DOCX/PDF y ubicación en módulos.


### MAN-CP-UX-IMG-MATRIX-004-START — auditoría de imágenes y respaldo M2
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 73dfeda57f90655b05855ed3af181715b583e41e.
- Se revisan los 14 medios raster y el WDP de Parte I y recursos clave de Parte II. La portada y varios recursos de M2/M5 ya cubren imágenes equivalentes; no duplicar.
- Las etiquetas GV300LAU/GV300W muestran 8–32 V, mientras el texto M2 indica 8–36 V. La imagen GV300W expone un IMEI; se difumina antes de publicar. La imagen de multímetro tiene marca de agua Depositphotos y queda bloqueada.
- La infografía de área de trabajo Parte II image16 está recuperada, pero no está publicada en M3; se mantiene pendiente. El recurso M3 image17 tiene alt equivalente, identidad binaria no verificada.
- Respaldo exacto M2 creado en documentos/gestion/respaldo/2026-12-01_MAN-UX-IMG-MATRIX-004/modulos__modulo2.html. Plan UX053 y auditoría registrados.
- Siguiente: añadir etiquetas GV300LAU/GV300W a M2 y corregir la advertencia de tensión antes de añadir referencias.


### MAN-CP-UX-IMG-MATRIX-004 — etiquetas de serie GV300 incorporadas
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit funcional: se registra con SHA en checkpoint documental siguiente.
- M2 incorpora etiquetas GV300LAU y GV300W como WebP; la zona IMEI/código de barras del GV300W está difuminada.
- Se elimina el rango 8–36 V como afirmación universal y se advierte discrepancia con las etiquetas 8–32 V; verificar ficha OEM exacta antes de conectar.
- Comparación inversa PASS; 8 IDs únicos, 0 duplicados; HTML balanceado. Matrices y auditoría actualizadas.
- image13 multímetro bloqueada por marca de agua Depositphotos; image14 probador e image1 portada ya tienen equivalentes; WDP/iconos duplicados no se añaden.
- Parte II image16 (infografía de área) sigue pendiente de publicación; image17 tiene correspondencia semántica en M3, identidad binaria pendiente. No iniciar Beta.
- Siguiente: continuar con recursos gráficos faltantes y ubicación de imágenes en módulos, priorizando M3 image16 y el recurso autorizado de multímetro.


### MAN-CP-UX-IMG-MATRIX-004-CLOSE — commit de etiquetas GV300 registrado
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- Commit funcional MAN-UX-IMG-MATRIX-004 (fase de etiquetas GV300): 16dca4af6199a47223bce4b3ca177bc69619339b.
- M2 incorpora m2_etiqueta_gv300lau.webp y m2_etiqueta_gv300w_redacted.webp; IMEI/código de barras oculto. Se advierte discrepancia de alimentación 8–32/8–36 V y se exige ficha OEM por versión.
- Se actualizaron matriz de medios, trazabilidad, auditoría y tareas. Comparación inversa PASS; 8 IDs únicos, HTML balanceado.
- La matriz global permanece abierta: image13 multímetro con marca de agua; Parte II image16 área de trabajo pendiente de publicación; confirmar identidad binaria de image17. QA visual real/Beta pendientes.
- Siguiente: continuar con M3 image16 y buscar un recurso autorizado de multímetro; luego revisar imágenes restantes por módulo y ubicación.


### MAN-CP-MAN-UX-IMG-RECOVERY-002 — lista de pendientes y extractor local
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- Se añade `documentos/gestion/IMAGENES_PENDIENTES_EXTRAER.md` con fuente enlazada, contexto y alias exactos para entrega individual; `scripts/extraer_imagenes_fuentes_local.py` permite extraer medios PDF/DOCX desde una carpeta local.
- Actions run 46874465522 SUCCESS: PDF 115 páginas, 302 imágenes incrustadas, 24 páginas fallback; siete DOCX, 223 medios auditados; inventario 549 filas y cero errores.
- La lista prioriza Parte I image7, Parte II image16 y recursos de Parte V image4/5/6/7/15/16/17/18/23/31. Se excluyen solicitudes repetidas de medios ya cubiertos o integrados.
- El script conserva originales, formatos especiales y produce inventario TSV con SHA-256; se añadió compatibilidad con CRC histórico de las fuentes DOCX.
- Pendiente: prueba local del usuario; no se declara validación en su equipo. Plan UX073.


### MAN-CP-MAN-UX-IMG-RECOVERY-002-CLOSE — lista y extractor local registrados
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- Archivos: `documentos/gestion/IMAGENES_PENDIENTES_EXTRAER.md`, `scripts/extraer_imagenes_fuentes_local.py`, `documentos/gestion/Plan_implementacion_UX073.md`.
- Commits de implementación/documentación: script 9f6bb4f831f25047107f06578fae8e34bfbf8a96; lista 022ee24e142f6b2c824f12c600bcba79d6af642c; plan 878e22c2549518f2161e539709bd90aef85a53b2; compatibilidad CRC efa7c65a37ba4c6e78cca70ba4a82b3b02a66aca; párrafos de tablas DOCX 36feeeda2e815f3e779a9feffea476df66e719a2; corrección final de enlaces/contextos c55ea695596e2c9e59cfa38b3309ad4f62e6818c.
- Extracción de referencia Actions 46874465522 SUCCESS: 549 filas, 0 errores bloqueantes.
- Code review estático: extracción PDF por página, DOCX word/media completo, contextos de párrafos incluso dentro de tablas, CRC histórico, nombres sin colisión, SHA-256 y fuentes intactas.
- Pendiente: prueba de ejecución en el equipo local del usuario. No se afirma que el script haya sido ejecutado en su dispositivo.


### MAN-CP-MAN-UX-IMG-RECOVERY-003 — guía local y deduplicación PDF/Word
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- El usuario confirmó que el PDF es la compilación del mismo manual repartido en siete DOCX; por tanto, se auditó el solapamiento antes de conservar imágenes.
- Artefacto base 15600042396 / run 46874465522: 302 imágenes PDF y 214 imágenes raster DOCX.
- Comparación por píxeles RGBA: 6 coincidencias PDF↔DOCX; 45 repeticiones internas PDF; 26 repeticiones internas DOCX; 439 recursos visualmente únicos en la unión.
- Coincidencias: PDF p30 xref344 ↔ Parte III image4; PDF p65 xref549/xref550 ↔ Parte V image10/image11; PDF p66 xref561 ↔ Parte V image12; PDF p72 xref610 ↔ Parte V image29; PDF p85 xref698 ↔ Parte VI image25.
- Se actualizan ambos extractores para deduplicar por huella visual normalizada y conservar una sola copia; cada aparición sigue registrada con estado DUPLICADO_REUTILIZADO.
- El MD de pendientes incluye instrucciones completas de instalación/ejecución, resultado, inventario y gestión de errores.
- Nueva validación Actions run 46877648153 en curso al registrar este checkpoint; prueba local pendiente.
- Plan UX074.


### MAN-CP-MAN-UX-IMG-RECOVERY-003-CLOSE — deduplicación verificada y guía integrada
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- Lista e instrucciones: `documentos/gestion/IMAGENES_PENDIENTES_EXTRAER.md`.
- Extractor local: `scripts/extraer_imagenes_fuentes_local.py`; deduplica Word primero, luego PDF, por huella visual RGBA y mantiene un TSV con cada aparición.
- Extractor Actions: `scripts/extraer_medios_fuentes.py`; el inventario marca duplicados DOCX y PDF como DUPLICADO_REUTILIZADO, apunta a la ruta canónica y mantiene SHA-256/bytes del archivo referenciado.
- Actions run 46878861942 SUCCESS; artifact 15602995648.
- Resultado de pipeline: 549 filas; 302 referencias PDF → 251 archivos PDF únicos + 51 reutilizaciones; 24 páginas fallback; 223 medios DOCX auditados; 27 DOCX duplicados marcados (26 raster + 1 WDP); 0 errores.
- Prueba del script local con las fuentes reales en Actions: 549 referencias, 447 archivos únicos y 78 referencias duplicadas reutilizadas.
- Revisión independiente del artefacto: 0 duplicados visuales entre carpeta PDF y medios Word; 0 duplicados internos en los 251 archivos PDF únicos; 0 discrepancias entre hash y ruta canónica.
- Se preservan medios DOCX originales para no romper referencias imageN de integradores; la salida local sí consolida físicamente todos los duplicados.
- Plan UX074 actualizado. Rama main intacta.


### MAN-CP-MAN-UX-IMG-RECOVERY-003-DOC-REFINE
- Se corrige el resumen principal de `IMAGENES_PENDIENTES_EXTRAER.md` para reflejar el run #29, el artefacto 15602995648 y la prueba local final (447 archivos únicos / 78 reutilizaciones).
- Se explicita que los 27 duplicados DOCX incluyen 26 raster y un WDP, y que el pipeline conserva los medios originales para compatibilidad de nombres imageN mientras marca las referencias canónicas.
- Commit: 503a90c2f4dae0032e5a9b17325744565190f783.


### MAN-CP-MAN-UX-IMG-WARNING-ICON-001 — requisito de icono único
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- El usuario solicita que el triángulo con signo de admiración de las notas importantes/advertencias exista una sola vez en el repositorio y se reutilice en todos los mensajes.
- Se registra como requisito global: una única imagen maestra, referencia compartida en todos los módulos y mensajes, sin copias por sección.
- Referencia conocida: `assets/images/warning_icon.png`; Parte V image24 ya fue cotejada como duplicado exacto y no debe publicarse de nuevo.
- Pendiente: auditar todas las referencias y copias físicas, confirmar el recurso canónico y normalizar las referencias sin afectar iconos distintos ni integradores.

### MAN-CP-MAN-UX-IMG-WARNING-ICON-001-START — normalización de advertencia M7
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- Auditoría: 11 cuadros de advertencia existentes reutilizan el único asset `assets/images/warning_icon.png`; 101 assets inspeccionados por inventario, sin otro archivo con nombre de advertencia. image24 de Parte V es duplicado de fuente ya excluido de assets.
- Hallazgo: la «Advertencia técnica» de M7 no usa el componente común y no muestra el icono. Se normalizará al mismo `.warning-box` preservando el texto.
- Plan: `documentos/gestion/Plan_implementacion_UX075.md`.
- Respaldo previo de `modulos/modulo7.html` conservado en memoria de trabajo para comparación exacta; no se modificará CSS ni ningún asset.

### MAN-CP-MAN-UX-IMG-WARNING-ICON-001-CLOSE — requisito cumplido
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- M7 normalizado: «Advertencia técnica» utiliza `.warning-box` y la imagen canónica `assets/images/warning_icon.png`; el texto permanece intacto.
- Estado final: 12 cuadros y 12 referencias compartidas en siete módulos; una sola copia del archivo en assets; sin cambios CSS ni duplicados publicados.
- Code Review favorable. GitHub Pages run 46884015283 SUCCESS (build y deploy).
- Commit funcional: `baff87ba61f7626b3022f9f660574037d7ba526e`.
- Tarea MAN-UX-IMG-WARNING-ICON-001 completada. `main` no fue modificada.


### MAN-CP-MAN-UX-IMG-MATRIX-004E — cotejo de Parte I image7 cerrado
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- Fuente Parte I image7: 449 × 318 px; SHA-256 `5f71d25795d8be11d2df666946ae45cdd46c4aa8f630cd041fbc6caea9125fb2`; contexto del párrafo 240.
- La figura es la etiqueta GV300W con conector y tabla lateral de pines. Ya estaba representada por `assets/images/m2_etiqueta_gv300w_redacted.webp` en M2; la versión publicada oculta código de barras e IMEI.
- Decisión: reutilizar el asset existente; no publicar el original ni crear duplicado. HTML/CSS/assets sin cambios.
- Evidencia: inspección visual del medio extraído y del asset publicado; referencia, alt y pie de imagen existentes revisados.
- Plan UX076. Subtarea 004E completada; matriz general 004 continúa abierta para image1.jpeg, hdphoto1.wdp e image14.
- `main` verificada sin cambios: `ea538e965c6e4d250b698b8281b37019390afdb2`.


### MAN-CP-MAN-UX-IMG-MATRIX-004F — matriz visual de Parte I completada
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- Se completa la inspección de los medios pendientes: image1.jpeg coincide con la portada `intro_manual_borrador_i_2.png`; image14.jpeg coincide con el probador `m1_herramientas_necesarias_1.png`; hdphoto1.wdp representa el icono maestro `warning_icon.png`.
- image7 queda cubierta por la etiqueta GV300W redactada de M2; image13 se excluye por marca de agua y se mantiene la ilustración SVG original de M5.
- Las demás correspondencias estaban registradas en MAN-UX-IMG-MATRIX-004A. No se crean assets ni se modifican HTML/CSS/JS o fuentes.
- Tarea MAN-UX-IMG-MATRIX-004 completada; cero recursos de Parte I pendientes. Plan UX077. `main` permanece intacta: `ea538e965c6e4d250b698b8281b37019390afdb2`.


### MAN-CP-MAN-UX-PARTV-IMG-006D — asignación contextual completada
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- Se descargó e inspeccionó el artifact 15596249451 (run 46871152142). El mapa `docx_image_context.tsv` contiene 31 referencias de Parte V, todas OK. Los 31 medios raster fueron revisados visualmente.
- Destinos: M7 señal/encendido image1–4; bomba/fusilera image5–9, image15–17, image19; QR image10–12/image29; Sleep Mode image13 (ya publicada); testigo image14 (ya publicada); ignición/BCM/arranque image18/image20–23; motocicletas/CDI image25–28/image30–31.
- image4 es un medio reutilizado en dos párrafos; image24 (p229/p260) es duplicado exacto de `warning_icon.png`. No crear copias. No se identificaron equivalentes exactos adicionales en assets.
- Asignación contextual completada, pero no equivale a aprobación de seguridad: diagramas de fusilera/relay/BCM/CDI requieren validación OEM por modelo y aprobación técnica; QR requieren comprobar destino/contenido/disponibilidad/autorización.
- Sin cambios HTML/CSS/JS/assets; no requiere Pages. Plan UX078. `main` protegida.


### MAN-CP-MAN-UX-PARTV-QR-010 — destinos QR decodificados
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- Se recuperaron los cuatro QR de Parte V desde artifact 15596249451 y se decodificaron: image10 → video YouTube ID `gukqmK_ywoU`; image11 → `Cn7qpCiL9WU`; image12 → `qtF-RcteLsk`; image29 → `IfSSr1jprfs`. URLs completas y contextos constan en UX079 y Auditoría.md.
- Resultado 4/4 QR decodificados y contexto 4/4. La disponibilidad actual, título, contenido audiovisual y permiso de redistribución no se pudieron verificar desde este entorno. Mantener enlaces no publicados hasta validación externa.
- No se modificó código ni assets. Plan UX079.


### MAN-CP-MAN-UX-RECEPTION-012-IMPLEMENT — cambios editoriales aplicados
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`. Commit base: fba811a36f8c011a86bd3de9847520fb0514543e.
- M3 actualiza tres fragmentos respaldados por presentaciones 1 y 2: identidad textual marca/modelo/color/año/placa/VIN; detener y reportar discrepancias; neutral manual o P automática con freno de estacionamiento.
- Comparación inversa exacta contra respaldo `8de683ab8aeb659e42b17751678a50761a1ce767`: PASS.
- Revisión estática preliminar: etiquetas div balanceadas, IDs únicos, tres requisitos presentes. Sin cambios en Smart Key, imágenes, formularios, CSS o JS.
- Code Review, build y QA de navegador pendientes. El commit funcional se registrará en el checkpoint de cierre siguiente.


### MAN-CP-MAN-UX-RECEPTION-012-CLOSE — implementación M3 desplegada
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- Commit funcional: `45ae8d9702acdcc3108cf758a584823679122126`.
- M3: cotejo de identidad ahora enumera marca/modelo/color/año/placa/VIN; discrepancias se detienen y reportan al supervisor; transmisión manual en neutral y automática en P (Parking), con freno de estacionamiento.
- Comparación inversa contra respaldo `8de683ab8aeb659e42b17751678a50761a1ce767`: PASS. Diff limitado a tres frases; 16 IDs, 0 duplicados; div balanceados.
- Code Review favorable. GitHub Pages run 46899989411: build/deploy/report SUCCESS.
- Estado: implementación y validación estática completadas. QA visual responsive/teclado/lector de pantalla real pendiente; no se declara cerrado el lote UX.
- Siguiente: continuar auditorías P1/P2 no bloqueadas; mantener Smart Key, diagramas OEM y QR pendientes de sus validaciones externas.

### MAN-CP-MAN-SRC-011-O-CLOSE — matriz de trazabilidad sincronizada
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: cfb582b30dc6f5f3162ed7288460080e8be8d453.
- Se actualiza la matriz Parte III para M3/M4/M5/M6/M7 con estados verificables. M3 recepción: commit 45ae8d9702acdcc3108cf758a584823679122126, Pages run 46899989411 SUCCESS. M6 desmontaje: commit 61588526cfedc667cd3fcfbe404b8b47a175eb61. Higiene/limpieza M6 §6.4 marcada implementada.
- Se mantienen explícitos bloqueos OEM para Smart Key, relés 85/86/L200, batería y mediciones; derechos pendientes para image22 coaxial/fibra; QA visual real pendiente.
- Comparación documental: matriz anterior conservada íntegra como prefijo; sin cambios de código/assets.
- Tarea MAN-SRC-011-O completada. Próxima prioridad: continuar auditoría de trazabilidad de Partes IV–VI y mantener los bloqueos P0 separados de la implementación editorial.
- Commit de actualización: se registra en el checkpoint documental de cierre siguiente.

### MAN-CP-MAN-SRC-011-O-COMMIT — referencia de commit registrada
- Actualización de matriz: commit 22d52de823aaaa06d074f0a3d3618a51513693e7.
- La matriz mantiene los registros previos íntegros y añade estado verificable de Parte III para M3/M4/M5/M6/M7.
- MAN-SRC-011-O queda completada; la continuidad de MAN-SRC-011 pasa al siguiente bloque pendiente de auditoría Partes IV–VI.

### MAN-CP-MAN-SRC-011-P-CLOSE — revisión dirigida Partes IV–VI
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 4027ee84a13d40eaea8f3c76be4ea40ef10153d0.
- Artifact fuente: 15602995648; ZIP SHA-256 a0a66e1644477cd272bea430ed4e591263d592e7c645402b8115e5c8051e34a4.
- Se actualiza la matriz K con cobertura y bloqueos de Partes IV–VI para M2/M4/M7/M9.
- Hallazgo principal: las advertencias nuevas de M7 no eliminan las instrucciones históricas de relés/L200/motocicletas ni la prueba invasiva de corte. Mantener P0 hasta aprobación técnica/OEM y corrección atómica.
- Privacidad/consentimiento de audio, pinouts, fusibles, alimentación, BCM, Push Start, CDI y circuitos de puertas continúan pendientes de validación.
- Sin cambios de código/assets. Revisión dirigida completada; auditoría exhaustiva Partes IV–VI continúa abierta.
- Commit de actualización: se registra en el checkpoint documental siguiente.

### MAN-CP-MAN-SRC-011-P-COMMIT — referencia de revisión Partes IV–VI
- Actualización de matriz: commit cc609e1371e5692f907035b5802770a28578d4b8.
- La matriz K ahora refleja la revisión dirigida de procedimientos críticos en Partes IV–VI contra M2/M4/M7/M9.
- MAN-SRC-011-P queda completada como revisión dirigida; la auditoría exhaustiva sigue abierta.
- Siguiente bloque: continuar con requisitos de Partes IV–VI no cubiertos por la revisión dirigida, priorizando privacidad/consentimiento de audio y trazabilidad de periféricos, sin publicar pinouts ni procedimientos no aprobados.

### MAN-CP-MAN-SRC-011-D-PRIVACY-CLOSE — privacidad de micrófono auditada
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 0d384bb8f01dba81c6d48404be6e5d268336ee2d.
- Auditoría de Parte VII (consideraciones, ubicación y servicio) y Parte VI §6.10 contra M2/M4 completada.
- Hallazgo P0: el servicio se instala a solicitud del cliente y exige confidencialidad, pero faltan aviso/consentimiento de ocupantes, finalidad, activación, acceso, retención y eliminación del audio.
- M2 documenta pines de audio; M4 solo menciona el micrófono en el arnés. No existe política web de privacidad/consentimiento.
- Matriz actualizada. Implementación bloqueada hasta política corporativa aprobada; no se modificó código.
- MAN-SRC-011-D queda auditada, no implementada. Próximo bloque de auditoría: Parte IV/V/VI periféricos y trazabilidad restante.
- Commit de actualización: se registra en el checkpoint documental siguiente.

### MAN-CP-MAN-SRC-011-D-PRIVACY-COMMIT — referencia de privacidad de audio
- Actualización de matriz y auditoría: commit 98caccd3ece4fa959c3ac6d7da962c1905b7e396.
- MAN-SRC-011-D queda auditada, con implementación bloqueada hasta política corporativa aprobada.
- Siguiente: continuar trazabilidad de Partes IV–VI y mantener los bloqueos OEM/privacidad sin improvisar procedimientos.

### MAN-CP-MAN-SRC-011-F-NAVIGATION-CLOSE — navegación M8/M9/M10
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 920d231e7290b919607edc2f39f757ecbc2af008.
- M8/M9/M10: 1/2/3 acordeones; IDs únicos 5/6/7; hashes internos válidos; retorno al índice ../index.html.
- navigation.js genera IDs tema-mN-index y enlaces dinámicos para cada acordeón. CSS/JS locales comprobados; no se detectó fallo estático.
- No se modifica código. La prueba real de navegador/teclado/lector de pantalla permanece pendiente.
- MAN-SRC-011-F queda completada en fase estática, no en QA interactiva.
- Commit de actualización: se registra en el checkpoint documental siguiente.

### MAN-CP-MAN-SRC-011-F-NAVIGATION-COMMIT — referencia de verificación estática
- Actualización de matriz y tareas: commit e78fd5edaadca043e26f4b01ea9e434a3ad293b3.
- M8/M9/M10 pasan revisión estática de anchors/IDs; no se justificó cambio de código.
- QA real de navegador, teclado, foco y lector de pantalla sigue pendiente.
- Siguiente prioridad de MAN-SRC-011: continuar la trazabilidad de periféricos y contenido faltante M8–M10, manteniendo procedimientos eléctricos sujetos a validación OEM.

### MAN-CP-MAN-SRC-011-G-M8-M10-CLOSE — recuperación segura M8–M10
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: f560a02d375f815758e18500371ca33626a74634.
- M8: flujo de seis pasos y ocho síntomas no invasivos, commit 16fc2c17847c038eb76d9da43443361f0fa00438.
- M9: evaluación de factibilidad, separación de ubicación/bloqueo y suspensión, commit 61ba35d91de85e16a7cd24e0879c18119f8aeafe.
- M10: afirmaciones no respaldadas sustituidas por cautelas OEM, commit 5828ffa0c760f8d182377117331f84cae02bf0d3.
- Matriz actualizada. Recuperación editorial segura completada; valores de medición, batería, fusibles, relés, cortes y procedimientos OEM permanecen bloqueados. QA de navegador pendiente.
- MAN-SRC-011-G completada en alcance editorial seguro.
- Commit de actualización: se registra en el checkpoint documental siguiente.

### MAN-CP-MAN-SRC-011-G-M8-M10-COMMIT — referencia de recuperación M8–M10
- Actualización de matriz y tareas: commit 52d9ea427440375a02bf9984a79b0e89d0a1b113.
- MAN-SRC-011-G queda completada para el alcance editorial seguro M8/M9/M10.
- Permanecen bloqueados procedimientos eléctricos detallados, valores de medición, batería, fusibles, relés, cortes y especificaciones OEM.
- Siguiente bloque de continuidad: revisar las dependencias técnicas pendientes de MAN-SRC-011-E y mantener la auditoría de Partes IV–VI abierta.

### MAN-CP-MAN-SRC-011-E-BATTERY-CLOSE — batería y consumo parasitario auditados
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: fca6c4cffba652882ab93cdcce7f34151467770b.
- Parte VII revisada en materia de consumo parasitario, comparación GPS conectado/desconectado, prueba temporal a ignición, batería interna, batería y alternador.
- M8 conserva triage no invasivo; no publica umbral ±0,60 mA, medición de corriente en serie, prueba temporal, desconexión 24–48 h ni valores universales.
- Matriz y tarea actualizadas. Implementación técnica bloqueada hasta procedimiento OEM/empresa aprobado y especificación del vehículo/equipo.
- MAN-SRC-011-E queda auditada, no implementada.
- Commit de actualización: se registra en el checkpoint documental siguiente.

### MAN-CP-MAN-SRC-011-E-BATTERY-COMMIT — referencia de auditoría de batería
- Actualización de matriz y tarea: commit 0e9b13dbd74245ddf1470c9cb2a1f174cbe9824b.
- MAN-SRC-011-E queda auditada; M8 conserva triage no invasivo y los procedimientos de medición/batería/alternador permanecen bloqueados hasta validación OEM/empresa.
- Siguiente prioridad: revisar periféricos y contenidos restantes de Partes IV–VI; mantener las dependencias técnicas y de privacidad explícitas.


### Corrección de identificadores de sub-tareas MAN-SRC-011
- Se detectó solapamiento entre la lista de tareas derivadas A–G y los bloques de avance A–G de Parte I/II en Tareas_activas_2.md.
- Para evitar referencias ambiguas, los bloques derivados añadidos en esta continuidad se renombran: D-PRIVACY, E-BATTERY, F-NAVIGATION y G-M8-M10. Los bloques originales de periféricos, Parte I y herramientas conservan sus IDs.
- Se actualizan referencias en matriz, auditoría, tareas, changelog y checkpoint. No cambia contenido técnico ni estado de hallazgos.
- Commit base de esta corrección: 5e66697641de97b8882fcd5fc2976b4f17189eab. Los planes UX084–UX087 se sincronizan en el siguiente commit documental.

### MAN-CP-MAN-GOV-003 — cierre de desambiguación de sub-tareas
- Corrección principal: commit 7f6dcbfbe6e2e9fa69551779c6949b63981d1dc5.
- Planes UX084–UX087 sincronizados con los identificadores únicos D-PRIVACY, E-BATTERY, F-NAVIGATION y G-M8-M10.
- Se conservan los identificadores originales MAN-SRC-011-D/E/F/G de los bloques de avance Parte VII/Parte I/Parte II. No se altera la prioridad ni el contenido técnico.

### MAN-CP-MAN-SRC-011-G-TOOLS-CLOSE — inspección de medios Parte II y M5
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 1a376a7f6d70a662dd81bf2688253a2abdb25b6a.
- Inspección visual de 33 medios Parte II: 28 raster y 5 WDP/WMF/EMF convertidos localmente. Duplicados/equivalencias identificados; se preservan assets existentes.
- M5 cubre herramientas principales; faltan descripción de otras herramientas, lista de materiales y checklist logístico. Multímetro/probador parcial y sin autorización para procedimientos detallados.
- Image8 relé gris no se identifica; image6 adhesivo, image7 terminales y image9 materiales quedan pendientes de contexto.
- Matriz y tarea actualizadas. No se modifica M5 por regla de auditoría global.
- MAN-SRC-011-G-TOOLS queda auditada; implementación editorial pendiente hasta completar cotejo global.
- Commit de actualización: se registra en checkpoint siguiente.

### MAN-CP-MAN-SRC-011-G-TOOLS-COMMIT — referencia de cotejo M5
- Actualización de matriz y tarea: commit 951c0eeb0acaf85e5c9b1a35f1006ab1f5e650b5.
- Los 33 medios de Parte II quedan inspeccionados; M5 mantiene pendientes de contenido no técnico (Otras Herramientas, Otros materiales, checklist logístico) y bloqueos de medición/probador.
- No se modifica M5 hasta completar la auditoría global.
- Siguiente: continuar cotejo de Parte I modelos/pinouts y revisar medios pendientes de Parte V con dependencia OEM/licencia.

### MAN-CP-MAN-SRC-011-A-MASTER-CLOSE — comparación PDF/DOCX
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: c09c10be574a9503c3f3255903447b1de5eea295.
- Se comparan PDF blob 2fb4f9e24421a53108803d5e1a4c140c560a8def y siete DOCX de documentos/fuentes.
- Resultado: compilación relacionada, pero no copia textual completa/idéntica. DOCX VII contiene diagnóstico ampliado de consumo parasitario y prueba A/B que no aparecen en PDF; PDF p.109/impresa 34 sí conserva parte de batería interna.
- Matriz actualizada. No se designa una fuente normativa sin confirmación del responsable y no se elimina/sustituye ninguna fuente.
- MAN-SRC-011-A-MASTER queda completada en fase de comparación; jerarquía normativa de contenido permanece pendiente.
- Commit de actualización: se registra en checkpoint documental siguiente.

### MAN-CP-MAN-SRC-011-A-MASTER-COMMIT — referencia de comparación de fuentes
- Actualización de matriz y tarea: commit fd23db5866730d029ed36822a7da341a9f44bc9f.
- Se registra que PDF y siete DOCX son fuentes relacionadas pero no idénticas; DOCX VII incluye diagnóstico ampliado de consumo parasitario ausente en el PDF.
- La designación de fuente maestra aprobada permanece pendiente del responsable. No se eliminan ni sustituyen fuentes.
- Siguiente: continuar auditoría de Parte I y recursos de Parte V; mantener bloqueos OEM y licencia.

### MAN-CP-MAN-SRC-011-E-PRESABERES-CLOSE — cotejo inicial de Parte I
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: a969529705c38d63548d76f7acaf204dc01613a7.
- Parte I §§1–3 y PDF p.2 cotejados con M1; matriz actualizada con front matter/copyright, competencias, glosario y contenido sin fuente.
- No se modifica M1. Falta completar auditoría de Parte I y definir fuente normativa de contenido.
- Commit de actualización: se registra en checkpoint documental siguiente.

### MAN-CP-MAN-SRC-011-E-PRESABERES-COMMIT — referencia de matriz Parte I
- Actualización de matriz y tarea: commit f7a47b160640e31f4ec59462614719a3b573a081.
- Se registran diferencias de front matter/copyright, competencias, glosario y contenido técnico sin fuente.
- M1 no se modifica; la auditoría completa Parte I y la jerarquía normativa permanecen pendientes.
- Siguiente: continuar el cotejo de modelos/pinouts Parte I y medios Parte V, sin aprobar especificaciones no verificadas.

### MAN-CP-MAN-UX-WARN-ICONS-001-START — clasificación visual de notas y advertencias
- Fecha 2026-12-02. Rama redesign/manual-ux-2026-11-30. Commit base 837f9d5640c4af82497fb8a7857336914562633e.
- Normas NORMAS_DESARROLLO.md y Normas_repositorio.md leídas; README real: README.txt.
- Auditoría M1–M10: 12 bloques; 8 cambian a warning_icon1 y 4 permanecen warning_icon. Ambos PNG verificados.
- Respaldos exactos de M1–M10: M1 6930f0d7d15e40e23e0407bec4931270306ec667; M2 aff9be2533c5a0c5d62c740740e974f6b0f64c66; M3 1e4119f09c6d62ceaf49702e729f957d2e367665; M4 5a265bad08b99fcd3a85c0040a976faa5343e710; M5 f880c96558f45b3a05744afe1866a7957ea5cfba; M6 709dd75e01f5a711083acc9c2812618200983020; M7 f2a07294533cfc709e2d1d330e17dbede6c4c94d; M8 78824c38e93bd0ce2136b8c8575353c564f18222; M9 bef3fddd9d9c16334f266d02fc1c73a805a8ebb6; M10 e362eaf4e9f084e38571280fea91176b6361e1b3.
- Plan UX091 y registros iniciales incluidos. Sin cambios HTML en esta fase. Siguiente: cambio mínimo, comparación inversa y Code Review.

### MAN-CP-MAN-UX-WARN-ICONS-001-CLOSE — clasificación implementada
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- Commit de implementación: 655b0180aeb09b6cb0e0f0f55cc3c20b9a95cd87.
- Ocho bloques actualizados a warning_icon1.png: M2×2, M3×1, M4×1, M5×2, M7×1, M9×1.
- Cuatro bloques conservan warning_icon.png: M1×1, M3×2, M5×1.
- Verificación: 12 bloques totales; distribución 8/4 PASS. Diff confirma únicamente ocho atributos src modificados en seis HTML. Assets presentes; rutas relativas correctas.
- Code Review estático PASS. No se cambió texto, procedimiento, CSS, JS ni estructura.
- QA visual en navegador real pendiente. El cambio de icono no aprueba procedimientos técnicos subyacentes, en especial la conexión directa de M2.
- MAN-UX-WARN-ICONS-001 completada en alcance iconográfico.
- Commit documental de cierre: se registra en checkpoint posterior.

### MAN-CP-MAN-UX-WARN-ICONS-001-COMMIT — referencia final registrada
- Commit de implementación: 655b0180aeb09b6cb0e0f0f55cc3c20b9a95cd87.
- Commit documental de cierre: c3ba20f5110345b0024a747a4cd5fd15bc72233b.
- Se actualizaron ocho iconos de advertencia/peligro y se conservaron cuatro notas importantes. Conteo estático 12/12; diff limitado a ocho src; Code Review PASS.
- QA visual de navegador real permanece pendiente. No se modificaron procedimientos técnicos.


### MAN-CP-MAN-SRC-011-F-GPS-LABELS — revisión complementaria de modelos y pinouts
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Commit base verificado: a2aef50985f63e8a5c9b74bc944a4e659fc754f1. Rama main observada separadamente en ea538e965c6e4d250b698b8281b37019390afdb2; no se modifica.
- Tarea: MAN-SRC-011-F, modelos GPS, pinouts e imágenes de Parte I.
- Archivo auditado: M2 blob a4b85de49a4edf5442ddbcbd9f71f19bb8aaefd, líneas 54–312. Recursos visuales publicados: nueve imágenes de modelos/arnés y dos etiquetas de GV300LAU/GV300W.
- Hallazgos: discrepancia 8–32 V de etiquetas vs 8–36 V textual; GV300/GV310 y GV58 presentan IO sin función fija demostrada; GV75W muestra once conductores y M2 solo documenta cuatro; IP67 y eliminación de conector no confirmados; audio MICP/AGND/EARP/EARN requiere aclaración.
- Resultado: auditoría estática/visual complementaria completada; sin cambios HTML/CSS/JS/assets. No se modifica ningún pinout. No hay fichas OEM verificadas para SKU/revisión/mercado en las fuentes accesibles durante esta sesión.
- Code Review funcional: no aplica, no hubo cambios de código. Pruebas: inspección de imágenes, lectura M2, inventario y SHA de assets. No se realizaron pruebas eléctricas ni se afirma validación de fabricante.
- Pendientes: obtener documentación OEM exacta; validar alimentación, orientación y tabla completa de pines, programación IO, señales de audio, IP67 y procedimiento del conector; completar revisión de los 14 medios originales.
- Plan UX092, auditoría, matriz, tareas y changelog actualizados en este commit.
- Siguiente etapa: continuar la auditoría global MAN-SRC-011 sin editar contenido dependiente de OEM; priorizar la obtención de documentación oficial y la revisión de medios restantes.


### MAN-CP-MAN-SRC-011-P-MEDIA — auditoría visual Parte V
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Commit base: 5792aaa6214a238a2cd687a38a5aa23c7a9f8627.
- Fuente: artifact 15602995648; ZIP SHA-256 a0a66e1644477cd272bea430ed4e591263d592e7c645402b8115e5c8051e34a4; texto Parte V SHA-256 c57d5d12f2c518ebcd81b22a4cfdac38b5e0ce51f724d59e03cf46d2831aaabe.
- Se inspeccionaron 31 medios y se cotejaron §§6.5.1–6.5.5. Familias: Push Start, relés, fusibles, arneses, QR e imágenes de motocicletas.
- M7 línea 361 reconfirmada: corte de cable sospechoso e intento de arranque; método no general seguro. Se mantiene P0 abierto.
- QR image10/11/12/29: destinos conocidos, pero contenido, disponibilidad, título y derechos pendientes. Licencias/procedencia del resto de imágenes también pendientes.
- Sin cambios HTML/CSS/JS/assets ni pruebas eléctricas. No se publican diagramas ni procedimientos de corte/relé sin OEM y aprobación técnica.
- Auditoría, matriz, tareas, Plan UX093 y changelog actualizados en este commit.
- Siguiente: resolver bloqueo P0 de M7 y dependencias OEM; continuar auditoría de Parte V sin publicar procedimientos no validados.


### MAN-CP-MAN-SRC-011-G-TOOLS-UPDATE — actualización de cotejo M5
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Commit base: 482769e624233b47a45e31ae1e1f7e8905dd4f7f.
- M5 blob 1cf9ad6ae0aaf4e52c698738e7e3456d48fa2ca7, líneas 31–180 y 184–300, cotejado con texto extraído Parte I DOCX blob 49f85292df0ae2eabe6e7ec538f9025ef462ce84.
- Corrección del registro anterior: M5 sí contiene sección básica de multímetro (líneas 58–68); cobertura parcial, no ausente.
- Se mantienen brechas: explicación/limitaciones del probador de línea, descripción de otras herramientas, inventario de otros materiales y checklist logístico.
- No se trasladan medición de corriente desde batería, sondeo/pinchado ni procedimientos de probador incandescente sin aprobación técnica. No se modificó M5.
- Plan UX094, auditoría, matriz, tareas y changelog actualizados en este commit.


### MAN-CP-MAN-SRC-011-E-PRESABERES-SEARCH — procedencia literal de contenido M1
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Commit base: 2433ef58b6b5534cc9d2ec3aef7d8c1eed177106.
- Artifact 15602995648; ZIP SHA-256 a0a66e1644477cd272bea430ed4e591263d592e7c645402b8115e5c8051e34a4. Se revisaron siete textos DOCX I–VII y el PDF.
- M1 blob 6930f0d7d15e40e23e0407bec4931270306ec667. Búsqueda literal sin coincidencias para AT+APN, AT+SERVER, AT+REPORT, A-GPS, LBS, GLONASS, ICCID, PWM, Micro2 y Add-a-Fuse. «Triangulación» sí aparece en Parte I/PDF; «Trilateración» no.
- Se mantienen los términos como sin fuente localizada en el corpus; no se declara ausencia de fuentes externas. «Use siempre Add-a-Fuse» no se aprueba como regla universal.
- M1 no se modifica. Auditoría, matriz, tareas, Plan UX095 y changelog actualizados en este commit.


### MAN-CP-MAN-UX-PARTV-QR-010-EMBED-START — reproductores de video integrados
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Commit base: caa2ee6499bbc6314bfa47d0d1ba429009a3c668.
- Usuario confirma propiedad de los cuatro videos. Se decodifican los QR image10, image11, image12 e image29 de Parte V y se extraen sus IDs de YouTube.
- Se insertan cuatro iframes privacy-enhanced en M7 (bomba tradicional, bomba tipo ignición, identificación/Sleep Mode y motocicletas) y CSS responsive 16:9. Sin cambios a procedimientos eléctricos.
- Matriz Parte V, registro de tareas y auditoría actualizados. Pendiente QA real de reproducción, restricciones de inserción y alternativa de enlace directo. No se cierra la tarea hasta verificar en navegador.


### MAN-CP-MAN-UX096-REGISTRATION — ocho tareas nuevas registradas
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- Registro: documentos/gestion/Tareas_activas_7.md; plan: documentos/gestion/Plan_implementacion_UX096.md.
- IDs: MAN-UX-IMG-HEIGHT-002, MAN-UX-IMG-FLOW-003, MAN-UX-STRUCTURE-004, MAN-UX-PRESABERES-BUSCAM-001, MAN-UX-IMG-GAPS-001, MAN-UX-NAV-INDEX-001, MAN-UX-ELEC-VEHICLE-001 y MAN-UX-OBD2-TOOLS-001.
- Alcance registrado: dimensiones/excepciones de imágenes; posición contextual de figuras; orden pedagógico; presaberes BUS/CAM/HighCam/LowCam; inventario de recursos visuales faltantes; persistencia del sidebar; electrónica por marca/arquitectura; módulo multímetro/OBD-II y Steren SCAN-03 con Torque/EOBD Facile.
- No se modifica código ni contenido técnico en esta fase. No se ha realizado todavía investigación web ni validación OEM de estas nuevas tareas.
- README.md raíz no recuperable desde la rama consultada (404); no se inventa contenido ni se asume inexistencia.
- Siguiente continuidad previa: MAN-SRC-011-P, revisión cruzada de seguridad/cobertura Partes IV–VI y bloqueos P0/OEM; después ejecutar UX096 por paquetes sin interrumpir la trazabilidad.


### MAN-CP-MAN-SRC-011-P-VERIFY — persistencia de riesgos M2/M4/M7/M9
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- Se cotejan M2/M4/M7/M9 con matriz K. M7 conserva la prueba invasiva en líneas 367–370; instrucciones de relé/L200 en 120–139; método de motocicleta en 168–180; y afirmación comparativa no validada sobre corte de arranque.
- M9 tiene criterios generales de factibilidad/suspensión, no lista específica de modelos. M2/M4 no contienen política de privacidad del audio.
- Matriz K actualizada con referencias de línea actuales. No se modifica HTML/CSS/JS ni procedimientos; P0/OEM siguen abiertos.
- Siguiente: mantener bloqueos y continuar con tareas editoriales/UX no dependientes de aprobación técnica.


### MAN-CP-MAN-UX096-A-IMG-AUDIT — inventario inicial de imágenes
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- CSS y M1–M10 auditados estáticamente. 108 etiquetas img: 96 figuras/recursos y 12 iconos warning. M6/M8/M10 sin figuras; M1/M9 solo warning.
- CSS usa max-height 340px escritorio/280px móvil, no altura uniforme; warning-icon 24×24 px. Clases de float/secuencia declaradas pero sin uso en los módulos.
- No se detectan img anidados en p; posición semántica de figuras intercaladas en text-block y orientación real pendientes de inspección visual.
- Sin cambios funcionales. Siguiente: inventario de orientación/contexto, revisar módulos sin figuras y diseñar reglas semánticas antes de implementar.


### MAN-CP-MAN-UX096-A-IMAGE-GAPS — inventario preliminar de figuras faltantes
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- M6/M8/M10 no tienen imágenes; M1/M9 solo iconos de advertencia. Se registra lista preliminar en documentos/gestion/IMAGENES_FALTANTES_MODULOS.md con propósito, prioridad y condiciones de fuente/licencia.
- Se proponen recursos conceptuales para GNSS/CAN, desmontaje, diagnóstico no invasivo, factibilidad y arquitecturas de gestión energética/IPDM E/R. Los diagramas OEM específicos permanecen bloqueados.
- No se crean ni integran imágenes; fuentes oficiales y cotejo visual pendientes.


### MAN-CP-MAN-UX-NAV-INDEX-001-IMPLEMENT — sidebar desktop del índice
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- Causa: .portal-sidebar estaba display:none salvo .is-open; al volver a index.html se perdía el estado.
- Se modifica únicamente assets/css/style.css: escritorio >=851px con grid de dos columnas, sidebar sticky visible y toggle oculto. Drawer móvil sin cambios intencionales.
- Snapshot previo: blob 0da2d27279463351894c93e0ebb66f84249e75ae.
- Pendiente: Code Review, comparación inversa, pruebas estáticas y QA navegador responsive.


### MAN-CP-MAN-UX-NAV-INDEX-001-REVIEW — revisión estática aprobada
- Commit funcional: 3701611cfe381638eb5b58170d3ce4d8d533b7e7.
- Comparación inversa PASS: prefijo CSS original íntegro; solo ocho líneas nuevas. Code Review estático 0 blocking / 0 non-blocking / 0 nitpicks.
- Pruebas estáticas CSS/HTML PASS; navigation.js y reglas móviles sin cambios.
- QA visual desktop/tablet/móvil pendiente; no se declara cierre total.


### MAN-CP-MAN-UX096-B-STRUCTURE-AUDIT — orden pedagógico
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- M1 contiene glosario de 18 términos antes de fundamentos de electrónica; no está al final. Se inventaría secuencia actual de diez módulos y navegación fija en navigation.js.
- Mover el glosario a M10 puede conservar los diez módulos, pero requiere validar IDs/anchors y TOC. No se modificó HTML/JS.
- Siguiente: mapa de prerrequisitos y propuesta de orden objetivo; implementación después de respaldo y auditoría de enlaces.


### MAN-CP-MAN-UX096-A-IMG-LAYOUT-LOGIC — corrección de hallazgo dinámico
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- assets/js/image-layout.js aplica float alternado a cada figura individual sin revisar orientación; grupos consecutivos pasan a image-sequence. Las clases se agregan en runtime aunque no estén en HTML fuente.
- Se corrige el hallazgo previo «clases sin uso»: son dinámicas. El algoritmo no distingue horizontales de verticales/cuadradas y puede interrumpir el flujo de lectura.
- No se modifica código. Próximo: inventario de proporciones/contexto y rediseño del algoritmo con respaldo y pruebas responsive.


### MAN-CP-MAN-UX096-A-IMG-FLOW-IMPLEMENT — algoritmo de orientación
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- `image-layout.js` ahora espera dimensiones y clasifica: cuadrada/vertical ratio <1.25 = float alternado; horizontal >=1.25 = bloque; sin dimensiones = bloque seguro; grupos consecutivos = image-sequence.
- `style.css` añade solo regla para bloques horizontales/desconocidos. Respaldos exactos comparados; CSS original intacto + 238 caracteres.
- Pruebas: node --check PASS; simulación DOM PASS (cuadrada, vertical, horizontal, sin dimensiones, secuencia, orden); balance CSS PASS; M1–M10 cargan script.
- Pendiente: validación semántica manual y QA navegador desktop/tablet/móvil. Tarea sigue abierta hasta revisar los casos con texto fragmentado.
- Próxima tarea UX096-A: MAN-UX-IMG-HEIGHT-002, auditoría de tamaños uniformes y excepciones.


### MAN-CP-MAN-UX096-A-IMG-HEIGHT-IMPLEMENT — altura uniforme
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- Figuras `.img-container` uniformadas a 260px, `width:auto`, `max-width:100%`, `object-fit:contain`; secuencias, grids y estilos específicos armonizados. Iconos warning aumentados de 24px a 30px con regla separada.
- Respaldo CSS exacto comparado; reconstrucción inversa byte por byte PASS. Balance CSS y revisión estática PASS.
- Pendiente QA visual desktop/tablet/móvil, especialmente panorámicas y figuras de formulario. La tarea sigue abierta hasta validación visual.
- Próximo: completar revisión contextual MAN-UX-IMG-FLOW-003 y UX096-A; luego continuar estructura pedagógica.


### MAN-CP-MAN-UX096-B-STRUCTURE-GLOSSARY — glosario al final
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- Glosario de 18 términos trasladado íntegro desde M1 a M10 como acordeón 10.4, panel `m10-glosario-terminos`.
- M1 conserva dos acordeones numerados 1 y 2. navigation.js/main.js no modificados; TOC mantiene diez módulos.
- Pruebas estáticas de orden, 18 entradas, id, pareja acordeón/panel y módulo fijo PASS.
- QA navegador y mapa pedagógico global pendientes; tarea permanece abierta.


### MAN-CP-MAN-UX096-C-BUSCAM-AUDIT — cobertura interna BUS/CAN
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- M2 tiene sección breve CAN/LIN; M5 trata pares trenzados; M7 advierte sobre líneas CAN. Ninguno explica CAN-H/CAN-L ni la relación con sistemas de seguridad y GPS.
- HighCam/LowCam/BUS CAM no aparecen en M1–M10. «CAM» queda pendiente de confirmar.
- No hay búsqueda web externa disponible en esta sesión; no se inventan fuentes. Redacción bloqueada hasta identificar nomenclatura y consultar fuentes oficiales.


### MAN-CP-MAN-UX096-C-D-ELEC-OBD-AUDIT — cobertura interna fabricantes y OBD-II
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- M10 solo tiene tres fichas breves de fabricantes; no desarrolla IBS, gestión energética, IPDM E/R ni ZNA/Mitsubishi específicos. M5 contiene multímetro y una mención genérica a scanner; no explica OBD-II/SCAN-03/apps.
- No aparecen SCAN-03, Torque ni EOBD Facile. No se afirma compatibilidad.
- Búsqueda externa no disponible; investigación OEM/manual de adaptador pendiente. Sin contenido técnico nuevo.


### MAN-CP-MAN-UX097-REGISTRATION — iconos, notas y control documental
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`. Commit de inicio: `c5612a784b3b8c2552e9241015b3c6c797f77ffc`.
- Se registran cuatro tareas: MAN-UX-IMG-LOCK-001, MAN-UX-INDICATORS-001, MAN-UX-WARN-CLASS-002 y MAN-UX-DOC-CONTROL-001.
- Requisitos adicionales: iconos pequeños inline para cerrar/abrir seguros; uso contextual de testigo de motor/EPC; distinción semántica entre nota importante y advertencia por riesgo; control documental al final con exactamente cuatro versiones 1.0/1.5/1.6/1.7.
- Auditoría inicial del árbol: `m7_sleep_mode_locks.webp` y `m7_testigo_motor.webp` existen; los archivos `m7_sleep_mode_locks.png` y `m7_sleep_mode_unlocks.png` aún no existen en el HEAD consultado. No se inventan ni se convierten los recursos faltantes.
- Se conserva la implementación previa de altura de imágenes (260px) y warning-icon (30px) como base, con QA visual pendiente. MAN-UX-IMG-FLOW-003 conserva validación contextual pendiente.
- No se modificó HTML/CSS/JS ni assets en este commit. Próximo: completar auditoría contextual de MAN-UX-IMG-FLOW-003/HEIGHT-002 y verificar disponibilidad de PNG originales antes de integrar iconos. MAN-UX-DOC-CONTROL-001 requiere auditoría de M1/M10/TOC antes de mover el bloque.


### MAN-CP-MAN-UX-DOC-CONTROL-001-AUDIT — control documental y destino final
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`. Commit de inicio: `7ef0a18e50a4b68113cf3702db074b9d43a2229d`.
- M1 contiene la tabla de versiones dentro del primer acordeón junto a presaberes; M10 contiene el glosario como 10.4 al final.
- navigation.js genera el TOC desde los acordeones de los diez módulos y main.js conecta cada botón con el panel siguiente; no se requiere modificar estos scripts.
- Diseño: mover solo la tabla a un nuevo acordeón 10.5 al final de M10, conservar el panel/ID de presaberes en M1 y dejar exactamente cuatro registros 1.0/1.5/1.6/1.7.
- Respaldos exactos M1/M10: `1b77c0285a77eb50ac15bb1996e30ed774624645` y `1045550a7f5388f7372789d87c22e750d1182ef5`; hashes idénticos a los archivos auditados.
- No se modifica HTML/JS en este commit. Próximo: implementación mínima, validación de estructura/TOC y comparación inversa.


### MAN-CP-MAN-UX-DOC-CONTROL-001-IMPLEMENT — control documental al final
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`. Commit de auditoría: `8a881d3b803527c3192616a4e812e5631678dc8c`.
- M1: retirada la tabla antigua y renombrado el acordeón a «1. Presaberes»; ID `intro_manual_borrador_i` conservado.
- M10: añadido 10.5 al final, después del glosario; tabla de dos columnas con exactamente cuatro versiones: 1.0 PDF, 1.5 web, 1.6 rediseño web, 1.7 expansión web.
- Respaldos exactos: M1 `1b77c0285a77eb50ac15bb1996e30ed774624645`; M10 `1045550a7f5388f7372789d87c22e750d1182ef5`.
- Pruebas estáticas: tabla antigua eliminada; panel M1 conservado; ID M10 único; cuatro versiones exactas; 10.5 al final; JS de navegación intacto. PASS.
- QA visual de navegador responsive pendiente; tarea permanece abierta para esa verificación.


### MAN-CP-MAN-UX-IMG-FLOW-003-CONTEXT-AUDIT — contexto de figuras
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`. Commit base: `e47b0b5b3dfb422cbad8bcc7fa1856ba4ae65e95`.
- Auditoría de image-layout.js y style.css confirma floats automáticos tanto en hijos directos de `.panel` como dentro de `.text-block`.
- Hallazgo: una figura directa del panel puede flotar junto al siguiente bloque de texto independiente; una figura dentro de text-block seguida por heading también puede interrumpir la jerarquía visual.
- Corrección definida: float solo en figuras dentro de text-block y entre párrafos hermanos; panel-level y contextos ambiguos se muestran en bloque; secuencias consecutivas permanecen agrupadas.
- Respaldos exactos JS/CSS: `04021c128187bb7d2a619d5e628af8f6432af02c` / `e536a078c4cb0cfbeee62ff4c37c80761e8d0f8f`. Sin cambios de código en este commit.
- Próximo: implementar guardas contextuales y probar con DOM simulado, sintaxis JS, diff y CSS; QA real responsive pendiente.


### MAN-CP-MAN-UX-IMG-FLOW-003-IMPLEMENT — flotación contextual
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`. Auditoría previa: commit `a96734d5ce08961077441dce1e49626f24123dad`.
- Se limita el procesamiento automático a `.text-block`; imágenes directas de `.panel` permanecen en bloque.
- Float solo para imágenes cuadradas/verticales entre párrafos hermanos. Figuras seguidas de headings u otros elementos usan bloque; horizontales/desconocidas conservan sus clases de bloque; grupos consecutivos siguen como secuencias.
- CSS agrega `.figure-block-context` a la regla de bloque; 260px de altura, ancho auto, warning-icon 30px y breakpoints no cambian.
- Respaldos exactos previos JS/CSS: `04021c128187bb7d2a619d5e628af8f6432af02c` / `e536a078c4cb0cfbeee62ff4c37c80761e8d0f8f`.
- Pruebas de invariantes estáticas PASS. Pendiente ejecutar Node check/harness y QA visual en navegador desktop/tablet/móvil.


### MAN-CP-MAN-UX-IMG-FLOW-003-TEST — pruebas locales
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`. Commit funcional: `cbbce26b95430f0c82cbed0253ec55f76bc1ccb4`.
- `node --check assets/js/image-layout.js`: PASS.
- Harness DOM simulado: 6/6 PASS — vertical entre párrafos flota; figura junto a heading bloquea; horizontal bloquea; dimensión desconocida bloquea; figuras consecutivas se agrupan; figura directa del panel no se procesa.
- No se ejecutó navegador real. QA visual responsive permanece pendiente; no se cierra la tarea.


### MAN-CP-MAN-UX-IMG-LOCK-001-AUDIT — ubicaciones de iconos de control remoto
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`. Commit base: `8a31f1f97de7e3580b25b67ff232e50681168a81`.
- M7 §16 paso 5 es la única instrucción de pulsar dos veces cierre; la Nota técnica adicional en el apartado de apertura indica pulsar dos veces apertura.
- M2/M3/M4 contienen menciones de funciones o verificación, no instrucciones de pulsación del control remoto.
- El WebP combinado permanece como imagen de bloque. Los PNG individuales `m7_sleep_mode_locks.png` y `m7_sleep_mode_unlocks.png` no existen en el árbol consultado; no se modifica el módulo hasta disponer de los originales.
- Siguiente: integrar ambos iconos inline con tamaño compacto y alineación central cuando se reciban los archivos.

### MAN-CP-MAN-UX-INDICATORS-001-AUDIT — testigos de motor/EPC
- M3 ya muestra `m3_giro_llave_y_testigos.webp` y `m1_inspeccion_de_vehiculo_11.png` en contexto de encendido/verificación de testigos.
- M7 ya muestra `m7_testigo_motor.webp` junto a nota referencial y variación por vehículo.
- No hay mención EPC literal ni asset EPC dedicado en M1–M10. No asumir equivalencia entre EPC y Check Engine.
- Sin cambios funcionales; recursos existentes conservados.


### MAN-CP-MAN-UX-WARN-CLASS-002-AUDIT — clasificación global por riesgo
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`. Commit base: `b6c9e886e56c3b802133a031b3e00e3b1997b3e9`.
- Inventario: 12 cuadros; 8 advertencias/peligros con warning_icon1 y 4 notas importantes con warning_icon.
- Cambios propuestos: M2 discrepancia de alimentación 8–36/8–32 V como advertencia; M5 cautela de desconexión de batería y cables SRS/airbag como advertencias; M3 dos cuadros PRECAUCIÓN de formulario/registro se renombran IMPORTANTE conservando warning_icon.
- M1 Add-a-Fuse se conserva como nota importante; no se declara universal ni se modifica el contenido.
- Respaldos exactos M2/M3/M5: `a4b85de49a4edf5442ddbcbd9f71f19bb8aaefd6`, `67cc1b96601f64e9dde4b16d3e5f046977bcfdf3`, `1cf9ad6ae0aaf4e52c698738e7e3456d48fa2ca7`.
- Sin cambios funcionales en esta fase. Próximo: aplicar solo iconos/etiquetas y estructura visual, con diff y Code Review.


### MAN-CP-MAN-UX-WARN-CLASS-002-IMPLEMENT
- Fecha 2026-12-02; rama `redesign/manual-ux-2026-11-30`; auditoría `2af7d22250670ea72632974fbf0d09d72e10a2cf`.
- M2 advertencia de discrepancia de alimentación; M3 dos etiquetas PRECAUCIÓN→IMPORTANTE; M5 advertencias de batería y SRS/airbag.
- Respaldos exactos M2/M3/M5: `a4b85de49a4edf5442ddbcbd9f71f19bb8aaefd6`, `67cc1b96601f64e9dde4b16d3e5f046977bcfdf3`, `1cf9ad6ae0aaf4e52c698738e7e3456d48fa2ca7`.
- Comparación inversa PASS; QA navegador pendiente.


### MAN-CP-MAN-UX-WARN-CLASS-002-VERIFY — inventario final
- Commit funcional: `e5e58cc94bd8603933719d9e0d0b8d6c20d56f6a`.
- M1–M10: 15 warning-box; 11 warning_icon1 y 4 warning_icon. Distribución: M1=1, M2=3, M3=3, M4=1, M5=5, M7=1, M9=1.
- M3: dos notas de formulario/registro con etiqueta IMPORTANTE y warning_icon; ninguna etiqueta PRECAUCIÓN en esos cuadros.
- Verificación estática PASS; QA visual navegador pendiente.


### MAN-CP-MAN-CONTINUITY-2026-12-02 — cierre de esta tanda
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`. HEAD verificado antes de este commit: `5f80c326c8f2ae957fbf35ce599e38a5a9a8f522`.
- Rama `main` consultada separadamente: `ea538e965c6e4d250b698b8281b37019390afdb2`; no se modificó.
- Commits funcionales/documentales de esta tanda:
  - `7ef0a18e50a4b68113cf3702db074b9d43a2229d` — registro UX097.
  - `8a881d3b803527c3192616a4e812e5631678dc8c` — auditoría de control documental.
  - `e47b0b5b3dfb422cbad8bcc7fa1856ba4ae65e95` — control documental al final de M10.
  - `a96734d5ce08961077441dce1e49626f24123dad` — auditoría contextual de imágenes.
  - `cbbce26b95430f0c82cbed0253ec55f76bc1ccb4` — corrección de flotación contextual.
  - `8a31f1f97de7e3580b25b67ff232e50681168a81` — pruebas locales de layout.
  - `b6c9e886e56c3b802133a031b3e00e3b1997b3e9` — auditoría de iconos de seguros/testigos.
  - `2af7d22250670ea72632974fbf0d09d72e10a2cf` — auditoría global de notas.
  - `e5e58cc94bd8603933719d9e0d0b8d6c20d56f6a` — clasificación semántica aplicada.
  - `5f80c326c8f2ae957fbf35ce599e38a5a9a8f522` — verificación de conteo.
- Resultados: control documental 10.5 al final con cuatro registros; image-layout JS syntax PASS y harness DOM 6/6; advertencias 15 (11 warning_icon1/4 warning_icon); testigos existentes M3/M7; EPC sin mención/asset.
- Pendientes: QA visual real de M1/M2/M3/M5/M7/M10 y responsive; recuperar los PNG originales de cierre/apertura; no integrar recursos EPC sin fuente/licencia; continuar la revisión contextual global de imágenes y alturas.
- Siguiente paso: QA de navegador real cuando esté disponible; después integrar iconos de seguros en las dos ubicaciones confirmadas. Si los PNG siguen ausentes, continuar con la auditoría de estructura/recursos UX096 no bloqueada por OEM.

### MAN-CP-MAN-UX098-START — numeración, panel lateral y contenido Word
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. HEAD inicial 30cd5639ec02e9e94cfcdb0d519dfa076e7cb5e4; main ea538e965c6e4d250b698b8281b37019390afdb2 sin cambios.
- Se registran MAN-UX-NUMBERING-001, MAN-UX-SIDEBAR-INTRO-001 y MAN-SRC-CONTENT-008.
- Artifact Word extraído: 15596249451; siete partes revisadas. Brechas seguras iniciales: desinstalación/reactivación en M6; ampliación no invasiva de revisión por fallas y reclamos en M8.
- Respaldos exactos de index, CSS, navigation.js y M1–M10 registrados en Auditoría.md. No se modificó contenido funcional en este commit de inicio.
- Próximo: normalizar títulos H1/acordeones y numeración interna ya existente; corregir justificación del sidebar; incorporar contenido seguro de Parte VII en M6/M8 con pruebas y comparación inversa.

### MAN-CP-MAN-UX098-IMPLEMENT-A — numeración M1–M5 y panel lateral
- Fecha 2026-12-02; rama redesign/manual-ux-2026-11-30; base 4d9b82544da97e6158476e1efba0bcc3a5b231be.
- H1 M1–M5 prefijados 1–5; secciones M1 1.1–1.2, M2 2.1–2.4, M3 3.1, M4 4.1–4.4 y M5 5.1–5.4. Se subordinan encabezados internos numerados de M1/M3/M4.
- navigation.js evita duplicar el prefijo de H1 en el TOC; .portal-sidebar .sidebar-intro p queda justificado.
- Verificación estática de títulos y reemplazos PASS. Falta incorporar M6–M10, contenido Word, registros finales y QA navegador.

### MAN-CP-MAN-UX098-IMPLEMENT-B — numeración M6–M10 y contenido Word
- Fecha 2026-12-02; rama redesign/manual-ux-2026-11-30; base 5b6f42615ec54252c2e2ba3cf1cb0f3221f615db.
- H1 M6–M10 prefijados 6–10; secciones M7 7.1–7.5, M8 8.1–8.3, M9 9.1–9.2, M10 10.1–10.5; M6 conserva 6.1–6.5 y añade 6.6 Desinstalación y 6.7 Reactivación.
- M7 subsecciones internas 7.2.1–7.2.3; M8 8.1.1–8.1.2; M10 10.4.1 y 10.5.1.
- M8 añade revisión no invasiva de fallas y atención de reclamos desde Parte VII §X.
- Verificación estática de los cinco módulos y las nuevas ubicaciones PASS. Resta consolidar los registros y ejecutar QA de sitio.

### MAN-CP-MAN-UX098-CLOSE — implementación consolidada
- Fecha 2026-12-02. Rama redesign/manual-ux-2026-11-30.
- Commits: inicio documental 4d9b82544da97e6158476e1efba0bcc3a5b231be; M1–M5/sidebar/navigation 5b6f42615ec54252c2e2ba3cf1cb0f3221f615db; M6–M10 y contenido Word 2c1d3bdac2b1c9ffb43771d650b95d59042c63eb.
- H1 M1–M10 y secciones normalizados; navegación lateral no duplica el prefijo. Texto introductorio del sidebar justificado.
- M6 incorpora 6.6 Desinstalación y 6.7 Reactivación; M8 incorpora 8.2 Revisión de fallas y 8.3 Atención de reclamos, basadas en Parte VII Word.
- Verificación estática PASS: acordeones M1–M10 [2,4,1,4,4,7,5,3,2,5], paneles/IDs revisados, TOC sin duplicación y contenido nuevo localizado.
- Code Review estático sin bloqueantes. QA visual real pendiente.
- Siguiente: verificar Pages build; continuar cotejo de las siete partes Word para identificar contenido seguro adicional; no reabrir procedimientos eléctricos sin validación OEM/empresa.

### MAN-CP-MAN-UX098-CONTENT-A — Parte I, competencias básicas
- Fecha 2026-12-02; HEAD previo 3e0ae8fe906f95dcdb32c0b256702f7fec7139c3.
- M1 incorpora 1.3 «Conocimientos y habilidades básicas para la instalación», basado en Parte I §2.1: siete competencias profesionales resumidas.
- La nueva sección remite al desarrollo específico en M3/M5/M7/M8; no duplica procedimientos ni añade pinouts/valores/comandos.
- Pendiente continuar cotejo de las siete partes Word y registrar nuevas brechas seguras; QA navegador sigue pendiente.

### MAN-CP-MAN-UX098-VERIFY — estado tras recuperación adicional de Parte I
- Commit de contenido Parte I: 5a6bf59ca87911928ea45a88ef01a02f409c8f15.
- M1 añade sección 1.3 «Conocimientos y habilidades básicas para la instalación», con siete competencias de Parte I §2.1.
- Estructura final: M1 3 acordeones/3 paneles; M2 4/4; M3 1/1; M4 4/4; M5 4/4; M6 7/7; M7 5/5; M8 3/3; M9 2/2; M10 5/5. Los diez H1 llevan su número de módulo y los IDs son únicos.
- main sigue en ea538e965c6e4d250b698b8281b37019390afdb2; no se modificó. Último HEAD de trabajo verificado: 5a6bf59ca87911928ea45a88ef01a02f409c8f15.
- No se encontró workflow Pages asociado al commit de implementación más reciente en la consulta de Actions; por tanto, build/deploy y QA navegador quedan sin confirmar.
- Siguiente: cotejo granular MAN-SRC-CONTENT-009 de Partes II–VI, y QA visual responsive en navegador autorizado.


### MAN-CP-MAN-SRC-CONTENT-009-TEXT — brecha de periféricos M2
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`. Commit padre: `05e3672d4e13af195d3670101f63e70925748408`.
- Se realiza cotejo textual de Partes II–VI contra M2–M9. Herramientas/recepción, inspección, empalmes/terminales, higiene, señales y categorías de casos especiales ya tienen cobertura; se evitan duplicaciones.
- Se detecta una brecha en Parte VI §6.10: antena GPS externa y servicio de micrófono no estaban desarrollados en M2. Se incorporan M2 §2.3.2 y §2.3.3 dentro de «2.3. Instalación de Periféricos».
- Contenido agregado: compatibilidad condicionada por modelo/revisión, ubicación y sujeción de antena, conservación del cable, compatibilidad de micrófono, uso del diagrama oficial, protección del cableado y verificación/documentación final. No se añaden pinouts ni conexiones basadas solo en colores.
- Lista de modelos con restricción de bloqueo de Parte VI no incorporada: faltan año, versión, mercado y respaldo OEM. Procedimientos invasivos de Partes IV–VI permanecen bajo bloqueo técnico.
- Validación estática de contenido y estructura en curso; revisión de figuras/tablas pendiente. QA navegador responsive no ejecutado.


### MAN-CP-MAN-SRC-CONTENT-009-VERIFY — validación estática
- Fecha: 2026-12-02. Implementación funcional: `608a40b25727747738239a4e4a6673da66c3bed8`.
- M2: título de acordeón 2.3 generalizado a «Instalación de Periféricos»; subsecciones 2.3.1 Botón de pánico, 2.3.2 Antena GPS externa y 2.3.3 Servicio de micrófono. La sección 2.4 CAN/LIN permanece intacta.
- QA estructural M2 PASS: 4 acordeones/4 paneles; 47 etiquetas div abiertas y 47 cerradas; títulos 2.3.2/2.3.3 únicos; no se alteran IDs ni assets existentes.
- QA de numeración global PASS: M1–M10 tienen H1 prefijados 1–10 y todos los títulos de acordeón comienzan con el número de su módulo. Conteos [3,4,1,4,4,7,5,3,2,5].
- Rama de trabajo verificada en `608a40b25727747738239a4e4a6673da66c3bed8`; `main` permanece en `ea538e965c6e4d250b698b8281b37019390afdb2`. No se encontró workflow push asociado al commit; Pages/Actions y QA visual real siguen sin confirmar.


### MAN-CP-MAN-UX-IMG-LOCK-001-START
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- Commit funcional/documental registrado: `e8f1162b1330e6f70cf35a282701ef20007b779b`.
- HEAD inicial verificado: `156381a1f7003c106f5e8ecc5f0c136c3a3b4daa`; checkpoint funcional previo `608a40b25727747738239a4e4a6673da66c3bed8`.
- Respaldo exacto en memoria: M7 `74e794426bb5c16a39da6c4b5facb50269df5b25`; CSS `e1efe44adac3b36d2bd9802852b71079e64ece43`. Assets confirmados: cierre `3fddedb439eec12475725e66aa8ce292cfea5b01`, apertura `1ef42c5543ada7d9be67a98716709639e3c96e12`.
- Plan UX097 actualizado antes de implementar.


### MAN-CP-MAN-UX-IMG-LOCK-001-M7
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- Commit funcional/documental registrado: `4f39e97bffb1c35e64a604a7d22df4771a5e7850`.
- M7 actualizado con dos iconos inline: cierre en §7.2.1 y apertura en la nota técnica de §7.2.2.
- El WebP combinado de Sleep Mode se conserva como referencia visual independiente.
- Solo se añadieron las dos etiquetas img; el texto técnico original permanece sin cambios.


### MAN-CP-MAN-UX-IMG-LOCK-001-CSS
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- Commit funcional/documental registrado: `94970edcb278e3c2b405515f4a3c7a834753a89c`.
- CSS añade una única clase `.remote-control-icon`: altura 24 px, ancho automático, proporción preservada, alineación vertical y fondo oscuro discreto para contraste.
- No se modifican reglas globales ni estilos de otras imágenes.


### MAN-CP-MAN-UX-IMG-LOCK-001-TASK
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- Commit funcional/documental registrado: `9f7fac8d9c80f9443b3f34e8945bde7c0d9d0052`.
- Tareas_activas_7.md actualizada: implementación estática completada; QA visual responsive pendiente.
- Pruebas estáticas PASS: dos referencias inline correctas, WebP preservado, CSS único, div balanceados e IDs únicos.


### MAN-CP-MAN-UX-IMG-LOCK-001-AUDIT
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- Commit funcional/documental registrado: `d62716f6f4b6e000b79068d3f6fcf568a1afa13c`.
- Auditoría.md registra disponibilidad de los PNG, ubicaciones, respaldos, cambios y limitación de QA visual.
- Comparación inversa sobre M7/CSS PASS; sin alteraciones fuera del alcance.


### MAN-CP-MAN-UX-IMG-LOCK-001-CLOSE
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- Commit funcional/documental registrado: `b78575863a74e4e6e35151927ba5fe90b8781d58`.
- CHANGESLOGS.md registra los archivos modificados y el resultado estático.
- Commits de la etapa: plan `e8f1162b1330e6f70cf35a282701ef20007b779b`; M7 `4f39e97bffb1c35e64a604a7d22df4771a5e7850`; CSS `94970edcb278e3c2b405515f4a3c7a834753a89c`; tareas `9f7fac8d9c80f9443b3f34e8945bde7c0d9d0052`; auditoría `d62716f6f4b6e000b79068d3f6fcf568a1afa13c`; changelog `b78575863a74e4e6e35151927ba5fe90b8781d58`.
- Estado: implementación estática cerrada; QA visual real pendiente.


### MAN-CP-MAN-SRC-CONTENT-009-MEDIA-START
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- Commit de matriz visual registrado: `5af92d496928fba5c74cf1381d03b9aff0bc66b3`.
- Artifact revisado: 15602995648 (workflow 46878861942); 202 referencias de imagen en Partes II–VI, 179 medios por nombre y 159 huellas SHA distintas.
- Se completó el cotejo visual de medios; no se publican recursos pendientes de licencia u OEM.


### MAN-CP-MAN-SRC-CONTENT-009-MEDIA-TASK
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- Commit de tareas registrado: `cffa0fb2b79603cff0012aa81c47adc873977553`.
- Tareas_activas_7.md refleja el cotejo visual II–VI y mantiene abiertos derechos/licencias, validación OEM, tablas rasterizadas y QA visual real.


### MAN-CP-MAN-SRC-CONTENT-009-MEDIA-AUDIT
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- Commit de auditoría registrado: `7bee8b917a46bbe4294d5b8256f286a98503febe`.
- Auditoría.md registra el cotejo visual de Partes II–VI, duplicados, decisiones de no publicación y pendientes OEM/derechos.


### MAN-CP-MAN-SRC-CONTENT-009-MEDIA-PLAN
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- Commit de plan registrado: `b6eb86869faf94afa4caff1534ba31a5968aa050`.
- UX098 actualizado con conteo, matriz de medios, decisiones de publicación y pendientes de MAN-SRC-CONTENT-009.


### MAN-CP-MAN-SRC-CONTENT-009-MEDIA-CLOSE
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- Commit de changelog registrado: `f6a7f024b9d9dab0c7631b533a7f9202cbd06937`.
- CHANGESLOGS.md refleja la matriz visual y la ausencia de cambios funcionales.
- Estado de MAN-SRC-CONTENT-009: cotejo visual contextual II–VI documentado; validación de derechos/OEM y tablas rasterizadas pendientes.


### MAN-CP-MAN-TASK-RECONCILIATION-001
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- Commit de reconciliación de tareas registrado: `5cd2b43cef1404a35848244f3e3c26655e33c9d0`.
- Estados de extracción/deduplicación sincronizados con el run 46878861942 SUCCESS. QA visual real permanece explícitamente pendiente en las tareas correspondientes.


### MAN-CP-MAN-TASK-RECONCILIATION-001-CHANGELOG
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- Commit de changelog registrado: `6958ebf988bc778dd183edd6efea1a22cbefaa1d`.
- Se conserva la distinción entre Actions SUCCESS, Code Review estático y QA visual pendiente.


### MAN-CP-MAN-UX-IMG-GAPS-001-PLAN
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- Commit de plan registrado: `a651bff919e35f3f37b964c3cded9beb0ae257c9`.
- Auditoría de brechas visuales completada para M1/M6/M8/M9/M10; se autoriza solo reutilizar en M6 el asset existente de herramientas plásticas, sin crear archivos nuevos.


### MAN-CP-MAN-UX-IMG-GAPS-001-M6
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- Commit M6 registrado: `3664380d8038fb174ebd91bc4fab4c02cae70315`.
- Respaldo previo M6: blob `3bdb9289348d85b46fd73d4b9b6a372ae968165e`.
- Se reutiliza `m2_prevencion_de_corto_circuito_11.png` bajo M6 §6.1; no se crea ni modifica asset y no se cambia el texto técnico.


### MAN-CP-MAN-UX-IMG-GAPS-001-INVENTORY
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- Commit del inventario actualizado: `630d70bd75a983f989c242c366bce2c7de13f475`.
- Se registra la imagen reutilizada en M6 y los candidatos/limitaciones de M1/M8/M9/M10; no se publican recursos pendientes de derechos/OEM.


### MAN-CP-MAN-UX-IMG-GAPS-001-TASK
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- Commit de tareas registrado: `8b46fe5a472beb66a1093fa8eb54eb22749d37d6`.
- M6 §6.1 integra una figura reutilizada; QA estática PASS. M1/M8/M9/M10 conservan pendientes documentados.


### MAN-CP-MAN-UX-IMG-GAPS-001-AUDIT
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- Commit de auditoría registrado: `48834101187adac9b4c974be2a9a04ec3c89e970`.
- Auditoría.md documenta M1/M6/M8/M9/M10, la reutilización M6 y los bloqueos de derechos/OEM.


### MAN-CP-MAN-UX-IMG-GAPS-001-PLAN-RESULT
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- Commit de plan registrado: `2f255051c41722d888277a22cd313aa3287eec47`.
- UX096 refleja el resultado estático de M6 y los pendientes visuales restantes.


### MAN-CP-MAN-UX-IMG-GAPS-001-CLOSE
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- Commit de changelog registrado: `e56fda87e827620da1e6e02e5932906148a12301`.
- MAN-UX-IMG-GAPS-001: auditoría inicial completada e integración segura M6 realizada; QA visual y recursos restantes pendientes.


### MAN-CP-MAN-STRUCTURE-004-STATIC
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- Commit de tareas registrado: `590b27f859f02162d964abe858855dfa486f238d`.
- M1–M10: H1 numerados, acordeones/paneles emparejados, div balanceados, IDs únicos y retorno al índice; TOC dinámico con diez grupos.
- Se deja abierta la decisión de orden M4/M5/M6 y QA de navegador; no se reordenan módulos en esta fase.


### MAN-CP-MAN-STRUCTURE-004-PLAN
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- Commit de plan registrado: `e12194b14ed9125dfd8d6585c4ad2b6abba2ec5b`.
- UX098 refleja la verificación estática global y deja documentada la decisión pendiente sobre M4/M5/M6.


### MAN-CP-MAN-STRUCTURE-004-AUDIT
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- Commit de auditoría registrado: `5776bf3ec0150f2771c77c8ff4ec88cb835a7a85`.
- Auditoría.md registra la revisión estática de M1–M10 y el punto editorial M4/M5/M6 pendiente.


### MAN-CP-MAN-STRUCTURE-004-CLOSE
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- Commit de changelog registrado: `3f49a4cf7be0cbf3903856017d2cb7d9cf811925`.
- Verificación estructural estática cerrada; reordenamiento editorial M4/M5/M6 y QA navegador permanecen pendientes.


### MAN-CP-MAN-UX-PARTV-IMG-006C-RECONCILE
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- Commit de tareas registrado: `93a7cb4688e88c05334dd89ed31a0d8ac5a08155`.
- M7 conserva WebP de secuencia y testigo de motor; PNG individuales cierre/apertura ya integrados. Actions/Pages históricos SUCCESS; QA visual actual pendiente.


### MAN-CP-MAN-UX-PARTV-IMG-006C-CHANGELOG
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- Commit de changelog registrado: `33d8eb6ed132eeab53482fe99dbf109240ed532d`.
- Se registra el cierre funcional y se mantiene QA visual como pendiente.


### MAN-CP-MAN-PRESABERES-BUSCAM-001-INTERNAL
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- Commit de tareas registrado: `265b76d65d6ac52d5e835ef134a1c9d937f444be`.
- Búsqueda interna confirma CAN genérico en fuentes I/II/PDF y ausencia de HighCam/LowCam/BUS CAM; no se cambia terminología sin fuente.


### MAN-CP-MAN-PRESABERES-BUSCAM-001-PLAN
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- Commit de plan registrado: `b769e0363e5b4456903e62ee64eb9e4dc348b610`.
- UX096 documenta ausencia de HighCam/LowCam/BUS CAM en fuentes internas y mantiene el bloqueo terminológico.


### MAN-CP-MAN-PRESABERES-BUSCAM-001-AUDIT
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- Commit de auditoría registrado: `8ee90162f2202830a0a34e1b285da512ca337d15`.
- Auditoría.md conserva la ausencia de fuentes para HighCam/LowCam/BUS CAM y la decisión de no inferir significado.


### MAN-CP-MAN-PRESABERES-BUSCAM-001-CLOSE
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- Commit de changelog registrado: `0b86de9d604974a412badd1eb7c590a0cc0783ff`.
- La tarea queda en espera de fuente oficial/contexto técnico; no se publica terminología inferida.


### MAN-CP-MAN-WARN-CLASS-002-ALT
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- Commit de tareas registrado: `fa6f41fdd3f85d99d29c26dab02ed7229085e193`.
- Revisión estática de alt: todas las etiquetas vacías corresponden a iconos decorativos de advertencia; variantes amarilla/roja distintas, sin duplicación.


### MAN-CP-MAN-WARN-CLASS-002-AUDIT
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- Commit de auditoría registrado: `2e4ce768fa61ffc107d0e930f0eb10a4f61dbd50`.
- Auditoría.md registra el conteo de alt y la distinción cromática entre iconos de advertencia.


### MAN-CP-MAN-WARN-CLASS-002-CHANGELOG
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- Commit de changelog registrado: `f72a865dce106da9812c51c02de20cafb9a6c70b`.
- Se registra el resultado estático de accesibilidad sin declarar QA de navegador.


### MAN-CP-MAN-UX-PARTV-QR-010-MARKUP-FIX
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- Commit funcional: `9377bb99421f03d5d6035aac343d96128d0ea430`.
- M7: corregido el bloque del video de identificación de líneas/Sleep Mode. Se cerró el párrafo anterior antes del reproductor, se eliminó el contenedor duplicado y se dejó una sola tarjeta de video con su texto introductorio.
- Se conserva el mismo ID de YouTube, título, dominio youtube-nocookie, carga diferida y CSS 16:9; no se modifica el contenido técnico ni los otros tres reproductores.
- Motivo: el marcado anterior contenía un div dentro de un párrafo y dos contenedores anidados de video, estructura HTML inválida que podía alterar el flujo visual.
- QA estática inicial: fragmento corregido y estructura local coherente; falta ejecutar validación integral del HTML y QA visual de navegador real. No se afirma disponibilidad ni reproducción del video.


### MAN-CP-MAN-UX-PARTV-QR-010-TASK
- Commit de registro de tareas: `d0cee00b7e03f0b242e9c026d7034fae14d598cd`.
- Tareas_activas_7.md registra la corrección de marcado del primer reproductor M7 y separa explícitamente QA estática de QA visual y disponibilidad externa.


### MAN-CP-MAN-UX-PARTV-QR-010-AUDIT
- Commit de auditoría: `c5318c4095bfb0ab904ba6daded5c13a87ea03d7`.
- Auditoría.md documenta la causa del HTML inválido, el ajuste mínimo y las verificaciones aún pendientes; no se declara QA visual ni disponibilidad externa.


### MAN-CP-MAN-UX-PARTV-QR-010-CLOSE
- Commit de changelog: `1d4c1de747204fbcf91a974b30c464406989c0c4`.
- CHANGESLOGS.md registra el ajuste puntual del marcado del reproductor M7 y conserva pendientes de validador HTML, QA visual y disponibilidad externa.
- Secuencia de commits de esta corrección: M7 `9377bb99421f03d5d6035aac343d96128d0ea430`; checkpoint `061e9d0eb1b10fa0190f5c3a6a68023a0b74c302`; tareas `d0cee00b7e03f0b242e9c026d7034fae14d598cd`; checkpoint `1827f2eb286b1921d11c22fed93ea20b6c1571db`; auditoría `c5318c4095bfb0ab904ba6daded5c13a87ea03d7`; checkpoint `a300e1997fb23ba16380a3e153e33ac963ba1190`; changelog `1d4c1de747204fbcf91a974b30c464406989c0c4`.


### MAN-CP-MAN-STRUCTURE-004-MARKUP-SWEEP
- Commit de auditoría: `4e8cbe434b2fd76c5dce32c437dbb6a24148d402`.
- Barrido estático M1–M10 posterior a la corrección M7: div balanceados en todos los módulos, anidación div dentro de p no detectada, pila de etiquetas vacía y cero IDs duplicados. Se documenta como revisión básica, no como validador HTML5.


### MAN-CP-MAN-STRUCTURE-004-MARKUP-TASK
- Commit de registro de tareas: `d220876bd19592e0cd948ff3defcb340dd31d5b8`.
- Tareas_activas_7.md incorpora el resultado del barrido estático de marcado M1–M10, distinguiendo su alcance de una validación HTML5 completa.


### MAN-CP-MAN-STRUCTURE-004-MARKUP-CLOSE
- Commit de changelog: `35c628d41723c099bda540d0caa7d192c00225fe`.
- CHANGESLOGS.md registra el barrido estático M1–M10 y sus límites de validación.
- Último commit de checkpoint de esta tanda: `872c11cdf17a40a0b58d80198fe1f7048a15d88f`; cierre de changelog: `35c628d41723c099bda540d0caa7d192c00225fe`.


### MAN-CP-MAN-UX-WARN-ICONS-001-RECONCILE
- Fecha: 2026-12-02. Inventario actual de iconos en M1–M10: 17 bloques (13 precauciones/peligros y 4 notas importantes). El recuento histórico de 12 estaba desactualizado por bloques incorporados posteriormente.
- No se cambió HTML/CSS/assets. La recomendación de conexión directa en M2 sigue pendiente de validación técnica/OEM; el icono no aprueba el procedimiento.
- Registro de tareas: `e0db44a2c5213fa46169d686cb36567f655fcd31`; auditoría: `1c320b7e24098cdfe11f4be0e2e825e0e4ce3c43`; changelog: `88595cdcafe9f7a6636f6f03f41291aec035396a`.


### MAN-CP-MAN-UX-IMG-HEIGHT-002
- Fecha: 2026-12-02. Tarea: normalización de dimensiones de imágenes editoriales.
- Commit funcional CSS: `9eb7e1c9b27c529ee2ec98513d455eb9085d17c6`.
- Commit de tareas: `6cd99cdacd97701db5187c661ad9af4b2b265579`.
- Commit de auditoría/code review: `e536e75166386696537347af876d0e63a63d74c6`.
- Commit de changelog: `2a9728287f9e8aa8e8ff150bf26fa4e3bcc491ea`.
- Implementación: variable CSS de altura editorial 260px; ancho automático y object-fit contain; retirada de reglas duplicadas de altura; warning-icon de 30px a 34px; excepciones de iconos remotos, portada y videos preservadas.
- Inventario: 116 img en M1–M10; 17 advertencias, 2 iconos remotos, 97 imágenes editoriales; sin estilos inline en las imágenes de los módulos.
- Revisión estática y diff: PASS; code review sin bloqueantes. Respaldo temporal eliminado tras comparación.
- **Pendiente:** QA visual real en desktop/tablet/móvil y comprobación de dimensiones calculadas en navegador. No declarar esta validación como completada.


### MAN-CP-MAN-SRC-011-O-COMMIT — matriz de trazabilidad sincronizada
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- Commit de matriz: `51524729d0e305ef049fa989d49911a9d170a6f6`.
- Se añadió al final de `Matriz_trazabilidad_fuentes_web.md` el estado de M1 §1.3, M2 §2.3, M3 recepción, M4 tendido/registro, M6 desmontaje/higiene y M8 fallas/reclamos.
- La actualización preserva el historial y distingue cobertura editorial de validación OEM/técnica. No modifica HTML/CSS/JS/assets.
- Auditoría: `d7d25f13b0faaa7160103a26fb714a9dfce9ca51`; tarea: `74a0640220c09fb91a0dadfebb3faaacb967f2c8`; changelog: `28285198a96cbb15f8a75fe82497edb10554239d`.
- Revisión documental: sin incidencias bloqueantes detectadas. Pendientes: cotejo editorial global y QA visual/navegación real; las tareas OEM/P0 permanecen bloqueadas.
- Siguiente: continuar con una tarea independiente que no requiera validar procedimientos eléctricos ni fuentes OEM.


### MAN-CP-MAN-UX-STRUCTURE-004-RESOLUTION — 2026-12-02
- Rama: `redesign/manual-ux-2026-11-30`; base protegida: `main` (sin modificaciones).
- Se revisan títulos y dependencias M1–M10, `index.html` y `assets/js/navigation.js`.
- Decisión: mantener numeración/rutas M1–M10; M3 ya cubre preparación inicial antes de M4, M5 amplía herramientas y seguridad, M7 enlaza a M9, glosario al final en M10.
- No se modifican archivos funcionales; se evita una migración no justificada que pueda romper anchors, URLs y TOC.
- Plan UX099 creado: `documentos/gestion/Plan_implementacion_UX099.md`.
- Commits: plan `5b0938cfc0e981a58e3bb4f3dc74c4d46e5e5a31`; auditoría `b454765683855f4ec826db0307020a29e072b5fa`; tareas `5ca2a173092161be7d5e2307b7d563105309285f`; changelog `c055d365ddd05c73a28e6dd61934a71edf5bee66`.
- Pendiente: QA navegador real de TOC, deep links, sidebar, teclado y responsive. Siguiente: continuar tarea editorial/UX independiente sin dependencia OEM.

### MAN-CP-MAN-UX-IMG-FLOW-003-SEMANTIC-START
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- HEAD de inicio verificado: 53efb70b84abcbf6752d30ed5211082b1bd90e5a; checkpoint previo: cierre documental UX099.
- Auditoría DOM M1–M10 completada: 97 figuras; 14 hijas directas de .text-block, 6 anidadas y 77 fuera de esos bloques.
- Hallazgo delimitado: figura del multímetro M5 seguida de leyenda en cursiva; se prepara una guarda para mantenerla en bloque.
- No se modifica main; la fase inicia con auditoría y respaldo de image-layout.js antes de la corrección.


### MAN-CP-MAN-UX-IMG-FLOW-003-IMPLEMENT
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- Se implementó la guarda de leyenda adyacente en image-layout.js; el blob de respaldo exacto es d645db8af11fbcfd521971dc37901199414f2400.
- node --check PASS; harness DOM 6/6 PASS; Code Review estático sin bloqueantes.
- El commit funcional/documental de esta etapa se registrará en el checkpoint de cierre inmediato. QA visual real permanece pendiente.


### MAN-CP-MAN-UX-IMG-FLOW-003-CLOSE-STATIC
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- Commit de implementación y registros: 2cbc8ff9e36792e8918b472fd704f503488e0057.
- Commit de auditoría/plan/inicio: a06f7e3f1f0e38d8fb7ea130b61384ba73f484e1.
- Respaldo exacto de image-layout.js: d645db8af11fbcfd521971dc37901199414f2400; blob actualizado: 9311e0f5d4d6156f657e3ea37c4c2851633a1423.
- Diff confirmado: cuatro líneas añadidas y una condición ampliada; sin otras eliminaciones ni archivos funcionales modificados.
- node --check PASS; harness DOM 6/6 PASS. Code Review estático: 0 blocking, 0 non-blocking.
- Estado: corrección semántica implementada; QA visual real desktop/tablet/móvil pendiente. La tarea MAN-UX-IMG-FLOW-003 no se marca cerrada hasta validar figura y leyenda en navegador.


### MAN-CP-MAN-UX100-RECOVERY-AND-VISUAL
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- Corrección de integridad Git: el checkpoint 9c0a7ce7b0d922f253692e82bd1f93e62b157e38 se creó sobre un árbol base anterior y no arrastró los cambios del commit 2cbc8ff9e36792e8918b472fd704f503488e0057. Se detectó al verificar los archivos en HEAD; se reaplican ahora sobre el árbol vigente y se vuelve a comprobar la rama.
- Se conserva respaldo exacto de image-layout.js: d645db8af11fbcfd521971dc37901199414f2400.
- Mockup WeasyPrint escritorio/móvil: asociación figura/leyenda PASS; no equivale a QA de navegador. Chromium headless no terminó por timeout/errores zygote/DBus.
- Revisión estática MAN-UX-NAV-INDEX-001: sidebar desktop/drawer móvil y comportamiento ARIA/teclado consistentes; M3 tiene un solo acordeón y 11 encabezados indexables.
- No se modifica main. La aceptación visual real permanece pendiente.


### MAN-CP-MAN-UX100-RESTORE-CLOSE
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- Commit que restaura el cambio y todos sus registros sobre el árbol vigente: 8bd1b4b9ba882d31e1d64487521754d4b0d5c92e.
- Árbol resultante verificado: 507f137cdb02d9317b20d229ba0f4be42b3c6548.
- Confirmado en HEAD: image-layout.js contiene la guarda de leyenda; Auditoría.md, CHANGESLOGS.md, Plan_implementacion_UX100.md y Tareas_activas_8.md contienen los registros UX100.
- El commit previo 9c0a7ce7b0d922f253692e82bd1f93e62b157e38 conservó solo el checkpoint porque se usó un árbol base antiguo; la incidencia se corrigió en 8bd1b4b9ba882d31e1d64487521754d4b0d5c92e.
- Estado de MAN-UX-IMG-FLOW-003: corrección y pruebas estáticas completadas; QA visual real pendiente. No cerrar hasta disponer de navegador autorizado.


### MAN-CP-MAN-UX-EDITORIAL-001-START
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. HEAD base verificado: 6932075972104eb914a540908e0dc6078c4e1542.
- Se registran como requisitos técnicos permanentes la auditoría de redundancias, títulos breves/específicos, mockup por módulo, integración contextual de imágenes, formularios con excepción de altura, infografías legibles y alt text descriptivo sin frases genéricas de referencia visual.
- Auditoría piloto M3 completada estáticamente: 3 recursos de formulario/orden a cotejar visualmente; dos encabezados de galería genéricos en 3.1.6; altura editorial global 260px sin excepción efectiva de formulario.
- No se modificó HTML/CSS/assets. No se decide eliminar imágenes hasta comparar visualmente brillo, contenido y propósito.
- Próxima fase: mockup editorial M3 y cotejo visual de formularios/ubicación de imágenes; después extender por módulos M1–M10.


### MAN-CP-MAN-UX-EDITORIAL-001-STRUCTURE-SWEEP
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Commit base: bfefbc2f126599ce1cee689ebbe87aabd5dc586b.
- Requisitos editoriales permanentes registrados en MAN-UX-EDITORIAL-001 y Plan UX101.
- Barrido estático M1–M10 completado: encabezados/IMG por módulo = M1 12/1, M2 13/18, M3 29/33, M4 13/16, M5 18/32, M6 7/2, M7 22/12, M8 9/1, M9 4/1, M10 4/0.
- Filtro de títulos detecta los encabezados «Referencias visuales…» de M3. src repetidos en M2/M3/M5 son iconos de advertencia, no duplicados de contenido.
- Duplicados visuales entre archivos distintos, brillo/contraste y mockups por módulo no se consideran validados.
- Siguiente: cotejo visual de formularios M3, mapa de imagen→paso y mockup M3 desktop/móvil; luego mockups M1–M10.



### MAN-CP-MAN-UX-EDITORIAL-001-M3-HTML
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- Implementación HTML confirmada en commit e19e7ed3174021e52a2df11cabbea57ae3e3c857.
- M3 §3.1.6: se eliminaron los dos encabezados genéricos de galería; se reordenaron los pasos de identificación, preparación y encendido y se integraron las imágenes originales junto a las instrucciones relacionadas.
- Respaldo HTML exacto previo: e824064f4badf9eecc31262de9cd7dac9ba65631. No se eliminaron ni sustituyeron archivos de imagen.
- Siguiente: aplicar excepción CSS responsive para el formulario y la infografía de recepción; actualizar registros y pruebas.



### MAN-CP-MAN-UX-EDITORIAL-001-M3-CSS
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- CSS responsive confirmado en commit 3ef49f55aef6b2a8b406e0a40215a9c45376156a.
- Se crean excepciones semánticas de altura para el formato de orden de trabajo y la infografía de recepción; en móvil se permite altura natural y ajuste al ancho disponible.
- Se define tamaño propio para las imágenes del paso de inspección; las reglas globales de 260px permanecen sin alteración para el resto del manual.
- Respaldo CSS previo: fc9239b2db78ca46db9d46d9a6ac29a4cc6cdc99. Siguiente: pruebas estructurales, comparación inversa y Code Review; después registrar resultados y mockup.



### MAN-CP-MAN-UX-EDITORIAL-001-M3-MOCKUP
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- Mockup responsive creado: documentos/gestion/mockups/mockup_editorial_m3.html; commit 6e71da913c8942667ee70f0610ef6ed28e404409.
- Incluye vista de recepción, identificación, preparación, encendido y formato de orden de trabajo; CSS adapta el flujo a escritorio y móvil.
- Es una maqueta HTML con recursos reales del repositorio; su existencia no equivale a captura ni QA en navegador real.
- Siguiente: registrar pruebas estáticas, resultados del Code Review y estado de validación visual.



### MAN-CP-MAN-UX-EDITORIAL-001-M3-IMPLEMENTATION-LOG
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- Registro de implementación M3 añadido a documentos/gestion/Tareas_activas_9.md; commit 45c38667ddcab2ffab76260e9ed17a3a23775650.
- Estado de M3 §3.1.6: HTML/CSS implementados y mockup creado; verificación estática PASS. QA navegador real y comparación visual de formularios pendientes.
- Respaldos exactos: HTML e824064f4badf9eecc31262de9cd7dac9ba65631; CSS fc9239b2db78ca46db9d46d9a6ac29a4cc6cdc99.



### MAN-CP-MAN-UX-EDITORIAL-001-M3-AUDIT
- Fecha: 2026-12-02. Auditoría posterior de M3 §3.1.6 registrada en Auditoría.md; commit dba80e30f855dddac35cbbe01aada16111709cfd.
- Pruebas estáticas: div 60/60; IDs duplicados 0; imágenes sin alt 0; recursos visuales de preparación/encendido conservados.
- Pendiente: inspección visual real de formularios, brillo/contraste y validación en navegador.



### MAN-CP-MAN-UX-EDITORIAL-001-M3-CHANGELOG
- Fecha: 2026-12-02. Changelog M3 actualizado en documentos/gestion/CHANGESLOGS.md; commit 30b66c258941b9d3f3880c077f8cd65f7e3aebd2.
- Se documentan archivos funcionales, alcance, respaldos, pruebas estáticas y limitaciones de QA.



### MAN-CP-MAN-UX-EDITORIAL-001-M3-FORMS
- Fecha: 2026-12-02. Se añadieron clases semánticas `.img-formulario-orden` a los dos documentos de §3.1.2; commit fb30dfa109b3b3fa63f904aff5dc5f19fe1de1d9.
- Los dos formularios se conservan por separado: uno es ejemplo de orden y otro identifica el formulario Tracklink. No se consideran duplicados sin cotejo visual.
- Respaldo HTML previo: bfc001597ab256593d96d748380e3b20930dd841. CSS con excepción responsive compartida se aplica en la siguiente etapa.



### MAN-CP-MAN-UX-EDITORIAL-001-M3-FORMS-CSS
- Fecha: 2026-12-02. Excepción CSS aplicada a formularios de §3.1.2; commit 57ba7f2468e7d1158df08c8a436cb9e38a28eb60.
- Los formularios de ejemplo y Tracklink usan altura natural, ancho máximo de 760px y no limitan su altura en móvil. Se mantiene la regla global para imágenes no documentales.
- Respaldo CSS previo: 5c2e03b53b3186175cadb6cfb100d28478f15a9b.



### MAN-CP-MAN-UX-EDITORIAL-001-M3-FORMS-LOG
- Fecha: 2026-12-02. Registro de las dos excepciones de formularios M3 añadido a documentos/gestion/Tareas_activas_9.md; commit 68a634db77fa4e004313a609df3a6808e3569dbe.
- Se mantiene pendiente la comparación visual para decidir si los dos documentos son redundantes o complementarios.



### MAN-CP-MAN-UX-EDITORIAL-001-M3-FORMS-AUDIT
- Fecha: 2026-12-02. Auditoría de los dos formularios de §3.1.2 registrada en Auditoría.md; commit 1e19b55a0c71b12ca22bc0dd042f1af8af1556ba.
- Se confirma diferencia funcional por los textos alternativos, pero no identidad visual. Se conservan los dos archivos.



### MAN-CP-MAN-UX-EDITORIAL-001-M3-FORMS-CHANGELOG
- Fecha: 2026-12-02. Changelog de los formularios M3 actualizado; commit d51d4410394e09b9b893221f6ee3b670fd11dc15.
- Se registran archivos, reglas responsive, respaldos y la limitación de comparación visual.



### MAN-CP-MAN-UX-EDITORIAL-001-M3-STATIC-REVIEW
- Fecha: 2026-12-02. Plan UX101 actualizado con el resultado de la implementación M3; commit 69222855431ab9c7f14760bed5e3131bf52d0a9f.
- Verificación final de rama: HEAD anterior al commit documental 7f1ea6e280a32a8f8fce8b3613a190189c4580f9; main permanece en 9371492ebe968f9b4f6913d1d6f5e319c5e063e9.
- Diff funcional/documental desde el inicio de esta iteración: modulos/modulo3.html, assets/css/style.css, mockup M3, auditoría, changelog, tareas activas y checkpoint.
- QA estática: div 60/60, IDs duplicados 0, encabezados genéricos ausentes en §3.1.6, formularios con clases específicas, mockup presente.
- Code Review estático preliminar: sin bloqueantes detectados en el alcance modificado. Pendiente parser HTML5, navegador real, inspección de imágenes y contraste.
- Workflow Actions no devolvió ejecuciones asociadas al último commit consultado; no se reporta CI como PASS.
- Siguiente: auditoría granular de M3 restante y mockup del siguiente módulo según prioridades vigentes.



### MAN-CP-MAN-UX-EDITORIAL-001-M1-AUDIT
- Fecha: 2026-12-02. Auditoría piloto M1 registrada en Auditoría.md; commit b235b531be259c2516ada2c9e91da6623e8f934b.
- Hallazgo delimitado: H1 «1. Introducción» seguido por H2 redundante «Introducción» en #m1-introduccion. Se conservará el ID y el vínculo aria-labelledby.
- La única imagen es un icono de advertencia decorativo; no se clasifica como recurso editorial duplicado.



### MAN-CP-MAN-UX-EDITORIAL-001-M1-HEADING
- Fecha: 2026-12-02. M1 #m1-introduccion-titulo actualizado a «Propósito del manual»; commit 5345edbc8c848988c9ddea78518e493a9a6dfeb3.
- Respaldo exacto previo: 5beacc69ea5b95b3ecdf711072b02d26f83d2f7d. Se conserva el ID del H2, el H1 «1. Introducción», el contenedor #m1-introduccion y su vínculo aria-labelledby.
- Cambio limitado al texto del encabezado; párrafos, imágenes, anchors y navegación permanecen intactos.



### MAN-CP-MAN-UX-EDITORIAL-001-M1-TASK
- Fecha: 2026-12-02. Resultado de M1 registrado en documentos/gestion/Tareas_activas_9.md; commit 1aecb8451dc715e651c99a43ebbd8a88d4b4621b.
- M1: redundancia del título inicial corregida. Mockup responsive y auditoría completa del módulo pendientes.



### MAN-CP-MAN-UX-EDITORIAL-001-M1-CHANGELOG
- Fecha: 2026-12-02. Corrección M1 registrada en CHANGESLOGS.md; commit 5f45270e6db95f01cc8b2d8beee2759d3d43b21a.
- QA: título redundante sustituido; H1/H2 IDs y relación ARIA conservados.



### MAN-CP-MAN-UX-EDITORIAL-001-M1-MOCKUP
- Fecha: 2026-12-02. Mockup responsive M1 creado en documentos/gestion/mockups/mockup_editorial_m1.html; commit 093fb66bf2d36169ef6b6b869c69917e0a06c47a.
- La maqueta muestra la jerarquía H1 «1. Introducción» y H2 «Propósito del manual» con adaptación móvil. Es una maqueta HTML, no evidencia de QA de navegador.



### MAN-CP-MAN-UX-EDITORIAL-001-M2-SWEEP
- Fecha: 2026-12-02. Barrido estructural M2 registrado en Auditoría.md; commit 191390e98761cef18f1eabe3c7c0e60669edc6f1.
- 13 encabezados/18 imágenes; sin títulos duplicados detectados por filtro; tres alt vacíos son iconos decorativos warning_icon1.png.
- Sin cambios de código; requiere auditoría semántica por secciones.



### MAN-CP-MAN-UX-EDITORIAL-001-M1-M2-CONTINUITY
- Fecha: 2026-12-02. Continuidad M1/M2 registrada en documentos/gestion/Tareas_activas_9.md; commit f80bbe3e0d7f0a5f54cb938ceb3a5d3bc3bbeb77.
- M1: mockup responsive presente; título redundante corregido.
- M2: auditoría estructural completada sin cambios de código; tres alt vacíos corresponden a iconos decorativos.



### MAN-CP-MAN-UX-EDITORIAL-001-M1-M2-CHANGELOG
- Fecha: 2026-12-02. Changelog de continuidad M1/M2 actualizado; commit dd6f1769376f56bef3704967e0f93899b8612d71.
- Se documentan la corrección de M1, su mockup y la auditoría estructural M2.



### MAN-CP-MAN-UX-EDITORIAL-001-M3-M4-AUDIT
- Fecha: 2026-12-02. Auditoría estructural M3/M4 actualizada; commit bb5b87e2c53751662a1885c5ef6b2943d6fd22b8.
- M3: 29 encabezados/33 imágenes; tres alt vacíos son warning icons decorativos; no quedan títulos de galería.
- M4: 13 encabezados/16 imágenes; un H2 duplica el título del acordeón 4.3; alt vacío es icono decorativo. Respaldo M4: ffe8b205e182ba7f759c81cc07193dc43b168252.



### MAN-CP-MAN-UX-EDITORIAL-001-M4-FINDING-CORRECTION
- Fecha: 2026-12-02. Se precisó el hallazgo M4 §4.3: la frase repetida está en texto plano, no en un H2; commit 4a97373c3ebfd8d51d37422526593df74da651eb.



### MAN-CP-MAN-UX-EDITORIAL-001-M4-REDUNDANCY
- Fecha: 2026-12-02. En M4 §4.3 se retiró la frase repetida «Uso de Terminales Remachables» del comienzo del texto y se estructuró el párrafo introductorio con etiqueta <p>; commit 59b27cb4c9ed8df26bcab13aa68496a489beaa61.
- Se conserva el título del acordeón y el contenido explicativo completo. Respaldo HTML previo: ffe8b205e182ba7f759c81cc07193dc43b168252.



### MAN-CP-MAN-UX-EDITORIAL-001-M4-MOCKUP
- Fecha: 2026-12-02. Mockup responsive M4 creado en documentos/gestion/mockups/mockup_editorial_m4.html; commit d5b9b615a38c1d4a81af61396d528387c8db9939.
- Incluye ensamble, empalme/encintado, terminales remachables y verificación posterior. Los recursos referenciados pertenecen al repositorio; la maqueta no sustituye QA de navegador.


### MAN-CP-MAN-UX-EDITORIAL-001-M4-RECORD-Tareas_activas_9.md
- Fecha: 2026-12-02. Registro de M4 actualizado en documentos/gestion/Tareas_activas_9.md; commit 615e0bd7de4cd376bf27415b2a54e315c4d38aed.


### MAN-CP-MAN-UX-EDITORIAL-001-M4-RECORD-CHANGESLOGS.md
- Fecha: 2026-12-02. Registro de M4 actualizado en documentos/gestion/CHANGESLOGS.md; commit 5b958e9aee502c7155fb93d2ad7d68b30c8d4008.


### MAN-CP-MAN-UX-EDITORIAL-001-M4-RECORD-Auditoría.md
- Fecha: 2026-12-02. Registro de M4 actualizado en documentos/gestion/Auditoría.md; commit fd5e231bbb6ac4cdd69eb86258568d03309c8420.



### MAN-CP-MAN-UX-EDITORIAL-001-M5-AUDIT
- Fecha: 2026-12-02. Auditoría estructural M5 registrada en Auditoría.md; commit f3b11079ddbb09f5af874f0df7726c0f1ad2b24f.
- 18 encabezados/32 imágenes; títulos «Uso correcto»/«Precauciones» son patrón repetido por herramienta; cinco alt vacíos son iconos decorativos; sin títulos de galería detectados.



### MAN-CP-MAN-UX-EDITORIAL-001-M5-MOCKUP
- Fecha: 2026-12-02. Mockup responsive M5 creado en documentos/gestion/mockups/mockup_editorial_m5.html; commit 60bf90965917a8b7ac742ac67d3b63d244391c60.
- Incluye tarjetas de herramientas y bloques de seguridad con imágenes asociadas; estructura de dos columnas en escritorio y una en móvil. No equivale a QA real de navegador.



### MAN-CP-MAN-UX-EDITORIAL-001-M6-AUDIT
- Fecha: 2026-12-02. Auditoría M6 registrada; commit be62ad300acd8fdbb693458dad04a583d3245ead.
- 7 encabezados/2 imágenes; sin títulos duplicados ni galerías genéricas; alt vacío corresponde a icono decorativo en precaución.



### MAN-CP-MAN-UX-EDITORIAL-001-M6-MOCKUP
- Fecha: 2026-12-02. Mockup responsive M6 creado en documentos/gestion/mockups/mockup_editorial_m6.html; commit 1dd10efd3e9ed39e2578132d45724127ead2d25b.
- Se diferencian desmontaje, desinstalación y reactivación; la advertencia de intervención eléctrica queda destacada. No equivale a QA navegador.



### MAN-CP-MAN-UX-EDITORIAL-001-M7-AUDIT
- Fecha: 2026-12-02. Auditoría M7 registrada; commit 21508b71b25bccc41639426a0db910d9864d7b5a.
- 22 encabezados/12 imágenes; sin títulos duplicados; un icono decorativo sin alt.
- Candidato de similitud pendiente: m7_sleep_mode_locks.png / .webp. No se borran ni reemplazan.



### MAN-CP-MAN-UX-EDITORIAL-001-M7-MOCKUP
- Fecha: 2026-12-02. Mockup responsive M7 creado en documentos/gestion/mockups/mockup_editorial_m7.html; commit 51fbfbf374b47451244610cc98be1dd4bce172ce.
- Incluye estructura para relé, identificación de señales, videos de apoyo y condiciones de parada. Candidato PNG/WEBP queda pendiente de inspección; mockup no declara equivalencia visual ni QA navegador.



### MAN-CP-MAN-UX-EDITORIAL-001-M4-M7-TASK-LOG
- Fecha: 2026-12-02. Avances M4–M7 registrados en documentos/gestion/Tareas_activas_9.md; commit eadd26e1d68e8a1dd24cbb17c3ecefcd71fc33b9.
- M4: corrección y mockup; M5–M7: auditoría estructural y mockups creados.
- Pendiente: validación visual en navegador, comparación de binarios de imágenes y completar auditoría de M8–M10.



### MAN-CP-MAN-UX-EDITORIAL-001-M4-M7-CHANGELOG
- Fecha: 2026-12-02. Changelog M4–M7 actualizado; commit d16d544da5452aa7d9a40d5872462585807fec0d.
- Se registran corrección M4, mockups M4–M7 y auditorías estructurales; comparación de imágenes y QA navegador pendientes.



### MAN-CP-MAN-UX-EDITORIAL-001-M8-M10-AUDIT
- Fecha: 2026-12-02. Auditoría M8–M10 registrada; commit cf63499126ebe9970d710f57b2d876aa767ad70d.
- M8: 9 encabezados/1 imagen; icono decorativo.
- M9: 4 encabezados/1 imagen; icono decorativo; «Caso 1» parece incompleto, pendiente de confirmar.
- M10: 4 encabezados/0 imágenes; detectados dos H3 redundantes con títulos de acordeón (glosario y control documental).



### MAN-CP-MAN-UX-EDITORIAL-001-M10-HEADINGS
- Fecha: 2026-12-02. Retirados dos H3 redundantes en M10: «10.4.1. Términos y Conceptos Claves» y «10.5.1. Control documental»; commit 2414e78782f7663cfee386356fd4d883591958d6.
- Se conservan los títulos de acordeón, definiciones, tabla y contenido. Los H3 no tenían ID ni referencias internas.
- Respaldo HTML previo: 99aef2dfa1fc4fa4e4fea3572b813354b007e3dd.


### MAN-CP-MAN-UX-EDITORIAL-001-8-MOCKUP
- Fecha: 2026-12-02. Mockup responsive creado en documentos/gestion/mockups/mockup_editorial_m8.html; commit d6e440aeaf4263618f961023e57a3f66a35a0726. Maqueta estructural para escritorio/móvil; QA navegador pendiente.


### MAN-CP-MAN-UX-EDITORIAL-001-9-MOCKUP
- Fecha: 2026-12-02. Mockup responsive creado en documentos/gestion/mockups/mockup_editorial_m9.html; commit 3349242a6c2600c82e0c5cd76aef285fb17ea724. Maqueta estructural para escritorio/móvil; QA navegador pendiente.


### MAN-CP-MAN-UX-EDITORIAL-001-10-MOCKUP
- Fecha: 2026-12-02. Mockup responsive creado en documentos/gestion/mockups/mockup_editorial_m10.html; commit 0bc91b879bf66aadec482fdd6a3e7f6d422d4d7e. Maqueta estructural para escritorio/móvil; QA navegador pendiente.


### MAN-CP-MAN-UX-EDITORIAL-001-RECORD-Tareas_activas_9.md
- Fecha: 2026-12-02. Registro de la primera pasada M1–M10 actualizado en documentos/gestion/Tareas_activas_9.md; commit d9209b82b4e44a173e4d7b52e15a215eced342be.


### MAN-CP-MAN-UX-EDITORIAL-001-RECORD-CHANGESLOGS.md
- Fecha: 2026-12-02. Registro de la primera pasada M1–M10 actualizado en documentos/gestion/CHANGESLOGS.md; commit 56ef006dfc140aa81c502ef7670916edb0b1607a.


### MAN-CP-MAN-UX-EDITORIAL-001-RECORD-Auditoría.md
- Fecha: 2026-12-02. Registro de la primera pasada M1–M10 actualizado en documentos/gestion/Auditoría.md; commit dac7633912e14522b656297338e3bcb0656e37c9.


### MAN-CP-MAN-UX-EDITORIAL-001-M2-MOCKUP
- Fecha: 2026-12-02. Mockup responsive M2 creado en documentos/gestion/mockups/mockup_editorial_m2.html; commit 8eb874c5a733e7a70cd449108154b914874187a5. Maqueta de escritorio/móvil para modelos GPS, etiquetas, periféricos y redes CAN/LIN; QA navegador pendiente.


### MAN-CP-MAN-UX-EDITORIAL-001-M2-MOCKUP-RECORD
- Fecha: 2026-12-02. Mockup M2 registrado en documentos/gestion/Tareas_activas_9.md; commit ad7414f3bda27b32cd08abc1798d85ba45df6f52.


### MAN-CP-MAN-UX-EDITORIAL-001-M2-MOCKUP-RECORD
- Fecha: 2026-12-02. Mockup M2 registrado en documentos/gestion/CHANGESLOGS.md; commit 848c7280f237fe37262eb521f60976d8434a78f0.


### MAN-CP-MAN-UX-EDITORIAL-001-ASSET-AUDIT
- Fecha: 2026-12-02. Auditoría transversal de imágenes M1–M10 registrada en Auditoría.md; commit 88ffe9a319fd5814e5ab3819e20d1c63c86494ec.
- 99 usos/98 rutas únicas; reutilización intermodular de m2_prevencion_de_corto_circuito_11.png; candidato PNG/WEBP en M7 pendiente de cotejo binario. Conector no soporta descarga binaria, por lo que no se afirma igualdad ni diferencia visual.
- Se identificó cascada CSS con reglas de imagen históricas solapadas; consolidación queda condicionada a pruebas de regresión en navegador.


### MAN-CP-MAN-UX-EDITORIAL-001-ASSET-LOG-Tareas_activas_9.md
- Fecha: 2026-12-02. Auditoría transversal registrada en documentos/gestion/Tareas_activas_9.md; commit 3c2529f541b158803e208a203097c2b6fbf8df4e.


### MAN-CP-MAN-UX-EDITORIAL-001-ASSET-LOG-CHANGESLOGS.md
- Fecha: 2026-12-02. Auditoría transversal registrada en documentos/gestion/CHANGESLOGS.md; commit c9c560e97336302b51bfc1ef5bf26e3670791e78.


### MAN-CP-MAN-UX-EDITORIAL-001-QA-MATRIX
- Fecha: 2026-12-02. Creada matriz de QA visual responsive en documentos/gestion/Plan_QA_visual_UX101.md; commit 923aff4b4808e1f35c9b392997662c0e53b811d5.
- Viewports definidos: 360×800, 390×844, 768×1024 y 1366×768. Todos los casos figuran como pendientes; no se atribuye ejecución inexistente.


### MAN-CP-MAN-UX-EDITORIAL-001-M3-MAP-AUDIT
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. HEAD verificado antes del commit: 8bfc98b5ab1c56e4f8b61c8dfe436a4aba141ae5.
- Se completa auditoría de asociación imagen→paso M3: 33 referencias IMG, 31 informativas con alt y dos iconos decorativos; §3.1.6 contiene 14 imágenes.
- Hallazgos registrados en Auditoría.md: M3-EDT-IMG-01/02 P1 (secuencia y agrupación), IMG-03/04 P2 (mockup parcial y cascada CSS solapada), IMG-05 P0 (contenido eléctrico bloqueado por revisión OEM/técnica).
- No se modifican HTML, CSS, texto técnico ni recursos; no se dispone de binarios para comparación visual. QA navegador pendiente.
- Commit documental de auditoría: 480592fb34fecd4fcb32bf8988b30029b7bb196a.
- Siguiente: ampliar el mockup M3 para cubrir §3.1.6–§3.1.9; mantener bloqueadas las modificaciones del contenido eléctrico.


### MAN-CP-MAN-UX-EDITORIAL-001-M3-MAP-AUDIT-VERIFY
- Corrección de conteo: §3.1.7–§3.1.9 contiene siete imágenes (4 interiores, 2 exteriores y 1 de comunicación), no cinco.
- Commit de auditoría documental confirmado: 480592fb34fecd4fcb32bf8988b30029b7bb196a.


### MAN-CP-MAN-UX-EDITORIAL-001-M3-IMG-COUNT-CORRECTION
- Revisión individual de etiquetas IMG: 33 referencias totales = 30 imágenes informativas con alt + 3 iconos decorativos de advertencia sin alt. Se corrige el conteo previo de dos iconos.
- Corrección de inventario §3.1.7–§3.1.9: siete imágenes (4 interiores, 2 exteriores, 1 comunicación).
- Commits documentales: auditoría 480592fb34fecd4fcb32bf8988b30029b7bb196a; corrección inventario 4d1e358d45f8b6438cdf431c2953582baa1f5a26.


### MAN-CP-MAN-UX-EDITORIAL-001-M3-MOCKUP-FULL
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Base: HEAD 4a2cba64b4d41f265732c1ad05ca78f753560f9c.
- Mockup M3 ampliado a cobertura §3.1.1–§3.1.9, con 30 imágenes informativas ya referenciadas por el módulo; tres iconos decorativos no se reproducen.
- La infografía de identidad se presenta después de su instrucción. Formularios e infografías conservan proporción; CSS de maqueta dispone dos columnas desktop y una móvil.
- Pruebas estáticas: 30 IMG, 0 alt ausentes, 0 IDs duplicados. No se ejecuta navegador real; no se altera el módulo productivo ni se validan instrucciones eléctricas.
- Commit: pendiente de confirmación. Siguiente: auditoría semántica por sección M3 y QA visual en navegador autorizado.


### MAN-CP-MAN-UX-EDITORIAL-001-M3-MOCKUP-AND-SEMANTIC-AUDIT
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Base HEAD: 74511506d202228b6a1a840783850e4918aaa1f0.
- Mockup M3 completo §3.1.1–§3.1.9; verificación de recursos: 30/30 imágenes informativas, 0 faltantes/extras/duplicadas, 0 alt ausentes, 0 IDs duplicados.
- Auditoría semántica: sin títulos duplicados exactos; §3.1.5 y §3.1.7 son complementarios. Se registran hallazgos P1 en §3.1.7–§3.1.9 y P2 en el encabezado «Aspectos a considerar».
- Próxima implementación: correcciones editoriales estructurales limitadas a §3.1.7–§3.1.9 y mover infografía de identidad después de la lista. No editar contenido eléctrico §3.1.6 sin aprobación OEM/técnica.
- QA de navegador pendiente. Commit de mockup: 74511506d202228b6a1a840783850e4918aaa1f0.


### MAN-CP-MAN-UX-EDITORIAL-001-M3-IMPLEMENTATION
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. HEAD previo: c9a1a4878b7c07a5129b21e90209e750091a40b1.
- Respaldo exacto de modulo3.html: blob 7e3794e80d4183348fe5fd1e4c972df34048f8aa (respaldo no versionado).
- Cambios: asociación de imagen de identidad tras su lista; estructura semántica §3.1.7; consolidación de viñeta repetida §3.1.8; división de informe/contacto/firma §3.1.9; nuevo H2 3.1.10.
- Validación estática PASS: 33 imágenes/rutas conservadas; 0 IDs duplicados; 0 alt ausentes nuevos; divs balanceados; errata y viñeta redundante eliminadas. CSS/JS/assets sin cambios.
- Contenido eléctrico §3.1.6 sin modificar. QA de navegador pendiente. Commit: pendiente de confirmación.


### MAN-CP-MAN-UX-EDITORIAL-001-M3-REVIEW
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Commit funcional M3: 244f284ef90d9fda7098dc283716a584a0ec12bb.
- Code Review estático favorable; nuevo H2 3.1.10 con ID/data-toc-label, compatible con navigation.js. Imágenes/rutas preservadas, IDs únicos, divs balanceados.
- GitHub Actions no reportó runs para push y no hay status checks publicados; no se declara prueba CI ni QA navegador.
- M3 queda implementado en la pasada editorial estática. Pendiente QA visual real, cotejo binario de imágenes y revisión técnica/OEM del contenido eléctrico §3.1.6.
- Próxima etapa UX101: auditoría semántica de M1 y M2.


### MAN-CP-MAN-UX-EDITORIAL-001-M1-M2-AUDIT
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. Base HEAD: 9ecb6806193367aed09797b7dc740322a7ce80ee.
- M1: 11 headings de contenido, 1 IMG informativa con alt, sin IDs ni títulos duplicados. Hallazgo menor «Configuración via SMS» sin tilde.
- M2: 12 headings de contenido, 18 IMG con alt, sin IDs ni títulos duplicados. Hallazgos de redundancia textual y jerarquía semántica en unidades en uso/instalación estándar.
- No se modificó código ni contenido técnico. Próximo: respaldo exacto y corrección editorial delimitada M1/M2; mantener bloqueos OEM/técnicos.


### MAN-CP-MAN-UX-EDITORIAL-001-M1-M2-IMPLEMENTATION
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. HEAD previo: 9e6a47161b430a9ffd7f305ec0e0e31735f7a496.
- Respaldos exactos no versionados: M1 c0974159592674506539841a475bac6cd102e96e; M2 73e90b006127151dcbbc1a5b446dd9292b08c7ec.
- M1: título SMS corregido; comandos y texto técnico preservados.
- M2: redundancia verbal eliminada; capitalización y jerarquía H2/H3/H4 corregidas para unidades activas, GV300, modelos y configuración estándar de 2.3.1.
- Validación estática: imágenes/rutas e IDs preservados; número de headings sin cambios. No se modifican pinouts, voltajes, conexiones ni procedimientos eléctricos.
- QA navegador pendiente. Commit: pendiente de confirmación.


### MAN-CP-MAN-UX-EDITORIAL-001-M1-M2-REVIEW
- Fecha: 2026-12-02. Commit funcional: 8097878ffb145fdaa242578e0456887f5a8e5273.
- Code Review estático favorable; M2 conserva jerarquía H2/H3/H4 consistente y M1 título SMS corregido. Imágenes/rutas/IDs preservados.
- No hubo runs de GitHub Actions ni status checks publicados; QA navegador pendiente. No se modificó contenido técnico.
- Próxima etapa: auditoría semántica M4–M7 y revisión de mockups existentes.


### MAN-CP-MAN-UX-EDITORIAL-001-M4-M7-SESSION-START
- Fecha: 2026-12-02. Rama verificada: redesign/manual-ux-2026-11-30. HEAD de inicio: 0d2f1c302203b7ab7fc3983449c1507c95ac42a4.
- Continuidad: M1–M3 implementados y con Code Review estático favorable; M4–M10 cuentan con mockups HTML responsive. Siguiente etapa pendiente: auditoría semántica M4–M7 y revisión de sus mockups.
- Normas leídas: documentos/gestion/NORMAS_DESARROLLO.md, documentos/gestion/Normas_repositorio.md y README.txt. Se respeta la protección de main.
- Alcance de esta sesión: auditar M4–M7, registrar hallazgos con evidencia, actualizar plan/tareas/changelog/checkpoint y continuar con correcciones editoriales únicamente tras completar auditoría y respaldo. No alterar contenido eléctrico OEM bloqueado.
- Estado inicial: no se modificó código ni contenido productivo. QA navegador real y cotejo binario de imágenes siguen pendientes.


### MAN-CP-MAN-UX-EDITORIAL-001-M4-M7-AUDIT
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. HEAD de inicio de auditoría: 80e7e8a81223a3995a4a7a2e12f31a7f0d0c3ba7.
- M4: 15 imágenes informativas, mockup 8; M5: 27 imágenes informativas, mockup 7; M6: 1 imagen informativa, mockup 1; M7: 11 imágenes informativas, mockup 4.
- M5 repeticiones «Uso correcto»/«Precauciones» son patrones intencionales. M4/M5/M7 necesitan ampliar mockup y corregir títulos/nomenclatura señalados.
- M7 prueba invasiva de corte de cable permanece P0 bloqueada hasta aprobación OEM/técnica; no se modifica.
- No se modificó código ni activos. Próximo: ampliar mockups M4/M5/M7 y aplicar correcciones editoriales no técnicas.


### MAN-CP-MAN-UX-EDITORIAL-001-M4-M5-M7-MOCKUP-BACKUPS
- Respaldos exactos previos no versionados de mockups: M4 60dadcf511dce601921bf36c19119990e290ffd0; M5 1ac1e5dc89654677f8746493c7801284b9065777; M7 de073192e22d36ec17860a1a909bcb7e4cb54ea0.
- Los respaldos se conservan como blobs Git no referenciados; no se agregan como archivos al árbol de trabajo.


### MAN-CP-MAN-UX-EDITORIAL-001-M4-M5-M7-MOCKUP-COVERAGE
- Fecha: 2026-12-02. Se amplían los mockups M4, M5 y M7 con las referencias de imagen que faltaban, ubicadas en sus secciones temáticas. Se alinean los alt existentes con los textos descriptivos del HTML fuente.
- M4: se incorporan recursos de empalmes y terminales remachables.
- M5: se agregan imágenes de probador, cutter, herramientas, protección personal y prevención de cortocircuitos.
- M7: se agregan diagramas de relé, recursos Sleep Mode, imagen de motocicleta y testigo de motor.
- M6 no se modifica. No se altera HTML productivo ni se eliminan binarios. Validación automatizada completa pendiente del siguiente paso.
- Respaldos exactos: M4 60dadcf511dce601921bf36c19119990e290ffd0; M5 1ac1e5dc89654677f8746493c7801284b9065777; M7 de073192e22d36ec17860a1a909bcb7e4cb54ea0.


### MAN-CP-MAN-UX-EDITORIAL-001-M4-M5-M7-MOCKUP-VERIFY
- Fecha: 2026-12-02. Commit: 61abfe0f836f92ea002c39cd0f80d4fa4ec3c36a.
- Verificación estática post-commit: M4 15/15, M5 27/27 y M7 11/11 imágenes informativas; 0 faltantes, 0 extras, 0 duplicadas, 0 alt ausentes.
- M8–M10 auditados: M8 posible rótulo 8.3 repetido; M9 sin redundancia clara; M10 cinco acordeones sin imágenes. Próxima tarea: delimitar rótulo 8.3 en M8 y revisar mockups.
- No se ha ejecutado navegador real ni CI; no declarar QA responsive aprobado.



### MAN-CP-MAN-UX-EDITORIAL-001-M8-MOCKUP-VERIFY
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`. HEAD base: `9e5e7f1e3416142cffe64491a52b91df8ab29502`.
- Auditoría completa M8: el rótulo «8.3. Atención de reclamos y revisión de la instalación» aparece una sola vez en el botón acordeón; el supuesto duplicado no se reproduce. No se modifica `modulos/modulo8.html`.
- Mockup M8 ampliado para cubrir 8.1–8.3; se incorpora el flujo de revisión de fallas de dispositivo antes de atención de reclamos.
- Respaldo del mockup previo: `306f8309e0afc7d4b7e8c369bd1ed8e1e65b6d12`.
- Validación estática: 3 secciones, 0 IDs duplicados, 0 títulos duplicados, responsive móvil PASS, sin imágenes/recursos externos. QA navegador pendiente.
- Siguiente: revisión cruzada final de mockups M1–M10 y ejecución de QA autorizado. No modificar contenido OEM/técnico.



### MAN-CP-MAN-UX-EDITORIAL-001-M2-MOCKUP-COVERAGE
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`. HEAD base: `5db3516b01080cce03fdacb30ca2d3ecb1fcad09`.
- Respaldo exacto de mockup M2: `1dfa84c6f92c39fb6f9b40c48ef7b911c011df05`.
- Se amplía el mockup M2 para incluir las 15 imágenes informativas del módulo, agrupadas por modelos, etiquetas, conectores/funciones y botón de pánico.
- Validación estática: 15 IMG, 0 alt ausentes, 0 IDs/títulos duplicados, responsive móvil PASS. No se modifica `modulos/modulo2.html`, pinouts ni contenido técnico.
- Siguiente: revisión editorial final M1–M10 y QA navegador autorizado.


### MAN-CP-MAN-UX-EDITORIAL-001-M5-MOCKUP-REVIEW
- Fecha: 2026-12-02. Respaldo exacto previo del mockup M5: 1434beb7c57c0f55cceb09cd92d93140d7ada556.
- Se reorganiza «Seguridad durante el trabajo» en cuatro categorías semánticas: espacio de trabajo, protección personal, prevención de accidentes y prevención de cortocircuitos.
- Se eliminan encabezados duplicados de protección personal/prevención y los títulos genéricos «Recurso preventivo 1–14». Los 27 recursos informativos se conservan una sola vez, con alt descriptivo y agrupación responsive.
- Se normalizan en el mockup los términos Pelacables y Cúter. No se modifica modulo5.html ni instrucciones técnicas.
- Validación estática y Code Review pendientes; QA navegador real pendiente.



### MAN-CP-MAN-UX-EDITORIAL-001-M1-UPDATE
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`. HEAD base: `5a34672f47aab7bcf6ac1045ab2a2727b318810e`.
- Respaldo exacto previo de M1: `0d77e2fcf8bf1205eb4de0444c61d36840e9beed`; mockup previo: `def47833f17260737e617403ffb998a3b779b5b8`.
- Se corrige redundancia del H3 de Presaberes y la tilde de «vía SMS». Dos sustituciones exactas; comandos y contenido técnico intactos.
- Mockup M1 ampliado para propósito y secciones 1.1–1.3; 4 secciones, 0 IDs/títulos duplicados, responsive móvil PASS.
- Se mantienen pendientes la revisión técnica de «triangulación» y de la regla universal Add-a-Fuse. QA navegador pendiente.
- Siguiente: revisión editorial M3–M10 y QA navegador autorizado.



### MAN-CP-MAN-UX-EDITORIAL-001-M5-MOCKUP-VERIFY
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`. HEAD base: `293b498f77e1f9568ae009166e6a5c7835c76b85`.
- Mockup M5: blob `add848af5a208441bf0fe260af6d0beae99abd26`; módulo productivo sin cambios.
- Verificación: 27/27 imágenes informativas, 0 faltantes/extras/duplicadas, 0 alt ausentes, 0 IDs duplicados, 0 rutas inexistentes y CSS responsive presente.
- «Uso correcto»/«Precauciones» son repeticiones deliberadas por herramienta; se conservan. Code Review estático PASS. QA navegador pendiente.
- Siguiente: verificar M6/M7 y revisar estructura M9/M10.



### MAN-CP-MAN-UX-EDITORIAL-001-M6-M7-MOCKUP-VERIFY
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`. HEAD base: `33fd8e8bf572150e6e0bc1e11af4d5baeaed57ee`.
- M6 mockup: 1/1 imagen informativa; M7 mockup: 11/11.
- Ambos: 0 faltantes/extras/duplicadas, 0 alt ausentes, 0 IDs/títulos duplicados, rutas válidas y responsive presente.
- Code Review estático PASS. No se modifica HTML productivo ni contenido eléctrico. Bloqueos P0 M7 continúan.
- Siguiente: cierre de revisión estática de M1–M10 y preparación de QA de navegador autorizado.


### MAN-CP-MAN-UX-EDITORIAL-001-M1-M10-STATIC-VERIFY
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`. HEAD base: `e20c1d131f2446c17b7e183b32a936f9739b9192`.
- Verificación agregada: 99/99 imágenes informativas incluidas una sola vez en mockups M2–M7; M1 y M8–M10 no tienen imágenes informativas que mapear.
- Faltantes/extras/duplicadas/alt ausentes: 0. IDs duplicados: 0 en M1–M10. Media query responsive móvil: presente en los diez mockups.
- M5 mantiene «Uso correcto» y «Precauciones» como subtítulos repetidos intencionalmente por herramienta.
- No se ejecutó QA real de navegador/teclado/lector de pantalla; queda pendiente por entorno autorizado. main verificada en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`, sin modificaciones.
- Siguiente: QA visual responsive autorizado y cotejo binario de medios; mantener bloqueos OEM/técnicos.


### MAN-CP-MAN-UX-EDITORIAL-001-M3-M9-M10-MOCKUP-FIDELITY
- Fecha: 2026-12-02. Respaldos exactos previos: mockup M3 b9aa27301710f5f727673bbc28890d31fab16646; M9 fbd572191837995185d163b904f66dd3bc0b751a; M10 e05ac2b0c53d3d7f8833147f2d49d312a058172a.
- M3: se incorpora al mockup la sección 3.1.10 y su párrafo fuente exacto; la imagen de comunicación queda asociada al cierre del flujo.
- M9: se refleja la lista completa de cinco categorías de vehículos, los cinco criterios de evaluación, el criterio de suspensión y el caso 1 tal como aparecen en el módulo. Se elimina la plantilla genérica no respaldada; se deja anotado que el caso 1 no está desarrollado en el texto fuente.
- M10: mockup ampliado a los 18 términos del glosario y las cuatro filas de control documental; se alinea el texto de los tres fabricantes con el módulo fuente y se añade encabezado padre «Particularidades por fabricante».
- No se modifica ningún módulo productivo ni se altera contenido OEM. Validación estática y Code Review pendientes; QA navegador real pendiente.


### MAN-CP-MAN-UX-EDITORIAL-001-M3-M9-M10-MOCKUP-REVIEW
- Fecha: 2026-12-02. Commit: adba876d9aa2c348c985371bc109131618c7b07e. Respaldos exactos previos: M3 b9aa27301710f5f727673bbc28890d31fab16646; M9 fbd572191837995185d163b904f66dd3bc0b751a; M10 e05ac2b0c53d3d7f8833147f2d49d312a058172a.
- M3 incluye 3.1.10 con texto fuente exacto; imagen 23 permanece asociada al cierre del flujo.
- M9 incluye cinco pasos y cinco categorías, criterio de suspensión, aviso de alto voltaje y caso 1. El caso de parabrisas térmico sigue sin desarrollo en la fuente; no se inventa procedimiento.
- M10 representa 18/18 términos del glosario, 4/4 filas de control documental y los tres textos de fabricante alineados con la fuente.
- QA estática: balance de section/div/article/figure/p/list/table = 0 diferencias en los tres mockups; 0 alt ausentes; 0 IDs duplicados; 0 rutas inexistentes; 3/3 viewport; 3/3 media query móvil; 0 recursos externos.
- Code Review estático sin bloqueantes. No se modificó HTML productivo, CSS/JS compartido ni contenido OEM.
- GitHub Actions Pages del commit adba876d9aa2c348c985371bc109131618c7b07e estaba queued en el último sondeo; no declarar CI PASS hasta completar.
- Siguiente: QA visual real responsive, teclado y lector de pantalla; cotejo binario de medios; resolver el contenido del caso 1 de M9 solo con información validada. main sigue protegida y sin cambios de esta sesión.


### MAN-CP-MAN-UX-EDITORIAL-001-QA-MATRIX-UPDATE
- Fecha: 2026-12-02. Se actualiza Plan_QA_visual_UX101.md: revisión estática M1–M10 completada con 99/99 medios informativos, 10/10 viewport, 10/10 media query móvil, 0 alt ausentes, 0 IDs duplicados, 0 rutas inexistentes y 0 recursos externos.
- QA de navegador, teclado y lector de pantalla permanece pendiente. Chromium local está bloqueado por política de la organización según Consolidacion_prioridades_UX.md; no se elude esa restricción.
- GitHub Pages workflow del commit 787ec143ff2dd666d624508a0adbece446153347 estaba in_progress en el último sondeo; no confundir build/deploy con QA visual.
- Siguiente: obtener entorno de navegador autorizado, ejecutar 360/390/768/1366 px y pruebas funcionales/accesibilidad; revisar visualmente recursos PNG/WEBP. No cerrar UX101 hasta completar.



### MAN-CP-MAN-UX-EDITORIAL-001-M4-M5-M7-HEADINGS
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`. HEAD base: `e0688612a7c551e5eeedb5f6babeb031bc26f419`.
- Respaldos exactos: M4 `a1c4e9f317f18ba2b060d149ce654c16d3afec73`; M5 `d7f79cd95f2bb925d3b0906426a67c7f43752186`; M7 `09ceea65610b0c8a432665f7a461b53d7e1dff8c`; mockup M7 `5286da630ca33d4a5debc92c864fe50a4c962324`.
- Se aplican seis sustituciones editoriales en M4/M5/M7 y mockup M7 para precisión, ortografía y eliminación de duplicación bilingüe.
- No se modifican IDs, enlaces, imágenes ni contenido técnico. QA navegador pendiente; P0 eléctrico M7 sigue bloqueado.


### MAN-CP-MAN-UX-EDITORIAL-001-IMAGE-CANDIDATES-REVIEW
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`. HEAD base: `16ab40a7516e67136a3d979403034139d103afb5`.
- M3 image4/image5 inspeccionadas visualmente: formularios distintos, conservar ambos.
- M7 locks.png / unlocks.png / locks.webp inspeccionados: iconos individuales de cierre/apertura y secuencia de estados; usos distintos, conservar todos.
- M5/M6 reutilizan intencionalmente `m2_prevencion_de_corto_circuito_11.png` (herramientas Trim Tools) con alt coherente.
- No se elimina ni reemplaza ningún activo. Otros candidatos de imagen siguen pendientes.
- Siguiente: QA visual real de mockups y recursos restantes en navegador autorizado; mantener bloqueos técnicos P0.


### MAN-CP-MAN-UX-EDITORIAL-001-M2-M4-COVERAGE-IMPLEMENTATION
- Fecha: 2026-12-02. Commit de implementación mockups: 16ab40a7516e67136a3d979403034139d103afb5.
- M2: se incorporan 2.3.2 Antena GPS externa y 2.3.3 Servicio de micrófono; el mockup contiene 15/15 imágenes. Se corrige jerarquía para reflejar 2.3 Instalación de periféricos (H2), 2.3.1–2.3.3 (H3) y subsecciones internas (H4).
- M4: se incorporan distribución/tendido/protección, ubicación/fijación, referencia GV300 sin pinouts, evidencia fotográfica y checklist 4.4.1–4.4.5 con higiene/limpieza.
- Respaldo exacto del mockup M2 previo a normalizar jerarquía (blob no versionado): 374a382056cea650bbbf2d3e3cb11065e4150870.
- No se modifican módulos productivos, imágenes, pinouts ni instrucciones OEM. Validación estática pendiente.


### MAN-CP-MAN-UX-EDITORIAL-001-C2-M2-M4-COVERAGE
- Fecha: 2026-12-02. Commits: 16ab40a7516e67136a3d979403034139d103afb5 (ampliación M2/M4); 18ac1b565cfc5a942e412960a128ef3ded229b95 (jerarquía M2).
- Respaldos exactos de mockups anteriores: M2 68d88a35243621e10ffe850a74137879943b9364; M4 27964f54d8c5526c9f0516feb2761e3404fb9bc9.
- M2: 2.3.2 antena externa y 2.3.3 micrófono incorporados; jerarquía 2.3 H2, 2.3.1–2.3.3 H3 y subtítulos H4.
- M4: distribución/tendido/protección, ubicación/fijación, protocolo GV300 sin pinouts, evidencia fotográfica y checklist 4.4.1–4.4.5.
- QA estática PASS: 15/15 imágenes por módulo, 0 faltantes/extras, 0 alt incorrectos/ausentes, 0 rutas inexistentes, 0 IDs duplicados, balance estructural correcto y responsive declarado.
- No se modifican módulos productivos, imágenes, pinouts, tensiones, cableado ni instrucciones OEM. Code Review sin bloqueantes.
- QA navegador/teclado/lector de pantalla pendiente por entorno autorizado. Siguiente: validar los mockups M2/M4 en navegador real cuando se habilite; no cerrar UX101 antes.


### MAN-CP-MAN-UX-EDITORIAL-001-M2-M4-MOCKUP-VERIFY
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`. HEAD base: `23295b4b2b2b123d4da5ea7d641363833e486dcc`.
- M2 mockup `552f8a859b69bc9040894bdd67bec857c99d1327`: 15/15 imágenes, 0 faltantes/extras/duplicadas, 0 alt ausentes, 0 IDs/títulos duplicados, responsive PASS; incluye 2.3.1–2.3.3.
- M4 mockup `6dc7b8e163a741441abf2892ae836560b9a0c9c2`: 15/15 imágenes, 0 faltantes/extras/duplicadas, 0 alt ausentes, 0 IDs/títulos duplicados, responsive PASS; incluye checklist 4.4.1–4.4.5.
- Code Review estático PASS. No se modifican procedimientos técnicos/OEM. QA navegador pendiente.


### MAN-CP-MAN-UX-EDITORIAL-001-GOVERNANCE-PAGES-STATUS
- Fecha: 2026-12-02. HEAD verificado: 92c0e33513b42ba1c9f81edf6281613d49134c98.
- GitHub Pages build/deploy: run 46991525030, status completed, conclusion success.
- GitHub branch API: main SHA 9371492ebe968f9b4f6913d1d6f5e319c5e063e9; `protected=false`; rulesets=[]. main no fue modificada. Se corrige la afirmación previa de protección: la regla de proyecto de no tocar main se respetó, pero la protección técnica de GitHub no está activa. Requiere acción de administrador.
- No existe lista Beta independiente en documentos/gestion; Plan_QA_visual_UX101.md es la matriz de pruebas activa.
- QA navegador real, teclado y lector de pantalla pendiente. Chromium local está bloqueado por política organizacional; no se elude.
- Siguiente: entorno autorizado para QA responsive y accesibilidad; mantener bloqueos P0 M7 y caso 1 M9 hasta evidencia técnica.


### MAN-CP-MAN-UX-EDITORIAL-001-ACTIVE-TASK-REGISTER-SYNC
- Fecha: 2026-12-02. Se sincroniza Tareas_activas_10.md con el resultado de C2: implementación M2/M4 completada y QA estática PASS; navegador/teclado/lector de pantalla pendiente.
- Referencias de implementación/verificación: 16ab40a7516e67136a3d979403034139d103afb5, 18ac1b565cfc5a942e412960a128ef3ded229b95, 23295b4b2b2b123d4da5ea7d641363833e486dcc, 92c0e33513b42ba1c9f81edf6281613d49134c98.
- Pages run 46991525030 (commit 92c0e335) success. main sigue sin cambios; GitHub informa protected=false, registrado en MAN-GOV-002.


### MAN-CP-MAN-UX-EDITORIAL-001-M8-FALSE-POSITIVE-RESOLVED
- Fecha: 2026-12-02. HEAD base: `aa98ee1974cb9a37b9a0d83263983eb672917146`.
- M8 líneas 136–138: «8.3 Atención de reclamos…» es el texto del botón acordeón; el panel `#m8-atencion-reclamos` comienza después y no repite el rótulo. Hallazgo provisional clasificado como falso positivo; no se modifica M8.

### MAN-CP-MAN-UX-RECEPTION-012-CODE-REVIEW-CLOSE
- Commit funcional: `45ae8d9702acdcc3108cf758a584823679122126`.
- Code Review independiente PASS: solo tres fragmentos de texto; comparación inversa exacta contra blob M3 `8de683ab8aeb659e42b17751678a50761a1ce767`; 16 IDs únicos; div 62/62, p 28/28, ul 4/4; CSS/JS/assets/forms/Smart Key intactos.
- Pages run `46899989411`: build/deploy/report-build-status SUCCESS. QA visual/teclado real sigue pendiente.


### MAN-CP-MAN-UX-NAV-INDEX-001-STATIC-REGRESSION
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. HEAD base: bf7b7842dd0aa3ae02adbb16cb56b9142582d3a1.
- Auditoría estática de index y M1–M10: 195 referencias locales; 0 rutas rotas; 0 fragmentos cruzados sin destino; 0 IDs duplicados.
- 38/38 acordeones usan type=button y panel adyacente con ID único; main.js presente en 10/10 y establece aria-controls/aria-expanded al cargar DOM.
- Toggles de navegación en 10/10 módulos e index mantienen aria-controls/aria-expanded. Sin cambios de código.
- GitHub Pages run 46992005227 para HEAD base: SUCCESS. No sustituye QA visual.
- QA real de teclado/lector/consola/responsive pendiente por navegador autorizado. main no se modifica.


### MAN-CP-MAN-UX-IMG-073-VISUAL-ALT-REVIEW
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`. HEAD base: `df928a23e7941795c5f7f8c785936ddde55b53d6`.
- Respaldos exactos de producción: M3 blob `b3a0307cbd330d101fb39d994cfe64f156977a11`; M4 blob `e4eb7233b3241049a34a503a7aac3f571be8048d`.
- Se inspeccionaron visualmente siete imágenes; se mejoraron alt de M3 21/22 y M4 empalmes_3. Resto de alt adecuados; warning icons alt vacío decorativo.
- Duplicado binario M4/M7: SHA `5a9a5f992da4bab600eced5a6e48d886cb6a952b`; se conservan rutas contextuales sin borrar.
- Logos no referenciados: variante cuadrada SHA `5fa839ee32a4824a3bf0deff6cd08198eee15549`; horizontal SHA `edb1904e3faba5bbe11601f6a2dd030dad4ce012`. Se conservan.
- Figura coaxial/fibra de PDF p.35 sin equivalente web; no se importa sin autorización. No se alteran pinouts, voltajes, conexiones ni procedimientos.
- Commit de código/documentación: `d54a3f022bd9f509fe53e45a0738dff0b1bdb76b`.


### MAN-CP-MAN-UX-IMG-073-STATIC-REVIEW-CLOSE
- Fecha: 2026-12-02. Commit funcional revisado: `d54a3f022bd9f509fe53e45a0738dff0b1bdb76b`.
- Code Review PASS: únicamente tres atributos alt cambiados; respaldos exactos M3/M4 registrados; sin cambios técnicos, rutas, CSS/JS, imágenes, IDs ni orden DOM.
- Pruebas: M3 33 imágenes, M4 16, M7 12; 0 alt ausentes; alt vacíos solo en iconos decorativos; IDs duplicados 0.
- Pendiente: validar GitHub Pages run `46993867774`; QA visual navegador sigue bloqueada. No importar figura coaxial/fibra sin autorización; conservar logos y duplicado binario sin borrar.


### MAN-CP-MAN-UX-IMG-072-SOURCE-REVIEW
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`. HEAD base: `6f2fa150b20300467cbc1f08f80430f012513661`.
- Fuente PPTX `Modulo1_Presentacion_3_Pre_Instalacion.pptx` y PDF `Modulo 1.pdf` localizados en Library; revisión visual de diapositivas 6–9 y páginas 33–36 completada. No se importaron al repositorio ni se modificaron.
- Contenido: voltaje/indicadores/probador de línea (slide 6), selección relé 12/24 V (slide 7), comparación coaxial/fibra (slide 8), advertencias sobre líneas sensibles (slide 9). M3/M5/M7 ya cubren el texto correspondiente; la figura coaxial/fibra no tiene equivalente visual web.
- Decisión: no importar la figura ni modificar procedimientos sin autorización de reutilización y validación OEM. El brillo del probador de línea no se presenta como medición cuantitativa. Logos Tracklink no referenciados se conservan.
- Próximo: mantener la brecha visual coaxial/fibra pendiente de aprobación; QA navegador sigue pendiente de entorno autorizado.


### MAN-CP-MAN-UX-IMG-074-START
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`. HEAD de inicio: `0a6add3de84cca06548e169ad7585f2f49751d76` (commit de registro de tarea; HEAD previo `32eb009b1f7574c26a82f1645832c790d8b5db6d`).
- Se registra MAN-UX-IMG-074 para corregir la imagen compuesta de candados en M7. La fuente correcta son dos recursos individuales: `m7_sleep_mode_locks.png` para cierre y `m7_sleep_mode_unlocks.png` para apertura.
- Auditoría: M7 §7.2.1 contiene el lock inline (línea 218) y §7.2.2 el unlock inline (línea 320); el bloque WebP compuesto aparece como imagen independiente (líneas 227–230). El mockup M7 también representa el WebP como galería/fila. CSS `.remote-control-icon` ya define iconos inline de 24 px.
- Respaldos exactos: M7 `8d3088da73860355d4e0289c9c12fe357413016a`; mockup M7 `20ef0179cf8baab25f35c5f6160b26e66340028f`; CSS `3b86ddeac0e75a077b34548c65d5791f00c14799`.
- Los PNG individuales están disponibles en `assets/images/` y fueron inspeccionados visualmente; no se modifica `main`. Se conserva el WebP hasta verificar globalmente que no tenga otros usos.
- Restricciones: no alterar procedimientos eléctricos/OEM, señales, relés, cableado, métodos de corte ni CSS. QA navegador real sigue sujeto a entorno autorizado.
- Commit de registro de tarea: `0a6add3de84cca06548e169ad7585f2f49751d76`. Siguiente: plan de implementación y cambio mínimo en M7/mockup.


### MAN-CP-MAN-UX-IMG-074-PLAN
- Plan de implementación creado: `documentos/gestion/Plan_implementacion_UX102.md`.
- Alcance validado: quitar solo el bloque WebP compuesto de M7; mantener lock/unlock individuales inline; corregir mockup para asociar cada icono a su acción. CSS y procedimientos técnicos quedan fuera de alcance.
- Commit del plan: `eefa87255bce4c0082b84afb92cfcc7ba3306590`. Siguiente: registrar hallazgos completos y ejecutar la implementación controlada.


### MAN-CP-MAN-UX-IMG-074-AUDIT
- Auditoría detallada registrada en `documentos/gestion/Auditoría.md`, con rutas, líneas, blobs, impactos y dependencias.
- Se confirmó que los PNG individuales lock/unlock ya están disponibles en `assets/images/`; el CSS `.remote-control-icon` es suficiente. El WebP compuesto se conserva físicamente por ahora, pero se retirarán sus referencias en M7 y mockup.
- Commit de auditoría: `d4355edbaa75e484c6db600cdde8adbfa39b37ad`. Siguiente: editar M7 y mockup con alcance mínimo.


### MAN-CP-MAN-UX-IMG-074-M7
- M7 actualizado en commit `f1352921bf743a0720d6583e73e51c89de921873`: se elimina únicamente el contenedor independiente de `m7_sleep_mode_locks.webp` en §7.2.1.
- Se conservan los iconos individuales inline: lock en §7.2.1 y unlock en §7.2.2. Sin cambios en texto técnico, CSS, IDs ni orden de otros elementos.
- Siguiente: alinear el mockup M7 con la representación inline y ejecutar comparación inversa/pruebas.


### MAN-CP-MAN-UX-IMG-074-MOCKUP
- Mockup M7 alineado en commit `9ec66258979b68fc7afedc058f6092773e83b160`: lock y unlock ahora aparecen inline junto a las acciones de cierre/apertura; se elimina la galería con la imagen compuesta.
- Se aplica en el mockup la misma regla compacta `.remote-control-icon` ya existente en producción. Sin recursos externos ni cambios al CSS productivo.
- Siguiente: comparación inversa, rutas/alt/estructura, Code Review y actualización de registros de cierre.


### MAN-CP-MAN-UX-IMG-074-RECORD
- Se actualizó `documentos/gestion/Tareas_activas_10.md` con resultados de implementación y verificación. Commit: `ba43a7d7621fa631dc09333709afe0d68cd4de9f`.
- Checkpoint registrado inmediatamente después de ese commit.


### MAN-CP-MAN-UX-IMG-074-RECORD
- Se actualizó `documentos/gestion/Auditoría.md` con resultados de implementación y verificación. Commit: `abf0c57a4393050bea90e15f6985a6ab19169e5a`.
- Checkpoint registrado inmediatamente después de ese commit.


### MAN-CP-MAN-UX-IMG-074-RECORD
- Se actualizó `documentos/gestion/Plan_implementacion_UX102.md` con resultados de implementación y verificación. Commit: `6f436c8ce6de536bcffed1a345de60fb925e9581`.
- Checkpoint registrado inmediatamente después de ese commit.


### MAN-CP-MAN-UX-IMG-074-RECORD
- Se actualizó `documentos/gestion/CHANGESLOGS.md` con resultados de implementación y verificación. Commit: `a34f5feb078c92fd9730da44a588e322bd897184`.
- Checkpoint registrado inmediatamente después de ese commit.


### MAN-CP-MAN-UX-IMG-074-TASK-SYNC
- Se sincroniza el estado principal de MAN-UX-IMG-074 en `Tareas_activas_10.md`: implementación y QA estática completadas; QA de navegador pendiente.
- Próxima acción técnica: búsqueda global de referencias al WebP para decidir si puede retirarse físicamente sin romper otros usos.
- Commit: `e17768580d417835c0553a03a11d55aece4594f7`.


### MAN-CP-MAN-UX-IMG-074-ASSET-CLEANUP
- Búsqueda global de referencias en index, M1–M10, mockups M1–M10, CSS y JavaScript: 0 referencias restantes al WebP compuesto.
- Se elimina `assets/images/m7_sleep_mode_locks.webp` (blob previo `a7062af6dd386e51166145d3f8e4afb3cce49c56`) por quedar huérfano tras la corrección; los dos PNG individuales lock/unlock se conservan.
- Commit de limpieza: `786431b9712167b1e1303ae3e864eaca59a8b180`. `main` no se modifica.


### MAN-CP-MAN-UX-IMG-074-RECORD
- Se completa la búsqueda global en index, M1–M10, mockups M1–M10, CSS y JavaScript: 0 referencias al WebP. Se elimina el recurso huérfano; PNG lock/unlock permanecen.
- Commit registrado: `bdfa80ac1257555bbe82f3c81d92a9a57763c2d7`.


### MAN-CP-MAN-UX-IMG-074-RECORD
- Auditoría ampliada con el rastreo global de referencias y la eliminación controlada del WebP huérfano.
- Commit registrado: `91c97315620a2f40333351578f0726098ed5bbc3`.


### MAN-CP-MAN-UX-IMG-074-RECORD
- Plan UX102 actualizado: limpieza del WebP huérfano completada tras rastreo sin referencias.
- Commit registrado: `572a5a8986d45a5d94efeeac18cb6991b823c583`.


### MAN-CP-MAN-UX-IMG-074-RECORD
- Changelog actualizado con la eliminación del WebP huérfano después del rastreo global.
- Commit registrado: `c249f72a9059a3760bbb12669738c1ca2e679d14`.


### MAN-CP-MAN-UX-IMG-LOCK-001-RECONCILED
- Se reconcilia MAN-UX-IMG-LOCK-001: la aclaración del usuario reemplaza la decisión anterior de conservar el WebP combinado. El trabajo funcional de MAN-UX-IMG-074 queda asociado a la tarea original; estática PASS y QA navegador pendiente.
- Documento actualizado en commit `eb129c82de2e2a51b025ad1abb73e2d1ebcf2e1a`.


### MAN-CP-MAN-UX-IMG-LOCK-001-RECONCILED
- Plan UX097 actualizado para reflejar la aclaración del usuario y el cierre estático de MAN-UX-IMG-LOCK-001; QA real continúa pendiente.
- Documento actualizado en commit `bdc9533cc27d82ff2b932c2a11e5d0f378d82cc5`.


### MAN-CP-MAN-UX-IMG-LOCK-001-RECONCILED
- MAN-UX-IMG-074 se declara explícitamente seguimiento documental de MAN-UX-IMG-LOCK-001, evitando duplicar el backlog funcional.
- Documento actualizado en commit `3ebd2e2be05ed062df96c7e3b80d43c2f0cc9453`.


### MAN-CP-MAN-UX-IMG-LOCK-001-STATUS
- Estado principal de la tarea original actualizado a implementación estática completada; QA visual responsive pendiente. La corrección de la imagen compuesta queda trazada en MAN-UX-IMG-074 como seguimiento de la misma tarea.
- Commit de sincronización: `d9e61e93842bce8810c75e4f2aad8e08e9f0bb85`.


### MAN-CP-MAN-INDICATORS-001-START
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`. Inicio sobre HEAD previo `f741bff9a9ff0048e946e8581bf724f17854d11a`; commit de registro `e79a8b3a293888494a493d141709392a555b84fb`.
- Se recupera la siguiente tarea de la secuencia UX097: MAN-UX-INDICATORS-001. Nuevo recurso disponible: `assets/images/EPC_CHECK.png`, 1303 × 539 px, RGBA, SHA blob `611ba93b95f1ba3e7086ea00b5059d7ac1826f16`; muestra el rótulo EPC.
- M3 §3.1.6, líneas 284–291, es el contexto de verificación de testigos; M7 mantiene por separado el ejemplo de Check Engine/testigo de motor. No se equiparan ambos indicadores.
- Respaldos M3 `8809f21f0ed8df5df57b6d7aee75722b379ab5b9`; mockup M3 `187a7cb13431afa99542eb8617101825ca14d588`. Siguiente: auditoría final y plan de inserción contextual sin diagnóstico ni instrucciones técnicas.


### MAN-CP-MAN-INDICATORS-001-AUDIT
- Auditoría complementaria EPC registrada en `Auditoría.md`; plan UX097 actualizado con la inserción contextual propuesta en M3 §3.1.6.
- Separación semántica confirmada: EPC en M3 como indicador específico; Check Engine/testigo de motor permanece en sus recursos actuales, sin equivalencia ni sustitución.
- Commits de auditoría/plan: `395684533136d84d0c6c2e3b8ed361a0251a3f56`, `641f28a74f1e2e3f85529f79e6d9a34f655bb42b`.


### MAN-CP-MAN-INDICATORS-001-M3
- M3 §3.1.6 actualizado en commit `b8b10d5547e7380a64fec4939cc0f0fee98cda9a`: se añade `EPC_CHECK.png` inmediatamente después del panel general de testigos, con alt descriptivo y nota de variación/consulta OEM.
- No se añade diagnóstico ni procedimiento; no se modifica M7, CSS, IDs ni otros recursos.
- Siguiente: alinear mockup M3 y ejecutar comparación inversa y pruebas estáticas.


### MAN-CP-MAN-INDICATORS-001-MOCKUP
- Mockup M3 actualizado en commit `b5f3875c35dfd54ef90270290f12847017c2d30d`: EPC se incorpora junto a la imagen de testigos generales en la misma sección.
- Se conserva la distinción con Check Engine y se muestra la nota de variación por vehículo. Siguiente: comparación inversa, rutas, alt, IDs, estructura y Code Review.


### MAN-CP-MAN-INDICATORS-001-RECORD
- Se registra EPC en M3 con nota cautelar, sin equipararlo a Check Engine. Implementación y QA estática PASS; QA navegador pendiente.
- Commit: `999e2fc014ddaae5bba169bc9461ae3e8f807ecc`.


### MAN-CP-MAN-INDICATORS-001-RECORD
- Auditoría actualizada con comparaciones inversas, blobs, conteos y revisión estática sin bloqueantes.
- Commit: `a572f91e5f98cad9825b7b16307f493d41b238cf`.


### MAN-CP-MAN-INDICATORS-001-RECORD
- Plan UX097 registra el resultado estático de EPC en M3 y mantiene QA navegador pendiente.
- Commit: `eba428232d7475ba7cb877fd31c8def22bb0d2c5`.


### MAN-CP-MAN-INDICATORS-001-RECORD
- Changelog actualizado con la integración del indicador EPC y sus límites de alcance.
- Commit: `316b11df3f1dc8ddc1b70ffbfb6212ab44871b5c`.


### MAN-CP-MAN-SRC-011-P-RECHECK
- Revisión P0 actualizada: riesgos M2/M7 persisten, M4 sin procedimiento de audio específico, M9 solo criterios generales; no se modificó contenido técnico.
- Commit documental: `44f6c8a71e97e7581f02ea5a90020b68e81561ce`.


### MAN-CP-MAN-SRC-011-P-RECHECK
- Matriz de trazabilidad actualizada con líneas vigentes y blobs actuales; se mantiene el bloqueo P0/OEM.
- Commit documental: `965c2c6eb8c50115d09e0abe6b0ee3767ab4ff2b`.


### MAN-CP-MAN-SRC-011-P-RECHECK
- Auditoría P0 actualizada; riesgos y dependencias documentados sin modificar instrucciones.
- Commit documental: `8a58e762ee649e8aaa9c180eb6a03cf4b5a2612c`.


### MAN-CP-MAN-SRC-011-P-RECHECK
- Plan UX096 actualizado: MAN-SRC-011-P revalidada; P0/OEM permanece bloqueado; UX096-A queda como siguiente paquete independiente.
- Commit documental: `59210517daa93d4adced2153b2e5d327578c8089`.


### MAN-CP-MAN-SRC-011-P-CLOSE
- Revalidación estática M2/M4/M7/M9 completada y documentada en matriz, tareas, auditoría, plan UX096 y changelog.
- Persisten bloqueos P0: conexiones directas M2; relé L200, afirmación de corte de arranque, método de motocicletas y prueba invasiva M7; falta gobernanza de audio M2/M4; M9 sin lista específica de modelos.
- Sin cambios funcionales ni pruebas eléctricas. Próximo paquete independiente: UX096-A, inventario y brechas de recursos visuales sin alterar contenido OEM.
- Commit changelog: `056f4f7f8f9d35cb0a26949d5770557850da8951`.


### MAN-CP-MAN-SRC-CONTENT-009-LOCK-IMAGE
- Matriz Parte V corregida: image13 se marca como extracción compuesta errónea, no como recurso visual para publicar; lock/unlock individuales son los recursos válidos.
- Commit de matriz: `970a9e014a35b575ace0ced629b02c9b8b4d8dd5`.


### MAN-CP-MAN-SRC-CONTENT-009-LOCK-IMAGE
- Matriz II–VI actualizada: la huella repetida de la hoja de candados se identifica como extracción errónea; no debe reutilizarse como imagen compuesta.
- Commit de matriz: `00eae139cf84ebad342e6457cab47328e3701441`.


### MAN-CP-MAN-SRC-CONTENT-009-LOCK-RECONCILE
- Tarea de cobertura de medios reconciliada: la hoja de candados se descarta como extracción errónea; los iconos individuales son los recursos válidos.
- Commit: `db074d0eaa61e1bb432d8d6515ec19b0c3dbdf64`.


### MAN-CP-MAN-SRC-CONTENT-009-LOCK-RECONCILE
- Auditoría registra la aclaración del usuario y la no reutilización de la extracción compuesta.
- Commit: `b26dac958811291c4c3a1314a79337c8e0c83ec1`.


### MAN-CP-MAN-SRC-CONTENT-009-LOCK-RECONCILE
- Plan UX096 actualizado para excluir la extracción errónea de candados y remitir a los iconos individuales ya integrados.
- Commit: `be3959e576af370ff75ad71523528d5aab1e5bf9`.


### MAN-CP-MAN-SRC-CONTENT-009-LOCK-RECONCILE
- Changelog actualizado con la corrección de la matriz visual de Parte V/VI.
- Commit: `f1b863ff6acd36a61f4499fc9f0d586f8db5fcbc`.


### MAN-CP-MAN-UX-IMG-GAPS-001-M9-START
- Fecha 2026-12-02. Se inicia mejora visual M9 basada exclusivamente en la lista ordenada existente de cinco criterios de factibilidad.
- Respaldos exactos: M9 `9831847eeeefcf320926f9bf7f5d01ff554776e8`; CSS `3b86ddeac0e75a077b34548c65d5791f00c14799`; mockup M9 `c87ba098253a81fea008b721d204bd0715ea2d43`.
- Diseño: conservar contenido y semántica, aplicar tarjetas numeradas neutras en una columna responsive. Sin imagen raster ni pasos nuevos.
- Commit de registro: `d988e845ef820aaa9665ee5c510218ec06d225ff`. Siguiente: implementar y verificar comparación inversa.


### MAN-CP-MAN-UX-IMG-GAPS-001-M9-IMPLEMENT
- M9 ahora aplica la clase semántica `feasibility-flow` a la lista existente de cinco criterios; el texto y el orden se conservan.
- Commit: `46bd3caad46870dd58b2432775a1ec25fba6a862`.


### MAN-CP-MAN-UX-IMG-GAPS-001-M9-IMPLEMENT
- CSS añade una única regla aislada para la lista de factibilidad, con numeración visual, bordes neutros y fondo suave; no cambia otros selectores.
- Commit: `46be7dc3c570b8937147347e02c354026a5d3bb8`.


### MAN-CP-MAN-UX-IMG-GAPS-001-M9-IMPLEMENT
- Mockup M9 usa la misma lista ordenada con clase `feasibility-flow` y reglas equivalentes; no duplica texto ni añade pasos.
- Commit: `3af6c6648f88dfef985a98b6e9a3b19cabacf7ee`.


### MAN-CP-MAN-UX-IMG-GAPS-001-M9-RESULT
- Inventario de brechas actualizado: flujo conceptual de M9 implementado como HTML/CSS, sin asset raster; demás brechas siguen abiertas.
- Commit: `855e42daee45ec62d227dcf9c8a3e91b24490fea`.


### MAN-CP-MAN-UX-IMG-GAPS-001-M9-RESULT
- Tarea de brechas visuales avanza parcialmente: M9 flujo y M6 recurso; M1/M8/M10 permanecen pendientes.
- Commit: `0bd41bcdd5873f0c7f1e7e98676f8f95be519d39`.


### MAN-CP-MAN-UX-IMG-GAPS-001-M9-RESULT
- Auditoría M9 registra respaldos, blobs, comparación exacta y pruebas estáticas; QA navegador pendiente.
- Commit: `995517e67d271ca591a5d23d3b33aaa4967caf28`.


### MAN-CP-MAN-UX-IMG-GAPS-001-M9-RESULT
- Plan UX096 actualizado con resultado parcial M9 y pendientes de brechas visuales.
- Commit: `9cf857d7dda671c1a650dd6b80da867431f7f418`.


### MAN-CP-MAN-UX-IMG-GAPS-001-M9-RESULT
- Changelog actualizado con el flujo visual de factibilidad M9 y su alcance estático.
- Commit: `659b98badc7538834d400df1c69efab51b5dfa51`.


### MAN-CP-MAN-UX-IMG-GAPS-001-M8-START
- Se inicia la subtarea M8 §8.1.1: convertir la lista inicial de seis pasos no invasivos en flujo visual numerado, conservando el texto exacto.
- Mockup M8 actual contiene cinco pasos resumidos; se alineará a los seis pasos productivos. No se alterará tabla de fallas ni lista de reclamos.
- Respaldos: M8 `d25710dd172932ac0b31ee4191dd6be1df4e9213`; CSS `8b3a430cf817e3928369bbc55a8eda0f81dc7f81`; mockup `86ef1022f7badb0a61bc1e652e52a705092c52d8`.
- Commit de registro: `179205a39d8194f619a55f740be1d89e08c63383`.


### MAN-CP-MAN-UX-IMG-GAPS-001-M8-MODULE
- M8 §8.1.1 aplica `diagnostic-flow` a la lista existente de seis pasos; no cambia texto ni orden.
- Commit: `c297901302d2d4caf926127d35a262262aee788a`.


### MAN-CP-MAN-UX-IMG-GAPS-001-M8-CSS
- CSS comparte una única regla base entre `.feasibility-flow` y `.diagnostic-flow`; no añade estilos duplicados.
- Commit: `3c07756e0cfb7d2703881779035ddee7579f4052`.


### MAN-CP-MAN-UX-IMG-GAPS-001-M8-MOCKUP
- Mockup M8 se alinea con los seis pasos exactos de M8 productivo; la lista de reclamos permanece con clase `.steps`.
- Commit: `01e4b29f2e748cceb469ac75576592b57d588c06`.


### MAN-CP-MAN-UX-IMG-GAPS-001-M8-RESULT
- Inventario de brechas actualizado: flujo inicial M8 implementado como HTML/CSS semántico, sin imagen raster ni contenido adicional.
- Commit: `ebdbc1ec6a3aa91a3024e5a2dbec0cd6e2f0c4ba`.


### MAN-CP-MAN-UX-IMG-GAPS-001-M8-RESULT
- Tarea de brechas visuales avanza: M8 y M9 tienen flujos HTML/CSS; M6 conserva figura; otras brechas siguen abiertas.
- Commit: `eee2edbb7287d7c7a077460089bc7382c670c2e4`.


### MAN-CP-MAN-UX-IMG-GAPS-001-M8-RESULT
- Auditoría M8 actualizada con comparaciones inversas y QA estática sin bloqueantes.
- Commit: `89571690f82032316e6358a2e20abdc7990f62c2`.


### MAN-CP-MAN-UX-IMG-GAPS-001-M8-RESULT
- Plan UX096 registra el flujo M8 como implementado y mantiene QA navegador pendiente.
- Commit: `c79257ae00e576300482c9e444a10206e9e0e3aa`.


### MAN-CP-MAN-UX-IMG-GAPS-001-M8-RESULT
- Changelog actualizado con flujo diagnóstico M8.
- Commit: `017fb621a15a480edf23b62a486bba4818e109db`.


### MAN-CP-MANUAL-REGRESSION-2026-12-02
- Barrido global M1–M10: div balanceados, IDs únicos, alt presentes, flujos M8/M9 correctos, iconos M7 y EPC M3 correctos.
- Commit: `579dc490f3f8ae359fcc34cd4f24f82ef88fc2ad`.


### MAN-CP-MANUAL-REGRESSION-2026-12-02
- Auditoría global registrada con recuentos y comprobaciones especiales; limitación de navegador explícita.
- Commit: `0871336630fa4a027088aca4d4c3bc33cfea3d9e`.


### MAN-CP-MANUAL-REGRESSION-2026-12-02
- Changelog registra el barrido estático M1–M10 y deja QA de navegador como pendiente.
- Commit: `e119c6ea6692fca0835173008754de597117c99c`.


### MAN-CP-MANUAL-CONTINUITY-2026-12-02-FINAL
- **HEAD previo al checkpoint:** `f7cbdf5413565794228a0749c33742c36a6eeb5d`. **Rama:** `redesign/manual-ux-2026-11-30`.
- **Trabajo implementado en esta continuidad:** M7 lock/unlock individual y retiro de extracción compuesta; M3 integración contextual de EPC; M8 flujo de diagnóstico de seis pasos; M9 flujo de factibilidad de cinco pasos. Mockups M3/M7/M8/M9 alineados.
- **Reconciliación documental:** tareas, auditoría, planes UX097/UX096, matrices de imágenes Partes V y II–III–IV–VI, matriz de trazabilidad, inventario de brechas, changelog y checkpoints actualizados.
- **Seguridad:** MAN-SRC-011-P revalidada en M2/M4/M7/M9. P0/OEM continúa bloqueado; no se modificaron instrucciones eléctricas ni se ejecutaron pruebas eléctricas.
- **Regresión estática M1–M10:** div balanceados en todos; IDs duplicados 0; imágenes sin alt 0; CSS braces balance 0; EPC M3 1; lock/unlock M7 1/1; WebP compuesto 0; M8 flujo 6 pasos; M9 flujo 5 pasos. PASS dentro del alcance estático.
- **Limitación QA:** no hay workflow run asociado al HEAD actual y el estado combinado no reporta checks. No se dispone de navegador autorizado para QA visual real, teclado y lector de pantalla; no se declara PASS de navegador.
- **README:** `README.txt` leído (blob `e5a4d47cfb3f01d95d576f7ef54c0c82721268bf`); `README.md` no existe en la rama. No se modificó ninguno.
- **Divergencia:** comparación con `main`: rama divergida, 1609 commits ahead y 4 behind al momento de la comprobación. `main` permanece sin modificar; no se realiza merge/rebase automático por estar protegida y por requerir revisión de esos cuatro commits.
- **Siguiente paquete:** continuar UX096-A con brechas M1/M10 solo cuando haya fuente GNSS/OEM y derechos confirmados; en paralelo, continuar UX096-C/D con documentación verificable y QA navegador cuando el entorno esté disponible. Mantener P0 bloqueado hasta aprobación técnica.


### MAN-CP-MAN-UX-IMG-LOCK-001-M3-M4-START
- Se amplía la referencia visual lock/unlock a la imagen del control remoto en M3 y a las filas de verificación de bloqueo/apertura en M4.
- Los iconos solo identifican los botones de cierre/apertura. No se asocian genéricamente con bomba o ignición; cualquier aplicación a esas funciones requiere instrucción explícita y validación OEM.
- Respaldos: M3 `cf730edcf6e64b3eb1be68512ab4933a6b7ee18c`; mockup M3 `9942bd4b213ba0306c6c8a728649cc9dddc3f9c7`; M4 `3d5e18f4ecc31617200b123123d01262273acf52`; mockup M4 `6dc7b8e163a741441abf2892ae836560b9a0c9c2`.
- Commit de registro: `30cba54e0ba7eaa6e2ab020a523caab6550ac706`.


### MAN-CP-MAN-UX-IMG-LOCK-001-M3-M4-IMPLEMENT
- M3 añade una leyenda lock/unlock bajo la figura de controles; los iconos identifican cierre y apertura sin asociarlos a otros circuitos.
- Commit: `e6af900fe8e5ec6579892b573557ec33d57b3a8f`.


### MAN-CP-MAN-UX-IMG-LOCK-001-M3-MOCKUP
- Mockup M3 incorpora la leyenda lock/unlock junto a la figura de controles, con estilo inline específico para no alterar el layout de las fotografías.
- Commit: `ec2515ce2ea46c3a4b4f24ada0c7e0eef69a5533`.


### MAN-CP-MAN-UX-IMG-LOCK-001-M4
- Checklist M4 añade lock a la fila de bloqueo y unlock a la fila de apertura de seguros; las demás filas permanecen intactas.
- Commit: `e4f7f43588962207a6313ae64c4013c79fb0e936`.


### MAN-CP-MAN-UX-IMG-LOCK-001-M4-MOCKUP
- Mockup M4 muestra los iconos lock/unlock en las mismas filas de verificación que producción, con estilo compacto.
- Commit: `43535392e20dbb1ba915bcaa5651a15cf34828f8`.


### MAN-CP-MAN-UX-IMG-LOCK-001-M3-M4-RESULT
- Lock/unlock ya aparecen en M3 (leyenda del control remoto), M4 (checklist) y M7 (procedimientos); sin asignaciones universales a bomba/ignición.
- Commit: `fe5d29bdd9d360eeb1774468e9eb4bc7ec9d0b6a`.


### MAN-CP-MAN-UX-IMG-LOCK-001-M3-M4-RESULT
- Auditoría de M3/M4 documentada con blobs, comparaciones inversas, conteos y límites de uso.
- Commit: `66b0b3bb5b59aa4023d89fb21f1825beece0de28`.


### MAN-CP-MAN-UX-IMG-LOCK-001-M3-M4-RESULT
- Plan UX097 ampliado con el uso de lock/unlock en referencias del control remoto y checklist de M4.
- Commit: `b4d117f1df843a6bbd5e6f1dc54af097f431a230`.


### MAN-CP-MAN-UX-IMG-LOCK-001-M3-M4-RESULT
- Changelog actualizado con la extensión de iconos en M3/M4.
- Commit: `5c9bf46091c11d63910c8132c6ea7403b5ba2e4d`.


### MAN-CP-MANUAL-LOCK-UNLOCK-REGRESSION
- Regresión final: lock/unlock 1/1 en M3/M4/M7; 120 imágenes M1–M10 con alt, IDs únicos y div balanceados.
- Commit: `53937f27afc2d974ef9d62d00c6e05212efe05a5`.


### MAN-CP-MANUAL-LOCK-UNLOCK-REGRESSION
- Auditoría registra cobertura final de los iconos y la restricción de no generalizar a bomba/ignición.
- Commit: `4646aaf03e2975b1bfb9cb7d143c173827062dcb`.


### MAN-CP-MANUAL-LOCK-UNLOCK-REGRESSION
- Changelog actualizado con el resultado de la regresión final de los iconos.
- Commit: `9627b6b146552542f9a569fa1febdfb1fa104334`.


### MAN-CP-MANUAL-CONTINUITY-2026-12-02-LOCK-UNLOCK-EXTENSION
- **HEAD previo:** `37adbe3c3814e0bb939a8caa6ce5675c6c61bef1`. Se amplió la corrección lock/unlock después de revisar todas las referencias del control remoto en M2/M3/M4/M7.
- **Uso final de iconos:** M3 incluye leyenda bajo la imagen de controles; M4 los muestra en las filas de verificación de bloqueo/apertura; M7 los mantiene junto a las acciones de cierre/apertura. Cada uno de M3/M4/M7 tiene exactamente 1 lock y 1 unlock. No se atribuyen universalmente a bomba de combustible o ignición; esos casos requieren procedimiento explícito y evidencia OEM.
- **Regresión ampliada:** M1–M10 contienen 120 imágenes, 0 alt ausentes, 0 IDs duplicados y div balanceados en los diez módulos. WebP compuesto sin referencias; CSS productivo conserva `.remote-control-icon`.
- **Commits funcionales adicionales:** M3 módulo `e6af900fe8e5ec6579892b573557ec33d57b3a8f`, mockup M3 `ec2515ce2ea46c3a4b4f24ada0c7e0eef69a5533`; M4 módulo `e4f7f43588962207a6313ae64c4013c79fb0e936`, mockup M4 `43535392e20dbb1ba915bcaa5651a15cf34828f8`.
- **HEAD comprobado antes de este registro:** `37adbe3c3814e0bb939a8caa6ce5675c6c61bef1`; status combinado vacío; workflows push asociados: ninguno.
- **Divergencia con main:** `main` SHA `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`; rama de trabajo divergida, 1634 ahead / 4 behind. No se modifica ni fusiona `main`.
- **Siguiente:** continuar UX096-A con brechas M1/M10 solo cuando se disponga de fuente oficial/derechos y resolver UX096-C/D con fuentes verificables. QA visual, teclado y lector de pantalla sigue pendiente de navegador autorizado. Los bloqueos P0/OEM permanecen abiertos.


### MAN-CP-MAN-UX-PARTV-IMG-006E — reconciliación documental
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- HEAD previo verificado: `e209156c8cce4402108fccead34d36afe84c8e76`; árbol base `bb22136a77c0aff5da3132afb21ecdc8c41a1c0b`.
- Tarea MAN-UX-PARTV-IMG-006E, plan UX103.
- Se auditaron los blobs de matriz, checkpoint, tareas, auditoría y changelog antes de editar. La matriz original queda respaldada por blob `99617afbdb2034d50403377a183c097d451a2657` en el historial Git.
- Cambio: image13 compuesta se marca excluida por extracción errónea; los PNG individuales lock/unlock quedan como referencias válidas. image14 se marca integrada en M7 como `m7_testigo_motor.webp` (MAN-UX-PARTV-IMG-006C).
- QR: embeds ya insertados; QA real de reproducción/disponibilidad sigue pendiente. Figuras técnicas no validadas permanecen restringidas por OEM/técnico/derechos.
- No se modifica código, CSS, JavaScript ni assets. Sin cambios en main.
- Validación prevista: releer todos los archivos después del commit, verificar el HEAD y el diff. QA visual de navegador no disponible y no se declara.
- Próximo: continuar con la siguiente tarea editorial/UX P1 independiente; mantener bloqueos OEM y QA visual explícitos.


### MAN-CP-MAN-UX-EDITORIAL-001-C2-REVIEW
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`.
- HEAD previo verificado: `68861c3dc4afe69e4123b5bd779a0fe9db2dc008`.
- Se continuó la tarea C2 ya implementada; no se reinició ni se modificaron los mockups.
- Revisión estática independiente: M2 15/15 imágenes y M4 17/17; todas las rutas existen en el árbol Git, alt no vacíos, 0 IDs duplicados, etiquetas comprobadas balanceadas y media query móvil presente.
- M2 incluye 2.3.2/2.3.3; M4 incluye tendido, ubicación/fijación, protocolo GV300 sin pinouts, evidencia y checklist 4.4.1–4.4.5.
- Code Review estático: 0 bloqueantes detectados en el alcance revisado. No equivale a parser HTML5 ni QA de navegador.
- Pendientes: visual desktop/móvil, teclado y lector de pantalla en navegador autorizado; UX101 continúa abierta por otras tareas y validaciones.
- Próximo: continuar el siguiente pendiente editorial/visual seguro, sin tocar procedimientos OEM bloqueados.


### MAN-CP-MAN-UX-EDITORIAL-001 — regresión estática global de mockups
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`. HEAD previo: `b129c84430441d968cff7064ff6e89779a2ee285`.
- Se inspeccionaron los diez mockups HTML mediante recuperación directa de GitHub y comparación de referencias contra el árbol recursivo del commit.
- Resultado: 10/10 viewport meta y media query móvil; 0 rutas de imagen inexistentes; 0 alt ausentes/vacíos; 0 IDs duplicados; etiquetas estructurales comprobadas balanceadas en M1–M10.
- Conteos brutos img: M1 0, M2 15, M3 33, M4 17, M5 27, M6 1, M7 10, M8 0, M9 0, M10 0. Incluyen iconos inline y no equivalen a imágenes informativas.
- QA estática PASS. No equivale a parser HTML5, QA visual de navegador, pruebas de teclado o lector de pantalla.
- README.md no existe en el árbol de la rama; no se sustituye por documentación supuesta. Normas vigentes leídas.
- Siguiente: continuar tareas editoriales no dependientes de OEM; la matriz de navegador permanece pendiente de entorno autorizado.


### MAN-CP-MAN-UX104-CHROMIUM-AUTOMATION
- Fecha: 2026-12-02. Rama `redesign/manual-ux-2026-11-30`; HEAD previo `42c22eb1ef7d82b24b1dca24c6af222e51983e30`.
- Auditoría: diez mockups; Actions disponible; sin Playwright previo ni package.json raíz.
- Implementación: workflow Chromium/Playwright; servidor HTTP; matriz 10×4 viewports (360/390/768/1366).
- Capturas e informes JSON/Markdown como artefacto de 14 días. Falla ante overflow, imagen rota, alt ausente, error JS, HTTP o recurso local fallido.
- Sin cambios en módulos productivos, CSS, mockups ni assets.
- QA real queda abierta hasta verificar el workflow y revisar artefactos. Próximo: corregir hallazgos y después revisar teclado/lector de pantalla.


### MAN-CP-MAN-UX104-CHROMIUM-ROUND1
- Run `47004581380` completado con Chromium real. 40/40 ejecuciones, artefacto `15670963673` publicado.
- FAIL inicial: 3 desbordamientos exclusivamente M5 (360/390/768 px); 0 imágenes rotas, 0 alt ausentes, 0 errores JS. Evidencia e informe descargados e inspeccionados.
- Causa localizada en imágenes dentro de `.tool .media` no limitadas por CSS del mockup; `.tool-media img` ya tenía restricción, `.tool .media img` no.
- Corrección M5 delimitada a CSS del mockup y ampliación de diagnóstico de elementos desbordados en Playwright.
- Próximo: repetir 40 pruebas, inspeccionar el artefacto; después continuar QA funcional/teclado. No declarar PASS aún.


### MAN-CP-MAN-UX105-NAVIGATION-QA
- Fecha: 2026-12-02. Rama `redesign/manual-ux-2026-11-30`.
- Se inicia tarea independiente de QA UX099: pruebas reales Chromium para índice/TOC, menú responsive, ARIA, foco, Escape, Tab/Shift+Tab, enlaces profundos M1/M3 y retorno al índice.
- Script `scripts/qa/navigation-manual.cjs`; job separado `chromium-navigation` en workflow `qa-visual-manual.yml`.
- Viewports 360/1366; acceso profundo M3 390. Reporte JSON/Markdown y capturas en artefacto Actions.
- No se modifican scripts productivos de navegación ni HTML/CSS.
- Estado: automatización incorporada; pendiente ejecución y revisión. Lector de pantalla requiere validación manual.


### MAN-CP-MAN-UX105-HARNESS-FIX
- Run `47005115410` detectó fallo del propio test harness al usar Element serializado fuera del navegador. Se cambia a booleanos calculados dentro de `page.evaluate()`; no se cambia código productivo.
- Pendiente repetir job Chromium navegación y validar resultados funcionales.


### MAN-CP-MAN-UX105-HARNESS-FIX-2
- Run `47005343455`: el test llegó a la verificación del deep link M3 y falló por devolver Element en vez de estado serializable. Se corrige a `ready/buttonFound/expanded/panelOpen` calculados en página.
- No se modifica código productivo. Pendiente reejecución.


### MAN-CP-MAN-UX104-UX105-CHROMIUM-FINAL
- Fecha: 2026-12-03. Rama `redesign/manual-ux-2026-11-30`.
- Run final `47005493436` SUCCESS, commit probado `51d35d7fcedd991dc7251db0d9f1d5269b8b4d60`.
- UX104: Chromium responsive M1–M10, 40/40 PASS en 360/390/768/1366 px. 0 overflow, 0 imágenes rotas, 0 alt ausentes, 0 errores JS, 0 HTTP/fallos locales. Artefacto `15672181056`.
- Defecto M5 corregido en mockup: imágenes `.tool .media` restringidas al ancho de tarjeta; captura móvil inspeccionada.
- UX105: navegación/teclado, 21/21 PASS: TOC 10 módulos/60 enlaces, ARIA, foco, Escape, Tab/Shift+Tab, enlaces profundos M1/M3, acordeón, aria-current y retorno al índice. Artefacto `15671821388`.
- Las primeras dos ejecuciones UX105 detectaron errores del harness al serializar Element; corregido y verificado en la ejecución final. No se cambió código productivo.
- Pendiente global UX101: lector de pantalla, contraste/WCAG y revisión manual de reproductores/estados interactivos.
- Rama `main` no modificada. No fusionar la rama divergida.


### MAN-CP-MAN-UX100-PRODUCTION-FIGURE-QA
- Se amplía `scripts/qa/visual-manual.cjs` para verificar la figura SVG del multímetro y su leyenda en el módulo M5 productivo a 360/768/1366 px.
- Verifica clase `figure-block-context`, leyenda adyacente debajo de la figura, ausencia de float, carga del SVG, overflow y errores JS; genera tres capturas adicionales.
- Estado: test incorporado; ejecución Chromium pendiente. Sin cambios productivos.


### MAN-CP-MAN-UX100-FIGURE-TEST-CRITERION
- Run `47005956821`: M1–M10 mockups 40/40 PASS; M5 productivo leyenda debajo/adyacente, float none, SVG cargado y sin overflow en 360/768/1366.
- El test falló al exigir `figure-block-context`; por relación de aspecto horizontal, el algoritmo usa `figure-block-horizontal`, que también cumple el diseño en bloque.
- Se acepta cualquiera de las dos clases de bloque y se mantienen verificaciones de posición/float/carga/overflow. Sin cambios productivos.


### MAN-CP-MAN-UX100-FIGURE-CAPTION-CLOSED
- Fecha 2026-12-03. Run Chromium `47006495244` SUCCESS; commit bajo prueba `5659caa7ef5e2e4910eea3e750907d0f57f9ee84`.
- 43/43 PASS: 40 mockups M1–M10 × cuatro viewports + M5 productivo 360/768/1366.
- M5 SVG multímetro cargado; `figure-block-horizontal`, float none; leyenda inmediata debajo en los tres viewports; sin overflow ni errores JS.
- Captura móvil inspeccionada; artefacto `15671372944`. MAN-UX-IMG-FLOW-003 cerrada en su alcance. No se modificó HTML/CSS productivo ni image-layout.js.


### MAN-CP-MAN-UX105-DEEP-LINK-COVERAGE
- Se amplía `navigation-manual.cjs`: enlaces profundos a primer acordeón de M1–M10, HTTP/hash/ARIA/panel y diez capturas a 390 px.
- M1 incluye teclado Enter/Space y retorno real al índice. Pendiente ejecutar Chromium; no se cambia navegación productiva.


### MAN-CP-MAN-UX105-NAVIGATION-FINAL
- Run `47007025735` SUCCESS, commit bajo prueba `040f57adc23d4e435c3849cf5a39ef5fe6b514c0`.
- 45/45 PASS: TOC 10/10 módulos y 60 enlaces; menú móvil ARIA/foco/ciclo Tab/Shift+Tab/Escape; M1 Enter/Space y retorno al índice; deep links M1–M10 10/10 HTTP 200 con hash y acordeón abierto; 0 excepciones JS.
- Artefacto `15671498014`; diez capturas deep-link a 390 px.
- MAN-UX105 cerrada en alcance automatizado. Lector de pantalla y WCAG requieren revisión manual.


### MAN-CP-MAN-UX106-AXE-AUDIT
- Se añade job Chromium + axe-core para index y M1–M10 a 390/1366 px (22 escaneos); módulos con acordeones expandidos.
- Reglas WCAG 2.0/2.1 A/AA y best-practice; reporta violaciones por impacto e incomplete; críticas/serias bloquean.
- Sin cambios productivos. Ejecución pendiente.


### MAN-CP-MAN-UX106-M6-HEADING-FIX
- Run `47007561701`: 22 escaneos axe-core; 0 critical/serious, 1 moderate heading-order en M6 (360? no: viewports 390/1366).
- Se cambia a h2 el primer subencabezado de los acordeones 6.6 y 6.7; regla CSS `.m6-subheading` mantiene tamaño visual 1.15rem. Blob M6 previo `e7bf2f0c0cfbed71edb98d7424b4f8d871d2cf18`.
- `color-contrast` y `frame-tested` permanecen incomplete en determinados estados; el script ahora guarda nodos y targets para análisis. Sin cambios técnicos.
- Pendiente repetir axe y revisar incomplete.


### MAN-CP-MAN-UX-QA-WORKFLOW-TRIGGERS
- El workflow de QA ahora se dispara también ante cambios en `modulos/**`, `assets/css/**` y `assets/js/**`, además de scripts, mockups y workflow. Esto garantiza que cambios productivos relevantes vuelvan a ejecutar responsive, navegación y axe-core.
- Sin cambios funcionales en la aplicación.


### MAN-CP-MAN-UX106-AXE-ROUND2
- Run `47008111448`: 22 escaneos; 0 violaciones axe confirmadas en index y M1–M10, 390/1366 px. La violación moderada heading-order de M6 desapareció tras h2 semánticos.
- Incomplete: color-contrast en M5/M7/M9/M10 móvil por background no determinable debido a superposición; frame-tested en cuatro iframes YouTube de M7 cross-origin.
- El script añade scroll al top antes de axe y verificación de title en iframe; repetir y revisar manualmente incomplete.


### MAN-CP-MAN-UX106-AXE-ROUND3
- Run `47008489517` SUCCESS; 22 escaneos axe-core index/M1–M10 × 390/1366 px; 0 violaciones confirmadas. La jerarquía M6 corregida ya no genera heading-order.
- Incomplete restantes: M7 frame-tested en cuatro iframes YouTube cross-origin (todos con title); M10 color-contrast en cuatro celdas móvil. Cálculo con colores declarados CSS: texto 14.82:1, encabezado 13.57:1; falta comprobación renderizada manual.
- Scroll al top elimina incomplete de contraste M5/M7/M9. Reporte/artifact `15673022955`.
- MAN-UX106 sigue REVIEW por lector de pantalla y contenido de iframes; no declarar accesibilidad integral.


### MAN-CP-MAN-UX107-PRODUCTION-RESPONSIVE
- Se amplía suite Chromium a M1–M10 productivos en 390/1366 px (20 ejecuciones), todos los acordeones abiertos e imágenes cargadas.
- Se registran overflow, HTTP, imágenes rotas, alt ausente, acordeones, errores JS y recursos locales; alt vacío es permitido para decorativas.
- Capturas full-page por módulo y viewport. Pendiente ejecutar y corregir hallazgos confirmados.


### MAN-CP-MAN-UX107-PRODUCTION-RESPONSIVE-FINAL
- Run `47009179316` SUCCESS; 63/63 ejecuciones PASS: 40 mockups M1–M10, 3 figura/leyenda M5 productivo, 20 módulos productivos M1–M10.
- Producción 390/1366 con todos los acordeones abiertos: 0 overflow, 0 imágenes rotas, 0 alt ausentes, 0 JS errors, 0 recursos locales fallidos. Alt vacío permitido para decorativas.
- Artefacto `15673493511` contiene 63 capturas/reportes. MAN-UX107 cerrada en alcance automatizado.
- MAN-UX106 permanece REVIEW: 0 violaciones axe confirmadas, pero iframes M7 y contraste M10 requieren revisión manual; lector de pantalla no evaluado.


### MAN-CP-MAN-UX108-IMAGE-DIMENSIONS
- Se amplía suite visual para medir dimensiones renderizadas de `.img-container img`, excepciones de formularios/infografías, warning icons y remote-control icons en producción M1–M10 a 390/1366 px.
- Criterios: imágenes estándar 260px/object-fit contain; warning 34×34; remote 24px alto/máx ancho 24px. Ejecución pendiente; sin cambios CSS.


### MAN-CP-MAN-UX108-REMOTE-ICON-FIX
- Run `47010051794`: alturas estándar 260px y warning 34×34 correctos; dos lock/unlock inline de M3 se renderizaron 203×260 por especificidad de `.img-container img` sobre `.remote-control-icon`.
- Se añade override `.img-container img.remote-control-icon` para 24px/inline; script excluye iconos de la regla de altura estándar.
- Pendiente repetir QA completa; no cambia recursos ni texto.


### MAN-CP-MAN-UX-AUDIT-RESTORE
- Se restaura `documentos/gestion/Auditoría.md` desde la versión previa a la actualización MAN-UX-IMG-HEIGHT-002 y se añade al final el hallazgo de especificidad CSS M3. Se conserva por separado el registro de tareas en `Tareas_activas_7.md`.
- Auditoría restaurada desde blob/versión anterior al commit `efcab333c62458d05d3b191b9f40ededdb60ceeb`; no se pierde historial ni cambios de tareas.


### MAN-CP-MAN-UX108-DIMENSIONS-FINAL
- Run `47010605291` SUCCESS; 63/63 PASS. M1–M10 productivos 390/1366: imágenes estándar 260px; excepciones auto; warning icons 34×34; lock/unlock M3 20×24.
- Corrección CSS específica `.img-container img.remote-control-icon` confirmada; 0 discrepancias, overflow, imágenes rotas, alt ausentes, JS errors o fallos locales.
- Artefacto `15675376137`; MAN-UX108 y MAN-UX-IMG-HEIGHT-002 cerradas.


### MAN-CP-MAN-UX109-SEARCH-START
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- HEAD de inicio verificado: 2017b0e688ca86d43aa6dcca0fbb5c24ddb3b997; tree: c193375b3a7131dd785ccc92a3271893cf0d2346.
- Se registra MAN-UX109: barra de búsqueda en la parte superior del panel lateral de portada y módulos.
- Auditoría inicial: #manual-sidebar y #manual-toc existentes; navigation.js genera dinámicamente los temas M1–M10; CSS usa drawer móvil y sidebar sticky de escritorio.
- No se modifica código ni contenido técnico. La búsqueda por títulos/temas frente a texto completo queda por definir durante investigación.
- Plan: documentos/gestion/Plan_implementacion_UX109.md; tarea: documentos/gestion/Tareas_activas_11.md.
- Siguiente: investigación, auditoría detallada de módulos y diseño verificable antes de implementar.


### MAN-CP-MAN-UX106-INCOMPLETE-TRIAGE
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. HEAD previo: 8bcc153a487a4716a1b07f9668e8dedd46d4570b.
- Artefacto 15673022955 inspeccionado directamente. 22/22 escaneos HTTP 200; 0 violaciones axe; 0 errores JS.
- M10: contraste triageado con estilos declarados y captura: texto 14.82:1, encabezados 13.57:1. Sin cambio CSS; incomplete se explica por detección de fondo parcialmente oculto en tabla desplazable.
- M7: cuatro iframes YouTube tienen title descriptivo; axe no accede a contenido cross-origin. Subtítulos/controles y lector de pantalla real siguen pendientes.
- UX106 permanece REVIEW; no se declara certificación WCAG ni accesibilidad integral.
- Siguiente: validación manual de reproductores y lector de pantalla; continuar tareas UX independientes sin modificar elementos sin evidencia.


### MAN-CP-MAN-UX109-AUDIT-DESIGN
- Fecha: 2026-12-02. Rama redesign/manual-ux-2026-11-30. HEAD previo: 938a7a7e70987ccf2ba5fd5ce7994ed42f38ed83.
- Auditoría ampliada M1–M10: paneles laterales homogéneos; TOC dinámico; IDs tema-mN-i asignados en runtime; rutas relativas distintas para portada y páginas internas.
- Diseño propuesto: búsqueda local de texto completo por acordeón, normalizada sin tildes, ocho resultados, fragmento de coincidencia y navegación al acordeón; incluir bloques identificados externos a paneles.
- Integración propuesta sin editar diez HTML: formulario y resultados inyectados por navigation.js; estilos centralizados; ciclo de foco del drawer ampliado para input.
- Limitación: no hay búsqueda web general disponible; se basa el diseño en arquitectura y QA del proyecto sin atribuir fuentes externas.
- Siguiente: respaldar archivos y comenzar implementación mínima con pruebas Chromium.


### MAN-CP-MAN-UX109-IMPLEMENTATION-START
- Fecha: 2026-12-02. Rama redesign/manual-ux-2026-11-30. HEAD previo: cd0fd311921eb3c6527a601fb1f64b8e182e06df.
- Respaldos exactos: navigation.js `7b957f4602792be39a7fc58cb56101daa70f6ae3`; style.css `9ebd45672f0674e2f9db372f644449d23376e031`; navigation-manual.cjs `6a049aa5a5fc848fe73fd2d1a4e938e7c3729f5d`.
- Se inicia implementación de búsqueda completa cliente, normalizada, con resultados por sección y enlaces hash; se integra en sidebar por JS/CSS sin editar diez módulos.
- Se amplía QA de navegación para búsqueda, foco y deep link. Pendiente ejecutar workflow Chromium, comparar respaldos y Code Review.


### MAN-CP-MAN-UX109-QA-HARNESS-FIX
- Fecha: 2026-12-02. Rama redesign/manual-ux-2026-11-30. HEAD previo: e3cc3ad1a2c21a028ea0e0c209e62e308ca645d9.
- Run 47012765030: navegación falló por harness, al crear searchPage después de cerrar Chromium; no es defecto de producto confirmado.
- Se mueve la prueba de búsqueda dentro del try y antes del finally. Se añaden resultados por título de módulo y fragmento centrado en coincidencia.
- Próximo: repetir workflow completo; revisar navegación, responsive y axe-core.


### MAN-CP-MAN-UX109-QA-INITIAL-PASS
- Fecha: 2026-12-02. Rama redesign/manual-ux-2026-11-30. HEAD previo: e75b2e0bada08a85b56fc9041a2f6643424142a6.
- Run 47013127136: navegación 52/52 PASS; responsive 63/63 PASS; axe-core 0 violaciones confirmadas; Pages build/deploy SUCCESS.
- Búsqueda sin tildes y deep link desde portada a M2 comprobados; acordeón destino expandido.
- Captura desktop inspeccionada: buscador aparece arriba del panel lateral. Se añade verificación focal del drawer móvil con resultados antes del cierre definitivo.


### MAN-CP-MAN-UX109-COMPLETE
- Fecha: 2026-12-02. Rama redesign/manual-ux-2026-11-30. HEAD previo: 9b800286bd42a8fcb078e0d28f7062989e99ee7a.
- MAN-UX109 cerrada: búsqueda completa en panel lateral M1–M10 e índice.
- Run 47013527856 SUCCESS: 53/53 navegación, 63/63 responsive, axe-core 0 violaciones confirmadas, Pages build/deploy SUCCESS.
- Screenshot móvil search-open-390.png inspeccionado: buscador y resultados dentro del drawer 390px, sin overflow. Búsqueda sin tildes y navegación a acordeón M2 comprobadas.
- Artefactos: navegación 15675523022; axe 15675503328; responsive 15675392633.
- Siguiente tarea: MAN-UX106 — evaluación manual de iframes/reproductores M7 y lector de pantalla. Mantener REVIEW hasta pruebas reales.


### MAN-CP-MAN-QA-CONSOLIDATION
- Fecha: 2026-12-02. Rama redesign/manual-ux-2026-11-30. HEAD previo: ff45c7baf93ba58e6d44ca278df5cc85fd1cc70c.
- Run 47013527856 SUCCESS: 53/53 navegación, 63/63 responsive, axe-core 22 escaneos con 0 violaciones, Pages build/deploy SUCCESS.
- MAN-UX104, MAN-UX105, MAN-UX107, MAN-UX108, MAN-UX-HEIGHT-002 y QA de C2 M2/M4 cerradas en alcance automatizado; MAN-UX-IMG-074 validada visualmente en M7.
- M3/M7 remote icons 20×24 px; warnings 34×34 px; imágenes editoriales 260 px; cero discrepancias.
- MAN-UX109 cerrada en commit ff45c7baf93ba58e6d44ca278df5cc85fd1cc70c.
- MAN-UX106 sigue REVIEW por iframes cross-origin M7, incomplete M10 y lector de pantalla real. UX101/EDITORIAL-001 mantienen validación manual de lector de pantalla/reproductores.
- Próximo: avanzar UX101/UX106 solo con entorno real de lector de pantalla y revisión de reproductores; no declarar WCAG integral.


### MAN-CP-MAN-UX110-117-REGISTER
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`. HEAD de inicio: `86ad6b2a5861f49e6869ae47b8916d2e01c3da8c`; tree: `b3669d49e5c5023baf67e69aebaf07e6e2566fec`.
- Se registran MAN-UX110–MAN-UX117 en `documentos/gestion/Tareas_activas_12.md`; plan: `documentos/gestion/Plan_implementacion_UX110.md`.
- Auditoría inicial confirmada en M3/M7, CSS global, `image-layout.js`, navegación final, pipeline DOCX y matrices existentes. Detalles y riesgos en `Auditoría.md`.
- Hallazgos clave: EPC horizontal 1280×520 hereda altura global 260 px; pasos de preparación/encendido M3 y sus imágenes están separados; CSS añade fondo oscuro/padding a PNG lock/unlock; agrupador de imágenes no reconoce listas; falta navegación anterior/siguiente común; formulario/orden tienen máximos CSS distintos; paridad de siete DOCX aún no demostrada.
- BMW/EPC queda bloqueado hasta fuente OEM/modelo exacto; no insertar nomenclatura no verificada.
- Investigación externa no disponible en herramientas de esta sesión; limitación registrada.
- No se modificó HTML/CSS/JS ni los DOCX. Próximo: MAN-UX110/111, inventario visual y respaldo exacto antes de implementar.


### MAN-CP-MAN-UX110-111-M3-IMPLEMENTATION
- Fecha: 2026-12-03. Rama `redesign/manual-ux-2026-11-30`. HEAD previo: `f45417d343283e76c64550d20319ee0758ead22c`.
- Respaldos exactos: M3 `01164f22af7367038ec88d84877c3d8140f6a7e9`; CSS `dbc4b97219c5247c99c1b913650d36121c5710ec`; QA visual `b4ce6953c539718160d9dd18763076464cba4d34`.
- MAN-UX110/111 iniciadas en M3: pasos de preparación/encendido enlazan texto e imágenes dentro del mismo elemento de lista; orden de medios verificado en harness; figuras compactas 120px escritorio/88px móvil.
- Orden de trabajo y procedimiento de recepción comparten límites CSS 680×900; EPC limitado a 112×46px.
- BMW/EPC no se modifica sin evidencia OEM.
- QA Chromium pendiente; no declarar aprobado hasta inspeccionar capturas y obtener workflow PASS.


### MAN-CP-MAN-UX112-IMPLEMENTATION
- Fecha: 2026-12-03. HEAD previo: `89a0711beac06c1ce84bc2f803401b075af2863d`.
- Respaldo CSS `45e781867c0aec2d9f73214fcaaad17c831d0ce1`; QA `a1c13fdff9553297c956f25a99082a2ece73c6cb`.
- MAN-UX112: eliminado fondo oscuro/padding/radio de los PNG Lock/Unlock mediante CSS; se conserva 24px inline. Harness verifica transparencia y tamaño. PNG originales intactos.
- QA Chromium y revisión visual pendientes.


### MAN-CP-MAN-UX110-111-SIZE-REVIEW
- Revisión del diff detectó que el override final del formulario aún fijaba max-height 1100px. Corregido a 900px para igualar la infografía de recepción; QA ahora compara ambos límites.
- Pendiente repetir workflow con el HEAD actualizado.


### MAN-CP-MAN-UX113-IMPLEMENTATION
- Fecha: 2026-12-03. HEAD previo: `f28321855c9fa5a4ba40ffeaa66764b206977e92`.
- Respaldos: navigation.js `f640dcc5d44ecdd8afb43e557f358ddec1c87acd`; CSS `2ae8d12962b20dfe66cb7e50fab742498eddba49`; QA `feb98bb0a972278659bde7c4f08a9b6bd8a0323b`.
- MAN-UX113 implementada en `navigation.js`: barra dentro de `main`, labels «Anterior», «Volver al inicio», «Siguiente»; M1/M10 ocultan dirección no aplicable. Se eliminan bloques antiguos duplicados.
- QA valida 10 módulos y navegación M5→M6→M5. Resultado de workflow pendiente.


### MAN-CP-MAN-UX110-111-QA-TRIAGE
- Run 47021246910: 63 ejecuciones, 3 fallos M3 (EPC contado como estándar; max-width móvil distinto para procedimiento/formulario).
- Capturas M3 móvil y escritorio inspeccionadas: las imágenes están asociadas a sus pasos; EPC está visualmente reducido; sin overflow observado.
- Ajustes: EPC añadido a excepciones de tamaño estándar; reglas compartidas de procedimiento/formulario aplican límites idénticos en móvil y escritorio.
- Repetir suite completa antes de cerrar.


### MAN-CP-MAN-UX112-113-COMPLETE
- Fecha: 2026-12-03. HEAD validado: `3ca871c1249e4598f36933057c67a7ce13ccb30c`.
- Run 47021804830 SUCCESS: responsive 63/63 PASS; navegación/teclado 105/105 PASS; axe-core 22 escaneos, 0 violaciones confirmadas; Pages build/deploy SUCCESS.
- MAN-UX112 cerrada: iconos Lock/Unlock transparentes sin fondo/padding/radio CSS.
- MAN-UX113 cerrada: anterior/siguiente/volver al inicio en diez módulos; M5→M6→M5 probado; M1/M10 sin enlaces de extremo inválidos.
- Capturas M3 390px y 1366px inspeccionadas. MAN-UX110/111 continúan en curso para revisión de otras imágenes/procedimientos.
- MAN-UX114/117 inician segunda ronda de tipografía/títulos; QA pendiente.


### MAN-CP-MAN-UX114-117-SECOND-PASS
- Fecha: 2026-12-03. HEAD previo al registro: `23d1ce44c1f85d150c787a923952b2a81f7bc419`.
- MAN-UX112 y MAN-UX113 cerradas según run 47021804830: 63/63 visual, 105/105 navegación, axe 22 escaneos/0 violaciones, Pages SUCCESS.
- MAN-UX114/117 avanzan: títulos M4/M7/M8/M9 simplificados; tarjetas de pasos M3/M8/M9 alineadas a izquierda; párrafos mantienen justificación y guionado.
- Commit de producto `23d1ce44c1f85d150c787a923952b2a81f7bc419`; QA completo pendiente.


### MAN-CP-MAN-UX114-117-115-PROGRESS
- Fecha: 2026-12-03. HEAD previo: `eafc0b15972564444b689fe613438a12fa9528f4`.
- MAN-UX114/117: commit 23d1ce4; run 47023437636 PASS (63 responsive, 105 navegación, axe 22/0); Pages SUCCESS en 47023560829. Capturas M3/M9 móviles inspeccionadas.
- MAN-UX115: comparador Word→HTML añadido. SHA de los siete DOCX fuente coinciden con commit c3307d8 del artefacto extracción #29. Run inicial 47023860214 se bloqueó en integrador de infografía M3 por CSS no relacionado; extracción había terminado 549 filas/0 errores.
- Workflow ajustado con modo [parity-only] para saltar integradores y generar el reporte; run 47024196537 pendiente.


### MAN-CP-MAN-UX115-PARITY-OPT
- Fecha: 2026-12-03. HEAD previo: `4953cfed99f4da69a53262a28d1b0be31dab1b4c`.
- La primera ejecución del comparador quedó más tiempo del previsto en el cálculo difuso. Se optimiza el algoritmo: normalización y tokens precalculados por bloque HTML; cobertura de términos en lugar de SequenceMatcher repetido.
- El reporte mantiene estados candidatos y requiere revisión humana; no cambia los umbrales ni importa contenido automáticamente.
- Run parity-only anterior 47024196537 sigue ejecutándose sobre su SHA inmutable; esta optimización se probará en la nueva ejecución.


### MAN-CP-MAN-UX115-PARITY-OPT-2
- Fecha: 2026-12-03. HEAD previo: `9df547040a117fa51a0058eac5f1127065a8c1fa`.
- Se optimizó el comparador para precalcular tokens y medir cobertura de términos, eliminando SequenceMatcher repetido sobre cientos de miles de pares.
- Se amplía la condición parity-only para reconocer el término «paridad» en el mensaje del commit, evitando que se ejecuten integradores de imágenes ajenos a la auditoría documental.
- Próxima ejecución con commit [parity-only] pendiente.


### MAN-CP-MAN-UX115-PARITY-FIX
- Fecha: 2026-12-03. HEAD previo: `0a6afef4f4f8047e4f7f590280ca01ac35584276`.
- Run 47024825809 llegó a la nueva auditoría, pero falló con NameError: tokens no definido debido a una sustitución incompleta del optimizador. Se corrigen las referencias a words() y se reemplaza el cálculo difuso por cobertura de términos precalculados.
- Run parity-only nuevo con commit [parity-only] pendiente. El comparador sigue siendo candidato y exige revisión humana.


### MAN-CP-MAN-UX115-PARITY-RUN
- Fecha: 2026-12-03. HEAD de código: 3ce7e93bac558840aefcbb772798ea41c2aaf256.
- Se corrigió el TypeError del resumen del comparador Word→HTML convirtiendo el índice de bloque a cadena.
- El run 47030790947 confirmó extracción correcta (549 filas, 0 errores), pero ejecutó integrador M3 y falló antes del comparador.
- Se incorporó marcador [parity-only] reconocido por el workflow para omitir integradores; run 47031072302 pendiente.
- No cerrar MAN-UX115 hasta obtener TSV/Markdown y revisar manualmente candidatos.
- Próximo: completar auditoría de paridad, después continuar la revisión contextual y dimensional de imágenes M1–M10.


### MAN-CP-MAN-UX115-PARITY-COMPLETE
- Fecha: 2026-12-03. HEAD de código y docs previo: 39942bea1b399a783938e559a32e8c61aee15b09.
- Run 47031072302 SUCCESS; 1,649 bloques Word→HTML comparados; artefacto 15683977547 con TSV/Markdown.
- Totales heurísticos: 79 exactos, 327 probables, 464 revisar paráfrasis y 779 posibles omisiones. La clasificación no equivale a omisión real; se detectaron índices, dedicatorias, direcciones y encabezados como falsos positivos.
- MAN-UX115: auditoría automática completada; revisión humana pendiente. No se importó texto automáticamente.
- Próximo: revisar contenido técnico operativo vigente en Partes III/VI/VII; verificar contexto de imágenes, seguridad, vigencia y fuentes antes de integrar.


### MAN-CP-MAN-UX115-HUMAN-REVIEW-START
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`. HEAD de inicio: `ab3060440209e3b320ce9d172728fbef0d5bf27e`; tree: `58698845d8ed6c0f599122596c19f3b698deeae3`.
- Estado Git verificado: la rama está 1,695 commits ahead y 4 behind `main`, con historial divergente; merge-base `da34f3ba9d74379eb037f2c60972ab6edcc26551`. No modificar, mergear ni rebasar `main`.
- Se descargó el artifact `15683977547` del run `47031072302`; el informe compara 1,649 bloques. Totales corregidos: 79 exactos, 327 probables, 464 paráfrasis, 779 posibles omisiones heurísticas.
- Revisión contextual inicial: Parte III (153 bloques), VI (121) y VII (816) cotejadas con M2/M3/M4/M7/M10. Se identifican correcciones técnicas candidatas en M3, restricción de procedimientos de bloqueo sin evidencia OEM y bloqueo editorial de instrucciones de ocultamiento/secreto de micrófono.
- Candidatos pendientes de clasificación exhaustiva: 97 Parte III, 106 Parte VI, 665 Parte VII. No se modificó código productivo.
- Documentos de esta fase: `Auditoria_MAN-UX115_Revision_Humana_2026-12-02.md`, `Plan_revision_MAN-UX115.md`, actualización de `Tareas_activas_12.md`.
- Próximo: completar Parte III, validar fuentes técnicas/privacidad y definir correcciones acotadas con blob SHA de respaldo.


### MAN-CP-MAN-UX115-PART-III-VOLTAGE-FIX
- Fecha: 2026-12-02. HEAD de inicio: `90274fda1d2fbc2df1a7e6814274853e836ea97d`; tree: `aba7fff6a668cace3396b2d98166be21bffa9e6a`.
- Respaldo exacto de `modulos/modulo3.html`: blob SHA `19502593825e9f8c19fb80f87420b222a3d66760`.
- Se corrigen tres bloques de texto: tensión/capacidad de baterías en serie/paralelo; indicador de voltaje del tablero y toma de encendedor; prohibición de inferir tensión por brillo del probador y medición con multímetro.
- No se modifica la recomendación general sobre desconexión de batería porque requiere criterio OEM; tampoco pinouts, relés, cableado ni métodos de bloqueo.
- Diff y Code Review estáticos pendientes de verificación final; el workflow `qa-visual-manual.yml` debe ejecutarse por cambio en `modulos/**`.


### MAN-CP-MAN-UX115-PART-III-TRIAGE-QA
- Fecha: 2026-12-02. HEAD probado: `aaa5f078d0dc5bb88ee4a1b0e7db5ed34cd93887`.
- Parte III: 97 candidatos mapeados por rangos. Inspección M3, higiene/desmontaje M6, cableado M4 y señales/relés M7 ya cubren los principales temas. No importar contenido duplicado ni indicaciones de lubricantes, herramientas metálicas, calibres, cortes o esquemas específicos no validados.
- QA run `47033029606`: SUCCESS. Navegación 105/105; responsive 63 ejecuciones y 0 incidencias; axe 0 violaciones y 0 críticas, pero estado REVIEW por 4 iframes de vídeo M7 (incomplete en 390/1366) y contraste incompleto M10 a 390 px.
- No se localizó lista Beta independiente en 472 rutas del árbol; pendiente documental.
- Próxima etapa: añadir a M7 el criterio seguro que separa aptitud de ubicación GPS y bloqueo remoto. Mantener `main` intacta.


### MAN-CP-MAN-UX115-PART-VI-SAFE-IMMOBILIZATION
- Fecha: 2026-12-02. HEAD de inicio: `143afd46024b74e97594fe82fa07cb0c45b4a60f`; tree: `de7154cf4d9b4162f8322a7e1a1a2e64bdf577cc`.
- Respaldo exacto M7: blob SHA `869f4245a8d39b591108abcb9d1eeb5286cc3142`.
- Se añade al bloque de advertencia de M7: ubicación GPS y bloqueo remoto son evaluaciones independientes; no improvisar cortes sin método documentado/validado para la variante exacta; no activar comandos que interrumpan el motor con el vehículo en movimiento y limitar inmovilización a condiciones seguras validadas con el vehículo detenido.
- No se incorporan listas de modelos ni métodos de corte de CDI/bobina de alta.
- Code Review y workflow Chromium pendientes; continuar con Parte VI y VII.


### MAN-CP-MAN-UX115-SLEEPMODE-SAFETY
- Fecha: 2026-12-02. HEAD de inicio: `cabbf6d23abd62c7413fd2eefbf05f02fb1e7ce7`; tree: `17fec651862212422645e1323be88a9b5766af39`.
- Respaldo exacto M7: `9e6491d303dc98e2e80ad0079f0327fe2fd66a90`.
- Se eliminan instrucciones genéricas para retirar/desconectar sensores o forzar pestillos con destornillador; si una puerta debe permanecer abierta, usar solo procedimiento OEM. Cierre remoto condicionado a procedimiento OEM, vehículo sin personas dentro y salida segura del técnico. Tiempo de reposo según fabricante, sin intervalo universal 3–5 minutos.
- Se corrige también la inferencia de que solo quedan activas líneas permanentes.
- QA y Code Review pendientes.


### MAN-CP-MAN-UX115-MICROPHONE-PRIVACY
- Fecha: 2026-12-02. HEAD de inicio: `68508256d9d6259484508036b78c97f6922f3bb6`; tree: `0078fb414e9514e4d4345d715d820839ee9ac510`.
- Respaldo exacto M2: blob SHA `e7a45ecd639fc13c6a1eb9ee2d6b1ded6a0f95aa`.
- Se añade requisito de autorización y cumplimiento de información/consentimiento o base legal aplicable a las personas captadas; la solicitud del cliente no sustituye esos requisitos. Se prohíbe la captación encubierta y se limita el acceso al audio a usuarios autorizados.
- No se incorporan instrucciones de ocultamiento ni pinouts nuevos.
- Code Review y QA pendientes.
