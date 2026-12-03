### MAN-CP-MAN-EDITORIAL-GPS-COMMANDS-001-IMPLEMENTED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Archivo: modulos/modulo1.html.
- Respaldo exacto pre-cambio: blob 5f694327d8831e39875a4ffb3971d54d9881e274.
- Se elimina exclusivamente el bloque «Configuración vía SMS (ejemplos estándar)», su introducción y los tres comandos AT+APN, AT+SERVER y AT+REPORT con sus descripciones.
- Se conserva la transición entre «Diferenciación de Usos» y «GPS vs. Rastreador», las definiciones IMEI/ICCID y las menciones generales de M6/M10.
- Diff local: solo rango auditado; no se modifican CSS, JS ni otros módulos.
- Próximo: búsqueda global M1–M10, Code Review y QA Pages/responsive. main intacta.



### MAN-CP-MAN-IMG-ALIGNMENT-001-AUDIT-START
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD auditado: 77b3320e5c31fe84950c327c3a074159463a5ec0; tree: a5576d57fc380c6facc385b50341117e97d2227b. main observada: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin modificaciones).
- MAN-EDITORIAL-GPS-COMMANDS-001: M1–M10 sin comandos SMS/AT; run 47135012339: navigation 115/115, responsive 67/67, axe 22 scans/0 violations; Pages 47135007485 SUCCESS.
- Auditoría y respaldos: M3 blob e445333b34cfc45a1f748b9c9d60444e18684ef9; CSS blob a7076183714c802902c3f299ed63e776a26b400f; QA script blob 1e53bb4bc8d60ffcf894f3b54405f1351be21dd2.
- MAN-IMG-SIZE-ALIGN-001: inventario nativo y divergencia CSS registrados; se unificarán límites visuales, sin rasterizar.
- MAN-IMG-FORM-REPLACE-001: comparación visual confirma duplicidad PNG/WebP; conservar WebP canónico, retirar presentación repetida, preservar PNG hasta búsqueda ampliada de consumidores.
- MAN-IMG-HEIGHT-001: CSS ya iguala las tres imágenes a 120px desktop/100px móvil; falta test calculado.
- MAN-REMOTE-ICON-COPY-001: frase redundante localizada en M3; M4/M7 no se modifican.
- MAN-IMG-PAIR-001: pareja 21/22 sin wrapper; plan de fila única y scroll interno móvil accesible.
- Plan: documentos/gestion/Plan_implementacion_MAN-UX-ALIGNMENT-001.md. Auditoría: documentos/gestion/Auditoria_MAN-IMG-ALIGNMENT-001.md.
- Próximo: commit documental de auditoría; luego implementación atómica por tarea con respaldo, diff, Code Review y Chromium. main intacta.


### MAN-CP-MAN-IMG-SIZE-ALIGN-001-IMPLEMENTED
- Fecha: 2026-12-03. HEAD base: 237fd590fd5aca410d5bcb6946f01113b6f0a310. Rama: redesign/manual-ux-2026-11-30.
- Backups exactos: assets/css/style.css blob a7076183714c802902c3f299ed63e776a26b400f; scripts/qa/visual-manual.cjs blob 1e53bb4bc8d60ffcf894f3b54405f1351be21dd2.
- CSS nuevo blob 0cd0b0234e753299c4b30c4996bf9842fde4487c; QA nuevo blob 3ff566ba35a06e8062d097662fc6da14b9c1732f.
- Cuatro infografías M3 ahora comparten los límites de presentación del formulario de referencia; raster intactos, proporción preservada. Se consolidan y eliminan reglas CSS duplicadas.
- QA añade comprobación de límites calculados de las cuatro infografías y alturas 120px/100px de imágenes de encendido.
- MAN-IMG-SIZE-ALIGN-001: IMPLEMENTADA; QA pendiente. MAN-IMG-HEIGHT-001: aserción añadida; QA pendiente.
- Próximo: push, revisar run responsive, axe, navegación, capturas y Pages; corregir cualquier regresión antes de cerrar. main intacta.


### MAN-CP-MAN-IMG-FORM-REPLACE-001-IMPLEMENTED
- Fecha: 2026-12-03. HEAD base: 91a888babab46a5d0e22e7d7d5f7415fbb72ce2c. Rama: redesign/manual-ux-2026-11-30.
- Respaldo exacto M3: blob e445333b34cfc45a1f748b9c9d60444e18684ef9. QA script previo: blob 3ff566ba35a06e8062d097662fc6da14b9c1732f.
- M3 nuevo blob 3625f223092bdc9211638132e4445e0601ca365a; QA nuevo blob 78a6d85be735b5b67832c5186a0a7584de2a7a2f.
- M3 §3.1.2 ahora presenta una sola fuente WebP canónica con enlace ampliado; se elimina la presentación repetida en §3.1.4. PNG antiguo retenido sin referencias M1–M10.
- QA exige una sola instancia, imagen cargada y enlace visible con href correcto, target _blank y rel noopener noreferrer.
- MAN-IMG-FORM-REPLACE-001: IMPLEMENTADA; QA pendiente. Próximo: ejecutar Actions y revisar captura móvil/escritorio. main intacta.


### MAN-CP-MAN-IMG-PAIR-001-IMPLEMENTED
- Fecha: 2026-12-03. HEAD base: 76c9e9f97bc9ce0c3eeba311d6bc1321ed8019f4. Rama: redesign/manual-ux-2026-11-30.
- Backups: M3 3625f223092bdc9211638132e4445e0601ca365a; CSS 0cd0b0234e753299c4b30c4996bf9842fde4487c; QA script 78a6d85be735b5b67832c5186a0a7584de2a7a2f.
- Nuevos blobs: M3 b9bf3c675b9d3d40b552ac479a4bc1f43d8b3d35; CSS 5172b4f0e377c4dd7f9dcdfc189add51d5444111; QA script 5df3cf8725e84a81de0b453cf9735673baff1820.
- M3 §3.1.8.1: imágenes 21/22 en fila horizontal con scroll interno accesible, sin reducción del tamaño 260px; móvil desplaza el contenedor, no la página.
- QA verifica 2 imágenes, carga, alineación, altura, rol/label/tabindex y scroll interno móvil.
- MAN-IMG-PAIR-001: IMPLEMENTADA; QA pendiente. Próximo: Actions responsive, navegación, axe, Pages y capturas 390/1366. main intacta.


### MAN-CP-MAN-REMOTE-ICON-COPY-001-IMPLEMENTED
- Fecha: 2026-12-03. HEAD base: 973eebd0054204cd8d9fd4651849d5d91c5e6810. Rama: redesign/manual-ux-2026-11-30.
- Backups M3/QA: b9bf3c675b9d3d40b552ac479a4bc1f43d8b3d35 / 5df3cf8725e84a81de0b453cf9735673baff1820.
- Nuevos blobs M3/QA: 382f94d2f58d7b66da6ef01460c7ffb4f41078fa / 9ad8b6752275227046cd6316b39ffa08d16d45db.
- Se retira solo el párrafo redundante de referencia del control remoto en M3; fotografía y demás textos intactos. M4/M7 mantienen iconos operativos lock/unlock.
- QA añade comprobación de ausencia del párrafo en M3.
- MAN-REMOTE-ICON-COPY-001: IMPLEMENTADA; QA pendiente. main intacta.


### MAN-CP-MAN-IMG-FORM-REPLACE-001-QA-ASSERTION-FIX
- Fecha: 2026-12-03. HEAD base: 37d852e463b019d3f4c746c8b80c1ba2ed1d8cea.
- Run 47137406802: 3 suites Chromium concluyeron; navegación/axe PASS; responsive FAIL únicamente por test que contaba m1_inspeccion_de_vehiculo_4.png como formulario duplicado porque comparte la clase CSS img-formulario-orden.
- Producción correcta: el PNG antiguo target fue sustituido; existe una sola instancia de m3_formato_orden_trabajo_recepcion.webp con enlace ampliado; m1_inspeccion_de_vehiculo_4.png es un ejemplo diferente que se conserva.
- Backup QA script: 9ad8b6752275227046cd6316b39ffa08d16d45db. Nuevo blob QA corregido: 0365a00272e827116b0f13a7238a481db8e6098b. El filtro de prueba se restringe al archivo canónico.
- Siguiente: commit de corrección QA y repetir workflow completo. No se revierte ni altera contenido productivo. main intacta.


### MAN-CP-MAN-IMG-ALIGNMENT-QA-BASE-PASS
- Fecha: 2026-12-03. HEAD base: d61579c9f4fb3bf254a8f2aefeb0c5faa42d17a7. Rama: redesign/manual-ux-2026-11-30.
- Actions run 47138604866: 67/67 PASS; navegación/teclado SUCCESS; axe-core SUCCESS. Pages run 47138598679 SUCCESS.
- M3 responsive 390/1366: 4 infografías con límites del formulario; 1 formulario WebP canónico y enlace seguro; alturas 100/120 px de imágenes de encendido; pareja 21/22 horizontal y 260px; scroll móvil 812/308px; 0 overflow documento; frase redundante ausente.
- Artefacto QA: 15744465285. Capturas inspeccionadas: production-module-m3-390.png y production-module-m3-1366.png.
- Se agrega hint móvil «Desliza horizontalmente para ver la segunda imagen.» y aria-describedby; CSS/script nuevos pendientes de QA.


### MAN-CP-MAN-IMG-ALIGNMENT-COMPLETE
- Fecha: 2026-12-03. HEAD base: d020603c54f3309f8825a64fba1b91a9e0777a51. Rama: redesign/manual-ux-2026-11-30.
- Run final 47139830559: 67/67 PASS; navegación/teclado SUCCESS; axe-core SUCCESS; Pages run 47139825964 SUCCESS.
- M3 390/1366: cuatro infografías con límites del formulario; formulario único WebP canónico con enlace ampliado; alturas 100/120px de las imágenes de encendido; párrafo redundante ausente y M4/M7 preservados.
- Pareja 21/22: 2 imágenes cargadas, 260px, misma fila; scroll interno móvil 812/308px, hint visible solo móvil, aria-describedby/region/tabindex correctos; sin overflow de página.
- Artefacto QA visual: 15745415758. QA navigation: 15744471572. QA accessibility: 15744181146.
- Bloque de imágenes M3 COMPLETADO. Siguiente prioridad: redactar e integrar M11 ST-907; después M12 JC371 requiere resolver discrepancia de ubicación del parabrisas antes de fijar el punto de montaje. main no modificada.



### MAN-CP-MAN-IMG-HORIZONTAL-GROUPS-002-REGISTERED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30. HEAD de inicio: a17cb33022eed5f72e544fcb54b712983ff2175b.
- Se registra la alineación horizontal de seis imágenes M7 (cuatro de configuración de relé y dos de empalmes) y la auditoría global de M1–M10.
- Regla de aceptación: vertical solo para infografías, órdenes de instalación y órdenes de trabajo; otras imágenes agrupadas por tema deben quedar horizontales. Móvil: scroll interno accesible si es necesario, sin reducir imágenes ni causar overflow de página.
- Archivos a auditar: módulos M1–M10, assets/css/style.css, scripts/qa/visual-manual.cjs y scripts que procesan layout.
- Próximo: auditar secuencias/contexto en todos los módulos, estilos y scripts; documentar grupos legítimos, excepciones y cambios mínimos antes de editar. main intacta.



### MAN-CP-MAN-IMG-HORIZONTAL-GROUPS-002-AUDIT-COMPLETE
- Fecha: 2026-12-03. HEAD auditado: 60b7ea28120cf44ef472378b61b628afda46fcf8. Rama: redesign/manual-ux-2026-11-30.
- Auditoría: documentos/gestion/Auditoria_MAN-IMG-HORIZONTAL-GROUPS-002.md; plan: documentos/gestion/Plan_implementacion_MAN-IMG-HORIZONTAL-GROUPS-002.md.
- Respaldos: M7 4a3abcb81295cce9766b35cacae744a30a800c8d; CSS feef9900d81f1121fb5040b0a6e05335b94966e8; clasificador 9311e0f5d4d6156f657e3ea37c4c2851633a1423; QA 45f5ddf2a17146e09201e5cf772d89f61512d915.
- Hallazgo: image-layout.js solo procesa .text-block; las tres parejas M7 son hijos contiguos de .panel. CSS móvil apila .image-sequence.
- Próximo: detectar grupos contiguos en .panel y .text-block, agregar región accesible/aviso móvil, CSS horizontal sin reducción y QA global M1–M10 a 390/1366. Excepciones verticales: infografías y órdenes independientes. main intacta.




### MAN-CP-MAN-IMG-HORIZONTAL-GROUPS-002-IMPLEMENTED
- Fecha: 2026-12-03. HEAD base: 09aee7b8f774fa98cd1ab06ddb9afb0a760e8272. Rama: redesign/manual-ux-2026-11-30.
- Respaldos exactos: image-layout.js 9311e0f5d4d6156f657e3ea37c4c2851633a1423; CSS feef9900d81f1121fb5040b0a6e05335b94966e8; QA 45f5ddf2a17146e09201e5cf772d89f61512d915.
- image-layout.js procesa .text-block y .panel; crea grupos para hijos img-container contiguos y añade región role=region, aria-label, tabindex=0 y aviso móvil.
- CSS mantiene cada grupo en una sola fila, scroll interno y tamaño de imagen no limitado por el viewport; aviso visible en móvil y oculto en escritorio.
- QA inspecciona grupos en M1–M10 a 390/1366px, carga/alineación/accesibilidad y las seis imágenes requeridas de M7.
- Pendiente: Code Review y Actions (responsive, navegación, axe, Pages), inspección de capturas y correcciones si fallan. main intacta.



### MAN-CP-MAN-IMG-HORIZONTAL-GROUPS-002-QA-FIX
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30. Commit padre: 73b47028e60f9ac2600f3b939e415bb96df58b54.
- Causa: `visual-manual.cjs` calculaba `imageSequences` en el bloque productivo, pero no lo incluía en el objeto `metrics` retornado. Las aserciones accedían a `metrics.imageSequences` y generaban fallos por propiedad undefined en M1–M10, móvil/escritorio.
- Cambio: se agrega `imageSequences` al retorno productivo, reutilizando el cálculo existente de grupos, carga/alineación, role, aria-label, tabindex, overflowX y aviso móvil.
- No se modificaron estilos ni contenido del manual y no se relajaron controles. Próximo: ejecutar Chromium responsive, inspeccionar capturas, repetir navegación/axe y confirmar Pages. No cerrar sin PASS.


### Preparación de validación automática
- Tras el commit `3a06bd13f3ba40f5afe80ac386dff043e83fab4c`, se prepara un nuevo push sobre la rama de trabajo para activar el workflow `qa-visual-manual.yml` (trigger por cambios en `scripts/qa/visual-manual.cjs`).
- El cambio funcional ya está aplicado; esta fase busca obtener ejecución real de Chromium, axe y navegación desde Actions. No marcar validación como PASS hasta leer sus resultados.

- Commit de activación CI: a05c7a46a16ef92c830b50f29e6403ee5d6f8dbb (comentario explícito del contrato `imageSequences`; push diseñado para activar QA visual). Pendiente resultado Actions.


### MAN-CP-MAN-IMG-HORIZONTAL-GROUPS-002-ACCESSIBLE-LABELS
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30. Commit padre: c1cd9d7eb3fa06c334d2e9162113a1b23dcee69f.
- QA run 47166943252: responsive 67/67 PASS; navegación/teclado 115/115 PASS; GitHub Pages SUCCESS.
- Axe-core: 10 violaciones moderadas `landmark-unique` en M2, M3, M4, M5 y M7 (dos viewports por módulo), por reutilizar el mismo `aria-label` en varias regiones `.image-sequence`. Sin hallazgos críticos/serios. Los casos `incomplete` de contraste se conservan para revisión manual.
- Cambio: `image-layout.js` genera nombres accesibles descriptivos y únicos por grupo, usando el acordeón/encabezado contextual y un consecutivo por página. QA responsive verifica que los nombres existan y no se repitan.
- Próximo: ejecutar de nuevo axe, responsive y navegación; inspeccionar capturas e incomplete. No cerrar hasta axe sin violaciones y Pages SUCCESS. main intacta.

- Ajuste de revisión estática: se corrige el escape de la expresión regular usada para normalizar el texto de contexto de los `aria-label`; debe colapsar espacios en blanco reales (`/\s+/g`). La validación automatizada queda pendiente.


### Activación QA — nombres accesibles únicos
- El commit de corrección `897cdbe00b2bf0e704af90efba37e9d5e26ec356` añade nombres contextuales únicos para regiones `.image-sequence`; `6228209917e5c84649ec90e18c1f178b8b250603` corrige el normalizador de espacios.
- Se prepara un push en el script de QA para activar las suites Chromium, navegación y axe sobre esos cambios. Esperar resultados del run nuevo y revisar capturas/incomplete.

- Commit de activación axe/Chromium: 47b04a7eb37803d4ed594a0ec79643851196ddb4.


### Corrección de sintaxis QA
- Run 47167812392: responsive falló antes de ejecutar pruebas por un `\\n` literal insertado al añadir un comentario dentro del `page.evaluate`; Node 22 reportó `SyntaxError: await is only valid in async functions` en la siguiente línea.
- Se corrige el separador comentario/return para restaurar la estructura del callback; no cambia el cálculo ni los criterios.
- Repetir las tres suites y verificar el resultado de axe y las capturas.

- Commit de corrección sintáctica QA: 9a65e2e5fe2485744d9d5d974bd147f5a53785a6.


## MAN-CP-MAN-MODULE-ST907-BACKUP-001 — Módulo ST-907 creado
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30. Commit de implementación: bfcab56fa6f34c46748825fcc50e2ef40ac664f6.
- Se crea modulos/modulo11.html con alcance CrediQ, separación física e independencia eléctrica respecto al GPS principal, asignación documentada de pines 86/85/30/87a, registro de IMEI/SIM con prefijo R2 y validación de ubicación únicamente mediante monitoreo.
- Se enlaza la vista de referencia a las páginas 1 y 2 del PDF fuente GPS Tracker ST.pdf; no se duplican imágenes extraídas del DOCX.
- Pendiente inmediato: enlazar M11 desde navegación global, adaptar CSS de vistas PDF, ampliar QA de páginas productivas/navegación/accesibilidad a M11, actualizar registros y ejecutar Actions/Pages.
- No modificar main.

- Continuidad MAN-MODULE-ST907-BACKUP-001: commit bfcab56 creó M11 y commit 1d53b10 incorporó el módulo 11 al índice global y a la paginación; se amplió el rango de carga del TOC de 10 a 11 módulos. Pendiente: estilos de vista PDF y cobertura QA M11.

- Continuidad MAN-MODULE-ST907-BACKUP-001: commit 4e2dd1c añadió `.source-document-preview` con ancho contenido y altura adaptable para las vistas PDF del ST-907 en escritorio y móvil. Pendiente: ampliar scripts de QA a M11 y ejecutar validaciones.

- Continuidad MAN-MODULE-ST907-BACKUP-001: commit e1efca5 amplió QA visual productivo a M1–M11, añadió aserciones ST-907 para cuatro pines, dos vistas PDF, prefijo R2 y prueba limitada a ubicación; cobertura esperada 69 ejecuciones. Pendiente: navegación, axe, documentación y Actions.

- Continuidad MAN-MODULE-ST907-BACKUP-001: commit 3244ec0eb7d75cbadb6bc55d3df323b5f4ba449f amplió QA de navegación a 11 módulos, incluidas las rutas profundas y la paginación M10 → M11 → fin de manual.

- Continuidad MAN-MODULE-ST907-BACKUP-001: commit 36352878f1d0a0c24f650142b6def342efaa8549 amplió la auditoría axe-core a M1–M11 en 390 y 1366 px.

- Continuidad MAN-MODULE-ST907-BACKUP-001: commit 5b689a1ce377b3f41637fb97c6fe934438c5c412 actualizó README.txt para reflejar once módulos y once páginas HTML. El repositorio no contiene README.md en la raíz; README.txt es el archivo de arquitectura existente.

- Continuidad MAN-MODULE-ST907-BACKUP-001: commit b8352baa2cc537d282351c4a741e0eac4840470b actualizó el plan M11 para reflejar la implementación real y la decisión de previsualizar páginas del PDF original en vez de duplicar imágenes extraídas.

- Continuidad MAN-MODULE-ST907-BACKUP-001: commit 32295a7a22eab27767e42cee349c9b8b6218d451 actualizó Tareas_activas_26.md a IMPLEMENTADO / QA pendiente y conserva JC371 como siguiente módulo tras cerrar ST-907.

- Continuidad MAN-MODULE-ST907-BACKUP-001: commit f0d4bf8b98a761eac7536563efedb2dc27aa6ee8 agregó la entrada de implementación M11 al changelog, con lista de archivos y pruebas aún pendientes.

- Corrección QA M11: el primer run de navegación 74 mostró 120/122 PASS; las dos fallas eran expectativas estáticas `groups===10` en los asserts de sidebar desktop, no defectos de navegación. Commit 969288385b39d2ad33df1982fef7080ed1db26d4 actualiza ambas a 11 y queda pendiente rerun.


## MAN-CP-MAN-DRAFT-INGEST-001 — fuentes y artefactos recuperados
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Corrección del inventario anterior: el borrador completo sí estaba en el repositorio, en `documentos/fuentes/`. Se localizan `Manual Borrador.pdf` y los siete DOCX segmentados (partes I–VII). La búsqueda anterior fue incompleta y no debió concluir que los archivos no existían.
- Extracción confirmada: Actions run `47132772301` SUCCESS, commit `e510c262b85e269b15b4897d55941c81cd39acf3`. Artefactos: `fuentes-texto-trazabilidad` ID `15739955147` y `fuentes-extraidas` ID `15738585405`.
- El artefacto de texto contiene los TXT de las siete partes y el PDF, además de `docx_image_context.tsv`, `inventario_medios_fuentes.tsv`, `web_assets_manifest.tsv` y `word_html_parity.tsv`. La matriz reúne 1,650 bloques: 338 PROBABLEMENTE_PRESENTE, 77 EXACTO, 499 REVISAR_PARAFRASIS y 735 POSIBLE_OMISION; la clasificación automática requiere validación humana.
- Método: DOCX como fuente primaria de texto/contexto; PDF para cotejo visual y paginación; deduplicación de medios mediante SHA-256 y comparación perceptual. No duplicar imágenes reexportadas del PDF.
- Smart Key, verificación de encendido: la revisión del DOCX parte II aclara que no hay contradicción entre las dos indicaciones. Dos pulsaciones sin pisar freno/embrague corresponden a colocar el sistema en modo ignición para revisar testigos; una pulsación con freno y embrague (si aplica) corresponde al arranque del motor. La parte V menciona también dos pulsaciones sin pedales para activar temporalmente ciertas líneas de bomba en una prueba específica; no mezclar esa comprobación con el procedimiento de arranque.
- Check Engine: localizado en `Manual Borrador_parte II.docx_media/image25.png` (889×523), una lámina compuesta con varios testigos. Se puede aislar el símbolo como icono independiente y representarlo a escala compacta; no reducir toda la lámina ni confundirlo con `EPC_CHECK.png`.
- Implementación previa M3: commit `9df446f4e71c3b7120344529110ef75a49db89a6`, lista textual accesible de testigos y registro como condición inicial. Debe cotejarse con el conjunto completo para confirmar que no haya redundancia.
- Siguiente paso: validar los candidatos de omisión por sección y módulo, implementar solo diferencias confirmadas, integrar medios originales necesarios y corregir el tamaño del icono Check Engine. Rama `main` intacta.

- Implementación M8: commit `1d46bad5296bfcc0a906d956720c372f45cb90f8` incorpora la sección 8.4 de diagnóstico de descarga de batería. Incluye escenarios de batería interna, cálculo orientativo 0,58 mA, comparación de consumo parasitario con/sin GPS, tensiones orientativas de batería de 12 V, sistema de carga y causas externas. Se aclara que cifras de prueba no son especificaciones universales y se limita la medición a personal/procedimientos autorizados. Pendiente QA y revisión restante de candidatos del borrador.

- Check Engine: commit `302be3901a0095585f2cec69e062c53bf4a9e6a5` añade `assets/images/check_engine_icon.webp`, extraído de la lámina fuente `Manual Borrador_parte II.docx_media/image25.png` (símbolo aislado, 140×139). Commit `918e2b929643b84ef32238adba967360e94f4fa5` reemplaza en M3 la lámina compuesta por el icono independiente; `de21ed562946e1c838846ed51df886e746551e6f` limita su presentación a 56×56 px. La lista textual conserva los otros testigos y no se modifica `EPC_CHECK.png`.

- Ajuste de precisión M8: commit `1dda3923cd68f5aa52f2d231291b18e74515c426` incorpora el rango orientativo de 20–50 mA para consumo estabilizado en muchos vehículos convencionales, aclarando que no es un límite universal y que prevalecen las especificaciones del fabricante.

- Restricciones de bloqueo por fabricante: commit `f2285c844a4df4ec9ea39bfef8bd2e5a7e4171a3` añade en M9 la relación de Chevrolet Tahoe/Silverado/Suburban, Ford Ranger/Expedition/Everest/series F diésel, Mazda CX-9/CX-90, Chery Tiggo 9 Hybrid y Deepal S05. Se presenta como referencia preventiva sujeta a año, versión y configuración; sin método autorizado, no aplicar bloqueo y evaluar solo ubicación GPS si es compatible.

- Privacidad del servicio de micrófono: commit `724bff5390e63b3dbc42245d7bee5795c65f7c71` incorpora en M2 confidencialidad de la información de instalación, comunicación con titular/personal autorizado, divulgación mínima y limitación al alcance autorizado y normativa aplicable. Se mantiene la autorización previa existente.

- M2, ubicación del micrófono: commit `e24531b682515ba3996d6e3a732e659cd0b19d8d` incorpora los dos emplazamientos orientativos de la fuente (esquina superior izquierda del parabrisas y panel central de la luz de cabina), condicionados a la seguridad del montaje, captación adecuada, fijación y alcance autorizado.

- M2, parlante y buzzer: commit `a248fa9c87244dbc586abd3111e6aa03859156ac` añade el pinout de parlante descrito para GV300W/GV310LAU (pines 9/10) y la referencia del buzzer (pin 7/cable café), siempre sujetos a confirmación en diagrama oficial del modelo/revisión. Se añade ubicación/fijación segura del parlante. La fuente recomienda soldadura de señales de audio, pero M4 prioriza empalmes mecánicos/crimpados y advierte contra soldadura; no se incorpora esa instrucción contradictoria hasta validación.

- M3, Smart Key: commit `093683112011a86ce58c3d70e1d977a6c8febd66` separa la activación del modo ignición para observar testigos (dos pulsaciones sin pedales, según fuente y sujeto al manual del vehículo) del arranque del motor (una pulsación con freno/embrague cuando corresponda). No se presenta la secuencia como universal.

- Corrección visual de testigos: se conserva la lámina completa de siete símbolos en `assets/images/m3_testigos_tablero_compacto.webp` (560×248), reduciendo todos los iconos y preservando sus etiquetas; M3 usa esta lámina compacta y mantiene la lista accesible. Commit asset `4ea9075e4526c013d906962ad38e29384a91d086`, M3 `0a458e63a6b20f6065fea5851313d82deb073102`, CSS `c5c49bd1ec07db4d75c8f3416d5b9c0c7166ee86`. El recorte individual temporal se eliminó en `cf1afb8997e5674b070bb3d0a5c116d82ecb18e6` para evitar dejar un asset sin uso.

- Ajuste final de la lámina compacta: commit `1d5147113615f818aef96de33d9a2ea2c138965d` corrige el salto de línea de la etiqueta TMS y separa las etiquetas de los iconos; se inspeccionó la imagen generada y los siete testigos quedan legibles y sin superposición.

- Correcciones tras Actions run `47178128524`: QA responsive detectó agrupación accidental en M3 entre la lámina de testigos, EPC y diagrama interior; commit `f7551af118218340d6d6696be0d488fc1606b2da` añade separadores semánticos para que cada conjunto mantenga su contexto. Axe detectó un conteo esperado obsoleto en M8 (18 frente a 44 celdas reales tras las tablas añadidas); commit `9b22cf4fb9ae487fed621bfac14ee0fe5c72f77a` actualiza el inventario sin relajar el control de contraste. M11 reportó `ERR_ABORTED` al cargar PDF embebido; commit `aa57cf6a0144b4b8a02d4c55144af3c05754c3b0` ignora solo ese aborto esperado del visor PDF y sigue comprobando respuestas HTTP fallidas. Pendiente rerun completo.

- Corrección estática del filtro PDF: commit `c179a655efa9044c169f67f8cd4c852b6b07174d` ajusta el escape de la expresión regular para reconocer `.pdf` en URL; el control conserva la verificación HTTP y excluye únicamente `net::ERR_ABORTED` del visor.

- QA de navegación posterior a las integraciones: run `47179260780`, job Chromium navegación SUCCESS, 122/122 PASS. Verifica índice con 11 módulos, 67 enlaces, búsqueda, teclado, formulario ampliado y deep links/paginación M1–M11. Artefacto `qa-navigation-manual-92`, ID `15762292422`. Responsive y axe del mismo run siguen en ejecución.

## Continuidad — migración Word y auditoría visual (2026-12-03)
- Plan por fases registrado en `documentos/gestion/Plan_migracion_completa_Word_y_auditoria_imagenes.md` (commit `b8701af597507b813001d14fdc66808ed8554aa1`).
- Confirmado en árbol GitHub que están los siete DOCX `Manual Borrador_parte I.docx` a `parte VII.docx`, el PDF consolidado, el workflow `extraccion-fuentes.yml` y el script `auditar_paridad_word_html.py`. El auditor actualmente solo recorre M1–M10; debe incluir M11. El workflow genera artefactos `fuentes-extraidas` y `fuentes-texto-trazabilidad`; verificar los artefactos del HEAD actual antes de usar sus contenidos.
- M3: se envolvieron la lámina compacta de siete testigos y el indicador EPC en `.dashboard-warning-layout`, grid de dos columnas con `minmax(0,1fr)` y control de ancho mínimo; CSS reduce la segunda columna a 72 px en pantallas estrechas. Commits `60508e6404a8f1fff529f1fde833f19d87be9b87` y `6f8d690e72730cecb51a053bfe5b1ddce5856c5d`. Pendiente revisar capturas y confirmar ausencia de scroll horizontal accidental.
- Nuevas tareas: `MAN-WORD-MIGRATION-002` y `MAN-IMG-GROUPS-AUDIT-003`, ambas EN EJECUCIÓN. No cerrar la migración hasta comparar los siete Word completos con todos los módulos y resolver cada omisión/ambigüedad.

- Auditoría de paridad: `scripts/auditar_paridad_word_html.py` amplió `MODULES` de M1–M10 a M1–M11 en commit `36864d746c0c92c87d3dc56e6bd29514a7acfb45`, para no omitir contenido ya existente en el módulo de respaldo. El workflow de extracción aún debe generar/publicar artefactos con el HEAD actualizado; no hay artefacto descargable confirmado de los runs anteriores consultados.


### MAN-CP-MAN-M2-INTRO-SECTION-001-REGISTERED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Se audita M2 §2.1 «Introducción Técnica» en `modulos/modulo2.html`, líneas 28–42.
- Hallazgo: el texto vuelve a presentar el propósito general, público objetivo y alcance de todo el manual. No es duplicado literal de M1, pero repite su función introductoria y no contextualiza específicamente la sección de Sistemas GPS.
- M1 §«Propósito del manual» se usa como referencia de comparación.
- Auditoría registrada en `documentos/gestion/Auditoria_MAN-M2-INTRO-SECTION-001.md`; commit `d18ac7527233540c4bc681b13df85518bbbde044`.
- Tarea creada: MAN-M2-INTRO-SECTION-001. Pendiente reescribir exclusivamente M2 §2.1 como introducción temática de Sistemas GPS, sin duplicar la introducción general ni anticipar instrucciones no respaldadas.
- No se modificó contenido productivo en esta fase. Antes de implementación se exige respaldo exacto, diff acotado, Code Review y QA. `main` permanece intacta.


### MAN-CP-MAN-WORD-MIGRATION-002-BATCH-01
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`. Base protegida: `main`, sin modificaciones.
- Se recuperó el artefacto `fuentes-extraidas.zip` de Actions, con los siete TXT Word, el TXT PDF y el reporte `word_html_parity.md` (1,649 bloques). La paridad automática es orientativa; no se importan candidatos sin revisión manual.
- M1 §1.4: se integró el glosario de términos operativos desde Parte I. Se creó respaldo previo exacto en `documentos/gestion/respaldo_previo/modulo1.html.pre-MAN-WORD-MIGRATION-002`.
- M2 §2.1: implementación MAN-M2-INTRO-SECTION-001 en commit `51ccdb803de2f0e74f070c5e1f167372b5da62a0`. Respaldo exacto en `documentos/gestion/respaldo_previo/modulo2.html.pre-MAN-M2-INTRO-SECTION-001`, commit `8ad209b5a0ca1f2f4b07b5875decb64f2b1d7613`. La apertura ahora explica receptor satelital, comunicación móvil, plataforma y componentes, sin repetir la introducción general.
- M5 «Probador de línea»: se incorporaron las diferencias y limitaciones de probadores digitales/incandescentes, verificación con multímetro y precauciones sobre circuitos electrónicos, airbags y redes multiplexadas. Fuente: Parte I. Respaldo exacto: `documentos/gestion/respaldo_previo/modulo5.html.pre-MAN-WORD-MIGRATION-002`, commit `baf0578e346c05f38411486f55e91cface93ae5c`. Implementación: `75f2a91bd0d4c1b942bc88e96939ae9d7a7c4914`.
- M8 §8.3: se amplió el diagnóstico del relé con zumbido/vibración y la revisión de periféricos, basado en Parte VII. Respaldo exacto: `documentos/gestion/respaldo_previo/modulo8.html.pre-MAN-WORD-MIGRATION-002`, commit `3492391665ecb8546f600e97194b0307b1f2efa7`. Implementación: `165374c7976bad59e854832067c8687e463aec55`.
- QA run `47194816151` está en curso para navegación/teclado, responsive y axe. Run previo `47188744038` finalizó FAILURE; revisar sus logs y corregir antes de declarar PASS.
- Siguiente prioridad: seguir migrando omisiones confirmadas desde las siete partes Word y cotejar con el PDF; priorizar contenido operativo general y seguro. No extrapolar pinouts, colores, valores ni procedimientos específicos de modelo.


### MAN-CP-MAN-WORD-MIGRATION-002-BATCH-01-QA
- Run `47194816151`: navegación/teclado SUCCESS; axe-core WCAG SUCCESS; responsive FAILURE.
- Informe visual descargado, 69 ejecuciones: no se detectó overflow horizontal, imágenes rotas ni alt ausente en M1–M11; M2 renderizó correctamente en 390 y 1366 px. El fallo está concentrado en aserciones existentes de M3 (una imagen editorial no mide 260 px y conteo esperado de 5 pasos frente a 6) y en la carga del PDF de fuente en M11 que Chromium reporta como `ERR_ABORTED` al inspeccionar el embed. No son fallos causados por los cambios de M2/M5; revisar si las aserciones M3 están desactualizadas y filtrar el aborto esperado del PDF sin ocultar errores reales.
- No cerrar responsive como PASS hasta corregir/revalidar estos puntos. La migración editorial continúa en paralelo.


### MAN-CP-MAN-QA-RESPONSIVE-M3-M11-001 — corrección de instrumentación
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`. HEAD auditado: `94cd3fcb812b63c585cbfd2988e447c6f4670883`; `main` observada en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`, sin modificaciones.
- Run `47194816151`, artefacto `qa-visual-manual-97` ID `15767869034`: 69 ejecuciones; seis incidencias localizadas en M3 (altura genérica de composición compacta y conteo de pasos) y M11 (aborto esperado del PDF embebido).
- Respaldo exacto previo de `scripts/qa/visual-manual.cjs`: blob no versionado `eb8b1741da6dc3842b2fd0d350262ef88714c7b9`.
- Corrección: excepción de `.img-testigos-compactos`; conteo real de seis pasos M3 conservando siete imágenes en orden; decodificación de URL para reconocer el aborto esperado del visor PDF. Errores HTTP PDF >=400 permanecen bloqueantes.
- Sin cambios productivos. Navegación y axe del run 47194816151 SUCCESS; responsive FAILURE hasta repetir Actions.
- Siguiente: revisar el nuevo run y capturas; tras PASS, continuar lote 2 de `MAN-WORD-MIGRATION-002` y auditoría de grupos de imágenes M1–M11. `main` intacta.


### MAN-CP-MAN-WORD-MIGRATION-002-BATCH-02A — preparación logística M3
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- Fuente DOCX Parte II verificada por blob SHA `ca4b40a7f713224b93b77fc8923445afa6a94cf0`, coincidente en HEAD y en el commit de extracción `e510c262b85e269b15b4897d55941c81cd39acf3`.
- Auditoría de `modulos/modulo3.html` §3.1.1: la lista previa resumía los materiales y omitía el detalle del arnés, formato de OT, estado de herramientas, terminales de tierra, relé con arnés y pulsador de señal negativa.
- Respaldo exacto previo: blob no versionado `b5ca13a6aeabb855b3dc97d49d4b828f883c3d5e`.
- Implementación: lista HTML semántica de ocho grupos; mantiene consumibles existentes y transcribe el requisito de no iniciar el servicio si falta un elemento.
- Sin cambios a imágenes, CSS, JS ni procedimientos de conexión. QA/Code Review pendientes.
- Próximo: revisar Actions del commit QA `d7a190dc62a8fb540f24287caceae3424d0a269a`; después ejecutar QA del lote y continuar con la siguiente omisión confirmada de Parte II. `main` intacta.


### MAN-CP-MAN-BETA-TESTS-M11-001 — cobertura Beta del módulo ST-907
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- Auditoría: `documentos/gestion/Auditoria_MAN-BETA-TESTS-M11-001.md`; plan: `documentos/gestion/Plan_MAN-BETA-TESTS-M11-001.md`.
- Hallazgo: la lista Beta limitaba la cobertura de escritorio a M1–M10 y no comprobaba las vistas PDF originales del módulo M11.
- Respaldo exacto previo: blob no versionado `f6560e1978748031d5b281462180d6c62a2cab0d`.
- Cambio: cobertura escritorio M1–M11 y pruebas Beta específicas de visualización PDF, enlaces a páginas correctas, carga y overflow móvil/escritorio.
- Pendiente: ejecución manual en Beta desplegada. No se declara realizada.


### MAN-CP-MAN-QA-RESPONSIVE-M3-M11-001 — segunda iteración PDF
- Run `47196707030`, artefacto `qa-visual-manual-99`: 69 ejecuciones, solo dos fallos PDF M11 en 390/1366; las correcciones de M3 pasan. Causa: dos listeners adicionales en la suite productiva/presentaciones no compartían el filtro aplicado al listener inicial.
- Respaldo exacto del script previo a la segunda corrección: blob `85c81927a0aa2598aca749bedaa725e123aee81c` no versionado.
- Se corrigen ambos listeners; el control de respuestas HTTP >=400 se conserva. Navegación y axe SUCCESS. Pendiente nuevo Actions y revisión de capturas.


### MAN-CP-MAN-WORD-MIGRATION-002-BATCH-02B — auditoría Pelacables M5
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- Fuente Parte II DOCX verificada: SHA `ca4b40a7f713224b93b77fc8923445afa6a94cf0`, coincidente en HEAD y commit de extracción.
- M5 §5.1 ya requiere comprobar que los filamentos no estén cortados o dañados; la fuente añade conservar la mayor cantidad posible, especialmente en líneas de alimentación y tierra.
- Auditoría/plan: `Auditoria_MAN-WORD-MIGRATION-002-BATCH-02B.md` y `Plan_MAN-WORD-MIGRATION-002-BATCH-02B.md`.
- Estado: auditada; implementación pendiente de respaldo exacto.


### MAN-CP-MAN-WORD-MIGRATION-002-BATCH-02B — implementación Pelacables M5
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- Respaldo exacto previo de `modulos/modulo5.html`: blob no versionado `39bad30c222eb50c0d88bf0ac4eb93311733e5bf`.
- Se añade una sola viñeta en «Uso correcto» para conservar la mayor cantidad posible de filamentos, especialmente en líneas de alimentación y tierra, siguiendo Parte II Word.
- No se cambian las demás instrucciones, imágenes, CSS ni JS.
- Code Review estático: cambio acotado a una viñeta; pendiente Actions responsive, navegación, axe y Pages.

### MAN-CP-CHECKPOINT-ARCHIVE-001
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- Auditoría: `documentos/gestion/Auditoria_checkpoint.md`; plan: `documentos/gestion/Plan_checkpoint.md`.
- Se detectaron 93 registros encabezados en `checkpoint.md`, por encima del máximo normativo de 30 registros recientes.
- Se trasladaron 64 registros antiguos íntegros a `checkpoint_historico.md`; se conservaron los 29 más recientes y se añade este registro, totalizando 30.
- Respaldos exactos previos no versionados: checkpoint `91b772a42f3a52c250567ffda6d35bfc9128508d`; histórico `b643ffbd466b70707da8c7c450999bc749e694e2`.
- No se eliminaron ni reescribieron registros históricos. Próximo: mantener hasta 30 registros recientes y continuar archivando los más antiguos cuando corresponda.
