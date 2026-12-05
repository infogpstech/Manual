# Tareas activas — continuación 34

Repositorio: infogpstech/Manual  
Rama: `redesign/manual-ux-2026-11-30`  
Base protegida: `main` (NO MODIFICAR).

## MAN-UX-DASHCAM-ALT-016 — normalizar textos alternativos restantes de M12
- **Fase:** corrección editorial/accesibilidad puntual.
- **Estado:** COMPLETADA para implementación, Code Review y QA automatizado.
- **Origen:** observación pendiente de `Auditoria_MAN-UX-DASHCAM-AI-010.md`: revisar etiquetas genéricas. La tarea MAN-UX-DASHCAM-ALT-015 corrigió cinco figuras diferentes; este alcance cubre siete alts restantes.
- **Hallazgo:** siete figuras de `modulos/modulo12.html` usan alts genéricos «Ilustración relacionada con…», sin describir los elementos visibles.
- **Alcance:** corregir exclusivamente los siete atributos `alt` de las líneas 33, 39, 40, 51, 61, 80 y 115. Assets: `dashcam_f3c5dec7a4dd9960.webp`, `dashcam_50c1ba8f4a4b8043.webp`, `dashcam_d20d1cd430800cda.webp`, `dashcam_554ef4ce0cbce7b7.webp`, `dashcam_452938b3841dbf04.webp`, `dashcam_3b1b2c4f74d94abc.webp`, `dashcam_82ecc4246868fd65.webp`.
- **Requisitos derivados:** descripciones concisas basadas en inspección visual individual; no repetir instrucciones del texto contiguo; no inferir aplicación OEM, función de fusibles ni asignación de conductores; no transcribir datos del formulario.
- **Restricciones:** no cambiar imágenes, bytes, rutas, orden, estructura, estilos, contenido técnico, IDs ni otras etiquetas.
- **Seguimiento separado de privacidad:** la figura de formulario de línea 115 contiene valores rellenados de apariencia personal/vehicular. Parecen datos de ejemplo, pero no se ha confirmado que sean ficticios. No se reproducen ni se alteran sus bytes; confirmar y, si corresponde, anonimizar mediante tarea independiente.
- **Respaldo exacto:** blob M12 `ca4d3f54a7c9c7bfc68d62d8b1e3b081f00bb504`.
- **Auditoría:** `Auditoria_MAN-UX-DASHCAM-ALT-016.md`.
- **Plan:** `Plan_MAN-UX-DASHCAM-ALT-016.md`.
- **Aceptación:** diff limitado a siete valores alt; assets y estructura intactos; Code Review favorable; HTML5 puntual y QA proporcional PASS.
- **Checkpoint de inicio:** commit documental `f68d20688aec8abd990f049a127d7e30e42780f0`.
- **Implementación:** siete alts sustituidos; comparación normalizada confirma cero cambios fuera de atributos alt. Assets, rutas, bytes y estructura preservados.
- **Code Review:** favorable; descripciones específicas, breves y no inferenciales.
- **QA:** HTML5 run 47523880589 SUCCESS (154 info, 0 errores/warnings); navegación run 47523880703 230/230 PASS; axe 28 escaneos, 0 violaciones/0 críticas-serias (REVIEW por incomplete); Pages run 47523880259 SUCCESS. Responsive run 47523880703 SUCCESS: 136 ejecuciones, 0 incidencias. **Cierre:** implementación y QA automatizado completados.
- **Siguiente:** continuar con la próxima tarea abierta y no bloqueada del registro principal; los seguimientos OEM/licencias y Beta permanecen independientes.


## MAN-IMG-GROUPS-AUDIT-003 — reauditoría de grupos visuales M1–M11
- **Fase:** auditoría visual/manual sobre el markup vigente.
- **Estado:** COMPLETADA para revisión visual y QA disponible.
- **Hallazgo actualizado:** `.image-sequence` se crea dinámicamente en `image-layout.js` a partir de `.img-container` consecutivos dentro de `.text-block`/`.panel`; el wrapper no aparece en el HTML estático. M3 conserva además el par explícito `.inspection-image-pair` y el layout de testigos.
- **M3:** inspección visual de imagen 21 (vista frontal/lateral) e imagen 22 (vista posterior/lateral) confirma que son complementarias y están en el orden correcto. CSS mantiene altura 260 px, proporción natural, scroll interno, foco y hint móvil. Sin cambios de producción.
- **Cierre:** M2/M3/M4/M5/M7 revisados visualmente; M1/M6/M8/M9/M10/M11 sin secuencias adyacentes de este tipo. El overflow interno de 10 px de M3 14/15 se conserva por legibilidad; no hay overflow del documento. Sin cambios CSS/JS.
- **Auditoría:** `Auditoria_MAN-IMG-GROUPS-AUDIT-003.md`.


## MAN-IMG-GROUP-ORDER-004 — corregir orden de imágenes del conector GV300 en M2
- **Fase:** corrección editorial/visual de secuencia.
- **Estado:** COMPLETADA para implementación, Code Review y QA automatizado.
- **Hallazgo:** en `modulos/modulo2.html`, la figura `m1_modelos_de_gps_y_sus_funciones_6.png` (marcada «IMAGEN 3») aparece antes de `m1_modelos_de_gps_y_sus_funciones_5.png` (composición «IMAGEN 1» y «IMAGEN 2»).
- **Evidencia:** artifact `fuentes-texto-trazabilidad` run `47522657129`, ID `15933674195`; `docx_image_context.tsv` vincula la fuente Parte I: primero se muestran las imágenes 1 y 2 de la disposición de colores del conector y después se presenta la infografía lateral como Imagen 3. El texto extraído conserva ese orden.
- **Alcance:** intercambiar únicamente los dos bloques `img-container` adyacentes en M2 para dejar imagen 1/2 antes de imagen 3.
- **Restricciones:** conservar exactamente src, alt, bytes, texto circundante, estructura de los contenedores, estilos y scripts. No cambiar el contenido técnico de pines ni colores.
- **Respaldo exacto M2:** blob `f26444e986c28532dacdcf0010fe2d1fd0aee89d`.
- **Implementación:** los dos contenedores se reordenaron a `_5.png` (IMAGEN 1/2) → `_6.png` (IMAGEN 3). Comparación contra backup confirma que el resto de M2 es idéntico; 18 imágenes y sus alts se conservan.
- **Code Review:** favorable; orden coincide con fuente DOCX y rótulos de los assets.
- **QA:** HTML5 run 47524748899 SUCCESS; responsive run 47524748894 SUCCESS (136 ejecuciones, 0 incidencias); navegación/teclado 230/230 PASS; axe 28 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete); Pages run 47524748851 SUCCESS. **Cierre:** tarea completada.
- **Auditoría:** `Auditoria_MAN-IMG-GROUP-ORDER-004.md`; **Plan:** `Plan_MAN-IMG-GROUP-ORDER-004.md`.
- **Aceptación:** diff limitado al movimiento de los dos bloques; orden resultante 1/2→3; Code Review favorable; HTML5, responsive, navegación, axe y Pages ejecutados.


## MAN-UX-CSS-103 — validación semántica CSS para UX013-B
- **Fase:** COMPLETADA para integración y validación automatizada.
- **Hallazgo:** `qa-html5-manual.yml` ejecuta tinycss2 sobre `assets/css/style.css`, que comprueba parseo sintáctico, pero no detecta propiedades, at-rules, media features, pseudo-selectors, funciones/unidades desconocidas, colores hex inválidos ni declaraciones duplicadas.
- **Inventario:** `assets/css/style.css` es la única hoja CSS en `assets/css/`; 24,341 bytes, 372 líneas, blob `68ce91ef7a76ef094f92082922e594f37addf151`.
- **Requisito:** agregar análisis semántico con Stylelint, con reglas objetivas y acotadas. No aplicar reglas de formato, orden, nombres, indentación o estilo visual.
- **Restricciones:** no modificar CSS productivo salvo que el validador demuestre un defecto real; no debilitar reglas ni ocultar errores; herramienta temporal de CI, sin dependencia runtime.
- **Respaldo:** workflow blob `d041a1f1f4fbf8f9e9847498d77a9b408c266265`.
- **Auditoría:** `Auditoria_MAN-UX-CSS-103.md`; **Plan:** `Plan_MAN-UX-CSS-103.md`.
- **Incidencia del primer CI:** run 47540704965 mostró que Stylelint emitía JSON por stderr y que el parser fallaba; el código 0 del linter ocultó el error. Se corrigió en un commit separado.
- **Corrección:** workflow captura stdout/stderr por separado, interpreta el canal con JSON válido y propaga errores del linter, parser, opciones y parseo CSS. El parser falla si no encuentra un JSON válido.
- **QA final:** run 47540902420 SUCCESS. Stylelint: 1 archivo, 0 warnings, 0 opciones inválidas, 0 parse errors. tinycss2: 0 errores; Nu HTML Checker: 154 info, 0 errores/0 warnings; JS node --check 3/3 PASS.
- **Code Review:** favorable; CSS productivo no se modificó y no se aplicaron excepciones.
- **Estado:** COMPLETADA para integración y QA automatizado.


## MAN-UX-JS-104 — lint estático de scripts JavaScript para UX013-B
- **Fase:** COMPLETADA para integración y validación automatizada.
- **Hallazgo:** el workflow ejecuta `node --check` en tres scripts, lo que valida sintaxis, pero no reglas estáticas como variables no definidas, código inalcanzable, claves duplicadas, casos duplicados o errores de estructura.
- **Archivos:** `assets/js/main.js` (1 líneas; blob `e983d990f11afa7cbe75bfa4bbb6f64e5bc88c55`); `assets/js/navigation.js` (1 líneas; blob `fab8baeb9a876f85f33ad8676973b6a1bedcfcbf`); `assets/js/image-layout.js` (1 líneas; blob `e3ab9c3baa9cec1187c6ce1a79aa16f8603625ca`).
- **Requisito:** integrar ESLint temporal en CI con reglas objetivas de errores, globals del navegador declaradas, sin reglas de formato ni autofix.
- **Restricciones:** no modificar comportamiento ni código productivo salvo defecto real confirmado; no añadir dependencia runtime ni package.json; mantener node --check.
- **Auditoría:** `Auditoria_MAN-UX-JS-104.md`; **Plan:** `Plan_MAN-UX-JS-104.md`.
- **Primer CI:** run 47541219512 identificó `CSS` y `DOMParser` como globals de navegador faltantes. Se verificaron sus usos en `CSS.escape()` y `new DOMParser()` y se añadieron como readonly; no se modificó JS productivo.
- **QA final:** run 47541337201 SUCCESS: ESLint 3 archivos/0 errores/0 warnings/0 fatales; Stylelint 1 archivo/0 warnings; tinycss2 0 errores; Nu HTML Checker 154 info/0 errores/0 warnings; `node --check` 3/3 PASS.
- **Code Review:** favorable; reglas objetivas, sin formato/autofix, globals declaradas explícitamente.
- **Estado:** COMPLETADA para integración y QA automatizado.


## MAN-UX-A11Y-105 — resumen accionable de reglas axe incomplete
- **Fase:** COMPLETADA para resumen y QA de accesibilidad automatizada.
- **Hallazgo:** `scripts/qa/accessibility-manual.cjs` guarda los detalles `incompleteRules` en JSON, pero el log final concatena `report.scans` (array) en lugar de `report.scans.length`, generando `[object Object]`. El Markdown no lista reglas incomplete agregadas.
- **Alcance:** corregir conteo de escaneos y agregar resumen agregado por regla (ID), páginas, viewports y número de nodos; conservar detalle íntegro JSON. No cambiar axe tags, umbrales, reglas, páginas, viewports ni criterio REVIEW/FAIL.
- **Restricciones:** no descargar el artefacto de 55 MB solo para extraer JSON; revisar logs compactos. No convertir incomplete en PASS ni ocultar findings.
- **Respaldo:** blob `64752b7eb453a7d236cddd6e73cd1530e1df124d`.
- **Auditoría:** `Auditoria_MAN-UX-A11Y-105.md`; **Plan:** `Plan_MAN-UX-A11Y-105.md`.
- **Primer QA:** run 47541663899 falló por SyntaxError en el resumen; se corrigió en commit separado y se repitió la suite.
- **QA final:** run 47541808858, job axe 145741521149 SUCCESS; 28 escaneos, 0 violaciones, 0 críticas/serias. Log: `color-contrast` en M10/M12/M2/M8/editorial-mockup (36 nodos, 390/1366); `frame-tested` en M7 (8 nodos, 390/1366). El estado permanece REVIEW.
- **Navegación:** job 145741521361 SUCCESS. Responsive del mismo run aún en ejecución al cierre documental.
- **Code Review:** favorable; conteo usa `.length`, resumen agrega ID/páginas/anchos/nodos y conserva detalles JSON/Markdown; no cambia criterio de axe ni hallazgos.
- **Estado:** COMPLETADA para resumen y QA axe automatizada; lector de pantalla, iframe M7 y revisión del prototipo editorial siguen en Beta.


## MAN-UX-A11Y-105 — actualización final de QA (2026-12-05)
- Responsive Chromium: job `145741521405`, run `47541808858` SUCCESS.
- Navegación/teclado: job `145741521361` SUCCESS.
- axe-core: job `145741521149` SUCCESS; 28 escaneos, 0 violaciones, 0 críticas/serias; estado REVIEW por reglas incomplete detalladas en el informe.
- GitHub Pages build/deploy: run `47542200843` SUCCESS sobre commit `d41ec49041b281d682df5402d946cb795b0676f6`.
- **Estado:** MAN-UX-A11Y-105 COMPLETADA en su alcance automatizado. Se mantienen pendientes independientes: lector de pantalla real (M3/M7/M8/M10), revisión del iframe cross-origin M7, revisión visual del mockup editorial y pruebas Beta en dispositivos físicos.


## MAN-EDITORIAL-GPS-COMMANDS-001 — cierre de verificación (2026-12-05)
- **Estado:** COMPLETADA para implementación, revisión de contenido y QA automatizado.
- Commit de implementación: `77b3320e5c31fe84950c327c3a074159463a5ec0`; diff productivo limitado al bloque SMS/APN/Servidor/Frecuencia de M1.
- Revisión actual M1–M10: cero ocurrencias de `AT+APN`, `AT+SERVER`, `AT+REPORT` y «Configuración vía SMS». Se conservan conceptos generales IMEI/ICCID y las referencias conceptuales/administrativas de otros módulos.
- QA Chromium run `47135012339`: axe, navegación/teclado y responsive SUCCESS. Regresión de HTML5 run `47522222484`: 0 errores/0 warnings. Pages run `47542200843`: SUCCESS.
- Auditoría y plan sincronizados con el estado real; no se requieren cambios adicionales en producción.


## MAN-BETA-TESTS-M11-001 — reconciliación del visor PDF (2026-12-05)
- **Estado:** auditoría estática actualizada; aceptación manual Beta pendiente.
- La auditoría original describía dos visores PDF ST-907, pero el commit `4063dceb7fcea7e2af7fe5077b604acb8c37a153` ya los retiró. El HTML vigente de M11 no contiene iframes, rutas PDF ni controles de visor.
- El contenido actual utiliza la figura local `imagen st907_referencia_arnes2.png`, con alt y figcaption. La prueba manual debe centrarse en su carga, legibilidad, proporción y presentación responsive, además de la navegación/contenido M11.
- Responsive automatizado actual: 149 ejecuciones en ocho anchos, 0 incidencias (run `47527518399`); QA visual posterior `47541808858` SUCCESS. La aceptación física y navegador real permanece pendiente.


## MAN-BETA-TESTS-M11-001 — reconciliación documental final (2026-12-05)
- **Estado:** documentación corregida; aceptación Beta manual pendiente.
- La lista Beta describe una única figura local del arnés ST-907, no dos imágenes estáticas ni visores PDF.
- M11 vigente contiene una figura `imagen st907_referencia_arnes2.png` con alt y figcaption, además de tabla de pines.
- La ausencia de iframe/PDF se verificó estáticamente; navegador real, zoom, legibilidad, proporción, tabla y responsive físico siguen pendientes.
- QA relacionada: responsive 149 ejecuciones/0 incidencias (run `47527518399`); QA visual `47541808858` SUCCESS; Pages `47542200843` SUCCESS. No equivalen a aceptación Beta manual.


## MAN-ELECTRICAL-CONTENT-102 — prioridad de migración de contenido fuente
- **Estado:** EN EJECUCIÓN; prioridad inmediata de implementación.
- **Directriz vigente (2026-12-05):** concentrar el trabajo en incorporar el contenido que aún falta de los documentos Word y PDF. No asumir que la migración general previa completó todas las secciones.
- Continuar el cotejo por parte/sección y módulo, identificar omisiones confirmadas y aplicar cambios concretos en producción, evitando reabrir bloques ya cerrados o duplicar contenido existente.
- Las pruebas locales se limitan a mockups/previsualizaciones e inspección manual focalizada. No ejecutar baterías automatizadas locales ni depender de GitHub Actions para continuar.
- Mantener exclusiones justificadas para procedimientos incompatibles con las normas vigentes, pinouts/colores sin validación OEM y medios sin procedencia/licencia/compatibilidad acreditadas.
- Actualizar auditoría, plan, registro de tareas y checkpoint con los bloques realmente implementados. Tras cada bloque, continuar con el siguiente pendiente no bloqueado.


## MAN-ELECTRICAL-CONTENT-102 — lote 17, Parte VII / micrófono (2026-12-05)
- **Estado:** IMPLEMENTADO; revisión estática/manual completada.
- M4 §4.5 precisó que el servicio se coordina únicamente con el titular del vehículo/contrato o la persona contratante indicada; no se comunica la existencia del micrófono ni los detalles del servicio a conductores, usuarios u otras personas ajenas al contrato.
- Se conservaron compatibilidad, coordinación de pruebas con monitoreo y registro en la Orden de Trabajo. No se añadieron requisitos legales ni autorizaciones no documentadas.
- Diff limitado a un párrafo; sin cambios en pines, colores, imágenes, CSS, JS ni otros módulos.
- No se ejecutaron suites automatizadas locales ni GitHub Actions. Auditoría: `Auditoria_MAN-ELECTRICAL-CONTENT-102-LOTE17-PARTEVII-MICROFONO.md`; plan: `Plan_MAN-ELECTRICAL-CONTENT-102-LOTE17-PARTEVII-MICROFONO.md`.


## MAN-ELECTRICAL-CONTENT-102 — lote 18, Parte V / localización de fusibles y relés (2026-12-05)
- **Estado:** IMPLEMENTADO PARCIALMENTE; ampliación textual integrada en M7 §7.5.
- Se añadieron pasos para ubicar cajas de fusibles, cotejar la leyenda con la caja física, leer referencias y distinguir fusible, relé y módulo de control.
- Se aclararon las etiquetas Fuel Pump, IG1/IG2/IGN y Main Relay, además del carácter exclusivamente ilustrativo del ejemplo Ford Territory 2025.
- Se preservan las restricciones OEM; no se agregaron pinouts, colores ni instrucciones universales de intervención.
- Las imágenes originales de Parte V (image5, image15, image16, image17) están identificadas en el inventario, pero no se dispone de sus binarios en los medios desplegados. No se recrearon ni se inventaron rutas. Pendiente recuperar e integrar originales.
- Revisión estática/manual focalizada. Sin suites automatizadas locales ni GitHub Actions.
- Auditoría: Auditoria_MAN-ELECTRICAL-CONTENT-102-LOTE18-PARTEV-FUSIBLES.md; plan: Plan_MAN-ELECTRICAL-CONTENT-102-LOTE18-PARTEV-FUSIBLES.md.


## MAN-ELECTRICAL-CONTENT-102 — lote 19, Parte V / bomba e ignición
- **Fase:** cotejo ampliado de contenido fuente y recuperación de medios.
- **Estado:** IMPLEMENTACIÓN TEXTUAL COMPLEMENTARIA; integración de imágenes originales pendiente de validación de procedencia/variante y carga binaria al repositorio.
- **Fuente:** `Manual Borrador_parte V.docx`, sección 6.5.2–6.5.3; artifact de extracción `15596249451` (run `46871152142`), SHA-256 `72f654a610a28087df2d87b1ddb1dd4345e880eee91f281812cc39e95504f375`.
- **Destino:** `modulos/modulo7.html`, panel 7.5.
- **Hallazgos:** la fuente diferencia bomba tradicional, alimentación tipo ignición y alimentación temporizada; amplía el reconocimiento de fusibles/relés IGN y documenta el ejemplo Ford Territory 2025 (RY02, F29 10 A).
- **Implementación:** se añadieron las tres pautas de comportamiento como criterios de lectura no universales; se amplió la identificación de fusibles/relés de ignición y se delimitó el ejemplo Ford Territory al año/versión fuente. No se agregaron instrucciones de corte exploratorio, pinouts, colores ni pruebas que puedan apagar el motor.
- **Medios inspeccionados:** image7 (leyenda Kia, año/modelo no identificado); image15 (tabla RY02); image16 (F29 10 A); image17 (foto de fusilera). image5 e image6 excluidas por marcas de agua; image8/9 no se generalizan por falta de identificación/alcance. Dimensiones verificadas: image7 583×1090; image15 745×232; image16 1581×946; image17 755×947.
- **Respaldo exacto M7:** blob `ac6d43ff76d4df4b62e4322c9800601fd9c7e358` (igual al blob previo `ac6d43ff76d4df4b62e4322c9800601fd9c7e358`).
- **Pendientes:** confirmar procedencia y correspondencia de las figuras publicables; integrar los binarios originales; crear previsualización responsive de la sección ilustrada; continuar con la siguiente brecha fuente no bloqueada.
- **Pruebas:** inspección directa de texto fuente y de los activos originales; revisión estática focalizada del HTML. No se ejecutaron suites automatizadas locales ni GitHub Actions.


## MAN-ELECTRICAL-CONTENT-102 — lote 20, Parte V / bloqueo de arranque y motocicletas
- **Estado:** IMPLEMENTACIÓN TEXTUAL COMPLEMENTARIA; medios visuales específicos pendientes de validación e integración.
- **Fuente:** `Manual Borrador_parte V.docx`, §§6.5.4–6.5.5; artifact de extracción 15596249451 / run 46871152142.
- **Destino:** `modulos/modulo7.html`, panel 7.5.
- **Hallazgos:** el texto existente resumía el bloqueo de arranque y las alternativas de motocicletas, pero no diferenciaba la señal START de la alimentación del switch, ni explicaba la localización orientativa de fusibles, el Kill Switch y las precauciones de acceso.
- **Implementación:** se añadieron esos criterios como información orientativa, no como procedimiento de cableado; se incorporó la advertencia de no conectar directamente la salida GPS a la señal Shock y el ejemplo Honda Africa Twin 2022 (FUEL PUMP 10 A) limitado a ese modelo/año.
- **Medios inspeccionados:** image22 (cable mecánico de apagado, modelo no identificado); image25 (fusilera de motocicleta con IGNITION 15 A, modelo no identificado); image26–27 (Kill Switch y entrada/salida, modelo no identificado); image28 (arnés Yamaha WR155, no generalizar colores); image30 (señal Shock con color/conductor no generalizable); image31 (Honda Africa Twin 2022, FUEL PUMP 10 A). image23 excluida como diagrama genérico de terminales de relé; image29 es un QR sin contenido verificable.
- **Respaldo exacto M7:** blob `f19f802ea64c3a9162c35d0151750b1a33384887` (blob de producción previo `f19f802ea64c3a9162c35d0151750b1a33384887`).
- **Restricciones:** sin pinouts, colores, instrucciones de corte, pruebas con motor en marcha ni asignaciones universales. No se añadieron diagramas genéricos.
- **Pruebas:** cotejo del texto fuente, inspección visual de medios y revisión estática focalizada del HTML; sin suites automatizadas locales ni GitHub Actions.
- **Pendientes:** integrar solo las imágenes con procedencia/variante confirmadas y crear mockup responsive; continuar con la siguiente sección fuente no integrada.


## MAN-ELECTRICAL-CONTENT-102 — lote 21, Parte VII / desinstalación y reactivación
- **Estado:** IMPLEMENTADO EN TEXTO en M9 §9.4–9.5; validación Beta manual posterior.
- **Fuente:** `Manual Borrador_parte VII.docx`, secciones VIII (líneas de contenido 367–464) y IX (465–481); artifact de extracción 15596249451 / run 46871152142.
- **Hallazgo:** la matriz de trazabilidad clasificaba ambos flujos como ausentes. No existían procedimientos web para localizar y retirar el GPS, restaurar circuitos, documentar/notificar el retiro o reactivar un servicio suspendido.
- **Implementación:** se agregaron paneles en M9 para desinstalación (localización, inventario de componentes, restauración, pruebas, OT, evidencia, notificación y cierre) y reactivación (vigencia del equipo, REC, autorización de reprogramación, compatibilidad, pruebas y actualización documental).
- **Gobernanza:** IMEI/SIM, fotos identificables y evidencia sensible solo en sistemas corporativos autorizados; no publicar en el repositorio público. No se añadieron conexiones eléctricas ni procedimientos de reparación específicos.
- **Backup exacto M9:** blob `ed8624efcdf9fee70fe7e8ede50201e3a66aa15a` (archivo previo `ed8624efcdf9fee70fe7e8ede50201e3a66aa15a`).
- **Revisión:** inspección del DOCX fuente, revisión estática del HTML y actualización de la matriz de trazabilidad. Sin suites automatizadas locales ni Actions.
- **Pendiente:** prueba Beta de navegación/lectura y revisar si la ubicación final M9 es la mejor agrupación editorial; continuar con la siguiente brecha de Parte VII.


## MAN-ELECTRICAL-CONTENT-102 — lote 22, Parte VII / pruebas manuales y monitoreo
- **Estado:** IMPLEMENTADO EN TEXTO en M4 §4.4.1; flujo con Monitoreo ya existente en §4.4.6 y reconciliación de matriz pendiente de registrar.
- **Fuente:** Parte VII DOCX, «6. Pruebas de funcionamiento» (144–155) y «8.4 Pruebas con Monitoreo» (204–227); artifact 15596249451 / run 46871152142.
- **Hallazgo:** M4 cubría alimentación, ignición, bloqueo, apertura, pánico y periféricos, pero omitía comunicación y posicionamiento GNSS y no diferenciaba resultados correctos, con incidencia y no aplicables.
- **Implementación:** checklist ampliado con alimentación, IGN, comunicación, GNSS, bloqueo, apertura, pánico, micrófono, parlante, buzzer y otros accesorios, condicionados a la configuración instalada. Se aclaró que LED no demuestra ubicación y que las pruebas manuales no sustituyen la validación remota.
- **Seguridad:** sin pruebas por corte/puente, pruebas en movimiento ni afirmaciones de capacidades no documentadas. Datos sensibles permanecen en canales internos autorizados.
- **Backup exacto M4:** blob `61aea080354dadb416cf184643d9bcfb6a28a70e` (versión previa intacta en Git).
- **Pruebas:** cotejo fuente y revisión estática del HTML. Sin suites locales ni Actions.
- **Pendiente:** actualizar la matriz de trazabilidad y lista Beta; prueba manual de cada función según el servicio; continuar con puesta en marcha/estados LED y registro de OT.


## MAN-ELECTRICAL-CONTENT-102 — lote 23, Parte VII / autodescarga de batería
- **Estado:** IMPLEMENTADO EN TEXTO en M8 §8.4.5; reconciliación de matriz pendiente.
- **Fuente:** Parte VII DOCX, bloque de batería/estado de carga (líneas de contenido 806–829); artifact 15596249451 / run 46871152142.
- **Auditoría:** M8 ya contenía la tabla acumulada a 0,58 mA, comparación 180/35/145 mA, tabla de tensión en reposo, evaluación de conductancia/carga, consumo parasitario y sistema de carga. Faltaba tratar el método fuente de reposo de 24–48 h para autodescarga.
- **Implementación:** se añadió una nota condicionada a procedimiento de banco y autorización OEM; se advierte que desconectar la batería del vehículo puede afectar módulos, alarmas, llaves y memorias, y que la caída de tensión no es diagnóstico definitivo.
- **Backup exacto M8:** blob `a41e830800a0b30c1c651598170ba647b1de8835`.
- **Restricciones:** no se incorpora como procedimiento universal de desconexión de batería; no se modifican valores ni tablas ya existentes.
- **Pruebas:** cotejo de la fuente, inspección del contenido M8 y revisión estática del fragmento. Sin suites locales ni Actions.
- **Pendiente:** actualizar la matriz para reflejar cobertura ya existente y esta ampliación; continuar con los demás bloques de diagnóstico y desinstalación/reclamaciones.


## MAN-ELECTRICAL-CONTENT-102 — lote 24, Parte VII / protección, tendido y reinstalación
- **Estado:** IMPLEMENTADO EN TEXTO en M4 §§4.4.2–4.4.4.
- **Fuente:** Parte VII DOCX, §§8.5–8.7 (ocultamiento, protección de unidad/arnés y reinstalación de paneles); artifact 15596249451 / run 46871152142.
- **Hallazgo:** M4 ya incluía ocultamiento, sujeción, reinstalación de clips/tornillos e inspección visual, pero faltaban criterios explícitos de recorrido del arnés, puntos de aplastamiento, protección de terminales, conectores atrapados y verificación de mecanismos tras reinstalar paneles.
- **Implementación:** se ampliaron los criterios de ubicación discreta/accesible, rutas similares al arnés original, separación de bordes y mecanismos móviles, protección sin presión excesiva, reconexión de conectores y comprobación de holguras/funciones.
- **Backup exacto M4:** blob `315762ce25d713a671e284dd79a3651b2311b290`.
- **Restricciones:** sin puntos de instalación universales ni indicaciones para zonas de airbag; se mantienen como criterios de inspección dependientes del vehículo.
- **Pruebas:** cotejo fuente y revisión estática del HTML. Sin suites locales ni Actions.
- **Pendiente:** actualizar matriz de trazabilidad y continuar con requisitos de aceptación/diagnóstico de Parte VII.


## Reconciliación de trazabilidad — lotes 21 a 24 (2026-12-05)
- [x] Parte VII 144–304: pruebas manuales, OT/evidencias, Monitoreo, ocultamiento, protección, reinstalación y verificación actualizados según M4.
- [x] Parte VII 367–481: desinstalación y reactivación implementadas en M9 §§9.4–9.5.
- [x] Parte VII 482–661: diagnóstico de dispositivo y reclamos ya cubiertos en M8; se actualiza el estado.
- [x] Parte VII 662–924: M8 ya contenía la mayoría de tablas/cálculos y diagnóstico; Lote23 añade autodescarga 24–48 h condicionada a banco/OEM.
- [ ] Pendientes: criterios de aceptación 305–366; estados LED específicos sin modelo/firmware; causas de instalación/periféricos que requieran validación OEM; valores contradictorios.


## MAN-ELECTRICAL-CONTENT-102 — lote 25, Parte VII / criterio de aceptación de instalación
- **Estado:** IMPLEMENTADO EN TEXTO en M4 §4.4.8; reconciliación de matriz pendiente.
- **Fuente:** Parte VII DOCX, §§8.8 «Verificación Post Instalación» y 8.9 «Requisitos de una instalación en norma» (contenido 305–366); artifact 15596249451 / run 46871152142.
- **Hallazgo:** M4 ya contenía checklist de pruebas, componentes, paneles, higiene, documentación y Monitoreo, pero no tenía un criterio de aceptación consolidado ni impedía explícitamente declarar aprobada una instalación con pruebas obligatorias pendientes.
- **Implementación:** se añadió M4 §4.4.8 con criterios de seguridad, instalación eléctrica, arnés/componentes, integridad física, pruebas, documentación y limpieza. Se corrigió el cierre de §4.4.6 para que una incidencia pendiente no se presente como instalación aprobada.
- **Backup exacto M4:** blob `b981d70b70d94340698d1b2260f199ce4b148c62`.
- **Pruebas:** cotejo del DOCX, revisión estática del HTML y comparación del bloque sustituido. Sin suites locales ni Actions.
- **Pendiente:** actualizar la matriz y Beta; continuar con la siguiente brecha de Parte VII no cubierta.


## Cierre documental — MAN-ELECTRICAL-CONTENT-102 lote 25 (2026-12-05)
- [x] M4 §4.4.8 incorporado con criterio de aceptación de instalación en norma.
- [x] M4 §4.4.6 corregido para no declarar aprobada una instalación con prueba obligatoria pendiente o falla sin corregir.
- [x] Matriz de trazabilidad actualizada: Parte VII 305–366 pasa a implementado en texto.
- [x] Beta manual actualizada con revisión de aceptación; la ejecución física sigue pendiente.


## MAN-ELECTRICAL-CONTENT-102 — lote 26, Parte VII / vehículo no arranca después de prueba de bloqueo
- **Estado:** IMPLEMENTADO EN TEXTO en M8 §8.3.
- **Fuente:** Parte VII DOCX, bloque de fallas de instalación (515–592), apartado «El vehículo no enciende después de realizar el corte»; artifact 15596249451 / run 46871152142.
- **Hallazgo:** M8 ya incluía reclamos, fallas de periféricos y relé con zumbido, pero no tenía un flujo específico de parada/escalamiento ante un vehículo que no arranca después de una prueba de bloqueo.
- **Implementación:** se añadió un flujo seguro para suspender nuevas pruebas, registrar el evento, revisar documentación OEM, identificar la protección aplicable, verificar fusibles según estado eléctrico, sustituir solo por mismo tipo/amperaje y escalar si la falla persiste. Se vincula con M7 §7.5 sin asignar fusibles universales.
- **Restricciones:** no se trasladó el pinout 87a ni la instrucción de invertir terminales de la fuente, porque depende de una configuración específica y requiere validación OEM.
- **Backup exacto M8:** blob `8722422c83ceaaca129bb32cd65b138585027cc1`.
- **Pruebas:** cotejo del DOCX y revisión estática del HTML. Sin suites locales ni Actions.
- **Pendiente:** actualizar matriz/Beta y continuar con las causas de instalación y periféricos que no requieran pinouts no validados.


## Reconciliación — lotes 25–26 (2026-12-05)
- [x] Parte VII 305–366: M4 §4.4.8 incorpora criterio de aceptación; pruebas obligatorias pendientes/fallas no corregidas impiden declarar instalación aprobada.
- [x] Parte VII 515–592: M8 §8.3 incorpora flujo seguro para vehículo que no arranca después de prueba de bloqueo; pinout 87a e inversión genérica de terminales permanecen excluidos.
- [x] Matriz y Beta actualizadas; pruebas físicas pendientes.


## MAN-ELECTRICAL-CONTENT-102 — lote 27, PDF páginas 63–68 / localización de bomba e ignición
- **Estado:** TEXTO Y FIGURAS APROBADAS INTEGRADOS en M7 §7.5; aceptación visual Beta pendiente.
- **Fuente:** `Manual Borrador.pdf`, páginas 63–68, cotejadas con Parte V DOCX §§6.5.2–6.5.3; artifact 15596249451 / run 46871152142.
- **Hallazgo:** M7 describía etiquetas y ejemplos de fusibles/relés, pero faltaba una secuencia clara y segura para localizar la protección de bomba en el diagrama, distinguir fusible/relé/módulo de control y relacionar la caja con el arnés.
- **Implementación:** se añadieron referencias Fuel Pump/Fuel PMP, Fuel Pump Relay/R Fuel Pump, contraste de tapa/manual, identificación OEM por modelo/año/motor, acceso posterior de fusilera según servicio, recorrido variable del arnés y condiciones estrictas para una prueba de continuidad desenergizada.
- **Seguridad:** no se incorporan instrucciones de corte, selección por color/calibre, pruebas en vivo de cables desconocidos ni el procedimiento de simulación de pestillo de puerta. Se mantiene el bloqueo por falta de diagrama exacto.
- **Backup exacto M7:** blob `59c854809cce87b335cd90d36982e9db141d9267`.
- **Pruebas:** cotejo directo de páginas PDF 63–68 y DOCX, revisión estática del HTML. Sin suites locales ni Actions.
- **Pendiente:** aceptación visual en navegador móvil/escritorio (carga, proporción, legibilidad, recorte y responsive). image17 sigue retenida; image5/image6 excluidas. Continuar cotejo de otras brechas no bloqueadas.


## MAN-ELECTRICAL-CONTENT-102 — lote 28, PDF páginas 74–76 / motocross 2T y servicio alternativo
- **Estado:** IMPLEMENTADO EN TEXTO en M9 §9.1.
- **Fuente:** Manual Borrador.pdf, páginas 74–76; Parte V DOCX §6.5.5–6.5.6; artifact 15596249451 / run 46871152142.
- **Hallazgo:** M9 advertía que algunas motocicletas de competición requieren servicio alternativo, pero no identificaba el caso documentado de motocross de dos tiempos sin sistema DC/batería adecuada para GPS convencional.
- **Implementación:** se amplió el criterio y se indica no forzar instalación convencional; evaluar y ofrecer GPS Móvil según compatibilidad y disponibilidad.
- **Backup exacto M9:** blob `f8db617f565e57ed347842ab50292078033c467f`.
- **Seguridad:** no se agregaron conexiones de CDI, bobina de alta, colores, terminales ni procedimientos de corte.
- **Pruebas:** cotejo PDF/DOCX y revisión estática del HTML. Sin suites locales ni Actions.
- **Pendiente:** actualizar matriz/Beta y continuar con el siguiente bloque PDF no cubierto.


## MAN-ELECTRICAL-CONTENT-102 — lote 29, PDF páginas 97–98 / coordinación con Monitoreo
- **Estado:** IMPLEMENTADO EN TEXTO en M4 §4.4.6.
- **Fuente:** Manual Borrador.pdf, páginas 97–98; Parte VII, sección 8.4.
- **Hallazgo:** M4 ya indicaba el canal autorizado, funciones instaladas, confirmación y permanencia del técnico, pero faltaba un modelo de mensaje y la indicación explícita de proporcionar ubicación física y puntos de referencia para comparar con la plataforma.
- **Implementación:** se añadió un mensaje con campos editables para tipo de trabajo, servicio, funciones, lugar y consideraciones; se añadió la referencia de ubicación y puntos cercanos para la prueba GNSS.
- **Privacidad:** no incluir IMEI/SIM, ubicación ni fotos identificables en canales no autorizados.
- **Backup exacto M4:** blob `242098d632d9e2191f8aaa772e7485853db687fa`.
- **Pruebas:** cotejo PDF/DOCX y revisión estática del HTML. Sin suites locales ni Actions.
- **Pendiente:** matriz de trazabilidad reconciliada; completar la verificación Beta visual/física cuando haya navegador y vehículo de prueba autorizados. Continuar con otras brechas documentales no bloqueadas.


## MAN-ELECTRICAL-CONTENT-102 — lote 30, PDF páginas 109–115 / diagnóstico por falla
- **Estado:** IMPLEMENTADO EN TEXTO en M8 §§8.2–8.3.
- **Fuente:** Manual Borrador.pdf páginas 109–115; Parte VII, sección X «Revisión por Falla».
- **Hallazgos:** M8 ya cubría fallas de ubicación, retrasos, no-arranque posterior a bloqueo, relé y accesorios; faltaban criterios explícitos de reemplazo REC, diagnóstico de movimiento con vehículo apagado, botón de pánico con alerta constante/sin respuesta y causas externas al GPS.
- **Implementación:** se añadió preferencia por unidad REC cuando el equipo esté descontinuado o se confirme daño; flujo para revisar señal IGN y conexión; diagnóstico físico/funcional del botón de pánico; y lista de causas externas con derivación a taller competente.
- **Seguridad:** cualquier aislamiento del GPS o restauración del circuito queda condicionado a procedimiento autorizado; no se agregan pinouts, colores ni reparaciones mecánicas fuera de competencia.
- **Backup exacto M8:** blob `f82d7cb91f7a60a4257d41ca9872334552fae297`.
- **Pruebas:** cotejo de PDF/Word y revisión estática del HTML. Sin suites locales ni Actions.
- **Pendiente:** matriz de trazabilidad reconciliada; aceptación Beta visual/operativa sigue pendiente. Continuar con el siguiente bloque documental no bloqueado.


## Reconciliación PDF — páginas 63–115 / lotes 27–30 (2026-12-05)
- [x] 63–68: M7 §7.5 localización de bomba, referencias de fusible/relé y recorrido de arnés con límites OEM.
- [x] 69–76: M7/M9 cubren BCM, bloqueo, motocicletas y restricciones; pinouts y procedimientos de CDI quedan bloqueados.
- [x] 77–81: alimentación constante, señal IGN y apertura cubiertas en M7/M4 con exclusión de pruebas exploratorias.
- [x] 82–93: accesorios y requisitos generales cubiertos; pinouts específicos permanecen pendientes de hojas técnicas.
- [x] 94–108: pruebas, Monitoreo, aceptación, desinstalación y reactivación implementadas en M4/M9.
- [x] 109–115: diagnóstico por falla, REC, no-arranque, movimiento falso, botón de pánico y causas externas implementados en M8.
- [ ] Pendientes: integrar binarios aprobados de las imágenes OEM, identificar estados LED por modelo/firmware, validar pinouts con hojas técnicas y ejecutar Beta manual.


## MAN-CONTENT-PARITY-PART-I-001 — precisión GNSS y glosario
- **Estado:** IMPLEMENTADO EN TEXTO en M1 §1.1.2 y §1.4.
- **Fuente:** `Manual Borrador_parte I.docx`, §§1.1–1.3 y términos técnicos; extracción del run `47522657129`.
- **Hallazgo:** la fuente y la versión web utilizaban «triangulación» para describir el cálculo de posición por tiempos de llegada. La formulación técnica adecuada para el receptor GNSS es trilateración. El glosario web tampoco reunía los términos técnicos básicos de la fuente.
- **Implementación:** se explica el cálculo por tiempos/distancias, se nombran constelaciones GNSS, se aclara A-GPS y se añaden definiciones de GNSS, trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID.
- **Seguridad:** IMEI e ICCID se identifican como datos que deben circular solo por canales autorizados. Sin incorporación de pinouts ni cableados.
- **Backup exacto M1:** blob `c4a427dc75945600818d3421c263a0c7c470aab7`.
- **Revisión:** HTML estático y reemplazos exactos; Beta visual y cotejo de redacción pendientes.
- **Siguiente:** continuar revisión de contenidos Parte I–II y confirmar diferencias de conexiones exclusivamente con documentación del modelo.

## MAN-CONTENT-PARITY-PART-II-001 — capacidades y seguridad de conectores
- **Estado:** IMPLEMENTADO EN TEXTO en M2.
- **Fuente:** Parte II de `Manual Borrador_parte I.docx`, clasificación/capacidades y apartados GV58LAU/GV75W.
- **Implementación:** se explicitan cuatro grupos de capacidades y sus dependencias de modelo/servicio. Se corrigen dos indicaciones que podían interpretarse como universales: retirar el conector GV75W para empalmar directamente y conectar primero el negativo GV58 por regla de color.
- **Criterio seguro:** ante conector dañado, detener y solicitar repuesto compatible o procedimiento aprobado. La secuencia de conexión depende de la documentación del modelo/revisión.
- **Backup exacto M2:** blob `7468584ab01020cddd5675eb37e2e11ac881c069`.
- **Revisión:** cambios localizados y lectura estática; pruebas Beta en equipo real pendientes.

## MAN-CONTENT-PARITY-PART-III-001 — medición segura de corriente
- **Estado:** IMPLEMENTADO EN TEXTO en M5, apartado Multímetro digital.
- **Fuente:** Parte III, párrafos 423–444 de `Manual Borrador_parte I.docx`.
- **Hallazgo:** la advertencia previa agrupaba resistencia y corriente como mediciones prohibidas en todo circuito energizado. Eso era impreciso: la corriente se mide con el circuito energizado y el instrumento en serie, mientras que resistencia/continuidad requieren circuito desenergizado.
- **Implementación:** se explica conexión en serie, bornes y fusible del instrumento, rango inicial, prohibición de conexión en paralelo a batería, exclusión de corriente de arranque y restitución de la punta al borne V/Ω.
- **Seguridad:** no se propone medición improvisada en circuitos de alta corriente; se deriva a pinza adecuada o personal calificado.
- **Revisión:** HTML estático; Beta de procedimiento y práctica con instrumento pendientes.

## MAN-MEDIA-FUEL-IGNITION-001 — procedencia e integración de figuras de bomba/ignición
- **Estado:** INTEGRACIÓN BINARIA COMPLETADA; aceptación visual Beta pendiente.
- **Fuente:** Parte V DOCX y artifact de medios `15933803623`.
- **image15:** Ford Territory 2025, relé RY02 de encendido n.º 1; publicada como `assets/images/ford-territory-2025-rele-encendido-ry02.webp`.
- **image16:** Ford Territory 2025, fusible F29 de 10 A, fusible principal de encendido bajo el capó; publicada como `assets/images/ford-territory-2025-fusible-encendido-f29.webp`.
- **image31:** Honda Africa Twin 2022, fusible FUEL PUMP de 10 A; publicada como `assets/images/honda-africa-twin-2022-fusible-bomba-combustible.webp`.
- **Verificación estática:** cada recurso existe en el repositorio y M7 lo referencia con alt, figcaption y carga diferida. CSS `.m7-source-figure` conserva proporción y limita el alto a 75vh; no se modificó código productivo durante esta revisión.
- **image17:** fotografía de fusilera retenida hasta confirmar correspondencia exacta con la tabla/diagrama. image5/image6 excluidas por marcas de agua.
- **Pendiente:** aceptación visual en navegador móvil/escritorio y dispositivos reales. La revisión estática no se considera prueba visual Beta. No recrear ni sustituir las imágenes.

## MAN-MEDIA-FUEL-IGNITION-001 — reconciliación de checkpoint (2026-12-05)
- La integración binaria ya estaba completada en el HEAD real; el estado de “pendiente” de esta entrada era histórico y quedó corregido.
- Se actualiza el checkpoint con HEAD real y evidencias de los tres blobs. La auditoría visual en navegador continúa pendiente.
- Próxima actividad no bloqueada: reconciliar la matriz de trazabilidad y el changelog con el estado integrado; después continuar con aceptación Beta y las tareas de accesibilidad/dispositivos reales.


## Reconciliación documental — lotes 27–30 y medios M7 (2026-12-05)
- La matriz de trazabilidad ahora refleja que PDF 63–68/lote 27 cuenta con texto y figuras image15/image16/image31 integradas en M7 §7.5; queda pendiente la aceptación visual real.
- Los lotes 28–30 mantienen su implementación textual documentada en M9 §9.1, M4 §4.4.6 y M8 §§8.2–8.3. La matriz fue reconciliada sin convertir revisiones estáticas en pruebas físicas.
- Se mantienen bloqueados los pinouts/diagramas sin documentación OEM exacta y los estados LED sin identificación de modelo/firmware.
- image17 permanece retenida por correspondencia no confirmada; image5/image6 siguen excluidas por marcas de agua.


## MAN-ELECTRICAL-CONTENT-102 — revisión estática Parte V.3 / aseguramiento del área de trabajo (2026-12-05)
- **Estado:** CONTENIDO WEB LOCALIZADO; cotejo de fuente y aceptación Beta pendientes.
- **Fuente:** `Manual Borrador_parte II.docx`, párrafo 224 e imagen16; la extracción textual confirma encabezado e imagen, no el contenido visual de esta última.
- **Destino:** `modulos/modulo3.html`, §3.1.3 «Recepción del Vehículo».
- **Hallazgo:** la matriz marcaba V.3 como «No localizado», pero el HTML actual contiene un bloque de preparación y aseguramiento del área con cinco verificaciones y una infografía.
- **Evidencia estática:** delimitación y despeje del área, espacio de acceso/puertas, organización de herramientas y materiales; vehículo estacionado, apertura completa de puertas, área sin tránsito, ausencia de trabajos simultáneos y capacidad de encendido. Figura `assets/images/m3_aseguramiento_area_trabajo.webp` con alt descriptivo.
- **Acción documental:** se corrigió el estado de la matriz y se añadieron checks estáticos separados de la aceptación práctica.
- **Restricción:** no se declara paridad con la fuente DOCX hasta cotejar el apartado exacto; tampoco se declara validada la infografía ni la aplicación en campo. No se modificó HTML/CSS/JS productivo.
- **Pendiente:** inspeccionar visualmente image16 del DOCX para cotejar la infografía y los criterios; luego validar aplicación práctica y presentación responsive.


## MAN-CONTENT-PARITY-PART-II-002 — definición de unidades descontinuadas (2026-12-05)
- **Estado:** IMPLEMENTADO; revisión de diff favorable.
- **Fuente:** `Manual Borrador_parte I.docx`, párrafos 210–216.
- **Hallazgo:** M2 definía la unidad descontinuada solo como equipo retirado del catálogo; omitía el supuesto de tecnología de comunicación obsoleta.
- **Implementación:** M2 amplía la definición para incluir equipos que el fabricante ya no suministra para nuevas instalaciones o cuya tecnología de comunicación quedó obsoleta, con el ejemplo 2G en zonas con apagón tecnológico documentado en la fuente.
- **Flujo preservado:** el párrafo existente de reemplazo por modelo vigente ante fallas de comunicación/reinicios/daño y reporte a Central de Monitoreo y a un superior permanece intacto.
- **Respaldo exacto:** `documentos/gestion/respaldo/2026-12-05_MAN-CONTENT-PARITY-PART-II-002/modulos__modulo2.html`; blob original `3e3481fae46f9887ad11c6a90e7b6bd27b00c6ac`.
- **Auditoría:** `Auditoria_MAN-CONTENT-PARITY-PART-II-002.md`; **Plan:** `Plan_MAN-CONTENT-PARITY-PART-II-002.md`.
- **Code Review:** favorable; diff único en el primer párrafo de «Unidades Descontinuadas», sin cambios colaterales.
- **Pruebas:** comparación del diff y cotejo del texto con los párrafos fuente; no se ejecutaron suites automatizadas locales ni GitHub Actions.


## MAN-CONTENT-PARITY-PART-II-003 — cotejo previo a energizar del arnés GV300 (2026-12-05)
- **Estado:** IMPLEMENTADO; Code Review focalizado favorable.
- **Fuente:** `Manual Borrador_parte I.docx`, párrafos 276–279 y 317–319.
- **Hallazgo:** M2 describía la infografía lateral y exigía confirmar pines/colores en etiqueta y ficha exacta, pero no indicaba explícitamente comparar el arnés con la infografía antes de energizar.
- **Implementación:** se añadió esa comprobación al párrafo de presentación de la infografía, condicionándola a la unidad, variante y revisión exactas.
- **Respaldo:** `documentos/gestion/respaldo/2026-12-05_MAN-CONTENT-PARITY-PART-II-003/modulos__modulo2.html`; blob previo `5cc6e5ede29a70b255ce72499818a8ec86776a83`.
- **Auditoría:** `Auditoria_MAN-CONTENT-PARITY-PART-II-003.md`; **Plan:** `Plan_MAN-CONTENT-PARITY-PART-II-003.md`.
- **Code Review:** favorable; diff único en el párrafo de infografía GV300. No se modificaron tablas, pinouts, colores, imágenes ni especificaciones.
- **Pruebas:** cotejo de fuente y revisión del diff; sin suites automatizadas locales ni GitHub Actions.
- **Pendiente independiente:** validar las asignaciones de cada unidad mediante documentación OEM exacta; no se declara prueba eléctrica ni aceptación física.


## Reconciliación de trazabilidad — Parte I, III / herramientas M5 (2026-12-05)
- **Estado:** COBERTURA TEXTUAL RECONCILIADA; práctica Beta pendiente.
- **Fuente:** `Manual Borrador_parte I.docx`, párrafos 419–476.
- **Destino:** M5, «Multímetro digital» y «Probador de línea».
- **Hallazgo:** la matriz mantenía el bloque completo como parcial, aunque ambos instrumentos y sus advertencias ya estaban desarrollados en M5 y revisados estáticamente.
- **Resultado:** se actualiza la matriz. Se conserva la corrección técnica ya introducida: resistencia/continuidad solo con circuito desenergizado; corriente en serie, dentro de los límites del instrumento. No se reproduce la instrucción contradictoria de la fuente.
- **Pendiente:** práctica supervisada con instrumentos reales y validación Beta de uso; no se declara ejecutada.


## Reconciliación de trazabilidad — Parte II, V.1 / aproximación inicial (2026-12-05)
- **Estado:** COBERTURA TEXTUAL LOCALIZADA E IMPLEMENTADA; cotejo de figura y Beta práctica pendientes.
- **Fuente:** `Manual Borrador_parte II.docx`, párrafos 182–205.
- **Destino:** M3 §3.1.4.
- **Evidencia:** el HTML contempla taller/domicilio, acercamiento cordial, saludo y presentación formal, solicitud de llaves/control y documentación vehicular.
- **Resultado:** matriz y lista Beta actualizadas; no se modificó contenido productivo.
- **Pendiente:** cotejar la infografía fuente y validar la secuencia en recepción supervisada.


## Reconciliación de fuente — Parte II, V.5 / procedimiento de encendido (2026-12-05)
- **Estado:** CONTENIDO TEXTUAL IMPLEMENTADO; verificación práctica OEM pendiente.
- **Fuente:** `Manual Borrador_parte II.docx`, párrafos 239–245.
- **Destino:** M3, bloque «Procedimiento de encendido».
- **Cobertura:** llave mecánica en START y observación de testigos; Smart Key conforme al fabricante; freno/embrague cuando corresponda; registro de testigos persistentes.
- **Adaptación:** se evita indicar un número fijo de pulsaciones Smart Key; la secuencia varía por modelo y se remite a la guía del fabricante.
- **Resultado:** matriz y Beta actualizadas. No se modificó producción en esta reconciliación.
- **Pendiente:** cotejo de los demás apartados V.4–V.8 y prueba supervisada en modelos autorizados.


## MAN-CONTENT-PARITY-PART-III-001-BATERIA — advertencia de no desconectar batería (2026-12-05)
- **Estado:** IMPLEMENTADO; Code Review focalizado favorable.
- **Fuente:** `Manual Borrador_parte III.docx`, párrafos 50–62; `Normas_repositorio.md`, regla «Desconexión de batería».
- **Hallazgo:** M3 cubría voltaje 12/24 V, serie/paralelo y comprobaciones en cabina, pero omitía la advertencia explícita de no desconectar la batería.
- **Implementación:** se incorpora la advertencia antes de las verificaciones de batería. Se aclara el riesgo condicional de testigos tras desconexión/reconexión y el caso de algunos vehículos Honda; no se sugiere que el técnico conduzca para apagarlos y se remite a escalamiento autorizado.
- **Respaldo:** `documentos/gestion/respaldo/2026-12-05_MAN-CONTENT-PARITY-PART-III-001-BATERIA/modulos__modulo3.html`; blob previo `4fe6cf8156f6a67cc529b0040e91022e11f10d77`.
- **Auditoría:** `Auditoria_MAN-CONTENT-PARITY-PART-III-001-BATERIA.md`; **Plan:** `Plan_MAN-CONTENT-PARITY-PART-III-001-BATERIA.md`.
- **Code Review:** favorable; una advertencia añadida en el bloque de voltaje; sin cambios en mediciones, imágenes ni otros módulos.
- **Pendiente:** práctica Beta con vehículo real bajo autorización; no se ha ejecutado.


## Reconciliación de fuente — Parte III, VI.4.4 / higiene y limpieza (2026-12-05)
- **Estado:** COBERTURA TEXTUAL IMPLEMENTADA; verificación física de entrega pendiente.
- **Fuente:** `Manual Borrador_parte III.docx`, párrafos 136–161.
- **Destino:** M4 §4.4.5.
- **Evidencia:** M4 contempla protección de superficies, guantes, orden de herramientas, retiro de residuos durante el trabajo, limpieza final, revisión de zonas intervenidas, retiro de cinta/adhesivos ajenos a la instalación y checklist de entrega.
- **Resultado:** matriz y Beta actualizadas; no se modificó contenido productivo.
- **Pendiente:** verificar estos criterios en una instalación supervisada.


## Reconciliación de fuente — Parte III, VI.4.1–4.3 / identificación de conductores (2026-12-05)
- **Estado:** COBERTURA TEXTUAL IMPLEMENTADA; inspección visual y práctica supervisada pendientes.
- **Fuente:** `Manual Borrador_parte III.docx`, párrafos 108–131.
- **Destino:** M5, bloque «Identificación de Cables».
- **Evidencia:** M5 describe coaxial, fibra óptica y conductores comunes, y advierte sobre cables trenzados de sensores, SRS/airbag y líneas sensibles. Se conserva la prohibición de cortar o probar conductores desconocidos.
- **Resultado:** matriz y Beta actualizadas; no se modificó producción.
- **Pendiente:** revisión visual de la figura comparativa y práctica supervisada sin intervenir líneas sensibles.


## Reconciliación de fuente — Parte III, VII.1.1–1.6 / desmontaje de paneles (2026-12-05)
- **Estado:** COBERTURA IMPLEMENTADA EN ALCANCE SEGURO; prueba práctica pendiente.
- **Fuente:** `Manual Borrador_parte III.docx`, párrafos 163–193.
- **Destino:** M6 §§6.1–6.5.
- **Evidencia:** herramientas plásticas, fijaciones ocultas, fuerza gradual, protección de superficies, apagado antes de desconectar periféricos, fotografías de referencia, almacenamiento ordenado y reporte de daños al superior.
- **Diferencia:** no se incorpora la sugerencia de lubricante en aerosol para clips rígidos sin validación de compatibilidad con plásticos/superficies.
- **Resultado:** matriz y Beta actualizadas; no se modificó producción.
- **Pendiente:** prueba supervisada con vehículo de prueba y revisión visual del flujo.
