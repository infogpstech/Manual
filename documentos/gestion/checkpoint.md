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


### MAN-CP-MAN-WORD-MIGRATION-002-BATCH-02C — protección de líneas al cortar
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- Respaldo exacto M5: blob no versionado `bcdc94bfa4cc3b16a44b3e4d23cceb333d5ea9e6`.
- Se añade una viñeta en «Precauciones» de Navaja o cúter para evitar dañar líneas CAN, fibra óptica y coaxiales al cortar recubrimientos, conforme a Parte II Word.
- Sin procedimientos nuevos de identificación, intervención o reparación. QA pendiente.

### MAN-CP-MAN-QA-RESPONSIVE-M3-M11-001 — QA PASS
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- Run `47197732692`, commit probado `3e2fa1c61e569ff0aa41f45f38cd22d8afa1f7f1`: 69/69 ejecuciones PASS.
- Responsive Chromium, navegación/teclado y axe-core WCAG: SUCCESS.
- M3: altura responsive de composición de testigos, seis pasos y secuencia de siete imágenes verificados. M11: aborto PDF esperado filtrado sin suprimir respuestas HTTP >=400.
- Incluye lote 2A M3 y lote 2B M5; lote 2C fue integrado después y requiere nueva validación.

### MAN-CP-M3-LOGISTICS-REDUNDANCY-001 — ajuste editorial
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- Inspección visual de M3 a 390 y 1366 px, artefacto `qa-visual-manual-102`: la lista logística se representa correctamente, pero persistía un párrafo previo redundante.
- Respaldo exacto M3: blob no versionado `57c6994767ab34c70249bc9bc9a810df01a206a6`.
- Se elimina solo el párrafo repetitivo; se conserva la instrucción operativa y los ocho elementos. QA pendiente.

### MAN-CP-MAN-IMG-GROUPS-AUDIT-003 — fase automatizada
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- Runs `47197732692` y `47198210320`: ambos 69/69 PASS.
- M3 Check Engine/EPC: sin scroll interno ni overflow del documento; lámina 228×101 px y EPC 72×30 px a 390 px; lámina 564×250 px y EPC 72×30 px a 1366 px.
- Tres secuencias M3 y pareja 21/22 cuentan con regiones accesibles/hints; el documento no desborda.
- Auditoría parcial y plan: `Auditoria_MAN-IMG-GROUPS-AUDIT-003.md`, `Plan_MAN-IMG-GROUPS-AUDIT-003.md`.
- Pendiente revisión visual manual de todos los grupos M1–M11; atención al scrollWidth 924/clientWidth 914 del grupo M3 2 en escritorio.

### MAN-CP-MAN-WORD-MIGRATION-002-BATCH-02C-QA-COMPLETE
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- Run `47198693799`, commit probado `59306d848f2e5948bdc85d90cb12872e78d68d5e`: 69/69 PASS. Responsive Chromium, navegación/teclado y axe-core WCAG: SUCCESS.
- Valida lote 2C M5 (CAN/fibra/coax) y ajuste editorial M3 §3.1.1 (párrafo repetido eliminado).
- Lotes 2A, 2B y 2C quedan validados. La fase automatizada de grupos de imágenes también PASS; revisión visual manual M1–M11 sigue abierta.
- Beta manual M11 aún pendiente de ejecución real.

### MAN-CP-M4-SPLICE-STRUCTURE-001 — empalmes y encintado
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- Fuente Parte IV Word SHA verificado: `8cd3a2a4a845585b8d93b209df58bc72fbb9642e`.
- Respaldo exacto M4: blob no versionado `8ed35429ea3e878400b683fe657165f18cad95bb`.
- M4 §4.2 reestructurada con semántica HTML; se incorpora uso fuente del Wester Short y se retira la medida 4–5 cm no respaldada.
- Los detalles de empalme T dependientes de calibres quedan pendientes de validación técnica. QA pendiente.

### MAN-CP-M4-SPLICE-STRUCTURE-001 — detalle de encintado restaurado
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- Respaldo M4 previo: blob no versionado `01e5f6ff752aa1c03e991580e667330981f24a70`.
- Se preservan dos detalles explícitos de Parte IV: corte mecánico sin dejar espacio y cobertura de la unión junto con la guarda de goma, con presión inicial y tensión uniforme.
- QA pendiente del cambio completo de M4 §4.2.

### MAN-CP-M4-SPLICE-STRUCTURE-001 — pulido editorial
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- Respaldo M4 previo: blob no versionado `fd388d36ac641f79c302f8512add3597e28eb96b`.
- Se retiraron dos referencias metadiscursivas a la fuente en el texto visible del manual; las instrucciones técnicas no cambian. QA pendiente.

### MAN-CP-M4-TERMINALES-REVIEW-001 — auditoría de §4.3
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- Fuente Parte IV SHA verificado: `8cd3a2a4a845585b8d93b209df58bc72fbb9642e`.
- M4 4.3 contiene los criterios generales de selección/crimpado y conexiones de chasis/batería, pero requiere estructura semántica.
- Pinout blanco/café 85/30, expansión de terminal con probador y modificación de terminal redonda quedan bloqueados hasta validación técnica.
- Auditoría/plan: `Auditoria_MAN-M4-TERMINALES-REVIEW-001.md`, `Plan_MAN-M4-TERMINALES-REVIEW-001.md`.

### MAN-CP-M4-SPLICE-STRUCTURE-001-QA-COMPLETE
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- Run `47200306280`, commit probado `a3f3591cca19d9e1290b4e145aa474d1b1059685`: artefacto `qa-visual-manual-107`, PASS 69/69; navegación y axe-core SUCCESS.
- M4 §4.2 con HTML semántico, uso del Wester Short, retiro de medida no respaldada y detalles completos de encintado: validada.
- También quedan validados los lotes M3 2A/limpieza, M5 2B/2C y el filtro PDF M11.
- Pendientes: revisión visual manual de grupos M1–M11; revisión técnica de M4 §4.3; Beta manual M11.

### MAN-CP-M4-TERMINALES-REVIEW-001 — alcance aclarado
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- Las instrucciones de expansión de terminal con probador y modificación de terminal redonda ya aparecen en M4 4.3; no se han cambiado ni retirado. Requieren decisión técnica sobre si se conservan, corrigen o eliminan.
- El pinout blanco/café 85/30 permanece fuera del manual por falta de contexto de modelo/revisión/arnés.
- Hasta resolverlo, no replicar ni generalizar estos procedimientos. No hay cambios productivos en 4.3.

### MAN-CP-MODULE-ST907-BACKUP-001 — implementación y QA M11
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- M11 existe, está integrado en navegación/paginación y el índice cubre 11 módulos.
- Run `47200306280`, commit probado `a3f3591cca19d9e1290b4e145aa474d1b1059685`: responsive, navegación/teclado y axe-core PASS 69/69.
- Pages build `47201395343` sobre HEAD `f6d02b5eff4a4cccc1b37ec733cbdf32065d59f8`: SUCCESS.
- DOCX media image2.jpeg e image3.png recuperados y hashes coincidentes con la auditoría. Se mantiene la decisión de previsualizar las páginas del PDF para no duplicar recursos.
- Hallazgo: los iframes PDF se ven vacíos en capturas headless; los enlaces directos están presentes. Verificación manual en navegador real/Beta pendiente; no sustituir por imágenes hasta esa comprobación.

### MAN-CP-TASK-STATUS-RECONCILIATION-001
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- Se reconcilian estados antiguos de `Tareas_activas_27.md` con Actions final `47200306280`: responsive 69/69 PASS, navegación/teclado PASS y axe-core PASS.
- MAN-IMG-HORIZONTAL-GROUPS-002 y MAN-M2-INTRO-SECTION-001 pasan a QA automatizado PASS; la revisión visual manual M1–M11 permanece abierta.
- MAN-WORD-MIGRATION-002 mantiene ejecución activa; lotes 2A/2B/2C y M4 §4.2 están validados.

### MAN-CP-MAN-WORD-MIGRATION-002-PARTES-V-VI
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- Auditoría de Partes V–VI frente a M7 §7.5: los pasos de corte Push Start, bomba de combustible, señal positiva/negativa, relé y CDI dependen de modelo/arquitectura y no deben publicarse como procedimientos generales.
- M7 ya contiene las restricciones y condiciones para detener la intervención. Se conserva sin cambios.
- Auditoría/plan: `Auditoria_MAN-WORD-MIGRATION-002-PARTES-V-VI.md`, `Plan_MAN-WORD-MIGRATION-002-PARTES-V-VI.md`.

### MAN-CP-MAN-WORD-MIGRATION-002-BATCH-02D — desarmadores
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- Respaldo exacto M5: blob no versionado `f420377cf4962b0d22358b8f4df87c23e12fad28`.
- Se aclara el uso de desarmadores planos y la preferencia por herramientas plásticas para liberar clips de presión; se identifican clips ocultos.
- QA pendiente.

## MAN-CP-MAN-SOURCE-MIGRATION-NO-PDF-003 — auditoría y continuidad
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30. HEAD auditado: 9599e3f4c5d80e70298711f90e5ce85a422e6a25.
- Se leyeron las normas NORMAS_DESARROLLO.md y Normas_repositorio.md, README.txt, checkpoint, tareas, plan y pruebas Beta.
- Inventario confirmado: GPS Tracker ST DOCX/PDF (2 páginas); Dashcam JC371 v2 DOCX/PDF (15 páginas); siete DOCX del Manual Borrador y PDF consolidado.
- Artefacto `fuentes-extraidas` recuperado; Dashcam: texto DOCX, 34 medios y 15 renders PDF. ST: texto DOCX, cuatro medios y dos renders PDF.
- Auditoría: M11 §11.4 contiene exactamente dos iframes PDF y enlaces directos; la experiencia debe convertirse a imágenes y texto HTML, sin visor.
- M12 JC371/Dashcam: continuar integración de contenido no ambiguo; no fijar la ubicación final por discrepancia inferior central vs superior central detrás del retrovisor.
- La migración de los siete Word continúa abierta. La extracción automática sirve como índice; cada bloque/imagen requiere cotejo humano.
- Auditoría y plan: `Auditoria_MAN-SOURCE-MIGRATION-NO-PDF-003.md`, `Plan_MAN-SOURCE-MIGRATION-NO-PDF-003.md`.
- Próximo paso: respaldar M11, comparar sus páginas/medios y sustituir los dos visores PDF por imágenes estáticas fieles. `main` permanece intacta.


## MAN-CP-MAN-SOURCE-MIGRATION-NO-PDF-003 — inicio de implementación ST-907
- Commit de auditoría: 26e9cc9e48a01b50e02031b9973648f43ac8abb4.
- Respaldos no versionados: M11 13566faa6e701cbfa9fecb7ab30ec70cc4df72c8; CSS 99788fea72e9067ce708c8088a628803e5f4d42d; workflow f899f8460655a364c0e97e17001445368e15c931.
- Se prepara integrador idempotente para convertir las dos páginas ST-907 a WebP, retirar iframes/enlaces PDF en M11 y actualizar registros/Beta.
- El resultado depende de la ejecución real de Actions y la revisión del commit generado.


## MAN-CP-MAN-SOURCE-EXTRACTOR-CSS-SELECTORS-001 — corrección de auditoría
- Run 47208595031: extracción documental PASS; inventario 645 filas, 524 archivos únicos, 97 duplicados reutilizados, cero errores.
- Bloqueo en scripts/integrar_infografia_m3.py: conteo textual interpretó dos apariciones de cada selector como duplicación; CSS muestra una regla base y un override móvil legítimo.
- Respaldo exacto previo del integrador: 4c5921ef2f61a2250dfcf77925a891fc3fa5f700.
- Se ajusta el control para aceptar 0 o 2 apariciones (base + responsive) y bloquear otros conteos; se conservan validaciones de diff, hashes, HTML y CSS.
- Repetir workflow completo y confirmar ejecución del integrador ST-907.


## MAN-CP-MAN-MODULE-JC371-NAV-001 — dependencias M12
- Auditoría de navegación: assets/js/navigation.js fija 11 módulos en paginación y TOC; QA visual, navegación y accesibilidad también limitan sus recorridos a M1–M11.
- La aserción visual M11 todavía espera los dos iframes PDF; debe cambiar a dos imágenes estáticas y ausencia de visor/enlaces.
- README.txt y Beta también declaran once módulos. Se actualizarán junto con M12 para no publicar un módulo huérfano.
- Auditoría: documentos/gestion/Auditoria_MAN-MODULE-JC371-NAV-001.md; plan M12 actualizado.


## MAN-CP-MAN-SOURCE-FORM-SEMANTIC-001 — corrección del integrador de formulario M3
- Run 47208977504: extracción completa y los integradores M3 previos pasaron; falla el integrador del formulario porque solo reconoce img-formato-orden-trabajo, mientras M3 usa img-formulario-orden.
- M3 confirma que imagen y enlace ampliado están dentro de div.img-container.img-formulario-orden. El parser también cerraba el contenedor ante cualquier div anidado.
- Respaldo exacto del integrador: 501033d531ef4a4e945fde45db232fd0c8377f7a.
- Se actualiza el parser para aceptar ambas clases, usar pila de divs y validar el selector CSS correspondiente. Se mantienen las demás comprobaciones.
- Repetir workflow completo y continuar con el integrador siguiente.


## MAN-CP-MAN-SOURCE-ST907-INTEGRATOR-SYNTAX-001 — corrección de sintaxis
- Run 47209367815: extracción y mapa PASS; integradores M3 previos PASS; paridad candidata 1,649 bloques PASS; el paso ST-907 falla por SyntaxError unmatched }.
- Respaldo del integrador defectuoso: blob bb71449ca034c3775f1116fa253d59fa6f209a64.
- Se reescribe sin diccionario intermedio. py_compile, ejecución local e idempotencia PASS; fixture confirma dos imágenes y cero iframes/enlaces PDF.
- Repetir Actions; no marcar M11 terminado hasta confirmar commit generado y QA real.


## MAN-SOURCE-MIGRATION-NO-PDF-003 — Fase 1 ST-907
- Respaldo previo M11: blob 13566faa6e701cbfa9fecb7ab30ec70cc4df72c8. Respaldo CSS: blob 99788fea72e9067ce708c8088a628803e5f4d42d.
- Los dos visores PDF de M11 §11.4 se sustituyen por imágenes WebP estáticas de las páginas fuente ST-907 (unidad/arnés y orden de trabajo); se eliminan enlaces de apertura PDF de la interfaz.
- El PDF original permanece únicamente en documentos/fuentes. El texto operativo sigue siendo HTML accesible.
- QA automatizado y revisión visual Beta pendientes.


## MAN-CP-MAN-SOURCE-QA-M11-IMAGES-001 — actualización de prueba M11
- Implementación confirmada: commit 120b45d392c19018f48e4bd6d6eebcb80867b0d5. M11 contiene dos figuras WebP, cero iframes y cero referencias al PDF; assets confirmados en el árbol GitHub (64,644 y 83,396 bytes).
- Run 47209809935: workflow de extracción SUCCESS, pasos 1–19 completados; commit generado por Actions.
- El QA visual anterior esperaba dos iframes PDF. Se actualiza para validar dos imágenes cargadas con alt y cero visor/enlace PDF.
- Respaldo exacto del script QA: f7305209a119a5a9ceb3c783b3202876b5393633.
- Pendiente: ejecutar workflow QA visual, navegación y accesibilidad en móvil/escritorio; revisar capturas.


## MAN-CP-MAN-MODULE-JC371-001 — inicio de implementación M12
- HEAD verificado: d3c7346a2b9e9c5e1cf1584e3736e24f6a826784. M12 aún no estaba publicado.
- Integrador scripts/integrar_dashcam_jc371.py: extrae párrafos, tablas e imágenes del DOCX y genera HTML contextual; no incrusta PDF.
- Workflow de extracción ejecutará el integrador y registrará auditoría, changelog, Beta y checkpoint en el commit generado.
- Navegación global se amplía a doce módulos. QA posterior obligatorio.


## MAN-CP-MAN-MODULE-JC371-QA-001 — ampliación de cobertura M12
- Commit QA navegación: 91a73c192e831473927ccb0368041d858a20a07d amplía TOC, grupos, rutas y paginación a 12 módulos.
- Commit QA accesibilidad: 7daeb6a15fb45f56ca2d63ae11bea2fea5760bbd amplía axe-core a M1–M12.
- La integración M12 y QA responsive siguen en ejecución; este checkpoint recupera la trazabilidad de los commits de QA.


## MAN-CP-MAN-MODULE-JC371-ITER-002 — correcciones y cobertura QA M12
- Run 47212485610 detectó SyntaxError en la expresión regular de comprobación PDF del integrador; se corrigió en 6dc20aa9fc8570b4251900dba1dd28142c7522a0.
- Se amplió QA visual productivo a M1–M12 y se añadieron comprobaciones de imágenes, alt, ausencia de PDF y contenido mínimo (7c74ddba9e63f5d52356852338060c590b0561ab).
- Navegación y axe-core se ampliaron en 91a73c192e831473927ccb0368041d858a20a07d y 7daeb6a15fb45f56ca2d63ae11bea2fea5760bbd.
- Integración M12 en rerun del workflow; verificar commit automático y resultados antes de cerrar.


## MAN-CP-MAN-MODULE-JC371-ITER-003 — CRC DOCX
- Run 47212739693 falló al leer `word/media/image13.png` por CRC histórico incorrecto en el paquete DOCX; el extractor existente ya aplica la misma tolerancia controlada.
- Se incorpora ese tratamiento al integrador JC371 en commit 8de6a6482f75f0529912a591cee040ca9bfa4fdb. Repetir workflow y validar imágenes extraídas.


## MAN-MODULE-JC371-001 — M12 integrado
- Se genera modulos/modulo12.html desde el DOCX fuente, con 18 secciones, 29 referencias de imagen y 28 WebP únicas.
- Inventario y SHA-256: documentos/gestion/Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md.
- QA pendiente; ubicación de montaje no se declara definitiva.


## MAN-CP-MAN-MODULE-JC371-001 — M12 publicado
- Workflow de extracción run 47213281518 SUCCESS; commit automático `e38b32e6885b1dbed83776c162bc0bd53bf58937` integra M12, 28 WebP únicas y 29 referencias visuales desde el DOCX (223 bloques, 18 secciones).
- `modulos/modulo12.html` tiene 29 figuras, 18 acordeones y cero referencias PDF. SHA del DOCX y medios en `Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md`.
- Commit `6311e6c30f02f58a860210ce4c69627423bee788` agrega restricciones visibles: discrepancia de ubicación pendiente, OBD2 opcional, SOS/relé remoto excluidos.
- QA de navegación, responsive y axe sobre el módulo generado pendiente de ejecución posterior al push de Actions.


## MAN-CP-MAN-JC371-PDF-PARITY-001 — recuperación de página 15
- Comparación de texto extraído del DOCX y PDF JC371: el PDF tiene 15 páginas; el DOCX contiene las secciones operativas, tablas y referencias visuales. La página 15 del PDF aporta cuatro párrafos de consideraciones finales que no aparecen en el DOCX.
- Se incorpora ese contenido literal en el integrador M12 y se documenta su procedencia: commit 8edc4441c9d1697b53b71a2c475b29f23212f3b0.
- Pendiente: rerun extracción para regenerar M12, confirmar el nuevo bloque y volver a ejecutar QA.


## MAN-CP-MAN-MODULE-JC371-PDF-PARITY-002 — M12 regenerado
- Workflow 47214063878 completó extracción y generación M12; HEAD de integración: `86fa4d61b72fb40f61152f9d10c91e6af8f066b2`.
- M12 final: 19 acordeones (18 secciones DOCX + consideraciones finales PDF p.15), 29 figuras, 28 WebP únicas y cero referencias PDF.
- SHA-256 DOCX y hashes de medios: Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md.
- Navegación/teclado y responsive PASS en run 47213594601 sobre la versión previa; axe-core y QA final pendientes.


## MAN-CP-MAN-WORD-MIGRATION-002-2D — precisión de desarmadores
- Se retomó el lote 2D desde la comparación de Manual Borrador parte II.
- Fuente: `Destornilladores` indica que el desarmador plano sirve para liberar seguros/grapas y realizar pequeñas palancas de desmontaje con precaución.
- M5 ya tenía medidas de seguridad para clips, pero faltaba explicitar ese uso limitado. Se añadió una viñeta con la condición «cuando el diseño lo permita», palanca controlada y preferencia por herramientas plásticas.
- Respaldo previo de `modulos/modulo5.html`: blob `ed9aebc2a53a5b3c7d5c5d82a396e70929ccb864`. Commit de cambio: `257759a69a328db377a5c6a69feae823538f2bc7`.
- QA M5 y regresión global pendientes.


## MAN-CP-MAN-WORD-MIGRATION-002-2D-2 — pelacables
- Se completó la siguiente omisión confirmada de Manual Borrador parte II: explicar que el uso correcto del desguarnizador conserva la integridad del conductor y reduce falsos contactos, calentamiento y fallas posteriores.
- M5 ya detallaba calibre, presión, retiro de aislamiento y conservación de filamentos; se añadió el efecto preventivo que faltaba.
- Respaldo previo M5: blob `749c63ea51b27784333566e71e6cc43a89204f7c`. Commit: `e926fd239c646fb3ef9aaa7d9f22ac9efa7651a5`. QA pendiente.


## MAN-CP-MAN-WORD-MIGRATION-002-2D-3 — remachadora
- Se amplió M5 con aplicaciones específicas de la remachadora/crimpeadora: terminales de ojo, horquilla y pala; conectores rápidos; conexiones de alimentación, tierra, relés y fusibles.
- Fuente: Manual Borrador parte II, bloque «Remachadora». Respaldo previo M5: blob `1e6f7971e1d905df10f8f7f48d88d18093316fd9`. Commit: `b05d38daf921a19e040414758dedaf48cb776638`. QA pendiente.


## MAN-CP-MAN-WORD-MIGRATION-002-2D-4 — materiales y preparación logística
- Se completó el apartado vacío «Otros materiales utilizados» de M5 con el contenido de Manual Borrador parte II: verificar kit antes de recibir/inspeccionar vehículo y no iniciar si falta un elemento requerido.
- Se añadieron GPS/modelos de referencia, arnés, OT, herramientas operativas, cinta y cinchos, terminales de tierra, relay de cinco pines cuando aplique bloqueo y botón SOS cuando corresponda al servicio.
- Respaldo previo M5: blob `154d535c31da0f9dee2c3d5f577849211d8cdd96`. Commit: `33b5b6f4934d866e5b7f0d2790a3ea42fa3c9bad`. QA pendiente.


## MAN-CP-MAN-WORD-MIGRATION-002-2D-5 — cúter
- Se amplía la descripción de M5 con los usos que faltaban según parte II: retirar aislamiento externo, cortar termocontraíble y cinchos, abrir fundas protectoras y preparar áreas para empalmes.
- Se conserva el requisito de cortes controlados y protección del cableado interno.
- Respaldo previo M5: blob `5f888af34beceb0eb1885d3204c2d80dfee7db1d`. QA pendiente.


## MAN-CP-MAN-WORD-MIGRATION-002-2D-6 — prevención de lesiones con desarmadores
- Se añadió a M5 la advertencia sobre deslizamiento de la herramienta y lesiones en manos/dedos, ausente en el texto actual y confirmada en parte II.
- Respaldo previo M5: blob `00c958030aae05b2b6df43bf8c516988c59196cc`. Commit: `8a32e92b24c45f1c388d150fa27bc88f1d9ad860`. QA pendiente.


## MAN-CP-MAN-WORD-MIGRATION-002-2D-7 — seguridad con cúter
- Se añadió la advertencia de mantener la mano que sujeta el cable fuera de la trayectoria de corte para prevenir lesiones en manos/dedos por deslizamiento de la hoja.
- Fuente: Manual Borrador parte II, bloque «Navaja o cutter». Respaldo previo M5: blob `c4a2070172712985a973afc4d4cbbbc4f37ba214`. Commit: `ad3566478ab136d4f049b8617f196b9d9f05b78b`. QA pendiente.


## MAN-CP-MAN-WORD-MIGRATION-002-2D-8 — criterio de crimpeado
- Se precisa en M5 que la cavidad de la remachadora se selecciona según calibre del cable, tamaño del terminal y tipo de conector, conforme a parte II.
- Respaldo previo M5: blob `cd8b5f6979be2b1c30c09e7a17010226563938d7`. La actualización se integra junto con checkpoint, tareas y changelog.


## MAN-CP-MAN-WORD-MIGRATION-003-1 — inspección funcional de asientos
- Inicio de revisión de parte III. M3 ya cubre estado de cabina, pertenencias, daños y registro fotográfico, pero no explicitaba desplazamiento de asientos ni ajuste de respaldos.
- Se añadió la comprobación de limpieza, desplazamiento y ajuste mecánico/eléctrico de los asientos.
- Respaldo previo M3: blob `6251c0ea484d978020e910c50a188d1a4a1f6dad`. QA pendiente.


## MAN-CP-MAN-WORD-MIGRATION-003-2 — preinstalación eléctrica y cables sensibles
- Se amplió M4 con contenido de parte III que no estaba desarrollado: verificación de 12/24 V, baterías en serie/paralelo, selección de bobina del relé, cautela con desconexión de batería, coaxial/fibra óptica y circuitos de airbags.
- Se incorporaron advertencias para medir con multímetro, no deducir voltaje por tipo de vehículo y no probar/cortar cables coaxiales, fibra óptica o sistemas críticos.
- Respaldo previo M4: blob `17b1f861273225155df4afdcb3198ffda3c06f71`. Auditoría: documentos/gestion/Auditoria_MAN-WORD-MIGRATION-002-PARTE-III.md. QA pendiente.


## MAN-WORD-MIGRATION-002-PARTE-IV-MOTO — preparación
- La revisión de parte IV identifica una sección no presente en M4: configuración de relé para motocicletas con apagado por pulso negativo y dos figuras asociadas.
- Se prepara integrador `scripts/integrar_parte_iv_motocicletas.py` para extraer `image1.jpeg` y `image2.jpeg` directamente del DOCX, añadir el apartado condicionado al modelo y respaldar M4 antes de editar.
- La ejecución, QA y publicación quedan a cargo del workflow de extracción.


## MAN-CP-MAN-WORD-MIGRATION-002-PARTE-IV-MOTO — corrección del integrador
- El workflow 47219243104 falló al publicar el commit de M12 por avance concurrente de la rama; no se modificó main.
- Se corrigió el control idempotente del integrador de motocicletas para detectar el título de la sección y no depender de una ruta de imagen, además de usar rutas explícitas para los dos WebP. Commit de corrección: `d2c9c41092e7bc8805acd9104f1fd835eb990e82`.
- Se vuelve a disparar extracción desde el HEAD actualizado; verificar M12 y M4 antes de cerrar.


## MAN-CP-MAN-WORD-MIGRATION-002-PARTE-IV-MOTO — forzar publicación
- La ejecución 47219645135 terminó SUCCESS, pero la verificación posterior en GitHub encontró que M4 y los dos medios no estaban en el árbol remoto; el script informó que no había cambios staged aunque el archivo local sí contenía la sección.
- Se corrigió el integrador para detectar por título, limpiar flags assume-unchanged/skip-worktree y usar `git add -f` explícito. Fix: `681592c278d38ebdf71768f413b2c161ee0e0abf`.
- Se dispara una nueva extracción para confirmar que M4, sus dos imágenes y la auditoría quedan realmente publicados. No marcar como completado hasta verificar el árbol remoto.


## MAN-CP-MAN-WORD-MIGRATION-002-PARTE-IV-MOTO — verificación de publicación
- M12 se verificó en remoto: 29 figuras y sección «Consideraciones finales» recuperada del PDF. SHA de `modulos/modulo12.html`: `81cb92a3ed48df2bd7a6f7765805296e1b10a383`.
- En run 47219645135 el paso M4 informó sección local, pero la verificación remota encontró M4 sin sección ni medios. El commit de M12 sí quedó publicado en el HEAD `0cf6e44ef89d5fb07cf6292b3e1f37a32310b0fa`.
- Se corrigió el script M4 para limpiar flags de índice y usar `git add -f` explícito. Se lanza un nuevo run desde el HEAD actual, sin otras ejecuciones de extracción concurrentes.
- No marcar parte IV como completada hasta verificar remotamente M4, las dos imágenes y la auditoría.


## MAN-CP-MAN-WORD-MIGRATION-002-PARTE-IV-MOTO — corrección de commit
- La ejecución 47220635818 generó y dejó staged `modulos/modulo4.html` y los dos WebP, pero no los publicó por una condición invertida al evaluar `git diff --cached --quiet`.
- El script imprimió «M4 motocicletas ya integrado» cuando sí existían cambios staged. Se corrige para hacer commit cuando `git diff --cached --quiet` devuelve código distinto de cero.
- Fix incluido en el mismo commit que dispara el siguiente run. Verificar que se publique M4 y sus medios antes de cerrar.


## MAN-CP-MAN-WORD-MIGRATION-002-PARTE-IV-MOTO — serialización de workflow
- El run 47220980633 falló al publicar M12 porque el run 47220635818 había avanzado la rama con el commit `082855327f7088604b54dc154672fae24622c9dd` (`Update modulo11.html`).
- La causa es concurrencia entre ejecuciones del workflow de extracción, no un conflicto de contenido. Se agrega grupo `concurrency` por rama con cancelación de ejecución anterior para impedir dos extractores escribiendo al mismo tiempo.
- El integrador M4 ya corrige el staging y la condición de commit. Se repetirá desde el HEAD actual y se verificará el árbol remoto.


## MAN-SOURCE-MIGRATION-NO-PDF-003 — idempotencia ST-907
- Run 47221419910 falló en el integrador ST-907 porque el bloque PDF ya había sido sustituido en un run anterior y el script no reconocía de forma robusta las imágenes estáticas existentes.
- Se corrige el integrador: reconoce las imágenes WebP esperadas y permite continuar cuando ya no hay visor/enlace PDF. La comprobación final sigue bloqueando cualquier referencia PDF restante.
- El siguiente run podrá continuar a M12 y M4 motocicletas sin detenerse por el estado ya migrado de M11.


## MAN-SOURCE-MIGRATION-NO-PDF-003 — rerun con trigger de workflow
- El integrador ST-907 fue corregido en `05f50c832c8b920043f042c5894951b5b9c4579d`, pero el push no generó ejecución de extracción por el filtro de rutas de la definición vigente en el default branch.
- Se modifica el propio workflow para disparar la extracción y validar M11 idempotente, M12 y M4 motocicletas desde el HEAD actual.


## MAN-WORD-MIGRATION-002-PARTE-IV-MOTO — reintento sin concurrencia
- El run 47221959607 completó M11 y fue rechazado al publicar M12 porque el run previo había adelantado el HEAD con `f13c8544c95dfd45d17f979a7fd6da418a5e526e` (`Update modulo11.html`).
- No hay ejecuciones de extracción activas. Se vuelve a disparar desde el HEAD real `f13c8544c95dfd45d17f979a7fd6da418a5e526e`, con `concurrency` por rama y la condición de commit M4 corregida.
- Verificar que M12 no genere commit innecesario y que M4 + dos imágenes se publiquen.


## MAN-CP-MAN-SOURCE-MIGRATION-NO-PDF-004 — corrección M11 post-edición
- QA visual run 47222115494 detectó que una edición posterior reintrodujo dos referencias PNG con espacios y dejó tres figuras, mientras el contrato M11 exige dos imágenes WebP estáticas y accesibles.
- Se restablecen los dos recursos canónicos `st907_referencia_arnes.webp` y `st907_orden_trabajo.webp`, se retiran los duplicados PNG y se ordena el marcado de la figura dentro del bloque de alimentación.
- QA navegación y axe-core PASS en run 47222115494; responsive requiere rerun tras esta corrección.


## MAN-CP-MAN-SOURCE-EXTRACT-SEPARATION-001 — inicio y auditoría
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30. HEAD auditado: 9167fb4ad668d2e67452354a6dc07fd14c56b28c. Base protegida: main, sin modificar.
- Se leyeron las dos normas vigentes y README.txt. README.md no existe en la raíz.
- Auditoría completada: el workflow exporta cada página PDF a PNG (líneas 89–94); ambos extractores conservan fallback de página completa; ST-907 usa esas páginas como imágenes; la extracción DOCX lista párrafos y después tablas, alterando el orden; el integrador JC371 usa alt/pies genéricos.
- Run extracción 47222363981 SUCCESS en commit 92e1d82053eefe134e3463fd7304d9f7a8ad0c04; Pages 47222740619 SUCCESS en HEAD 9167fb4. El checkpoint anterior no refleja aún varios avances registrados en Tareas_activas_28.md; se reconciliará sin borrar historial.
- Auditoría: documentos/gestion/Auditoria_MAN-SOURCE-EXTRACT-SEPARATION-001.md. Plan: documentos/gestion/Plan_MAN-SOURCE-EXTRACT-SEPARATION-001.md.
- Estado: auditoría y plan registrados; sin cambios de código productivo en este commit. Próxima fase: respaldos y corrección de extracción PDF/Word.


## MAN-CP-MAN-SOURCE-EXTRACT-SEPARATION-001 — implementación inicial
- Respaldos exactos no versionados: workflow 5ff4476f3e1fdc878de5ea392c422baa42f5834b; extractor PDF c6d75dcf4cd4889cc19190dd2e0e4352ac3b96d0; extractor local b38b88d6eb515a64bd51fcb397f412ac7ee95c03; ST-907 d64c1e2ca6a02786b168954bc4b4906f7d6ffc03; Dashcam 7e12a59eba7e4f048985c12aa472b997cb8d5aed.
- Se añade extraer_texto_fuentes.py: DOCX conserva el orden de párrafos/tablas y separa medios; PDF usa capa textual y OCR spa+eng en memoria cuando falta texto. No se escriben páginas como imágenes.
- Ambos extractores de medios excluyen objetos que cubren ≥82% de página y registran revisión sin generar página completa.
- Workflow instala Tesseract/OCR español y ejecuta self-test de página escaneada, figura independiente y orden DOCX.
- M11 cambia a medios DOCX independientes image2.jpeg/image3.png. Integrador M12 retira notas de procedencia y usa alt original cuando existe.
- Estado: implementación publicada en esta rama; Actions y Code Review pendientes. main sin modificar.


## MAN-CP-MAN-SOURCE-EXTRACT-SEPARATION-001 — corrección de workflow
- Run 47224946160 no llegó a crear jobs: el YAML quedó inválido por secuencias de salto de línea literales introducidas en la edición automática.
- Se normalizan los saltos y se reconstruye el paso Validate con py_compile, self-test y ejecución del extractor local. No se alteran los cambios funcionales de extracción.
- Próximo paso: verificar que Actions cree el job y revisar sus resultados completos.


## MAN-SOURCE-MIGRATION-NO-PDF-003 — M11 con medios independientes
- Las figuras M11 se generan desde image2.jpeg (unidad/arnés) e image3.png (formulario) del DOCX ST-907; el texto operativo permanece como HTML. No se usan páginas PDF renderizadas. QA pendiente.


## MAN-CP-MAN-SOURCE-EXTRACT-SEPARATION-001 — ajuste de vector y alt M12
- Run 47225051854 SUCCESS: self-test, extracción DOCX/PDF, mapa, inventario, integradores M3/M5/M7, ST-907 M11, Dashcam M12 y motocicletas M4.
- Artefacto: 261 medios DOCX, 360 imágenes PDF, 131 páginas con capa textual y 1 página OCR (confianza media 93.84); cero archivos pagina_completa y cero filas PDF_PAGE_FALLBACK.
- La inspección visual de páginas 2–8 y 37 identificó dos marcas finas de encabezado/pie, no diagramas; se filtran trazos decorativos y se mantienen como revisión solo dibujos con área significativa.
- Se corrige fallback de alt de M12 para usar el párrafo actual, no el texto residual del último bloque; se descartan etiquetas automáticas genéricas.
- Próxima validación: rerun y revisar inventario vectorial/alt final.


## MAN-CP-MAN-SOURCE-EXTRACT-SEPARATION-001 — completar helper local
- Se detectó en revisión estática que el extractor local llamaba a has_meaningful_vector_drawings sin tener definida la función (la firma real no coincidía con el patrón de inserción).
- Se incorpora la misma clasificación geométrica que el extractor principal antes de ejecutar el rerun. No afecta la extracción principal ya completada ni modifica main.


## MAN-CP-MAN-SOURCE-EXTRACT-SEPARATION-001 — limpieza editorial M12
- Se corrige el título inicial generado por el integrador Dashcam: «Contenido del manual fuente» se sustituye por «Introducción», evitando referencias editoriales al origen del material en el contenido visible.
- El fallback de alt M12 usa el texto del párrafo actual; el rerun previo confirmó el filtro vectorial y la clasificación de marcas de encabezado/pie.
- Próximo paso: ejecutar Actions y revisar el módulo M12 regenerado.


## MAN-SOURCE-EXTRACT-SEPARATION-001 — descripción de diagramas M12
- Se añaden descripciones verificadas para la unidad principal y sus dos láminas de identificación; los rótulos numerados permanecen integrados en las imágenes originales.
- El cambio de modulos/modulo12.html activa QA visual responsive, navegación y axe-core sobre M12 junto con el resto de módulos.
- Run 77 ejecutó extracción, mapa, integradores M3/M5/M7/M11/M12/M4 y publicación de artefactos; QA final pendiente.


## MAN-CP-MAN-SOURCE-EXTRACT-SEPARATION-001 — limpieza de respaldo temporal M4
- Code Review detectó que el integrador M4 creaba y añadía a Git un respaldo temporal, contrario a Normas_repositorio.md.
- Se elimina esa generación del script y se retira documentos/gestion/Respaldos/modulo4_pre_moto_20261203.html del árbol actual.
- Blob histórico de recuperación: 467ba52cd2b82c69da33bf44759d2c57128a0a59. No se conservarán respaldos temporales dentro del repositorio.
- La ejecución de extracción se repetirá para verificar que el integrador M4 no vuelva a crear el archivo.


## MAN-CP-MAN-SOURCE-EXTRACT-SEPARATION-001 — validación al 2026-12-03
- Rama: redesign/manual-ux-2026-11-30. HEAD al cierre de run 80: 63aa481a8a8fcf491214f92e8dd91931da98d981. main permanece protegida y sin modificaciones.
- Commits de implementación/continuidad: eb58b5a5c4b2fa1f5e2dce6f3d91a96afe347c3d (auditoría/plan); b340141c2741459cc86669815ee340112b414bab (extracción); 80403cf9d0ec0beeada50b277c7fe020481028d6 (workflow); 2c57b5c6c9574837c7bfc15b2b6ded178cc9da64 y ba4fb297eac73732154e8bfa890763dff831f302 (filtro vectorial); 141ebc4af3033def086971167da4a60040ee80d2 (título M12); 07ea28168cab8675a42c533a8bf9d2048d5384cf (alt M12); 904ac0a6e196d62bd6d6e671b8b91b74cb9fa021 (limpieza respaldo M4).
- Integración automática confirmada en M11/M12/M4; commit M4 actual 63aa481a8a8fcf491214f92e8dd91931da98d981.
- Workflow extracción run 47228224304 SUCCESS. QA visual run 47226823167: responsive 71/71 PASS; navegación/teclado PASS; axe-core continúa en Instalar Chromium.
- Artefactos: 261 medios DOCX, 360 imágenes PDF, 131 páginas con texto nativo y 1 OCR; ZIP sin páginas renderizadas, pagina_completa ni PDF_PAGE_FALLBACK.
- Code Review PASS: integrador M4 ya no crea respaldos versionados. Blob histórico de recuperación 467ba52cd2b82c69da33bf44759d2c57128a0a59.
- M11: dos imágenes WebP canónicas, sin duplicados. M12: 29 referencias/28 imágenes únicas, alt específico y orden XML DOCX.
- Pendiente: resultado axe-core y pruebas Beta físicas. Próxima tarea tras cerrar QA: MAN-WORD-MIGRATION-002 — lote 2D, prevención de lesiones.


## MAN-CP-MAN-SOURCE-EXTRACT-SEPARATION-001 — revisión axe-core y corrección M12
- Run QA 47226823167, commit evaluado 07ea28168cab8675a42c533a8bf9d2048d5384cf: los tres jobs terminaron SUCCESS (axe-core, navegación/teclado y responsive).
- El informe axe no equivale a cero hallazgos: M12 presentó una violación moderada landmark-unique porque varias regiones de tabla compartían el mismo aria-label. Se registraron además incomplete en M2/M3/M7/M8/M10/M12; las cuatro comprobaciones frame-tested de M7 requieren revisión externa/manual. No se detectaron violaciones críticas ni serias.
- Se corrige scripts/integrar_dashcam_jc371.py para generar nombres accesibles únicos por tabla y sección. El cambio activa nueva extracción y QA; resultado pendiente.
- Beta física sigue pendiente y no se simula. Se corrige la lista Beta para retirar expectativas obsoletas de visor PDF en M11.
- Estado actual remoto antes del commit de corrección: HEAD 5501a46fd0bedaae62bb39d04beb35b0acd893b2.


## MAN-CP-MAN-WORD-MIGRATION-002 — precisión de seguridad del cúter
- Se revisa M5 frente al bloque «Navaja o cutter» de Manual Borrador parte II.
- Se precisa que la hoja debe orientarse en dirección opuesta al cuerpo y al cableado interno. Se conservan los cortes superficiales/progresivos, longitud mínima de hoja, cutter retráctil con bloqueo y mano fuera de la trayectoria.
- No se agregan instrucciones ajenas a la fuente. Cambio registrado en el commit de esta actualización.
- Rama: redesign/manual-ux-2026-11-30. main permanece sin cambios.


## MAN-CP-MAN-WORD-MIGRATION-002 — cobertura de auditoría hasta M12
- Se detecta que scripts/auditar_paridad_word_html.py solo recorría M1–M11 pese a existir M12 JC371.
- Se amplía el inventario automático a M1–M12; se mantiene la clasificación como candidata y la obligación de cotejo humano, sin convertir POSIBLE_OMISION en omisión confirmada.
- Validación automatizada pendiente de ejecución en Actions. Rama redesign/manual-ux-2026-11-30; main sin cambios.


## MAN-CP-MAN-WORD-MIGRATION-002 — remachadora y fallas de crimpeado
- Cotejo de Manual Borrador parte II, párrafos 138–148, con M5 confirmó que faltaban los efectos de un crimpeado incorrecto y la finalidad de proteger la conexión frente a humedad, vibración y corrosión.
- M5 ahora enumera falsos contactos, sobrecalentamiento, caídas de voltaje, fallas intermitentes y desconexión por vibración; la protección se expresa sin imponer un material único.
- Cambio respaldado por la fuente DOCX; QA pendiente.


## MAN-CP-MAN-WORD-MIGRATION-002 — completar mapa de pines GV300 en M2
- El cotejo de la tabla 2 de Manual Borrador parte I confirma que la descripción HTML de la serie GV300 omitía los pines 4 (RXD), 5 (TXD), 7 (OUT3), 12 (IN1), 15 (AD1/IN3) y 16 (AD2).
- Se incorporan sus funciones y colores tal como aparecen en la tabla fuente, incluyendo que IN1 se marca «sin uso» en ese mapa y que AD1/IN3 depende de configuración.
- Se añade una advertencia de que no todos los pines se utilizan y que se debe confirmar revisión/etiqueta antes de conectar; conductores no utilizados deben aislarse individualmente, conforme a los párrafos 317–319.
- La información se limita a la serie GV300; no se extrapola a GV58LAU/GV75W. QA pendiente.


## MAN-CP-MAN-WORD-MIGRATION-002 — cotejo de paridad partes I y VII
- Se revisaron los 35 candidatos del informe word_html_parity.tsv. Las filas de parte I incluyen el mapa de conexión rápida de la serie GV300; los pines 4, 5, 7, 12, 15 y 16 estaban ausentes en M2 y se integraron en a18117e2c57e5eea129021af7af9b96db8039fc1.
- Los candidatos restantes de parte I se clasifican como presentes o parafraseados en M2, M4 y M7; no se agregan duplicados a partir de coincidencias heurísticas.
- Los candidatos de parte VII corresponden a consumo acumulado, comparación de consumo parasitario y tabla de tensión en reposo. Se cotejaron con M8: cálculos 0,58 mA, ejemplo 180/35/145 mA y todos los rangos de tensión están presentes; la redacción añade cautelas para evitar generalizar ejemplos.
- El informe no generó candidatos de paridad para partes III–VI. Esto no sustituye la revisión editorial completa ni la Beta.
- QA del commit M2 en ejecución: run 47243564712. Pages pendiente: run 47243562431. Las ejecuciones anteriores aparecen aún activas/en cola, sin conclusión; no se declaran PASS.


## MAN-CP-MAN-SOURCE-EXTRACT-SEPARATION-001 — landmark-unique M12 aplicado en HTML
- El informe QA 133 (run 47243176172, commit 5a12ea72) confirmó que el HTML remoto todavía contenía cuatro regiones con aria-label genérico repetido, aunque el integrador ya tenía una corrección prevista. La extracción que debía regenerar M12 seguía activa y no había publicado el resultado.
- Se corrige directamente modulos/modulo12.html con nombres accesibles únicos: identificación física, estados LED, accesorios y especificaciones técnicas.
- Se mantiene el cambio en scripts/integrar_dashcam_jc371.py para que futuras regeneraciones preserven la unicidad.
- QA nuevo activado por cambio M12; no se declara resuelto hasta confirmar cero landmark-unique en ambos viewports.


## MAN-CP-MAN-WORD-MIGRATION-002 — orden numérico de la referencia GV300
- Se ordena la lista ampliada de pines de M2 por numeración ascendente (4, 5, 7, 8, 9/10, 11–16) para facilitar consulta y cotejo en campo. No se modifica ninguna función ni asignación de color.


## MAN-CP-MAN-SOURCE-EXTRACT-SEPARATION-001 — concurrencia de extracción
- Run 47242996566 ejecutó extracción, self-test, mapa DOCX, extracción de medios y paridad correctamente; falló al publicar M12 porque la rama avanzó mientras la ejecución trabajaba sobre un checkout anterior (rechazo non-fast-forward).
- No hubo pérdida del árbol remoto ni modificación de main. El commit local de Actions no se publicó.
- Se cambia `cancel-in-progress` a `false` para que una nueva ejecución no interrumpa la extracción activa y quede en cola. Se vuelve a disparar desde el HEAD vigente.
- Para esta ejecución se evita realizar commits manuales hasta que el integrador publique y finalice; después se retoma la edición.


## MAN-CP-MAN-SOURCE-EXTRACT-SEPARATION-001 — precisión semántica de tablas M12
- La extracción run 47244016205 finalizó SUCCESS y publicó M12/M4 en el commit automático 723b80a04825419cf673b63dd36ddce92b9df13c.
- La revisión posterior detectó que la cuarta tabla (parámetros eléctricos y protecciones) heredaba el título de la sección «Accesorios», por lo que su nombre accesible no describía el contenido real.
- Se corrige M12 y el integrador para asignar nombres según los encabezados reales: identificación física, estados LED, accesorios incluidos y especificaciones técnicas. La corrección del integrador evita que futuras extracciones reintroduzcan el error.
- Respaldo previo: blob M12 f3ab7c7ca166c39830f66bd5b02f0709881aefef; blob del integrador d870f0035a6e2fda4082b48efd31aa826ab0dbb5. Comparación limitada a la etiqueta y a la construcción del aria-label.
- QA de navegación, responsive y axe del run 47243815924 terminó SUCCESS sobre el commit anterior cd00593505801387560e6cb603f92712c3f7e48d; se requiere nuevo QA sobre esta corrección y sobre el HTML recién integrado.
- Rama de trabajo: redesign/manual-ux-2026-11-30. main verificada sin cambios en 9371492ebe968f9b4f6913d1d6f5e319c5e063e9.


## MAN-CP-MAN-SOURCE-EXTRACT-SEPARATION-001 — QA del commit b92c3dd
- Extracción run 47254852055: SUCCESS. Los pasos de extracción, mapa DOCX, medios PDF/DOCX, integradores M3/M5/M7/M11/M12/M4, paridad Word→HTML y publicación de artefactos finalizaron correctamente.
- QA visual run 47254852071: los tres jobs finalizaron SUCCESS: axe-core WCAG M1–M12, navegación/teclado y responsive Chromium.
- Artefactos de QA publicados: qa-visual-manual-137, qa-navigation-manual-137 y qa-accessibility-manual-137. El éxito del job axe no se interpreta como cero hallazgos; el informe debe conservarse para revisión manual de resultados incomplete.
- Se valida que M12 mantiene nombres accesibles únicos para sus cuatro tablas y que el integrador aplica etiquetas basadas en encabezados. La tabla de especificaciones conserva «Especificaciones técnicas».
- Beta física y revisión de lector de pantalla siguen pendientes; no se simulan. Rama de trabajo: redesign/manual-ux-2026-11-30. main protegida sin modificaciones.


## MAN-CP-MAN-WORD-MIGRATION-002 — coherencia de uso de desarmadores M5
- En la revisión editorial posterior al QA global se detectó una contradicción dentro de la subsección «Desarmadores»: el párrafo principal recomendaba herramientas plásticas para clips de presión, pero una viñeta todavía permitía usar un desarmador plano para liberar seguros o grapas.
- Se corrige la viñeta para reservar el desarmador plano a tapas y puntos de fijación diseñados para esa herramienta; los clips de presión y molduras se liberan con herramientas plásticas.
- Cambio acotado a una viñeta de M5. No se amplía el procedimiento ni se cambia el alcance técnico. QA de regresión pendiente.


## MAN-CP-MAN-WORD-MIGRATION-002 — continuidad tras QA M5 y auditoría partes II–IV (2026-12-04)
- HEAD verificado: `14efefff3ff80f3829b9947a06ea8b4871119875`; rama `redesign/manual-ux-2026-11-30`. La rama base `main` no se modificó.
- Último cambio de producto: coherencia de desarmadores M5, commit `14efefff3ff80f3829b9947a06ea8b4871119875`.
- QA del commit: run 47321989608 SUCCESS en axe-core M1–M12, navegación/teclado y responsive Chromium; Pages run 47321988054 SUCCESS. Artefactos: qa-accessibility-manual-138 (15834445916), qa-navigation-manual-138 (15833873503), qa-visual-manual-138 (15832958967). El informe axe debe revisarse; SUCCESS no significa cero hallazgos.
- Auditoría focalizada II–IV: extracción trazable del run 47254852055 cotejada con M3/M4/M5. Desarmadores, remachadora, inspección de asientos y medios de motocicleta presentan correspondencia dentro del alcance revisado.
- Hallazgo abierto: advertencia de batería M4 demasiado permisiva frente a Parte III párrafo 56 y `Normas_repositorio.md`; requiere ajuste editorial para expresar la recomendación de no desconectar durante la instalación.
- No se modificó código en esta fase de auditoría. Plan y tarea registrados en `Plan_MAN-WORD-MIGRATION-002-REVISION-II-IV-001.md` y `Tareas_activas_29.md`.
- Próximo paso exacto: respaldo no versionado de `modulos/modulo4.html`, corrección mínima de la advertencia de batería, comparación inversa, Code Review y rerun de QA.
- Mantener bloqueados pinouts y procedimientos eléctricos/motocicleta dependientes de OEM o validación técnica.


## MAN-CP-MAN-WORD-MIGRATION-002 — corrección de recomendación sobre batería M4 (2026-12-04)
- Respaldo exacto no versionado de `modulos/modulo4.html`: blob `467ba52cd2b82c69da33bf44759d2c57128a0a59`; blob anterior `467ba52cd2b82c69da33bf44759d2c57128a0a59`.
- Se reemplaza únicamente el párrafo de la advertencia de batería para expresar la recomendación explícita de no desconectarla durante la instalación, conforme a Parte III párrafo 56 y `Normas_repositorio.md`.
- No se añaden procedimientos alternativos ni se cambian pinouts, relés, compatibilidad o diagramas.
- Comparación estática: sustitución exacta 1/1; conteos de etiquetas estructurales sin cambios. Code Review y QA global posteriores al commit pendientes.
- Rama `redesign/manual-ux-2026-11-30`; `main` sin modificar.

## MAN-CP-MAN-A11Y-ARIA-GROUP-M3-001 — corrección semántica (2026-12-04)
- QA run 47323089607 y Pages run 47323087868 sobre commit `9c374db1742e09a9b8fa2dcd8e485c520cf1e4c6`: tres suites Chromium SUCCESS y Pages SUCCESS.
- axe-core report: 0 violaciones, 0 críticas/serias/moderadas/menores; se revisaron reglas incomplete. M3 `aria-prohibited-attr` señaló `aria-label` sobre `div` genérico sin rol válido. M2/M8/M10/M12 tienen verificaciones de contraste incomplete por superposición/scroll; no se reportaron violaciones y el script de contraste no detectó relaciones inferiores a 4.5:1. M7 `frame-tested` queda incomplete por iframes de terceros; todos tienen título descriptivo.
- Corrección: se añade `role="group"` al contenedor `.dashboard-warning-layout` para dar soporte semántico al nombre accesible existente. Sin cambio visual.
- Próximo: QA completo y continuar auditoría de parte IV en terminales, batería y límites de instrucciones de corte.


## MAN-CP-MAN-WORD-MIGRATION-002 — cierre de paridad partes II–IV (2026-12-04)
- Auditoría de cobertura cerrada: Parte II herramientas M5 y logística/OT M3; Parte III recepción/inspección M3 y preinstalación M4; Parte IV arnés/empalmes/terminales M4, botón de pánico M2 y criterios generales de señales/corte M7.
- No se confirman omisiones materiales en el contenido general. Los pasos específicos de corte/ignición y conexiones por color/pin de Parte IV se excluyen de la guía general hasta validación OEM/autorización técnica.
- M4 commit `9c374db1742e09a9b8fa2dcd8e485c520cf1e4c6`: QA axe, navegación, responsive y Pages SUCCESS. Informe axe: 0 violaciones; incomplete revisados. M3 role semántico corregido en commit `fe26a71faddaa2991a3c9b04745f6dfd9aaabc1d`; QA posterior pendiente.
- Próximo paso: cerrar QA del commit M3 y ejecutar Beta manual de recepción M3 a 390/1366 px. No declarar Beta física.


## MAN-CP-MAN-BETA-M3-RECEPCION-001 — preparación de Beta manual (2026-12-04)
- Se amplía `Pruebas_Beta_Manual.md` con una lista específica para M3: recepción, OT/Tracklink, inspección interior/exterior, avisos de seguridad, figuras, navegación, teclado y lector de pantalla.
- Commit de corrección semántica M3: `fe26a71faddaa2991a3c9b04745f6dfd9aaabc1d` (`role="group"` en `.dashboard-warning-layout`).
- Commit documental de paridad II–IV: `a7d80e1dbde491a89f1d0621e29836036cda6884`.
- QA actual del commit de corrección semántica: run 47323941780; navegación PASS, axe/responsive en curso al momento del registro. Pages run 47323940785 en curso. No declarar cierre hasta consultar resultados.
- Beta física y lector de pantalla no se simulan; requieren dispositivo/navegador real y registro de evidencia.


## MAN-CP-MAN-UX-RECEPTION-IMG-009 — matriz visual Parte II (2026-12-04)
- Se inspeccionaron los 33 medios de Parte II desde artifact 15802034200 y sus contextos DOCX; destinos mapeados a M3/M5/M7.
- Duplicados exactos por SHA: image12/image13, image27/image29 e image28/image30. hdphoto1 WDP (relé Bosch), hdphoto2 WDP (warning) ya tienen cobertura; hdphoto3 WDP corresponde al formulario de recepción.
- WMF image18 y EMF image21 se convirtieron en copias PNG solo para inspección. No se modificaron los originales ni se añadieron recursos al repositorio.
- image11 y el asset publicado m1_inspeccion_de_vehiculo_4.png corresponden a un formulario ilustrativo de recepción, conservado en su contexto documental.
- M3 semántica corregida en fe26a71; QA run 47323769935 SUCCESS: axe 0 violaciones y M3 sin incomplete, responsive 71/71, navegación 129/129. Pages de commit documental d8eec85 run 47324221952 SUCCESS.
- Beta M3 queda preparada en checklist, pero la prueba física/lector de pantalla no se simula y se difiere hasta completar implementación.
- Siguiente: MAN-UX-INTRO-IMG-001, continuar cobertura global de medios sin repetir Parte II.


## MAN-CP-MAN-REPAIR-TREE-001 — restauración de cambios funcionales (2026-12-04)
- Revisión del árbol del commit `06389e4896c8fe6e117d3cc409ec9937ad6957de` detectó que dos commits documentales se habían creado desde un árbol base antiguo y no preservaron dos cambios funcionales recientes.
- Se restauran en esta rama, sin alterar otros archivos: M3 `role="group"` para `.dashboard-warning-layout` y la recomendación expresa de no desconectar la batería en M4.
- La corrección de M3 ya tuvo QA SUCCESS en commit `fe26a71faddaa2991a3c9b04745f6dfd9aaabc1d`; M4 ya tuvo QA SUCCESS en `9c374db1742e09a9b8fa2dcd8e485c520cf1e4c6`. Se ejecutará QA de regresión sobre el nuevo HEAD para verificar ambos cambios simultáneamente.
- En adelante, crear cada árbol usando el SHA del árbol del HEAD padre inmediato; no reutilizar el árbol base de un commit anterior.


## MAN-CP-MAN-UX-005 — inspección final de ocho figuras y corrección de duplicado (2026-12-04)
- Run 47325866054 QA PASS: responsive, navegación/teclado y axe. Axe: 0 violaciones; M3/M4/M7 sin incomplete a 390/1366. Pages run 47325865731 SUCCESS.
- Artefacto visual 15835568671: capturas M3/M4/M7 1366/390 inspeccionadas. Las ocho figuras previamente pendientes tienen contexto/alt comprobados.
- M3 _21/_22 se presentan en región horizontal scrollable móvil con hint y foco; M4 empalmes _3/_6 y terminales _4/_7 correctos.
- M4 terminales _2 y M7 relé _4 comparten blob `5a9a5f992da4bab600eced5a6e48d886cb6a952b`, imagen específica L200 2025. Se retira solo el contenedor M4; se conserva la referencia M7 contextualizada.
- M4 y M3 funcionales restaurados y validados en commit 8fa9d91a6a030538d61a99b4e851c278c2f834e1: M4 recomendación de batería y M3 role=group presentes. La corrección de duplicado se registra en commit siguiente.
- Siguiente: QA de regresión tras retirar la referencia duplicada; actualizar 79/79 figuras y continuar con MAN-UX-003/P2 solo tras revisar las dependencias P1 restantes.


## MAN-CP-MAN-UX-005 / MAN-UX-003 — cierre visual y auditoría estructural (2026-12-04)
- Commit funcional validado: `d71fa0c684ed08ae26cd0af8fa1ad1be09ceff90`.
- M4: se retiró un contenedor duplicado de la imagen L200 en §4.3; respaldo exacto M4 blob `5c94e91830f295f94e9edec1b373530e93facf5d`. La comparación inversa al reinsertar el bloque reconstruye el HTML byte por byte; M7 conserva una referencia contextualizada al mismo blob.
- QA run 47327144457 SUCCESS: 71/71 responsive, 129/129 navegación/teclado, axe 0 violaciones; M3/M4 sin incomplete y M7 un incomplete `frame-tested` por iframe externo. Pages run 47327142626 SUCCESS.
- MAN-UX-005: 79/79 figuras técnicas inspeccionadas; 10 iconos warning decorativos preservados. Tarea cerrada.
- MAN-UX-003: 558 archivos; raíz con index.html/README.txt y áreas separadas. No se requiere migración. PDF duplicado se conserva por trazabilidad.
- MAN-UX-TOOLS-DETAIL-007 y MAN-UX-RECEPTION-008 superan QA global.
- Pendientes externos: derechos/pertinencia hdphoto1, cuatro QR de Parte V y diagramas dependientes de OEM; Beta física/lector de pantalla.
- Siguiente: MAN-UX-PARTV-IMG-006, cotejo contextual de los cuatro QR sin insertarlos hasta verificar disponibilidad, contenido y autorización.


## MAN-CP-MAN-UX-003 / MAN-UX-005 — cierres y siguiente continuidad (2026-12-04)
- Commit documental de auditoría: `6d1d7dc7a6214d6987b88b643f88d5b496b8ecb5`; rama `redesign/manual-ux-2026-11-30`.
- MAN-UX-003 cerrada sin migración: árbol 558 archivos, raíz solo index.html/README.txt, áreas separadas. PDF duplicado en dos rutas conservado por trazabilidad.
- MAN-UX-005 cerrada: 79/79 figuras técnicas inspeccionadas; una referencia duplicada L200 retirada de M4 y conservada en M7.
- MAN-UX-004, MAN-UX-TOOLS-DETAIL-007 y MAN-UX-RECEPTION-008 validadas por QA global.
- QA funcional d71fa0c684ed08ae26cd0af8fa1ad1be09ceff90: run 47327144457 SUCCESS (71/71 responsive, 129/129 navegación/teclado, axe 0 violaciones; M3/M4 sin incomplete, M7 frame-tested externo); Pages 47327142626 SUCCESS.
- Pendientes externos: pertinencia/derechos hdphoto1, QR YouTube y diagramas OEM, Beta física/lector de pantalla.
- Siguiente tarea: MAN-UX-PARTV-IMG-006, cotejo contextual de cuatro QR sin insertarlos hasta validar disponibilidad, contenido y autorización.


## MAN-CP-MAN-UX-PARTV-IMG-006E — correlación local de QR (2026-12-04)
- Los cuatro QR de Parte V se cotejaron con M7: IDs de YouTube coinciden 4/4 con los embeds existentes (bomba tradicional, bomba tipo ignición, Sleep Mode y métodos de apagado en motocicletas).
- No se añaden QR ni enlaces duplicados. Disponibilidad, contenido actual y permiso de distribución siguen pendientes; el QA no puede inspeccionar los iframes de terceros (`frame-tested` incomplete).
- Pages run 47328815875 SUCCESS en commit 4c046b8148ed5a24f13e1029126e630082883a14.
- Siguiente: continuar cotejo seguro de Parte V y mantener bloqueadas imágenes de fusileras/relés/BCM/CDI sin validación OEM.


## MAN-CP-MAN-UX-PARTV-IMG-006E / CUT-METHODS-005 — alcance y QA (2026-12-04)
- Los cuatro QR de Parte V coinciden 4/4 con embeds ya existentes en M7; disponibilidad, contenido audiovisual y autorización de distribución siguen sin validación externa.
- Aclaración de alcance: M7 §7.1 conserva contenido fuente previo de Parte IV sobre relé de cinco pines y caso L200 2025 bajo advertencia de no universalidad/validación OEM. M7 §7.5 es el resumen seguro de Parte V y no añade pinouts ni pasos de corte. No mezclar ambos ámbitos ni retirar contenido de Parte IV dentro de la tarea Parte V.
- MAN-UX-PRESABERES-002 completada por QA global; M1 390/1366 axe 0 violaciones y 0 incomplete.
- MAN-UX-TOOLS-003A completada por QA global; image13 con marca de agua sigue excluida (003B bloqueada).
- M7 §7.5 mantiene restricciones y stop conditions; axe 0 violaciones, un incomplete `frame-tested` por iframe externo.
- Siguiente: continuar MAN-UX-INTRO-IMG-001 con el cotejo global restante de fuentes/módulos; no insertar recursos o procedimientos no validados.


## MAN-CP-MAN-UX-009/010/011 — captura de portada en tablet (2026-12-04)
- La prueba de navegación `scripts/qa/navigation-manual.cjs` se amplía de 360/1366 a 360/768/1366 para generar `index-768.png` y comprobar menú, TOC, búsqueda, enlaces profundos y retorno también en tablet.
- Motivo: MAN-UX-011 exige evidencia visual en móvil, tablet y escritorio. El QA responsive ya incluye 768 px, pero la suite de navegación solo capturaba 360 y 1366.
- No cambia el producto; solo la matriz de pruebas. El siguiente run determinará PASS/FAIL.


## MAN-CP-MAN-UX-PERIPHERALS-PARTVII-001 — brecha de cobertura periféricos (2026-12-04)
- Cotejo Parte VI 6.5.6–6.10 y Parte VII 7.1–7.2 contra M3–M10: M9 cubre vehículos no aptos, M4/M5 terminales y alimentación, M7 apertura/bloqueo, M6 desinstalación/reactivación, M8 fallas, M3/M4 pruebas y documentación.
- Brecha: falta resumen de instalación/compatibilidad para parlante, buzzer, sensor de temperatura y sensor de combustible; micrófono solo se menciona como componente del arnés, sin servicio/consentimiento.
- Plan: añadir sección segura en M4, solo compatibilidad y autorización; no pinouts 9/10 o 7 sin validación OEM; no instrucciones de ocultamiento del micrófono ni cableado genérico de sensores.
- Baseline: run 47329906264 nav 150/150, responsive 71/71 en 360/390/768/1366, axe 0 violaciones; Pages 47329904698 SUCCESS.


## MAN-CP-MAN-UX-PERIPHERALS-PARTVII-001 — resumen seguro implementado (2026-12-04)
- M4 incorpora el nuevo acordeón `4.5. Periféricos adicionales` con micrófono, parlante, buzzer, sensor de temperatura y sensor de nivel de combustible.
- Se limita micrófono a solicitud del cliente/servicio contratado y confidencialidad; no se trasladan instrucciones de ocultamiento ni ubicación encubierta.
- No se publican pinouts del parlante (9/10) ni buzzer (7/cable café) sin validación OEM/variante. Sensores se describen sin cableado genérico.
- Respaldo exacto de M4 previo a la inserción: blob `10fcd5e687b59a7d1e23278de42ca665acb87ec9`.
- QA de regresión y comparación inversa pendientes en el commit de implementación.


## MAN-CP-MAN-UX-012 — ampliar QA de módulos a tablet (2026-12-04)
- La suite `scripts/qa/visual-manual.cjs` amplía las pruebas productivas M1–M12 de 390/1366 a 390/768/1366 px, abriendo todos los acordeones, cargando imágenes y comprobando overflow, alt y errores JS.
- Motivo: la matriz global ya incluía 768 en mockups, pero no en las 12 páginas productivas; se cierra esa brecha para validar tablet realista.
- El siguiente run debe validar también el nuevo acordeón M4 §4.5 en tablet.


## MAN-CP-MAN-UX-PERIPHERALS-PARTVII-001 — QA cerrado (2026-12-04)
- HEAD probado: `0f434938ca3cb1b274941217bec7e3bc6193f18b`.
- M4 §4.5 revisado estáticamente; el contenido de los cinco periféricos respeta compatibilidad específica y límites de seguridad, sin pinouts universales ni instrucciones de ocultamiento.
- QA run 47332026121 SUCCESS: visual 83 ejecuciones PASS, cero incidencias; M4 producción 390/768/1366 sin overflow, imágenes rotas, alt ausentes o errores JS; navegación/teclado PASS.
- axe-core: cero violaciones; M4 sin incomplete. Resultado global REVIEW por incomplete en otros módulos/iframes externos; accesibilidad global y lector de pantalla siguen pendientes.
- Pages run 47332023819 SUCCESS.
- Próximo trabajo: MAN-UX-INTRO-IMG-001, cotejo de introducción y medios Parte I con fuentes y M1. Presaberes no se repiten.


## MAN-CP-MAN-UX-M6-VISUAL-003 — brecha visual de M6 (2026-12-04)
- La matriz Parte III identifica image25–42 como conectores, herramientas plásticas, paneles, arneses y secuencias de desmontaje; M6 solo contiene una figura informativa de herramientas plásticas y un icono decorativo.
- Existe una oportunidad visual, pero no se asigna cada imagen a un subtítulo por inferencia. Licencia/procedencia y contexto exacto no están verificados.
- No se cambió HTML ni assets. Próximo: inspeccionar archivos originales y mapa DOCX uno por uno, verificar derechos y correspondencia; excluir diagramas de circuitos/cableado sin aprobación OEM.
- Auditoría: `Auditoria_MAN-UX-M6-VISUAL-003.md`.


## MAN-CP-MAN-UX-M6-VISUAL-003B — cotejo individual de medios Parte III (2026-12-04)
- Rama `redesign/manual-ux-2026-11-30`; HEAD de inicio `9eb10b9f6bf8f974edb5fbbec881be047f92a611`.
- Recuperados artefactos 15802034200 (medios) y 15801679217 (trazabilidad); inspeccionados individualmente los medios image25–42 de Parte III y sus párrafos DOCX.
- M6 línea 41 ya contiene herramientas plásticas; image27/image31 son duplicados exactos y redundantes. image29/image33.jpeg y image30 podrían ilustrar clips/paneles, pero carecen de modelo/procedencia/licencia acreditados; se retienen.
- image32/image36.jpeg y image35–42 se excluyen por pertenecer a cableado/instalación; image33.png contiene metadato de posible generación IA; image34/image38 son iconos de advertencia redundantes.
- Duplicados exactos confirmados: image25/28, image27/31, image29/33.jpeg e image32/36.jpeg.
- Decisión: no se modifica M6 ni assets; no hay inserción aprobada. Auditoría `Auditoria_MAN-UX-M6-VISUAL-003B.md`, plan `Plan_MAN-UX-M6-VISUAL-003B.md`.
- Siguiente: continuar MAN-UX-INTRO-IMG-001 con la próxima brecha de medios/módulo sustentada por la matriz global.


## MAN-CP-MAN-UX-IMG-MATRIX-004B-CORRECTION — actualización de estado (2026-12-04)
- La infografía Parte II image16 ya está publicada en M3 como `assets/images/m3_aseguramiento_area_trabajo.webp`, HTML línea 172.
- Commit de integración: `b92122d4f21f9e8a18b24aae8fb183c7765a3a4e` (MAN-UX-IMG-MATRIX-004C).
- QA global posterior: run 47332026121 SUCCESS (responsive, navegación/teclado y axe-core).
- Se corrige la afirmación obsoleta de 004B: no queda pendiente insertar image16 ni se debe duplicar. Auditoría global actualizada.


## MAN-CP-MAN-UX-NAV-092B — inicio QA sub-TOC M3 (2026-12-04)
- HEAD de inicio `f20c4c96045b1e0bad1fd7b0c9ec8c05749f1921`.
- Auditoría confirma que el test de navegación no verifica los enlaces internos de M3; el HTML actual contiene 12 headings con ID/data-toc-label, no diez.
- Se limitará el cambio a `scripts/qa/navigation-manual.cjs`; no se modifica código de producción.
- Respaldo exacto del script como blob no referenciado: `8ff8c3f3eafd662d2162b3fcf21dd7aea974f242`.
- Auditoría `Auditoria_MAN-UX-NAV-092B.md`; plan `Plan_MAN-UX-NAV-092B.md`.


## MAN-CP-MAN-UX-NAV-092B — QA runtime parcial (2026-12-04)
- Commit de implementación de test: `ceea1df5bc01ba70e0c716aad81701f73d2db155`; rama `redesign/manual-ux-2026-11-30`.
- Run 47338830681: navegación/teclado SUCCESS 156/156; sub-TOC M3 12/12 enlaces y destinos/labels correctos; primer enlace móvil y último tablet abren el panel y muestran el heading.
- axe-core job SUCCESS; reporte pendiente de inspección.
- Responsive job aún en ejecución. Mantener tarea abierta hasta conclusión del run y Pages.


## MAN-CP-MAN-UX-NAV-092B — cierre QA sub-TOC M3 (2026-12-04)
- Commit de test: `ceea1df5bc01ba70e0c716aad81701f73d2db155`.
- Run QA `47338830681` SUCCESS: navegación/teclado 156/156, responsive 83 ejecuciones/0 incidencias, axe 0 violaciones.
- Sub-TOC M3: 12 enlaces generados, IDs/labels/orden coincidentes con fuente; primer enlace en móvil y último en tablet expanden panel y dejan heading visible con hash correcto.
- Pages commit de test `ceea1df5`: run `47338830193` SUCCESS.
- M3 no tiene incomplete axe. El resultado global mantiene REVIEW por incomplete en M2/M7/M8/M10/M12; lector de pantalla/Beta manual siguen pendientes.
- Code Review favorable: solo cambia `scripts/qa/navigation-manual.cjs`; no cambia código de producción.


## MAN-CP-MAN-UX-PARTVII-IMG-008 — cierre de auditoría visual (2026-12-04)
- HEAD auditado: `f439f24e8cbe2e8df37ce63de3ee30d04b805d60`; rama `redesign/manual-ux-2026-11-30`.
- Fuentes Parte VII verificadas con artefactos del workflow `47254852055`: medios `15802034200`, trazabilidad `15801679217`.
- Inspección visual individual: 23/23 imágenes únicas, con SHA-256 y contexto DOCX documentados en `Auditoria_MAN-UX-PARTVII-IMG-008.md`.
- M2 §2.3.3–2.3.6 ya contiene el contexto de periféricos; M4 §4.5 cubre el resumen de cinco periféricos; M8 mantiene triage sin procedimiento de fusibles. No se identificó inserción justificada.
- Se retienen medios sin licencia/procedencia, pines sin OEM exacto, etiqueta con identificador visible y recursos con aviso de posible generación IA. No se modifican HTML/assets.
- Plan: `Plan_MAN-UX-PARTVII-IMG-008.md`. Siguiente: continuar matriz global de las siete partes; Beta manual/lector de pantalla continúa pendiente.


## MAN-CP-MAN-UX-PARTV-QR-011 — inicio de QA runtime de videos (2026-12-04)
- HEAD auditado: `3e2e1e9d97b29d738ff25ca66e5bb380b8f3f3e6`; rama `redesign/manual-ux-2026-11-30`.
- M7 contiene cuatro iframes YouTube Privacy Enhanced Mode: `qtF-RcteLsk`, `gukqmK_ywoU`, `Cn7qpCiL9WU`, `IfSSr1jprfs`.
- La suite visual cubre M1–M12, pero no valida respuesta HTTP/carga de frames externos; se añadirá prueba específica sin alterar URLs ni producción.
- Respaldo exacto de `scripts/qa/visual-manual.cjs`: blob `fe4bfd7cab6bc59c742cbb497139302d498be0c6`; SHA `fe4bfd7cab6bc59c742cbb497139302d498be0c6`.
- Auditoría/plan: `Auditoria_MAN-UX-PARTV-QR-011.md`, `Plan_MAN-UX-PARTV-QR-011.md`.


## MAN-CP-MAN-UX-PARTV-QR-011 — cierre QA de embeds M7 (2026-12-04)
- Commit de prueba `fffecf537518a768e290d0c2ff55398adf4e80e3`; solo `scripts/qa/visual-manual.cjs` modificado (+48/-2 líneas).
- Run QA `47347303505` SUCCESS: 84 ejecuciones, 0 incidencias; navegación/teclado SUCCESS; axe-core SUCCESS.
- Los cuatro embeds de M7: IDs únicos, títulos/host correctos, HTTP 200, frame cargado, elemento `video` presente y `playerReady=true`.
- No se simuló pulsar Play ni se validó reproducción audiovisual continua: `playbackVerified=false`. Beta/manual pendiente.
- Primer run `47347186145` falló por carrera de instrumentación; listeners se registran antes de expandir paneles en el test corregido.
- Pages run `47347302631` SUCCESS. Código productivo/URLs sin cambios.
- Auditoría `Auditoria_MAN-UX-PARTV-QR-011.md`, plan `Plan_MAN-UX-PARTV-QR-011.md`.
- Próximo: continuar MAN-UX-PARTV-IMG-006 con la revisión de figuras técnicas bloqueadas por validación OEM/seguridad, sin generalizar diagramas.


## MAN-CP-MAN-UX-RECEPTION-008 — cierre QA de navegador (2026-12-04)
- Implementación: commit `983a17eeae5af89225a95ffaa54a24f0de42e04b`; comparación contra respaldo y Code Review estático favorables.
- QA run `47327144457` SUCCESS: responsive 71/71; navegación/teclado 129/129; axe 26 escaneos, 0 violaciones y 0 hallazgos críticos/serios.
- M3 en 390/1366 px: HTTP 200, 0 violaciones y 0 incomplete. Pages `47327142626` SUCCESS.
- Accesibilidad global permanece REVIEW por incomplete en M2/M7/M8/M10/M12; Beta física y lector de pantalla pendientes.


## MAN-CP-MAN-UX-EDT-140 — cierre QA de higiene M6 (2026-12-04)
- M6 §6.4 `m6-higiene-limpieza` está presente en el HEAD probado `0f434938ca3cb1b274941217bec7e3bc6193f18b`; 6.1–6.3 se conservan.
- Run QA `47332026121` SUCCESS: responsive 83 ejecuciones/0 incidencias; M6 390/768/1366 sin overflow, imágenes rotas, alt ausentes ni errores JS.
- axe-core M6 390/1366: 0 violaciones y 0 incomplete; navegación/teclado SUCCESS. Pages `47332023819` SUCCESS.
- Cierre de QA automatizado. Beta física y lector de pantalla pendientes; informe global REVIEW por incomplete en M2/M7/M8/M10/M12.


## MAN-CP-MAN-UX-IGN-SAFE-012 — inicio de corrección de seguridad M7 (2026-12-04)
- HEAD auditado: `b247a8d5a89d1bf99cf2d1e2d16d937b083487d1`; rama `redesign/manual-ux-2026-11-30`.
- Hallazgo: M7 §7.2.3 líneas 348–353 aún recomienda cortar un conductor sospechoso como prueba para identificar ignición; DOCX Parte IV §6.2, párrafos 217–219, también contiene prueba de corte invasiva.
- Contradice los límites seguros de M7 §7.5. Se retirará solo la prueba de corte, sustituyéndola por verificación documental/no invasiva OEM y detención/escalamiento.
- Respaldo M7: blob `4a3abcb81295cce9766b35cacae744a30a800c8d`; SHA `4a3abcb81295cce9766b35cacae744a30a800c8d`.
- Auditoría/plan: `Auditoria_MAN-UX-IGN-SAFE-012.md`, `Plan_MAN-UX-IGN-SAFE-012.md`.


## MAN-CP-MAN-UX-IGN-SAFE-012 — cierre de corrección M7 (2026-12-04)
- Commit funcional `832edeab89d2b82f771c017c545e39cb31ce4016`; solo cambia el párrafo de M7 §7.2.3 (+2/-2 líneas).
- Se elimina la prueba de corte genérica y se sustituye por validación documental OEM para vehículo exacto, métodos no invasivos autorizados y detención/escalamiento.
- Diff revisado: 9 IDs únicos, un main balanceado, 144 tags de apertura/cierre balanceados; sin texto de prueba de corte.
- Run `47349228619` SUCCESS: responsive 84 ejecuciones/0 incidencias, navegación SUCCESS, axe 0 violaciones/0 críticos-serios. M7 mantiene 1 incomplete por iframe externo; global REVIEW.
- Pages `47349227199` SUCCESS.
- MAN-UX-IGN-SAFE-012 cerrada; MAN-UX-CUT-METHODS-005 sigue abierta para contenido OEM específico pendiente.


## MAN-CP-MAN-UX-IMG-073 — cierre de QA automatizado (2026-12-04)
- Los ocho alt descriptivos permanecen aplicados; rutas y atributos comprobados en M3/M4/M7.
- Run `47332026121` SUCCESS: responsive 83 ejecuciones/0 incidencias; M3/M4/M7 390/768/1366 sin imágenes rotas ni alt ausentes.
- axe-core: M3/M4 sin incomplete; M7 conserva 1 incomplete de iframe externo, sin violaciones. Navegación SUCCESS; Pages `47332023819` SUCCESS.
- Cierre de QA automatizado; lector de pantalla y pruebas manuales siguen pendientes de Beta.


## MAN-CP-MAN-SRC-074 — cotejo de recepción M3 (2026-12-04)
- HEAD auditado: f767fc7dbf974493f7c6466b8d7fa5b666c750eb; rama redesign/manual-ux-2026-11-30.
- Fuente PPTX de recepción, diapositivas 5–13, renderizada y cotejada con M3.
- M3 ya contiene: cinco criterios de área (líneas 161–170); ocho elementos de inspección interior (193–206); pertenencias/daños/faltantes/evidencia fotográfica (207–214); parking, P/neutral, freno/embrague, Smart Key y testigos (232–267); inspección exterior y comunicación al cliente.
- Corrección de destino: el flujo está en M3, no M2 (Sistemas GPS). No duplicar.
- No se cambia HTML. Se cierra la correspondencia editorial; Smart Key queda pendiente de confirmación OEM por modelo, ya que PPTX y PDF describen estados distintos (modo ignición y arranque).
- Auditoría/plan: Auditoria_MAN-SRC-074.md, Plan_MAN-SRC-074.md.



## MAN-CP-MAN-UX-PARTV-IMG-006E — cotejo visual Parte V (2026-12-04)
- HEAD auditado: `f6cb59368b3bf4b1bfd8de382350e7e994df2642`; rama `redesign/manual-ux-2026-11-30`.
- Inspección visual y mapa DOCX de los 31 medios completados; las decisiones individuales están en `Matriz_imagenes_Parte_V.md` y `Auditoría.md`.
- QR: run `47347303505` SUCCESS, 84 ejecuciones/0 incidencias; cuatro embeds HTTP 200, frame cargado y `playerReady=true`; no se certifica reproducción (`playbackVerified=false`). Pages `47347302631` SUCCESS.
- image13: lámina compuesta excluida; se usan iconos individuales existentes. image14: `m7_testigo_motor.webp` ya publicado. image24: duplicado exacto del warning existente.
- No se sustituyen diagramas M7. Figuras de fusileras/relés/BCM/CDI permanecen retenidas hasta validación OEM por variante y derechos/procedencia. Sin cambios productivos en este cierre.
- Siguiente: continuar `MAN-UX-INTRO-IMG-001`, auditoría global de introducción, medios Parte I y correspondencia restante entre las siete fuentes y diez módulos; no volver a insertar recursos ya cubiertos.



## MAN-CP-MAN-UX-INTRO-IMG-001 — reauditoría M1 (2026-12-04)
- HEAD auditado: `18f09da543c6cb1b840c5ad25624bc57b88726b8`; M1 blob `c0ec5194ab0e29665bf486b0b08f08e5cee2def6`.
- Introducción de PDF p. 5: cuatro párrafos visibles antes del primer acordeón; sección semántica e ID/aria correctos.
- Presaberes 1.1.1–1.1.4 presentes en orden; contenido suplementario preservado.
- M1 solo contiene icono decorativo warning con alt vacío; sin imágenes informativas faltantes.
- QA run `47349228619` SUCCESS: M1 390/768/1366 HTTP 200, cero overflow, imágenes rotas, alt ausentes o errores JS. Pages `47349227199` SUCCESS. Suite global 84 ejecuciones PASS/0 incidencias; artifact `15849896060`.
- No se modifica HTML/CSS/assets. Continúa el cotejo global de las siete partes y diez módulos; Beta/lector de pantalla pendiente.



## MAN-CP-MAN-UX-GLOBAL-IMG-009 — inicio cotejo M9–M12 (2026-12-04)
- HEAD auditado: `24ea15524b947964b237d4c7e861b4cf2affce1a`; rama `redesign/manual-ux-2026-11-30`.
- Inventario estático: M9 una imagen decorativa; M10 ninguna; M11 dos referencias ST-907; M12 26 referencias JC371, con repetición de `dashcam_3e069ce2677dd5c8.webp`.
- Fuentes a recuperar: `GPS Tracker ST.docx/.pdf` y `Dashcam_JC371_Manual_v2.docx/.pdf`.
- Pendiente en ese punto: mapa DOCX, inspección visual individual, SHA/dimensiones, contexto, procedencia/derechos y revisión de alt.
- Sin cambios HTML/assets. Auditoría/plan: `Auditoria_MAN-UX-GLOBAL-IMG-009.md`, `Plan_MAN-UX-GLOBAL-IMG-009.md`.
- Se mantiene MAN-UX-INTRO-IMG-001 abierta; M1, Parte V y Parte VII ya revisadas en sus subfases documentadas.



## MAN-CP-MAN-UX-DASHCAM-AI-010 — hallazgos iniciales M12 (2026-12-04)
- HEAD auditado: `7b79e2d9a59c5a0d69bfe54191fcf80a312a691b`; M12 blob `ee311e8ac661061c3700653f7f47529b6123284d`.
- Se identificaron medios cuyo alt del DOCX advierte que el contenido generado por IA puede ser incorrecto: image9, image13, image14, image15, image23, image27/image29 e image30. En M12 aparecen en líneas 49, 55, 58, 59, 77, 88–89 y 90.
- Duplicados exactos: image26/image28 SHA `4833a141...`; image27/image29 SHA `3e069ce2...`.
- No se modifica M12 ni assets. Próximo: cotejar cada original con PDF Dashcam y manual oficial JC371, revisar fidelidad técnica/alt y decidir conservación o exclusión.
- Auditoría/plan: `Auditoria_MAN-UX-DASHCAM-AI-010.md`, `Plan_MAN-UX-DASHCAM-AI-010.md`.



## MAN-CP-MAN-UX-DASHCAM-ALT-011 — inicio corrección puntual M12 (2026-12-04)
- HEAD de inicio: `99707da43ae2cb2cffecc7de58da1be43e71fdc6`; rama `redesign/manual-ux-2026-11-30`.
- Archivo respaldado: `modulos/modulo12.html`, blob original `ee311e8ac661061c3700653f7f47529b6123284d`; respaldo exacto blob `ee311e8ac661061c3700653f7f47529b6123284d`.
- Se corregirá una duplicación exacta image27/image29, dos alt no descriptivos y una cadena OCR no presente en el párrafo DOCX. No se cambian imágenes ni pasos técnicos.
- Auditoría/plan: `Auditoria_MAN-UX-DASHCAM-ALT-011.md`, `Plan_MAN-UX-DASHCAM-ALT-011.md`.



## MAN-CP-MAN-UX-GLOBAL-IMG-009 — avance M11 ST-907 (2026-12-04)
- M11 publica dos figuras: unidad/arnés ST-907 y formulario de orden de trabajo.
- La figura de arnés acompaña tabla de pines/colores exclusiva ST-907; no generalizar a otros modelos.
- El formulario de orden de trabajo se conserva como figura ilustrativa dentro de la sección correspondiente.
- Sin cambios productivos. Auditoría ampliada en `Auditoria_MAN-UX-GLOBAL-IMG-009.md`.



## MAN-CP-MAN-UX-DASHCAM-ALT-011 — cierre QA M12 (2026-12-04)
- Commit funcional: `eaebd33fd8ab5a3049017f50def3c098062b867b`; blob final M12 `3b8b18632e4621cbaebe9a1a3ca3a4046a946c4e`.
- Respaldo exacto: `ee311e8ac661061c3700653f7f47529b6123284d`. Diff limitado a M12 (+4/-4): una figura duplicada retirada, alt de carretera/LED corregidos, cadena OCR fuera del párrafo DOCX eliminada.
- QA `47355223257` SUCCESS: responsive 84/84, 0 incidencias; M12 390/768/1366 HTTP 200, 28 imágenes, 0 rotas/alt ausentes, sin overflow ni errores JS. Navegación SUCCESS; axe 0 violaciones/0 críticos-serios. M12 móvil mantiene un incomplete no concluyente de contraste en celdas parcialmente cubiertas; desktop 0 incomplete.
- Pages `47355222269` SUCCESS.
- MAN-UX-DASHCAM-ALT-011 cerrada para este bloque. Próximo: completar cotejo visual individual de los demás medios M12 y validar procedencia/variante del arnés ST-907.




## MAN-CP-MAN-UX-DASHCAM-LOGO-ALT-013 — inicio de auditoría
- Fecha: 2026-12-04. Rama: `redesign/manual-ux-2026-11-30`.
- HEAD de inicio: `2c4fdf49472ec5b2e7234bfa8a872db09f19315e`.
- Se confirma que M12 línea 117 usa un logotipo Tracklink con alt copiado del texto «Consideraciones finales».
- Respaldo exacto de M12: blob `3b8b18632e4621cbaebe9a1a3ca3a4046a946c4e`.
- Fuente visual: `Dashcam_JC371_Manual_v2.docx_media/image32.png`, 270×35, SHA-256 `f13fc07518582860f2376508b5576db52c853e3b2ac109a9b2ba08082191249e`. La variante image33 no se selecciona sin confirmación oficial.
- Alcance previsto: corregir solo alt a «Logotipo Tracklink.»; conservar el formulario de orden de trabajo en su contexto ilustrativo.
- Auditoría `Auditoria_MAN-UX-DASHCAM-LOGO-ALT-013.md`; plan `Plan_MAN-UX-DASHCAM-LOGO-ALT-013.md`.
- Siguiente paso: implementar corrección mínima y ejecutar comparación, Code Review y QA.


## MAN-CP-MAN-UX-DASHCAM-LOGO-ALT-013 — implementación (QA pendiente)
- Commit de auditoría/plan: `f04af6f4bf53ab89bbc8a32ded8455fce2c665f5`.
- M12 modificado desde blob de respaldo `3b8b18632e4621cbaebe9a1a3ca3a4046a946c4e`; se cambia exclusivamente el alt del logotipo en línea 117 a `Logotipo Tracklink.`. Ruta e imagen conservadas.
- Comprobaciones estáticas: coincidencia única, alt nuevo, ruta preservada, `<main>` balanceado; diff limitado a un atributo pendiente de confirmación por comparación remota.
- Commit funcional pendiente de QA automatizado, comparación contra respaldo y Code Review final.


## MAN-CP-MAN-UX-DASHCAM-LOGO-ALT-013 — cierre de QA (2026-12-04)
- HEAD funcional probado: `43c806bf43d6afc613acce30a753679831f988e6`; rama `redesign/manual-ux-2026-11-30`.
- Commits: auditoría/plan `f04af6f4bf53ab89bbc8a32ded8455fce2c665f5`; implementación `43c806bf43d6afc613acce30a753679831f988e6`.
- M12 línea 117: alt del logotipo corregido a `Logotipo Tracklink.`. Diff M12: +1/-1; solo cambia el atributo, imagen/ruta preservadas. Respaldo exacto `3b8b18632e4621cbaebe9a1a3ca3a4046a946c4e`.
- Verificación estática: 28 imágenes, 28 rutas válidas, 0 alt ausentes.
- QA run `47360317030` SUCCESS: responsive 84 ejecuciones/0 incidencias; navegación/teclado 156/156; axe 26 escaneos, 0 violaciones, 0 críticos/serios.
- Axe global conserva REVIEW por incomplete en M2/M7/M8/M10/M12. M12: 1 incomplete `color-contrast` a 390 px por fondo parcialmente oculto de celdas; 0 incomplete a 1366 px. No se atribuye al cambio del logotipo.
- Code Review estático favorable. Pages no se ejecutó/no se confirmó en este workflow; lector de pantalla manual pendiente de Beta.
- MAN-UX-DASHCAM-LOGO-ALT-013 cerrada para implementación y QA automatizado.
- Siguiente: continuar cotejo de medios JC371 con validación técnica/procedencia; no usar figuras no verificadas como autoridad técnica.


## MAN-CP-MAN-UX-DASHCAM-AI-010 — inicio de cotejo visual ampliado (2026-12-04)
- HEAD de inicio: `a2cb9bbfdcca9dd9fcdfa5bad10f341ea7965558`; rama `redesign/manual-ux-2026-11-30`.
- Artefactos recuperados: medios 15802034200 y trazabilidad 15801679217. Se revisaron 33 raster en hoja de contacto e inspeccionaron individualmente los recursos de mayor riesgo.
- Se confirma que image27/image29 es una ilustración pixelada de carretera y duplicado exacto; M12 conserva una sola referencia, pero el alt la describe como imagen de video.
- Respaldo exacto M12: blob `0bc2931355a29cf754bd3b92e165fa17cc261a54`.
- Plan: corregir solo el alt de la ilustración. Las figuras técnicas con advertencia IA permanecen sin validación OEM independiente y no se usan como autoridad.
- Auditoría/plan actualizados: `Auditoria_MAN-UX-DASHCAM-AI-010.md`, `Plan_MAN-UX-DASHCAM-AI-010.md`.


## MAN-CP-MAN-UX-DASHCAM-AI-010 — corrección alt de ilustración (QA pendiente)
- Commit de auditoría ampliada: `307119a266bfcd47d81eb18c00246f36af4ad792`.
- M12 modificado desde respaldo blob `0bc2931355a29cf754bd3b92e165fa17cc261a54`; se cambia exclusivamente el alt de la única referencia `dashcam_3e069ce2677dd5c8.webp` a «Ilustración de una carretera sinuosa entre árboles y montañas.».
- La referencia sigue siendo única; no se cambian bytes, ruta, posición ni contenido técnico. Comprobaciones estáticas: {"oldGone":true,"newAlt":true,"refCount":true,"mainBalanced":true}.
- QA responsive/navegación/axe y Code Review final pendientes.


## MAN-CP-MAN-UX-DASHCAM-AI-010 — cierre de corrección editorial y QA (2026-12-04)
- HEAD de cierre: pendiente de commit; rama `redesign/manual-ux-2026-11-30`.
- M12: alt de ilustración de carretera corregido; comparación inversa y Code Review favorables. El diff productivo contiene exclusivamente el cambio de atributo `alt`.
- QA run `47361529170`: responsive 84/84 PASS; navegación 156/156 PASS; axe 26 escaneos, 0 violaciones y 0 hallazgos fatales. Estado axe REVIEW por 7 escaneos incomplete que requieren revisión manual (M2, M7, M8, M10 y M12).
- No hubo job Pages asociado a este workflow. Lector de pantalla manual pendiente en Beta.
- Siguiente: continuar validación de procedencia OEM de image9, image13, image14, image15, image23 e image30; no convertir diagramas no validados en autoridad técnica.


## MAN-CP-MAN-UX-GLOBAL-IMG-009 — actualización de formularios ilustrativos (2026-12-04)
- Se revisaron visualmente los formularios de ejemplo de M11 y M12; se mantienen como material ilustrativo dentro del manual.
- La revisión global continúa centrada en correspondencia DOCX/PDF↔assets, descripción alternativa, procedencia de figuras y exactitud de diagramas técnicos.
- M11: arnés ST-907 identificado como específico del modelo; formulario de orden correctamente contextualizado.
- M12: formulario de orden conservado en su sección; corrección de alt de ilustración de carretera y QA de MAN-UX-DASHCAM-AI-010 completados.
- Siguiente: cerrar cotejo de los medios únicos restantes y validar procedencia/variante del arnés ST-907 y figuras técnicas JC371.


## MAN-CP-MAN-UX-ST907-IMG-014 — auditoría y plan (2026-12-04)
- Rama `redesign/manual-ux-2026-11-30`; M11 respaldo blob `582d4efd6328fbd3798a626bc1bced54266d6ec9`.
- DOCX `GPS Tracker ST.docx`, image2.jpeg, 500×500, SHA-256 `a90f2e57436920630ca3b0ddd428b21c1d7c8cd6ebc11bc5428485c14a2f7934`, representa unidad ST-907 y arnés.
- La figura M11 actual no coincide con su alt/pie; planificado sustituir solo el src por una copia íntegra del medio DOCX.
- Implementación y QA pendientes.


## MAN-CP-MAN-UX-ST907-IMG-014 — implementación (QA pendiente)
- M11 modificado desde respaldo blob `582d4efd6328fbd3798a626bc1bced54266d6ec9`.
- Se reemplaza la referencia de la fotografía de unidad por el diagrama existente `assets/images/imagen st907_referencia_arnes2.png` (blob `e8e377577aaefe415655c080b823f43d1dadead9`, 2155×1450); alt y pie describen ahora el diagrama del arnés.
- No se cambian tabla de pines, texto técnico, posición ni archivos de imagen.
- Comparación/Code Review/QA pendientes.


## MAN-CP-MAN-UX-DASHCAM-ALT-015 — auditoría (2026-12-04)
- Se inspeccionaron individualmente image9, image13, image14, image15 e image23; image30 ya tiene alt descriptivo.
- Se planifica actualizar exclusivamente cinco atributos alt en M12, conservando assets, rutas, textos y estructura.
- Implementación y QA pendientes.


## MAN-CP-MAN-UX-DASHCAM-ALT-015 — implementación (QA pendiente, 2026-12-04)
- M12: se actualizaron exclusivamente los alt de image9, image13, image14, image15 e image23 con descripciones visuales específicas.
- image30 no se modificó; se conservaron src, bytes de assets, texto técnico, orden, posición, estilos y estructura.
- Comparación inversa, Code Review y QA responsive/navegación/axe pendientes.


## MAN-CP-MAN-UX-ST907-IMG-014 — ajuste de presentación tras QA (2026-12-04)
- El QA responsive inicial mostró el diagrama a 86 px de ancho en móvil porque era hijo flex del cuadro de advertencia.
- Se movió la figura fuera de `.warning-box`, inmediatamente después del cuadro, para permitir el ancho disponible.
- Se conservan src, alt, pie, bytes del asset, texto y tabla. Nuevo QA pendiente.


## MAN-CP-MAN-UX-DASHCAM-ALT-015 — cierre QA (2026-12-04)
- Commit funcional probado: `393cb63abb7764c46e5a189eb15d975487581986`.
- M12: cinco atributos alt corregidos; rutas y bytes de los assets conservados; image30 sin cambios.
- QA run `47365406208`: responsive 84/84 PASS; navegación/teclado 156/156 PASS; axe 26 escaneos, 0 violaciones y 0 hallazgos fatales; estado REVIEW por 7 incomplete (M2, M7, M8, M10 y M12).
- Pages build/deploy SUCCESS. Code Review favorable.
- MAN-UX-DASHCAM-ALT-015 cerrada para implementación/QA automatizado; lector de pantalla manual pendiente en Beta.


## MAN-CP-MAN-UX-ST907-IMG-014 — cierre de QA (2026-12-04)
- Commit funcional probado: `f30b51ba5508ce687b2e5bd03f61b50bac106932`.
- M11 §11.2 utiliza el diagrama existente del arnés ST-907; figura separada del cuadro flex, con ancho responsive 308 px (390), 670 px (768) y 914 px (1366).
- QA run `47365727349`: responsive 84/84 PASS; navegación/teclado 156/156 PASS; axe 26 escaneos, 0 violaciones y 0 hallazgos fatales; M11 sin incomplete.
- Pages build/deploy SUCCESS. Code Review favorable.
- MAN-UX-ST907-IMG-014 cerrada para implementación y QA automatizado.


## MAN-CP-MANUAL-FORM-EXAMPLES — estado de formularios ilustrativos (2026-12-04)
- Formularios de ejemplo de M3, M11 y M12 se mantienen en sus contextos documentales.
- La revisión pendiente de la matriz Parte II se limita a derechos/pertinencia del recurso hdphoto1 y cotejo visual de los demás medios; los formularios de ejemplo se conservan en su contexto documental.


## MAN-CP-MAN-UX-GLOBAL-IMG-009 — cierre de inventario editorial M9–M12 (2026-12-04)
- M9: icono decorativo únicamente; M10: sin imágenes en HTML; no se detectan figuras informativas faltantes.
- M11: diagrama del arnés y formulario ilustrativo cotejados; corrección cerrada en MAN-UX-ST907-IMG-014.
- M12: inventario de 28 referencias/28 assets únicos; correcciones de alt, duplicado y figura de carretera registradas en tareas específicas.
- QA de correcciones: responsive 84/84 PASS; navegación 156/156 PASS; axe 26 escaneos/0 violaciones/0 fatales, REVIEW por 7 incomplete en otros módulos; Pages PASS.
- MAN-UX-GLOBAL-IMG-009 cerrada como auditoría de inventario/cotejo editorial. Validación OEM de diagramas JC371 y derechos/pertinencia de medios no utilizados continúan en tareas específicas.


## MAN-CP-MANUAL-ACTIVE-TASKS — sincronización de estados (2026-12-04)
- Se actualiza el registro consolidado de Parte II: formularios de ejemplo mantenidos en contexto; único pendiente de la matriz es pertinencia/derechos de hdphoto1.
- Siguiente frente de continuidad: MAN-UX-INTRO-IMG-001 y subtareas visuales/editoriales restantes, siguiendo el orden del registro activo.


## MAN-CP-MAN-UX-IMG-LOCK-001 — cierre (2026-12-04)
- M7 tiene los dos PNG originales en `assets/images/`; lock junto a la instrucción de cierre y unlock junto a la de apertura. No queda referencia al WebP combinado.
- QA run `47365727349`: responsive 84/84 PASS; M7 390/768/1366 sin imágenes rotas, alt ausentes ni errores; navegación 156/156 PASS; axe 0 violaciones/0 fatales, M7 `frame-tested` incomplete por embeds externos; Pages build/deploy SUCCESS.
- MAN-UX-IMG-LOCK-001 COMPLETADA.


## MAN-CP-MAN-UX-DOC-CONTROL-001 — cierre (2026-12-04)
- M1 conserva `intro_manual_borrador_i` y el acordeón de presaberes; el control documental se encuentra en M10 §10.5.
- Tabla con exactamente cuatro registros (1.0, 1.5, 1.6, 1.7) y dos columnas, sin fechas ni autores; 10.5 queda después de 10.4.
- QA run `47365727349`: M10 390/768/1366 HTTP 200, sin overflow, imágenes rotas, alt ausentes ni errores; navegación 156/156 PASS; responsive 84/84 PASS; Pages build/deploy SUCCESS.
- MAN-UX-DOC-CONTROL-001 COMPLETADA.


## MAN-CP-MAN-UX-WARN-CLASS-002 — auditoría ampliada (2026-12-04)
- Inventario M1–M10: 21 cuadros `.warning-box`, 17 advertencias y 4 notas importantes.
- Dos cuadros de M4 sin icono (batería/sistemas de seguridad y advertencia técnica de CDI/ECU/bobina); añadir `warning_icon1.png` en ambos.
- Respaldo M4 blob `51a23c246381778f6809b887f563bc4ca528f403`; implementación pendiente.


## MAN-CP-MAN-UX-WARN-CLASS-002 — implementación (QA pendiente)
- M4: dos cuadros de riesgo ahora incluyen `warning_icon1.png` (batería/sistemas de seguridad y advertencia técnica de CDI/ECU/bobina).
- Sin cambios de texto, procedimientos, CSS ni otros módulos. M4 respaldado en `documentos/gestion/respaldo/2026-12-04_MAN-UX-WARN-CLASS-002/modulos__modulo4.html`.
- Conteo esperado M1–M10: 21 cuadros, 17 advertencias y 4 notas. Comparación/Code Review/QA pendientes.


## MAN-CP-MAN-UX-NAV-INDEX-001 — cierre (2026-12-04)
- Run `47365727349`: navegación/teclado 156/156 PASS, 0 fallos.
- Retorno desktop desde M1 mantiene sidebar y TOC visibles: 280 px, 12 grupos, 88 enlaces; screenshot revisado. Drawer móvil sigue funcionando a 360 px.
- Deep links M1–M12, búsqueda, foco/teclado y anterior/siguiente PASS. MAN-UX-NAV-INDEX-001 COMPLETADA.


## MAN-CP-MAN-UX-WARN-CLASS-002 — cierre (2026-12-04)
- M1–M10: 21 cuadros `.warning-box`, 17 advertencias y 4 notas importantes; 21/21 con el icono correcto.
- M4: dos iconos faltantes incorporados. Code Review confirma solo dos inserciones HTML; no cambian textos, procedimientos, CSS, JS ni assets.
- QA run `47368371395`: responsive 84/84 PASS; M4 390/768/1366 sin overflow, imágenes rotas, alt ausentes o errores; iconos 34×34 px. Navegación/teclado 156/156 PASS.
- Axe 26 escaneos/13 páginas: 0 violaciones/0 fatales; REVIEW por incompletos en M2/M7/M8/M10/M12; M4 sin incompletos.
- Pages build/deploy del HEAD `9222beb` SUCCESS. MAN-UX-WARN-CLASS-002 COMPLETADA.


## MAN-CP-MAN-SRC-CONTENT-008 — cierre QA de M6/M8 (2026-12-04)
- M6 §§6.6–6.7 y M8 con contenido seguro de Parte VII verificados en Chromium a 390/768/1366: HTTP 200, sin overflow, imágenes rotas, alt ausentes ni errores.
- Responsive global 84/84 PASS; navegación/teclado 156/156 PASS; axe 26 escaneos/13 páginas, 0 violaciones/0 fatales (REVIEW por incomplete en M2/M7/M8/M10/M12); Pages `47373390626` SUCCESS.
- MAN-SRC-CONTENT-008 COMPLETADA para su alcance editorial seguro. Continuar MAN-SRC-CONTENT-009 y cotejo global DOCX/PDF→M1–M12.


## MAN-CP-MAN-SRC-011-G-TOOLS — implementación (QA pendiente)
- M5 «Otras herramientas» enumera ratchet, llaves fijas milimétricas y palanca saca seguros, conforme a los nombres identificados en la imagen fuente. La pinza de corte diagonal mantiene su descripción en el alt de la imagen independiente.
- Sin instrucciones de uso añadidas ni especificaciones técnicas inferidas. Respaldo exacto M5: `documentos/gestion/respaldo/2026-12-04_MAN-SRC-011-G-TOOLS/modulo5.html` (blob previo `ce145f669110919eae118ca5655dc0061e220339`).
- Comparación inversa, Code Review y QA pendientes.


## MAN-CP-MAN-SRC-011-G-TOOLS — cierre (2026-12-04)
- M5 incorpora como texto los tres nombres visibles en la fuente Parte II: llave de ratchet, llaves fijas milimétricas y palanca saca seguros. No se infieren funciones ni especificaciones.
- Code Review: cambio de producción limitado a un párrafo y lista; respaldo M5 disponible. QA run `47374643241`: responsive 84/84 PASS; M5 390/768/1366 sin overflow, imágenes rotas, alt ausentes ni errores; axe M5 0 violaciones/0 incomplete; navegación 156/156 PASS; Pages `47374639636` SUCCESS.
- MAN-SRC-011-G-TOOLS COMPLETADA.

## MAN-CP-MAN-UX-IMG-GAPS-001 — QA subfases M8/M9 (2026-12-04)
- M8 `.diagnostic-flow`: seis pasos; M9 `.feasibility-flow`: cinco pasos. Semántica `ol/li` y contenido preservados.
- QA mockups M8/M9 360/390/768/1366 y producción 390/768/1366 PASS; responsive 84/84, navegación 156/156; axe 0 violaciones/0 fatales. M8 tiene incomplete de contraste en tabla móvil; los flujos no presentan hallazgos. Pages SUCCESS.
- Subfases M8/M9 cerradas; MAN-UX-IMG-GAPS-001 sigue parcial por otros recursos pendientes.


## MAN-CP-MAN-SRC-CONTENT-009 — cierre de cotejo II–VI (2026-12-04)
- Matriz de 202 referencias visuales II–VI revisada: 179 medios por nombre, 159 huellas SHA, cuatro grupos de duplicados exactos entre partes.
- Parte II/M5: lista textual de tres herramientas etiquetadas en fuente; materiales ya cubiertos; no se añade adhesivo ni se generaliza modelo/voltaje de relé.
- Decisiones de reutilización/exclusión por parte documentadas. El cotejo editorial II–VI se cierra; OEM/derechos de medios específicos siguen en tareas independientes.

## MAN-CP-MAN-UX-IMG-FLOW-003 — cierre (2026-12-04)
- 120 contextos de imagen productivos M1–M10 revisados con capturas 390/1366; no se detectaron gaps negativos ni solapamientos generales.
- Relación semántica imagen→contenido, secuencias, captions y orden de lectura conservados. Sin cambios JS/CSS al no confirmarse defecto. Tarea COMPLETADA.


## MAN-CP-MAN-UX-IMG-GAPS-001 — cierre (2026-12-04)
- M1 no requiere imágenes informativas adicionales; M6 reutiliza herramienta plástica existente; M8/M9 flujos visuales implementados y verificados; M10 no requiere figuras.
- QA `47374643241`: responsive 84/84, navegación 156/156, axe 0 violaciones/0 fatales; M8 incomplete de contraste en tabla móvil, M9 sin incomplete; Pages `47374639636` SUCCESS.
- MAN-UX-IMG-GAPS-001 COMPLETADA para alcance visual aprobado. Candidatos sin procedencia/licencia o dependencia OEM siguen documentados en matrices específicas.


## MAN-CP-MAN-UX-DASHCAM-ALT-011 — cierre (2026-12-04)
- M12 mantiene una sola referencia de carretera; alt contextual de carretera y diagrama LED; cadena OCR ajena retirada.
- QA `47374643241`: M12 390/768/1366 sin overflow, imágenes rotas, alt ausentes ni errores; responsive 84/84, navegación 156/156; axe 0 violaciones/0 fatales, una comprobación incomplete de contraste de tabla móvil; Pages `47374639636` SUCCESS.
- MAN-UX-DASHCAM-ALT-011 COMPLETADA.


## MAN-CP-MAN-UX-DASHCAM-AI-010 — cierre de auditoría interna (2026-12-04)
- DOCX/PDF y 33 medios raster cotejados; duplicados, advertencias de generación automática y variantes de logotipo registrados.
- Duplicado web image27/image29 resuelto en MAN-UX-DASHCAM-ALT-011; carretera/LED con alt corregido. Figuras técnicas de OBD2, masa, fusibles y cableado permanecen sin cambios.
- La fuente disponible no contiene validación OEM independiente. Auditoría interna completada; la verificación técnica externa continúa por separado.


## MAN-CP-MAN-UX-PARTV-IMG-006C — cierre (2026-12-04)
- Workflow `47132382449` SUCCESS. `py_compile` del auditor M7 y ejecución real después de extraer medios de fuente.
- Salida: lock/unlock PNG y testigo WebP validados; imagen compuesta excluida; sin escritura. Integradores M3/M5/M7 y paridad también SUCCESS.
- Artefactos `fuentes-extraidas` 15738195784 y `fuentes-texto-trazabilidad` 15737831206.
- MAN-UX-PARTV-IMG-006C COMPLETADA.


## MAN-CP-MAN-UX-CUT-METHODS-005 — cierre (2026-12-04)
- M7 §7.5 cubre las cinco familias de Parte V con criterios seguros; se eliminó la recomendación genérica de corte de bomba/Main Relay y se añadieron condiciones de detención/escalamiento.
- No se publican pines, colores, ubicaciones ni pasos de corte. M7 §11 aclara que el esquema de relé es ilustrativo y requiere validación específica; M9 mantiene la evaluación de factibilidad.
- QA `47349228619`: responsive 84/84, navegación SUCCESS, axe 0 violaciones/0 críticos/serios, un incomplete por iframe externo; Pages `47349227199` SUCCESS. Runtime embeds `47347303505`: cuatro embeds HTTP 200, frame cargado/player listo, reproducción manual no certificada.
- MAN-UX-CUT-METHODS-005 COMPLETADA para el resumen editorial seguro; procedimientos específicos requieren fuente OEM y aprobación técnica.


## MAN-CP-MAN-UX-TOOLS-DETAIL-007 / MAN-UX-RECEPTION-008 — revalidación y cierre (2026-12-04)
- M5 y M3 verificados en QA `47374643241`: 390/768/1366 sin overflow, imágenes rotas, alt ausentes o errores; responsive global 84/84 PASS; navegación 156/156 PASS.
- Axe M3/M5: 0 violaciones y 0 incomplete en 390/1366. Pages `47374639636` SUCCESS.
- MAN-UX-TOOLS-DETAIL-007 y MAN-UX-RECEPTION-008 COMPLETADAS para su alcance editorial/automatizado; Beta manual sigue separada.


## MAN-CP-MAN-UX-INTRO-IMG-001 / MAN-UX-PRESABERES-002 — cierre (2026-12-04)
- M1: introducción PDF p.5 visible; presaberes I.1.1–I.1.4 completos; 14 medios Parte I cotejados; no se requieren imágenes informativas adicionales.
- QA `47374643241`: M1 390/768/1366 sin overflow, imágenes rotas, alt ausentes ni errores; axe 390/1366 0 violaciones/0 incomplete; responsive 84/84, navegación 156/156; Pages `47374639636` SUCCESS.
- MAN-UX-INTRO-IMG-001 y MAN-UX-PRESABERES-002 COMPLETADAS para alcance editorial y QA automatizado. Beta/lector de pantalla manual sigue como fase global.


## MAN-CP-MAN-UX-IGN-SAFE-012 — cierre (2026-12-04)
- M7 §7.2.3 ya no recomienda cortar un conductor para identificar ignición; exige documentación OEM de modelo/configuración exactos, medición no invasiva autorizada y detención/escalamiento.
- Diff limitado al párrafo; 9 IDs únicos y HTML balanceado. QA `47349228619`: responsive 84/84, navegación SUCCESS, axe 0 violaciones/0 críticos/serios, un incomplete por iframe externo; Pages `47349227199` SUCCESS.
- MAN-UX-IGN-SAFE-012 COMPLETADA.


## MAN-CP-MAN-UX-EDT-137 / MAN-142 — cierre de glosario M1 (2026-12-04)
- Se cotejó el glosario HTML vigente de M1 con PDF p.8 y DOCX Parte I: 14 términos fuente y 14 filas HTML; correspondencia conceptual 14/14 en el mismo orden.
- El registro previo de 18 entradas/cuatro términos suplementarios quedó obsoleto tras el commit `523b842aaa694d8326fbda8e929f51ec0c6c4549`; no se requieren eliminaciones ni reescrituras.
- «Bloqueo de motor» conserva definición condicionada a autorización/compatibilidad; «Consulta de ubicación» normaliza «Ubicación (Pooling)» sin promesa de tiempo real.
- QA run `47374643241`: M1 390/768/1366 sin overflow/errores/recursos rotos/alt ausentes; axe M1 0 violaciones y 0 incomplete en 390/1366; responsive 84/84, navegación 156/156 PASS. Pages `47374639636` SUCCESS.
- MAN-UX-EDT-137 / MAN-142 COMPLETADAS.


## MAN-CP-MAN-SRC-074 — actualización editorial Smart Key (QA pendiente)
- M3 se mantiene como destino correcto para diapositivas 5–13; M2 no recibe contenido duplicado.
- La lista de recepción ya contiene los cinco criterios de área, ocho componentes interiores, pertenencias visibles, daños/faltantes, evidencia fotográfica, P/neutral y comunicación/firma.
- Se sustituyeron las dos secuencias Smart Key con número fijo de pulsaciones por instrucciones que remiten al procedimiento del fabricante y reconocen variación por modelo.
- M3 previo respaldado en `documentos/gestion/respaldo/2026-12-04_MAN-SRC-074/modulos__modulo3.html`, blob `7604d76307f9be1e535455397e0528713b431339`.
- Sin cambios CSS/JS/medios. QA responsive/navegación/axe/Pages pendiente.


## MAN-CP-MAN-UX-IMG-072 / MAN-SRC-074 — cierre (2026-12-04)
- MAN-UX-IMG-072: diagrama coaxial/fibra PDF p.35 integrado en M5; imagen DOCX con marca de agua excluida; M3 mantiene explicación textual de tablero/toma sin imágenes universales ni método de brillo; higiene/limpieza ya está en M6 §6.4.5.
- MAN-SRC-074: M3 remite Smart Key al procedimiento del fabricante sin pulsaciones fijas; cobertura de recepción 5 criterios de área, 8 componentes interiores, pertenencias, daños/faltantes, evidencia, P/neutral y comunicación.
- QA run `47391789303`: responsive 84/84 PASS, 0 incidencias; M3/M5/M6 390/768/1366 sin overflow, imágenes rotas, alt ausentes o errores; navegación 156/156 PASS; axe 0 violaciones/0 críticos/serios, M3/M5/M6 0 incomplete. Pages run `47391786791` SUCCESS.
- Ambas tareas COMPLETADAS para su alcance editorial y QA automatizado. Validación OEM Smart Key específica permanece en MAN-SRC-079.


## MAN-CP-MAN-UX-IMG-073 — avance QA automatizado (2026-12-04)
- Ocho alt aplicados previamente; QA Chromium `47391789303`: responsive 84/84 PASS, 0 incidencias, páginas productivas M1–M12 390/768/1366 sin overflow, imágenes rotas, alt ausentes ni errores JS.
- Navegación/teclado 156/156 PASS; axe 0 violaciones y 0 críticos/serios; Pages `47391786791` SUCCESS.
- Los activos `intro_manual_borrador_i_1.png` y `tracklink_logo.png` no están referenciados en index, módulos, CSS o JS; se conservan hasta revisar documentación/material de marca.
- Pendiente únicamente lector de pantalla manual y decisión de destino de activos huérfanos.


## MAN-CP-MAN-SRC-009 — cotejo documental (2026-12-04)
- `Texto pegado.txt` localizado en Biblioteca, 28.244 bytes, SHA-256 `f96628a786c73a87978442685c399811e95d9a10d38ef71551a3719430a19754`.
- Parte VII DOCX blob `a1804cb21d53d25f32bb5affb9dc0c79935a5c12` extraído por run `46878861942`, artifact `15602995648`; contiene secciones 2.5.6–2.5.8 y tablas de batería/consumo. El PDF compilado no contiene ese bloque equivalente.
- `Texto pegado.txt` es similar pero no exacto: añade umbral 20 % ausente en DOCX y convierte ±0,60 mA en regla de descarte; el DOCX advierte que ±0,60 mA no es criterio universal, aunque contiene una frase ambigua posterior. M8 omite ambos criterios y conserva el ejemplo 0,58 mA como lectura puntual no garantizada.
- M8 ya tiene 8.4.1–8.4.6 con advertencias y límites; la auditoría antigua que reportaba solo dos filas quedó desactualizada.
- 23 medios Parte VII revisados en hoja de contacto; no hay figura específica de diagnóstico de batería/consumo.
- Validación técnica OEM/modelo pendiente; no añadir procedimientos, umbrales ni cambios de contenido hasta disponer de aprobación documentada.


## MAN-CP-MAN-SRC-010 — cierre de acceso a fuentes (2026-12-04)
- Fuentes PDF y DOCX Parte I–VII confirmadas en la rama.
- Workflow de extracción `46878861942` SUCCESS; artifact `15602995648` contiene texto extraído, páginas PDF renderizadas y medios DOCX/PDF inspeccionables.
- La lectura binaria directa de GitHub ya no bloquea el cotejo; el artifact de extracción proporciona contenido legible y recursos visuales.
- MAN-SRC-010 COMPLETADA. MAN-SRC-009 mantiene pendiente solo la validación técnica OEM/modelo.


## MAN-CP-MAN-SRC-011 — avance de armonización (2026-12-04)
- M3 prohíbe determinar voltaje por brillo de probador; requiere multímetro y documentación del vehículo.
- M5 conserva la prevención visual coaxial/fibra/CAN; M7 lista coaxial, par trenzado, fibra y CAN como líneas que no deben intervenirse.
- M6 §6.4.5 contiene higiene/limpieza final y §6.5 almacenamiento temporal separado; no dejar herramientas, tornillos, clips, cables o residuos en el vehículo.
- M7 §7.3 conserva una prueba genérica de punteo y ON/START; falta validación OEM/modelo. No se modifica hasta obtener revisión técnica.
- No se localizó instrucción de desconexión de batería en M1; mantener primacía OEM para cualquier aislamiento.
- MAN-SRC-011 continúa abierta solo por validación técnica de M7/aislamiento y cierre de trazabilidad visual restante.


## MAN-CP-MAN-UX-NAV-075 — pruebas de foco ampliadas (QA pendiente)
- `navigation.js` ya incluye cierre del drawer, enfoque de destino, preservación de foco al hacer clic fuera y listeners `hashchange`/`popstate`.
- La prueba previa no verificaba el foco real tras navegar desde TOC. Se amplió `scripts/qa/navigation-manual.cjs` para comprobar foco, drawer oculto, hash directo, recarga, atrás/adelante, clic fuera y fetch fallido con `role=status`.
- Respaldo previo: `documentos/gestion/respaldo/2026-12-04_MAN-UX-NAV-075/navigation-manual.cjs`.
- Sin cambios en `navigation.js`; QA del harness ampliado pendiente.


## MAN-CP-MAN-UX-NAV-075 — corrección del test de backdrop (QA pendiente)
- La ejecución inicial falló porque el test intentó pulsar un acordeón detrás del overlay modal; el overlay/sidebar interceptaron correctamente el puntero.
- Se cambió la prueba a un clic en el área libre del backdrop (drawer móvil de hasta 340 px) y se comprobará cierre, `aria-hidden=true`, `aria-expanded=false` y foco restaurado al toggle.
- No se cambió `navigation.js`; solo el test Playwright.


## MAN-CP-MAN-UX-NAV-075 — aserción de foco exterior (QA pendiente)
- QA anterior: 160/161; el drawer cerró correctamente y el foco quedó fuera, pero la aserción exigía volver siempre al toggle.
- Ajustada la aserción: aceptar foco en toggle o control externo que recibió el clic, siempre que el sidebar quede oculto y el foco no permanezca dentro del panel oculto ni en `body`.
- Sin cambios en `navigation.js`.


## MAN-CP-MAN-UX-NAV-075 — fix de foco en backdrop (QA pendiente)
- Reproducción real: 160/161; el drawer cerraba pero el foco terminaba en `body` al pulsar el backdrop.
- Causa: el navegador desenfocaba el control del sidebar antes del evento `click`; la detección de foco era tardía.
- Fix: capturar `sidebar.contains(document.activeElement)` en `pointerdown` antes del clic exterior; al cerrar, enfocar el toggle solo cuando el clic no selecciona otro control. Se conserva la prioridad de foco para controles externos seleccionados.
- Harness actualizado para exigir el retorno al toggle en el backdrop no enfocable. QA Chromium pendiente.


## MAN-CP-MAN-SRC-079 — implementación editorial (QA pendiente)
- M3 renombra el flujo de seis pasos como «Resumen general del proceso de instalación» y aclara que no sustituye la recepción detallada; acordeón renombrado «3.1. Recepción y preparación para la instalación».
- PDF fuente pp. 23–32: pasos 1–6 y 8–11; el paso 7 no aparece en índice ni páginas revisadas. No se inventa paso ni se altera la numeración propia continua 3.1.1–3.1.10.
- Identificación: marca, modelo, color, año, placa y VIN; discrepancia obliga a detener, registrar en OT, reportar al supervisor y no iniciar hasta confirmar.
- M3 anterior respaldado en `documentos/gestion/respaldo/2026-12-04_MAN-SRC-079/modulos__modulo3.html`, blob `e568325e00eb16035003b532f7911a9bc81f8d2b`.
- QA responsive/navegación/axe pendiente.


## MAN-CP-MAN-UX-NAV-075 — cierre (2026-12-04)
- Fix en `navigation.js`: captura del foco en `pointerdown` antes del clic exterior; cierra drawer y restaura foco al toggle si el backdrop no selecciona otro control, o conserva foco en el control elegido.
- QA run `47396555872`: navegación/teclado 161/161 PASS, incluyendo subenlaces M3, drawer oculto, foco, hash directo, recarga, atrás/adelante, backdrop y fetch fallido `role=status`.
- Responsive 84/84 PASS, 0 incidencias. Axe 0 violaciones/0 críticos/serios; incomplete en M2/M7/M8/M10/M12, M3 sin incomplete. Pages `47396552532` SUCCESS.
- MAN-UX-NAV-075 COMPLETADA.


## MAN-CP-MAN-SRC-079 — cierre (2026-12-04)
- M3 renombra el resumen general de instalación y aclara que no sustituye la recepción detallada; acordeón «3.1. Recepción y preparación para la instalación».
- PDF fuente pp. 23–32: secuencia 1–6 y 8–11; paso 7 no aparece. M3 mantiene numeración propia 3.1.1–3.1.10 continua.
- Identidad incluye año y VIN; discrepancia exige detener, registrar en OT, reportar al supervisor y no iniciar hasta confirmar.
- QA run `47397117165`: responsive 84/84 PASS, 0 incidencias; navegación 161/161 PASS; axe 0 violaciones/0 críticos/serios, M3 0 incomplete. Pages `47397382305` SUCCESS.
- MAN-SRC-079 COMPLETADA.


## MAN-CP-MAN-UX-NAV-078 — prueba de retorno por módulo (QA pendiente)
- HEAD M1–M12: 12 enlaces «Volver al Índice Principal» con `../index.html` sin fragmento; M1 conserva tres anclas `#inicio-modulo`.
- El conteo de 16 enlaces registrado anteriormente quedó obsoleto frente al HTML actual.
- Harness ampliado para probar los 12 retornos reales en Chromium; CSS sin cambios y no se crea selector/ID ficticio.


## MAN-CP-MAN-UX-SEM-077 — verificación de headings (2026-12-04)
- M2/M3/M4/M5/M7/M8: un h1 por módulo, headings no vacíos, IDs únicos y ninguna omisión de nivel en la secuencia.
- M3 mantiene «Formulario de Tracklink» como h3; sub-TOC M3 12 enlaces con IDs/orden/etiquetas conservados.
- M5 sin h4; M7 sin h5; M8 no contiene el heading «Tabla de Fallas Comunes» ni h4 pendiente.
- QA `47397117165`: navegación 161/161 PASS; responsive 84/84 PASS; axe 0 violaciones y 0 críticos/serios; incomplete en M2/M7/M8/M10/M12; M3/M4/M5/M6 sin incomplete.
- Pendiente solo lector de pantalla manual en Beta.


## MAN-CP-MAN-WORD-MIGRATION-002 — cierre de corrección de batería M4 (2026-12-04)
- Estado: COMPLETADA para implementación, Code Review y QA automatizado.
- Advertencia M4 corregida en commit `9c374db1742e09a9b8fa2dcd8e485c520cf1e4c6`; restaurada/preservada en `8fa9d91a6a030538d61a99b4e851c278c2f834e1`. Se mantiene la recomendación expresa de no desconectar la batería durante la instalación.
- Code Review estático favorable: un párrafo, sin cambios estructurales ni de pinouts, relés, diagramas o compatibilidad.
- QA run `47397117165`: responsive, navegación/teclado y axe-core M1–M12, tres jobs SUCCESS; axe 0 violaciones/0 críticos/serios. Incomplete en M2/M7/M8/M10/M12; M4 sin incomplete.
- Pages run `47397382305` SUCCESS. HEAD probado `bee44bcb21562b2a1e72e51db768c3f7d639a8db`; HEAD actual `8682c15a722fc0258d167c7bb16a24e9e11c949c` agrega cuatro commits documentales únicamente, sin cambios de producción.
- Pendiente global no bloqueante: Beta física y lector de pantalla manual. No declarar validación OEM de procedimientos técnicos dependientes de modelo.
- Siguiente bloque de implementación: continuar `MAN-UX-INTRO-IMG-001` y la matriz global de correspondencia DOCX/PDF→M1–M12, evitando repetir Parte I, II, V y VII ya cotejadas.


## MAN-CP-MAN-UX-A11Y-093 — inicio de prueba runtime (2026-12-04)
- HEAD de inicio: `25ef64c09a2d075ac96ead31b59f8ca49ae2a429`; rama `redesign/manual-ux-2026-11-30`; `main` protegida y sin modificar.
- Auditoría confirma que `main.js:openSection` y `navigation.js:navigateToHash` ya respetan `prefers-reduced-motion`: `auto` para reduce y `smooth` para no-preference.
- Brecha: el harness de navegación no verifica los argumentos de `scrollIntoView` en ambos modos ni en los dos puntos de entrada.
- Alcance de implementación: solo `scripts/qa/navigation-manual.cjs`; respaldo exacto no versionado obligatorio; instrumentación debe delegar la llamada original.
- Auditoría: `Auditoria_MAN-UX-A11Y-093.md`; plan: `Plan_MAN-UX-A11Y-093.md`. Sin cambios de producción.


## MAN-CP-MAN-UX-A11Y-093 — diagnóstico de QA inicial (2026-12-04)
- Run `47428754043`: navegación 187/191. Los cuatro fallos se clasifican en tres aserciones obsoletas (conteo M1 y capitalización M11/M12) y una prueba no aislada para `navigateToHash` en no-preference.
- Reduce pasó en `navigateToHash` y `openSection`; no-preference pasó en `openSection`. No se identifica defecto en producción.
- Respaldo del harness antes de la iteración: `1be33b9d815aed3e3599aa0932afb6f78878561e`. Se actualizan las expectativas y se aisla la llamada de hash; QA completo pendiente.


## MAN-CP-MAN-UX-A11Y-093 — segunda iteración (2026-12-04)
- Run `47429150097`: navegación 190/191; los cuatro escenarios de comportamiento están verificados en los registros, pero la aserción no-preference falla solo porque el segundo `goto` a URL idéntica no devuelve Response.
- La prueba usa query string distinto por modo para aislar la navegación y conservar verificación HTTP. Código de producción sin cambios.
- Respaldo harness: `35282b2de1513cbc410c02ba48a4e151d02b6924`; QA completo pendiente.


## MAN-CP-MAN-UX-A11Y-093 — cierre runtime (2026-12-04)
- HEAD probado: `99bc9d274808610ec1f7d0c5eb60b96ccc089c17`; rama de trabajo `redesign/manual-ux-2026-11-30`; `main` sin modificar.
- Se instrumenta `Element.prototype.scrollIntoView` en el contexto Playwright, registrando opciones y delegando la función nativa. Los cuatro escenarios pasan: `navigateToHash` y `openSection` con reduce → `auto`; ambos con no-preference → `smooth`.
- Code Review favorable: solo `scripts/qa/navigation-manual.cjs` modificado; no se cambia producción.
- QA run `47429477778`: navegación/teclado 191/191 PASS; responsive 84 ejecuciones PASS, 0 incidencias; axe 26 escaneos, 0 violaciones/0 fatales. Incomplete en M2/M7/M8/M10/M12; estado REVIEW, sin violaciones detectadas.
- Pages run `47429475369`: build SUCCESS y deploy SUCCESS.
- Estado: MAN-UX-A11Y-093 COMPLETADA. Próximo pendiente: MAN-UX-A11Y-094, resolver la decisión sobre conservar `openSection` global; la decisión técnica preliminar es mantenerla por compatibilidad, a falta de registrar revisión atómica.


## MAN-CP-MAN-UX-A11Y-094 — cierre por compatibilidad (2026-12-04)
- Revisión de `index.html`, M1–M12, `main.js`, `navigation.js` e `image-layout.js`: no se encontraron invocaciones internas de `openSection(id)` fuera de su definición global en `main.js`.
- Se conserva la función como superficie de compatibilidad; no se puede descartar que scripts externos o integraciones la invoquen.
- Su comportamiento reduced-motion está validado en MAN-UX-A11Y-093, run `47429477778`: `auto` con reduce y `smooth` con no-preference para ambos puntos de entrada.
- No se modifica código. MAN-UX-A11Y-094 COMPLETADA por decisión documentada.
- Siguiente: continuar con el backlog priorizado y la siguiente tarea no bloqueada; no adelantar pruebas manuales de lector de pantalla sin entorno/usuario autorizado.


## MAN-CP-MAN-UX-PERF-083 — inicio de medición de carga lenta (2026-12-04)
- HEAD de inicio: `147aced9704e43976d289f1f09aa04ef3403c6e8`; rama `redesign/manual-ux-2026-11-30`; `main` protegida y sin modificar.
- Auditoría: los listeners esenciales se registran antes de `loadTOC()`; el TOC crea 12 grupos y procesa respuestas progresivamente; timeout por módulo de 10 s.
- Brecha: no existe prueba real de que el drawer abra/cierre mientras un fetch sigue pendiente. El caso de ruta fallida ya existe y debe conservarse.
- Alcance: solo harness Playwright; retraso controlado 2.5 s, estado busy, apertura, Escape, foco y carga final. Sin cambios productivos.


## MAN-CP-MAN-UX-PERF-083 — caso Playwright de carga lenta (2026-12-04)
- HEAD de implementación: `f12682ebe93818a4a4e24c172287e08a434f3fef`; respaldo exacto no versionado del harness: `5d5996e694f2483b3827568ac5205533270c8105`.
- Se añade un caso de 2.5 s de demora para M12: verificar `aria-busy=true`, apertura del drawer, Escape, restauración de foco, `aria-busy=false`, 12 grupos y cero avisos/errores.
- Se conserva el test existente de ruta fallida y `role=status`; reduced-motion permanece en la suite.
- Solo cambia el harness; producción intacta. Code Review y QA pendiente.


## MAN-CP-MAN-UX-PERF-083 — cierre runtime (2026-12-04)
- Commit de implementación: `fb70cde9fde49e4492f60ffc883070bb9fbb3a34`; respaldo exacto del harness: `5d5996e694f2483b3827568ac5205533270c8105`.
- Run `47430611393`: navegación/teclado 197/197 PASS; prueba M12 retrasado 2.5 s confirma `aria-busy=true`, apertura, Escape, foco restaurado, 12 grupos y cero avisos/errores. Ruta fallida/`role=status` conserva PASS.
- Responsive 84 ejecuciones PASS, 0 incidencias. Axe 26 escaneos, 0 violaciones/0 fatales; incomplete en M2/M7/M8/M10/M12, estado REVIEW para evaluación manual adicional.
- Code Review favorable: solo harness modificado; producción intacta. MAN-UX-PERF-083 COMPLETADA.
- Siguiente pendiente: MAN-UX-TEST-084 bloqueada por política del entorno local; no intentar eludirla. Continuar con tareas no bloqueadas de accesibilidad o validación automatizable.


## MAN-CP-MAN-UX-SEM-082 — inicio de validación ARIA runtime (2026-12-04)
- HEAD de inicio: `20342197ad3ecf205f778d413166f44fb9c2603c`; rama `redesign/manual-ux-2026-11-30`; `main` protegida y sin modificar.
- Auditoría estática: M6 7/7, M7 5/5, M10 5/5 acordeones/paneles con ID y adyacencia conservada.
- `main.js` establece `aria-controls` y sincroniza `aria-expanded`; falta prueba runtime de los 17 pares y transiciones.
- Alcance: solo harness Playwright, sin cambios productivos. Auditoría/plan: `Auditoria_MAN-UX-SEM-082.md`, `Plan_MAN-UX-SEM-082.md`.


## MAN-CP-MAN-UX-SEM-082 — implementación de prueba runtime (2026-12-04)
- Respaldo exacto del harness previo: `3e8a9f46013460b669b8c819b75c7e195d293519`.
- Se añade prueba de 17 acordeones: M6 7, M7 5, M10 5; verifica tipo, adyacencia, IDs únicos, `aria-controls`, `aria-expanded` y restauración del estado.
- Solo se modifica harness. Code Review y QA pendiente; producción intacta.


## MAN-CP-MAN-UX-SEM-082 — cierre runtime ARIA (2026-12-04)
- Commit de implementación: `8a13d10ba9d2585841bf5cf756a52072ff1092af`; respaldo exacto del harness: `3e8a9f46013460b669b8c819b75c7e195d293519`.
- Run `47431552425`: navegación/teclado 200/200 PASS; M6 7/7, M7 5/5, M10 5/5. Todos los acordeones cumplen `type=button`, ID único, `aria-controls`, `aria-expanded` y toggle con restauración.
- Responsive 84 ejecuciones PASS, 0 incidencias. Axe 26 escaneos, 0 violaciones/0 fatales; incomplete en M2/M7/M8/M10/M12, status REVIEW para comprobación manual.
- Code Review favorable: solo harness, producción intacta. MAN-UX-SEM-082 COMPLETADA.
- Siguiente pendiente del backlog: MAN-UX-TEST-084 está bloqueada por política del entorno local; MAN-UX-A11Y-085 requiere lector de pantalla manual. Continuar con la siguiente tarea automatizable/no bloqueada.


| 2026-12-04 | documentos/gestion/Auditoria_MAN-UX-TEST-086-ESTATICA.md, documentos/gestion/Plan_MAN-UX-TEST-086.md, documentos/gestion/Plan_implementacion_UX013.md, documentos/gestion/Tareas_activas.md, documentos/gestion/Auditoría.md, documentos/gestion/checkpoint.md, documentos/gestion/CHANGESLOGS.md | MAN-UX-TEST-086 | Inventario estático index+M1–M12: 219 refs válidas, 23 hashes válidos, 0 IDs duplicados, 0 alt ausentes, 0 botones sin type y un h1 por página. UX013 sigue abierta por validador HTML5/CSS y pruebas manuales/viewports faltantes. |


## MAN-CP-MAN-UX-TEST-087 — inicio de validador formal HTML5 (2026-12-04)
- HEAD de inicio: `${parent}`; rama de trabajo `redesign/manual-ux-2026-11-30`; `main` protegida.
- Inventario actual index+M1–M12: 219 refs válidas, 23 hashes válidos, 0 IDs duplicados, 0 alt ausentes, 0 botones sin type.
- Parser previo `lxml/libxml2` no es validador de conformidad. Se integra Nu HTML Checker temporal en GitHub Actions, con artifact JSON y sin dependencia productiva.
- Repetir node --check y tinycss2 en HEAD; clasificar resultados y no corregir automáticamente.


## MAN-CP-MAN-UX-TEST-087 — integración de validador CI (2026-12-04)
- Commit de integración: pendiente de asignación en este commit; workflow `.github/workflows/qa-html5-manual.yml` creado.
- Nu HTML Checker temporal descarga `vnu.jar`, valida index y M1–M12, incluye CSS referenciado y conserva JSON/stderr/exit code como artifact.
- Repite `node --check` para main/navigation/image-layout y parseo CSS tinycss2. Sin cambios productivos ni dependencias persistentes.
- Clasificación de hallazgos y resultados CI pendiente.


## MAN-CP-MAN-UX-TEST-087 — clasificación inicial HTML5 (2026-12-04)
- Run `47432823050`, Nu HTML Checker 26.11.28: 160 mensajes; 5 errores, 2 warnings y 153 info.
- Errores raíz: M3 línea 276 `</p>` sin apertura; M11 línea 91 `</div>` sobrante (cascada en líneas 21/92/95). Warnings `section` sin encabezado M10 línea 28 y M11 línea 22.
- Los 153 info son principalmente trailing slash en elementos vacíos. JS `node --check` 3/3 PASS; tinycss2 CSS 0 errores.
- El JSON fue escrito por Nu a stderr, pero el parser leyó stdout; el artifact inicial conserva el JSON en `stderr.txt`. Workflow corregido para almacenar JSON en `report.json` y generar resumen estructurado; rerun pendiente.
- Tareas atómicas registradas: MAN-UX-HTML-095, MAN-UX-HTML-096, MAN-UX-SEM-097. No se modificó HTML productivo.


## MAN-CP-MAN-UX-TEST-087 — reporte JSON confirmado
- Run `47433159699` captura JSON correctamente en `report.json`: 160 mensajes, 5 errores, 2 warnings y 153 info; exit code 1 por errores HTML.
- CSS tinycss2: 0 errores; JS node --check: 3/3 PASS.
- Se mejora la clasificación del resumen para separar `info/subType=warning` de mensajes informativos. Repetir CI final.


## MAN-CP-MAN-UX-TEST-087 — cierre de validador y trazabilidad (2026-12-04)
- Workflow `.github/workflows/qa-html5-manual.yml` integrado; run `47433424179`, artifact `html5-conformance-manual`, JSON parseado correctamente.
- Nu HTML Checker 26.11.28: 160 mensajes; 5 errores, 2 warnings, 153 info; exit code 1 por errores HTML. Causas raíz: M3 línea 276 y M11 línea 91; warnings M10/M11 por `section` sin encabezado.
- JS `node --check` 3/3 PASS; tinycss2 CSS 0 errores.
- Tareas derivadas: MAN-UX-HTML-095, MAN-UX-HTML-096, MAN-UX-SEM-097. HTML productivo sin cambios.
- QA Chromium autorizado run `47431552425`: navegación 200/200, responsive 84/84, axe 26 escaneos/0 violaciones/0 fatales; incomplete M2/M7/M8/M10/M12.
- MAN-UX-TEST-087 COMPLETADA; UX013-A sigue abierta hasta resolver los defectos registrados.


## MAN-CP-MAN-UX-HTML-095 — inicio (2026-12-04)
- HEAD de inicio: 073e507c5951903d94b415298156f41450c5d9f9; rama de trabajo redesign/manual-ux-2026-11-30; main protegida.
- M3 blob auditado: 36f884520687de73ebb1d05f8ae4b97ddf72cbd8. Hallazgo Nu HTML Checker línea 276: </p> sin apertura.
- Respaldo exacto previo a editar: blob del HTML auditado 36f884520687de73ebb1d05f8ae4b97ddf72cbd8.
- Corrección autorizada: insertar una sola etiqueta <p> antes de «III. Identificación del Voltaje de operación»; texto y cierre intactos.


## MAN-CP-MAN-UX-HTML-095 — implementación M3 (2026-12-04)
- Se añade una sola etiqueta `<p>` antes de «III. Identificación del Voltaje de operación»; se conserva cierre existente.
- Texto visible comparado antes/después: idéntico. Respaldo exacto: `36f884520687de73ebb1d05f8ae4b97ddf72cbd8`.
- Sin cambios de contenido, imágenes, enlaces o procedimientos. QA y Code Review pendientes.


## MAN-CP-MAN-UX-HTML-096 / MAN-UX-SEM-097 — auditoría y respaldo (2026-12-04)
- HEAD: `dcd7160ad31a65f690329265f5bd1b1035d3b57e`; rama de trabajo; main protegida.
- M11 blob `fd7af99cff8a2b56e9e419f5ad950e29017169e9`: un `</div>` extra inmediatamente antes de `</main>`, causante de cuatro errores en cascada.
- M10 blob `b8ab67a707390d746a98ff8184701ea6b9f08b11` y M11: wrappers introductorios `section.text-block` sin heading; decisión: convertir a `div` conservando clase y contenido.
- Auditorías/planes: `Auditoria_MAN-UX-HTML-096.md`, `Plan_MAN-UX-HTML-096.md`, `Auditoria_MAN-UX-SEM-097.md`, `Plan_MAN-UX-SEM-097.md`.
- Implementación pendiente. MAN-UX-HTML-095 ya aplicada; su QA sigue en curso.


## MAN-CP-MAN-UX-HTML-096 — implementación M11 (2026-12-04)
- Respaldo exacto: `fd7af99cff8a2b56e9e419f5ad950e29017169e9`.
- Eliminado solo el `</div>` no emparejado antes de `</main>`. QA Nu y Chromium pendiente.
- Siguiente: ejecutar suite y después MAN-UX-SEM-097.


## MAN-CP-MAN-UX-SEM-097 — revalidación previa (2026-12-04)
- HEAD: `79d8df177914e301dce1c0906bfe507494276831`. M10 blob `b8ab67a707390d746a98ff8184701ea6b9f08b11`; M11 actual tras cierre estructural con respaldo `300bc8921f66a7a0ceb6c0bb32c954e1bd7780c0`.
- Ambos conservan un único wrapper introductorio section/text-block sin heading. Cambio autorizado: section→div y cierre correspondiente, sin modificar hijos.
- QA Nu de MAN-UX-HTML-096 pendiente de revisión; MAN-UX-SEM-097 se ejecuta en rama de trabajo.


## MAN-CP-MAN-UX-SEM-097 — implementación (2026-12-04)
- M10 y M11: reemplazo exclusivo de wrappers section/text-block por div/text-block y cierres correspondientes.
- Respaldos exactos: M10 `b8ab67a707390d746a98ff8184701ea6b9f08b11`; M11 `300bc8921f66a7a0ceb6c0bb32c954e1bd7780c0`.
- Texto y contenido técnico intactos. Nu y QA Chromium pendientes.


## MAN-CP-MAN-UX-HTML-095/096 y MAN-UX-SEM-097 — cierre conjunto (2026-12-04)
- HEAD validado: bac64897cc2a206fc46aaa15e7f20fc9296ebcc0; rama redesign/manual-ux-2026-11-30; main sin modificar.
- M3: apertura p añadida; M11: cierre div sobrante eliminado; M10/M11: section.text-block convertido a div.text-block. Textos y contenido técnico intactos.
- Nu HTML Checker 26.11.28 run 47434486639: exit code 0, 0 errores, 0 warnings, 153 info.
- JS node --check 3/3 PASS; CSS tinycss2 0 errores.
- QA Chromium run 47434486806: navegación 200/200 PASS; responsive 84/84 PASS, 0 incidencias; axe 26 escaneos/0 violaciones/0 fatales. Incomplete: M2 color-contrast, M7 frame-tested, M8/M10/M12 color-contrast.
- Pages run 47434485175: build/deploy SUCCESS.
- MAN-UX-HTML-095, MAN-UX-HTML-096 y MAN-UX-SEM-097 COMPLETADAS. UX013-A HTML5 completada; pendientes globales: CSS formal, responsive 320/375/851/1280 y lector de pantalla manual.


## MAN-CP-MAN-UX-HTML-095/096 y MAN-UX-SEM-097 — cierre conjunto (2026-12-04)
- HEAD validado: bac64897cc2a206fc46aaa15e7f20fc9296ebcc0; rama redesign/manual-ux-2026-11-30; main sin modificar.
- M3: apertura p añadida; M11: cierre div sobrante eliminado; M10/M11: section.text-block convertido a div.text-block. Textos y contenido técnico intactos.
- Nu HTML Checker 26.11.28 run 47434486639: exit code 0, 0 errores, 0 warnings, 153 info.
- JS node --check 3/3 PASS; CSS tinycss2 0 errores.
- QA Chromium run 47434486806: navegación 200/200 PASS; responsive 84/84 PASS, 0 incidencias; axe 26 escaneos/0 violaciones/0 fatales. Incomplete: M2 color-contrast, M7 frame-tested, M8/M10/M12 color-contrast.
- Pages run 47434485175: build/deploy SUCCESS.
- MAN-UX-HTML-095, MAN-UX-HTML-096 y MAN-UX-SEM-097 COMPLETADAS. UX013-A HTML5 completada; pendientes globales: CSS formal, responsive 320/375/851/1280 y lector de pantalla manual.


## MAN-CP-MAN-UX-TEST-087 — cierre documental final (2026-12-04)
- Run `47434486639`: Nu HTML Checker 26.11.28, 0 errores/0 warnings, 153 info, artifact `15893901352`.
- JS 3/3 PASS; CSS tinycss2 0 errores. MAN-UX-TEST-087 y UX013-A COMPLETADAS.
- Las tareas derivadas M3/M11/semántica M10/M11 están cerradas y probadas en Chromium `47434486806` (200/200 navegación, 84/84 responsive, 0 violaciones axe).


## MAN-CP-MAN-UX-RESP-098 — inicio (2026-12-04)
- HEAD: `d66eaa23165eb8ecc7db31de235f5de29a177979`; rama de trabajo; main protegida.
- UX013-A completada. Siguiente brecha UX013-D: viewport productivo 320/375/851/1280 no cubierto por el harness actual.
- Archivo auditado `scripts/qa/visual-manual.cjs`, SHA `5255387431a2aa050a7adb75f71ff3dedec24b5e`; respaldo exacto no versionado del mismo blob.
- Alcance: añadir anchos a prueba M5 y módulos productivos M1–M12; corregir metadatos de cobertura; conservar criterios actuales y no tocar producción.
- Auditoría/plan: `Auditoria_MAN-UX-RESP-098.md`, `Plan_MAN-UX-RESP-098.md`.


## MAN-CP-MAN-UX-RESP-098 — implementación (2026-12-04)
- Respaldo exacto `scripts/qa/visual-manual.cjs`: `5255387431a2aa050a7adb75f71ff3dedec24b5e`.
- Se amplía cobertura de M5 y M1–M12 a 320/375/390/768/851/1280/1366 px. Mockups y presentaciones conservan sus viewports.
- Conteos reportados: 7 pruebas M5, 84 páginas productivas, 136 ejecuciones totales.
- Solo harness modificado. Code Review/QA pendientes.


## MAN-CP-MAN-UX-CSS-099 — auditoría e integración CI (2026-12-04)
- HEAD de inicio: `1debc3fc1eabd7844432c08b553753373dd60073`; rama `redesign/manual-ux-2026-11-30`. La rama base `main` permanece fuera del alcance.
- Auditoría: solo existe `assets/css/style.css`; tinycss2 previo reportó 0 errores de sintaxis. Nu HTML Checker incluye `--also-check-css`, pero se requiere evidencia CSS formal independiente.
- Se incorpora workflow dedicado W3C CSS Validator, perfil CSS3, usando URL raw del SHA evaluado y artifact JSON/resumen. No se modifica CSS productivo.
- Auditoría/plan: `Auditoria_MAN-UX-CSS-099.md`, `Plan_MAN-UX-CSS-099.md`.
- Estado: ejecución CI pendiente. MAN-UX-RESP-098 sigue abierta hasta que el job responsive publique sus resultados; run `47436016441`.


## MAN-CP-MAN-UX-CSS-099 — ajuste tras indisponibilidad del servicio (2026-12-04)
- Primer CI W3C CSS Validator: run `47436953365`, fallo de transporte HTTP 500 tras cuatro intentos al consultar la URL raw. No constituye resultado de validación ni hallazgo CSS.
- Se modifica el workflow para enviar CSS local desde checkout del SHA evaluado con POST `text=`; se conserva reporte JSON/resumen como artifact.
- No se modifica `assets/css/style.css`. Repetición CI pendiente.


## MAN-CP-MAN-UX-RESP-098 — cierre QA responsive (2026-12-04)
- Run `47436016441`, commit evaluado `1debc3fc1eabd7844432c08b553753373dd60073`: **136/136 PASS**, cero fallos. Artifact `qa-visual-manual-176` ID `15896455692` revisado.
- Cobertura: 40 mockups, 7 M5 productivo, 84 pruebas productivas M1–M12, 4 presentaciones, 1 embed. Viewports productivos 320/375/390/768/851/1280/1366.
- 0 overflow, imágenes rotas, alt ausentes, pageErrors o fallos locales. 2 consoleErrors en M7 (compute-pressure) provienen del iframe externo; se registran no bloqueantes.
- Navegación run `47436016441`: 200/200 PASS; artifact `qa-navigation-manual-176` ID `15893812744` revisado.
- Axe: 26 escaneos, 0 violaciones y 0 fatales; incomplete M2 color-contrast, M7 frame-tested, M8/M10/M12 color-contrast. Lector de pantalla manual sigue pendiente.
- Capturas focales revisadas: M5 320/851 y mockups M3/M10 móvil. MAN-UX-RESP-098 completada en alcance automatizado.

## MAN-CP-MAN-UX-CSS-099 — sustitución de validador externo (2026-12-04)
- Runs W3C CSS Validator `47436953365` y `47437161394`: HTTP 500 tras reintentos; no hay resultado de conformidad ni diagnóstico CSS.
- Se cambia a validación local reproducible con `css-tree` (parser + lexer CSS) en CI, con informe JSON y resumen. Se mantiene Nu `--also-check-css` y tinycss2 como evidencia complementaria.
- CSS productivo intacto. Nuevo workflow y script pendientes de ejecutar/revisar.


## MAN-CP-MAN-UX-CSS-099 — ajuste de gramática css-tree (2026-12-04)
- Run `47437482770`: instalación PASS; parser/lexer reportó 68 diagnósticos y todos corresponden a la limitación conocida de css-tree al cotejar valores con `var()`. No son errores confirmados de la hoja.
- Se ajusta el script para omitir solo el cotejo semántico de declaraciones cuyo valor contiene `var()`, mantener su análisis sintáctico y contabilizarlas separadamente.
- Siguiente: repetir CI y revisar errores reales, si existen. CSS productivo intacto.


## MAN-CP-MAN-UX-CSS-099 — cierre de análisis CSS (2026-12-04)
- Run `47437632529`, SHA evaluado `7d2f8e5b5c817ca23496bed17912939852ea5023`: **PASS**. css-tree parser/lexer: 788 declaraciones cotejadas, 68 declaraciones con `var()` omitidas solo del matching semántico, 0 errores.
- Artifact `css-conformance-manual-4` ID `15895812769` revisado: `errors=0`, `status=PASS`.
- tinycss2: 0 errores previos; Nu HTML Checker run `47434486639` con `--also-check-css`: 0 errores/0 warnings globales.
- W3C CSS Validator no disponible (HTTP 500 en runs `47436953365` y `47437161394`); no se declara certificación W3C.
- CSS productivo intacto. MAN-UX-CSS-099 completada en alcance local parser/gramática; UX013-B sigue parcial por revisión completa de consola.


## MAN-CP-MAN-UX-A11Y-100 — análisis de axe incomplete de contraste (2026-12-04)
- HEAD: `17d556c337423d40fa853e1ddcdd7d278037d2c4`; se revisó artifact axe `qa-accessibility-manual-176`.
- M2/M8/M10/M12: axe dejó `color-contrast` incomplete por fondos parcialmente oscurecidos. M8/M10/M12 tenían contraste computado mínimo 13.57:1 en reporte; M2 captions contraste teórico 14.82:1.
- Se amplía `scripts/qa/accessibility-manual.cjs` para medir captions M2 y celdas M8/M10/M12, registrar ratio y detección de centro cubierto. Criterio 4.5:1. No se toca producción.
- Pendiente ejecutar CI y revisar cada elemento; M7 frame-tested y lector de pantalla siguen manuales.


## MAN-CP-MAN-UX-A11Y-100 — ajuste de aserción M12 (2026-12-04)
- Code Review detectó conteo esperado incorrecto: M12 contiene 119 celdas, no 10. La aserción exacta se limita a M8/M10; M12 valida todas las celdas encontradas sin conteo rígido.
- Solo se modifica el harness y los registros; producción intacta. Nueva ejecución CI requerida.


## MAN-CP-MAN-UX-A11Y-100 — corrección de regex de color (2026-12-04)
- Run `47437948314` reveló defecto del harness: regex de rgb/rgba doblemente escapada causó ratios 0 artificiales; leyendas M2 tampoco se incluían en JSON.
- Se corrige regex y persistencia de `imageCaptionContrastChecks`. El conteo M12 se había corregido separadamente para aceptar las 119 celdas reales.
- Los fallos del run 177 son falsos positivos del test, no defectos productivos confirmados. Repetir CI con código corregido.


## MAN-CP-MAN-UX-A11Y-100 — cierre verificado (2026-12-04)
- HEAD de inicio de cierre: `a32ed97e6e03b874ebf97058edd3b7e908dd264e`; rama `redesign/manual-ux-2026-11-30`; base `main` sin modificar.
- Run `47438358708`: tres jobs completados SUCCESS. Responsive 136/136, 0 incidencias; navegación/teclado PASS; axe 26 escaneos, 0 violaciones y 0 fatales.
- Artifact responsive `qa-visual-manual-179` ID `15897020398` y axe `qa-accessibility-manual-179` ID `15896740058` descargados e inspeccionados; navegación artifact `qa-navigation-manual-179` ID `15895759572`.
- Contraste runtime: M2 dos leyendas por viewport 14.82:1; M8 44, M10 10 y M12 119 celdas por viewport, mínimo 13.57:1; 0 centros cubiertos; umbral 4.5:1 superado.
- Axe REVIEW conserva incomplete M2/M8/M10/M12 por determinación de fondos y M7 por iframe cross-origin. Medición independiente resuelve el contraste inspeccionado; M7 y lector de pantalla quedan para revisión manual. No declarar conformidad WCAG global.
- MAN-UX-A11Y-100 COMPLETADA en alcance automatizado. Siguiente: revisión de consola propia y avanzar con accesibilidad manual/Beta sin falsificar resultados.


## MAN-CP-MAN-UX-CONSOLE-101 — inicio de trazabilidad de consola (2026-12-04)
- HEAD de inicio: `bc6f81c64e9cc615ad2afc7c008cbbabd1b6438a`; rama `redesign/manual-ux-2026-11-30`; `main` fuera del alcance.
- Evidencia base: run `47438358708`, 136 ejecuciones, 0 fallos, 0 pageErrors; un console error M7/768 sin ubicación de origen.
- Hallazgo: listener captura solo el texto; caso M5 especial no captura eventos console.
- Respaldo exacto previo: `scripts/qa/visual-manual.cjs` blob `ad007ecd14de8d159bbc36e3996fa9cf0fa223e4`.
- Auditoría/plan: `Auditoria_MAN-UX-CONSOLE-101.md`, `Plan_MAN-UX-CONSOLE-101.md`.
- Próximo paso: añadir ubicación de origen sin filtrar ni suprimir errores y ejecutar CI.


## MAN-CP-MAN-UX-CONSOLE-101 — instrumentación de origen aplicada (2026-12-04)
- Respaldo exacto previo del harness: `ad007ecd14de8d159bbc36e3996fa9cf0fa223e4`.
- Se conserva `consoleErrors` textual y se agrega `consoleErrorDetails` con tipo, mensaje, URL, línea y columna; cubre mockups, producción M1–M12, M5 especial y presentaciones.
- No se filtran mensajes ni se modifica el criterio de fallos. Producción intacta. CI pendiente.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — inicio de migración prioritaria (2026-12-04)
- HEAD: `063759f170248c8fba3594c830aeee3217f9cadd`; rama `redesign/manual-ux-2026-11-30`; base `main` protegida y fuera del alcance.
- Se recuperó artifact `fuentes-texto-trazabilidad` ID `15739955147` del run `47132772301`; contiene texto de las siete partes DOCX, PDF consolidado, contextos e inventario de medios y matriz Word→HTML.
- Auditoría inicial: M4 ya resume sistemas 12/24 V, batería en serie/paralelo y selección de relé; M5 documenta multímetro; M7 documenta relé de ignición y compatibilidad. La paridad completa de procedimientos de combustible/ignición/Smart Key sigue sin demostrar.
- Se crea MAN-ELECTRICAL-CONTENT-102 y se prioriza por encima de la revisión editorial integral. Mockups por módulo y auditoría final quedan posteriores a la migración.
- Siguiente: validar hashes de fuentes contra HEAD y comenzar el primer lote de fundamentos eléctricos, respaldando el HTML antes de modificarlo.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — lote 1 M1 (2026-12-04)
- HEAD de inicio: `392b7078fdaaa3c8c6c9681b112fdf872bca91af`; rama `redesign/manual-ux-2026-11-30`; base `main` protegida y fuera del alcance.
- Se descargó e inspeccionó el artefacto `fuentes-texto-trazabilidad` ID `15739955147` del run `47132772301`; se consultaron los textos de Parte I y Parte VII y la matriz `word_html_parity.tsv`.
- Se corrigió el foco de ejecución: el primer lote es la expansión conceptual de electrónica vehicular en M1, apartado 1.2, no la migración de procedimientos de corte.
- M1 amplía 1.2.3–1.2.10: recorrido eléctrico, batería, alternador/carga, distribución y fusileras, fusibles, relés, masa, BAT+/ACC/IGN y ubicaciones orientativas.
- Se evitó repetir M4 (12/24 V, baterías y relés), M5 (multímetro) y M7 (identificación de señales/cortes); el detalle de diagnóstico del alternador permanece para el módulo correspondiente.
- Respaldo exacto M1: blob `c0ec5194ab0e29665bf486b0b08f08e5cee2def6`, guardado en `documentos/gestion/respaldo_MAN-ELECTRICAL-CONTENT-102/modulo1.html.bak`.
- **Estado:** implementación registrada; QA, Code Review y comparación final pendientes. Siguiente: ejecutar CI y corregir hallazgos sin ampliar el alcance.

## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — cierre lote 1 M1 (2026-12-04)
- Commit funcional: `aecaf8057cd765621c5b9a81473443428eadfce9`; HEAD de cierre de QA antes de este commit documental: `aecaf8057cd765621c5b9a81473443428eadfce9`.
- QA HTML5 run `47444435813` SUCCESS: 154 info, 0 errores/0 warnings; JS 3/3 y CSS tinycss2 0 errores.
- QA visual run `47444435734` SUCCESS: responsive 136/136, 0 incidencias; navegación/teclado 200/200 PASS.
- axe-core: 26 escaneos, 0 violaciones, 0 críticos/serios, 0 pageErrors. M1 390/1366 sin violaciones ni incomplete (46/51 reglas PASS). REVIEW global por 7 incomplete preexistentes en M2/M7/M8/M10/M12.
- Code Review manual favorable; backup M1 comparado byte a byte con el baseline (blob `c0ec5194ab0e29665bf486b0b08f08e5cee2def6`) y eliminado tras aceptación.
- Lote 1 COMPLETADO. MAN-ELECTRICAL-CONTENT-102 permanece EN EJECUCIÓN para cotejo/migración de los contenidos y figuras restantes de todos los DOCX/PDF hacia M1–M12.
- Próxima acción: continuar la matriz de paridad desde las omisiones y paráfrasis revisables de Word/PDF; conservar el principio de no duplicar contenido.

## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — inicio lote 2 M8 (2026-12-04)
- HEAD de inicio: `0855ec2a1a506c27d87ae1f13200a276318cd27d`; rama `redesign/manual-ux-2026-11-30`; main protegida y fuera del alcance.
- Siguiente bloque priorizado tras completar M1: cotejo Parte VII 2.5.6–2.5.7 con M8 8.4.4–8.4.6.
- Hallazgos: M8 ya cubre gran parte de consumo parasitario y alternador; faltan condiciones específicas de sensores/accesos y repetición de espera al despertar módulos, además de la secuencia de medición de tensión y revisión física del sistema de carga.
- Alcance: modificar solo M8 8.4.4 y 8.4.6. No trasladar la medición en serie que requiera desconectar batería, por prevalencia de la norma vigente.
- Respaldo exacto M8: blob `720367fd99a606bc47e2a974603a27166c9cd171`, ruta `documentos/gestion/respaldo_MAN-ELECTRICAL-CONTENT-102/modulo8.html.bak`.
- Estado: implementación preparada en este commit; QA y Code Review pendientes.

## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — cierre lote 2 M8 (2026-12-04)
- Commit funcional: `04005d5dc80668f7bd0f759d58a8000d5d6587ab`; HEAD previo a este commit documental: `04005d5dc80668f7bd0f759d58a8000d5d6587ab`.
- QA HTML5 run `47445784016` SUCCESS: 154 info, 0 errores/0 warnings; JS 3/3 y CSS tinycss2 0 errores.
- QA visual run `47445783957` SUCCESS: responsive 136/136 sin incidencias; navegación/teclado 200/200 PASS.
- axe-core: 26 escaneos, 0 violaciones, 0 críticos/serios. M8 390 px tiene 1 incomplete de contraste en tabla ancha preexistente; M8 1366 px sin incomplete; 0 pageErrors.
- Code Review manual favorable; backup M8 comparado byte a byte con baseline (blob `720367fd99a606bc47e2a974603a27166c9cd171`) y eliminado.
- Lote 2 COMPLETADO. MAN-ELECTRICAL-CONTENT-102 permanece EN EJECUCIÓN.
- Próxima etapa: cotejo completo de contenido y figuras; revisar 296 referencias de imágenes DOCX, 645 registros de medios y 24 páginas PDF fallback. Ocho WDP y dos vectores WMF/EMF se convirtieron para inspección; falta confirmar correspondencia visual con los assets actuales antes de decidir reutilización o incorporación.

## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — inicio lote 3 M4 (2026-12-04)
- HEAD de inicio: `04cd1abaa184ac9bce4ece0acc5e5184b49a6a12`; rama `redesign/manual-ux-2026-11-30`; main protegida.
- Fuente: Parte III, sección 2.2, y PDF consolidado página 40. El esquema GV300 muestra una salida amarilla para apertura de seguros, no incluida en el listado M4.
- Se añade la función con advertencia de variación por variante y vehículo; no se inventa pin ni polaridad. Se remite a M7 7.2.2.
- Fotografías de arnés GV58LAU/GV300 verificadas en los medios fuente; su incorporación queda pendiente de auditoría de duplicidad.
- Respaldo M4 temporal: `documentos/gestion/respaldo_MAN-ELECTRICAL-CONTENT-102/modulo4.html.bak`.
- Estado: implementación registrada en este commit; QA y Code Review pendientes.

## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — cierre lote 3 M4 (2026-12-04)
- Commit funcional: `269b8099038902c4b8d61849cf5b870e962af007`; HEAD previo a este commit documental: `269b8099038902c4b8d61849cf5b870e962af007`.
- QA HTML5 run `47447637098` SUCCESS: 154 info, 0 errores/0 warnings; JS 3/3 y CSS tinycss2 0 errores.
- QA visual run `47447637794` SUCCESS: responsive 136/136 sin incidencias; navegación/teclado 200/200 PASS.
- axe-core: 26 escaneos, 0 violaciones, 0 críticos/serios. M4 390/1366 sin incomplete ni pageErrors.
- Code Review manual favorable; backup M4 comparado byte a byte con baseline blob `5a2b3d2fa29c34984ec0b43575afa1af66d344c5` y eliminado.
- Lote 3 COMPLETADO. La salida amarilla de apertura GV300 se documenta como función de referencia condicionada por variante; no se inventa pin ni polaridad.
- Próxima tarea: migrar detalles faltantes de Parte V a M7 sobre tiempos/advertencias del corte de bomba, particularidades del corte de ignición y condiciones para motocicletas/vehículos pesados. Continuar auditoría de medios para no duplicar figuras.

## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — inicio lote 4 M7 (2026-12-04)
- HEAD de inicio: `331b605d21e8a37563a487e8f82cb910b1ec391e`; rama `redesign/manual-ux-2026-11-30`; main protegida.
- Fuente: Parte V bloques 60, 75, 90, 125, 129 y 132.
- Se amplía M7 7.5 con el retraso orientativo de corte de bomba (30 s–4 min), alertas/códigos posibles, persistencia de sistemas tras corte de ignición, contexto de bloqueo de arranque en vehículos pesados y señales Shock/CDI y EFI en motocicletas.
- Se evita universalizar los métodos, se prohíbe activarlos en movimiento y se exige diagrama/autorización. No se añaden pines ni colores.
- Respaldo exacto M7: ruta `documentos/gestion/respaldo_MAN-ELECTRICAL-CONTENT-102/modulo7.html.bak`; QA pendiente.

## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — cierre lote 4 M7 (2026-12-04)
- Commit funcional: `ec9472c3028d9d9b0b36229762d5f57f1bb31398`; HEAD previo a este commit documental: `ec9472c3028d9d9b0b36229762d5f57f1bb31398`.
- QA HTML5 run `47448731046` SUCCESS: 154 info, 0 errores/0 warnings; CSS tinycss2 0 errores.
- QA visual run `47448730906` SUCCESS: responsive 136/136 sin incidencias; navegación/teclado 200/200 PASS.
- axe-core: 26 escaneos, 0 violaciones, 0 críticos/serios. M7 móvil/escritorio 0 violaciones y 0 pageErrors; 1 incomplete por viewport debido a iframes YouTube preexistentes.
- Code Review manual favorable; backup M7 comparado byte a byte con baseline blob `c0c428d6b84a62a577a96f27d9e8724edb2183a4` y eliminado.
- Lote 4 COMPLETADO.
- Próxima tarea: eliminar la duplicación de Consideraciones finales en M12 conservando una sola versión y el logotipo; después continuar auditoría de medios y paridad de los documentos restantes.

## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — inicio lote 5 M12 (2026-12-04)
- HEAD de inicio: `0e73f8dbf319c4bb442f74b45b06daaa8eb339cd`; rama `redesign/manual-ux-2026-11-30`; main protegida.
- Fuente: manual original Dashcam JC371. Se encontró duplicación triple del texto Consideraciones finales dentro del panel de registro y el cierre final.
- Se conserva íntegro el texto una sola vez en el acordeón final y se traslada el logotipo Tracklink al cierre. Se acorta el título del acordeón de registro de IMEI.
- Respaldo exacto M12 temporal: `documentos/gestion/respaldo_MAN-ELECTRICAL-CONTENT-102/modulo12.html.bak`.
- Estado: implementación preparada; QA y Code Review pendientes.

## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — cierre QA lote 4 M7 (2026-12-04)
- Commit funcional: `ec9472c3028d9d9b0b36229762d5f57f1bb31398`.
- QA HTML5 run `47448731046` SUCCESS: 154 info, 0 errores/0 warnings; CSS tinycss2 0 errores.
- QA visual run `47448730906` SUCCESS: responsive 136/136 sin incidencias; navegación/teclado 200/200 PASS.
- axe-core: 26 escaneos, 0 violaciones, 0 críticos/serios. M7 móvil/escritorio 0 violaciones y 0 pageErrors; 1 incomplete por viewport debido a iframes YouTube preexistentes.
- Code Review manual favorable; backup M7 comparado byte a byte con baseline blob `c0c428d6b84a62a577a96f27d9e8724edb2183a4` y eliminado.
- Lote 4 COMPLETADO. El lote 5 M12 ya está implementado en commit `2022f447fa4c50cce444fe1f3af228b92a584521`; QA pendiente.

## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — cierre lote 5 M12 (2026-12-04)
- Commit funcional: `2022f447fa4c50cce444fe1f3af228b92a584521`; HEAD previo a este commit documental: `e53a3b3fec9ba12b3d2fae50ef8baf209da0d77e`.
- QA HTML5 run `47449776691` SUCCESS: 154 info, 0 errores/0 warnings; tinycss2 0 errores.
- QA visual run `47449776762` SUCCESS: responsive 136/136 sin incidencias; navegación/teclado 200/200 PASS.
- axe-core: 26 escaneos, 0 violaciones, 0 críticos/serios. M12 390 px mantiene 1 incomplete por contraste no determinable en tabla LED preexistente; 1366 px sin incomplete; 0 pageErrors.
- Code Review manual favorable; backup M12 comparado byte a byte con baseline blob `279ee3d53108031bf36bb3a512e5e6b44b54989f` y eliminado.
- Lote 5 COMPLETADO. El contenido final se conserva una sola vez y el logotipo Tracklink permanece al cierre.
- Próxima tarea: continuar auditoría de medios y paridad textual de todos los documentos Word/PDF, revisando los 296 contextos de imágenes, 645 registros de medios y 24 páginas PDF renderizadas.

## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — inicio lote 6 M7 (2026-12-04)
- HEAD de inicio: `a9e3a86d78e9bf2ed08ec0bd0684eefba8a653b3`; rama `redesign/manual-ux-2026-11-30`; main protegida.
- Fuente: Parte V, apartados de localización de bomba de combustible, comparación relé/fusible de ignición y BCM; inventario visual `docx_image_context.tsv` y `inventario_medios_fuentes.tsv`.
- Brecha: M7 ya explica señales y métodos, pero no explica con suficiente orden cómo localizar e interpretar los circuitos en leyendas de fusileras y diagramas OEM.
- Se añade en 7.5 nomenclatura habitual de bomba y relés, criterios de diferenciación, búsqueda de señales BCM/cierre y validación no invasiva, sin universalizar nombres o comportamiento.
- No se insertan imágenes de Parte V en este lote: algunos diagramas tienen avisos de IA o procedencia de terceros; fotos y ejemplos específicos requieren revisión de precisión, modelo y derechos antes de su publicación.
- Respaldo M7 guardado en `documentos/gestion/respaldo_MAN-ELECTRICAL-CONTENT-102/modulo7.html.bak`.
- Estado: implementación registrada; QA y Code Review pendientes.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — cierre lote 6 M7 (2026-12-05)
- HEAD funcional: `14544adec5bac61812c6ccf1cd8e8f96ee9dd407`; rama `redesign/manual-ux-2026-11-30`; `main` protegida y fuera del alcance.
- Respaldo M7 SHA `a3cfc2318fa0132293890ccdcc6fd75bf946122f`, idéntico al archivo en HEAD de inicio `a9e3a86d78e9bf2ed08ec0bd0684eefba8a653b3`.
- Diff validado: solo se insertó el bloque de localización documental en M7 7.5; 3,448 caracteres añadidos, cero eliminados.
- QA HTML5 run `47453984053` SUCCESS; CSS tinycss2 0 errores. QA visual run `47453984087` SUCCESS: 136/136, 0 incidencias; navegación/teclado PASS. Axe 26 escaneos, 0 violaciones/0 críticos-serios; M7 conserva incomplete de iframe externo preexistente.
- Code Review favorable. **Lote 6 COMPLETADO** en alcance automatizado.

## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — inicio lote 7, auditoría de medios Parte V (2026-12-05)
- HEAD de inicio: `14544adec5bac61812c6ccf1cd8e8f96ee9dd407`; rama `redesign/manual-ux-2026-11-30`; no modificar `main`.
- Artefactos recuperados: `fuentes-texto-trazabilidad` ID `15739955147` y `fuentes-extraidas` ID `15738585405`, run `47132772301`.
- Inventario Parte V: 31 medios únicos, 34 contextos, 3 referencias repetidas (`image4.png`, `image13.png`, `image24.png`). Inventario global: 645 registros de medios; matriz de contextos: 296 registros.
- Revisión preliminar: hoja de contacto de 31 medios y seis inspecciones individuales de alta resolución. Ejemplos rotulados Ford Territory 2025/híbrido, Toyota Tacoma, Buick Envision, Yamaha WR155, Italika DM150 y Honda Twin Africa 2022 requieren verificación OEM independiente y procedencia/licencia.
- Decisión provisional: no insertar medios ni modificar producción; QR se tratan como recursos audiovisuales; las imágenes con aviso IA no son autoridad técnica; no universalizar ejemplos específicos.
- Siguiente paso: completar matriz de decisión individual de los 31 medios, verificar los contextos repetidos y localizar documentación OEM/permiso de uso para cada candidato.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — cierre lote 7, auditoría visual Parte V (2026-12-05)
- HEAD: `00baad41af12f03b8a355cfdbcf2906d8a7283a4`; rama `redesign/manual-ux-2026-11-30`; `main` protegida.
- Se revisó la matriz `Matriz_imagenes_Parte_V.md`, que ya registra 31 medios únicos, 34 contextos y decisiones individuales.
- image13 excluida como lámina compuesta; iconos lock/unlock individuales conservados; image14 integrada; image24 reutiliza el icono existente; cuatro QR integrados como embeds con carga HTTP/frame/playerReady verificada, reproducción completa no certificada.
- Figuras de vehículos y diagramas específicos permanecen retenidos hasta validación OEM, variante, procedencia y derechos.
- No se modificó producción. **Lote 7 COMPLETADO** en alcance de auditoría visual y trazabilidad.

## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — inicio lote 8, paridad textual Word/PDF (2026-12-05)
- HEAD de inicio: `00baad41af12f03b8a355cfdbcf2906d8a7283a4`; rama `redesign/manual-ux-2026-11-30`; no modificar `main`.
- Se inicia cotejo actualizado de Parte V, secciones 6.5.1–6.5.5, contra M2/M4/M7. La matriz `word_html_parity.tsv` del run `47132772301` es anterior a los cambios recientes y no se toma como prueba de omisión.
- La tarea revisará cobertura real, paráfrasis, duplicidad, contenido obsoleto y puntos que requieren confirmación técnica. No se trasladan instrucciones exploratorias de corte ni datos de cableado sin validación OEM.
- Próximo paso: comparar cada bloque de Parte V con el HTML actual y registrar una matriz de decisiones textual.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — inicio lote 8, auditoría textual Parte V/VI (2026-12-05)
- HEAD de inicio: `8005bad9223b10b0e09f793a3c65709dcdeedcb0`; rama `redesign/manual-ux-2026-11-30`; `main` protegida.
- Backups previos a edición: M2 SHA `4f835def9349abb5af26a8db0d4ab90b5cd5ceb3`; M7 SHA `4f108d2c9cff31db47c40350a25ce4f1532ab2e6`.
- M7 7.2.2 cubre apertura por estado, no unir señales y relé conmutador; se precisarán tipos de señal, ubicaciones documentales y salida UNLOCK de alarma postventa.
- M2 2.4 presenta BCM como «fuente ideal de señales de seguros»; se corregirá la generalización. M7 7.5 ampliará criterios de relé/fusible, BCM y Push Start.
- Se excluyen pruebas de corte exploratorias, aplicar señales a cables desconocidos, probar CDI con motor en marcha, desconectar sensores/forzar pestillos y usar colores/pines sin OEM.
- Próximo paso: implementar aclaraciones acotadas, comparar backups y ejecutar QA completo.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — implementación lote 8 M2/M7 (2026-12-05)
- HEAD de inicio de implementación: `c2a97e2175a12dcd093a3b04ce6d545c79fe134f`; rama `redesign/manual-ux-2026-11-30`; `main` protegida.
- Backups exactos M2 `4f835def9349abb5af26a8db0d4ab90b5cd5ceb3` y M7 `4f108d2c9cff31db47c40350a25ce4f1532ab2e6`.
- M2 2.4 corrige la afirmación de BCM como «fuente ideal».
- M7 7.2.2 añade tipos de señal, ubicaciones documentales no universales y salida UNLOCK dedicada para alarmas postventa.
- M7 7.5 amplía criterio de relé de mando, fusibles/relés compartidos, diferencia entre señal BCM y alimentación del módulo, y variantes Push Start.
- Cambios limitados a documentación y precauciones; no se incluyen instrucciones exploratorias ni asignaciones de pines/colores.
- Blobs funcionales: M2 `114b1b08eaabbf52754737103224598bab58ec37`; M7 `d1b7ef798978879a17c8c863e2d85d8d0c896bfc`.
- **Estado:** Code Review y QA pendientes; no cerrar el lote hasta comparación contra ambos respaldos y pruebas.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — cierre lote 8 (2026-12-05)
- HEAD funcional `130e6fd37fa5860778535e197dd990ac0ad96f0e`; rama `redesign/manual-ux-2026-11-30`; `main` protegida.
- M2/M7 respaldados antes de editar; Code Review favorable.
- HTML5 0 errores/0 warnings, 154 info; CSS 0 errores; visual 136/136 PASS, 0 incidencias; navegación/teclado PASS; axe 26 escaneos, 0 violaciones/0 críticos-serios. Incomplete en M2/M7 y otros módulos; REVIEW global.
- Pages build SUCCESS. Lote 8 COMPLETADO.

## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — inicio lote 9 Parte VI (2026-12-05)
- M9 cubre 6.5.6; M4 cubre 6.6; M7 cubre 6.7; M7/M2 cubren 6.9/6.10.
- Omisión confirmada 6.8: la entrada IGN del GPS debe ser independiente del circuito de bloqueo y no interrumpirse cuando se active.
- La cifra de fusible 10 A o superior no se copiará sin validar equipo y conductor.
- Próximo paso: backup M7 y aclaración 7.2.1/7.2.3.

 
## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — implementación lote 9 M7 (2026-12-05)
- HEAD de inicio: `386088ef9329784d29f9c4c5e2d835aef22c6bcd`; rama `redesign/manual-ux-2026-11-30`; `main` protegida.
- Auditoría M7: 7.2.1 (líneas 199–202) carecía de criterio explícito para dimensionar fusible según GPS/conductor; 7.2.3 (323–361) no separaba la entrada IGN del GPS del circuito interrumpido por el bloqueo.
- Backup exacto M7 creado antes de editar: blob `d1b7ef798978879a17c8c863e2d85d8d0c896bfc`, coincide con SHA de M7 en HEAD de inicio.
- Cambios acotados: 7.2.1 especifica fusible según fabricante/equipo y capacidad del conductor, sin valor universal; 7.2.3 separa la referencia IGN del GPS del tramo interrumpido y evita que el bloqueo suprima esa señal.
- **Estado:** cambios preparados; comparación post-edición, Code Review y QA pendientes. No cerrar lote hasta resultados.

 
## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — addendum lote 9, ubicación IGN (2026-12-05)
- Revisión directa del texto completo de Parte VI 6.8 encontró una omisión adicional: ubicaciones orientativas (tablero/odómetro, posapié, fusilera interna y arnés de infoentretenimiento) no presentes en M7.
- Se añade solo como lista de referencias no universales, condicionada a diagrama OEM y configuración exacta; sin procedimientos de desmontaje ni pruebas adicionales.
- Backup M7 exacto previo a esta ampliación: blob `48386a484baf2c82f9b4015d03371945ea77b7a7`; HEAD de base `517dc0e93970afcbbbdcfa08ba057e3cc660ebad`.
- La primera suite de QA del commit anterior continúa ejecutándose; se repetirá tras esta ampliación.

 
## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — cierre lote 9 M7 (2026-12-05)
- HEAD funcional final del lote: `4c01551198939f8a82161fdee448ca3f83666c5a`; rama `redesign/manual-ux-2026-11-30`; `main` permanece en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`, sin cambios.
- Commits de lote: `517dc0e93970afcbbbdcfa08ba057e3cc660ebad` y `4c01551198939f8a82161fdee448ca3f83666c5a`.
- Backups exactos: `d1b7ef798978879a17c8c863e2d85d8d0c896bfc` (antes del lote) y `48386a484baf2c82f9b4015d03371945ea77b7a7` (antes del addendum).
- Diff M7 limitado a tres párrafos en 7.2.1/7.2.3; Code Review favorable.
- HTML5 run `47457787409`: 0 errores/0 warnings, 154 informativos; CSS 0 errores.
- Responsive run `47457787462`: 136/136 PASS, 0 incidencias; navegación/teclado 200/200 PASS.
- Axe: 26 escaneos, 0 violaciones/0 críticos-serios; REVIEW por 7 incomplete en M2/M7/M8/M10/M12. Pages run `47457786533` SUCCESS.
- **Lote 9 COMPLETADO** para implementación y QA automatizado. Beta física y lector de pantalla permanecen pendientes en la lista Beta.
- Próximo: auditoría de bloques de fuente todavía no cotejados en Partes I–IV; mantener intactos los procedimientos restringidos y no repetir auditorías ya cerradas.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — inicio lote 10, Parte I / unidades obsoletas (2026-12-05)
- HEAD auditado: a6e78b40a311dec379b512660ae2dff0f10a0132; rama redesign/manual-ux-2026-11-30; main protegida en 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 y fuera del alcance.
- Normas de desarrollo y repositorio revisadas; README real del proyecto es README.txt (no existe README.md).
- Fuente: documentos/fuentes/Manual Borrador_parte I.docx, Parte I §II.1.1–1.2. Destino: M2 «Unidades Descontinuadas».
- Hallazgo: falta el protocolo de reporte a Central de Monitoreo y superior y reemplazo de unidad descontinuada ante fallas de comunicación, reinicios constantes o daños físicos.
- M1/M2 fueron cotejados para evitar duplicar presaberes, glosario, consulta de ubicación, modelos, funciones y pines. La expresión fuente «Pooling» se conserva como ambigua, sin reinterpretación.
- Backup exacto M2 previo a edición: blob 114b1b08eaabbf52754737103224598bab58ec37, coincide con SHA de M2 en HEAD.
- Auditoría y plan lote 10 creados. Producción sin cambios en el commit de inicio.
- Próximo paso: implementar el único párrafo faltante en M2, comparar backup, Code Review y ejecutar QA completo.

 
## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — implementación lote 10 M2 (2026-12-05)
- Commit de auditoría/inicio: cf0993408aada94d9f4cc531b3e8b3a6b2e2531d.
- Backup exacto previo M2: blob 114b1b08eaabbf52754737103224598bab58ec37.
- Se inserta un único párrafo bajo «Unidades Descontinuadas» con el criterio de reemplazo por modelo vigente y reporte a Central de Monitoreo/superior, limitado a los síntomas descritos en Parte I §II.1.2.
- No se modifican tablas, pines, modelos, imágenes ni otros procedimientos.
- Estado: implementación preparada; comparación post-cambio, Code Review y QA pendientes.

 
## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — cierre lote 10 M2 (2026-12-05)
- HEAD funcional validado: beef7a4d78320f7575867fd905f1efbc710df0fb; rama redesign/manual-ux-2026-11-30.
- Backup M2 preedición: 114b1b08eaabbf52754737103224598bab58ec37. Comparación: una inserción en «Unidades Descontinuadas», cero eliminaciones; Code Review favorable.
- HTML5 run 47459474065 SUCCESS: 154 informativos, 0 errores, 0 warnings. CSS tinycss2 0 errores.
- Responsive run 47459474102 SUCCESS: 136 ejecuciones, 0 incidencias. Navegación/teclado 200/200 PASS. Axe 26 escaneos, 0 violaciones/0 críticas-serias; 7 incomplete en M2/M7/M8/M10/M12, sin afirmar certificación WCAG.
- Pages run 47459472964 SUCCESS (build/report/deploy); https://infogpstech.github.io/Manual/.
- main permanece 9371492ebe968f9b4f6913d1d6f5e319c5e063e9.
- Lote 10 COMPLETADO. Beta físico y lector de pantalla siguen pendientes en Pruebas_Beta_Manual.md.
- Próximo: cotejo de bloques aún no auditados en Partes I–IV, sin duplicar auditorías cerradas ni importar procedimientos que requieran validación OEM.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — inicio lote 11, Parte II / funciones eléctricas M3 (2026-12-05)
- HEAD auditado: c37185db57c9ca62871eca17ce41908f11708ecf; rama redesign/manual-ux-2026-11-30; main permanece protegida.
- Fuente: Parte II §7–8 y láminas 27–28. Destino: M3 «VI. Aspectos y funcionalidades».
- Hallazgo: las ilustraciones ya están presentes, pero falta la instrucción de comunicar anomalías de funciones eléctricas al cliente, superior o encargado y registrarlas en la OT.
- Backup M3 previo a edición: 31a34c1272da78ceb85c32c813a76628cc1856f4, coincide con M3 en HEAD auditado (SHA 31a34c1272da78ceb85c32c813a76628cc1856f4).
- Auditoría y plan lote 11 creados. No hay cambios de producción en el commit de inicio.
- Próximo: insertar un párrafo acotado, comparar backup, Code Review y ejecutar QA automatizado completo.

 
## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — implementación lote 11 M3 (2026-12-05)
- Commit de auditoría/inicio: 5965466d42f977f2645b0ebcc77f7666b5f0d4f0.
- Backup exacto M3 previo: 31a34c1272da78ceb85c32c813a76628cc1856f4.
- Se añade un solo párrafo en «VI. Aspectos y funcionalidades» indicando revisar las funciones disponibles, comunicar anomalías al cliente/superior/encargado y registrarlas en la OT.
- No se modifican imágenes, listas de funciones, otros apartados, CSS ni scripts.
- Estado: implementación preparada; comparación post-cambio, Code Review y QA pendientes.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — inicio lote 12, Parte III / distribución de arnés M4 (2026-12-05)
- HEAD auditado: fc28b9825fc237d86633e3ac636871aadf215ead; rama redesign/manual-ux-2026-11-30; main protegida e intacta.
- Fuente: Parte III §2.2–2.3. Destino: M4, tendido/distribución del arnés.
- Hallazgo: falta la nota de planificación para evitar concentrar unidad GPS, alimentación, conexiones, relé y botón de pánico en un único punto.
- Backup exacto M4: 384074acaf23c57fd5f9e322203ec141c1005c9f, coincide con SHA auditado 384074acaf23c57fd5f9e322203ec141c1005c9f.
- Auditoría y plan de lote 12 creados; no hay cambios productivos en el commit de inicio.
- Próximo: implementar una nota breve sin instrucciones de ocultamiento encubierto ni ubicaciones concretas; comparar backup, Code Review y QA.

 
## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — cierre lote 11 M3 (2026-12-05)
- Commit funcional probado: fc28b9825fc237d86633e3ac636871aadf215ead; HEAD documental posterior: 8d19ac4842473441254fcbdce17bf28eb05f76a6.
- Backup M3: 31a34c1272da78ceb85c32c813a76628cc1856f4. Comparación: 1 inserción, 0 eliminaciones. Code Review favorable.
- HTML5 run 47465902325 SUCCESS: 154 informativos, 0 errores/0 warnings; CSS 0 errores.
- Responsive run 47465902294 SUCCESS: 136 ejecuciones, 0 incidencias. Navegación/teclado 200/200 PASS. Axe 26 escaneos, 0 violaciones/0 críticas-serias; REVIEW por incomplete.
- Pages run 47465902155 SUCCESS.
- Lote 11 COMPLETADO. main protegida e intacta.
- Lote 12 ya iniciado: Parte III §2.2–2.3, M4 distribución del arnés; backup exacto M4 384074acaf23c57fd5f9e322203ec141c1005c9f; auditoría/plan en commit 8d19ac4.

 
## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — implementación lote 12 M4 (2026-12-05)
- Commit de auditoría/inicio: 8d19ac4842473441254fcbdce17bf28eb05f76a6.
- Backup exacto M4 previo: 384074acaf23c57fd5f9e322203ec141c1005c9f.
- Se añade una nota en «Distribución, tendido y protección del cableado» para evitar concentrar unidad GPS, puntos de alimentación, conexiones, relé y botón de pánico en una sola zona o detrás de un mismo panel.
- El texto no especifica ubicaciones concretas ni instrucciones de ocultamiento; condiciona la distribución al diseño del vehículo y al mantenimiento.
- Estado: implementación preparada; comparación post-cambio, Code Review y QA pendientes.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — cierre lote 12 M4 (2026-12-05)
- HEAD validado de implementación: `76a2794f8eb59c0cde4857be346121228395492b`; rama `redesign/manual-ux-2026-11-30`.
- Backup exacto M4 previo: `384074acaf23c57fd5f9e322203ec141c1005c9f`; SHA final M4: `8d7e203433fe7ce2d42fe3e2d50f6b3676fb2346`.
- Comparación: una inserción, cero eliminaciones. Code Review favorable.
- QA run HTML5 `47466752395`: 154 informativos, 0 errores/0 warnings; CSS tinycss2 0 errores.
- QA run Chromium `47466752465`: responsive 136/136 PASS; navegación/teclado 200/200 PASS; axe 26 escaneos, 0 violaciones/0 críticas-serias, REVIEW por incomplete.
- Artefactos grandes no descargados; se revisaron logs y metadatos para limitar RAM. No se ejecutó Pages en este commit. Beta física y lector de pantalla siguen pendientes.
- Lote 12 COMPLETADO para implementación, comparación, Code Review y QA automatizado.
- Próximo: cotejo textual de bloques no auditados de Partes I–IV, sin repetir auditorías cerradas ni inferir procedimientos no respaldados.

## MAN-CP-MAN-DEV-RESOURCE-EFFICIENCY-001 — norma de uso eficiente de memoria (2026-12-05)
- Se añade una sección a `Normas_repositorio.md` con límites operativos para lecturas, descargas, concurrencia, procesamiento de artefactos y presentación de resultados.
- Se mantiene como requisito que ninguna prueba se omita y que no se alteren workflows/artefactos sin auditoría previa.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — inicio lote 13 M2 (2026-12-05)
- HEAD de inicio: `3bca3c76f50824840919a921fd4bec7e644f90bc`; rama `redesign/manual-ux-2026-11-30`; `main` permanece fuera del alcance.
- Fuente: Parte IV §5.5, ubicaciones del botón de pánico. Destino: M2 §2.3.1.
- Hallazgo: M2 solo presenta «debajo del volante»; faltan tres alternativas de la fuente (tapa/panel desmontable, base/lateral del asiento, consola central/apoyabrazos).
- Auditoría y plan creados en este commit. Sin cambios productivos.
- Próximo: crear backup exacto de M2, insertar solo las tres alternativas y ejecutar comparación, Code Review y QA.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — resultado lote 13, Parte IV §5.5 (2026-12-05)
- La lectura ampliada de M2 §2.3.1 (líneas 292–344) confirmó las cuatro ubicaciones de botón de pánico ya descritas por Parte IV §5.5.
- El hallazgo inicial fue un falso positivo por inspección parcial de dos listas separadas por imágenes. No se modificó producción, no se creó backup ni se ejecutaron pruebas de implementación.
- Lote 13 cerrado como CONTENIDO YA CUBIERTO. Continuar cotejo de otros bloques no auditados de Partes I–IV.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — inicio lote 14 M4 (2026-12-05)
- HEAD de inicio: `7580d0af7f35c86013b177b25a753b4a42a254b3`; rama `redesign/manual-ux-2026-11-30`; `main` fuera del alcance.
- Fuente: Parte III §2.5 «Elección de Cables y Terminales». Destino: M4 4.1.
- Hallazgo: falta el criterio general de dimensionamiento del calibre según corriente y aislamiento adecuado. M4 4.3 y M5 ya cubren compatibilidad de terminal/herramienta.
- Los calibres 16/22 y color café de la fuente no se universalizan sin datos técnicos de carga, longitud, aislamiento y variante.
- Auditoría y plan creados en este commit; sin cambios productivos.
- Próximo: crear backup exacto M4, insertar párrafo general y ejecutar comparación, Code Review y QA.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — implementación lote 14 M4 (2026-12-05)
- Commit de auditoría/inicio: `bbfc80f15457884baf0ab9b2c685583437e5b52a`.
- Backup exacto previo M4: blob `8d7e203433fe7ce2d42fe3e2d50f6b3676fb2346`, igual al SHA auditado.
- Se inserta en 4.1 un subtítulo y un párrafo: selección del calibre según corriente requerida/especificaciones y aislamiento adecuado; no sustituir por conductor de menor capacidad.
- No se incluyen calibres 16/22 ni color café por falta de validación técnica universal.
- Diff preparado: dos líneas añadidas, cero eliminadas. Code Review y QA pendientes.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — cierre lote 15, Parte IV (2026-12-05)
- Se revisaron las asignaciones específicas de relé de Parte IV §5.3 y las instrucciones de identificación/corte de §6.2–6.5.
- No se migran asignaciones de cables blanco/café a pines 85/30 ni procedimientos de corte/prueba por falta de identificación suficiente del equipo, arnés, relé y diagrama OEM; M7 mantiene el criterio de validación documental y métodos no invasivos autorizados.
- §6.5 Smart Key está cubierto conceptualmente en M7 con validación según arquitectura.
- Lote 15 cerrado como exclusión técnica documentada; sin cambios productivos ni QA de implementación.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — cierre lote 14 M4 (2026-12-05)
- Commit funcional: `fc6331279df9ec38c256820d803b45f654e0e8df`; backup M4 `8d7e203433fe7ce2d42fe3e2d50f6b3676fb2346`.
- Diff: dos líneas añadidas, cero eliminadas. Code Review favorable.
- QA HTML5 run `47483809354`: 154 informativos, 0 errores/0 warnings; JS 3/3; CSS 0 errores.
- QA Chromium run `47483809369`: responsive 136/136 PASS, 0 incidencias; navegación/teclado 200/200 PASS; axe 26 escaneos, 0 violaciones/0 críticas-serias, REVIEW por incomplete.
- Pages no ejecutado en este commit. Lote 14 COMPLETADO para implementación, comparación, Code Review y QA automatizado.
- Lote 15 auditó Parte IV §5.3 y §6.2–6.5; exclusiones técnicas registradas, sin cambios productivos.
- Próximo: continuar cotejo de los bloques fuente restantes y cerrar la migración prioritaria sin introducir conexiones/cortes no validados.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — hito Partes I–IV y siguiente fase (2026-12-05)
- Lotes 1–15: bloques revisados de Partes I–IV cubiertos, completados o excluidos por falta de validación técnica; no reabrir lotes cerrados.
- Parte IV §5.5 en M2 ya contiene las cuatro ubicaciones; lote 13 cerrado sin cambio.
- Parte III §2.5 en M4 actualizado y QA cerrado en lote 14.
- Parte IV §5.3/§6.2–6.5 exclusiones de conexiones/pasos de corte no validados registradas en lote 15.
- Próxima fase: continuar cotejo de Partes V–VII y medios, reutilizando auditorías existentes y evitando descargas masivas.


## MAN-CP-MAN-UX-ACCORDION-AUTONEXT-001 — inicio de fase 5 (2026-12-05)
- HEAD de inicio: `e8c903023671374a07e01e852f340e03ebdd8839`.
- `main.js` SHA `86320c08cb439c053dff8c8008c7a2b435e1d559`: toggles manuales, sin avance automático.
- `navigation.js` SHA `fab8baeb9a876f85f33ad8676973b6a1bedcfcbf`: TOC, hash, historial y foco; conservar.
- CSS SHA `92ea3ae1f91dc11f5332fb890a6c32c83a61618d`: paneles con overflow visible y scroll de documento.
- Conteo verificado: 64 acordeones en M1–M12, 64 paneles adyacentes, 0 anidados.
- Próximo: implementar avance automático solo tras intención de desplazamiento descendente del usuario y al aproximarse al final del panel activo; no abrir al hacer clic ni durante navegación hash programática.
- Preservar ARIA, teclado, hash/historial, panel lateral, apertura/cierre manual y posibilidad de dejar paneles anteriores abiertos. QA de navegación deberá comprobar todos los casos antes de cerrar.


## MAN-CP-MAN-UX-ACCORDION-AUTONEXT-001 — implementación (2026-12-05)
- HEAD auditado: 1797a57c5dae64f4ef1c8e282e0bdb907ddd638f.
- Backups exactos: main.js 86320c08cb439c053dff8c8008c7a2b435e1d559; navigation-manual.cjs ef486ce9b2154f17c2c8f1bf0814e9a63753173f.
- Main.js nuevo blob 581d395838f54f126907b8beee23ee1f98d5afe1; QA script nuevo blob 16575dedbcba958de622195913b01f3a254f74bc.
- Lógica preparada: autoavance por scroll descendente explícito, umbral cerca del final, sin apertura prematura, sin cascada, conserva panel anterior/foco/hash/history/ARIA y manual toggle.
- Pruebas añadidas a navigation-manual.cjs: no apertura al click, avance al final, foco/hash, no cascada, scroll ascendente, cierre manual, hash programático y PageDown.
- Próximo: commit de implementación con checkpoint, Code Review y QA completo.


## MAN-CP-MAN-UX-ACCORDION-AUTONEXT-001 — corrección de hash (2026-12-05)
- Primera QA run 47485332914: job de navegación falló en el caso de autoavance tras hash directo; el timeout ocurrió en la espera del segundo panel.
- Causa: IDs tema-mN-X creados de forma asíncrona por navigation.js después de la primera sincronización de main.js.
- Fix: segunda llamada requestAnimationFrame(activateFromHash) tras DOMContentLoaded. navigation.js permanece sin cambios.
- Backup main.js previo: 581d395838f54f126907b8beee23ee1f98d5afe1; nuevo blob: e983d990f11afa7cbe75bfa4bbb6f64e5bc88c55.
- Próximo: commit con checkpoint y repetir los tres jobs QA; revisar cualquier nuevo fallo.


## MAN-CP-MAN-UX-ACCORDION-AUTONEXT-001 — cierre de fase 5 (2026-12-05)
- Commit de implementación: 8e444a9d1c9f1459f81c0d9532044a19bca98e31; corrección de hash: 4c8484958c338dd66a895e7657965647e4232a17.
- Code Review favorable. main.js original respaldado (86320c08cb439c053dff8c8008c7a2b435e1d559); backup previo al fix 581d395838f54f126907b8beee23ee1f98d5afe1. navigation-manual.cjs respaldado (ef486ce9b2154f17c2c8f1bf0814e9a63753173f).
- QA final: HTML5 154 informativos/0 errores; JS syntax PASS; CSS 0 errores; navegación 213/213; responsive 136/136, 0 incidencias; axe 26 escaneos, 0 violaciones/0 críticas-serias, REVIEW por incomplete.
- Primera falla de hash directo corregida mediante sincronización RAF después de IDs dinámicos; navigation.js/CSS sin cambios.
- Tarea MAN-UX-ACCORDION-AUTONEXT-001 COMPLETADA. Pages no ejecutado.
- **Siguiente tarea:** auditoría/mantenimiento de checkpoint.md según Plan_checkpoint.md y límites normativos de retención; conservar el histórico sin duplicados y mantener checkpoint compacto.
