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


## Registros archivados por límite de 30 checkpoints

### MAN-CP-UX-AUD-020 — jerarquía semántica de encabezados
- **Fecha:** 2026-11-30. Extracción de headings h1–h6 de los diez HTML.
- **Hallazgo:** sidebar h2 «Contenido del manual» precede h1 principal; M2/M3/M4/M7 saltan h1→h3; M5/M8 h1→h4; M7 utiliza h5; M3 h4 contienen texto explicativo; M6/M9/M10 tienen estructura de encabezados escasa.
- **Acción:** separar estructura del sidebar y contenido, normalizar headings semánticos, convertir texto de encabezados largos en cuerpo/listas y cotejar módulos escasos. Validar con lector de pantalla/browser.
- **Sin cambios HTML.** Análisis estático, no WCAG test.






### MAN-CP-UX-AUD-021 — índice lateral y granularidad
- **Fecha:** 2026-11-30. Revisión de selector de temas en navigation.js y granularidad de M3.
- **Hallazgo:** el TOC solo extrae botones accordion. M3 agrupa recepción, inspección y comunicación en un único bloque, por lo que no permite navegación directa a subetapas internas.
- **Acción:** evaluar anchors internos selectivos para bloques largos; no sobrecargar índice ni mapear archivos fuente a módulos por fragmentación. Sin cambios.





### MAN-CP-UX-AUD-022 — ID de paneles y ARIA
- **Fecha:** 2026-11-30. Revisión estática de botones accordion y paneles inmediatos.
- **Hallazgo:** paneles sin ID en M6 (3), M7 (3 de 5), M10 (3); `main.js` asigna `aria-controls` solo si ID de panel existe. En estos casos la relación de control no se genera.
- **Acción:** añadir IDs estables y únicos y verificar ARIA en apertura/cierre, TOC/hash y lector de pantalla.
- **Sin cambios HTML/JS.**





### MAN-CP-UX-AUD-023 — tablas
- **Fecha:** 2026-11-30. Se localizaron tablas HTML de M1 y M8 y se revisó estructura básica.
- **Resultado:** ambas tienen encabezados `th` y cuerpo `td`; M1 tiene 4 columnas, M8 2. CSS no define estrategia explícita de overflow horizontal o layout móvil.
- **Acción:** probar en móvil/zoom, preservar relaciones encabezado-celda y ajustar responsive. Sin cambios.




### MAN-CP-UX-AUD-024 — consistencia de matriz
- **Fecha:** 2026-11-30. Revisión de IDs/rangos duplicados en matriz de trazabilidad.
- **Hallazgo:** rangos 367–464, 465–481, 806–829, 830–855 y 856–880 aparecen en más de un bloque. Se mantienen notas de ampliación que recapitulan contenido; falta distinguir claramente matriz consolidada de historial de auditoría.
- **Acción:** mantener una matriz consolidada por ID/estado/evidencia, preservando notas históricas por separado.
- **Sin cambios de matriz.**



### MAN-CP-UX-AUD-025 — límite de fuentes
- **Fecha:** 2026-11-30. Se intentó fetch de DOCX Parte II–VI por GitHub y búsquedas de Library.
- **Resultado:** DOCX devolvió contenido vacío por acceso binario; Library search no localizó originales. Hay extractos y revisiones previas, pero no se acredita cotejo exhaustivo de cada página/figura del DOCX original.
- **Bloqueo:** recuperar fuentes en formato accesible para finalizar auditoría completa. No afirmar cierre total hasta revisar material fuente restante.
- **Sin cambios a HTML/fuentes.**


### MAN-CP-UX-AUD-026 — panel móvil y foco
- **Fecha:** 2026-12-01. Lectura directa del código de navegación móvil.
- **Hallazgo:** panel fijo/backdrop/trap manual sin semántica de diálogo declarada; cierre por click exterior no restaura foco. Revisión estática.
- **Acción:** revisar role/modal y foco; validar lector de pantalla y browser real. Sin cambios.

### MAN-CP-UX-AUD-027 — scroll y reduced-motion
- **Fecha:** 2026-12-01. Confirmación directa en `navigation.js` y `main.js` de `scrollIntoView` smooth explícito.
- **Hallazgo:** la preferencia CSS reduced-motion no modifica la opción explícita JS.
- **Acción:** helper compartido o condición para reduced-motion. Sin cambios.


### MAN-CP-UX-AUD-028 — enlace de salto
- **Fecha:** 2026-12-01. Revisión estática de estructura M1–M10.
- **Hallazgo:** los módulos incluyen `<main>` y navegación, pero no skip link detectado.
- **Acción:** incorporar enlace accesible para saltar al contenido, con foco visible y comprobación. Sin cambios.


### MAN-CP-UX-AUD-029 — toggle del panel
- **Fecha:** 2026-12-01. Revisión estática directa de `navigation.js`.
- **Hallazgo:** actualización de `textContent` destruye icono/markup en módulo; portada conserva icono; ARIA desktop requiere sincronización.
- **Acción:** uniformar icono, label y ARIA; sin cambios.


### MAN-CP-UX-AUD-030 — script de layout de imágenes
- **Fecha:** 2026-12-01. Inspección estática de `assets/js/image-layout.js`.
- **Resultado:** agrupación de imágenes consecutivas y alternancia float por parent; no se detectó defecto concreto en el script. Validar orden DOM/visual, captions y responsive.
- **Sin cambios al código.**


### MAN-CP-UX-AUD-031 — cotejo de seguridad del área de trabajo en M3
- **Fecha:** 2026-12-01. **Rama:** `redesign/manual-ux-2026-11-30`.
- **Tarea:** MAN-UX-AUD-031.
- **Fuente:** `Modulo 1.pdf`, página impresa 25 (página 5 del archivo), sección «3. Asegurar el área de trabajo» e infografía.
- **Hallazgo:** M3 no contiene el paso ni las cinco comprobaciones: estacionamiento correcto, apertura completa de puertas, área sin tránsito peatonal, ausencia de reparación/lavado/instalación simultánea y capacidad de encendido.
- **Archivos documentales:** Auditoría.md, Matriz_trazabilidad_fuentes_web.md, Tareas_activas_4.md, CHANGESLOGS.md y checkpoint.md.
- **Sin cambios funcionales:** no se modificaron HTML/CSS/JS ni fuentes.
- **Pruebas:** cotejo de texto e imagen de página PDF; revisión estática de M3. Sin navegador real.
- **Limitación:** el DOCX Parte III sigue devolviendo contenido vacío desde GitHub; el hallazgo se basa en el PDF auxiliar y no cierra el cotejo integral.
- **Siguiente:** revisar las figuras y controles de funciones del vehículo en las páginas 26–31; continuar con herramientas y fuentes de Partes II–III, registrando omisiones individualmente.


### MAN-CP-UX-AUD-032 — cotejo de inspección visual interior en M3
- **Fecha:** 2026-12-01. **Rama:** `redesign/manual-ux-2026-11-30`.
- **Tarea:** MAN-UX-AUD-032.
- **Fuente:** `Modulo 1.pdf`, página impresa 26 (página 6 del archivo), apartado 4 e infografía.
- **Hallazgo:** M3 contiene una inspección física parcial posterior, pero omite el alcance de inspección visual inicial de ocho componentes interiores, la revisión de pertenencias visibles del cliente y el registro fotográfico explícito de anomalías/daños/faltantes en la orden.
- **Archivos documentales:** Auditoría.md, Matriz_trazabilidad_fuentes_web.md, Tareas_activas_4.md, CHANGESLOGS.md y checkpoint.md.
- **Sin cambios funcionales:** no se modificaron HTML/CSS/JS ni fuentes.
- **Pruebas:** lectura de texto e inspección visual de página PDF; contraste estático con M3. Sin navegador real.
- **Limitación:** el DOCX Parte III sigue devolviendo contenido vacío desde GitHub; el hallazgo se apoya en PDF auxiliar.
- **Siguiente:** cotejar las funciones del vehículo y los testigos de las páginas 28–29, y después la inspección física exterior de páginas 30–31.


### MAN-CP-UX-AUD-033 — cotejo de inspección exterior en M3
- **Fecha:** 2026-12-01. **Rama:** `redesign/manual-ux-2026-11-30`.
- **Tarea:** MAN-UX-AUD-033.
- **Fuente:** `Modulo 1.pdf`, página impresa 31 (página 11 del archivo), sección 10.2 e infografía.
- **Hallazgo:** el texto de M3 no explicita la revisión de parabrisas delantero/trasero, VIN, defensas, guardafangos, copas, esquinas, paneles con daños y luces de freno/reversa que aparecen en la fuente.
- **Archivos documentales:** Auditoría.md, Matriz_trazabilidad_fuentes_web.md, Tareas_activas_4.md, CHANGESLOGS.md y checkpoint.md.
- **Sin cambios funcionales:** no se modificaron HTML/CSS/JS ni fuentes.
- **Pruebas:** cotejo textual y visual de página PDF con apartado exterior de M3; sin navegador real.
- **Limitación:** DOCX Parte III sigue inaccesible desde GitHub; se usa PDF auxiliar.
- **Siguiente:** completar revisión de páginas 28–29 sobre testigos y funciones; luego cotejar transición al bloque VI de preinstalación (páginas 32–37).


### MAN-CP-UX-AUD-034 — protocolo de higiene y limpieza ausente
- **Fecha:** 2026-12-01. **Rama:** `redesign/manual-ux-2026-11-30`.
- **Tarea:** MAN-UX-AUD-034.
- **Fuente:** `Modulo 1.pdf`, página impresa 37 (página 17 del archivo), apartado 4.4.
- **Hallazgo:** el apartado de higiene durante la instalación y limpieza final no aparece ni tiene equivalentes localizados en M1–M10. Incluye cuidado de manos/superficies, orden de herramientas, prohibición de alimentos/bebidas, retiro de residuos y revisión final de zonas intervenidas.
- **Archivos documentales:** Auditoría.md, Matriz_trazabilidad_fuentes_web.md, Tareas_activas_4.md, CHANGESLOGS.md y checkpoint.md.
- **Sin cambios funcionales:** no se modificaron HTML/CSS/JS ni fuentes.
- **Pruebas:** búsqueda textual en diez módulos y cotejo de texto/imagen PDF. Sin navegador real.
- **Limitación:** DOCX Parte III sigue inaccesible desde GitHub; se usa PDF auxiliar.
- **Siguiente:** continuar con revisión del flujo de entrega, y luego verificar título de portada y tarea de alineación en diferentes tamaños mediante inspección estática; beta real pendiente.


### MAN-CP-UX-AUD-035 — verificación estática del título de portada
- **Fecha:** 2026-12-01. **Rama:** `redesign/manual-ux-2026-11-30`.
- **Tareas:** MAN-UX-011 y MAN-UX-AUD-035.
- **Resultado:** H1 en `index.html` conserva dos líneas y la regla final de `style.css` centra el texto; se detectaron redefiniciones repetidas de `.cover-copy h1`/subtítulo en líneas 53–65 y 97–102.
- **Archivos documentales:** Auditoría.md, Matriz_trazabilidad_fuentes_web.md, Tareas_activas.md, Tareas_activas_4.md, CHANGESLOGS.md y checkpoint.md.
- **Sin cambios funcionales:** no se modificó HTML/CSS/JS.
- **Pruebas:** revisión estática de markup y cascada CSS; no se ejecutó navegador ni se generaron capturas.
- **Pendientes:** consolidación de reglas y validación visual en escritorio, tablet y móvil.
- **Siguiente:** continuar cotejo de M3 con fuente y luego ampliar revisión de navegación/UX, sin cerrar auditoría hasta disponer de evidencia visual.


### MAN-CP-UX-AUD-036 — advertencia de comunicación de fallas eléctricas
- **Fecha:** 2026-12-01. **Rama:** `redesign/manual-ux-2026-11-30`.
- **Tarea:** MAN-UX-AUD-036.
- **Fuente:** `Modulo 1.pdf`, página impresa 28 (página 8 del archivo), advertencia de «Verificación de Funciones Eléctricas».
- **Hallazgo:** M3 conserva revisión de componentes eléctricos y registro en orden, pero omite reportar las fallas al cliente, superior o encargado. Las ilustraciones de testigos y controles sí están presentes; no se registra ausencia de esas imágenes.
- **Archivos documentales:** Auditoría.md, Matriz_trazabilidad_fuentes_web.md, Tareas_activas_4.md, CHANGESLOGS.md y checkpoint.md.
- **Sin cambios funcionales:** no se modificaron HTML/CSS/JS ni fuentes.
- **Pruebas:** cotejo de texto e imagen de página PDF y lectura estática de M3. Sin navegador real.
- **Limitación:** cotejo basado en PDF auxiliar mientras DOCX Parte III permanece inaccesible desde GitHub.
- **Siguiente:** continuar revisión de contenido de recepción/entrega y numeración/estructura de apartados de M3; mantener separadas omisiones textuales y disponibilidad de recursos visuales.


### MAN-CP-UX-AUD-037 — salto de numeración en inspección interior
- **Fecha:** 2026-12-01. **Rama:** `redesign/manual-ux-2026-11-30`.
- **Tarea:** MAN-UX-AUD-037.
- **Fuente:** `Modulo 1.pdf`, página impresa 30, apartados 9.1 y 9.2.
- **Hallazgo:** M3 rotula las subsecciones de inspección interior como I y III sin subsección II; la fuente presenta dos apartados consecutivos.
- **Archivos documentales:** Auditoría.md, Matriz_trazabilidad_fuentes_web.md, Tareas_activas_4.md, CHANGESLOGS.md y checkpoint.md.
- **Sin cambios funcionales:** no se modificó HTML/CSS/JS.
- **Pruebas:** revisión estática del bloque M3 y cotejo de página PDF. Sin navegador real.
- **Siguiente:** continuar con el resto de la secuencia de inspección y verificar numeración y contenido exterior; mantener auditoría abierta.


### MAN-CP-UX-AUD-038 — secuencia de acordeones en M5
- **Fecha:** 2026-12-01. **Rama:** `redesign/manual-ux-2026-11-30`.
- **Tarea:** MAN-UX-AUD-038.
- **Hallazgo:** «9. Prevención de Accidentes» aparece antes de «8.1. Prevención de Cortocircuito y Manejo de Herramientas» en M5.
- **Archivos documentales:** Auditoría.md, Matriz_trazabilidad_fuentes_web.md, Tareas_activas_4.md, CHANGESLOGS.md y checkpoint.md.
- **Sin cambios funcionales:** no se modificó HTML/CSS/JS.
- **Pruebas:** inspección estática de `modulos/modulo5.html`; no se ejecutó navegador.
- **Siguiente:** continuar cotejo de Parte III/IV y revisar jerarquía completa de secciones y subsecciones antes de proponer correcciones.


### MAN-CP-UX-AUD-039 — revisión cruzada de módulos M4–M10
- **Fecha:** 2026-12-01. **Rama:** `redesign/manual-ux-2026-11-30`.
- **Avance:** relectura estática de contenido, encabezados, acordeones e imágenes de M4, M6, M7, M8, M9 y M10.
- **Resultado:** hallazgos previos reconfirmados; no se generó ID nuevo para evitar duplicados. M4 pinout/secuencia; M6 paneles/estructura; M7 relé 85/86; M8 cobertura diagnóstica; M9 seguridad HV/casos especiales; M10 referencias OEM.
- **Limitación:** no se logró extraer contenido verificable de DOCX Partes II–VII a través de GitHub. No se ejecutó navegador.
- **Sin cambios funcionales:** HTML/CSS/JS intactos.
- **Siguiente:** recuperar extracción documental verificable y continuar trazabilidad completa fuente→módulo.

### MAN-CP-UX-AUD-040 — revisión de navegación global y distribución de imágenes
- **Fecha:** 2026-12-01. **Rama:** `redesign/manual-ux-2026-11-30`.
- **Avance:** relectura estática de `index.html`, `modulos/modulo9.html`, `modulos/modulo10.html`, `assets/js/navigation.js` y `assets/js/image-layout.js`.
- **Resultado:** se reconfirmaron comportamientos y riesgos ya registrados en MAN-UX-AUD-026–030; no se detectó un defecto nuevo verificable que justifique otro ID. La lógica de índice dinámico y agrupación de imágenes requiere validación funcional/visual en navegador para confirmar su comportamiento real.
- **Limitación:** revisión estática únicamente; no se ejecutaron pruebas de teclado, lector de pantalla, tamaños móviles/escritorio ni carga de red.
- **Sin cambios funcionales:** HTML/CSS/JS permanecen intactos.
- **Siguiente:** continuar inspección cruzada de recursos gráficos y comprobar cobertura de referencias de imágenes contra los archivos presentes; mantener pendiente la extracción íntegra y aprobada de DOCX Partes II–VII.

### MAN-CP-UX-AUD-041 — rutas de imágenes en páginas de presentación
- **Fecha:** 2026-12-01. **Rama:** `redesign/manual-ux-2026-11-30`.
- **Hallazgo:** MAN-UX-AUD-039 confirma rutas `../images/` no resolubles en `presentaciones/Capacitacion_Tecnica_GPS.html` y `presentaciones/Plantilla.html`; el árbol contiene los recursos equivalentes bajo `assets/images/`.
- **Evidencia:** inspección estática de las etiquetas `img` y del árbol recursivo Git; 11 referencias en la capacitación y 2 en la plantilla.
- **Registro:** añadido a Auditoría.md, Matriz_trazabilidad_fuentes_web.md, Tareas_activas_5.md y CHANGESLOGS.md.
- **Estado:** pendiente de corrección y verificación local/visual. No se modificó HTML/CSS/JS.
- **Siguiente:** continuar inventario de recursos gráficos y rutas de otras páginas; no dar por finalizado el cotejo de fuentes DOCX II–VII.

### MAN-CP-UX-AUD-042 — revisión de enlaces internos y anclas
- **Fecha:** 2026-12-01. Revisión estática en rama `redesign/manual-ux-2026-11-30`.
- Se recorrieron enlaces internos de portal y M1–M10: no se detectaron destinos de archivo relativos faltantes en estos archivos.
- Se reconfirmaron 16 enlaces con hash `#intro_manual_borrador_i` desde M2, M3, M4, M5, M7 y M9 que no apuntan a un destino local en esas páginas; corresponden al hallazgo previo MAN-UX-AUD-015. No duplicar registro.
- Los diez módulos y portal no presentan IDs duplicados en HTML estático. Los IDs generados dinámicamente por navegación son asignados a botones acordeón y no se comprobaron mediante navegador.
- Sin hallazgo nuevo en esta pasada; no cambios funcionales. Próximo: cotejar navegación de retorno y enlaces externos, luego retomar disponibilidad de fuente editorial DOCX.

### MAN-CP-UX-AUD-043 — revisión de enlaces externos y navegación de retorno
- **Fecha:** 2026-12-01. Inspección estática del portal y M1–M10.
- No se encontraron enlaces externos en las etiquetas `a` de estos archivos ni enlaces con `target="_blank"` que requieran revisión de `rel`.
- Los enlaces visibles de navegación de retorno se dirigen al portal principal; sin hallazgo nuevo.
- La inspección no incluye enlaces dinámicos, iframe, URLs de scripts/estilos, ni validación de respuesta HTTP en red. No se realizaron pruebas en navegador.
- Sin cambios funcionales. Continuar auditoría de cobertura de contenido y recuperar fuente editorial primaria legible.


### MAN-CP-UX-AUD-044 — revisión de consistencia editorial intermodular
- **Fecha:** 2026-12-01. Inspección estática de estructura y texto en M1–M10, revisión cruzada de títulos y glosario.
- Reconfirmada escasa extensión/cobertura de M6, M8, M9 y M10, tratada como contexto para completar auditoría de contenido, sin afirmar una omisión fuente nueva ni duplicar hallazgos previos.
- Nuevo hallazgo MAN-UX-AUD-040: glosario de M1 presenta numeración discontinua/repetida y errata editorial («aLTErnativo»); registrado en Auditoría, Matriz y Tareas_activas_5.
- No se recuperó cotejo integral legible del DOCX de Partes II–VII. No se modificó HTML/CSS/JS ni se realizaron pruebas en navegador.
- Próximo: auditoría de consistencia terminológica y referencias cruzadas entre módulos; cotejo fuente condicionado a recuperación de documentos legibles.

### MAN-CP-UX-AUD-045 — revisión de terminología y referencias cruzadas
- **Fecha:** 2026-12-01. Inspección estática de M1–M10 y consulta de `documentos/gestion/NORMAS_DESARROLLO.md` (solo lectura; norma intacta).
- Se revisaron coincidencias de terminología de redes/señales, relé/relay, GNSS/GPS, IGN/ACC/START, voltajes, títulos y numeración de secciones entre módulos.
- Los elementos inconsistentes detectados/reconfirmados (numeración global fragmentada, variaciones de grafía relé/relay, referencias hash a introducción y casos de nomenclatura) se relacionan con hallazgos previos o requieren cotejo fuente; no se abre un hallazgo duplicado en esta etapa.
- La nomenclatura de modelos, pines y procedimiento no se valida como técnicamente correcta solo por consistencia interna; sigue pendiente revisión OEM/fuente documental.
- No se pudo cotejar integralmente Partes II–VII por falta de extracción legible del DOCX. Inspección estática; no pruebas de navegador. Sin cambios HTML/CSS/JS.
- **Resultado:** etapa de revisión terminológica y referencias cruzadas completada con hallazgos previos reconfirmados; siguiente etapa: auditoría de cobertura pedagógica, límites y secuencia de contenidos, revisando lagunas/duplicaciones entre módulos y fuentes legibles.


### MAN-CP-UX-AUD-046 — revisión de cobertura y secuencia pedagógica (M1–M5)
- **Fecha:** 2026-12-01. Lectura estática de los contenidos de M1–M5, sin cotejo DOCX integral.
- Revisada la progresión: presaberes y conceptos (M1), modelos/funciones y arquitectura (M2), recepción y preparación (M3), ensamble/conexiones (M4), seguridad/herramientas (M5). La secuencia entre preparación de seguridad, recepción, cableado y herramientas requiere evaluación global con la fuente editorial recuperada; hallazgos puntuales de M3/M5 ya están registrados.
- No se confirma un nuevo hallazgo formal independiente en esta pasada; no se duplican incidencias de secuencia/numeración previamente registradas. Cobertura/orden global permanece pendiente de cotejo de fuente legible.
- Inspección estática, sin navegador ni pruebas funcionales; no se modifica HTML/CSS/JS.
- **Siguiente:** continuar auditoría de cobertura/continuidad de contenidos de M6–M10, validar relación entre secciones y detectar omisiones comprobables sin duplicar hallazgos existentes.


### MAN-CP-UX-AUD-047 — revisión de cobertura M6–M10
- **Fecha:** 2026-12-01. Lectura estática de M6–M10.
- M6 (desmontaje), M8 (diagnóstico), M9 (casos especiales) y M10 (fabricantes) son muy breves en comparación con su función formativa. Esta insuficiencia y el contenido asociado ya se encuentran reflejados en hallazgos previos; se evita duplicarlos.
- M7 concentra procedimientos y detalles técnicos de relés y señales; los riesgos/inconsistencias identificados en revisiones anteriores siguen pendientes de revisión técnica y fuente OEM. No se considera verificada la seguridad/validez de esas instrucciones.
- Sin cotejo integral de fuentes DOCX II–VII; sin navegador. No se modifica HTML/CSS/JS.
- **Resultado:** pasada de cobertura de M6–M10 completada, se reconfirman hallazgos existentes. Próxima fase: consolidación del mapa de cobertura, agrupación de hallazgos por dependencia/prioridad y revisión de duplicados/consistencia de registro antes de cerrar la auditoría.


### MAN-CP-UX-AUD-048 — consolidación preliminar de etapas y dependencias
- **Fecha:** 2026-12-01. Revisión de estado de Auditoría, Matriz, tareas activas y checkpoints.
- Etapas revisadas en esta continuidad: recursos gráficos y rutas, anchors/links internos, enlaces externos/retorno, consistencia terminológica, cobertura y secuencia M1–M10.
- Se reconfirmó la lista de hallazgos y dependencias: no se duplican incidencias. No se declara auditoría integral cerrada debido al cotejo incompleto de DOCX II–VII, pruebas de navegador pendientes, validación visual de imágenes y revisión OEM/técnica.
- Compare GitHub: rama de trabajo con 663 commits ahead y 1 behind respecto a main en la comparación consultada; base main SHA `ea538e965c6e4d250b698b8281b37019390afdb2`. No se sincronizó ni modificó main.
- **Siguiente:** elaborar consolidación de prioridades, dependencias, lotes de corrección y criterios de verificación para la fase posterior; permanecer en auditoría hasta desbloquear fuentes/validaciones.


### MAN-CP-UX-AUD-049 — consolidación de prioridades y lotes
- Fecha: 2026-12-01. Rama `redesign/manual-ux-2026-11-30`.
- Consolidación en `Consolidacion_prioridades_UX.md` y `Tareas_activas_6.md`.
- P0 seguridad/exactitud; P1 fuente/UX; P2 editorial/recursos; P3 visual.
- Auditoría abierta: DOCX II–VII, revisión OEM y navegador pendientes.
- Sin cambios HTML/CSS/JS. Próximo: recuperar fuentes legibles y cotejar fragmentos verificables.


### MAN-CP-UX-AUD-050 — exploración alternativa de fuente legible
- **Fecha:** 2026-12-01. Continuación automática tras MAN-CP-UX-AUD-049.
- Se intentó recuperar DOCX II–VII y PDF maestro mediante GitHub contents/base64, raw URL y búsqueda/lectura de Library. GitHub devolvió contenido binario vacío o error de lectura por tamaño/compatibilidad; el PDF maestro reportado en el árbol tiene 13,957,866 bytes y DOCX Parte II 23,084,740 bytes.
- Se encontró en Library `Modulo 1.pdf` (17 páginas) y se inspeccionó texto de páginas 1–5; el fragmento comienza en la página impresa 21 y aborda protocolo de trabajo/recepción. No se considera equivalente ni reemplazo de las Partes II–VII.
- No se atribuye este fragmento a otra parte sin verificación; no se cerró bloqueo de fuente ni se cotejó integralmente.
- Sin cambios funcionales. Siguiente: continuar buscando fragmentos fuente recuperables y relacionarlos únicamente cuando su procedencia sea verificable; mantener revisión OEM y navegador pendientes.


### MAN-CP-UX-AUD-051 — cotejo parcial Módulo 1
- **Fecha:** 2026-12-01. Fuente Library `Modulo 1.pdf`, páginas PDF 7–17 (impresas 27–37); contraste temático con presentaciones 1–3.
- Hallazgos `MAN-SRC-M1-001`: discrepancia Smart Key (una vs dos pulsaciones), ambigüedad transmisión neutral/Parking, uso del brillo del probador como estimación de voltaje, numeración 10.2 sin 10.1 visible.
- No se modificó contenido. Los puntos técnicos quedan bloqueados hasta validación OEM/experta; figuras no verificadas visualmente.
- Siguiente: continuar cotejo del contenido accesible del Módulo 1, comprobar correspondencia completa con presentaciones y verificar figuras; buscar fuentes de los módulos restantes. Auditoría abierta.


### MAN-CP-UX-AUD-052 — cotejo visual complementario Módulo 1
- Fecha: 2026-12-01. Se inspeccionaron imágenes renderizadas de las páginas PDF 7–17 (impresas 27–37).
- Se confirmó visualmente la discrepancia Smart Key (una vs dos pulsaciones), el encabezado 10.2 sin 10.1 visible y la ubicación impropia del apartado 4.4 Higiene dentro de Tipos de Cables.
- Se amplió el hallazgo de voltaje/probador de línea y la advertencia SRS/conectores amarillos; requieren revisión técnica/OEM.
- Matriz actualizada con trazabilidad por página. No se modificó contenido fuente/web. Auditoría continúa.
- Siguiente: continuar cotejo de apartados disponibles del Módulo 1 y localizar fuentes restantes; no dar por resueltos los bloqueantes técnicos.


### MAN-CP-UX-AUD-053 — cotejo fuente PDF frente a módulo web 3
- Fecha: 2026-12-01. Se comparó Library `Modulo 1.pdf` pp. impresas 27–37 con `modulos/modulo3.html` líneas 175–305.
- Hallazgo `MAN-SRC-M1-003`: coincidencia temática parcial en recepción/inspección; el módulo web no contiene el bloque de consideraciones preinstalación pp. 32–36, la nota de batería, Smart Key específico, advertencias de cable/SRS ni higiene p. 37.
- No se editó HTML. Antes de implementar, confirmar autoridad de la fuente y mapeo correcto de sección/módulo.
- Próximo: continuar comparación con los módulos web adyacentes (2, 4 y 5) y validar si el contenido se encuentra reubicado; después resolver destino editorial sin duplicar información.


### MAN-CP-UX-AUD-054 — revisión de módulos adyacentes
- Fecha: 2026-12-01. Se revisaron M2, M4 y M5 para determinar si el contenido del bloque PDF de preinstalación está reubicado.
- Se encontró en M5 advertencia sobre desconexión de batería (línea 159) y contenido coaxial/fibra/SRS (aprox. líneas 215–237). M4 contiene contenido de arnés/relé, sin bloque localizado de 12/24 V. M2 no arrojó coincidencias relevantes en la búsqueda.
- Se detectó diferencia entre el criterio de batería del PDF y el texto web M5; requiere armonización autorizada. Higiene/limpieza y bloque completo de voltaje/baterías/relé no localizados en los módulos revisados.
- Hallazgo anterior se precisa: contenido de cables y batería está reubicado en M5, no ausente en todo el manual web. No se modificó código.
- Siguiente: revisar la correspondencia de las imágenes/rutas de M5 y la estructura de M4; ampliar búsqueda de higiene y voltaje en M6–M10.


### MAN-CP-UX-AUD-055 — rastreo de módulos 6–10
- Fecha: 2026-12-01. Se revisaron encabezados y términos relevantes en M6–M10.
- M7 contiene +12 V, relés y referencias coaxial/fibra (posible duplicación con M5); M10 contiene referencias 12 V por fabricante/modelo, no un procedimiento completo de voltaje. M6/M8/M9 sin coincidencias relevantes en esta búsqueda.
- Higiene/limpieza no localizada en M2 ni M4–M10 durante el rastreo actual; se mantiene como posible omisión, no como conclusión definitiva.
- No se modificó código. Siguiente: revisar duplicación de cable coaxial/fibra M5/M7 y auditar visualmente estructura/alt de recursos M3/M5.


### MAN-CP-UX-AUD-056 — auditoría de imágenes y accesibilidad
- Fecha: 2026-12-01. Se verificaron 72 referencias de imagen en M3, M4, M5 y M7 contra el árbol de la rama; todas las rutas existen.
- Se identificaron 8 imágenes informativas sin atributo alt: M3 (2), M4 (5), M7 (1). M5 no presenta imágenes informativas sin alt. Iconos de advertencia con alt vacío se mantienen como decorativos cuando el aviso textual acompaña.
- Sin modificaciones HTML ni recursos. Siguiente: completar auditoría de imágenes en M1/M2/M6/M8/M9/M10 y revisar presentación responsive/semántica en navegador cuando haya entorno.


### MAN-CP-UX-AUD-057 — inventario estático de imágenes M1–M10
- Fecha: 2026-12-01. Se revisaron etiquetas img de los diez módulos HTML.
- Total: 89 referencias, todas con rutas existentes; ocho imágenes informativas sin atributo alt, concentradas en M3 (2), M4 (5) y M7 (1). Los iconos de warning con alt vacío se consideran decorativos si el texto de aviso está presente.
- M6/M8/M10 no contienen etiquetas img; M1/M2/M9 no presentan alt ausente.
- Inventario estático completo; no equivale a validación de carga en navegador ni revisión visual responsive. Sin modificaciones HTML.
- Siguiente: auditar jerarquía de encabezados, estructura semántica y enlaces internos en M1–M10; luego ejecutar pruebas automatizadas disponibles.


### MAN-CP-UX-AUD-058 — semántica y navegación interna M1–M10
- Fecha: 2026-12-01. Se analizaron encabezados, IDs y anclas locales en los diez módulos HTML.
- Saltos de encabezado detectados en M2, M3, M4, M5, M7 y M8; 16 enlaces locales `#intro_manual_borrador_i` sin destino en su propio archivo (M2 3, M3 1, M4 4, M5 4, M7 1, M8 1, M9 2). Sin IDs duplicados.
- Análisis estático; pruebas de navegador/teclado pendientes. No se modificó HTML.
- Siguiente: determinar destino correcto de “Volver al Índice” (índice global vs. inicio del módulo), auditar enlaces entre páginas y documentar plan de corrección semántica sin romper navegación global.


### MAN-CP-UX-AUD-059 — enlaces de archivo locales
- Fecha: 2026-12-01. Se verificaron enlaces a archivos en M1–M10 contra el árbol de la rama.
- `../assets/css/style.css` y `../index.html` existen en los diez módulos; no se detectaron enlaces de archivo rotos.
- Los 16 fragmentos locales “Volver al Índice” siguen pendientes (MAN-CP-UX-AUD-058). No se modificó HTML.
- Siguiente: auditar rutas de scripts, navegación global y accesibilidad de botones/accordions; luego consolidar plan de correcciones UX.


### MAN-CP-UX-AUD-060 — referencias de recursos CSS/JS
- Fecha: 2026-12-01. Se comprobaron 40 referencias CSS/JS en M1–M10: style.css, main.js, navigation.js e image-layout.js presentes para los diez módulos.
- No se detectaron rutas rotas. Pruebas de ejecución/console en navegador siguen pendientes.
- Siguiente: revisar semántica de controles y flujo de acordeones/navegación en JS, luego pruebas automatizadas de estructura y lint. Sin cambios funcionales.


### MAN-CP-UX-AUD-061 — revisión estática de navegación y acordeones
- Fecha: 2026-12-01. Revisados `main.js`, `navigation.js`, `index.html` y M1–M10.
- Acordeones actualizan `aria-expanded` y `aria-controls`; navegación incluye TOC, hash, menú móvil, Escape y ciclo de foco. `openSection(id)` está definida sin invocaciones localizadas; no eliminar sin confirmar compatibilidad.
- No se detectó fallo concluyente sin pruebas. Navegador, foco, lector de pantalla y fetch pendientes. Sin cambios JS.
- Siguiente: localizar herramientas/configuración de pruebas y revisar scripts/HTML con validadores estáticos disponibles; luego planificar correcciones de anclas y alt.


### MAN-CP-UX-AUD-062 — infraestructura de pruebas y plan UX013
- Fecha: 2026-12-01. Rama: `redesign/manual-ux-2026-11-30`.
- Revisados árbol del repositorio, workflow de Actions y scripts de navegación.
- No hay package.json, suite ni configuración de pruebas de interfaz identificable. El workflow disponible solo extrae fuentes PDF/DOCX; no es una prueba de UX.
- Se confirma en código que navegación usa scroll smooth sin consultar reduced-motion y que cierre por clic exterior no restaura foco; el trap de Tab es parcial. Hallazgos relacionados con CP-026/027.
- Plan creado: `documentos/gestion/Plan_implementacion_UX013.md`. No se modificó código funcional.
- Siguiente: completar el inventario de dependencias/recursos, elegir validador HTML y estrategia de pruebas autorizada, después ejecutar UX013-A y UX013-B. No declarar navegador hasta ejecutar realmente.


### MAN-CP-UX-AUD-063 — semántica de botones y paneles
- Fecha: 2026-12-01. Inspección de controles en M1–M10 y relación con `main.js`.
- 30 acordeones y 10 toggles de navegación no declaran `type="button"`; no se localizó form contenedor actual, por lo que se registra como prevención de regresión.
- Nueve paneles carecen de ID: M6 (3), M7 (3), M10 (3). `main.js` no asigna `aria-controls` cuando el panel no tiene ID. Se confirma el hallazgo previo CP-022; una pasada regex anterior limitada a div no detectó los demás tipos de panel.
- No se modificó código. Siguiente: revisar etiquetas reales de panel en M6/M7/M10, planificar IDs estables y completar validación semántica HTML con herramienta adecuada.


### MAN-CP-UX-AUD-064 — comprobación de CI
- Fecha: 2026-12-01. Commit consultado: `59db77d1f9e60e8d6768157307fee393c14c3b6c`.
- GitHub devolvió status checks vacíos y cero workflow runs asociados. No hay evidencia de CI ejecutado ni de aprobación automatizada.
- El workflow actual no se activa con cambios ordinarios HTML/CSS/JS; únicamente manual o al modificar su propio YAML.
- Sin cambios funcionales. Siguiente: ampliar la auditoría de contenido/recursos y preparar las tareas UX013 con validadores externos reproducibles cuando estén disponibles.


### MAN-CP-UX-AUD-065 — recuperación de presentaciones del Módulo 1
- Fecha: 2026-12-01. Library search localizó tres presentaciones PPTX del Módulo 1 y `Modulo 1.pdf`.
- Los extractos indexados corroboran protocolo/orden, recepción/inspección, seguridad del área, pertenencias/evidencia, preinstalación, batería, voltaje 12/24 V, relé y tipos de cable.
- Las presentaciones se consultaron por fragmentos de texto; no se completó inspección visual integral de todas las diapositivas. La información técnica sensible sigue bloqueada para validación experta.
- Búsquedas dirigidas a II–VII no localizaron fuentes adicionales; esto no demuestra inexistencia fuera de Library.
- No se modificó HTML. Siguiente: profundizar cotejo de presentación 2/3 contra M3/M5/M7 y seguir recuperación de fuentes II–VII.


### MAN-CP-UX-AUD-066 — rectificación de cobertura M3
- Fecha: 2026-12-01. Relectura directa de M3 líneas 175–306 y cotejo con presentaciones 2/3 y PDF de Módulo 1.
- **Corrección importante:** M3 sí contiene voltaje 12/24 V, baterías serie/paralelo, verificación en cabina y selección del relé (184–207), además de testigos/funciones e inspección/comunicación (211–306). Se rectifica el diagnóstico de CP-053, que había clasificado esos bloques como ausentes.
- Batería y cables sensibles se tratan también en M5/M7; revisar consistencia/duplicación. Higiene/limpieza continúa como posible omisión, no confirmada.
- Brillo del probador de línea como indicio de voltaje requiere validación técnica. Smart Key continúa pendiente.
- Sin cambios HTML. Siguiente: cotejar detalle de M3 con diapositivas de presentación 2, revisar exactitud de M3/M5 y confirmar higiene/limpieza en fuentes y módulos restantes.


### MAN-CP-UX-AUD-067 — recepción e inspección interior en M3
- Fecha: 2026-12-01. Cotejadas diapositivas 6–8 de presentación 2, PDF pp. impresas 26–29 y M3 líneas 174–248.
- M3 cubre parcialmente la lista interior: no explicita empaques de puertas, tapicería del techo ni palanca de cambios. La presentación 2 pide revisar transmisión en neutral o P; M3 solo menciona neutral para vehículos mecánicos y no explicita P para automáticos.
- Testigos, funciones eléctricas e inspección exterior sí aparecen en M3; no se clasifican como ausentes.
- Smart Key sigue pendiente por contradicción de la fuente PDF; no inferir solución sin fuente OEM.
- Sin cambios HTML. Siguiente: revisar texto de recepción/orden y correspondencia de figuras; luego preparar tarea atómica para completar lista interior y aclarar la condición de transmisión tras validación técnica.


## Registros archivados por límite de 30 checkpoints

### MAN-CP-UX-AUD-068 — higiene y limpieza en fuente PPTX
- Fecha: 2026-12-01. Cotejadas diapositivas 11–12 de presentación 3 con términos/variantes en M1–M10.
- Fuente detalla guantes/manos limpias, protectores, organización de herramientas, cuidado de piezas, prohibición de alimentos/bebidas, retiro de residuos y limpieza final. En el manual web solo se encontró mención aislada a guantes en M5; no se localizó el procedimiento completo.
- Se registra como posible omisión global, pendiente confirmar ubicación editorial y búsqueda complementaria de sinónimos/figuras. Sin cambios HTML.
- Siguiente: completar cotejo de figuras y confirmar contenido del bloque técnico de preinstalación; continuar recuperación de fuentes II–VII.


## Registros archivados por límite de 30 checkpoints

### MAN-CP-UX-AUD-069 — cotejo de preinstalación, cableado sensible y limpieza
- Fecha: 2026-12-01. Cotejadas diapositivas 4–12 de `Modulo1_Presentacion_3_Pre_Instalacion.pptx` y extractos de `Modulo 1.pdf` con M3, M5 y M7.
- **Voltaje/relé:** M3 contiene inspección de baterías serie/paralelo, verificación en cabina y selección de relé (aprox. líneas 184–207); no es una omisión. El probador de línea aparece como referencia visual de intensidad luminosa, pero M3 lo expresa como indicio de voltaje mayor/menor. No equivale a medición cuantitativa; requiere revisión técnica antes de mantener esa inferencia.
- **Batería:** M5 presenta una regla matizada: no desconectar automáticamente y decidir según procedimiento del fabricante/circuito; también advierte no trabajar energizado cuando el procedimiento exija aislamiento. La diapositiva 4 de PPTX usa un encabezado más absoluto («NO DESCONECTAR… COMO PROCEDIMIENTO GENERAL») y atribuye la necesidad de mantener energía a ciertas identificaciones. Registrar como diferencia editorial/técnica a armonizar, no como ausencia. No sustituir el procedimiento OEM.
- **Cables:** M5 cubre coaxial, fibra óptica, cables comunes y advertencias de conectores amarillos/cables trenzados (aprox. líneas 215–237). M7 vuelve a desarrollar identificación de señales/cables y mediciones, por lo que existe solapamiento entre módulos. La repetición puede ser intencional (prevención vs. procedimiento), pero debe delimitarse para evitar contradicciones.
- **Riesgo M7:** se localiza una instrucción de cortar el cable sospechoso e intentar encender el vehículo como prueba de confirmación de ignición. Se mantiene bloqueada para validación técnica; no se recomienda ejecutarla ni convertirla en instrucción general. Revisar además afirmaciones de señales Push Start y valores eléctricos por modelo.
- **Higiene:** M5 sí describe organización y almacenamiento de piezas durante desmontaje, pero no cubre la lista completa de higiene ni la limpieza final de la fuente. La instrucción de colocar piezas retiradas en asiento trasero debe distinguirse de la prohibición de dejar tornillos/clips/conectores sueltos sobre asientos/tablero. El procedimiento completo de limpieza y entrega sigue sin localizarse.
- **Estado:** auditoría de contenido; sin cambios HTML ni técnicos. Fuentes PPTX consultadas mediante extractos indexados, no inspección visual integral. Validación experta/OEM pendiente para instrucciones eléctricas.
- **Siguiente:** completar el cotejo visual de figuras y secuencias de diapositivas 4–12, revisar duplicaciones M5/M7 y preparar tareas editoriales separadas de los puntos bloqueados por seguridad. Continuar UX013 con validadores estáticos reproducibles sin declarar pruebas de navegador no ejecutadas.


## Registros archivados por límite de 30 checkpoints

### MAN-CP-UX-AUD-070 — validación estática UX013-A/B
- Fecha: 2026-12-01. Se ejecutaron comprobaciones estáticas sobre index.html, M1–M10, los tres scripts JS compartidos y style.css.
- **HTML/semántica:** 89 imágenes en M1–M10; 8 informativas sin alt (M3:2, M4:5, M7:1). 30 botones accordion sin type explícito. No se detectaron IDs duplicados. Se confirmaron 16 hashes locales sin destino en M2/M3/M4/M5/M7/M8/M9.
- **Encabezados:** saltos de nivel detectados en M2, M3, M4, M5, M7 y M8. No se modificó HTML.
- **JavaScript:** los tres archivos compartidos compilaron sin error mediante comprobación sintáctica `new Function`; esto no ejecuta ni valida el comportamiento en navegador.
- **CSS:** llaves balanceadas (balance 0, profundidad mínima 0); comprobación léxica simple, no validador CSS completo.
- **Límites:** no hay validador HTML/CSS, suite ni navegador automatizado configurado en el repo. No se declara conformidad HTML5/WCAG ni prueba responsive, teclado, foco o consola real.
- **Estado:** UX013-A parcialmente ejecutada; UX013-B sintaxis JS estática completada y CSS solo comprobación básica. Sin cambios funcionales.
- **Siguiente:** revisar reglas responsive/overflow y recursos, localizar validador HTML/CSS disponible y continuar el cotejo visual de figuras; mantener los 16 hashes, alt y type como tareas atómicas pendientes.


## Registros archivados por límite de 30 checkpoints

### MAN-CP-UX-AUD-071 — responsive CSS y comportamiento de foco
- Fecha: 2026-12-01. Revisión estática de `assets/css/style.css` y `assets/js/navigation.js`.
- CSS incluye breakpoints a 700, 760, 850 y 851–1100 px; el layout cambia de dos columnas a una columna en <=850 px y el menú lateral pasa a panel fijo. Imágenes usan max-width 100%; tablas tienen width 100%, pero no se localizó regla explícita de overflow horizontal para tablas.
- Existe media query `prefers-reduced-motion: reduce` para `scroll-behavior:auto` y transiciones; sin embargo, navigation.js solicita `scrollIntoView({behavior:"smooth"})` explícitamente. No se garantiza que la preferencia del sistema suprima ese desplazamiento JS.
- El cierre por Escape y por toggle restaura foco al control; cierre por clic exterior y selección de enlace llaman `closeMenu()` sin restaurar foco. El control manual de Tab solo actúa cuando el foco está exactamente en el primer/último elemento; no constituye una prueba de diálogo modal ni garantiza contención completa del foco.
- **Límites:** inspección estática; no se ejecutaron viewports 320/375/768/851/1280 px, lector de pantalla, teclado real ni pruebas de overflow. No se declara responsive validado.
- Sin cambios CSS/JS. Siguiente: preparar correcciones atómicas de reduced-motion y restauración de foco; revisar tablas a 320/375 px y verificar menú con navegador real. Continuar auditoría de figuras.


## Registros archivados por límite de 30 checkpoints

### MAN-CP-UX-AUD-072 — inspección visual de figuras de preinstalación
- Fecha: 2026-12-01. Se convirtieron y revisaron visualmente las diapositivas 4–12 de `Modulo1_Presentacion_3_Pre_Instalacion.pptx` y las páginas impresas 35–37 de `Modulo 1.pdf` (páginas PDF 15–17).
- **Voltaje/baterías:** diapositiva 5 muestra conexiones serie/paralelo; M3 incluye `m1_inspeccion_de_vehiculo_8.png`, concordante con ese tema. Diapositiva 6 muestra tablero, toma de encendedor y probador de línea; M3 contiene el texto de esos métodos, pero no se localizó una figura específica equivalente en la secuencia (la referencia `m1_inspeccion_de_vehiculo_9.png` no existe en el árbol). Diapositiva 7 muestra selección de relé; M3 incluye `m1_inspeccion_de_vehiculo_10.png` con relés.
- **Cableado:** PDF p.35 incluye fotografía de coaxial y esquema comparativo coaxial/fibra óptica. M5 explica ambos tipos, pero sus imágenes 7/9/10 cubren arnés, conectores amarillos y conductores trenzados; no se localizó en `assets/images` un recurso con nombre/tema identificable como diagrama coaxial-fibra ni una figura web equivalente inequívoca. La explicación textual está presente; la correspondencia visual queda parcial.
- **Señales sensibles:** PDF p.36 muestra conector amarillo y cables entrelazados; M5 incluye `m2_prevencion_de_corto_circuito_9.png` y `_10.png`, cuyos alt describen esos dos motivos. Correspondencia temática confirmada por la referencia/alt, no inspección directa del PNG web.
- **Higiene/entrega:** diapositivas 11–12 y PDF p.37 contienen secuencia completa de protección, orden, retiro de residuos, limpieza y revisión final. No se localizó sección ni figuras de higiene/limpieza equivalente en M1–M10; sigue como brecha confirmada por cotejo de texto e inspección visual de fuente.
- **Estado:** inspección visual de fuente completada para estas páginas/diapositivas; no se inspeccionaron visualmente los PNG web porque no se materializaron. Sin cambios de imágenes ni HTML.
- **Siguiente:** inventariar recursos web sin uso y verificar candidatos visuales de diagramas; decidir si se recupera la figura original de coaxial/fibra y si higiene/limpieza se integra editorialmente. Mantener validación técnica de batería/cables por separado.


## Registros archivados por límite de 30 checkpoints

### MAN-CP-UX-AUD-073 — inventario de activos visuales y alt faltantes
- Fecha: 2026-12-01. Se compararon 84 activos de imagen en `assets/images/` con referencias src/href de index.html y M1–M10.
- 82 activos únicos están referenciados; 2 no se encontraron referenciados: `intro_manual_borrador_i_1.png` y `tracklink_logo.png`. No se propone eliminarlos sin verificar dependencias CSS/JS/documentación y su función histórica.
- Se detallaron las 8 imágenes informativas sin atributo alt: M3 líneas 281 (`m1_inspeccion_de_vehiculo_21.png`) y 284 (`m1_inspeccion_de_vehiculo_22.png`); M4 líneas 126 (`m2_empalmes_3.png`), 152 (`m2_empalmes_6.png`), 204 (`m2_uso_de_terminales_remachables_2.png`), 219 (`m2_uso_de_terminales_remachables_4.png`) y 228 (`m2_uso_de_terminales_remachables_7.png`); M7 línea 157 (`m2_configuracion_del_relee_4.png`).
- No se inspeccionaron visualmente los ocho PNG en esta pasada; no se redactan alt por inferencia del nombre de archivo.
- **Estado:** inventario estático; sin eliminación ni cambios de alt. Siguiente: inspeccionar individualmente los ocho PNG, redactar alt descriptivo basado en contenido visual y verificar los dos activos no referenciados antes de cualquier limpieza.


## Registros archivados por límite de 30 checkpoints

### MAN-CP-UX-AUD-074 — cotejo visual recepción e inspección
- Fecha: 2026-12-01. Inspeccionadas visualmente diapositivas 5–13 de `Modulo1_Presentacion_2_Recepcion_e_Inspeccion.pptx` y cotejadas con M2/M3.
- **Área de trabajo:** diapositiva 5 presenta vehículo estacionado, apertura de puertas, ausencia de tránsito/personas, inactividad y capacidad de encendido. M2 contiene indicaciones de espacio alrededor del vehículo y apertura de puertas; la correspondencia es parcial, ya que no se localizaron todos los cinco criterios como lista equivalente.
- **Interior/pertenencias:** diapositiva 6 enumera tablero, paneles/cubiertas, empaques de puertas, asientos/alfombrado, consola, techo, palanca y parabrisas. M3 imágenes 16–19 ilustran habitáculo, tablero/asientos y elementos de herramientas; el texto no explicita empaques, techo ni palanca. Diapositiva 7 añade pertenencias, daños/faltantes y evidencia; M3 tiene el paso genérico «Registro Fotográfico y Firma de Conformidad» y registro de anomalías, pero no desarrolla inventario de pertenencias ni evidencia fotográfica como procedimiento.
- **Encendido:** diapositiva 8 exige transmisión en neutral o P según tipo. M3 solo explicita neutral para mecánicos; CP-067 permanece vigente. La fuente PDF mantiene discrepancia Smart Key (una/dos pulsaciones); no se resuelve por la presentación visual.
- **Testigos/funciones:** diapositivas 9–10 se corresponden temáticamente con M3 imágenes 11, 14 y 15 y su texto de registro; no se clasifican como ausentes.
- **Interior/exterior:** diapositiva 11 se corresponde parcialmente con M3 imágenes 16–19 y texto; diapositiva 12 con imágenes 21–22 y texto de carrocería/luces/componentes externos. Las dos imágenes exteriores siguen sin alt (MAN-UX-IMG-073).
- **Comunicación:** diapositiva 13 se corresponde con M3: informar observaciones, solicitar contacto, firma y autorización de inicio.
- **Estado:** revisión visual de fuente completada; no se modificó M2/M3 ni imágenes. PNG web no se inspeccionaron individualmente.
- **Siguiente:** revisar en M2 los criterios restantes de seguridad del área y definir si el paso de pertenencias/evidencia requiere ampliar M3; mantener pendiente validación de transmisión y Smart Key por fuente OEM.


## Registros archivados por límite de 30 checkpoints

### MAN-CP-UX-AUD-075 — navegación global, rutas y ciclo de hash
- Fecha: 2026-12-01. Revisión estática completa de `assets/js/navigation.js`, index.html y M1–M10.
- **Rutas:** en index el script construye enlaces `modulos/moduloN.html`; dentro de un módulo usa `moduloN.html` relativo a `/modulos/`. Los diez destinos existen en el árbol. El fetch maneja respuesta no OK/excepción y presenta aviso `role=status` con módulos no cargados.
- **Hash/historial:** genera IDs deterministas para acordeones, procesa hash inicial, `hashchange` y `popstate`; usa `pushState` y llama manualmente a navegación para hash de la página actual. Revisión de código, no prueba real de recarga/atrás/adelante.
- **Hallazgo de foco:** al seleccionar un enlace del TOC, el manejador llama `closeMenu()` sin restaurar foco. Si el destino es un acordeón de la misma página, el sidebar móvil se oculta y el foco puede permanecer en el enlace oculto; la función desplaza la vista pero no enfoca el destino. Clic exterior también cierra sin restaurar foco si el elemento pulsado no recibe foco.
- **Estado:** las rutas están presentes y los manejadores de hash/historial están implementados; interacción/fetch real sigue sin validar. Sin cambios JS.
- **Siguiente:** diseñar cierre accesible con foco trasladado al destino en navegación interna (o al toggle si corresponde), comprobar hash directo, recarga, atrás/adelante y fetch fallido con navegador real. No modificar la rama base.


## Registros archivados por límite de 30 checkpoints

### MAN-CP-UX-AUD-076 — contraste de colores de texto principales
- Fecha: 2026-12-01. Se calcularon relaciones de contraste de muestras de colores declarados en `assets/css/style.css` mediante fórmula WCAG sRGB.
- Texto principal #25282b sobre fondo #f3f4f5: 13.46:1; texto sobre superficie blanca: 14.82:1; texto muted #646a70 sobre blanco: 5.47:1; heading #3f454b sobre blanco: 9.70:1; enlace #333b42 sobre blanco: 11.38:1; texto blanco sobre botón #454b50: 8.84:1; texto de advertencia #51452f sobre #faf7ef: 8.75:1.
- Muestras calculadas superan 4.5:1 para texto normal. No se verificaron todos los estados hover/focus/disabled, colores dinámicos, imágenes, ni cada combinación de componentes.
- **Estado:** muestreo estático favorable; no equivale a auditoría WCAG completa ni reemplaza inspección visual/lector de pantalla. Sin cambios CSS.
- **Siguiente:** completar verificación de contraste de estados interactivos y componentes secundarios; después pruebas de teclado/lector de pantalla cuando haya navegador real.


## Registros archivados por límite de 30 checkpoints

### MAN-CP-UX-AUD-077 — detalle de jerarquía de encabezados
- Fecha: 2026-12-01. Se registraron ubicaciones y niveles de los saltos h1–h6 detectados en seis módulos.
- M2: h1 línea 25 → h3 línea 62.
- M3: h1 línea 25 → h3 línea 36; además, h4 de líneas 101, 141, 237, 275 y 295 contienen en algunos casos varios títulos/subtítulos o texto explicativo en el mismo elemento.
- M4: h1 línea 25 → h3 línea 38.
- M5: h1 línea 25 → h4 línea 38; herramientas/materiales se presentan como h4 sin niveles h2/h3 intermedios.
- M7: h1 línea 25 → h3 línea 43.
- M8: h1 línea 25 → h4 línea 35.
- El h2 «Contenido del manual» del sidebar aparece antes del h1 principal en cada módulo; revisar orden de lectura/landmarks con lector de pantalla, no solo cambiar niveles de forma mecánica.
- **Estado:** diagnóstico estático detallado; sin cambios HTML. Siguiente: proponer mapa semántico por módulo y separar encabezados de texto explicativo antes de editar; validar con lector de pantalla.


## Registros archivados por límite de 30 checkpoints

### MAN-CP-UX-AUD-078 — destino de enlaces «Volver al Índice»
- Fecha: 2026-12-01. Se rastrearon las 19 referencias `href="#intro_manual_borrador_i"` en M1–M10 y el destino del portal index.
- M1 contiene el ID `intro_manual_borrador_i` y sus 3 enlaces resuelven localmente. M2 (3), M3 (1), M4 (4), M5 (4), M7 (1), M8 (1) y M9 (2) suman 16 enlaces sin destino en su propio documento.
- El portal `index.html` no contiene ID `contenido-manual` ni `intro_manual_borrador_i`; el selector CSS `#contenido-manual` existe pero no tiene elemento correspondiente. Por tanto, no debe proponerse `../index.html#contenido-manual` sin crear/verificar ese destino.
- **Decisión pendiente:** determinar si «Volver al Índice» debe abrir el portal principal `../index.html`, dirigir a la introducción del módulo o usar un ancla estable nueva. La etiqueta actual sugiere índice principal, pero no se cambia sin definir destino único.
- **Estado:** hallazgo de navegación confirmado; sin cambios HTML/CSS. Siguiente: definir destino canónico, actualizar enlaces de forma atómica y validar navegación/historial.


## Registros archivados por límite de 30 checkpoints

### MAN-CP-UX-AUD-079 — secuencia de recepción y orden de trabajo
- Fecha: 2026-12-01. Cotejadas visualmente las seis diapositivas de `Modulo1_Presentacion_1_Protocolo_y_Orden.pptx` y las diapositivas 2–8 de presentación 2 con M3.
- **Orden/formulario:** presentación 1 detalla datos de cliente, vehículo, instalación y técnico; M3 contiene explicación e imágenes de formulario. Correspondencia general localizada.
- **Identidad:** fuente 1 y presentación 2 enumeran marca, modelo, color, año, placa y VIN. M3 línea aprox. 157 instruye comparar marca, modelo, placa y color; año y VIN no aparecen explícitos en esa lista, aunque puedan figurar en el formulario. Cobertura textual parcial.
- **Flujo:** presentación 2 establece 11 pasos específicos de recepción/inspección. M3 tiene un flujo de seis pasos bajo «Protocolo de Inspección y Recepción», pero incluye «Identificación de Señales y Puntos de Tierra» e «Instalación Eléctrica y Soldadura», que pertenecen a etapas posteriores. Además, el texto subsecuente enumera 1,2,3,4,6,7,8,9,10, sin apartado 5 explícito. Puede ser un flujo general reubicado o un esquema heredado; requiere decisión editorial, no renumerar por inferencia.
- **Caso de discrepancia:** presentación 1 incluye actividad donde placa de orden y vehículo no coinciden y pregunta si debe iniciar instalación; M3 ordena comparar y verificar, pero no desarrolla explícitamente el criterio de detener/escalar ante discrepancia en el bloque revisado.
- **Estado:** diferencias editoriales registradas; no se modificó M3. Siguiente: aclarar alcance del flujo, completar identidad (año/VIN) y criterio ante discrepancia con responsable editorial/técnico.


## Registros archivados por límite de 30 checkpoints

### MAN-CP-UX-AUD-080 — contenedores de texto vacíos
- Fecha: 2026-12-01. Búsqueda estática de contenedores `.text-block` sin contenido en M1–M10.
- M2: un bloque vacío en línea 300, inmediatamente después de la imagen `m1_modelos_de_gps_y_sus_funciones_11.png`.
- M5: dos bloques vacíos, líneas 166 y 289; uno sigue a la imagen de prevención de accidentes y otro a la secuencia de imágenes de desmontaje.
- No se localizaron encabezados, enlaces o botones vacíos ni imágenes sin src en esta comprobación.
- **Impacto:** marcado/espaciado innecesario y ruido estructural; posible residuo de edición. No se elimina hasta verificar que no funciona como separador intencional.
- **Estado:** análisis estático; sin cambios HTML. Siguiente: revisar efecto visual y retirar únicamente si no cumple función de espaciado.


## Registros archivados por límite de 30 checkpoints

### MAN-CP-UX-AUD-081 — verificación de rutas locales HTML
- Fecha: 2026-12-01. Se comprobaron 144 referencias locales href/src en index.html y M1–M10 contra el árbol actual de la rama.
- Resultado: 144 destinos existentes; 0 rutas de archivo locales rotas.
- Los fragmentos `#...` se evaluaron por separado; permanecen los 16 enlaces «Volver al Índice» sin destino local registrados en CP-078.
- **Límite:** comprobación estática del árbol; no valida carga HTTP, mayúsculas/minúsculas del servidor, permisos, MIME ni comportamiento del navegador.
- **Estado:** revisión estática de rutas completada; sin cambios. Siguiente: conservar este resultado como línea base y validar en navegador durante UX013-C.


## Registros archivados por límite de 30 checkpoints

### MAN-CP-UX-AUD-082 — asociación estructural de acordeones
- Fecha: 2026-12-01. Se verificó en M1–M10 la estructura de cada botón `.accordion` y su elemento hermano inmediato.
- Resultado: 30 botones accordion; los 30 están seguidos inmediatamente por un elemento `.panel`. No se detectaron asociaciones botón/panel incorrectas en esta pasada.
- Se mantienen 9 paneles sin ID (M6:3, M7:3, M10:3), por lo que la estructura existe pero `main.js` no puede asignar `aria-controls` a esos nueve casos.
- **Estado:** comprobación estática favorable para asociación estructural; sin cambios HTML/JS. Siguiente: asignar IDs únicos y comprobar relación ARIA después de corrección en navegador.


## Registros archivados por límite de 30 checkpoints

### MAN-CP-UX-AUD-083 — inicialización de navegación bloqueada por fetch
- Fecha: 2026-12-01. Revisión de orden de ejecución en `assets/js/navigation.js`.
- El callback `DOMContentLoaded` es async y ejecuta `await Promise.all` para obtener los nueve módulos restantes antes de registrar los listeners del botón toggle, TOC, clic exterior, teclado, resize, hashchange y popstate.
- Aunque cada fetch tiene catch y el script muestra un aviso si falla, los controles de navegación no reciben listeners hasta que todas las solicitudes resuelven o rechazan. Una solicitud lenta o pendiente puede retrasar la apertura/cierre del menú y el manejo de teclado/hash.
- **Impacto:** posible demora de interacción inicial, especialmente con conexión lenta o recursos de módulos pesados. No se midió en runtime; hallazgo de secuencia de código.
- **Estado:** análisis estático; sin cambios JS. Siguiente: separar la inicialización inmediata de controles del fetch del índice y renderizar el TOC progresivamente o con timeout controlado; medir con red lenta en navegador.


## Registros archivados por límite de 30 checkpoints

### MAN-CP-UX-AUD-084 — Pages deployment y límite de pruebas de navegador
- Fecha: 2026-12-01. GitHub Actions run `46705837660` para commit `3787fc127be8aa5cc514ee7b650638af9302dc0d` terminó con conclusión `success` (build/deploy de GitHub Pages).
- El workflow ejecutado se denomina «pages build and deployment»; su éxito acredita publicación, no pruebas UX, HTML, accesibilidad ni JavaScript.
- Se descargó el artifact `github-pages` del run exitoso anterior `46705273337` (commit `eed0e2e61b6fb091159de49f8fb2669ac4940604`) y se extrajo para intentar validar el sitio localmente. La versión contiene el mismo código HTML/CSS/JS; los commits posteriores de este tramo solo actualizan documentación.
- Chromium bloqueó el origen local `127.0.0.1` con el mensaje «Your organization doesn’t allow you to view this site»; el intento con archivo local no permitió completar la carga/automatización. No se sortearon las restricciones del entorno.
- **Resultado:** prueba de navegador no ejecutada; no se reportan mediciones de viewport, navegación, foco, teclado ni consola. UX013-C/D permanecen pendientes de un entorno de navegador autorizado.
- **Estado:** deployment de Pages exitoso; validación UX sin ejecutar. Sin cambios funcionales.


## Registros archivados por límite de 30 checkpoints

### MAN-CP-UX-AUD-085 — landmarks y metadatos básicos
- Fecha: 2026-12-01. Revisión estática de index.html y M1–M10.
- Las once páginas declaran `lang="es"`, meta viewport, title único, un `main`, un `header`, un `footer` y un `aside` con etiqueta accesible; el nav global declara `aria-label="Temas por módulo"`.
- **Resultado:** estructura base de página y metadatos consistentes en 11/11 archivos.
- **Límite:** no confirma orden real de lectura, anuncio por lector de pantalla, visibilidad/foco ni conformidad WCAG. Sin cambios.
- **Siguiente:** validar landmarks y nombres accesibles en lector de pantalla tras resolver issues de foco/encabezados.


## Registros archivados por límite de 30 checkpoints

### MAN-CP-UX-AUD-086 — consolidación del estado del plan UX013
- Fecha: 2026-12-01. Se actualizó `Plan_implementacion_UX013.md` con estado real de lotes A–F.
- A/B parcialmente ejecutados con análisis estático; C/D/E revisados estáticamente pero sin runtime; F pendiente hasta correcciones y entorno de prueba.
- Se documenta bloqueo de Chromium local por política organizacional y se distingue Pages build/deploy de pruebas UX.
- No se declara aceptación HTML5, WCAG, responsive ni navegador. Sin cambios funcionales.
- Siguiente: continuar auditoría estática restante y preparar backlog de correcciones; luego conseguir entorno autorizado para UX013-C–F.


## Registros archivados por límite de 30 checkpoints

### MAN-CP-UX-AUD-087 — parser HTML/CSS y syntax check JS
- Fecha: 2026-12-01. Se procesó el artifact Pages del commit `eed0e2e61b6fb091159de49f8fb2669ac4940604`; compare contra rama actual confirma que solo variaron archivos de gestión, no los archivos del sitio.
- `lxml/libxml2 HTMLParser(recover=False)`: 0 errores de parseo en index.html y M1–M10. Límite: no es parser/validador HTML5 de conformidad.
- `tinycss2`: 0 errores de parseo en `assets/css/style.css`.
- `node --check`: 3 scripts JS pasan sintaxis (`main.js`, `navigation.js`, `image-layout.js`).
- **Estado:** validación estática A/B ampliada; no se ejecutó runtime por bloqueo de Chromium local. Sin cambios funcionales.
- Siguiente: conservar validador HTML5 y pruebas de runtime como pendientes; completar revisión semántica/visual y mantener C–F bloqueadas hasta entorno autorizado.


## Registros archivados por límite de 30 checkpoints

### MAN-CP-UX-AUD-088 — consolidación de backlog MAN-069–087
- Fecha: 2026-12-01. Se actualizó `Consolidacion_prioridades_UX.md` con el estado de fuentes, validación estática y bloqueo de navegador, y se priorizaron hallazgos recientes.
- Se separaron P0 técnicos/OEM, P1 de cobertura editorial y UX funcional, P2 semántica/recursos y P3 regresión/pulido.
- No se implementaron correcciones funcionales. La fase de auditoría sigue abierta por fuentes II–VII y falta de pruebas de navegador autorizadas.
- Siguiente: continuar la auditoría de módulos/recursos y convertir el backlog P1 en tareas atómicas; no iniciar cambios P0 sin aprobación técnica.


## Registros archivados por límite de 30 checkpoints

### MAN-CP-UX-AUD-089 — densidad y apoyo visual por módulo
- Fecha: 2026-12-01. Se compararon métricas estructurales de M1–M10 (tamaño HTML, acordeones, paneles, imágenes, bloques de texto, tablas, avisos y listas).
- M6: 3 acordeones, 3 paneles, 0 imágenes, 3.3 KB. M8: 1 acordeón, 1 panel, 0 imágenes, 1 tabla de 2 fallas, 2.1 KB. M9: 2 acordeones, 2 paneles, 1 imagen (icono de advertencia), 2.3 KB. M10: 3 acordeones, 3 paneles, 0 imágenes, 2.4 KB.
- M2–M5 son más extensos y visuales (15–27 imágenes por módulo), M7 contiene 7 imágenes; la diferencia de densidad es marcada.
- **Interpretación:** posible desbalance de cobertura/soporte visual en M6/M8/M9/M10, pero no se clasifica como defecto confirmado sin las fuentes completas II–VII. No añadir imágenes ni texto por inferencia.
- **Estado:** diagnóstico estructural; sin cambios. Siguiente: cotejar esos módulos con fuentes originales cuando se recuperen y determinar si su brevedad es intencional o si falta contenido/figuras.


## Registros archivados por límite de 30 checkpoints

### MAN-CP-UX-AUD-090 — disponibilidad de extracción de fuentes II–VII
- Fecha: 2026-12-01. Se revisó `.github/workflows/extraccion-fuentes.yml`.
- El workflow extrae DOCX/PDF de `documentos/fuentes/`, texto y medios, y publica artifact `fuentes-extraidas`; está configurado con `workflow_dispatch` y push solo cuando cambia el propio archivo del workflow en la rama de trabajo.
- Las herramientas GitHub disponibles en esta sesión permiten lectura y cambios de repositorio, pero no exponen acción de dispatch de workflow. No se modificó el workflow ni se hizo un commit artificial para dispararlo.
- **Impacto:** no se puede ejecutar la extracción de fuentes II–VII desde esta sesión; continúa la limitación documentada en A.
- **Siguiente:** solicitar/usar un canal autorizado para ejecutar manualmente el workflow y descargar `fuentes-extraidas`; luego cotejar los DOCX/PDF con M2–M10 y medios visuales.


## Registros archivados por límite de 30 checkpoints

### MAN-CP-UX-AUD-091 — inventario real de fuentes del repositorio
- Fecha: 2026-12-01. Se consultó el árbol Git completo de la rama de trabajo.
- Se confirma que los originales II–VII existen en `documentos/fuentes/`: DOCX II (23,084,740 B), III (19,950,742 B), IV (22,324,821 B), V (23,977,682 B), VI (22,243,863 B), VII (12,177,399 B), además de `Manual Borrador.pdf` (13,957,866 B).
- **Corrección de estado:** las fuentes II–VII no están ausentes; el problema es que el conector no permite extraer/leer estos binarios de forma útil. La vía definida es `extraccion-fuentes.yml`, pero falta ejecutar el dispatch.
- Se añadió el inventario y la aclaración a `Consolidacion_prioridades_UX.md`.
- **Siguiente:** ejecutar workflow de extracción por UI/API autorizada, descargar artifact y comparar texto/medios con M2–M10.


## Registros archivados por límite de 30 checkpoints

### MAN-CP-UX-AUD-092 — profundidad del índice lateral en M3
- Fecha: 2026-12-01. Se cotejó la lógica de TOC (`navigation.js` consulta solo `.accordion`) con la estructura de M1–M10.
- M3 contiene un único acordeón para todo el bloque «7. Protocolo de Inspección y Recepción del Vehículo», con subsecciones internas, 11 bloques de texto y 22 imágenes. El TOC lateral solo ofrece ese único enlace y no permite saltar a los subtemas internos.
- M8 también tiene un solo acordeón, pero su contenido es breve (una tabla); no se clasifica igual de prioritario.
- **Impacto:** navegación profunda limitada y desplazamiento largo dentro de M3, especialmente en móvil.
- **Estado:** hallazgo UX confirmado por estructura/código; sin cambios. Siguiente: definir si se divide M3 en acordeones por etapas o si el TOC incorpora encabezados internos con IDs estables, cuidando no duplicar contenido ni alterar el orden fuente.


## Registros archivados por límite de 30 checkpoints

### MAN-CP-UX-AUD-093 — reduced-motion también en openSection
- Fecha: 2026-12-01. Se amplió la revisión de movimiento a `assets/js/main.js`.
- La función global `openSection(id)` también llama `panel.scrollIntoView({behavior:"smooth", block:"start"})` sin consultar `prefers-reduced-motion`. Por tanto, el hallazgo de CP-071 no se limita a `navigation.js`.
- La inicialización de acordeones en `main.js` asigna `aria-expanded` y solo establece `aria-controls` si el panel tiene ID; los nueve paneles sin ID continúan sin relación ARIA.
- **Estado:** revisión estática; sin cambios JS. Siguiente: centralizar desplazamiento accesible para navigation.js y main.js y respetar preferencia del sistema en ambos caminos.


## Registros archivados por límite de 30 checkpoints

### MAN-CP-UX-AUD-094 — verificación de uso de openSection
- Fecha: 2026-12-01. Se buscó `openSection(` en index.html, M1–M10 y los tres scripts compartidos.
- Resultado: solo aparece la definición en `main.js`; no hay invocaciones desde el HTML/JS actual.
- **Corrección de alcance:** el scroll suave de `openSection` no se activa en el flujo actual. Se conserva como deuda preventiva/dead code, no como defecto de runtime reproducido. El uso activo de scroll suave sin reduced-motion está en `navigation.js:navigateToHash`.
- **Siguiente:** decidir en revisión de código si se conserva y adapta `openSection` o se elimina como función sin uso; no priorizarlo sobre el camino activo de navegación.


## Registros archivados por límite de 30 checkpoints

### MAN-CP-UX-AUD-095 — smoke test HTTP del sitio compilado
- Fecha: 2026-12-01. Se levantó servidor HTTP local sobre el artifact Pages del commit `eed0e2e61b6fb091159de49f8fb2669ac4940604`; compare con la rama actual confirma que solo cambiaron documentos de gestión.
- Index + M1–M10: 11/11 HTTP 200.
- Referencias locales `href/src`: 144/144 HTTP 200; cero fallos.
- **Límite:** smoke test de archivos en artifact local; no prueba el dominio público, ejecución JS, interacción, responsive, foco, consola ni accesibilidad. Chromium sigue bloqueado por política.
- **Estado:** smoke test de rutas/recursos completado; sin cambios de código.


## Registros archivados por límite de 30 checkpoints

### MAN-CP-UX-AUD-096 — inicio de implementación reduced-motion
- **Fecha:** 2026-12-01. **Rama:** `redesign/manual-ux-2026-11-30`. **Commit base:** `8e9757921bb288a97d7444b8af550adc9e8b00c9`.
- Estado GitHub verificado: rama con 716 commits ahead y 1 behind respecto a main; no se modifica ni sincroniza main.
- Auditoría de `main.js` y `navigation.js` completada. Se confirma que navigation.js es el camino activo de hash/TOC; openSection no tiene llamadas internas localizadas.
- **Decisión:** conservar openSection como función global de compatibilidad y adaptar su scroll junto con navigateToHash.
- **Respaldos exactos:** main.js blob `6841e7e1c419323160f7952dd81b9f97ebf0c160`; navigation.js blob `f53bd7f9faaba5a1ca964a657293b986f7b61295`.
- **Plan:** `Plan_implementacion_UX014.md`.
- **Estado:** checkpoint de inicio; no se modifica código en este commit.
- **Siguiente:** implementar el cambio mínimo en ambos scripts y ejecutar pruebas de sintaxis y comportamiento simulado.


## Registros archivados por límite de 30 checkpoints

### MAN-CP-UX-AUD-097 — implementación reduced-motion
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: ac7a755df1f53ac301836ad59f7d0bca53e8f4e9.
- Se actualizaron únicamente assets/js/main.js y assets/js/navigation.js: ambos consultan prefers-reduced-motion antes de desplazarse.
- Con reduce se utiliza behavior auto; sin reduce se conserva behavior smooth.
- openSection(id) permanece como función global de compatibilidad.
- Comparación: una sustitución exacta en cada archivo; no cambian los demás flujos.
- Pruebas: compilación sintáctica V8 2/2 PASS; simulación reduce/no-preference PASS.
- Limitación: no se ejecutó navegador real ni prueba de interacción; sigue pendiente de entorno autorizado.
- Siguiente: Code Review del diff y continuar con la tarea de navegación profunda de M3 (MAN-UX-NAV-092).


## Registros archivados por límite de 30 checkpoints

### MAN-CP-UX-AUD-098 — inicio de navegación profunda M3
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 468432a84bf1540060c3e5984fbdccc2dce7fd85.
- Se verificó que el último commit es MAN-UX-A11Y-097; la rama continúa separada de main y main no se modifica.
- Auditoría de M3, navigation.js y style.css: un acordeón contiene dos h3 y siete h4; el TOC solo indexa acordeones; los headings internos no tienen IDs estables.
- Se define añadir nueve destinos internos, etiquetas data-toc-label y sublista TOC para M3; navigateToHash abrirá el panel ancestro antes del scroll.
- Respaldos: modulo3.html 697f3098379e6728f5a164221a7ae829cb035a29; navigation.js 3503d5013eceb4d0f99fcbaf6fed5a7adb7aaec0; style.css 46a4a3aec90c8ac0a37b2c40ec51ba138dafec7c.
- Plan: Plan_implementacion_UX015.md.
- Estado: checkpoint de inicio; no se modifica código en este commit.
- Siguiente: implementar el TOC secundario y apertura del panel contenedor, probar IDs, destinos y sintaxis.


## Registros archivados por límite de 30 checkpoints

### MAN-CP-UX-AUD-099 — implementación de navegación profunda M3
- Fecha: 2026-12-01. Commit de inicio: 974cb594d37793d23caf9e6ae4bbe856c3a0189a. Rama: redesign/manual-ux-2026-11-30.
- Se asignaron IDs estables y data-toc-label a diez headings del panel M3 (dos h3 y ocho h4). Se corrige el conteo de CP098, que indicó siete h4.
- navigation.js genera diez subenlaces bajo el acordeón principal, solo para M3.
- navigateToHash abre el panel ancestro cuando el hash apunta a un heading interno.
- style.css agrega sangría y jerarquía visual a .toc-sublist.
- Sin cambios de texto visible, numeración, imágenes ni orden de contenido.
- Pruebas: diez IDs/labels presentes, cero IDs duplicados, V8 syntax PASS, CSS braces PASS.
- Browser test real, teclado, historial y viewports siguen pendientes de entorno autorizado.
- Siguiente: Code Review del diff y continuar el backlog UX priorizado.


## Registros archivados por límite de 30 checkpoints

### MAN-CP-UX-AUD-100 — Code Review de navegación M3
- Fecha: 2026-12-01. Commit revisado: 10a53e9c67bb9a8fbe5f3379728942f12031d70b.
- Se revisó el diff de M3, navigation.js y style.css; los cambios funcionales se mantienen dentro del alcance.
- Confirmados diez IDs/data-toc-label únicos, sublista TOC solo para M3 y apertura del panel ancestro en hash interno.
- Se corrigió un cambio documental accidental en MAN-UX-SEM-082: permanecen nueve paneles sin ID pendientes. Se corrigieron los criterios de aceptación del plan/tarea a diez subtemas.
- **Resultado:** Code Review favorable tras correcciones documentales; sin cambios adicionales de código.
- **Pendiente:** prueba real de clicks, hash, historial, teclado, foco, scroll y responsive en entorno autorizado.
- **Siguiente:** continuar con el siguiente lote UX priorizado y mantener la prueba de navegador como pendiente explícita.


## Registros archivados por límite de 30 checkpoints

### MAN-CP-UX-AUD-101 — inicio de asignación de IDs ARIA
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 47afa429646082482247189f94dee19226ee89f5.
- Auditoría: M6 tiene 3/3 paneles sin ID; M7 tiene 3/5 sin ID y dos existentes; M10 tiene 3/3 sin ID. Total nueve faltantes.
- Los 11 botones y paneles son adyacentes. main.js ya asigna aria-controls si el panel inmediato tiene ID.
- Respaldos: M6 fd573142970e658f2b63de68368555154542631e; M7 6d82343050dbb4e1a5a6bff4b4219b69caa16031; M10 6293953f54195640450043910563b38fb8473434.
- Plan: Plan_implementacion_UX016.md.
- Estado: checkpoint de inicio; sin cambios HTML en este commit.
- Siguiente: añadir IDs a los nueve paneles, preservar los dos IDs existentes de M7 y verificar asociaciones.


## Registros archivados por límite de 30 checkpoints

### MAN-CP-UX-AUD-102 — implementación de IDs ARIA
- Fecha: 2026-12-01. Commit de inicio: f7a2f4b8c8086f486b42e2893eb8080f5d8618d0. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron nueve IDs estables a paneles M6 (3), M7 (3 faltantes) y M10 (3).
- Se conservaron los dos IDs existentes de M7.
- Los 11 botones y paneles mantienen adyacencia; 11/11 paneles tienen ID único.
- main.js asigna aria-controls cuando panel.id existe; no se modificó JS.
- Pruebas estáticas: cero IDs duplicados en los tres documentos; conteos M6 3/3, M7 5/5, M10 3/3.
- Browser/lector de pantalla pendiente.
- Siguiente: continuar con el siguiente hallazgo UX priorizado; no cerrar accesibilidad hasta pruebas runtime.


## Registros archivados por límite de 30 checkpoints

### MAN-CP-UX-AUD-103 — inicio de corrección de enlaces de retorno
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 0907d7a1f8f3cb29350d612db7c8d17735e6cbf2.
- Auditoría M1–M10: 19 enlaces back-to-top; 16 fragmentos rotos en M2/M3/M4/M5/M7/M8/M9 y 3 válidos en M1.
- Decisión: el enlace inferior vuelve al inicio del módulo, no al portal. Se añadirá #inicio-modulo al header de cada módulo y se estandarizará la etiqueta "↑ Volver al inicio del módulo".
- El enlace superior "Volver al Índice Principal" mantiene ../index.html.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX017.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar los diez IDs de header y corregir los 19 enlaces, validar destinos y preservar los links al portal.


## Registros archivados por límite de 30 checkpoints

### MAN-CP-UX-AUD-104 — enlaces de retorno corregidos
- Fecha: 2026-12-01. Commit de inicio: d4063f6b620e7174cb03bd25de5ffaf58d4690d1. Rama: redesign/manual-ux-2026-11-30.
- Se añadió id="inicio-modulo" a los diez headers.
- Se corrigieron y estandarizaron 19 enlaces inferiores (16 rotos y 3 válidos de M1) a #inicio-modulo con etiqueta "Volver al inicio del módulo".
- Los diez enlaces superiores al portal ../index.html se conservaron.
- Pruebas estáticas: 10/10 headers, 19/19 enlaces inferiores, 10/10 enlaces al portal; cero referencias href al fragmento antiguo.
- Sin cambios al contenido técnico.
- Browser test real pendiente.
- Siguiente: Code Review y continuar con la siguiente tarea P1 de UX/semántica.


## Registros archivados por límite de 30 checkpoints

### MAN-CP-UX-AUD-105 — Code Review de enlaces de retorno
- Fecha: 2026-12-01. Commit revisado: 7e7f770396c306d98b1cd5757e485b9c2da89196.
- Code Review favorable: diez headers con id="inicio-modulo", 19 enlaces inferiores al destino y diez enlaces superiores al portal preservados.
- M1 se estandarizó junto con M2/M3/M4/M5/M7/M8/M9; M6/M10 reciben el ancla para uniformidad.
- Sin cambios de contenido técnico ni de navegación lateral.
- Browser test real pendiente para scroll y restauración de posición.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog UX.


## Registros archivados por límite de 30 checkpoints

### MAN-CP-UX-AUD-106 — inicio de corrección de foco TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: cd04ce15d613689ec6751b1ace638526cdd39e67.
- Auditoría navigation.js: abrir menú enfoca primer enlace; Escape/toggle restaura foco al toggle; clic exterior no restaura; navegación TOC cierra sidebar pero deja foco en enlace oculto; hash inicial/popstate tampoco enfocan destino.
- Decisión: enfocar botón accordion cuando el hash apunta al panel; enfocar heading/destino en otros casos, añadiendo tabindex=-1 solo si hace falta.
- Mantener clic exterior sin restauración, Escape/toggle con restauración y aviso role=status.
- Respaldo: navigation.js c4c2c163b1f7ee7c815a0ca1c50a5dff0385e79f.
- Plan: Plan_implementacion_UX018.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: implementar el foco tras cierre del sidebar y verificar rutas de hash, recarga, historial y error de fetch mediante pruebas estáticas/simuladas.


## Archivo de checkpoints anteriores (traslado por límite de 30 registros)

### MAN-CP-UX-AUD-138 — Code Review del glosario M1
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit revisado: a5acbcee9ae8ae72e9e6c89b6910c71c4e681da3.
- Code Review favorable: cero blocking issues, cero non-blocking de código y cero nitpicks.
- Dos ordinales corregidos y una errata; secuencia 1–18 validada.
- Comparación inversa coincide con respaldo; definiciones, estructura, IDs, hrefs y src preservados.
- GitHub Pages run 46729186813: build/deploy success.
- MAN-UX-EDT-137 completada en código y revisión.
- Pendiente editorial: cotejar los términos añadidos y diferencias frente a PDF Parte I p. 8; no alterar definiciones sin fuente/validación.
- Siguiente: continuar con el siguiente hallazgo editorial P2 que pueda verificarse con fuente disponible, manteniendo los bloqueos OEM y browser explícitos.


### MAN-CP-UX-AUD-138 — Code Review del glosario M1
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit revisado: a5acbcee9ae8ae72e9e6c89b6910c71c4e681da3.
- Code Review favorable: cero blocking issues, cero non-blocking de código y cero nitpicks.
- Dos ordinales corregidos y una errata; secuencia 1–18 validada.
- Comparación inversa coincide con respaldo; definiciones, estructura, IDs, hrefs y src preservados.
- GitHub Pages run 46729186813: build/deploy success.
- MAN-UX-EDT-137 completada en código y revisión.
- Pendiente editorial: cotejar los términos añadidos y diferencias frente a PDF Parte I p. 8; no alterar definiciones sin fuente/validación.
- Siguiente: continuar con el siguiente hallazgo editorial P2 que pueda verificarse con fuente disponible, manteniendo los bloqueos OEM y browser explícitos.


### MAN-CP-UX-AUD-138 — Code Review del glosario M1
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit revisado: a5acbcee9ae8ae72e9e6c89b6910c71c4e681da3.
- Code Review favorable: cero blocking issues, cero non-blocking de código y cero nitpicks.
- Dos ordinales corregidos y una errata; secuencia 1–18 validada.
- Comparación inversa coincide con respaldo; definiciones, estructura, IDs, hrefs y src preservados.
- GitHub Pages run 46729186813: build/deploy success.
- MAN-UX-EDT-137 completada en código y revisión.
- Pendiente editorial: cotejar los términos añadidos y diferencias frente a PDF Parte I p. 8; no alterar definiciones sin fuente/validación.
- Siguiente: continuar con la revisión de figuras faltantes de preinstalación y limpieza final, manteniendo los bloqueos técnicos P0 explícitos.


### MAN-CP-UX-AUD-139 — continuación de figuras de preinstalación y limpieza
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 0b17e79e2d56c6cf183e6fc9a9ff36f6dd4ae4ce.
- Siguiente actividad retomada según MAN-CP-UX-AUD-138: MAN-UX-IMG-072.
- Inventario actual confirma 84 PNG; M3 imagen 8 (baterías) y 10 (relé) mantienen correspondencia temática. M3 métodos de voltaje sin figura específica confirmada; M5 coaxial/fibra sin equivalente exacto identificado; higiene/limpieza final sigue sin bloque/figuras localizados.
- Recursos sin referencia HTML previamente detectados: intro_manual_borrador_i_1.png y tracklink_logo.png. No se asignan ni eliminan sin inspección visual.
- PDF presentaciones/Modulo 1.pdf está versionado; PPTX de preinstalación citado en auditoría histórica no aparece en el árbol actual. El conector no permite inspeccionar blobs binarios en esta sesión.
- No se modificaron HTML, CSS, JS ni imágenes. Tarea permanece abierta; no se inventó correspondencia visual ni contenido técnico.
- Plan UX031 creado. Siguiente: recuperar PDF/PPTX/PNG en formato visual verificable, completar matriz fuente→figura→destino y solo entonces decidir edición editorial.


### MAN-CP-UX-AUD-140 — inicio de higiene y limpieza final
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 50bcd427a984104a9e084e67e7110ad7d92ea73b.
- Tarea: MAN-UX-EDT-140; fase UX032. Se audita M6 y se coteja el apartado 4.4 del DOCX Parte III con PDF p.37 y la referencia de Parte VII.
- Hallazgo: M6 contiene 6.1–6.3 y no incluye higiene/limpieza final. Se planifica añadir 6.4 dentro de la sección de desmontaje.
- Respaldo exacto de M6: blob SHA `3e1cb5c85845d0cb7c74ae3f41ec55d654949a52`; creado antes de la implementación.
- Se inspecciona la comparación coaxial/fibra de la fuente; contiene marca de agua Teachoo y queda excluida de publicación hasta confirmar derechos.
- Sin cambios funcionales en este checkpoint. Siguiente: añadir el contenido textual de fuente como 6.4, ejecutar pruebas estáticas, comparar y revisar.


### MAN-CP-UX-AUD-141 — cierre de implementación de higiene final
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e5f8d171c31357b60e5f78865d882b8a78ce180d.
- MAN-UX-EDT-140 implementada y revisada; MAN-UX-IMG-072 continúa abierta por derechos de imagen coaxial/fibra y figura de voltaje no localizada.
- M6 añade 6.4; 4 acordeones/4 paneles, IDs únicos y main único. Contenido 6.1–6.3 preservado.
- Respaldo exacto comparado: blob SHA `3e1cb5c85845d0cb7c74ae3f41ec55d654949a52`.
- Code Review favorable; pruebas estáticas PASS. Navegador/teclado responsive pendiente.
- Siguiente: resolver imagen coaxial/fibra con recurso de licencia confirmada y continuar auditorías no bloqueadas por OEM.


### MAN-CP-UX-AUD-142 — cotejo editorial del glosario M1
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: fed85c94397c76252f43557513a24ca5a53186f0.
- MAN-UX-EDT-137: numeración 1–18 y errata completadas; cotejo con DOCX Parte I y PDF p.8 realizado.
- Fuente: 14 términos; HTML: 18. Se identifican cuatro términos suplementarios y tres diferencias de alcance (Ubicación/Telemática, Pruebas/Pruebas de Plataforma y Datos de Orden de Trabajo/Datos de instalación).
- No se alteran definiciones ni se eliminan entradas sin aprobación editorial. Tarea permanece abierta para validación de contenido.
- Siguiente: resolver aprobación editorial de términos suplementarios/diferencias; en paralelo continuar MAN-UX-IMG-072 sin publicar recursos de terceros.


### MAN-CP-UX-AUD-143 — auditoría comparativa M6/M8/M9/M10
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 01860c8a2c8de49e1db7399abaa24461ba7c42c0.
- Se recupera artifact fuentes-extraidas (run 46716821513) y se cotejan DOCX Partes II–VII con cuatro módulos.
- Hallazgos: M6 cobertura parcial; M8 omisión sustancial del diagnóstico de Parte VII; M9 cobertura insuficiente de casos especiales/vehículos no convencionales; M10 afirmaciones específicas sin respaldo OEM localizado.
- No se modifica HTML ni contenido técnico; relay, corte, Smart Key, fusibles y HV quedan condicionados a revisión técnica/OEM.
- Plan UX033 y registro de tarea creados. MAN-UX-CONT-089 permanece abierta hasta aprobación, implementación y pruebas.
- Siguiente: validar estructura y alcance editorial/técnico; implementar por módulos con respaldo exacto y pruebas.


### MAN-CP-UX-AUD-144 — extracción verificable y cotejo periféricos Parte VII
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: f37123fcad4656cefda68ac94d4282db8487256f.
- Artifact `fuentes-extraidas` ID 15526130421 recuperado: 280 entradas, 140 MiB, SHA-256 `f0e44a537446c75d1db232f9c276a20c5492662c583f104bfc87e60f6536f820`.
- Inventario: texto DOCX I–VII, 223 medios DOCX, PDF texto y 40 páginas renderizadas, 8 PNG web y manifiesto TSV.
- Cotejo inicial Parte VII: brechas en micrófono/privacidad, parlante, buzzer, sensor de temperatura, sensor de combustible y checklist general de 13 grupos.
- No se modificó HTML ni se añadieron pinouts. Procedimientos de audio, sensores, relés/bloqueos y privacidad requieren revisión técnica/OEM/editorial.
- MAN-SRC-090: subfase de extracción completada. MAN-SRC-091 y MAN-SRC-096 continúan abiertas para cotejo y validación.
- Plan UX034 creado; siguiente: revisar propuesta de checklist general y continuar matriz de cobertura por fuente/módulo/figura.


### MAN-CP-UX-AUD-145 — inicio de matriz de requisitos de instalación
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 61e044a6d996bdbc9e180cd4f7169448138fdc69.
- Tarea MAN-SRC-097 / UX035; auditoría estructural de M1–M10 y revisión de Parte VII secciones 7, 8.8 y 8.9.
- Sección 7 contiene 13 grupos; 8.8 es el checklist final en cinco bloques; 8.9 desarrolla criterios de aceptación y se solapa con sección 7.
- Regla editorial: 8.8 queda como checklist operativo único; no copiar casillas en los módulos. Mapear contenido formativo a módulos temáticos.
- Sin cambios HTML. Siguiente: completar matriz fuente→módulo, marcar cobertura y proponer distribución sin duplicaciones.


### MAN-CP-UX-AUD-146 — matriz de cobertura de requisitos de instalación
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 31ae406c6ed998fd0256cf00f55254d7872b8a3f.
- MAN-SRC-097 / UX035: matriz fuente→M1–M10 completada para los 13 grupos de Parte VII sección 7.
- Resultado: 11 grupos parciales; instalación del GPS y antena con cobertura insuficiente; relés/bloqueo presentes con reserva técnica/OEM.
- Parte VII 8.8: cinco bloques de checklist final; no hay copia equivalente completa en la web. M4 sección 20 solo enumera tres fotos de certificación.
- Propuesta: incorporar 8.8 una sola vez en M4 sección 20; usar 8.9 como criterio editorial, sin duplicarlo como checklist. Mantener documentación en M3, limpieza en M6 y diagnóstico en M8.
- Sin cambios HTML; sin validación OEM ni inspección visual completa de medios.
- Entregable: Matriz_requisitos_instalacion_UX035.md. Siguiente: revisión editorial y aprobación técnica para fases A–D.


### MAN-CP-UX-AUD-147 — inicio de ampliación editorial M3/M4
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 562809f8ce38682efa168a821d0979414c6b4412.
- Tarea MAN-UX-EDT-141 / UX036. Alcance: M4 tendido/protección y ubicación/fijación GPS; M3 campos de registro de instalación.
- Fuente: Parte VII §7.6, §7.7 y §8.3. M4 §13 ya cubre parcialmente tierra/chasis; no duplicar.
- Respaldos exactos previos: M3 blob 96196b4985c0036f831562b8489dd6993e2b1477; M4 blob d4e5876d1f2097e914269c9d26768298b7fd3f36.
- Sin cambios funcionales en este commit. Siguiente: añadir solo criterios explícitos de fuente y comparar contra los blobs de respaldo.


### MAN-CP-UX-AUD-148 — implementación editorial M3/M4
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de implementación: bc394856634b3378a86ce170c02f17e98fc5a1a3.
- M4: añadidas subsecciones de tendido/protección del cableado y ubicación/fijación del GPS, basadas en Parte VII §7.6–7.7.
- M3: añadidos campos de registro IMEI, SIM, funciones instaladas, observaciones y condiciones para futuras intervenciones, basados en Parte VII §8.3.
- M4 sección 13 (terminales/tierra) preservada sin duplicación.
- Comparación inversa contra blobs originales: PASS; 0 IDs duplicados; 0 errores de balance de etiquetas en revisión estática; sin cambios CSS/JS/medios/IDs existentes.
- Build Pages y navegador real pendientes. MAN-UX-EDT-141 permanece abierta hasta completar verificaciones.


### MAN-CP-UX-AUD-149 — inicio del checklist único 8.8
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: c27be2dcf99386a7b709f9122b955d5e83c129ed.
- Tarea MAN-UX-EDT-142 / UX037. Se audita M4 sección 20 y la Parte VII §8.8.
- M4 sección 20 contiene tres fotos de certificación; no existe checklist completo en los módulos.
- Respaldo exacto M4: blob cb10dc735cd2bd3e010e082a5e8247b8af39cf01.
- Propuesta: incorporar 8.8 una sola vez en M4 sección 20, con sus cinco bloques; no copiar casillas a M3/M6/M8.
- Sin cambios HTML. Siguiente: añadir checklist fiel a la fuente y verificar que las cinco secciones estén completas y no se dupliquen.


### MAN-CP-UX-AUD-150 — checklist único 8.8
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de implementación: be42bd44d32db158ce4baa97ad37340b2263bcd4.
- Se incorpora el checklist de Parte VII §8.8 en M4 sección 20, después de «Fotos de Certificación».
- Cinco bloques y 27 puntos: pruebas manuales 6; dispositivo/componentes 6; reinstalación de paneles 5; inspección visual 5; herramientas/limpieza 5.
- Se mantienen condiciones «cuando aplique». No se añaden métodos de prueba ni requisitos externos a la fuente.
- Comparación inversa contra respaldo cb10dc735cd2bd3e010e082a5e8247b8af39cf01: PASS. 8 IDs, 0 duplicados, 0 desbalances de etiquetas; CSS/JS/medios/navegación intactos.
- Pages y navegador real pendientes; MAN-UX-EDT-142 permanece abierta hasta verificaciones.




## Archivo de checkpoints anteriores (traslado por límite de 30 registros)

### MAN-CP-UX-AUD-151 — GitHub Pages y estado de M3/M4
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- GitHub Pages run 46740883106, commit de código 3a3ad3205a936cd668036052b94b1f65ab3fb787: build/deploy SUCCESS.
- El commit 226253dbfa938eb07dc04968a1b34ca26396d298 añade únicamente documentación; no cambia los módulos.
- MAN-UX-EDT-141 y MAN-UX-EDT-142: implementación y revisión estática completadas; Pages SUCCESS; prueba real de navegador responsive/teclado sigue pendiente.
- Sin prueba visual afirmada. main permanece intacta.




## Checkpoints trasladados por límite de 30 registros

### MAN-CP-UX-AUD-151 — GitHub Pages y estado de M3/M4
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- GitHub Pages run 46740883106, commit de código 3a3ad3205a936cd668036052b94b1f65ab3fb787: build/deploy SUCCESS.
- El commit 226253dbfa938eb07dc04968a1b34ca26396d298 añade únicamente documentación; no cambia los módulos.
- MAN-UX-EDT-141 y MAN-UX-EDT-142: implementación y revisión estática completadas; Pages SUCCESS; prueba real de navegador responsive/teclado sigue pendiente.
- Sin prueba visual afirmada. main permanece intacta.


### MAN-CP-UX-AUD-152 — inicio de triage no invasivo M8
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 9ecffbf5aeca8517110bd67b542a407ed9f1cc97.
- Tarea MAN-UX-EDT-143 / UX038, subfase M8 de MAN-UX-CONT-089.
- M8 actual: tabla con dos síntomas; Parte VII añade flujo general y otros síntomas de instalación/servicio.
- Respaldo exacto M8: blob edd42d335e336298392c93bc72ee5c87fc104ff9.
- Exclusiones: sin pasos de corte, relay, fusibles, restauración de circuitos, corriente en serie, alimentación temporal por ignición o procedimientos de batería hasta revisión técnica. No usar ±0,60 mA como umbral universal.
- Sin cambios HTML. Siguiente: incorporar flujo de triage no invasivo y tabla por síntoma, luego comparar y revisar.




## Checkpoints trasladados por límite de 30 registros

### MAN-CP-UX-AUD-153 — triage no invasivo M8
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit: 16fc2c17847c038eb76d9da43443361f0fa00438.
- M8 incorpora flujo inicial de seis pasos y tabla con ocho síntomas/primeras verificaciones seguras.
- Se excluyen procedimientos eléctricos detallados, fusibles, relés, cortes, restauración, corriente en serie, alimentación por ignición y pruebas de batería.
- Revisión estática: 5 IDs, 0 duplicados, 0 desbalances de etiquetas; 9 filas HTML (encabezado + 8 síntomas).
- GitHub Pages y navegador real pendientes; MAN-UX-EDT-143 permanece abierta hasta build y pruebas.




## Checkpoints trasladados por límite de 30 registros

### MAN-CP-UX-AUD-154 — build Pages M8
- GitHub Pages run 46742053769: build/deploy SUCCESS para commit 16fc2c17847c038eb76d9da43443361f0fa00438.
- M8: flujo de triage y tabla de ocho síntomas desplegados correctamente.
- Prueba real de navegador responsive/teclado pendiente. MAN-UX-EDT-143 sigue abierta hasta completar QA visual autorizado.




## Checkpoints trasladados por límite de 30 registros

### MAN-CP-UX-AUD-155 — inicio de evaluación de factibilidad M9
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 05b46cca11f3b0aeaf87363504b079e0aae31eff.
- Tarea MAN-UX-EDT-144 / UX039. Alcance: factibilidad previa para vehículos especiales y límites de intervención.
- Fuentes: Parte V §6.5.1–6.5.2; Parte VI §6.5.6; Parte VII §11.
- M9 actual: advertencia HV y caso de parabrisas térmico; falta evaluación general de factibilidad.
- Respaldo exacto M9: blob 67a5f7872ec32f4f658a6fb7ea8ab835b10a932a.
- Exclusiones: sin métodos de bloqueo, conexiones Push Start, corte de bomba, pinouts, voltajes, modelos restringidos ni intervención HV.
- Sin cambios HTML. Siguiente: añadir criterios generales de evaluación y suspensión, y comparar contra el respaldo.




## Checkpoints trasladados por límite de 30 registros

### MAN-CP-UX-AUD-156 — inicio de normalización de M10
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 61ba35d91de85e16a7cd24e0879c18119f8aeafe.
- Tarea MAN-UX-EDT-145 / UX040. Se auditan afirmaciones VAG, Toyota/Lexus y BMW/Mini frente a Partes V–VII.
- No se localiza respaldo OEM para gestión de energía/sleep VAG, DC/DC/arranque auxiliar Toyota/Lexus ni tiempo de 15–20 min BMW/Mini.
- Parte V solo contiene referencia a bomba temporizada en algunos vehículos europeos; Parte VI §6.5.6 exige método comprobado para vehículos de alta gama; Parte VII §11 exige detener y consultar si falta información.
- Respaldo exacto M10: blob 1b85816a3525fa4df7f8284d0270ea34745cf688.
- Sin cambios HTML. Siguiente: sustituir afirmaciones no verificadas por criterios generales de validación OEM, sin agregar procedimientos.




## Checkpoints trasladados por límite de 30 registros

### MAN-CP-UX-AUD-157 — M9 factibilidad y Pages
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit: 61ba35d91de85e16a7cd24e0879c18119f8aeafe.
- M9 incorpora evaluación de factibilidad y límites de suspensión/escalamiento; sin métodos de bloqueo ni procedimientos HV.
- Comparación inversa PASS; 6 IDs, 0 duplicados, 0 desbalances de etiquetas.
- GitHub Pages run 46742798746: SUCCESS. Navegador real pendiente.



## Checkpoints trasladados por límite de 30 registros

### MAN-CP-UX-AUD-158 — normalización M10
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit: 5828ffa0c760f8d182377117331f84cae02bf0d3.
- Se sustituyen tres afirmaciones de fabricante sin respaldo OEM por criterios generales de consulta documental específica y no generalización.
- Comparación inversa PASS; 7 IDs, 0 duplicados, 0 desbalances de etiquetas. Sin nuevos procedimientos técnicos.
- GitHub Pages y navegador real pendientes.




## Checkpoints trasladados por límite de 30 registros

### MAN-CP-UX-AUD-159 — build Pages M10
- GitHub Pages run 46743132684: build/deploy SUCCESS para commit 5828ffa0c760f8d182377117331f84cae02bf0d3.
- M10: afirmaciones sin respaldo sustituidas por cautelas generales OEM; despliegue exitoso.
- Prueba real responsive/teclado pendiente.




## Checkpoints trasladados por límite de 30 registros

### MAN-CP-UX-AUD-160 — inicio de precisión de desmontaje M6
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: aa3c1c0a4d2d9bd5b599d1b285cb39f771ddb24b.
- Tarea MAN-UX-EDT-146 / UX041. M6 §6.2 requiere corregir «fuerza firme y constante» por presión suave, uniforme y gradual.
- Parte III §1.5 respalda apagar el vehículo antes de desconectar conectores periféricos y registrar su orientación; §1.6 respalda almacenamiento ordenado de piezas/tornillos/clips y reporte de daños.
- Respaldo exacto M6: blob ea5f17faaf0a8752d6092e9fdc2f385e300fa42e.
- Restricción: no recomendar desconexión de batería ni agregar procedimientos eléctricos.
- Sin cambios HTML. Siguiente: aplicar corrección acotada y revisar contra respaldo.




## Checkpoints trasladados por límite de 30 registros

### MAN-CP-UX-AUD-161 — M6 desmontaje
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit: 61588526cfedc667cd3fcfbe404b8b47a175eb61.
- §6.2 corregido a presión suave/uniforme/gradual; conectores: vehículo apagado, revisar orientación/seguro, no tirar de cables, referencia fotográfica.
- Nuevo acordeón 6.5: almacenamiento ordenado y reporte inmediato de daños.
- Comparación inversa PASS; 9 IDs, 0 duplicados, 0 desbalances de etiquetas. Sin CSS/JS/medios/IDs existentes.
- No se añadió recomendación de desconectar batería ni procedimiento eléctrico. Pages y navegador real pendientes.




## Checkpoints trasladados por límite de 30 registros

### MAN-CP-UX-AUD-162 — integridad de archivos de tareas
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Base: b059ea0bcc2106bfc318d85a73fd99bde8a0d518.
- Tareas_activas_4.md restaurado desde blob original 9a1c9e135ae2235c9ea2848aee6f2c21c946d00e (9,827 caracteres).
- Tareas_activas_3.md normalizado a 6,096 caracteres, con MAN-UX-EDT-141/142 una sola vez.
- Nuevos archivos: Tareas_activas_5.md (5,382 caracteres) y Tareas_activas_6.md (4,274 caracteres) para UX038–UX041.
- Duplicados eliminados; registros preservados. Sin cambios HTML.




## Checkpoints trasladados por límite de 30 registros

### MAN-CP-UX-AUD-163 — build Pages M6
- GitHub Pages run 46744136947: build/deploy SUCCESS para commit 61588526cfedc667cd3fcfbe404b8b47a175eb61.
- M6: corrección de desmontaje y acordeón de almacenamiento desplegados correctamente.
- Prueba real responsive/teclado pendiente.




## Checkpoints trasladados por límite de 30 registros

### MAN-CP-UX-AUD-164 — corrección de referencia Pages M6
- Run 46744136947 concluyó SUCCESS para el commit desplegado b059ea0bcc2106bfc318d85a73fd99bde8a0d518.
- Ese commit incluye como ancestro el cambio funcional M6 61588526cfedc667cd3fcfbe404b8b47a175eb61.
- El run asociado directamente al commit 615885... fue cancelado; el build SUCCESS es el run del commit b059...




## Checkpoints trasladados por límite de 30 registros

### MAN-CP-UX-INTRO-IMG-001 — inicio de recuperación de introducción e imágenes
- Fecha: 2026-12-01. Rama: `redesign/manual-ux-2026-11-30`.
- Se verificó la brecha: portada contiene solo un resumen; M1 no incluía la introducción original del PDF p. 5 y comenzaba con «Control documental y presaberes».
- Se recuperó artifact `fuentes-extraidas`, ID 15430556642 (132 MB; ZIP local 127 MB), con texto del PDF maestro y medios DOCX I–VII.
- Se inspeccionó visualmente la hoja de contacto de medios de Parte I: vehículos (image1), logotipo (image2), familia de equipos (image3/image5), GV75W (image4), etiquetas de equipos/pines GV300 (image6/image7), conectores de 16 pines (image8/image9), GV58LAU y leyenda de cableado (image11), etiqueta de cableado (image12), multímetro (image13), probador de línea (image14) y advertencia (image10); image1–14 y hdphoto1 suman 15 referencias. La ubicación definitiva de cada figura se decidirá cotejando la estructura DOCX y el HTML de cada módulo.
- Respaldos exactos de index, M1, CSS, Auditoría, Tareas_activas y checkpoint guardados en `documentos/gestion/respaldo/2026-12-01_MAN-UX-INTRO-IMG/` antes de la edición funcional.
- Auditoría MAN-UX-INTRO-IMG-001 registrada en `Auditoría.md`.
- Commit funcional `f0154bb2cd4a4cae7ff2438feacfb36ac84ceec3`: cuatro párrafos íntegros de introducción PDF p. 5 incorporados como sección visible en M1, antes del primer acordeón. Verificación estática: sección presente, texto inicial/final presente, orden correcto, 0 IDs duplicados.
- **Pendiente:** recuperar jerarquía completa de presaberes M1; cotejar las 14 imágenes gráficas de Parte I con módulos 1–3 y confirmar qué recursos ya están publicados; completar la matriz para las siete partes DOCX y PDF; inspección de todas las 79 figuras; prueba real responsive/teclado y Code Review. Beta sigue reservada para cuando no queden tareas de implementación.




## Checkpoints trasladados por límite de 30 registros

### MAN-CP-UX-PRESABERES-002 — cierre de implementación de presaberes M1
- Fecha: 2026-12-01. Rama: `redesign/manual-ux-2026-11-30`.
- Tarea MAN-UX-PRESABERES-002: se recuperan los apartados DOCX Parte I §1.1–1.4 (definición de rastreo GPS, fundamentos, componentes del sistema y diferenciación de usos) y se insertan antes del material suplementario actual en el acordeón de presaberes.
- Commit funcional: `27ad18edce2881f300659e97d0f72a7cf6a4367f`; M1 blob `6930f0d7d15e40e23e0407bec4931270306ec667`.
- Respaldo exacto M1: `documentos/gestion/respaldo/2026-12-01_MAN-UX-PRESABERES-002/modulos__modulo1.html`, blob original `d43cc6d5cd886573de047c7fa82b4ed67e538f44`. También respaldados Auditoría, Tareas_activas, checkpoint y CHANGESLOGS antes de sus respectivas actualizaciones.
- Comparación inversa: PASS; se conservan introducción, control de versiones, SMS, GPS vs. rastreador, glosario y contenido posterior.
- Verificación estática: cuatro apartados presentes/en orden, 0 IDs duplicados, etiquetas HTML balanceadas. Code Review estático favorable: 0 blocking, 0 non-blocking, 0 nitpicks.
- Registro actualizado en Auditoría, Tareas_activas y CHANGESLOGS. No se ejecutó Beta ni se afirma prueba real de navegador o build Pages.
- Pendiente global: QA visual responsive/teclado y continuar cotejo de imágenes y demás brechas fuente. Siguiente: continuar la matriz de figuras DOCX Parte I y ubicar los recursos del multímetro/probador de línea en el módulo correcto, sin duplicar activos ni asumir correspondencias por nombre.




## Checkpoints trasladados por límite de 30 registros

### MAN-CP-UX-TOOLS-003 — inicio de recuperación visual de herramientas M5
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- Se inicia MAN-UX-TOOLS-003 tras cerrar MAN-UX-PRESABERES-002. Auditoría de M5 confirma que el panel «Herramientas y Equipo de Medición» incluye probador de línea y herramientas manuales, pero no el multímetro digital que aparece como primera herramienta en DOCX Parte I, capítulo III.
- Inventario real de assets: existen seis imágenes m1_herramientas_necesarias_1.png–_6.png; M5 las referencia. La primera ya representa un probador de línea; las restantes son desarmadores y herramientas manuales. No existe asset de multímetro publicado ni referencia a uno en los diez módulos.
- La imagen fuente image13.png (multímetro) está en el artifact extraído; image14.jpeg (probador) ya está cubierto temáticamente por el asset de M5. No se crea una ruta a un recurso ausente ni se duplica el probador.
- Respaldo exacto de M5 creado antes de cambios: blob e09da122aa34692ce3a8252077be9fc3196543c6 en documentos/gestion/respaldo/2026-12-01_MAN-UX-TOOLS-003/.
- Auditoría MAN-UX-TOOLS-003 y tarea activa registradas. No se modifica código en esta fase.
- Próximo paso: resolver la transferencia íntegra de la imagen fuente o continuar con otra correspondencia de figuras verificable sin modificar recursos binarios ausentes. No agregar procedimientos eléctricos potencialmente peligrosos del texto fuente sin revisión técnica.




## Checkpoints trasladados por límite de 30 registros

### MAN-CP-UX-TOOLS-003A — descripción segura del multímetro M5
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- Tarea MAN-UX-TOOLS-003A: se añade en M5 una descripción general del multímetro digital, antes del probador de línea, y una advertencia explícita contra el uso de escalas de resistencia o corriente en circuitos energizados.
- Commit funcional: d62cdbdbea9ceb654b50e00e2b43c62de42fc8b3; blob M5 cdc34271f74f29273bce366b814ca4bfd3cdc565.
- Respaldo exacto M5: blob e09da122aa34692ce3a8252077be9fc3196543c6. Comparación inversa exacta: PASS; retirar el único bloque insertado restaura byte por byte el respaldo.
- Verificación estática: 0 IDs duplicados, etiquetas HTML balanceadas, seis imágenes de herramientas preservadas y ninguna ruta nueva a imagen inexistente. Code Review estático favorable: 0 blocking, 0 non-blocking, 0 nitpicks.
- Auditoría, tarea activa y CHANGESLOGS actualizados. No se ejecutó build Pages ni QA de navegador.
- MAN-UX-TOOLS-003B sigue abierta: figura original image13.png, pendiente de confirmar derechos y transferir el recurso binario. Próxima actividad: continuar con el cotejo de las figuras fuente de Parte I y demás módulos, sin detener las tareas no bloqueadas por este recurso.




## Checkpoints trasladados por límite de 30 registros

### MAN-CP-UX-IMG-MATRIX-004 — inicio de matriz visual Parte I
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- Se inicia el cotejo visual individual de las figuras de DOCX Parte I frente a assets y secciones HTML. Se inspeccionaron las referencias de M1, M2, M3 y M5 y el inventario de assets/images.
- M2 utiliza figuras de modelos GPS, conectores, GV58LAU y GV75W; la correspondencia es parcial/aparente y no se asigna cada imagen por nombre. Se detecta ambigüedad en image8/image9 del conector de 16 pines: el HTML solo referencia un asset de conector, pero debe confirmarse si contiene ambas vistas.
- Se detectan dos variantes de logotipo y queda pendiente establecer cuál corresponde a la fuente. Image10 (advertencia) podría estar cubierta por warning_icon.png; se mantiene como equivalencia no confirmada.
- Image13 multímetro no está publicada; la subfase textual 003A está completada y 003B sigue abierta. Image14 probador de línea ya tiene cobertura temática en M5.
- MAN-UX-IMG-MATRIX-004 auditada y registrada como tarea activa. Respaldos de Auditoría, Tareas_activas, checkpoint y CHANGESLOGS guardados antes de actualización.
- No se movieron ni añadieron imágenes. Próximo: completar inspección visual y trazabilidad de M2/M3, resolver correspondencias ambiguas y continuar con las partes restantes sin inventar destinos.




## Checkpoints trasladados por límite de 30 registros

### MAN-CP-UX-IMG-MATRIX-004A — verificación visual M2/Parte I
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- Se inspeccionaron visualmente los recursos fuente image2–image12 y sus equivalentes publicados en assets/images.
- Confirmaciones: image8.png coincide con la composición de ambas vistas del conector publicada en m1_modelos_de_gps_y_sus_funciones_5.png; image9 e image10 son advertencias equivalentes a warning_icon.png; image6 coincide con el asset _6; image4 con _4; image5 con _3; image11 con _8; image12 con _11; image2 con logo_tracklink.png (referenciado en index.html). Image3 se cubre por _1 y _2.
- Pendientes: image7 (vista detallada GV300W, cobertura parcial), image1 (flota), hdphoto1.wdp (formato no inspeccionado), image13 (multímetro) e image14 (fotografía exacta del probador). La tarea MAN-UX-IMG-MATRIX-004 continúa abierta.
- Corrección del registro inicial: image8 es el conector; image9/image10 son advertencias. Auditoría.md rectificada y complementada.
- Respaldos exactos de Auditoría, Tareas_activas, checkpoint y CHANGESLOGS previos a esta actualización en documentos/gestion/respaldo/2026-12-01_MAN-UX-IMG-MATRIX-004A/.
- No se cambió código ni se alteraron recursos binarios; no hay cambios de imagen para revisar. No se ejecutó QA navegador ni Beta.
- Siguiente paso: continuar con la revisión de las imágenes de las siguientes partes DOCX y de los módulos de recepción/preinstalación; resolver en paralelo el formato WDP y la transferencia de assets originales pendientes.




## Checkpoints trasladados por límite de 30 registros

### MAN-CP-UX-CUT-METHODS-005 — inicio de recuperación de métodos de apagado Parte V
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- Se cotejó el DOCX Parte V contra los módulos publicados. La fuente contiene los apartados 6.5.1–6.5.5: señal directa al botón Push Start (única/doble/positiva), corte por bomba de combustible, corte de ignición, bloqueo de arranque y métodos para motocicletas.
- M7 actualmente cubre configuración de relés y parte de identificación de conductores, pero no contiene los apartados detallados 6.5.1–6.5.5. M9 contiene criterios generales de casos especiales, pero no los procedimientos de la fuente.
- Se registró MAN-UX-CUT-METHODS-005 en Auditoría.md y Tareas_activas.md. Respaldos exactos de M7, M9 y documentación en documentos/gestion/respaldo/2026-12-01_MAN-UX-CUT-METHODS-005/.
- Se inspeccionó contacto visual de los 31 medios de Parte V. Incluyen diagramas de relé, fusileras, cableado, motocicletas, QR y advertencias; no se ha realizado aún correspondencia individual con módulos/assets.
- No se modificó código ni se incorporaron imágenes. La integración queda sujeta a revisión de seguridad técnica porque la fuente describe intervenciones en circuitos de encendido, combustible, BCM, CDI y Push Start que no deben generalizarse.
- Próximo: revisar el texto de cada subapartado 6.5.1–6.5.5 con criterio de seguridad, decidir distribución M7/M9 y cotejar las imágenes de Parte V antes de implementación. No ejecutar Beta.




## Checkpoints trasladados por límite de 30 registros

### MAN-CP-UX-PARTV-IMG-006 — inicio de cotejo de imágenes Parte V
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- Se creó e inspeccionó contacto visual de los 31 medios extraídos de Manual Borrador_parte V.docx.
- M7 referencia actualmente siete imágenes: cinco de configuración de relé y dos relacionadas con empalmes/motocicleta. La presencia de 31 medios fuente no implica que deban insertarse todos; hay QR, diagramas, advertencias, fotos de casos y posibles duplicados.
- Se observó que image4, image18 e image23 son diagramas de relay con diferencias de terminales/textos; no se consideran equivalentes sin validación técnica. Las imágenes de fusileras, cableado y motocicletas se dejan pendientes de correspondencia individual. Los QR no se publicarán sin validar destino y permisos.
- MAN-UX-PARTV-IMG-006 quedó registrada en Auditoría.md y Tareas_activas.md. Respaldos exactos de Auditoría, Tareas_activas, checkpoint y CHANGESLOGS previos en documentos/gestion/respaldo/2026-12-01_MAN-UX-PARTV-IMG-006/.
- No se modificaron módulos ni assets. No se ejecutó QA navegador ni Beta.
- Próximo: completar cotejo visual de imágenes por sección fuente 6.5.1–6.5.5, relacionarlas con los assets m2_* existentes y separar los recursos que pertenecen a otras partes del manual.




## Checkpoints trasladados por límite de 30 registros

### MAN-CP-UX-PARTV-IMG-006A — destinos QR extraídos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- Se decodificaron los QR de image10.png, image11.png, image12.png e image29.png del DOCX Parte V. Los cuatro resuelven a enlaces de YouTube; los destinos exactos constan en Auditoría.md.
- No se insertaron en el manual porque falta verificar disponibilidad, contenido real de cada video y autorización de distribución interna.
- Respaldos exactos de Auditoría, Tareas_activas, checkpoint y CHANGESLOGS previos en documentos/gestion/respaldo/2026-12-01_MAN-UX-PARTV-IMG-006A/.
- MAN-UX-PARTV-IMG-006 continúa abierta; no se alteraron assets ni módulos.
- Siguiente: cotejar las imágenes fotográficas y diagramas de Parte V con los assets publicados y validar los cuatro videos antes de decidir si se conservan los QR.




## Checkpoints trasladados por límite de 30 registros

### MAN-CP-UX-TOOLS-DETAIL-007 — uso correcto y precauciones de herramientas M5
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- Tarea MAN-UX-TOOLS-DETAIL-007: se añaden bloques de uso correcto y precauciones para desarmadores, cutter, pelacables y remachadora en M5, basados en DOCX Parte II.
- Commit funcional: d9602de1af204e228323fd00f19d7f8b9ce24728; corrección de pelacables: 47584f0f5c8674529c7a6b0d86ad8586a96a9b9d; blob final M5 b6117bed414812f3879e522b51dc37dec3d2d249.
- Respaldo exacto M5: cdc34271f74f29273bce366b814ca4bfd3cdc565 en documentos/gestion/respaldo/2026-12-01_MAN-UX-TOOLS-DETAIL-007/.
- Comparación inversa: PASS; retirar los cuatro bloques agregados restaura byte por byte el respaldo. Verificación estática: 0 IDs duplicados, etiquetas HTML balanceadas, seis imágenes existentes preservadas. Code Review estático favorable: 0 blocking, 0 non-blocking, 0 nitpicks.
- Auditoría, Tareas_activas y CHANGESLOGS actualizados. No se afirma QA de navegador ni build Pages.
- Próximo: continuar con la revisión editorial de los contenidos de recepción del vehículo en DOCX Parte II frente a M3 y su matriz de imágenes. Mantener QA/Beta para la fase final.




## Checkpoints trasladados por límite de 30 registros

### MAN-CP-UX-RECEPTION-008 — cierre de recepción del vehículo M3
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- Tarea MAN-UX-RECEPTION-008: M3 solicita llaves/control y documentos de identificación del vehículo; incorpora el aseguramiento del área de trabajo; distingue el procedimiento de encendido con llave mecánica y Smart Key según DOCX Parte II.
- Commit funcional: 983a17eeae5af89225a95ffaa54a24f0de42e04b; blob M3 b8fbcc451c257f4f72717790eb32787bea5bc7bd.
- Respaldo exacto M3: effac4bb0a0086f22d79bf775b9fd8a3912ff59b en documentos/gestion/respaldo/2026-12-01_MAN-UX-RECEPTION-008/.
- Comparación inversa PASS; al retirar las tres modificaciones, M3 restaura byte por byte el respaldo. Verificación estática: 0 IDs duplicados, HTML balanceado, figuras de inspección y contenido existente preservados. Code Review estático favorable: 0 blocking, 0 non-blocking, 0 nitpicks.
- Auditoría, tareas y CHANGESLOGS actualizados. No se ejecutó QA de navegador ni Beta.
- Próximo: continuar cotejo editorial de DOCX Parte II e imágenes de recepción frente a M3; mantener pendientes de Parte V y seguridad de métodos de apagado.




## Checkpoints trasladados por límite de 30 registros

### MAN-CP-UX-RECEPTION-IMG-009 — inicio de matriz visual Parte II
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- Se inventariaron 33 medios de Manual Borrador_parte II.docx; 28 se pudieron previsualizar en contacto visual. Cinco archivos WMF/EMF/WDP no se visualizaron en el entorno disponible.
- Se registraron correspondencias probables para herramientas (M5), adhesivo/terminales/materiales y formularios (M3), relé Bosch (M7), testigos del tablero (M3) y mapa del habitáculo (M3).
- Pendientes principales: infografías de recepción e identidad del vehículo sin equivalentes exactos localizados; formularios y collages deben cotejarse por campos y elementos; WMF/EMF/WDP requieren conversión/inspección compatible.
- MAN-UX-RECEPTION-IMG-009 registrada en Auditoría.md y Tareas_activas.md. Respaldos exactos de Auditoría, Tareas_activas, checkpoint y CHANGESLOGS previos en documentos/gestion/respaldo/2026-12-01_MAN-UX-RECEPTION-IMG-009/.
- No se modificaron assets ni imágenes. No se ejecutó QA navegador ni Beta.
- Próximo: completar inspección de los formularios y recursos gráficos de recepción; verificar las figuras fuente frente a M3 y M5 y separar recursos de uso operativo/administrativo.




## Checkpoints trasladados por límite de 30 registros

### MAN-CP-UX-RECEPTION-IMG-009A — confirmación visual de formularios y testigos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- Correspondencias confirmadas: DOCX Parte II image11.jpeg → m1_inspeccion_de_vehiculo_4.png; image12.png/image13.png son duplicados y corresponden a m1_inspeccion_de_vehiculo_5.png; image25.png → _11 (testigos); image26.png → _12 (habitáculo).
- Se identifican como recursos sin equivalencia exacta image14 (infografía recepción), image15 (identidad), image19 (llave/control), image20 (pedal), image22 (selector) e image24 (botón Smart Key). image27–30 tienen cobertura parcial en assets _14/_15.
- image11.jpeg contiene un ejemplo de formulario con datos de muestra aparentemente ficticios; confirmar su naturaleza antes de redistribuir el archivo fuente.
- Respaldos exactos de Auditoría, Tareas_activas, checkpoint y CHANGESLOGS previos en documentos/gestion/respaldo/2026-12-01_MAN-UX-RECEPTION-IMG-009A/.
- No se modificaron assets ni módulos. MAN-UX-RECEPTION-IMG-009 continúa abierta.
- Próximo: revisar los medios restantes y decidir qué figuras faltantes se recuperan, sin inventar assets ni redistribuir datos personales.




## Checkpoints trasladados por límite de 30 registros

### MAN-CP-UX-RECEPTION-IMG-009B — inspección de WMF/EMF/WDP
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- Se convirtieron copias de trabajo para inspeccionar image18.wmf, image21.emf y hdphoto1.wdp–hdphoto3.wdp; los originales se conservaron intactos.
- image18.wmf muestra llave/encendido y tablero; image21.emf muestra selector de cambios; hdphoto1.wdp es una foto de relé distinta del Bosch ya publicado; hdphoto2.wdp coincide con warning_icon.png; hdphoto3.wdp duplica el formulario de recepción ya publicado en m1_inspeccion_de_vehiculo_5.png.
- No se agregaron assets ni se modificaron módulos. Se mantienen pendientes las figuras originales sin equivalente exacto, sujetas a permisos y transferencia binaria.
- Respaldos exactos de documentación previa en documentos/gestion/respaldo/2026-12-01_MAN-UX-RECEPTION-IMG-009B/.
- MAN-UX-RECEPTION-IMG-009 continúa abierta; no se ejecutó QA navegador ni Beta.
- Siguiente: evaluar si las figuras fuente sin equivalente (infografías de recepción/identidad, llave/encendido, pedal, selector y relé) deben integrarse o si el texto/figuras actuales cubren el propósito; confirmar permisos y disponibilidad de carga binaria.




## Checkpoints trasladados por límite de 30 registros

### MAN-CP-UX-RECEPTION-IMG-009C — decisión de integración visual Parte II
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 941b709e8de6dea7c092700cd6a35df546265c2f.
- Se recupera y revisa el artefacto fuentes-extraidas (artifact 15526130421); se inspeccionan las figuras raster de Parte II y se consolidan los resultados WMF/EMF/WDP.
- image14 (flujo de recepción), image15 (identidad del vehículo) e image17 (inspección visual interior) son figuras diferenciadas y pertinentes; image16 tiene cobertura parcial. image19, image20, image22 e image24 son apoyos contextuales opcionales.
- image18.wmf no se integra por redundancia con el diagrama de encendido; image21.emf no aporta suficiente valor frente al texto/mapa existente; hdphoto1.wdp corresponde a relé y debe evaluarse en M7/Parte V; hdphoto2/3 están cubiertos por recursos existentes.
- No se confirma licencia/autoría de las figuras fuente. Aunque el artefacto recupera los bytes, no hay una vía de carga binaria práctica y verificada mediante la escritura GitHub disponible en esta sesión. No se publican imágenes sin resolver permisos y transferencia.
- MAN-UX-RECEPTION-IMG-009 permanece abierta. Se continúa con trabajo editorial independiente.




## Checkpoints trasladados por límite de 30 registros

### MAN-CP-UX-EDT-147-START — inicio de normalización de secciones M3
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 941b709e8de6dea7c092700cd6a35df546265c2f.
- Se audita modulos/modulo3.html (blob b8fbcc451c257f4f72717790eb32787bea5bc7bd); encabezados principales visibles: 1, 2, 3, 4, 6, 7, 8 y 9.
- Hallazgo: falta el ordinal 5 antes de «Procedimiento estándar de Inspección»; los tres encabezados siguientes continúan desplazados.
- Se crea respaldo exacto en documentos/gestion/respaldo/2026-12-01_MAN-UX-EDT-147/modulos__modulo3.html.
- Plan UX042 y tarea MAN-UX-EDT-147 registrados. En este commit no se modifica M3.
- Siguiente: corregir solo cuatro ordinales, comparar contra respaldo y ejecutar revisión estática.




## Checkpoints trasladados por límite de 30 registros

### MAN-CP-UX-EDT-147 — implementación y revisión estática M3
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de implementación: se registra con SHA en el checkpoint documental siguiente.
- Se corrigen los ordinales principales 6→5, 7→6, 8→7 y 9→8 en modulos/modulo3.html; se alinean los cuatro data-toc-label para mantener sincronizada la navegación.
- IDs, estructura, imágenes, CSS, JS y contenido técnico permanecen intactos.
- Comparación inversa contra respaldo exacto: PASS. Secuencia h2 1–8; 15 IDs únicos, 0 duplicados; HTML balanceado; Code Review estático 0/0/0.
- No se ejecutó navegador real ni Beta. QA responsive/teclado se mantiene para la etapa global final.
- MAN-UX-EDT-147 implementada; MAN-UX-RECEPTION-IMG-009 sigue abierta por permisos y transferencia binaria de imágenes.




## Checkpoints trasladados por límite de 30 registros

### MAN-CP-UX-EDT-147-CLOSE — commit funcional registrado
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- Commit funcional MAN-UX-EDT-147: 9d092019a8a1c71effbcd73e6a1bdf51f00b4f12.
- M3 mantiene la secuencia de encabezados h2 1–8; cuatro data-toc-label coinciden con sus encabezados visibles. Comparación inversa, IDs, balance HTML y Code Review estático PASS.
- MAN-UX-EDT-147 completada en código y revisión estática. QA responsive/teclado real permanece en la etapa global final.
- Próxima tarea no bloqueada: continuar la auditoría editorial de M3/M4 y el cotejo de imágenes de Parte II; MAN-UX-RECEPTION-IMG-009 queda abierta hasta autorización de derechos y carga binaria verificable.




## Checkpoints trasladados por límite de 30 registros

### MAN-CP-UX-AUD-037-START — inicio de corrección de ordinal interior M3
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 04c9520d7ba312eb175de540c21ed3f1f065070e.
- Se recupera MAN-UX-AUD-037 ya registrada en Tareas_activas_4.md; no se crea un ID duplicado.
- Fuente PDF p.30 confirma 9.1 Condiciones Generales del Interior y 9.2 Revisión de Herramientas; M3 usa I y III, por lo que el ordinal correcto es II.
- Respaldo exacto de M3 creado en documentos/gestion/respaldo/2026-12-01_MAN-UX-AUD-037/modulos__modulo3.html (blob original 872a952e33f6ddd63cdeb271bdc863b09f134190).
- Plan UX043 y auditoría detallada registrados. No se modifica código en este commit.
- Siguiente: cambiar solo el ordinal III→II, comparar contra respaldo y ejecutar revisión estática.




## Checkpoints trasladados por límite de 30 registros

### MAN-CP-UX-AUD-037 — corrección y revisión estática M3
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit funcional: se registra con SHA en el checkpoint documental siguiente.
- Se corrige «III. Revisión de Herramientas» a «II. Revisión de Herramientas», de acuerdo con PDF p.30 §9.2.
- Comparación inversa PASS; 0 IDs duplicados; HTML balanceado; Code Review estático 0/0/0.
- MAN-UX-AUD-037 implementada y revisada. QA responsive/teclado real pendiente para la etapa global final.
- Siguiente: continuar con MAN-UX-AUD-036 (comunicación de fallas eléctricas) y MAN-UX-AUD-032/033 (inspección interior/exterior), sin duplicar registros existentes.




## Checkpoints trasladados por límite de 30 registros

### MAN-CP-UX-AUD-037-CLOSE — commit funcional registrado
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- Commit funcional MAN-UX-AUD-037: 9b35ddf60b0ed8e7668c35fe9daf96b7cf61d463.
- M3 §7.2 «Revisión de Herramientas» ahora usa el ordinal II, consistente con la fuente PDF p.30 §9.2.
- Comparación inversa PASS; 15 IDs únicos, 0 duplicados; HTML balanceado; Code Review estático 0/0/0.
- MAN-UX-AUD-037 completada en código y revisión estática. QA responsive/teclado real se mantiene para la etapa global.
- Siguiente actividad: MAN-UX-AUD-036, recuperar la instrucción de comunicar al responsable las fallas eléctricas observadas, con base en PDF p.28.


