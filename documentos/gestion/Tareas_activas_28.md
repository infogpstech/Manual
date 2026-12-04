# Tareas activas — continuación 28

Repositorio: infogpstech/Manual  
Rama: redesign/manual-ux-2026-11-30  
Base protegida: main (NO MODIFICAR).  
Fecha: 2026-12-03.

## MAN-SOURCE-MIGRATION-NO-PDF-003 — extracción e integración completa de PDF/DOCX
- **Estado:** AUDITORÍA COMPLETADA; implementación pendiente.
- **Prioridad:** alta.
- **Objetivo:** retirar los visores PDF y trasladar el contenido textual y visual de los documentos fuente al manual web. No insertar PDF ni dejar al usuario dependiendo de un visor externo.
- **Fuentes inventariadas:** GPS Tracker ST DOCX/PDF; Dashcam JC371 v2 DOCX/PDF; Manual Borrador PDF y siete DOCX (partes I–VII).
- **Auditoría:** `documentos/gestion/Auditoria_MAN-SOURCE-MIGRATION-NO-PDF-003.md`.
- **Plan:** `documentos/gestion/Plan_MAN-SOURCE-MIGRATION-NO-PDF-003.md`.
- **Hallazgo principal:** M11 tiene dos iframes PDF en la sección 11.4 y enlaces directos al PDF. Deben sustituirse por imágenes estáticas fieles extraídas y texto/leyendas HTML.
- **ST-907:** PDF de 2 páginas; DOCX contiene cuatro medios. Comparar página por página y elegir medios de mayor fidelidad, sin duplicar figuras.
- **Dashcam:** DOCX de 14 KB extraídos, 34 medios y PDF de 15 páginas. Crear M12 e integrar descripción, LED, componentes, advertencias, preparación, diagrama, instalación, cámaras adicionales, pruebas, operación y registro SIM/IMEI. Cada imagen debe acompañar su apartado.
- **Restricciones:** no incluir SOS ni relé remoto como parte del servicio; OBD2 no es estándar; no resolver por suposición la ubicación inferior central vs superior central detrás del retrovisor; no generalizar instrucciones dependientes del vehículo/modelo.
- **Dependencias:** confirmar hashes de extracción; respaldar HTML/JS/CSS antes de modificar; validar navegación global y QA de M1–M12.
- **Siguiente paso:** Fase 1, retirar los dos visores PDF de M11 y reemplazarlos por imágenes extraídas. Luego iniciar M12 JC371.
- **Criterio de cierre:** ningún visor PDF en módulos; cobertura de texto/tablas/medios confirmada; responsive, navegación, teclado, axe y Pages PASS.

## MAN-WORD-MIGRATION-002 — migración editorial de siete DOCX
- **Estado:** EN EJECUCIÓN.
- **Continuidad:** seguir desde lote 2D (M5 desarmadores/clips), QA pendiente según el registro anterior. Continuar con omisiones confirmadas y revisar todas las partes I–VII; no dar por terminada la tarea por incorporar M12.


### MAN-SOURCE-MIGRATION-NO-PDF-003 — ejecución Fase 1 ST-907
- Respaldos previos no versionados: M11 13566faa6e701cbfa9fecb7ab30ec70cc4df72c8; CSS 99788fea72e9067ce708c8088a628803e5f4d42d; workflow f899f8460655a364c0e97e17001445368e15c931.
- Se incorpora scripts/integrar_st907_sin_pdf.py al workflow para producir dos WebP y reemplazar los visores PDF. El integrador actualiza checkpoint, changelog, tareas y Beta.
- Estado: ejecución Actions pendiente; no marcar implementado hasta verificar el commit generado.


### MAN-SOURCE-EXTRACTOR-CSS-SELECTORS-001 — bloqueo y corrección
- **Estado:** corrección aplicada; rerun pendiente.
- Run 47208595031: extracción documental PASS (645 filas de medios, 524 únicos, 97 duplicados reutilizados, 0 errores); falla integrador M3 por selector base + override móvil contado como duplicado.
- Auditoría: documentos/gestion/Auditoria_MAN-SOURCE-EXTRACTOR-CSS-SELECTORS-001.md.
- Integrador respaldado: blob 4c5921ef2f61a2250dfcf77925a891fc3fa5f700.
- Corrección: aceptar solo los dos contextos conocidos (regla base y @media) o cero; bloquear cualquier otro conteo. Se mantienen comparaciones inversas y controles restantes.
- Pendiente: repetir Actions y verificar que llegue al paso de reemplazo PDF ST-907.


### MAN-MODULE-JC371-001 — dependencias de navegación y QA
- Auditoría MAN-MODULE-JC371-NAV-001 completada.
- M12 requiere modificar navegación.js (TOC y paginación), los tres scripts QA, README.txt y Pruebas_Beta_Manual.md; no basta con crear modulo12.html.
- M11 QA debe validar dos imágenes estáticas y cero visor/enlace PDF.
- La ubicación final de montaje JC371 permanece sin confirmar; no bloqueará la integración de los apartados no ambiguos.


### MAN-SOURCE-FORM-SEMANTIC-001 — bloqueo y corrección del formulario M3
- **Estado:** corrección aplicada; rerun pendiente.
- Run 47208977504: extracción y M3 infografías previas PASS; falla por auditoría semántica de contenedor del formulario.
- Hallazgo: HTML usa img-container img-formulario-orden, pero el integrador solo aceptaba img-formato-orden-trabajo y cerraba el contenedor en divs anidados.
- Integrador respaldado: blob 501033d531ef4a4e945fde45db232fd0c8377f7a.
- Corrección: reconocer ambas clases válidas, rastrear pila de divs y aceptar regla CSS equivalente; mantener las validaciones restantes.
- Pendiente: repetir Actions y verificar siguiente etapa.


### MAN-SOURCE-ST907-INTEGRATOR-SYNTAX-001 — corrección de integrador
- **Estado:** corrección local validada; rerun pendiente.
- Run 47209367815: extracción, M3 integradores y auditoría candidata Word→HTML PASS; falla únicamente el script ST-907 por SyntaxError unmatched }.
- Respaldo: blob bb71449ca034c3775f1116fa253d59fa6f209a64.
- Script reescrito; py_compile y fixture idempotente PASS, dos imágenes estáticas y cero iframes/enlaces PDF en M11.
- Pendiente: rerun completo y confirmar commit generado por Actions.


### MAN-SOURCE-MIGRATION-NO-PDF-003 — Fase 1 ST-907
- Estado: implementación aplicada; QA pendiente.
- M11 §11.4 usa imágenes estáticas de unidad/arnés y orden de trabajo; se eliminan los enlaces PDF de la interfaz. El PDF fuente permanece en documentos/fuentes.
- Respaldos previos: M11 13566faa6e701cbfa9fecb7ab30ec70cc4df72c8; CSS 99788fea72e9067ce708c8088a628803e5f4d42d.
- Pendiente: Code Review, responsive, navegación, axe, carga de imágenes y Beta.


### MAN-SOURCE-QA-M11-IMAGES-001 — pruebas adaptadas a M11 sin PDF
- **Estado:** cambio de aserción aplicado; ejecución QA pendiente.
- El test visual deja de esperar iframes PDF y comprueba dos imágenes WebP cargadas, alt no vacío y cero iframe/embed/object/enlaces PDF.
- Respaldo QA: f7305209a119a5a9ceb3c783b3202876b5393633.
- Run extracción 47209809935: SUCCESS; commit M11 120b45d392c19018f48e4bd6d6eebcb80867b0d5.
- Pendiente: workflow QA visual, navegación y accesibilidad.


### MAN-MODULE-JC371-001 — QA M12
- Navegación/teclado ampliados a 12 módulos (91a73c192e831473927ccb0368041d858a20a07d).
- axe-core ampliado a M1–M12 (7daeb6a15fb45f56ca2d63ae11bea2fea5760bbd).
- Pendiente: ejecutar suites contra M12, validar rutas/paginación y revisar resultados.


### MAN-MODULE-JC371-001 — integración y QA M12, iteración 2
- Corrección del SyntaxError del integrador: 6dc20aa9fc8570b4251900dba1dd28142c7522a0.
- QA visual M12 añadido: 7c74ddba9e63f5d52356852338060c590b0561ab.
- QA navegación/teclado y axe-core actualizados a 12 módulos.
- Pendiente: confirmar ejecución del integrador, imágenes resultantes, Code Review y suites completas.


### MAN-MODULE-JC371-001 — iteración CRC
- Run 47212739693: extracción y mapa PASS; integrador M12 bloqueado por CRC histórico de un miembro DOCX (`word/media/image13.png`).
- Se aplica el mismo bypass CRC ya usado por los extractores del proyecto: 8de6a6482f75f0529912a591cee040ca9bfa4fdb.
- Pendiente rerun completo, revisión de imágenes, QA y Code Review.


### MAN-MODULE-JC371-001 — M12 integrado
- Estado: implementación generada desde DOCX; QA pendiente.
- Texto, tablas e imágenes se trasladan en contexto; 29 referencias visuales, 28 medios WebP únicos.
- Auditoría: documentos/gestion/Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md.
- Ubicación de montaje pendiente de validación; OBD2 opcional; SOS/relé remoto excluidos.


### MAN-MODULE-JC371-001 — M12 integrado
- Estado: M12 publicado en rama de trabajo; QA pendiente.
- Commit de integración: e38b32e6885b1dbed83776c162bc0bd53bf58937. Módulo: 18 secciones, 223 bloques Word, 29 referencias de imagen y 28 WebP únicas.
- Commit de restricciones visibles: 6311e6c30f02f58a860210ce4c69627423bee788.
- Sin visor ni referencia PDF en M12. Ubicación de montaje no definitiva; OBD2 opcional; SOS/relé remoto excluidos.
- Pendiente: QA responsive, navegación, axe, revisión de paridad PDF/DOCX y Code Review.


### MAN-SOURCE-MIGRATION-NO-PDF-003 — paridad PDF/DOCX JC371
- Se cotejaron los textos extraídos de las 15 páginas PDF y el DOCX.
- Diferencia confirmada: cuatro párrafos de «Consideraciones finales» de la página 15 del PDF no están en el DOCX.
- Se añadieron al integrador para incorporarlos como HTML en M12; commit 8edc4441c9d1697b53b71a2c475b29f23212f3b0. Rerun pendiente.


### MAN-MODULE-JC371-001 — M12 regenerado con PDF/DOCX
- Estado: integrado; QA final pendiente.
- M12 final incluye 18 secciones DOCX y el cierre recuperado de la página 15 PDF; 19 acordeones, 29 figuras y 28 WebP únicas, cero referencias PDF.
- Navegación/teclado y responsive: PASS en run 47213594601 para la versión previa; repetir en la versión final.
- Pendiente: axe-core, QA final y revisión visual de las 29 figuras.


### MAN-WORD-MIGRATION-002 — lote 2D, precisión de desarmadores
- Estado: cambio aplicado; QA pendiente.
- Se añadió el uso del desarmador plano para liberar seguros/grapas y realizar pequeñas palancas controladas cuando el diseño lo permita; se conserva la preferencia por herramientas plásticas.
- Fuente: Manual Borrador parte II, bloque «Destornilladores».
- Respaldo: blob `ed9aebc2a53a5b3c7d5c5d82a396e70929ccb864`. Commit: `257759a69a328db377a5c6a69feae823538f2bc7`.
- Siguiente: revisar la siguiente omisión confirmada de parte II y continuar el cotejo de partes I–VII.


### MAN-WORD-MIGRATION-002 — lote 2D, pelacables
- Estado: cambio aplicado; QA pendiente.
- Se añade que el desguarnizador conserva la integridad del conductor y reduce falsos contactos, calentamiento y fallas eléctricas futuras.
- Fuente: Manual Borrador parte II, bloque «Pela cable o desguarnizador».
- Respaldo: blob `749c63ea51b27784333566e71e6cc43a89204f7c`. Commit: `e926fd239c646fb3ef9aaa7d9f22ac9efa7651a5`.


### MAN-WORD-MIGRATION-002 — lote 2D, remachadora
- Estado: cambio aplicado; QA pendiente.
- Se detallan terminales de ojo/horquilla/pala, conectores rápidos y aplicaciones en alimentación, tierra, relés y fusibles.
- Fuente: Manual Borrador parte II, bloque «Remachadora».
- Respaldo: blob `1e6f7971e1d905df10f8f7f48d88d18093316fd9`. Commit: `b05d38daf921a19e040414758dedaf48cb776638`.


### MAN-WORD-MIGRATION-002 — lote 2D, materiales y preparación logística
- Estado: cambio aplicado; QA pendiente.
- Se completa «Otros materiales utilizados» en M5 con la lista de preparación logística de parte II. Relay y SOS quedan condicionados al servicio correspondiente.
- Fuente: Manual Borrador parte II, bloque «Preparación logística y materiales».
- Respaldo: blob `154d535c31da0f9dee2c3d5f577849211d8cdd96`. Commit: `33b5b6f4934d866e5b7f0d2790a3ea42fa3c9bad`.


### MAN-WORD-MIGRATION-002 — lote 2D, cúter
- Estado: cambio aplicado; QA pendiente.
- Se completan los usos del cúter para retirar aislamiento externo, cortar termocontraíble/cinchos, abrir fundas protectoras y preparar empalmes.
- Fuente: Manual Borrador parte II, bloque «Navaja o cutter». Respaldo M5: blob `5f888af34beceb0eb1885d3204c2d80dfee7db1d`.


### MAN-WORD-MIGRATION-002 — lote 2D, prevención de lesiones
- Estado: cambio aplicado; QA pendiente.
- Se añade advertencia de agarre firme y trayectoria alejada de manos para reducir lesiones por deslizamiento del desarmador.
- Fuente: Manual Borrador parte II, bloque «Destornilladores».
- Respaldo: blob `00c958030aae05b2b6df43bf8c516988c59196cc`. Commit: `8a32e92b24c45f1c388d150fa27bc88f1d9ad860`.


### MAN-WORD-MIGRATION-002 — lote 2D, seguridad con cúter
- Estado: cambio aplicado; QA pendiente.
- Se incorpora prevención explícita de lesiones por deslizamiento de la hoja: mantener la mano que sujeta el cable fuera de la trayectoria de corte.
- Fuente: Manual Borrador parte II, bloque «Navaja o cutter».
- Respaldo: blob `c4a2070172712985a973afc4d4cbbbc4f37ba214`. Commit: `ad3566478ab136d4f049b8617f196b9d9f05b78b`.


### MAN-WORD-MIGRATION-002 — lote 2D, criterio de crimpeado
- Se completa el criterio de selección de la cavidad: calibre del cable, tamaño del terminal y tipo de conector.
- Fuente: Manual Borrador parte II, bloque «Remachadora». Respaldo previo M5: blob `cd8b5f6979be2b1c30c09e7a17010226563938d7`.


### MAN-WORD-MIGRATION-002 — parte III, inspección de asientos
- Estado: cambio aplicado; QA pendiente.
- Se completa la inspección interior para revisar limpieza, desplazamiento de asientos y ajuste de respaldos, incluido el funcionamiento eléctrico cuando corresponda.
- Fuente: Manual Borrador parte III, bloque «Inspección de Tapizados y Alfombras».
- Respaldo previo M3: blob `6251c0ea484d978020e910c50a188d1a4a1f6dad`.


### MAN-WORD-MIGRATION-002 — parte III, preinstalación eléctrica
- Estado: cambio aplicado; QA pendiente.
- M4 ahora incluye verificación 12/24 V, conexión serie/paralelo de baterías, selección de relé, precauciones de batería y cables coaxiales/fibra óptica/airbags.
- Auditoría: documentos/gestion/Auditoria_MAN-WORD-MIGRATION-002-PARTE-III.md.
- Respaldo M4: blob `17b1f861273225155df4afdcb3198ffda3c06f71`.


### MAN-WORD-MIGRATION-002 — parte IV, relé de motocicletas
- Estado: integrador preparado; ejecución pendiente.
- Se extraerán dos figuras originales del DOCX parte IV y se añadirá la configuración de pulso negativo del kill switch con aislamiento por relé, limitada a modelos compatibles.
- Workflow: `extraccion-fuentes.yml`; script: `integrar_parte_iv_motocicletas.py`.


### MAN-WORD-MIGRATION-002 — parte IV, reintento de integración
- Run 47219243104 falló por push no fast-forward durante la integración M12; el integrador de motocicletas no alcanzó a ejecutarse.
- Corrección de idempotencia y rutas de medios en `d2c9c41092e7bc8805acd9104f1fd835eb990e82`.
- Se prepara nuevo run desde el HEAD actualizado para evitar concurrencia.


### MAN-WORD-MIGRATION-002 — parte IV, publicación verificada
- Run 47219645135 reportó SUCCESS, pero la comprobación del repositorio remoto no encontró M4 ni los medios; se detectó un problema de staging/publicación.
- Se añade limpieza de flags y `git add -f` explícito en `681592c278d38ebdf71768f413b2c161ee0e0abf`.
- Pendiente: repetir extracción y verificar `modulo4.html`, dos WebP y auditoría en el árbol remoto.


### MAN-WORD-MIGRATION-002 — parte IV, verificación final
- M12 confirmado en remoto con 29 figuras y contenido de PDF p.15.
- Parte IV motocicletas todavía no publicada: M4 remoto no contenía la sección ni los medios tras el run anterior.
- Integrador corregido con `git update-index` y `git add -f`; pendiente nuevo run y verificación de archivos remotos.


### MAN-WORD-MIGRATION-002 — parte IV, corrección final del integrador
- El run 47220635818 generó y staged M4 y dos imágenes, pero la condición del commit estaba invertida y no publicó los cambios.
- Se corrige la lógica: código 0 = sin cambios; código distinto de 0 = commit/push.
- Pendiente: repetir workflow y comprobar M4 + dos WebP + auditoría en GitHub.


### MAN-WORD-MIGRATION-002 — parte IV, control de concurrencia
- Se identifica carrera entre dos ejecuciones de extracción: 47220635818 publicó M11 mientras 47220980633 intentaba publicar M12.
- Se añade `concurrency` por rama a `extraccion-fuentes.yml` para serializar integraciones y evitar rechazos no fast-forward.
- Integrador M4 con `git add -f` y condición de commit corregida; publicación pendiente.


### MAN-SOURCE-MIGRATION-NO-PDF-003 — idempotencia ST-907
- Run 47221419910: M11 ya no contenía el bloque PDF, pero el script esperaba la coincidencia exacta de la figura y falló.
- Se corrige el script para reconocer las imágenes estáticas ya integradas y continuar si no quedan visores ni enlaces PDF.
- Pendiente: rerun completo y QA final.


### MAN-SOURCE-MIGRATION-NO-PDF-003 — rerun final
- Fix idempotente ST907: `05f50c832c8b920043f042c5894951b5b9c4579d`.
- Se fuerza trigger actualizando `.github/workflows/extraccion-fuentes.yml`; el siguiente run debe continuar a M12 y M4.


### MAN-WORD-MIGRATION-002 — parte IV, rerun desde HEAD actualizado
- El run 47221959607 fue rechazado al publicar M12 por avance previo de M11 (`f13c8544c95dfd45d17f979a7fd6da418a5e526e`).
- No quedan extracciones activas; nuevo run desde el HEAD actualizado, con concurrencia serializada y commit M4 corregido.


### MAN-WORD-MIGRATION-002 — parte IV, relé de motocicletas
- Estado: integración aplicada por workflow; QA pendiente.
- M4 incorpora el pulso negativo del kill switch, aislamiento mediante relé y dos figuras extraídas del DOCX.
- Auditoría y respaldo: Auditoria_MAN-WORD-MIGRATION-002-PARTE-IV-MOTO.md.


### MAN-SOURCE-MIGRATION-NO-PDF-004 — restaurar imágenes M11 canónicas
- Estado: corrección aplicada; QA responsive PASS (run 131, 390/1366 px).
- Se sustituyen referencias PNG con espacios por dos WebP canónicos, se elimina la figura duplicada y se corrige el cierre del bloque de alimentación.
- Causa: edición posterior de `modulo11.html` reintrodujo medios distintos a los validados por QA.


## MAN-SOURCE-EXTRACT-SEPARATION-001 — separación de texto e imágenes PDF/Word
- Estado: implementación/extracción PASS; QA responsive y navegación PASS; axe-core job SUCCESS con una violación moderada landmark-unique en M12 en corrección; Beta manual pendiente.
- Prioridad: crítica para la calidad de contenido; afecta al workflow de extracción y a los integradores M11/M12.
- Objetivo: extraer el texto como texto estructurado y las imágenes como recursos independientes. Prohibido exportar páginas completas como imágenes.
- Requisitos: OCR para PDF escaneados; diagramas/iconos/señalizaciones conservan su texto gráfico; orden de párrafos/tablas/figuras Word preservado; imagen en su contexto exacto; sin frases de procedencia/editoriales en el manual.
- Hallazgos: documentos/gestion/Auditoria_MAN-SOURCE-EXTRACT-SEPARATION-001.md.
- Plan: documentos/gestion/Plan_MAN-SOURCE-EXTRACT-SEPARATION-001.md.
- Archivos auditados: .github/workflows/extraccion-fuentes.yml, scripts/extraer_medios_fuentes.py, scripts/extraer_imagenes_fuentes_local.py, scripts/mapear_imagenes_docx.py, scripts/integrar_st907_sin_pdf.py, scripts/integrar_dashcam_jc371.py.
- Siguiente paso: corregir landmark-unique M12, repetir QA axe-core y continuar QA editorial del lote 2D; Beta física queda como validación post-despliegue.
- Criterio de cierre: cero páginas completas en medios publicados, texto seleccionable, imágenes independientes y contextualizadas, revisión visual y QA/Code Review PASS.


### MAN-SOURCE-EXTRACT-SEPARATION-001 — corrección de workflow
- Run 47224946160: fallo de validación YAML antes de crear jobs; causa localizada en saltos de línea literales en el workflow.
- Se corrige estructura de pasos y se deja una única secuencia de validación: py_compile, self-test y extracción local.
- Pendiente: Actions completo, inspección de artefactos y QA.


### MAN-SOURCE-MIGRATION-NO-PDF-003 — M11 con medios independientes
- Estado: implementación actualizada; QA pendiente.
- M11 usa image2.jpeg para unidad/arnés e image3.png para orden de trabajo; el texto permanece separado en HTML.


### MAN-SOURCE-EXTRACT-SEPARATION-001 — QA de M12
- M12 conserva los diagramas de la unidad JC371 como imágenes independientes del DOCX; se añaden alt descriptivos verificados para vistas frontal, superior, posterior y lateral.
- Run 77: workflow de extracción e integradores PASS; QA visual responsive, teclado y axe-core activado por cambio de M12.


- Limpieza normativa: se eliminó el respaldo temporal versionado de M4; futuras ejecuciones del integrador no lo recrean. Blob histórico de recuperación: 467ba52cd2b82c69da33bf44759d2c57128a0a59.


### MAN-SOURCE-EXTRACT-SEPARATION-001 — resultados de implementación
- Run 47228224304 PASS: extracción, self-test, mapa DOCX, integradores M3/M5/M7/M11/M12/M4 y artefactos.
- Cero páginas completas publicadas; 261 medios DOCX, 360 imágenes PDF, 131 páginas con texto nativo y una OCR.
- QA responsive 71/71 PASS; navegación/teclado PASS; axe-core pendiente en instalación Chromium.
- M11 dos WebP canónicos, sin duplicados; M12 29 referencias/28 imágenes únicas en orden DOCX.
- Code Review PASS; respaldo temporal M4 retirado y el integrador ya no lo recrea.


### MAN-WORD-MIGRATION-002 — lote 2D, orientación segura del cúter
- Estado: precisión editorial aplicada en M5.
- La instrucción ahora indica expresamente orientar la hoja en dirección opuesta al cuerpo y al cableado interno; se conserva el resto de medidas ya integradas.
- Fuente: Manual Borrador parte II, bloque «Navaja o cutter».
- Pendiente: continuar cotejo de las siguientes omisiones confirmadas y ejecutar QA automatizado del lote.


### MAN-WORD-MIGRATION-002 — cobertura del auditor Word→HTML M12
- Estado: corrección aplicada; ejecución pendiente.
- El auditor scripts/auditar_paridad_word_html.py amplía el recorrido de módulos M1–M11 a M1–M12 para incluir Dashcam JC371.
- Los estados heurísticos siguen requiriendo validación humana; no se copian automáticamente candidatos.
- Siguiente: ejecutar extracción/paridad, revisar candidatos confirmados de parte II y continuar partes I–VII.


### MAN-WORD-MIGRATION-002 — lote 2D, remachadora y fallas de crimpeado
- Estado: diferencia confirmada e integrada en M5.
- Se incorporan las consecuencias descritas en parte II: falsos contactos, sobrecalentamiento, caídas de voltaje, fallas intermitentes y desconexión por vibración.
- Se precisa que el aislamiento de la conexión protege frente a humedad, vibración y corrosión.
- Fuente: Manual Borrador parte II, párrafos 138–148. QA pendiente.


### MAN-WORD-MIGRATION-002 — lote 2D, mapa de pines GV300
- Estado: omisión confirmada e integrada en M2.
- Se completan los pines 4, 5, 7, 12, 15 y 16 conforme a la tabla 2 de parte I: RXD, TXD, OUT3, IN1 (marcado sin uso), AD1/IN3 y AD2.
- Se incorpora nota de configuración, verificación de revisión y aislamiento individual de conductores no utilizados.
- Pendiente: validar visualización, exactitud de colores/pines contra la etiqueta del equipo y QA automatizado.


### MAN-WORD-MIGRATION-002 — cotejo de paridad partes I y VII
- Estado: revisión focalizada completada; no se añaden duplicados donde el contenido ya está cubierto.
- Parte I: se confirma e integra en M2 el mapa completo de pines adicionales GV300 (4, 5, 7, 12, 15 y 16); los otros candidatos del reporte están cubiertos o parafraseados en sus módulos.
- Parte VII: los candidatos de consumo acumulado, comparación de consumo parasitario y tensión de batería están presentes en M8 y cotejados con las tablas fuente.
- Partes III–VI: el informe de paridad no genera candidatos; queda pendiente revisión editorial/Beta más amplia.
- QA automatizado de M2 pendiente de cierre.


### MAN-SOURCE-EXTRACT-SEPARATION-001 — M12, etiquetas de regiones de tabla
- Estado: corrección directa del HTML aplicada; validación axe pendiente.
- Se sustituyen las cuatro etiquetas repetidas por nombres únicos y descriptivos para identificación de la unidad, estados LED, accesorios y especificaciones técnicas.
- Se conserva la corrección del integrador para regeneraciones futuras.
- QA requerido: axe-core en móvil y escritorio, sin landmark-unique.

- Ajuste de presentación M2: lista complementaria de pines GV300 ordenada numéricamente; sin cambio de contenido técnico.


### MAN-SOURCE-EXTRACT-SEPARATION-001 — reintento de extracción y publicación
- Estado: reintento activado tras fallo non-fast-forward del run 47242996566.
- Los pasos de extracción y paridad finalizaron; falló únicamente el push del integrador M12 por avance concurrente de la rama.
- Se desactiva la cancelación del run activo dentro del grupo de concurrencia. El reintento debe ejecutarse sobre el HEAD vigente y publicar M12/M4 antes de continuar con nuevas ediciones.


## MAN-SOURCE-EXTRACT-SEPARATION-001 — etiquetas semánticas de tablas M12
- **Estado:** corrección aplicada; QA del nuevo commit pendiente.
- Se corrige el nombre accesible de la tabla de especificaciones técnicas, que estaba rotulada como parte de «Accesorios».
- Se actualiza el integrador para deducir etiquetas de tabla desde sus encabezados y conservar nombres únicos y descriptivos tras futuras regeneraciones.
- Aceptación: cuatro regiones de tabla con nombres únicos y semánticamente correctos; extracción repetible; axe-core sin landmark-unique en móvil y escritorio.


### MAN-SOURCE-EXTRACT-SEPARATION-001 — QA de extracción y tablas M12
- Estado: extracción y tres suites de QA automatizado PASS en commit b92c3dd014d0548dd49a1d6fe65ff496ee0b7ebf.
- Run 47254852055: todos los pasos de extracción/integración y publicación de artefactos SUCCESS.
- Run 47254852071: axe-core WCAG M1–M12, navegación/teclado y responsive SUCCESS.
- Se verifican las cuatro regiones de tabla M12 con nombres accesibles únicos y semánticos; la etiqueta de especificaciones técnicas no hereda «Accesorios».
- Pendiente: inspeccionar el detalle del informe axe/incomplete, revisión visual de figuras y Beta física/lector de pantalla. No declarar cero hallazgos solo por el estado SUCCESS del job.

### MAN-WORD-MIGRATION-002 — siguiente fase editorial
- Partes I y VII: cotejo focalizado registrado; omisiones confirmadas de pines GV300 integradas en M2 y candidatos de consumo/batería cubiertos en M8.
- Parte II lote 2D: cambios de herramientas, crimpeado y prevención de lesiones integrados; QA automatizado global ejecutado en b92c3dd, falta revisión editorial final de fuente y Beta.
- Parte III: inspección de asientos y preinstalación eléctrica integradas; revisión técnica frente a documentación OEM pendiente.
- Parte IV: integrador de relé de motocicleta ejecutado con éxito en run 47254852055; QA global PASS, revisión técnica por compatibilidad de modelo pendiente.
- Partes V–VI: procedimientos de corte específicos permanecen excluidos del manual general por dependencia de modelo/diagrama y riesgo; criterios generales de M7 §7.5 conservados.
- Siguiente: revisión editorial focalizada de las secciones integradas de partes II–IV y de medios originales; registrar solo discrepancias demostrables, sin duplicar texto ni universalizar procedimientos.


### MAN-WORD-MIGRATION-002 — M5 coherencia de desarmadores
- Revisión editorial detectó una contradicción entre el párrafo principal y una viñeta de «Desarmadores»: la viñeta permitía palanquear clips con desarmador plano pese a recomendar herramientas plásticas.
- Se corrige: desarmador plano solo para tapas/puntos de fijación diseñados para él; clips de presión y molduras con herramientas plásticas.
- Cambio acotado en M5; ejecutar QA de regresión y revisar el resto del lote 2D.
