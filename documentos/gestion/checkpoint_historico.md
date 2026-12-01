# Histórico de checkpoints archivados

Registros trasladados desde checkpoint.md para conservar un máximo de 30 checkpoints recientes, conforme a Normas_repositorio.md. No se elimina información histórica.

### MAN-CP-SRC2-005 / UX012-002 — ampliación de cotejo de figuras y navegación — 2026-11-30
- Módulo 2: cotejo textual del apartado II y tablas 1–5 de Parte I; inspección visual directa de figuras GV300 pinout (5 y 6), GV58LAU (8) y GV75W (11). Se confirma que el esquema visual del GV300 incluye los 16 pines; no se declara omisión de los pines que faltan en la lista textual. Se registran discrepancias/pendientes en guía rápida, reemplazo de equipos obsoletos, nombre GV58LAU/GV50Lau, advertencia de conector GV75W y asignación de LATCH_OUT.
- MAN-UX-012: verificado estáticamente el cambio JS para conservar icono y etiqueta «Contenido» en portada; el botón de módulos conserva su estado visual. Breakpoints y capas CSS inspeccionados. No se ejecutó Chromium ni se generaron capturas de la web por falta de copia local íntegra del sitio; no se afirma aprobación visual.
- Próximo: revisar figuras restantes de módulo 2 y cotejar documentos del fabricante; continuar módulo 3 párrafo a párrafo y formularios/figuras; obtener entorno navegable para las pruebas responsive y funcionales.
- Rama de trabajo: redesign/manual-ux-2026-11-30. No se modificó main.


# Checkpoint — Manual

## Normas permanentes
- Cada checkpoint debe registrar ID de sesión, ID de checkpoint, fase, tarea/ID, resumen, archivos afectados, commit, pruebas, pendientes y siguiente tarea.
- Mantener las normas en este documento; no borrarlas ni editarlas para compactar el historial.
- Limitar el historial a los últimos 30 registros. Al superar el límite, mover los registros más antiguos a `documentacion/checkpoint_historico.md` sin eliminar las normas. Consultar commits para trazabilidad histórica.
- Cada checkpoint registrado debe reflejarse en un commit documental con contenido equivalente.

## Registro
- **Sesión:** MAN-20261130-S01
- **Checkpoint:** MAN-CP-P1-002
- **Fase:** P1 — Rediseño y normativa
- **Tareas:** MAN-UX-001 y MAN-UX-002
- **Estado:** Documentación de normas implementada; portal, CSS compartido, encabezados de módulos y comportamiento ARIA de acordeones mejorados. Implementación parcial de P1.
- **Rama:** redesign/manual-ux-2026-11-30
- **Archivos:** index.html, style.css, main.js, modulo1.html–modulo10.html, Auditoría.md, CHANGESLOGS.md, documentos/Normas_repositorio.md, documentos/Plan_implementacion_P1.md, documentacion/Tareas_activas.md.
- **Pruebas:** inspección de código y commits; no ejecutado CLI/browser ni deployment.
- **Pendientes:** validar fuente documental, corregir TOC y anchors en profundidad, ajustar imagen por referencia fuente, identificar QRs y links YouTube para reemplazo, ejecutar pruebas locales y beta responsiva.
- **Siguiente:** verificación de enlaces y cotejo fuente; finalizar implementación tras pruebas.

- **Sesión:** MAN-20261130-S01
- **Checkpoint:** MAN-CP-P1-003
- **Fase:** P1 / definición de P2
- **Tareas:** MAN-UX-001, MAN-UX-002, MAN-UX-003
- **Estado:** registrada tarea para reorganizar carpetas y actualizar todas las referencias de rutas. Arquitectura preliminar documentada; no se han movido archivos.
- **Rama:** redesign/manual-ux-2026-11-30
- **Archivos:** documentacion/Tareas_activas.md, documentacion/Plan_implementacion_P1.md, checkpoint.md, CHANGESLOGS.md
- **Pruebas:** revisión de documentos de control; sin migración ni pruebas de rutas.
- **Pendientes:** auditoría del árbol, dependencias y publicación; matriz origen-destino y plan P2.
- **Siguiente:** auditar árbol completo y elaborar plan P2 de rutas y validación.


- **Sesión:** MAN-20261130-S01
- **Checkpoint:** MAN-CP-P2-001
- **Fase:** P2 — Migración estructural
- **Tarea:** MAN-UX-003
- **Estado:** traslado físico iniciado: imágenes, módulos, presentaciones y documentación organizados; CSS/JS trasladados. Rutas del portal y de módulos ajustadas parcialmente/completadas en archivos HTML; validación general pendiente.
- **Rama:** redesign/manual-ux-2026-11-30
- **Pruebas:** commits de migración realizados; sin prueba integral de navegador ni verificación automática de enlaces.
- **Pendientes:** rutas de presentación, README y referencias documentales; revisar árbol, enlaces, recursos, estilos y despliegue.
- **Siguiente:** audit de referencias restantes, README y pruebas estructurales.


- **Sesión:** MAN-20261130-S01
- **Checkpoint:** MAN-CP-P3-001
- **Fase:** P3 — Maquetado global y navegación lateral
- **Tarea:** MAN-UX-004
- **Estado:** Implementado en diez módulos; índice temático global en panel izquierdo, navegación por hash, apertura automática de temas y menú móvil. Tabla de contenido retirada del módulo 1; control de versiones y presaberes conservados.
- **Rama:** redesign/manual-ux-2026-11-30
- **Archivos:** modulos/modulo1.html–modulo10.html, assets/css/style.css, assets/js/navigation.js, documentos/gestion/Auditoría.md, documentos/gestion/Tareas_activas.md, documentos/gestion/Plan_implementacion_P3.md, documentos/gestion/CHANGESLOGS.md, documentos/gestion/respaldo_MAN-UX-004/*.
- **Pruebas:** estructura de navegación comprobada en los diez HTML; scripts y rutas relativas presentes; ausencia de tabla de contenido en módulo 1 verificada; revisión estática de navegación/hash.
- **Pendientes:** prueba visual/funcional en navegador real y validación responsive posterior al despliegue.
- **Siguiente:** ejecutar beta de escritorio/móvil, corregir incidencias si aparecen y completar MAN-UX-004.


- **Sesión:** MAN-20261130-S01
- **Checkpoint:** MAN-CP-P3-002
- **Fase:** P3 — Code Review y verificación estática
- **Tarea:** MAN-UX-004
- **Estado:** Corregida expresión regular con escapes duplicados en navigation.js; revisión estática favorable. La implementación de navegación lateral permanece en beta funcional pendiente de navegador real.
- **Rama:** redesign/manual-ux-2026-11-30
- **Archivos:** assets/js/navigation.js, documentos/gestion/Auditoría.md, documentos/gestion/Plan_implementacion_P3.md.
- **Pruebas:** sintaxis JS compilada; detección de módulo 1 y 10 verificada; patrón de espacios revisado.
- **Pendientes:** validación visual y funcional real en escritorio/móvil y verificación de fetch entre páginas.
- **Siguiente:** ejecutar beta de navegación y resolver cualquier incidencia.


- **Sesión:** MAN-20261130-S01
- **Checkpoint:** MAN-CP-P4-001
- **Fase:** P4 — Normalización editorial de imágenes
- **Tarea:** MAN-UX-005
- **Estado:** Reglas de tamaño y distribución implementadas en CSS/JS; mockup de auditoría creado; 79 figuras técnicas y 10 iconos warning inventariados. Revisión visual completa pendiente.
- **Rama:** redesign/manual-ux-2026-11-30
- **Archivos:** assets/css/style.css, assets/js/image-layout.js, modulos/modulo1.html–modulo10.html, documentos/gestion/Plan_implementacion_P4.md, documentos/gestion/mockups/auditoria_visual_imagenes.html, documentos/gestion/respaldo_MAN-UX-005/*.
- **Pruebas:** sintaxis JS del layout y mockup validada; diez módulos verificados con el script; 80 rutas de imágenes comprobadas contra assets/images; muestras visuales inspeccionadas en módulos 2, 3, 4 y 7.
- **Pendientes:** inspección completa de las 79 imágenes en navegador, validar posición contextual, pruebas de responsive, CodeReview final y comparación con respaldos.
- **Siguiente:** abrir mockup servido, revisar módulos 2–5 y 7 imagen por imagen; registrar incidencias de contenido y ubicación antes de ajustes adicionales.


- **Sesión:** MAN-20261130-S01
- **Checkpoint:** MAN-CP-P4-002
- **Fase:** P4 — Code Review y comparación
- **Tarea:** MAN-UX-005
- **Estado:** Normalización inicial implementada; Code Review estático favorable. Auditoría visual completa y beta en navegador pendientes.
- **Rama:** redesign/manual-ux-2026-11-30
- **Archivos:** assets/css/style.css, assets/js/image-layout.js, modulos/modulo1.html–modulo10.html, documentos/gestion/mockups/auditoria_visual_imagenes.html, documentos/gestion/Auditoría.md, documentos/gestion/Plan_implementacion_P4.md.
- **Pruebas:** JS y mockup compilan; CSS balanceado; diez módulos integran el script; 79 imágenes técnicas dentro de .img-container; 80 archivos referenciados existen; comparación de CSS y módulos contra respaldos favorable.
- **Incidencias:** algunas imágenes tienen rótulos internos; revisar fuente original antes de editar. No se realizó prueba visual de navegador.
- **Pendientes:** recorrer las 79 figuras en el mockup, validar posición y legibilidad, probar móvil/escritorio y cerrar hallazgos visuales.
- **Siguiente:** revisión visual exhaustiva del mockup servido y ajuste puntual de imágenes cuya posición o tamaño no corresponda al tema.


## MAN-CP-P4-003 — Inicio de auditoría editorial por imagen
- Fecha: 2026-11-30
- Rama: redesign/manual-ux-2026-11-30
- Tarea: MAN-UX-005
- Estado: Fase 1 iniciada. Se detectó y corrigió una imagen del conector GV300 de 16 pines que estaba ubicada junto al apartado GV75W.
- Commit de corrección: e20499272723fdc1a27fa29994ecd402697a24d7
- Alcance: inspección de HTML e imágenes reales del módulo 2; no equivale todavía a cotejo del PDF.
- Bloqueo de fuente: GitHub devuelve contenido vacío al solicitar Manual Borrador.pdf en base64; manual_incompleto.pdf pesa 1 byte.
- Siguiente: terminar inventario imagen por imagen del módulo 2 y continuar con el módulo 3; mantener registro individual de hallazgos.

## MAN-CP-P4-004 — Fase 1 de auditoría visual por imagen completada
- Fecha: 2026-11-30
- Rama: redesign/manual-ux-2026-11-30
- Módulo: 2 — Sistemas GPS
- Revisión visual: 13 figuras técnicas inspeccionadas.
- Correcciones: conector GV300 de 16 pines reubicado al apartado GV300; foto de empalme del botón de pánico reubicada junto a las instrucciones de cableado.
- Commits: e20499272723fdc1a27fa29994ecd402697a24d7 y e3fc4f06056057070aa42ced0f346d7cd062edb9.
- Pendiente transversal: cotejo con Manual Borrador.pdf y prueba responsive.
- Siguiente fase: módulo 3 — Preparación.

## MAN-CP-P4-005 — Fase 2 de auditoría editorial por imagen
- Fecha: 2026-11-30
- Rama: redesign/manual-ux-2026-11-30
- Módulo: 3 — Preparación y recepción
- Inspección: 19 figuras técnicas referenciadas; 17 pudieron inspeccionarse visualmente desde el conector en esta pasada, dos quedaron pendientes por respuesta vacía.
- Hallazgo corregido: diagrama de ignición LOCK/ACC/IGN/START estaba desplazado dentro de la sección de voltaje/baterías; se reubicó junto al procedimiento de encendido.
- Commit de corrección: 25a2b3c555227f1d0619f26316a1e1e5093ee011.
- Fuentes auxiliares consultadas: “Modulo 1.pdf” y presentaciones de Módulo 1 en la biblioteca.
- El DOCX mencionado por el usuario no está actualmente visible en el árbol del repositorio ni en el listado de DOC/DOCX de la biblioteca. Cotejo integral con DOCX pendiente de disponer del archivo.
- Siguiente fase: módulos 4 y 5.

## MAN-CP-P4-006 — Fase 3 en curso
- Fecha: 2026-11-30
- Rama: redesign/manual-ux-2026-11-30
- Módulos: 4, 5 y 7 (traslado entre módulos por correspondencia temática).
- Hallazgo 1: diagrama de relé para motocicleta estaba en la sección Wester Short del módulo 4. Reubicado en módulo 7, sección de relé para motocicletas.
- Hallazgo 2: lámina de puntas de desarmador estaba después de probador de línea en módulo 5. Reubicada al apartado Desarmadores.
- Commits relevantes: b1bffec5663f3cd3abcf88d7a751678463b4d92a, 296d047c77e407190430161e9f6099437c41bd31, 170502e9a1e3f1c72ba3b80baafa18a4c62e94d4, 277de71379a27f0af9390ccaf294472a03dc2112.
- La revisión de fase 3 no está cerrada; quedan imágenes por inspeccionar y cotejo fuente.

- Hallazgo adicional: fotografía del corta corriente de motocicleta (m2_empalmes_2.png) también retirada de la secuencia Wester Short y colocada junto al diagrama en módulo 7.
- La imagen m2_empalmes_3.png no pudo inspeccionarse desde el conector; queda pendiente. No se alteró.

## MAN-CP-P4-007 — Auditoría complementaria de estructura y activos
- **Fecha:** 2026-11-30
- **Sesión:** MAN-20261130-S01
- **Rama:** redesign/manual-ux-2026-11-30
- **Commit base auditado:** 44a25ff66fa9e666982ba53ab48d34dfd54a10b8
- **Fase:** P4 — Normalización editorial y auditoría visual de imágenes
- **Tarea:** MAN-UX-005
- **Estado:** auditoría estática y visual complementaria ejecutada; sin cambios en código. La tarea permanece abierta.
- **Hallazgos:** 89/89 imágenes sin alt; marcado inválido en módulo 5 (figura de desarmadores dentro del h4 de Probador de línea); Imagen C1 en módulo 3 dentro de párrafo; inventario por módulo desactualizado tras dos traslados al módulo 7.
- **Inventario:** 79 figuras técnicas + 10 iconos warning; módulo 4 = 15 figuras; módulo 7 = 7 figuras.
- **Inspección visual:** 22 archivos gráficos accesibles inspeccionados en esta pasada; tres archivos grandes no entregaron contenido íntegro (m2_empalmes_3.png, m2_empalmes_6.png, m2_configuracion_del_relee_4.png).
- **Archivos documentales:** Auditoría.md, Plan_implementacion_P4.md, Tareas_activas.md, checkpoint.md y CHANGESLOGS.md.
- **Pruebas:** JavaScript 3/3 compilado en V8; CSS balanceado; 80 rutas únicas de imágenes existentes; 0 rutas de imagen rotas; 0 IDs duplicados; 139 enlaces locales analizados y 0 destinos de archivo inexistentes.
- **Limitaciones:** no fue posible clonar el repositorio por fallo de resolución DNS en el entorno; no se ejecutó Chromium/Playwright ni se generaron capturas. No se declara validación responsive. El PDF fuente principal sigue sin poder leerse desde el conector.
- **Siguiente:** obtener copia local y binarios íntegros; terminar revisión de las 79 figuras; corregir HTML de módulos 3 y 5; incorporar alt descriptivos; ejecutar pruebas visuales desktop/móvil y Code Review antes de cerrar la tarea.

## MAN-CP-P4-008 — Correcciones de marcado y revisión visual ampliada
- **Fecha:** 2026-11-30
- **Sesión:** MAN-20261130-S01
- **Rama:** redesign/manual-ux-2026-11-30
- **Fase:** P4 — Auditoría editorial y visual de imágenes
- **Tarea:** MAN-UX-005
- **Commits de código:** 7e03c30737292726be0c79dd1a04943c4cdf0f80 (módulo 5) y fe5319bb03189f4599f6bf68bd34625343631c20 (módulo 3).
- **Respaldo de reversión:** blobs anteriores módulo 5 c3ab62424332dba2f2ef5c27b9b1c97ee44aa20e y módulo 3 6ac15680cdbde80e52c724e8462148353f04775a.
- **Estado:** dos correcciones puntuales aplicadas; tarea sigue abierta.
- **Corrección módulo 5:** imagen de puntas de desarmador quedó fuera del h4 y antes del encabezado Probador de línea; se añadió alt descriptivo.
- **Corrección módulo 3:** Imagen C1 separada del párrafo; se añadió alt descriptivo.
- **Inspección visual acumulada:** 71/79 figuras técnicas inspeccionadas; ocho imágenes no recuperables desde el conector.
- **Hallazgo pendiente:** m2_prevencion_de_corto_circuito_4.png (tablero/testigos) aparece en la sección de destornillador; cotejar fuente antes de mover.
- **Pruebas:** JS 3/3 PASS; CSS balanceado; 89 etiquetas img, 87 sin alt; 0 rutas locales de imagen rotas.
- **Limitaciones:** sin navegador real, sin capturas responsive y sin cotejo completo de Manual Borrador.pdf.
- **Siguiente:** resolver los ocho archivos no recuperables; verificar la ubicación de la imagen del tablero; añadir alt descriptivos tras cotejo individual; obtener entorno local y ejecutar pruebas visuales desktop/móvil; Code Review y checkpoint final.

## MAN-CP-P4-009 — Inicio de normalización de texto alternativo
- **Fecha:** 2026-11-30
- **Sesión:** MAN-20261130-S01
- **Rama:** redesign/manual-ux-2026-11-30
- **Commit base / snapshot Git:** aea0f637b635fd11fa33ca94e8ad4fadeae0ff03
- **Fase:** P4 — Accesibilidad de figuras técnicas
- **Tarea:** MAN-UX-005
- **Objetivo:** añadir descripciones alt específicas a las 71 figuras visualmente verificadas y alt vacío a los 10 iconos warning decorativos. Mantener sin descripción inventada las ocho imágenes que no pudieron recuperarse.
- **Alcance previsto:** modulos/modulo1.html–modulo10.html; solo atributos alt de imágenes, sin cambiar orden, contenido técnico, rutas ni distribución.
- **Respaldo:** cada blob anterior permanece recuperable en el snapshot Git del commit base indicado; se registrarán los SHA de los archivos antes de actualizarlos.
- **Pruebas previstas:** comprobar 89 etiquetas img, 81 con atributo alt (71 descriptivos + 10 vacíos), ocho pendientes, rutas íntegras y diffs limitados a atributos alt.
- **Siguiente:** implementar textos alternativos, comparar cambios y repetir pruebas estáticas.

## MAN-CP-P4-010 — Texto alternativo implementado en figuras verificadas
- **Fecha:** 2026-11-30
- **Sesión:** MAN-20261130-S01
- **Rama:** redesign/manual-ux-2026-11-30
- **Fase:** P4 — Accesibilidad de figuras técnicas
- **Tarea:** MAN-UX-005
- **Snapshot previo:** 6d4f035a802f493f13aa0286e47ca35218a553a1
- **Archivos modificados:** modulos/modulo1.html, modulo2.html, modulo3.html, modulo4.html, modulo5.html, modulo7.html y modulo9.html.
- **Respaldo Git previo:** módulo 1 43d86e6022f68fd300131fdfd3741d1d3412d61c; módulo 2 d7fcd2f05f563218d26d932e5bc34918922fda31; módulo 3 8b8117167642d452dbe8bef2b4012a04af7256d6; módulo 4 1e3ca9bd315150cda744ca5c763f9a59aa41caff; módulo 5 e5a9848e65b4edfb592bfce01cf06ae117df6fa5; módulo 7 e03c2d3162dc844dcb20fcd330c3af3225336738; módulo 9 9af9adc4cd4f2bf67a7de42350912d048fc59c84.
- **Estado:** 71 alt descriptivos y 10 alt vacíos aplicados; ocho imágenes pendientes de inspección y alt.
- **Code Review:** comparación de cada HTML contra su blob previo favorable; eliminando alt de ambas versiones, el resto del archivo coincide.
- **Pruebas:** JS 3/3 PASS; CSS balanceado; 89 imágenes, 81 con alt y 8 pendientes; cero rutas de imagen rotas.
- **Pendientes:** obtener ocho imágenes íntegras, validar el tablero ubicado en módulo 5, prueba real de navegador/responsive y cierre de MAN-UX-005.

## MAN-CP-P4-011 — Cotejo de fuentes auxiliares y respaldo exacto
- **Fecha:** 2026-11-30
- **Sesión:** MAN-20261130-S01
- **Rama:** redesign/manual-ux-2026-11-30
- **Estado:** fase de alt implementada parcialmente y respaldada; tarea MAN-UX-005 continúa abierta.
- **Fuentes revisadas:** Modulo 1.pdf (17 páginas), Modulo1_Presentacion_2_Recepcion_e_Inspeccion.pptx (14 diapositivas) y Modulo1_Presentacion_3_Pre_Instalacion.pptx (12 diapositivas).
- **Cotejo:** confirmadas correspondencias de testigos/controles, baterías y voltaje. El PDF confirma el tema de inspección exterior, pero no la correspondencia exacta de los dos archivos HTML no recuperables.
- **Hallazgo pendiente:** m2_prevencion_de_corto_circuito_4.png muestra un tablero con testigos resaltados en el bloque de destornillador; no mover sin cotejo con Manual Borrador.pdf.
- **Respaldos:** documentos/gestion/respaldo_MAN-UX-006 contiene copias exactas previas a la fase alt de módulos 1, 2, 3, 4, 5, 7 y 9; comprobación 7/7 exacta.
- **Pendientes:** ocho imágenes sin alt por falta de inspección visual; fuente maestra; navegador real/capturas desktop y móvil; revisión de legibilidad y cierre MAN-UX-005.

## MAN-CP-P4-012 — Verificación final de estado de rama
- **Fecha:** 2026-11-30
- **Rama de trabajo:** redesign/manual-ux-2026-11-30
- **Commit auditado antes de este checkpoint:** b4d0b7da26ed349342aa806a50169633496effac
- **Rama base main:** da34f3ba9d74379eb037f2c60972ab6edcc26551 (sin cambios).
- **Comparación:** la rama de trabajo está 207 commits adelante y 0 detrás de main; no se modificó main.
- **Inventario final:** 89 imágenes; 71 alt descriptivos; 10 alt vacíos decorativos; 8 imágenes pendientes de inspección/alt; cero rutas de imagen rotas.
- **Respaldo:** 7 archivos exactos en respaldo_MAN-UX-006.
- **Estado de MAN-UX-005:** sigue abierto por las ocho imágenes no recuperables, la posible descontextualización de m2_prevencion_de_corto_circuito_4.png, el cotejo del PDF maestro y la falta de pruebas de navegador/capturas responsive.

## MAN-CP-P4-013 — Portada visual basada en la primera imagen del manual
- **Fecha:** 2026-11-30
- **Sesión:** MAN-20261130-S02
- **Rama:** redesign/manual-ux-2026-11-30
- **Tarea:** MAN-UX-007
- **Fuente inspeccionada:** “Modulo 1.pdf”, página 1, primera ilustración: orden de instalación/facturación con secciones de datos del cliente, vehículo, instalación y tipo de servicio.
- **DOCX:** no se encontró un DOCX maestro en la biblioteca; se utilizó el PDF accesible.
- **Implementación:** index.html presenta portada inicial con logotipo, título, descripción, CTA al índice y figura destacada; assets/css/style.css incorpora composición responsive; assets/images/portada_orden_trabajo.svg es una recreación vectorial basada en la composición de la primera ilustración, no un recorte exacto del original.
- **Commits de código:** f993c8197ea51592932cceeadf44cffd6c377ea5 (SVG), faabb192bd7a34934d64b43224e9206f007114ec (HTML inicial), 687389afb83bb91ff298362a90c19ec04b3282ed (CSS), 1f68f8f45e89477f1e3b2a0d7b5175c9548b6367 (ancla del índice).
- **Respaldos:** index.html previo e8ab5a28ea1ea8e9881cad1c1ab07356d3afcc84; CSS previo 803ee6ebf172dc2b0dc14ae15be9f5571fde0a08. Copias exactas en documentos/gestion/respaldo_MAN-UX-007/.
- **Validación estática:** referencia a SVG presente; alt descriptivo presente; ancla del CTA y destino coinciden; diez tarjetas de módulos conservadas; SVG tiene viewBox y etiqueta de cierre; CSS conserva íntegro el contenido previo y agrega reglas de portada.
- **Pendiente:** prueba en navegador real y capturas desktop/móvil; la limitación de entorno de navegador continúa vigente.
### Verificación posterior MAN-UX-007 — 2026-11-30
- **Estado de rama al validar:** redesign/manual-ux-2026-11-30, commit 15a68ff0cbdcd0ac6b06a5dc7190142d6608c067.
- **main:** da34f3ba9d74379eb037f2c60972ab6edcc26551; intacta.
- **Comparación:** 220 commits adelante, 0 detrás de main.
- **Code Review de alcance:** los diez enlaces de módulos se conservaron idénticos; el CSS anterior se conserva íntegro y solo se anexan estilos de portada; el CTA enlaza al índice existente; el SVG tiene estructura raíz y texto alternativo asociado en HTML.
- **Respaldos:** ambos archivos previos existen y sus contenidos corresponden a los tamaños y snapshots originales.
- **Aclaración:** el gráfico de portada es una recreación vectorial basada en la primera ilustración del PDF; no es el archivo raster extraído del PDF.
- **No aprobado todavía:** diseño responsive visual final, porque no se pudo ejecutar un navegador real ni generar capturas en este entorno.

## MAN-CP-SRC-001 — Recuperación de fuentes y corrección de portada
- **Fecha:** 2026-11-30
- **Sesión:** MAN-20261130-S03
- **Rama:** redesign/manual-ux-2026-11-30
- **Commit de recuperación inicial:** e2349a7bffbf202dc9f8d41856f5d9615ec20fbd
- **Tarea:** MAN-SRC-001 / MAN-UX-007
- **Resultado:** restaurados los PDFs históricos `Manual Borrador I.pdf` y `Manual Borrador II.pdf` desde blobs originales en `documentos/fuentes/historico/`. El PDF maestro `documentos/Manual Borrador.pdf` permanece disponible.
- **DOCX:** no se encontró `Manual Borrador.docx`, ninguna coincidencia de commits para `docx`, ni DOCX en los árboles inspeccionados. No se afirma que haya sido borrado; puede haber tenido otro nombre o no haber sido versionado.
- **Imagen original localizada:** `assets/images/intro_manual_borrador_i_2.png`; inspección visual confirma cinco vehículos alineados en composición horizontal.
- **Corrección aplicada:** `index.html` usa la imagen original; `assets/css/style.css` adapta el formato horizontal; `assets/images/portada_orden_trabajo.svg` fue eliminado.
- **Respaldos:** `documentos/gestion/respaldo_MAN-UX-008/index.html.bak` y `style.css.bak`.
- **Commits:** restauración PDF e2349a7bffbf202dc9f8d41856f5d9615ec20fbd; portada HTML 640859430d9bca33e9c0fa224c89a9302f7357fa; CSS e89965b4932e99d858773a85948169d5cbe6000a; eliminación SVG c44bba3709ad94ed45c5f6f9c14f4b96b224da02; changelog 6c2f0914f62d2a0c2ff05f1f1dcccc446657e5e2; auditoría 328210daa22d3e19200cef2340f1d48374729500.
- **Pruebas:** imagen original descargada desde GitHub y revisada visualmente; referencia HTML comprobada; respaldo creado antes de los cambios. No se ejecutó navegador real.
- **Pendientes:** localizar DOCX por nombre alternativo o confirmar que no está versionado; inspeccionar primera página del PDF maestro; prueba visual responsive.
- **main:** no se modificó.

## MAN-CP-UX-009 — Portada con panel lateral de contenido
- **Fecha:** 2026-11-30
- **Sesión:** MAN-20261130-S04
- **Rama:** redesign/manual-ux-2026-11-30
- **Tarea:** MAN-UX-009
- **Fase:** Ajuste de portada y navegación inicial
- **Resumen:** se eliminaron las tarjetas/botones de acceso directo a módulos. La portada conserva la imagen original de los vehículos y presenta un único control «Tabla de contenido». Al activarlo, se despliega un panel lateral con introducción y tabla temática de los diez módulos.
- **Archivos:** index.html, assets/css/style.css, assets/js/navigation.js y documentos de gestión.
- **Respaldos:** respaldo_MAN-UX-009/index.html.bak, style.css.bak y navigation.js.bak.
- **Commits de implementación:** 11fe1dc5707d8cab86c28de08a33cfd49f159772; a563b71c30ad77500ce3fe7d9495147625cbc261; 237eaa70e6b64416e72d5da727580efa599d9432.
- **Pruebas:** revisión estática de estructura, selectores y rutas relativas. No se ejecutó navegador real; no se declara validación visual ni funcional.
- **Pendientes:** comprobar carga de los diez módulos desde el índice, apertura/cierre del panel, enlaces profundos, Escape y adaptación móvil/escritorio.
- **Siguiente:** ejecutar prueba visual y funcional de portada y navegación lateral.
- **main:** sin modificaciones.


## MAN-CP-SRC2-001 — Inicio de extracción automatizada
- **Sesión:** MAN-20261130-S02
- **Fecha:** 2026-11-30
- **Fase:** Recuperación documental
- **Tarea:** MAN-SRC-002
- **Rama:** redesign/manual-ux-2026-11-30
- **Estado:** Workflow inicial incorporado; aún pendiente verificar ejecución y artefacto.
- **Commit workflow:** f3878b194567eece9d6870f56da4c3ce9cd4f371
- **Commit registro de tarea:** 78a34793e565d2fa5cccf20d4a407a7f31b5cf34
- **Commit plan:** b8fd3574cc2aaa5a0b4fb315c1bff69fea150e32
- **Pruebas:** ejecución Actions/artefacto pendientes.
- **Siguiente:** verificar ejecución y recuperar output para cotejo.


## MAN-CP-SRC2-002 — Extracción verificada e inicio de auditoría documental
- **Fecha:** 2026-11-30
- **Sesión:** MAN-20261130-S05
- **Tarea:** MAN-SRC-002
- **Rama:** redesign/manual-ux-2026-11-30
- **Run:** 46527226555; job 142231345988; artifact 15430556642 (132 MB; 271 archivos).
- **Resultado:** texto extraído y recuperado de las siete partes DOCX y PDF de 115 páginas. Extracción comprobada; lectura visual íntegra de medios y cotejo editorial no terminados.
- **Hallazgos:** fragmentación/solapamiento de partes; numeración y títulos inconsistentes; terminología y errores lingüísticos por normalizar; cotejo de tablas/figuras pendiente; contenido sobre circuitos críticos requiere revisión de compatibilidad, autorización, salvaguardas y pruebas.
- **Documentos de control:** Auditoría.md, Plan_implementacion_SRC2.md, Tareas_activas.md y CHANGESLOGS.md.
- **Pruebas:** ZIP y archivos de extracción comprobados; no se realizó cotejo completo HTML ni navegador.
- **Pendientes:** mapa de correspondencia fuente-HTML, revisión de figuras/tablas, auditoría de contenido y plan de correcciones.
- **Siguiente:** cotejo por módulo y priorización de discrepancias, sin alterar fuentes originales.


## MAN-CP-SRC2-003 — matriz de cobertura preliminar
- **Fecha:** 2026-11-30; rama redesign/manual-ux-2026-11-30.
- **Avance:** contraste estructural entre los siete DOCX recuperados y diez módulos web; matriz preliminar añadida a Auditoría.md, Plan_implementacion_SRC2.md y Tareas_activas.md.
- **Temas identificados:** fundamentos/modelos, herramientas, recepción, arnés y conexiones, escenarios Smart Key/compatibilidad, pruebas y diagnóstico, desinstalación/reactivación y casos especiales. No se declara cobertura completa ni ausencia definitiva de contenido; cada sección requiere cotejo detallado y visual.
- **Prioridad:** módulos breves 6, 8, 9 y 10 frente a los capítulos extensos de fuente; comprobar asignación y contenido en vez de inferir por tamaño.
- **Seguridad:** revisión de procedimientos de bloqueo/inmovilización, acceso a circuitos y dispositivos de audio condicionada a compatibilidad, autorización, consentimiento y controles de seguridad; evitar convertir el cotejo en guía de intervención no autorizada.
- **Archivos de control actualizados:** Auditoría.md, Plan_implementacion_SRC2.md, Tareas_activas.md. Fuente intacta y main sin modificar.
- **Siguiente:** cotejo granular de módulos 6/8/9/10, asignación de capítulos/figuras, matriz de omisiones y redundancias; posteriormente revisar módulos 1–5 y 7.


## MAN-CP-UX-010-001 — Inicio de ajuste de portada
- Fecha: 2026-11-30; sesión MAN-20261130-S04; rama redesign/manual-ux-2026-11-30.
- Tarea: MAN-UX-010; fase: auditoría/implementación editorial.
- Auditoría previa y plan registrados; respaldo de index.html y style.css creado en respaldo_MAN-UX-010.
- Implementación y validación aún pendientes al momento de este checkpoint.
- main no se modifica.


## MAN-CP-UX-010-002 — Implementación editorial de portada
- **Fecha:** 2026-11-30; sesión MAN-20261130-S04; rama redesign/manual-ux-2026-11-30.
- **Tarea:** MAN-UX-010; fase: implementación y revisión estática.
- **Resultado:** botón «Contenido» con icono hamburger; título centrado en dos líneas; subtítulo actualizado y tres textos retirados. CSS compacto y adaptable.
- **Archivos:** index.html, assets/css/style.css, documentos/gestion/Auditoría.md, Tareas_activas.md, Plan_implementacion_P1.md, CHANGESLOGS.md, checkpoint.md; respaldos index.html.bak y style.css.bak.
- **Commits de implementación:** 0f29b127e3135ee340fe5f6d3ab495f5e8a81fee (HTML), 4abbc43d695be7ec6e4d958a3a0de9169912601c (CSS).
- **Pruebas:** 8/8 comprobaciones estáticas. Sin prueba real de navegador.
- **Pendientes:** validar visualmente y funcionalmente portada/panel en navegador real, móvil y escritorio.
- **main:** no se modificó.


## MAN-CP-UX-011-001 — Registro de auditoría y nueva tarea de portada
- **Fecha:** 2026-11-30.
- **Sesión:** MAN-20261130-S06.
- **Rama:** `redesign/manual-ux-2026-11-30`.
- **Tareas:** MAN-SRC-002 (auditoría documental en curso), MAN-UX-005 (auditoría de imágenes pendiente) y MAN-UX-011 (centrado del título).
- **Recuperación de fuentes:** verificado GitHub Actions run 46527226555, job 142231345988 y artifact 15430556642 (`fuentes-extraidas`, 132,427,924 bytes; 271 archivos; no expirado al momento de la consulta). El artefacto contiene texto extraído del PDF de 115 páginas y siete DOCX I–VII, además de imágenes de páginas/medios.
- **Hallazgos documentales:** se confirma estructura extensa de la fuente para recepción, preinstalación, arnés, conexiones, relés, periféricos, pruebas, cierre, desinstalación, reactivación y diagnóstico. La comparación estructural muestra que los módulos 6, 8, 9 y 10 del sitio son considerablemente breves respecto a los temas amplios de las fuentes; se registra como brecha potencial que requiere cotejo de cada apartado, no como omisión definitivamente demostrada.
- **Seguridad editorial:** los apartados sobre bloqueo/inmovilización y circuitos críticos requieren validación de compatibilidad, autorización, salvaguardas y restauración antes de cualquier reescritura o publicación.
- **MAN-UX-011:** registrada tarea y plan para verificar título «Manual de capacitación / Técnica» centrado en escritorio, tablet y móvil. La inspección estática confirma reglas de centrado, pero no sustituye la prueba visual.
- **Archivos de control:** `Tareas_activas.md`, `Auditoría.md`, `Plan_implementacion_UX011.md`, `CHANGESLOGS.md`, `checkpoint.md`.
- **Pruebas:** inspección estática de `index.html` y CSS; verificación de estado del run, job y artefacto; extracción local del ZIP para confirmar presencia de ocho archivos de texto (PDF + DOCX I–VII). No se ejecutó navegador real ni cotejo editorial línea por línea de todos los módulos.
- **Pendientes:** continuar cotejo granular fuente↔HTML de los diez módulos; revisar texto, tablas, imágenes y secuencias por separado; construir matriz por capítulo/subcapítulo con evidencia; terminar ocho figuras sin inspección de MAN-UX-005; validar responsive y centrado en navegador.
- **Siguiente:** iniciar cotejo exhaustivo del módulo 1 con Parte I y PDF, registrar cada correspondencia, discrepancia, omisión potencial y elemento visual; continuar secuencialmente sin saltar módulos ni capítulos.
- **Estado de rama protegida:** no se modificó `main`.


## MAN-CP-SRC2-004 — Cotejo inicial de módulos y discrepancias de alta prioridad
- **Fecha:** 2026-11-30; sesión MAN-20261130-S06.
- **Rama:** `redesign/manual-ux-2026-11-30`.
- **Tarea:** MAN-SRC-002; MAN-UX-005 continúa pendiente; MAN-UX-011 registrada.
- **Avance:** se comparó texto de Parte I/PDF con módulo 1 y se registraron diferencias. Se revisó estructura y fragmentos de módulos 2–10; se identificaron brechas potenciales y discrepancias técnicas que requieren verificación.
- **Hallazgos prioritarios:** módulo 4 asigna el botón de pánico al pin 12, mientras la tabla fuente lo identifica en el pin 13; módulo 7 presenta descripciones contradictorias de pines 85/86; módulos 6 y 8–10 tienen cobertura muy reducida frente a temas extensos de Parte VII, pendiente de correspondencia granular.
- **Archivos de control:** Auditoría.md, Tareas_activas.md, CHANGESLOGS.md, checkpoint.md.
- **Pruebas:** extracción del artefacto verificada; lectura textual y estructura HTML inspeccionadas; no se ejecutó navegador ni se modificó contenido técnico.
- **Pendientes:** completar módulo 2 figura por figura; módulos 3–5 párrafo por párrafo; cotejar módulos 6–10 con Parte VII; revisar tablas y figuras de fuentes; pruebas visuales y responsive.
- **Siguiente:** continuar el cotejo completo de módulo 2, incluyendo pinout y figuras, y registrar la evidencia antes de pasar al módulo 3.
- **Rama protegida:** sin modificaciones.

## MAN-CP-UX-012-001 — Ampliación de auditoría móvil y corrección inicial de navegación
- **Fecha:** 2026-11-30.
- **Sesión:** MAN-20261130-S07.
- **Rama:** redesign/manual-ux-2026-11-30.
- **Tareas:** MAN-SRC-002 (cotejo documental en curso), MAN-UX-005 (auditoría visual de imágenes en curso), MAN-UX-011 (centrado del título; navegador pendiente), MAN-UX-012 (auditoría móvil y funcional).
- **Hallazgo confirmado:** el cierre del panel en portada cambiaba toggle.textContent, eliminando el SVG de tres líneas y sustituyendo «Contenido» por «Tabla de contenido». Se modificó assets/js/navigation.js para preservar el contenido del botón de portada y actualizar aria-label; los módulos conservan su etiqueta de estado.
- **Riesgos registrados:** carga de índice incompleto sin aviso ante errores fetch; foco/scroll de fondo no gestionados explícitamente; panel fijo y capa de fondo requieren prueba táctil real.
- **Módulo 2:** cotejo de texto de la sección de modelos contra Parte I; confirmadas correspondencias de clasificación, unidades descontinuadas, GV300, GV58LAU y GV75W. Se detecta texto duplicado en «Unidades Descontinuadas», ausencia de un desarrollo textual de la guía rápida y de la descripción individual de todos los pines; algunas funciones pueden estar en imágenes, por lo que la conclusión queda condicionada a inspección de figuras/tablas. Fuente menciona un protocolo de reporte a central/superior ante unidad obsoleta que no aparece en el texto web revisado. El texto fuente también contiene error «GV50Lau» al referirse al GV58LAU, que debe corregirse en una edición controlada si se confirma.
- **Pruebas:** inspección estática de navegación JS, CSS y HTML de portada/módulos 1–2; no se ejecutó navegador móvil ni captura real.
- **Pendientes:** validar corrección de botón en navegador; probar menú en 320–430 px y tablet/escritorio; comprobar panel, teclado, foco, hashes, diez módulos, red y scroll; inspeccionar imágenes GV300 y diagramas; cotejar pinouts/figuras; continuar auditoría granular sin saltar capítulos.
- **No se declara cerrada** ninguna de las tareas anteriores ni completa la auditoría documental/visual.
### MAN-CP-SRC2-006 — cotejo parcial de módulo 3 — 2026-11-30
- Módulo 3: inspección del HTML completo y cotejo contra el índice de Parte I, secciones V y VI. Correspondencias: orden de trabajo, recepción, cliente, identidad, inspección interior/exterior, encendido/testigos, voltaje, baterías y selección de relé.
- Diferencias: el paso fuente «Asegurar el área de trabajo» no se localizó; orden de apartados reestructurado y numeración salta del 4 al 6; «Información del dispositivo GPS» aparece aislado; el bloque de funciones eléctricas depende parcialmente de imágenes/formulario.
- Marcado: hay bloques dentro de párrafos y encabezados h4 que contienen texto largo/subtemas; se requiere normalización semántica y editorial. No se modificó el HTML.
- Figuras: imágenes 7, 8 y 10 inspeccionadas; imágenes 21 y 22 continúan sin contenido binario legible desde el conector y carecen de alt.
- Próximo: resolver las dos imágenes exteriores, terminar cotejo granular y seguir módulo 4. Pruebas visuales reales de móvil y panel lateral siguen pendientes.
### MAN-CP-UX-012-003 — verificación estructural de navegación en diez módulos
- Resultado estático: 10/10 módulos contienen un único botón de navegación, sidebar y contenedor TOC; 10/10 cargan main.js y navigation.js; cero IDs duplicados detectados.
- Acordeones identificados: M1=3, M2=4, M3=1, M4=4, M5=4, M6=3, M7=5, M8=1, M9=2, M10=3. main.js enlaza click, aria-expanded y aria-controls.
- No se confunde consistencia del marcado con prueba de funcionamiento. Quedan pendientes navegador real, viewport móvil, carga fetch, hash, teclado/foco, toque fuera, scroll y capturas.
### MAN-CP-UX-012-004 — corrección de capas del botón de portada
- Hallazgo: overlay de portada z-index 55 cubría el botón de contenido z-index 50 al abrir el panel, impidiendo cerrar desde el propio botón.
- Corrección: assets/css/style.css añade z-index 65 al botón mientras .portal-layout está en estado nav-open; el panel permanece en 60 y el overlay en 55.
- Pendiente: comprobar con taps reales y capturas que botón, panel y overlay se ordenan correctamente en móvil/escritorio.
### MAN-CP-SRC2-007 — módulo 4 revisado y pinout corregido — 2026-11-30
- Revisión estática detallada de modulos/modulo4.html: cuatro secciones, advertencia de soldadura, 16 imágenes y enlaces internos.
- Corrección aplicada: pin de pánico GV300 de 12 a 13 (naranja), sustentada en tabla 3/figura del conector de Parte I y coincidencia con módulo 2. Respaldo íntegro previo: documentos/gestion/respaldo_MAN-SRC2-20261130/modulo4_antes_correccion_pinout.html.
- Hallazgos: numeración visible 10/12/13/20; dudas de aplicabilidad de pinout GV300W/GV310LAU; diferencia Wester Short/Western Union; técnica no validada de expandir terminal con probador de línea; regla de calibres no sustentada; adaptación de terminal de batería; afirmaciones absolutas sobre soldadura; sección de calidad/entrega incompleta respecto a su título.
- Cinco imágenes de contenido sin alt no se describen porque el conector no devolvió bytes visuales; quedan pendientes.
- Próximo: módulo 5 cotejo técnico/seguridad y módulo 6; continuar revisión por apartados y registrar hallazgos antes de cambios.


### MAN-CP-SRC2-008 — módulo 5 revisado y advertencia de batería precisada — 2026-11-30
- Revisión estática de módulo 5: cuatro secciones, 27 imágenes, advertencias y procedimientos de herramientas/seguridad.
- Corrección aplicada en dos párrafos: las decisiones de desconexión/aislamiento dependen del procedimiento del fabricante; no se desconecta automáticamente ni se trabaja energizado si se exige aislamiento. Se advierte no probar circuitos SRS/airbag o líneas sensibles con herramientas no autorizadas. Respaldo íntegro previo: documentos/gestion/respaldo_MAN-SRC2-20261130/modulo5_antes_revision_seguridad.html.
- Hallazgos: encabezados 6/8/9/8.1 desordenados; «Otras Herramientas» vacío; posible figura de testigos del tablero fuera de contexto; instrucciones sobre probador, fibra/coaxial, SRS, lubricante de clips y manipulación de conectores requieren mayor precisión.
- Todas las imágenes contienen atributo alt; queda pendiente validar semántica/orden visual en móvil.
- Próximo: continuar módulo 6 y mapear su cobertura con Parte VII; después revisar módulos restantes, sin cerrar auditoría técnica hasta resolver fuentes y evidencia.

## Archivado automático por continuidad de checkpoints — 2026-11-30

### MAN-CP-SRC2-010 — módulos 8–10 revisados y mapa preliminar 6–10
- M8: una tabla con dos fallas/acciones generales; diagnóstico insuficiente para distinguir GNSS, red celular, SIM, APN, servidor, alimentación y plataforma.
- M9: advertencia de alto voltaje y mención breve de parabrisas térmico; no contiene procedimiento HV, casos Start-Stop ni desarrollo de interferencias. Se mantiene sin cambios por seguridad.
- M10: tres notas genéricas VAG, Toyota/Lexus y BMW/Mini; sin modelo/año ni fuente OEM. Las afirmaciones sobre sleep, batería auxiliar y 15–20 minutos requieren validación específica.
- Mapa preliminar: M6 cobertura parcial probable; M7 contradicciones/seguridad prioritaria; M8 diagnóstico muy escaso; M9 casos especiales insuficientes; M10 particularidades OEM genéricas. No declarar omisiones definitivas hasta completar cotejo de fuente.
- UX: M8=1, M9=2, M10=3 acordeones; M8 tiene tabla de dos columnas. Prueba visual real en móvil sigue pendiente.
- Próximo: completar matriz de trazabilidad contra Partes II–VII, anexos, figuras y tablas; continuar validación de navegación y preparar auditoría de cobertura global.

### MAN-CP-SRC2-011 — trazabilidad Parte VII y brechas confirmadas
- Se revisó la extracción completa de Parte VII (secciones VII, VIII, IX y X) y se contrastó con los módulos 4–10.
- Brechas confirmadas: no hay módulo web equivalente completo para VIII Desinstalación ni IX Reactivación; módulo 8 no contiene el diagnóstico detallado de X (solo dos fallas/acciones frente a diagnóstico de dispositivo, instalación, cliente, batería/consumo, alternador, mediciones, tablas e imágenes); las pruebas posteriores 8.1–8.9 no están reproducidas como bloque de aceptación.
- M6 cubre parcialmente VII.1; M7 parcialmente VII.2.6–2.9; M9 parcialmente VII.7.11; M4 no sustituye la sección de pruebas y aceptación.
- Acción siguiente: construir matriz requisito por requisito con estado, destino web y evidencia; planificar recuperación de VIII, IX, X, incluyendo las 23 imágenes/tablas del bloque de diagnóstico.

### MAN-CP-SRC3-001 — matriz de trazabilidad de Parte VII creada
- Creado `documentos/gestion/Matriz_trazabilidad_fuentes_web.md` con filas para VII.7, VII.8.1–8.9, VIII.1.1–1.11, IX y X.
- Se clasifican como ausentes en módulos 1–10 revisados los procedimientos completos de desinstalación y reactivación; diagnóstico X tiene brecha amplia; checklist de pruebas posteriores 8.1–8.9 no está integrado.
- La matriz se marca inicial, no final: faltan Partes I–VI, páginas/figuras exactas y comprobación de recursos externos.

### MAN-CP-SRC3-002 — matriz de Partes I–VI incorporada
- Matriz extendida a Partes I–VI, además del bloque Parte VII previo. Incluye requisitos fuente y destinos web localizados, estado parcial/ausente/validación y acciones pendientes.
- Se registra que la fuente presenta errores de numeración y referencias; no se normalizará por inferencia.
- Próximo: cotejar cada fila con texto, figuras, tablas y formularios originales; validar especialmente señales/cortes y seguridad; revisar recursos visuales y completar el mapa antes de proponer reorganización.


### MAN-CP-UX-012-005 — mejoras de accesibilidad del panel móvil
- Se respaldaron navigation.js y style.css antes de editar.
- navigation.js: aria-hidden, foco inicial, ciclo Tab/Shift+Tab, Escape con retorno de foco, aviso cuando falla la carga de módulos.
- style.css: bloqueo de scroll de fondo en móvil mientras el panel está abierto.
- Inspección estática de breakpoints y capas; prueba visual/táctil en navegador todavía no ejecutada.


## Archivado automático — 2026-11-30

### MAN-CP-SRC2-012 — ampliación de revisión del módulo 3
- Hallazgos: falta paso explícito de asegurar área; numeración 4→6; campo de dispositivo GPS aislado; estructura HTML inválida en flujo inicial; imágenes 21/22 sin alt; métodos de estimación de voltaje poco fiables; falta diferenciación de vehículos con freno electrónico, híbridos/EV.
- No se modificó el módulo 3; pendiente cotejo exacto con formularios y figuras fuente.



### MAN-CP-UX-012-006 — protección de scroll táctil interno
- Revisión de riesgo del cambio móvil detectó que `touch-action:none` en body podía impedir el desplazamiento interno del panel. Se retiró y se mantuvo solo `overflow:hidden` para el fondo. Respaldo: documentos/gestion/respaldo_MAN-UX-012-20261130/style_antes_ajuste_touch_scroll.css.
- Pendiente comprobar scroll táctil interno y fondo en dispositivo/navegador real.



### MAN-CP-SRC2-013 — corrección semántica inicial del módulo 3
- Se corrigió HTML inválido que contenía h3 y div dentro de p en el bloque introductorio; se separaron elementos de bloque sin alterar el sentido del texto. Respaldo: documentos/gestion/respaldo_MAN-SRC2-20261130/modulo3_antes_correccion_semantica.html.
- Continúa pendiente revisar imágenes 21/22, formularios, secuencia/numeración y criterios de seguridad/voltaje. No se cierra el módulo.




## Archivado automático — 2026-11-30

### MAN-CP-UX-012-007 — estado ARIA responsive del panel
- Se detectó que aria-hidden=true al inicializar ocultaba semánticamente el panel también en escritorio, donde permanece visible. Se corrigió según breakpoint y se añadió limpieza del estado móvil al cambiar a escritorio. Respaldo: documentos/gestion/respaldo_MAN-UX-012-20261130/navigation_antes_aria_desktop.js.
- Pruebas reales con lector de pantalla y cambio de orientación siguen pendientes.




### MAN-CP-SRC4-001 — corrección editorial puntual del módulo 5
- **Fecha:** 2026-11-30
- **Rama:** redesign/manual-ux-2026-11-30
- **Tarea:** MAN-SRC-004 / MAN-UX-001
- **Estado:** aplicadas cinco correcciones ortográficas/gramaticales evidentes en módulo 5; no se modificaron recomendaciones eléctricas ni contenido de seguridad.
- **Archivos:** `modulos/modulo5.html`; respaldo exacto `documentos/gestion/respaldo_MAN-SRC2-20261130/modulo5_antes_correccion_editorial.html`; auditoría, tareas y changelog actualizados.
- **Pruebas:** coincidencia de los cinco textos objetivo antes de la edición; respaldo creado antes de modificar; cambios limitados a esos fragmentos.
- **Pendientes:** cotejar numeración 6/8/9/8.1 con fuente maestra; resolver encabezados sin desarrollo; revisar estructura semántica y contenido técnico contra fuente; prueba visual real pendiente.
- **Siguiente:** continuar auditoría detallada del módulo 5 y seguir con el cotejo de contenido/figuras sin completar huecos por inferencia.





## Archivado automático — 2026-11-30

### MAN-CP-SRC5-001 — auditoría estructural del módulo 4
- **Fecha:** 2026-11-30
- **Rama:** redesign/manual-ux-2026-11-30
- **Tarea:** MAN-SRC-005 / MAN-UX-005
- **Estado:** revisión estática de encabezados e imágenes completada; no se modificó el HTML del módulo.
- **Hallazgos:** cuatro apartados con numeración 10/12/13/20; cinco de 16 imágenes sin alt: m2_empalmes_3.png, m2_empalmes_6.png, m2_uso_de_terminales_remachables_2.png, m2_uso_de_terminales_remachables_4.png y m2_uso_de_terminales_remachables_7.png.
- **Archivos:** Auditoría.md, Tareas_activas.md, CHANGESLOGS.md.
- **Pruebas:** inventario estático de encabezados y etiquetas img; sin inspección visual de los cinco binarios ni cotejo con fuente.
- **Pendientes:** inspección visual, textos alternativos precisos, cotejo de numeración y revisión técnica contra la fuente maestra.
- **Siguiente:** continuar con la inspección de módulos y activos gráficos, priorizando los que aún carecen de alt.





### MAN-CP-SRC6-001 — auditoría de continuidad de módulos 5 y 6
- **Fecha:** 2026-11-30
- **Rama:** redesign/manual-ux-2026-11-30
- **Estado:** revisión estática de continuidad y alcance completada; no se modificaron los HTML.
- **Módulo 5:** identificados cuatro subtítulos que requieren jerarquía semántica; frase dividida alrededor de una imagen; contenedores vacíos; dos encabezados sin desarrollo; afirmación sobre identificación visual/táctil de cables requiere matiz y cotejo.
- **Módulo 6:** tres apartados breves (herramientas, procedimiento general y prevención de daños), sin figuras; faltan validar contra fuente los criterios de parada, protección de conectores, fijaciones y comprobación final.
- **Archivos:** Auditoría.md, Tareas_activas.md, CHANGESLOGS.md.
- **Pruebas:** lectura completa de modulo5.html y modulo6.html; inventario de encabezados, imágenes y contenedores vacíos. No se ejecutó navegador ni se cotejó el PDF maestro.
- **Nota:** se intentó preparar una normalización semántica automatizada del módulo 5, pero las coincidencias exactas fueron insuficientes; la operación se canceló antes de crear respaldo o modificar archivos.
- **Siguiente:** corregir módulo 5 con cambios manuales de alcance pequeño, después de localizar la fuente; cotejar módulo 6 y continuar con módulo 7.






## Archivado automático — 2026-11-30

### MAN-CP-SRC7-001 — auditoría prioritaria del módulo 7
- **Fecha:** 2026-11-30
- **Rama:** redesign/manual-ux-2026-11-30
- **Estado:** auditoría estática de relés y señales completada; no se modificó contenido técnico.
- **Inventario:** cinco encabezados desplegables; siete imágenes; una sin alt (`m2_configuracion_del_relee_4.png`).
- **Hallazgos críticos:** contradicción en polaridad/conexión 85/86; configuración básica y variante L200 2025 difieren; prueba de corte de cable sospechoso; simulación de cierre con destornillador en pestillo; afirmación ambigua de corte de arranque como estrategia más segura en carretera; recomendaciones de intervención Push Start no universales.
- **Pendiente:** validación con diagrama y procedimiento OEM por vehículo, referencia del relé, aprobación del responsable técnico y revisión de seguridad. No implementar cambios por inferencia.
- **Pruebas:** lectura estática de HTML, encabezados, contexto de imágenes y texto. Sin prueba eléctrica, cotejo del PDF maestro ni navegador.
- **Siguiente:** continuar revisión de módulos 8–10 y ampliar trazabilidad de las discrepancias de seguridad para resolverlas antes de publicar.








## Archivado automático — 2026-11-30

### MAN-CP-SRC8-001 — revisión ampliada de módulos 8–10
- **Fecha:** 2026-11-30.
- **Rama:** redesign/manual-ux-2026-11-30.
- **Estado:** auditoría estática de los tres HTML completada; no se modificó contenido técnico.
- **Módulo 8:** tabla con dos fallas genéricas; faltan ramas para separar problemas GNSS, alimentación, red celular, SIM/APN, servidor y plataforma.
- **Módulo 9:** advertencia sobre cables naranjas HV sin procedimiento de actuación seguro ni límites de intervención; caso de parabrisas térmico sin diagnóstico/evidencia ampliada.
- **Módulo 10:** notas VAG, Toyota/Lexus y BMW/Mini requieren fuente OEM por modelo/año; no convertirlas en reglas universales.
- **Navegación:** destinos #intro_manual_borrador_i de M8/M9 no están declarados localmente; verificar navegación global. M10 no contiene enlace de retorno equivalente.
- **Pruebas:** HTML completo inspeccionado; sin navegador, prueba responsive ni validación OEM.
- **Siguiente:** cotejar requisitos y recursos de Partes II–VII con la matriz maestra, revisar anexos y figuras, y resolver enlaces con prueba funcional antes de cambios.








### MAN-CP-SRC8-002 — trazabilidad detallada y revisión de navegación
- Se amplió Matriz_trazabilidad_fuentes_web.md con requisitos específicos para pérdida GNSS, falta de reporte, saltos/retrasos, fallas de relé, sistemas HV/híbridos, parabrisas térmico y notas OEM VAG/Toyota/BMW.
- Se inspeccionó assets/js/navigation.js: el listener de enlaces del TOC no intercepta los enlaces «Volver al Índice» dentro del contenido. Los hashes no encontrados no se resuelven mediante navigateToHash. Se registra como pendiente funcional; no se modificó el script.
- M8/M9 usan #intro_manual_borrador_i sin destino local; falta verificar el destino correcto del índice global y realizar prueba de navegador. M10 carece de retorno equivalente.
- Los DOCX de Partes I–VII y el PDF se localizaron en documentos/fuentes. Aún faltan referencias exactas de página, párrafo, tabla y figura para cerrar cada fila; no se inventaron referencias.
- **Próximo:** continuar cotejo granular de la matriz con fuente primaria, empezando por Parte VII/X y los casos de diagnóstico; después revisar anexos y elementos visuales. Mantener bloqueadas las instrucciones de alto voltaje, relés y particularidades OEM hasta validación autorizada.









## Registros archivados por límite de 30 checkpoints

### MAN-CP-SRC11-002 — inspección visual inicial de los 23 medios de Parte VII
- **Fecha:** 2026-11-30.
- **Estado:** hoja de contacto completa y revisión visual individual de los 23 medios; mapeo exacto a párrafos y validación técnica pendientes.
- **Hallazgos:** micrófono en zonas de techo/visera con riesgo de interferencia con airbags; requisito de consentimiento y aviso de audio no explicitado. Puntas metálicas en conectores con riesgo de deformación/corto. Secuencia de prueba de fusibles incompleta en condiciones. Tabla de amperajes y elementos protegidos demasiado general. Algunos medios (15, 17, 19) carecen de contexto suficiente para ser ejemplo normativo.
- **Documentación:** Auditoría.md y Matriz_trazabilidad_fuentes_web.md actualizados; Tareas_activas_2.md ampliado; changelog actualizado.
- **Sin cambios de producto:** no se modificó HTML, CSS, JS ni fuente original; no se añadieron alt ni se sustituyeron imágenes.
- **Siguiente:** mapear orden de inserción y relación imagen-párrafo; continuar cotejo exhaustivo de los párrafos 1–141 de Parte VII y después el resto del documento.









### MAN-CP-SRC11-003 — cotejo de procedimientos Parte VII (8.1–X)
- **Fecha:** 2026-11-30. **Rama:** `redesign/manual-ux-2026-11-30`.
- **Avance:** leídas y cotejadas las líneas 142–901 del DOCX Parte VII y las páginas PDF 104–115 para desinstalación, reactivación y diagnóstico.
- **Hallazgos:** probador incandescente sin límites de aplicación suficientes; estados LED no ligados a modelo/firmware; privacidad de IMEI/SIM/fotos y canales de monitoreo; desinstalación VIII y reactivación IX ausentes en web; M8 insuficiente frente a X.1–X.3.4b; numeración duplicada 2.4 y punto de lista vacío en fuente; referencia al pin 85 requiere cotejo con M7.
- **Archivos actualizados:** Auditoría.md, Matriz_trazabilidad_fuentes_web.md, Tareas_activas_2.md, CHANGESLOGS.md.
- **Sin cambios:** ningún HTML/CSS/JS ni fuente original modificado.
- **Siguiente:** auditar líneas 1–141 de Parte VII y seguir con Partes I–VI; no omitir imágenes ni tablas.











## Registro archivado por límite de 30 checkpoints

### MAN-CP-SRC11-004 — periféricos y normas generales de Parte VII
- **Fecha:** 2026-11-30. **Rama:** `redesign/manual-ux-2026-11-30`.
- **Avance:** cotejadas líneas 1–141 de Parte VII contra módulos 2, 4, 5, 7, 9 y 10.
- **Hallazgos:** falta procedimiento completo para parlante, buzzer y sensores; texto de sensor de temperatura incompleto; privacidad/consentimiento de micrófono no resuelta; posibles ubicaciones en zona de airbags; checklist final web incompleto; relés/bloqueo con validación crítica pendiente.
- **Archivos:** Auditoría.md, Matriz_trazabilidad_fuentes_web.md, Tareas_activas_2.md, CHANGESLOGS.md.
- **Sin cambios de código:** no se modificaron módulos, estilos, scripts ni fuentes.
- **Siguiente:** iniciar cotejo exhaustivo de Partes I–VI y continuar la matriz con párrafos, figuras, tablas y formularios, sin omisiones.










## Registro archivado por límite de 30 checkpoints

### MAN-CP-SRC11-005 — inicio de auditoría de Parte I
- **Fecha:** 2026-11-30. **Rama:** redesign/manual-ux-2026-11-30.
- **Avance:** cotejo inicial de Parte I líneas 87–138 contra M1; no se modificó contenido.
- **Hallazgos:** discrepancia ©2026 fuente vs 2025 web; presaberes y glosario no trazados uno a uno; «triangulación» GNSS requiere precisión; siete competencias parcialmente representadas; comandos SMS/A-GPS/LBS/PWM/Add-a-Fuse añadidos sin procedencia confirmada; numeración de glosario inconsistente.
- **Archivos:** Auditoría.md, Matriz_trazabilidad_fuentes_web.md, Tareas_activas_2.md, CHANGESLOGS.md.
- **Siguiente:** continuar cotejo de modelos y pines (Parte I líneas 139–175 y Parte II), después herramientas (Parte I/II) y formularios/recepción (Parte III).










## Registro archivado por límite de 30 checkpoints

### MAN-CP-SRC11-006 — modelos, pinouts y medios de Parte I
- **Fecha:** 2026-11-30. **Rama:** redesign/manual-ux-2026-11-30.
- **Avance:** cotejadas líneas 139–175 de Parte I y 14 imágenes legibles contra M2.
- **Hallazgos:** etiqueta de GV300 parece indicar 8–32 V mientras texto/M2 indican 8–36 V; GV58 muestra entradas/salidas programables que M2 asigna a funciones fijas; GV75W muestra 11 conductores y M2 solo documenta cuatro; IP67 y retiro de conector requieren ficha/procedimiento OEM; secuencia GND primero sin respaldo fuente.
- **Sin cambios:** M2 y los pinouts permanecen intactos hasta validación.
- **Siguiente:** continuar auditoría de herramientas (Parte I/II) y formularios/recepción (Parte III), con imágenes y tablas.










## Registro archivado por límite de 30 checkpoints

### MAN-CP-SRC11-007 — herramientas y preparación logística
- **Fecha:** 2026-11-30. **Rama:** redesign/manual-ux-2026-11-30.
- **Avance:** cotejadas Parte I líneas 176–224 y Parte II líneas 1–132 con M5; búsqueda estática de multímetro/probador en los diez HTML.
- **Hallazgos:** M5 incluye cinco categorías de herramientas, pero no desarrolla multímetro ni inventario logístico; fuente tiene método de corriente incompleto y ambigüedad sobre uso de probador incandescente.
- **Pendientes:** inspeccionar los 33 medios de Parte II, mapear kit logístico, validar instrumentos y revisar herramientas avanzadas de README contra fuentes.
- **Sin cambios:** ningún HTML ni archivo de fuente modificado.









## Registro archivado por límite de 30 checkpoints

### MAN-CP-GOV-001 — normas, README y control de tareas
- **Fecha:** 2026-11-30. **Rama:** redesign/manual-ux-2026-11-30.
- **Normas:** NORMAS_DESARROLLO.md, Normas_repositorio.md y README.txt leídos completos.
- **Gestión:** Tareas_activas.md supera 10,000 caracteres; Tareas_activas_2.md está en 9,905 caracteres; creada Tareas_activas_3.md para próximos registros. checkpoint.md mantiene 30 registros; MAN-CP-SRC2-005 se conserva en checkpoint_historico.md.
- **README:** todas las casillas están marcadas [x], pero el cotejo actual evidencia brechas de contenido y pruebas no ejecutadas. No se editó README.
- **Limitación:** no hay búsqueda web disponible; no se inventan fuentes OEM. Navegador real no ejecutado.
- **Sin cambios de producto:** no se modificaron HTML, CSS, JS ni fuentes.
- **Siguiente:** continuar Partes II–III: formularios, recepción, inspección, testigos, comunicación con cliente; contrastar cada elemento con M3/M5 y recursos gráficos.










## Registro archivado por límite de 30 checkpoints

### MAN-CP-SRC11-008 — recepción, inspección y preinstalación
- **Fecha:** 2026-11-30. **Rama:** redesign/manual-ux-2026-11-30.
- **Avance:** cotejadas Parte II líneas 133–168 y Parte III líneas 1–86 contra M3; localizadas páginas PDF 30, 32 y 37.
- **Hallazgos:** M3 no incluye teléfono de contacto, formulario ControlCar ni higiene/limpieza; hay discrepancia de numeración; «tacómetro» mal usado como indicador de voltaje; brillo de probador no mide voltaje; tipos de cable no deben identificarse solo por aspecto/tacto; falta detalle para automática/híbrida/EV.
- **Imágenes:** dos imágenes M3 sin alt inspeccionadas: dos relés con tensiones nominales diferentes y diagrama coaxial/fibra; contenido técnico por validar.
- **Sin cambios:** M3, CSS, JS y fuentes no modificados.
- **Siguiente:** continuar inspección visual de medios Parte II–III y cotejo de preinstalación/arnés/relé.










## Registro archivado por límite de 30 checkpoints

### MAN-CP-SRC11-009 — desmontaje, arnés y relé
- **Fecha:** 2026-11-30. **Rama:** redesign/manual-ux-2026-11-30.
- **Avance:** cotejadas Parte III líneas 87–169 contra M4, M6 y M7.
- **Hallazgos:** M6 parcial en desmontaje; M4 parcial en arnés/tendido; calibres 16/22 AWG requieren especificación de corriente/longitud; pin 85/86 se contradice; configuración L200 2025 contiene conflicto entre puente 30–86 y 30–85.
- **Riesgos:** no interpretar corte como apagado seguro durante marcha; ubicaciones de circuito no universales; validar SRS/HV y OEM antes de desmontar/intervenir.
- **Sin cambios:** no se modificó HTML ni fuentes.
- **Siguiente:** inspeccionar diagramas y recursos visuales de Parte III/IV y continuar cotejo de relés y cortes sin omitir subapartados.


## Registro archivado por límite de 30 checkpoints

### MAN-CP-SRC11-010 — corte, relés, motocicletas y periféricos
- **Fecha:** 2026-11-30. **Rama:** redesign/manual-ux-2026-11-30.
- **Avance:** leídas Partes IV–VI; cotejo inicial contra M4/M7/M9/M10.
- **Hallazgos:** riesgos de prueba de corte con motor en marcha; corte de bomba/ignición/Push Start/BCM/CDI; uso de probador en circuitos sensibles; fusible 10A+ sin dimensionamiento; pestillo simulado con desarmador; contradicción 85/86; lista de vehículos restringidos sin año/versión; confusión GNSS vs 2G.
- **Bloqueo:** no editar ni publicar procedimientos de corte/inmovilización hasta validación OEM, política de operación segura y aprobación técnica.
- **Sin cambios:** no se modificó M4, M7, M9, M10 ni fuentes.
- **Siguiente:** inspección visual de diagramas de Partes IV–VI y continuar cotejo de recursos gráficos de Partes II–III.

## Registro archivado por límite de 30 checkpoints

### MAN-CP-SRC11-011 — Parte III, recepción y preinstalación
- **Fecha:** 2026-11-30. **Rama:** redesign/manual-ux-2026-11-30.
- **Fuente:** PDF recortado de 17 páginas, numeración impresa 21–37; M3 blob 697f3098379e6728f5a164221a7ae829cb035a29.
- **Avance:** cotejadas las 17 páginas, texto, imágenes fuente y 22 etiquetas IMG de M3.
- **Hallazgos:** VIN no localizado; omisión de advertencia de batería y topología serie/paralelo; limpieza p.37 ausente; conflicto Smart Key una/dos pulsaciones en fuente; flujo M3 mezcla recepción con instalación; dos imágenes exteriores sin alt; brillo de probador no es medición cuantitativa.
- **Sin cambios:** M3 intacto.
- **Siguiente:** inspección visual de imágenes/formulario y cotejo uno por uno de las funciones p.29; continuar auditoría Parte II sin omitir figuras.

## Registro archivado por límite de 30 checkpoints

### MAN-CP-GOV-002 — Manual fuente unificado, fragmentos no modulares
- **Fecha:** 2026-11-30. Aclaración explícita del usuario: Partes I–VII son fragmentaciones para carga en GitHub; no equivalen necesariamente a módulos.
- Método: cotejar el manual como obra continua, mapear secciones/páginas/figuras por contenido y continuidad, no por nombre de archivo; no reorganizar módulos web siguiendo el fragmentado.
- Registrar cruces, lagunas, duplicaciones y orden original entre fragmentos; la estructura pedagógica se determina a partir del manual completo.

## Registro archivado por límite de 30 checkpoints

### MAN-CP-SRC11-012 — M3, segunda pasada editorial
- **Fecha:** 2026-11-30. Rama redesign/manual-ux-2026-11-30.
- **Avance:** reinspección textual de HTML de M3, recepción, encendido, voltaje, testigos, funciones e inspección interior.
- **Hallazgos:** encabezados h4 mezclan título y contenido; listas concatenadas en párrafos; numeración 4→6; VIN ausente; Smart Key y encendido no condicionados a OEM; «tacómetro» usado como indicador de voltaje; brillo del tester como orientación; explicación de paralelo ambigua; lista de funciones no es checklist de estados/evidencia; interior parcialmente cotejado.
- **Sin cambios:** M3 y archivos de contenido intactos.
- **Siguiente:** inspección completa de cada grupo de función, imágenes/figuras de la Parte III y fuentes restantes, reconstruyendo continuidad entre fragmentos. Cerrar matriz de cobertura antes de editar módulos.

## Registro archivado por límite de 30 checkpoints

### MAN-CP-SRC11-013 — revisión final de M3: exterior y comunicación
- **Fecha:** 2026-11-30. Se revisó el final de M3, inspección exterior, comunicación de resultados, firma y punto de inicio.
- **Hallazgos:** imágenes 21/22 sin alt; lista exterior (carrocería, faros, retrovisores, insignias, llantas y repuesto) concatenada; informe/contacto/firma en párrafo; el flujo inicial adelanta instalación y comandos antes de finalizar la recepción; falta un registro claro de autorización/traspaso.
- **Sin cambios:** no se editó M3; imágenes requieren inspección visual y el orden requiere cotejo con fuente continua.
- **Continuación:** completar matriz de cobertura de Partes II–VI y visuales, resolver trazabilidad, revisar consistencia entre módulos, recursos, referencias y pruebas; mantener validaciones técnicas/OEM bloqueadas.


## Registro archivado por límite de 30 checkpoints

### MAN-CP-UX-AUD-041 — inventario de imágenes y rutas
- 2026-12-01. Revisión de inventario/rutas de imágenes, reconfirmación del hallazgo MAN-UX-AUD-039; sin modificaciones funcionales.


## Registro archivado por límite de 30 checkpoints

### MAN-CP-UX-AUD-015 — revisión estática de enlaces
- **Fecha:** 2026-11-30. Se contrastaron rutas href/src y anchors en los diez módulos contra árbol de rama y `index.html`.
- **Hallazgo:** 16 enlaces `#intro_manual_borrador_i` sin destino en M2–M9 (M2:3, M3:1, M4:4, M5:4, M7:1, M8:1, M9:2). `navigation.js` no intercepta estos enlaces de retorno de contenido, solo links del TOC.
- **Resultado:** no se detectaron recursos relativos de archivo inexistentes en el tree. No equivale a verificación de navegador/network.
- **Sin cambios a HTML.** Siguiente: revisar destinos de retorno, links, hash y navegación dinámica en entorno de prueba, además de cobertura de contenido.










## Registro archivado por límite de 30 checkpoints

### MAN-CP-UX-AUD-016 — auditoría CSS estática
- **Fecha:** 2026-11-30. Revisión de reglas CSS responsive, figuras, tablas, panel y preferencias de movimiento.
- **Hallazgos:** tablas sin overflow wrapper explícito; accordion sin regla específica de wrap para textos extensos; figuras flotantes/secuencias requieren comprobación visual; `prefers-reduced-motion` en CSS no asegura que `scrollIntoView({behavior:'smooth'})` del JS respete la preferencia; contraste no probado.
- **Sin cambios CSS.** No se ha ejecutado browser, test Android, zoom ni auditoría WCAG.
- **Siguiente:** comprobar comportamiento real y contrastar tablas/títulos/figuras en viewport móvil/desktop; revisar JS para reduced-motion y enlaces.









## Registro archivado por límite de 30 checkpoints

### MAN-CP-UX-AUD-017 — revisión de alt e IDs
- **Fecha:** 2026-11-30. Revisión de las etiquetas img e IDs de M1–M10, diferenciando alt ausente y alt vacío.
- **Confirmado:** ocho imágenes sin atributo alt (M3:2, M4:5, M7:1). Diez warning_icon con alt vacío, apropiado si son decorativos y la advertencia se expresa en texto. No se detectaron IDs duplicados.
- **Corrección de método:** conteo anterior de imágenes M1 era incompleto; se retira como cifra fiable.
- **Sin cambios.** Alt-text requiere inspección visual de recursos; browser test pendiente.









## Registro archivado por límite de 30 checkpoints

### MAN-CP-UX-AUD-018 — movimiento reducido en navegación
- **Fecha:** 2026-11-30. Se inspeccionaron llamadas JS a scroll suave.
- **Hallazgo:** `navigation.js` y `main.js` solicitan `scrollIntoView` con behavior smooth y no consultan explícitamente preferencia reduced-motion. CSS no sustituye la opción JS explícita.
- **Acción:** respetar `prefers-reduced-motion` en helper de scroll y verificar navegación/accordion en ambos modos.
- **Sin cambios JS;** inspección estática.









## Registro archivado por límite de 30 checkpoints

### MAN-CP-UX-AUD-019 — asociación de acordeones
- **Fecha:** 2026-11-30. Comprobación textual aproximada de asociación accordion/panel en M1–M10.
- **Resultado:** 29 controles, ninguno con pareja cuestionable detectada por regex (M1:3, M2:4, M3:1, M4:4, M5:4, M6:3, M7:5, M8:1, M9:2, M10:3).
- **Limitación:** no confirma DOM válido, apertura/cierre, foco ni browser test. Sin cambios.
