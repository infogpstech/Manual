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




## Registros trasladados desde checkpoint.md — 2026-12-02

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




## Registro archivado al actualizar checkpoint — 2026-12-02

### MAN-CP-MAN-UX108-DIMENSIONS-FINAL
- Run `47010605291` SUCCESS; 63/63 PASS. M1–M10 productivos 390/1366: imágenes estándar 260px; excepciones auto; warning icons 34×34; lock/unlock M3 20×24.
- Corrección CSS específica `.img-container img.remote-control-icon` confirmada; 0 discrepancias, overflow, imágenes rotas, alt ausentes, JS errors o fallos locales.
- Artefacto `15675376137`; MAN-UX108 y MAN-UX-IMG-HEIGHT-002 cerradas.




## Registros archivados al normalizar checkpoint — 2026-12-03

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


## Registro archivado al actualizar checkpoint — 2026-12-03

### MAN-CP-MAN-UX113-IMPLEMENTATION
- Fecha: 2026-12-03. HEAD previo: `f28321855c9fa5a4ba40ffeaa66764b206977e92`.
- Respaldos: navigation.js `f640dcc5d44ecdd8afb43e557f358ddec1c87acd`; CSS `2ae8d12962b20dfe66cb7e50fab742498eddba49`; QA `feb98bb0a972278659bde7c4f08a9b6bd8a0323b`.
- MAN-UX113 implementada en `navigation.js`: barra dentro de `main`, labels «Anterior», «Volver al inicio», «Siguiente»; M1/M10 ocultan dirección no aplicable. Se eliminan bloques antiguos duplicados.
- QA valida 10 módulos y navegación M5→M6→M5. Resultado de workflow pendiente.


## Registro archivado al actualizar checkpoint — 2026-12-03

### MAN-CP-MAN-UX110-111-QA-TRIAGE
- Run 47021246910: 63 ejecuciones, 3 fallos M3 (EPC contado como estándar; max-width móvil distinto para procedimiento/formulario).
- Capturas M3 móvil y escritorio inspeccionadas: las imágenes están asociadas a sus pasos; EPC está visualmente reducido; sin overflow observado.
- Ajustes: EPC añadido a excepciones de tamaño estándar; reglas compartidas de procedimiento/formulario aplican límites idénticos en móvil y escritorio.
- Repetir suite completa antes de cerrar.


## Registro archivado al actualizar checkpoint — 2026-12-03

### MAN-CP-MAN-UX112-113-COMPLETE
- Fecha: 2026-12-03. HEAD validado: `3ca871c1249e4598f36933057c67a7ce13ccb30c`.
- Run 47021804830 SUCCESS: responsive 63/63 PASS; navegación/teclado 105/105 PASS; axe-core 22 escaneos, 0 violaciones confirmadas; Pages build/deploy SUCCESS.
- MAN-UX112 cerrada: iconos Lock/Unlock transparentes sin fondo/padding/radio CSS.
- MAN-UX113 cerrada: anterior/siguiente/volver al inicio en diez módulos; M5→M6→M5 probado; M1/M10 sin enlaces de extremo inválidos.
- Capturas M3 390px y 1366px inspeccionadas. MAN-UX110/111 continúan en curso para revisión de otras imágenes/procedimientos.
- MAN-UX114/117 inician segunda ronda de tipografía/títulos; QA pendiente.


## Registro archivado al actualizar checkpoint — 2026-12-03

### MAN-CP-MAN-UX114-117-SECOND-PASS
- Fecha: 2026-12-03. HEAD previo al registro: `23d1ce44c1f85d150c787a923952b2a81f7bc419`.
- MAN-UX112 y MAN-UX113 cerradas según run 47021804830: 63/63 visual, 105/105 navegación, axe 22 escaneos/0 violaciones, Pages SUCCESS.
- MAN-UX114/117 avanzan: títulos M4/M7/M8/M9 simplificados; tarjetas de pasos M3/M8/M9 alineadas a izquierda; párrafos mantienen justificación y guionado.
- Commit de producto `23d1ce44c1f85d150c787a923952b2a81f7bc419`; QA completo pendiente.


## Registro archivado al actualizar checkpoint — 2026-12-03

### MAN-CP-MAN-UX114-117-115-PROGRESS
- Fecha: 2026-12-03. HEAD previo: `eafc0b15972564444b689fe613438a12fa9528f4`.
- MAN-UX114/117: commit 23d1ce4; run 47023437636 PASS (63 responsive, 105 navegación, axe 22/0); Pages SUCCESS en 47023560829. Capturas M3/M9 móviles inspeccionadas.
- MAN-UX115: comparador Word→HTML añadido. SHA de los siete DOCX fuente coinciden con commit c3307d8 del artefacto extracción #29. Run inicial 47023860214 se bloqueó en integrador de infografía M3 por CSS no relacionado; extracción había terminado 549 filas/0 errores.
- Workflow ajustado con modo [parity-only] para saltar integradores y generar el reporte; run 47024196537 pendiente.


## Registro archivado al actualizar checkpoint — 2026-12-03

### MAN-CP-MAN-UX115-PARITY-OPT
- Fecha: 2026-12-03. HEAD previo: `4953cfed99f4da69a53262a28d1b0be31dab1b4c`.
- La primera ejecución del comparador quedó más tiempo del previsto en el cálculo difuso. Se optimiza el algoritmo: normalización y tokens precalculados por bloque HTML; cobertura de términos en lugar de SequenceMatcher repetido.
- El reporte mantiene estados candidatos y requiere revisión humana; no cambia los umbrales ni importa contenido automáticamente.
- Run parity-only anterior 47024196537 sigue ejecutándose sobre su SHA inmutable; esta optimización se probará en la nueva ejecución.


## Registro archivado al actualizar checkpoint — 2026-12-03

### MAN-CP-MAN-UX115-PARITY-OPT-2
- Fecha: 2026-12-03. HEAD previo: `9df547040a117fa51a0058eac5f1127065a8c1fa`.
- Se optimizó el comparador para precalcular tokens y medir cobertura de términos, eliminando SequenceMatcher repetido sobre cientos de miles de pares.
- Se amplía la condición parity-only para reconocer el término «paridad» en el mensaje del commit, evitando que se ejecuten integradores de imágenes ajenos a la auditoría documental.
- Próxima ejecución con commit [parity-only] pendiente.


## Registro archivado al actualizar checkpoint — 2026-12-03

### MAN-CP-MAN-UX115-PARITY-FIX
- Fecha: 2026-12-03. HEAD previo: `0a6afef4f4f8047e4f7f590280ca01ac35584276`.
- Run 47024825809 llegó a la nueva auditoría, pero falló con NameError: tokens no definido debido a una sustitución incompleta del optimizador. Se corrigen las referencias a words() y se reemplaza el cálculo difuso por cobertura de términos precalculados.
- Run parity-only nuevo con commit [parity-only] pendiente. El comparador sigue siendo candidato y exige revisión humana.


## Registro archivado al actualizar checkpoint — 2026-12-03

### MAN-CP-MAN-UX115-PARITY-RUN
- Fecha: 2026-12-03. HEAD de código: 3ce7e93bac558840aefcbb772798ea41c2aaf256.
- Se corrigió el TypeError del resumen del comparador Word→HTML convirtiendo el índice de bloque a cadena.
- El run 47030790947 confirmó extracción correcta (549 filas, 0 errores), pero ejecutó integrador M3 y falló antes del comparador.
- Se incorporó marcador [parity-only] reconocido por el workflow para omitir integradores; run 47031072302 pendiente.
- No cerrar MAN-UX115 hasta obtener TSV/Markdown y revisar manualmente candidatos.
- Próximo: completar auditoría de paridad, después continuar la revisión contextual y dimensional de imágenes M1–M10.


## Registro archivado al actualizar checkpoint — 2026-12-03

### MAN-CP-MAN-UX115-PARITY-COMPLETE
- Fecha: 2026-12-03. HEAD de código y docs previo: 39942bea1b399a783938e559a32e8c61aee15b09.
- Run 47031072302 SUCCESS; 1,649 bloques Word→HTML comparados; artefacto 15683977547 con TSV/Markdown.
- Totales heurísticos: 79 exactos, 327 probables, 464 revisar paráfrasis y 779 posibles omisiones. La clasificación no equivale a omisión real; se detectaron índices, dedicatorias, direcciones y encabezados como falsos positivos.
- MAN-UX115: auditoría automática completada; revisión humana pendiente. No se importó texto automáticamente.
- Próximo: revisar contenido técnico operativo vigente en Partes III/VI/VII; verificar contexto de imágenes, seguridad, vigencia y fuentes antes de integrar.


## Registro archivado al actualizar checkpoint — 2026-12-03

### MAN-CP-MAN-UX115-HUMAN-REVIEW-START
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`. HEAD de inicio: `ab3060440209e3b320ce9d172728fbef0d5bf27e`; tree: `58698845d8ed6c0f599122596c19f3b698deeae3`.
- Estado Git verificado: la rama está 1,695 commits ahead y 4 behind `main`, con historial divergente; merge-base `da34f3ba9d74379eb037f2c60972ab6edcc26551`. No modificar, mergear ni rebasar `main`.
- Se descargó el artifact `15683977547` del run `47031072302`; el informe compara 1,649 bloques. Totales corregidos: 79 exactos, 327 probables, 464 paráfrasis, 779 posibles omisiones heurísticas.
- Revisión contextual inicial: Parte III (153 bloques), VI (121) y VII (816) cotejadas con M2/M3/M4/M7/M10. Se identifican correcciones técnicas candidatas en M3, restricción de procedimientos de bloqueo sin evidencia OEM y bloqueo editorial de instrucciones de ocultamiento/secreto de micrófono.
- Candidatos pendientes de clasificación exhaustiva: 97 Parte III, 106 Parte VI, 665 Parte VII. No se modificó código productivo.
- Documentos de esta fase: `Auditoria_MAN-UX115_Revision_Humana_2026-12-02.md`, `Plan_revision_MAN-UX115.md`, actualización de `Tareas_activas_12.md`.
- Próximo: completar Parte III, validar fuentes técnicas/privacidad y definir correcciones acotadas con blob SHA de respaldo.


## Registro archivado al actualizar checkpoint — 2026-12-03

### MAN-CP-MAN-UX115-PART-III-VOLTAGE-FIX
- Fecha: 2026-12-02. HEAD de inicio: `90274fda1d2fbc2df1a7e6814274853e836ea97d`; tree: `aba7fff6a668cace3396b2d98166be21bffa9e6a`.
- Respaldo exacto de `modulos/modulo3.html`: blob SHA `19502593825e9f8c19fb80f87420b222a3d66760`.
- Se corrigen tres bloques de texto: tensión/capacidad de baterías en serie/paralelo; indicador de voltaje del tablero y toma de encendedor; prohibición de inferir tensión por brillo del probador y medición con multímetro.
- No se modifica la recomendación general sobre desconexión de batería porque requiere criterio OEM; tampoco pinouts, relés, cableado ni métodos de bloqueo.
- Diff y Code Review estáticos pendientes de verificación final; el workflow `qa-visual-manual.yml` debe ejecutarse por cambio en `modulos/**`.


## Registro archivado al actualizar checkpoint — 2026-12-03

### MAN-CP-MAN-UX115-PART-III-TRIAGE-QA
- Fecha: 2026-12-02. HEAD probado: `aaa5f078d0dc5bb88ee4a1b0e7db5ed34cd93887`.
- Parte III: 97 candidatos mapeados por rangos. Inspección M3, higiene/desmontaje M6, cableado M4 y señales/relés M7 ya cubren los principales temas. No importar contenido duplicado ni indicaciones de lubricantes, herramientas metálicas, calibres, cortes o esquemas específicos no validados.
- QA run `47033029606`: SUCCESS. Navegación 105/105; responsive 63 ejecuciones y 0 incidencias; axe 0 violaciones y 0 críticas, pero estado REVIEW por 4 iframes de vídeo M7 (incomplete en 390/1366) y contraste incompleto M10 a 390 px.
- No se localizó lista Beta independiente en 472 rutas del árbol; pendiente documental.
- Próxima etapa: añadir a M7 el criterio seguro que separa aptitud de ubicación GPS y bloqueo remoto. Mantener `main` intacta.


## Registro archivado al actualizar checkpoint — 2026-12-03

### MAN-CP-MAN-UX115-PART-VI-SAFE-IMMOBILIZATION
- Fecha: 2026-12-02. HEAD de inicio: `143afd46024b74e97594fe82fa07cb0c45b4a60f`; tree: `de7154cf4d9b4162f8322a7e1a1a2e64bdf577cc`.
- Respaldo exacto M7: blob SHA `869f4245a8d39b591108abcb9d1eeb5286cc3142`.
- Se añade al bloque de advertencia de M7: ubicación GPS y bloqueo remoto son evaluaciones independientes; no improvisar cortes sin método documentado/validado para la variante exacta; no activar comandos que interrumpan el motor con el vehículo en movimiento y limitar inmovilización a condiciones seguras validadas con el vehículo detenido.
- No se incorporan listas de modelos ni métodos de corte de CDI/bobina de alta.
- Code Review y workflow Chromium pendientes; continuar con Parte VI y VII.


## Registro archivado al actualizar checkpoint — 2026-12-03

### MAN-CP-MAN-UX115-SLEEPMODE-SAFETY
- Fecha: 2026-12-02. HEAD de inicio: `cabbf6d23abd62c7413fd2eefbf05f02fb1e7ce7`; tree: `17fec651862212422645e1323be88a9b5766af39`.
- Respaldo exacto M7: `9e6491d303dc98e2e80ad0079f0327fe2fd66a90`.
- Se eliminan instrucciones genéricas para retirar/desconectar sensores o forzar pestillos con destornillador; si una puerta debe permanecer abierta, usar solo procedimiento OEM. Cierre remoto condicionado a procedimiento OEM, vehículo sin personas dentro y salida segura del técnico. Tiempo de reposo según fabricante, sin intervalo universal 3–5 minutos.
- Se corrige también la inferencia de que solo quedan activas líneas permanentes.
- QA y Code Review pendientes.


## Registro archivado al actualizar checkpoint — 2026-12-03

### MAN-CP-MAN-UX115-MICROPHONE-PRIVACY
- Fecha: 2026-12-02. HEAD de inicio: `68508256d9d6259484508036b78c97f6922f3bb6`; tree: `0078fb414e9514e4d4345d715d820839ee9ac510`.
- Respaldo exacto M2: blob SHA `e7a45ecd639fc13c6a1eb9ee2d6b1ded6a0f95aa`.
- Se añade requisito de autorización y cumplimiento de información/consentimiento o base legal aplicable a las personas captadas; la solicitud del cliente no sustituye esos requisitos. Se prohíbe la captación encubierta y se limita el acceso al audio a usuarios autorizados.
- No se incorporan instrucciones de ocultamiento ni pinouts nuevos.
- Code Review y QA pendientes.


## Registro archivado al actualizar checkpoint — 2026-12-03

### MAN-CP-MAN-UX115-SPEAKER-AND-REGISTER-CONSOLIDATION
- Fecha: 2026-12-02. HEAD previo: `f9132aafccbac3065ccc52805cd16cf18c60fd22`; tree previo: `17bf0ce03adf21bde507da4f3f7c217d8e240f3a`.
- Se incorpora 2.3.4 Servicio de parlante en M2 sin pinouts ni colores no validados; respaldo exacto: `14cfb9d59ec27d2fe8bbc65faa2a7b275f9ce3a9`.
- QA del HEAD previo `f9132aaf`: run 47034009615 SUCCESS; navegación 105/105, responsive 63/63 sin incidencias, axe 0 violaciones (REVIEW por incomplete M7/M10), Pages SUCCESS.
- Se traslada el histórico excedente de checkpoint.md a checkpoint_historico.md para conservar solo 30 registros recientes; se crea Tareas_activas_13.md por superar Tareas_activas_12.md los 10,000 caracteres y se establece Plan_implementacion_UX115.md como plan de fase.
- Continuidad: MAN-UX115 sigue abierta; terminar QA de M2, continuar revisión de Partes VI/VII y después I/II/IV/V. MAN-UX110/111 y MAN-UX114/117 siguen abiertas para revisión global.


## Registro archivado al actualizar checkpoint — 2026-12-03

### MAN-CP-MAN-UX115-PARTS-I-II-IV-V-TRIAGE-QA
- Fecha: 2026-12-02. HEAD revisado: `551c8ba92ead77d288aeb2eb44d595c6c4945b34`.
- Partes I/II/IV/V: triage inicial de 375 candidatos; clasificación exhaustiva pendiente. Parte VII: M4/M6/M8/M10 cubren verificación, desinstalación/reactivación, diagnóstico y glosario; no incorporar mediciones parasitarias sin fuente.
- MAN-UX-SAFETY-011 sigue bloqueado P0; no editar la prueba de corte de cable/arranque sin diagrama OEM y autorización.
- QA run `47034575309`: SUCCESS; responsive 63/63, navegación 105/105, axe 0 violaciones/0 críticas con incomplete M7/M10; Pages run `47034572851`: SUCCESS.
- M2/M7 productivos revisados a 390/1366 px, sin overflow observado; conteos HTML equilibrados y sin IDs duplicados.
- GitHub API reporta `main.protected=false`; se mantiene intacta por instrucción del usuario. No se encontró lista Beta independiente.
- Próximo: clasificación detallada de Partes I/II/IV/V y validación OEM; luego revisión global MAN-UX110/111 y MAN-UX114/117.


## Registro archivado al actualizar checkpoint — 2026-12-03

### MAN-CP-MAN-UX-MIC-001 — corrección de autorización del micrófono
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- Respaldo exacto del módulo 2 creado antes de editar: commit `c179341d99bc5db3a106a44145732dcd125d8601`.
- M2, apartado 2.3.3: la autorización y coordinación del servicio quedan a cargo del titular del contrato o su representante formal; el técnico no solicita autorizaciones individuales a conductores/usuarios y verifica que el micrófono figure en la orden de trabajo.
- Implementación: `828ed9c6fcd1fd294a8cd21331ba07e6717d5b18`.
- Se mantiene la restricción editorial de no añadir instrucciones de captación encubierta o secreto del micrófono.
- Pendiente: verificar el diff y el workflow de publicación/QA sobre el HEAD resultante.


## Registro archivado al actualizar checkpoint — 2026-12-03

### MAN-CP-MAN-EDITORIAL-NOLEGAL-001 — norma editorial registrada
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- Se incorpora en `documentos/gestion/Normas_repositorio.md` una norma permanente: no introducir términos, obligaciones ni interpretaciones legales ausentes del manual o no solicitadas por el responsable.
- Se distingue expresamente la ampliación técnica permitida: aclarar conceptos y procedimientos sin alterar los términos, alcance ni sentido original.
- Criterio de micrófono: el técnico trata el servicio solo con el titular del vehículo/contrato o contratante indicado y no lo menciona a personas ajenas al contrato.
- Aplicación: todas las futuras tareas de edición, revisión y ampliación de contenido.


## Registro archivado al actualizar checkpoint — 2026-12-03

### MAN-CP-MAN-PROCESS-FIDELITY-001 — norma de prevalencia de procesos
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- HEAD anterior a este registro: `aa131c93589edc8732c5ef51d1fd4a4702ed5f33`.
- Se establece que las explicaciones técnicas pueden aclarar conceptos, pero nunca contradecir, sustituir ni alterar los procesos, pasos o restricciones del manual. Ante discrepancias, prevalece el proceso escrito y se consulta antes de proponer cambios.
- Batería: se debe respetar la recomendación de no desconectarla. En determinados modelos, desconectar/reconectar puede encender testigos; en algunos Honda, estos solo se apagan al conducir, y el técnico no tiene permitido conducir el vehículo. No recomendar desconectar la batería ni conducir para apagar testigos; no generalizar el ejemplo a todos los modelos.
- Solo se actualizan normas y registros de gestión; no se modifica ningún procedimiento del manual ni se toca `main`.
- Próxima continuidad: aplicar este criterio al revisar los procesos de las Partes I/II/IV/V y continuar MAN-UX115; mantener las tareas abiertas hasta su verificación.


## Registros archivados al actualizar checkpoint — 2026-12-03

### MAN-CP-MAN-UX115-M2-QA-AND-PART-VI-VII-CONTINUATION
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- HEAD de inicio: `26e470ccdbac79bca51d468be221b8adfe69a5cc`.
- QA M2 probado en commit `828ed9c6fcd1fd294a8cd21331ba07e6717d5b18`; workflow `47036520778` SUCCESS. Jobs axe-core, navegación/teclado y responsive SUCCESS.
- M2 axe 390/1366: HTTP 200, 0 violaciones, 0 incomplete. Reporte global REVIEW por iframes externos M7 y un incomplete M10; no afecta el resultado aislado M2.
- Captura M2/390 inspeccionada; sin overflow horizontal observado. No se ha probado el servicio de audio en un vehículo ni se certifica compatibilidad de hardware.
- Se mantiene MAN-UX115 abierta. Próxima actividad: clasificación contextual de 106 candidatos de Parte VI y 665 de Parte VII, con contraste de la fuente y los módulos actuales.
- Restricciones: MAN-UX-SAFETY-011 sigue bloqueada P0; no importar listas de vehículos, pinouts, cableado o métodos de corte sin evidencia OEM verificable. Aplicar MAN-EDITORIAL-NOLEGAL-001 y MAN-PROCESS-FIDELITY-001. No modificar `main`.

### MAN-CP-MAN-UX115-PART-VI-VII-CONTEXT-TRIAGE-02
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- Artefacto fuente: `15683977547` (comparador Word→HTML). Filtro exacto por nombre de documento: Parte VI 121 bloques/106 candidatos; Parte VII 816 bloques/665 candidatos.
- Parte VI: bloques 1–16 sobre corte CDI/bobina y listas de vehículos no aptos quedan BLOQUEADOS sin fuente OEM/variante exacta. Bloques 18–20 y 42–44 ya están cubiertos en M7 mediante separación ubicación GPS/bloqueo. No duplicar.
- Parte VII: bloques 2, 6, 8, 10–15 sobre ubicación/ocultamiento del micrófono no se importan; se aplica la norma de comunicación exclusiva con titular/contratante indicada. Bloque 18 no autoriza afirmar bidireccionalidad del parlante sin verificación funcional por modelo.
- Contradicción crítica: bloque 828 recomienda mantener la batería desconectada 24–48 h para repetir una medición. Se bloquea por contradecir el proceso del manual de no desconectar la batería. Aplicar norma de prevalencia de procesos; no recomendar conducir el vehículo para apagar testigos Honda.
- No se modifica HTML productivo. Próximo: continuar clasificación por rangos de Parte VI/VII y contrastar M2/M4/M6/M7/M8/M10.

### MAN-CP-MAN-UX115-PART-VII-BATTERY-PROCESS-AUDIT
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- Candidatos revisados: Parte VII bloques 662–829 (diagnóstico de descarga), 830–855 (consumo parasitario) y 894 (criterio de aislamiento/comparación).
- Bloque 828, batería desconectada 24–48 h: BLOQUEADO por contradicción con el proceso del manual.
- Bloques 830–855: BLOQUEADOS para importación hasta disponer de procedimiento OEM/experto; no universalizar valores mA ni métodos de conexión de multímetro.
- Bloques 747–789 y 894: comparación de GPS conectado/desconectado no equivale a desconectar batería; requeriría procedimiento autorizado por vehículo/equipo, por lo que no se importa automáticamente.
- Contraste actual: M4 línea 256 recomienda método de conexión que no requiera desconectar terminal de batería/chasis; M8 prohíbe pruebas genéricas de desconexión de batería y mediciones no autorizadas. No se detectó contradicción en esos pasajes.
- No se modificó contenido productivo. Próximo: continuar la clasificación restante de Parte VI/VII y mantener MAN-UX115 abierta.


## Registro archivado al actualizar checkpoint — 2026-12-03

### MAN-CP-MAN-UX115-CONTEXTUAL-REVIEW-2
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- HEAD previo verificado: `3346983a6d0433f1c05d8eb3bbc7dcee03034521`.
- Se amplió la revisión contextual de Parte VI (bloques 21–134) y Parte VII (21–660) con contraste de M4/M5/M6/M7/M8.
- Parte VI: cortes, señales de apertura, manipulación de sensores y afirmaciones de compatibilidad por modelo quedan bloqueados sin evidencia OEM; empalmes/alimentación presentan solapamiento con M4.
- Parte VII: pinouts de periféricos bloqueados sin fichas exactas; requisitos generales 57–366 presentan solapamiento con módulos actuales; desinstalación/reactivación 368–486 requiere cotejo granular con M6; diagnóstico 487–660 con M5/M7/M8.
- No se modificó HTML productivo. MAN-UX115 permanece EN CURSO. MAN-UX-SAFETY-011 sigue bloqueado. La rama main no se modificó.
- Próximo: cotejo bloque a bloque de Parte VII 368–660, después 57–366 y candidatos restantes de VI/VII; continuar sin cerrar la tarea antes de completar clasificación y pruebas.


## Registro archivado al actualizar checkpoint — 2026-12-03

### MAN-CP-MAN-UX115-PART-VII-DIAGNOSTIC-REVIEW
- Fecha: 2026-12-03. HEAD previo: `04a7931954dba649089c6ca5d3e8dadb18d5bbb1`.
- Cotejados bloques 368–660 de Parte VII con M6/M7/M8. Desinstalación/reactivación y diagnóstico presentan cobertura temática; la matriz de subpasos sigue pendiente.
- Bloques 524–576: no importar inversión genérica de conexiones del relé (bloque 570); requiere diagrama OEM/configuración exacta. Fusibles deben conservar tipo y amperaje especificados.
- Bloques 593–634: desconectar GPS no equivale a desconectar batería. La restauración del arnés no habilita improvisar conexiones.
- Bloques 635–660: no importar colores/pines de ignición o botón de pánico sin evidencia.
- Sin cambios en HTML productivo. Próximo: cotejo granular M6/M8 y revisión de candidatos restantes. MAN-UX115 continúa abierta.


## Registro archivado al actualizar checkpoint — 2026-12-03

### MAN-CP-MAN-UX115-M6-IMPLEMENTATION-START
- Fecha: 2026-12-03. Rama `redesign/manual-ux-2026-11-30`.
- Inicio de implementación atómica `MAN-UX115-M6-POSTCHECK-01`.
- Archivo `modulos/modulo6.html`; respaldo previo blob SHA `2e0fcb424be91cb8ed4b38c5224a1ad2a3bb02b3`.
- Objetivo: concretar la verificación posterior a desinstalación basada en funciones realmente intervenidas (fuente Parte VII, bloques 421–430).
- Restricciones de usuario: no desconectar batería, no conducir el vehículo para apagar testigos, no alterar procesos ni introducir instrucciones no verificadas.


## Registro archivado al actualizar checkpoint — 2026-12-03

### MAN-CP-MAN-UX115-M6-POSTCHECK-IMPLEMENTED
- Fecha: 2026-12-03. Rama `redesign/manual-ux-2026-11-30`.
- Commit de implementación: `0879c8a3c19cb8ac373193345faf5a4a3e422479`.
- Cambio: M6 sección 6.6, verificación condicional de las funciones realmente intervenidas; sin pruebas de corte, desconexión de batería ni conducción.
- Diff GitHub: una modificación productiva (+1 línea) en `modulos/modulo6.html`; archivos restantes de gestión documental.
- Code Review manual sin blocking; HTML estructural balanceado.
- QA run `47093600136` pendiente al momento del checkpoint.
- Próximo: completar QA; corregir si falla. Continuar implementación de otras omisiones validadas y no cerrar MAN-UX115.


## Registro archivado al actualizar checkpoint — 2026-12-03

### MAN-CP-MAN-UX115-M6-QA-PASS-PART-VII-135-366
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- QA run `47093600136`, commit probado `0879c8a3c19cb8ac373193345faf5a4a3e422479`: SUCCESS. Responsive Chromium, navegación/teclado y axe-core WCAG completados.
- Parte VII bloques 135–366 revisados: cobertura M4/M5/M6 para tendido y protección del arnés, conectores sin tensión, reinstalación de paneles, limpieza y checklist. No duplicar.
- No importar pruebas incandescentes, asignaciones de colores/pines ni comandos de bloqueo/apagado remoto sin documentación OEM exacta y procedimiento autorizado.
- M6 6.6 queda verificado. MAN-UX115 continúa abierta; pendientes bloques de documentación/monitoreo 203–227, rangos restantes de VI/VII y las demás partes.
- Rama de trabajo HEAD documental verificado después de registrar los resultados; `main` no se modificó.


## Registro archivado al actualizar checkpoint — 2026-12-03

### MAN-CP-MAN-UX115-M4-MONITORING-START
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- HEAD verificado al inicio: `ad152f5668f1a3a9fd065d48b3d72336ad4c8f0e`.
- Se continúa MAN-UX115 sin reiniciar fases previas. La implementación M6 6.6 y su QA (run 47093600136) permanecen aprobados.
- Tarea atómica: MAN-UX115-M4-MONITORING-01, revisión de Parte VII bloques 203–227.
- Auditoría: M3 ya registra datos de instalación y evidencia; M4 ya contiene pruebas manuales y evidencia fotográfica. Falta el flujo formal de remisión, recepción y confirmación con monitoreo.
- Respaldo exacto de M4: `ff493182d81487365f6f6826bff366ae4ea37e48`.
- Plan: añadir 4.4.6 con canal autorizado, datos mínimos, confirmación de recepción, coordinación de pruebas y registro de resultados/incidencias; sin duplicar pruebas manuales ni introducir métodos no aprobados.
- Próximo: implementar, revisar diff y ejecutar Chromium/axe. No modificar `main`; lista Beta independiente no localizada.


## Archivo de registros antiguos de checkpoint — 2026-12-03

Se trasladan íntegramente los primeros 64 registros de `checkpoint.md` al aplicar el límite de 30 registros recientes definido en `Normas_repositorio.md`. Los registros se conservan sin reescritura:

### MAN-CP-MAN-UX115-M4-MONITORING-IMPLEMENTED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit documental de inicio: a355a27f578022912ce0de1b8a43124be8b35c3a.
- Se implementa MAN-UX115-M4-MONITORING-01 en modulos/modulo4.html, sección 4.4.6.
- Se documentan remisión de Orden de Trabajo/evidencias por canal autorizado, confirmación de recepción, coordinación con monitoreo, pruebas de funciones instaladas y registro de incidencias.
- Respaldo exacto M4: ff493182d81487365f6f6826bff366ae4ea37e48.
- Comparación contra respaldo y revisión estática preliminar: PASS; el conteo relativo de etiquetas no cambia y los IDs siguen siendo únicos. El archivo base ya tenía una diferencia preexistente en etiquetas p.
- QA Chromium responsive, navegación/teclado, axe-core e inspección de artefactos: PENDIENTE.
- Próximo: revisar workflow disparado por este commit, corregir hallazgos y continuar clasificación de Parte VII/VI.

### MAN-CP-MAN-UX115-M4-MONITORING-QA-COMPLETE
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit de implementación: ab23ecb963c200378f8d7c63675ff18cd43097ed.
- MAN-UX115-M4-MONITORING-01 completada en M4 4.4.6.
- Workflow 47096601308 SUCCESS: responsive 63/63, navegación/teclado 105/105, axe 22 escaneos/0 violaciones; M4 sin incomplete en 390/1366. Pages run 47096599254 SUCCESS.
- Capturas M4 móvil/escritorio inspeccionadas sin overflow.
- Reporte axe global REVIEW por iframe cross-origin M7 y un incomplete M10 móvil; lector de pantalla y Beta no ejecutados.
- MAN-UX115 global sigue EN CURSO. Siguiente: cotejar Parte VII 57–134, luego candidatos restantes VI/VII y otras partes.

### MAN-CP-MAN-UX115-POWER-PERIPH-START
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD de inicio: f4f9349924c43782aeaabce01394ef94d48b0bfb.
- MAN-UX115-M4-MONITORING-01 está completada y probada (QA run 47096601308).
- Nueva tarea: MAN-UX115-POWER-PERIPH-01, revisión Parte VII 1–134.
- Hallazgos: falta descripción general de buzzer/sensores de temperatura y combustible en M2; M4 no explicita selección de fuente sin sensores/circuitos críticos ni capacidad suficiente del circuito.
- Respaldos M2/M4: d1c61890d32d340c7894edc1d0590d63b52617bb / 05f9b280b73493a714e48b52605eabcffcd28623.
- Implementar solo contenido general y verificable. Pinouts, colores, compatibilidad/modelos y configuraciones concretas permanecen bloqueados sin documentación OEM exacta. No importar reglas de micrófono 6–16 ni cambiar proceso de batería.
- Próximo: editar M2 2.3.5–2.3.6 y M4 4.1; ejecutar Code Review y QA.

### MAN-CP-MAN-UX115-POWER-PERIPH-IMPLEMENTED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit de inicio: 4620a2ddceeab060d6dbb3825a89b668f64d544a.
- Se implementa MAN-UX115-POWER-PERIPH-01 en M2 2.3.5–2.3.6 y M4 4.1.
- M2: explicación general de buzzer y sensores de temperatura/nivel de combustible; sin pinouts, colores, compatibilidad por modelo ni calibraciones universales.
- M4: criterio para no usar líneas de sensores/circuitos críticos como fuente y comprobar capacidad de circuito según documentación técnica.
- Respaldos M2/M4: d1c61890d32d340c7894edc1d0590d63b52617bb / 05f9b280b73493a714e48b52605eabcffcd28623.
- Code Review estático preliminar PASS. QA Chromium responsive, navegación/teclado, axe-core y Pages pendientes.
- Próximo: validar diff, etiquetas/IDs y ejecutar workflow QA; revisar artefactos antes de cerrar.

### MAN-CP-MAN-UX115-M6-RESTORE-FINISH-START
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit previo verificado: 3e17ddf9b3a6d87f6b2cb7020f5852314325eb40.
- MAN-UX115-POWER-PERIPH-01 completada: QA 47097659924 SUCCESS (responsive 63/63, navegación 105/105, axe 22 escaneos/0 violaciones); Pages 47097657166 SUCCESS.
- Nueva tarea: MAN-UX115-M6-RESTORE-FINISH-01, Parte VII bloques 368–486.
- Brechas validadas: retirar fijaciones exclusivas del GPS sin afectar aislamiento/protección original; asegurar conductores y evitar cables expuestos/sueltos/innecesarios; confirmar con monitoreo el retiro del servicio cuando el proceso lo requiera.
- Respaldo exacto M6: 124812e0d48df4da139b7601f4c1dd6f2dc6b7a1.
- Próximo: implementar en M6 6.6, revisar diff/Code Review y ejecutar QA.
- Restricciones: no añadir pasos genéricos de relé/corte, no desconectar batería, no conducir para pruebas, no importar método de localización por botón de pánico ni reglas REC/tiempo no validadas.

### MAN-CP-MAN-UX115-M6-RESTORE-FINISH-IMPLEMENTED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit de auditoría/inicio: 9d1079242f3635eebe9e949de801b972a9ad6ec2.
- Se implementa MAN-UX115-M6-RESTORE-FINISH-01 en M6 6.6.
- Se limita el retiro a fijaciones exclusivas del GPS que no formen parte del aislamiento/protección original; se asegura el cableado original y se comprueba ausencia de cables sueltos, expuestos o innecesarios.
- Se añade confirmación con monitoreo cuando el proceso vigente lo requiera.
- Respaldo M6: 124812e0d48df4da139b7601f4c1dd6f2dc6b7a1.
- Code Review estático preliminar PASS: cambio acotado, IDs únicos y sin cambios relativos de etiquetas.
- QA Chromium responsive, navegación/teclado, axe-core y Pages pendiente.
- Próximo: ejecutar workflow y revisar artefactos antes de cerrar.

### MAN-CP-MAN-UX115-M8-POWER-START
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit previo verificado: 4e7400fbfc4a29002284a75be04ca069a193605b.
- MAN-UX115-M6-RESTORE-FINISH-01 completada. QA 47098438059 SUCCESS (responsive 63/63, navegación 105/105, axe 22 escaneos/0 violaciones); Pages 47098435074 SUCCESS.
- Nueva tarea: MAN-UX115-M8-POWER-01, revisión Parte VII 487–660.
- Hallazgo: M8 8.2.1 no contempla interrupción de alimentación como posible causa de ausencia de ubicación.
- Decisión: añadir causa general y derivar la comprobación eléctrica a personal autorizado/procedimiento aprobado, sin reconectar ni manipular conductores durante triage.
- Mantener bloqueados métodos de fusibles/relés, pines, cortes, REC/modelos no validados y reubicación oculta. MAN-UX-SAFETY-011 P0 sigue bloqueada.
- Próximo: respaldar e implementar en M8 8.2.1, Code Review y QA.

### MAN-CP-MAN-UX115-M8-POWER-IMPLEMENTED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit de inicio: 24e75edb90c8cf4140668b86787f26672cd8a85b.
- Se implementa MAN-UX115-M8-POWER-01 en M8 8.2.1.
- Se añade interrupción de alimentación como causa posible de ausencia de ubicación y se deriva la comprobación eléctrica a personal autorizado/procedimiento aprobado, sin reconectar ni manipular conductores durante triage.
- Respaldo M8: f1bdb3292a86b14774ab601f0d1fa37e6bb0036c.
- Code Review estático preliminar PASS; QA Chromium responsive, navegación/teclado, axe-core y Pages pendientes.
- Próximo: ejecutar workflow y revisar artefactos; mantener MAN-UX-SAFETY-011 P0 bloqueada.

### MAN-CP-MAN-UX115-M8-BATTERY-CAUSES-START
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit previo verificado: 81ee45ff502419ccc6c3aebcd7aa8d171e801404.
- MAN-UX115-M8-POWER-01 completada. QA 47099228637 SUCCESS (responsive 63/63, navegación 105/105, axe 22 escaneos/0 violaciones); Pages 47099227142 SUCCESS.
- Nueva tarea: MAN-UX115-M8-BATTERY-CAUSES-01, revisión Parte VII 856–924.
- Se añade un resumen breve de causas alternativas de descarga de batería, sin métodos de medición ni intervención eléctrica.
- Respaldo M8: pendiente de crear antes de editar.
- No importar valores de mA/voltaje, alternador, multímetro, pinza, desconexión de batería ni comparación GPS conectado/desconectado. Bloque 894 permanece bloqueado.
- Próximo: respaldar M8, implementar párrafo en 8.3, Code Review y QA.

### MAN-CP-MAN-UX115-M8-BATTERY-CAUSES-IMPLEMENTED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit de inicio: eb714e56cfbf5a53fe4515983545784462bc4044.
- Se implementa MAN-UX115-M8-BATTERY-CAUSES-01 en M8 8.3.
- Se describen causas alternativas generales de descarga y se evita atribuir automáticamente la falla al GPS.
- Respaldo M8: 68a9233af7265ae80a1127e831520446c5fca9df.
- No se añadieron métodos de medición, valores, procedimientos de alternador, pinza, multímetro, desconexión de batería ni comparación GPS conectado/desconectado.
- Code Review estático preliminar PASS; QA Chromium responsive, navegación/teclado, axe-core y Pages pendientes.
- Próximo: ejecutar workflow y revisar artefactos.

### MAN-CP-MAN-UX115-CLASSIFICATION-COMPLETE
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD antes del cierre documental: cc07c1cffa99626feba71e2dae1728f53d580516.
- Clasificación humana Parte VI 1–142 y Parte VII 1–924: COMPLETADA.
- Mejoras seguras implementadas: M4 4.4.6; M2 2.3.5–2.3.6; M4 4.1; M6 6.6; M8 8.2.1 y 8.3.
- QA final del commit cc07c1c: run 47099955964 SUCCESS (responsive 63/63, navegación 105/105, axe 22 escaneos/0 violaciones); M8 sin incomplete en 390/1366. Pages run 47099954584 SUCCESS.
- Los cinco commits productivos pasaron workflows Chromium, navegación/teclado, axe y Pages.
- axe global REVIEW por iframe M7 y un incomplete M10 móvil; lector de pantalla y Beta real no ejecutados.
- No existe lista de pruebas Beta en el repositorio. README.md no existe; README.txt fue leído.
- MAN-UX115: clasificación/implementación segura completadas; Beta manual pendiente. MAN-UX-SAFETY-011 P0 y procedimientos/pinouts/mediciones sin ficha OEM siguen bloqueados.
- main no modificada. Todos los commits de esta continuación incluyeron checkpoint.md; se mantienen 30 registros recientes y se archiva el más antiguo.

### MAN-CP-MAN-UX115-REGISTER-CLEANUP
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD antes de limpieza documental: 50032fa3e08ed9e70729915a4ce4130be1cf0480.
- Se corrige el estado específico de MAN-UX115-M8-BATTERY-CAUSES-01: COMPLETADA.
- Commit productivo cc07c1cffa99626feba71e2dae1728f53d580516; QA 47099955964 SUCCESS (63/63 responsive, 105/105 navegación, axe 22/0, M8 sin incomplete); Pages 47099954584 SUCCESS.
- Se mantiene MAN-UX115 en estado de clasificación/implementación segura completadas, con Beta manual pendiente por ausencia de lista de pruebas y testers.
- main permanece sin modificaciones.

### MAN-CP-MAN-UX110-111-M3-CHROMIUM-START
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD de inicio verificado: cdd106cb5b648cf937d66bdfc7f503ad498e1f8f.
- Se inicia cierre visual del mockup M3 (MAN-UX110/111-M3-CHROMIUM-01).
- Auditoría confirma 36 imágenes en M3 productivo frente a 33 en mockup; faltan tres avisos con iconos.
- QA Chromium ya cubre 10 mockups × 4 viewports; ampliar asserts de avisos, iconos, correspondencia y alineación M3.
- No modificar M3 productivo ni procedimientos técnicos.
- Beta se registra como validación post-despliegue no bloqueante.
- Siguiente: respaldo exacto de mockup/script, implementar, ejecutar workflow y revisar capturas.

### MAN-CP-MAN-UX110-111-M3-CHROMIUM-IMPLEMENTED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit documental de inicio: ac38ac5f5b72868656c22b942c9ded776022a32c.
- Mockup M3 actualizado con 3 avisos omitidos y sus iconos decorativos; total de imágenes 36.
- QA visual ampliado: aserciones de 3 avisos, iconos 34×34, alineación, centrado y overflow en cuatro viewports.
- Respaldos exactos: mockup 9ef3300ff7271484a02cf74a49802178416ff783; script 2481e380c1c0eaf5accbfb59e269f936154ab53f.
- HTML productivo M3 sin modificaciones.
- Pendiente: ejecutar workflow Chromium y revisar capturas/reporte; Beta queda como seguimiento post-despliegue no bloqueante.

### MAN-CP-MAN-UX110-111-M3-CHROMIUM-QA-ITERATION
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD previo: 76aa17974c84425e8a79d4d11fba68e690365d4a.
- Run 47102387912: axe PASS, navegación PASS, responsive FAIL por 4 falsos positivos idénticos en M3 (iconos de control remoto inline medidos como imágenes independientes).
- M3: 36 imágenes cargadas, 0 rotas, 0 alt ausentes; 3 avisos con iconos 34×34; sin overflow en 360/390/768/1366.
- Capturas M3 móvil/escritorio inspeccionadas; composición correcta. El fallo no corresponde a defecto visual, sino al selector de QA.
- Script respaldado: 3bd2335760588748a88a5a5c735df9820f6fd8ef. Se excluyen iconos inline/decorativos del centrado de figuras; se mantiene control específico de avisos.
- Próximo: ejecutar de nuevo workflow Chromium completo y revisar artefactos.

### MAN-CP-MAN-UX114-117-M8-TABLE-START
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD previo: 51a37ef7d06c6a1812832355eba5fc0240e8d0fa.
- MAN-UX110/111-M3-CHROMIUM-01 cerrada: QA run 47103048251 SUCCESS (63/63 responsive, 105/105 navegación, axe 22/0); Pages 47103045431 SUCCESS.
- Se inicia MAN-UX114/117-M8-TABLE-01: la tabla M8 8.1.2 carece del wrapper desplazable usado por M10 y queda demasiado estrecha en móvil.
- Alcance: envolver tabla M8 con .table-scroll.table-scroll--wide, role region, aria-label y tabindex 0; conservar intacto el contenido de celdas.
- QA: probar M8/M10 en Chromium 390/1366; verificar scroll interno, teclado y ausencia de overflow de página.
- Beta posterior al despliegue es no bloqueante. MAN-UX-SAFETY-011 P0 queda aislada del trabajo visual/editorial.
- Próximo: respaldar M8 y script, implementar, Code Review y QA.

### MAN-CP-MAN-UX114-117-M8-TABLE-IMPLEMENTED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit de inicio: 1b55f856656e8c07dc076b83fef95c244e724657.
- MAN-UX114/117-M8-TABLE-01 implementada en M8 8.1.2 con wrapper accesible y desplazamiento horizontal interno.
- Tabla mantiene 8 filas × 2 columnas; M10 referencia mantiene 4 × 2.
- QA mide scroll, overflow de página, role/label/tabindex y foco por teclado.
- Respaldos: M8 4e960b9956eff66b37b9257403ce4f460553e5e0; QA 54695a79c0673b87b06d9cfcb47038c7091bf7ed.
- Code Review estático preliminar PASS; QA Chromium y Pages pendientes.
- Próximo: ejecutar workflow, inspeccionar capturas M8 móvil/escritorio y revisar resultados.

### MAN-CP-MAN-UX-AUD-128-M5-FIGURE-START
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD previo: cafadc5c00411426e9018d4e527ce6d81069d112.
- MAN-UX114/117-M8-TABLE-01 COMPLETADA: QA 47104311419 PASS (63/63); M8 8×2 y M10 4×2, scroll interno accesible a 390 px, ancho natural a 1366 px, sin overflow de página. Pages 47104308657 SUCCESS.
- Siguiente MAN-UX-AUD-128-M5-COAXIAL-FIGURE-01: M5 tiene texto de cable coaxial/fibra, pero falta el diagrama comparativo de fuente PDF p.35.
- PDF fuente blob 2fb4f9e24421a53108803d5e1a4c140c560a8def verificado idéntico al usado por extracción run 47031072302.
- Higiene/limpieza ya cubiertas en M4 4.4.5 y M6 6.4. No duplicar.
- Métodos de medición por brillo/probador incandescente no se importan sin validación técnica específica.
- Próximo: añadir figura fuente a assets, insertarla en M5 con alt/pie, QA Chromium y Pages.

### MAN-CP-MAN-UX-AUD-128-M5-FIGURE-IMPLEMENTED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit de inicio: 3d9afae4c84d93bbbd1da9340e57d877f197252c.
- M5 respaldado: 4567cf12684361ed6737a382c11ee020ae505a16.
- Se añade el diagrama comparativo coaxial/fibra extraído de la fuente PDF p.35 como assets/images/m5_cable_coaxial_fibra_optica.webp.
- M5 incorpora figura con alt y pie; texto técnico/advertencias preservados.
- QA Chromium y Pages pendientes.
- Próximo: ejecutar workflow visual, inspeccionar M5 en 360/390/768/1366 y corregir incidencias reales.

### MAN-CP-MAN-UX-AUD-128-M5-MOCKUP-QA
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit productivo inicial: 708a80b1c80b12c096aa446690338fdb9e354862.
- Se amplía mockup M5 con diagrama comparativo coaxial/fibra y QA Chromium específico para imagen, alt y pie tanto en mockup como en producción.
- Respaldos mockup/script: 3c42a233004870e362c107d947f769629290f8e4 / 75b6b7705963fa01d8096a44435fb868f52ca783.
- La primera ejecución QA del commit productivo está en curso; la nueva ejecución tras este commit validará la versión completa.
- Próximo: ejecutar workflow y revisar capturas M5 390/1366, reporte y Pages.

### MAN-CP-MAN-UX-AUD-128-M5-CHROMIUM-CLOSED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD verificado: b212d4235b010193bb72d89ed4d2509634afdebf.
- MAN-UX-AUD-128 M5 figura coaxial/fibra: COMPLETADA.
- Run Chromium 47107004183 SUCCESS: responsive 63 ejecuciones, 0 fallos; navegación/teclado SUCCESS; axe-core SUCCESS.
- Artefacto visual 15718637957 inspeccionado: mockup M5 móvil 390 y escritorio 1366; diagrama presente, cargado, con alt y pie. El detalle del diagrama es legible en ambas vistas y no hay overflow.
- QA específico confirmó 28 imágenes mockup M5, 33 imágenes en M5 productivo, 0 rotas y 0 alt ausentes; figura única en ambos contextos.
- No se importan métodos de medición/voltaje sin validación OEM.
- Siguiente: MAN-UX-AUD-039 rutas de imágenes de presentaciones, reforzar QA Chromium de las dos páginas.

### MAN-CP-MAN-UX-AUD-039-PRESENTATIONS-QA-START
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Las 13 referencias img de Capacitacion_Tecnica_GPS.html (11) y Plantilla.html (2) ya apuntan a ../assets/images/; no cambiar rutas correctas.
- Se respaldan ambos HTML y scripts/qa/visual-manual.cjs.
- Se amplía QA Chromium para cargar ambas presentaciones a 390 y 1366 px, comprobar HTTP, cantidad de imágenes, carga real, alt y overflow; guardar capturas.
- Beta posterior al despliegue no bloquea. Siguiente tras cierre: MAN-UX-AUD-040, revisar glosario M1 contra fuente legible antes de tocar definiciones o términos.

### MAN-CP-MAN-UX-AUD-039-PRESENTATIONS-QA-CLOSED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit QA: 2de67d0895698333006003a573df17a57d08ffe1.
- Run Chromium 47108360094 SUCCESS: 67 ejecuciones, 0 incidencias; responsive, axe-core y navegación/teclado SUCCESS.
- Pages build/deploy run 47108357506 SUCCESS.
- Presentaciones verificadas: Capacitación 11/11 imágenes cargadas; Plantilla 2/2; 0 imágenes rotas, 0 alt ausentes y sin overflow a 390/1366.
- Artefacto visual 15719253558 inspeccionado; capturas móvil/escritorio revisadas.
- Las 13 rutas ya estaban correctas en HEAD; no se alteró markup.
- MAN-UX-AUD-039 COMPLETADA. Beta post-despliegue no bloquea.
- Próximo: MAN-UX114/117, inspección visual comparativa de M1–M10 con artefactos Chromium; corregir solo incidencias confirmadas.

### MAN-CP-MAN-UX-AUD-040-STALE-REVIEW-START
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Se reabre el registro histórico de glosario M1 para verificar vigencia.
- El M1 actual no contiene acordeón/heading «Glosario de Términos y Conceptos Claves» ni entrada con la errata «aLTErnativo»; su estructura actual presenta Introducción, Presaberes, Fundamentos de Electrónica Vehicular y Conocimientos/Habilidades.
- No se reintroduce un glosario ni se modifican definiciones sin fuente aprobada; el hallazgo puede quedar superseded si se confirma que no aplica a la versión actual.

### MAN-CP-MAN-UX114-117-AXE-TABLE-CONTRAST-START
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD base: c5bbe3c249fbb89e236b47e563dda6999b447049.
- Revisión visual Chromium de mockups M1–M10 y páginas productivas M1–M10: no se detectan overflow global ni imágenes rotas en QA 47108360094.
- axe run 47108360094: 0 violaciones, pero incomplete en M7 (4 iframes externos sin posibilidad de análisis cross-origin), M8 móvil y M10 móvil (contraste no determinable por celdas parcialmente recortadas dentro de wrappers desplazables).
- M7 iframes tienen title; el análisis interno del contenido externo no se puede hacer desde el origen del manual.
- Se inicia MAN-UX114/117-AXE-TABLE-CONTRAST: añadir verificación explícita de contraste computado para las celdas M8/M10, sin retirar scroll accesible ni cambiar contenido.
- Umbral WCAG AA para texto normal: 4.5:1; verificar 18 celdas M8 y 10 celdas M10 en móvil/escritorio.
- Beta posterior al despliegue no bloquea.

### MAN-CP-MAN-UX114-117-AXE-CONTRAST-PARSER-FIX
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- En revisión del script instrumentado se detectó doble escape en el patrón de parseo rgb/rgba antes de completar la primera ejecución.
- Se corrige el regex para reconocer colores computados Chromium; no cambia HTML/CSS productivo ni el criterio WCAG 4.5:1.
- Se conserva el respaldo original del script en el registro previo.
- Ejecutar el workflow de nuevo sobre este commit y revisar reporte/artefactos.

### MAN-CP-MAN-UX114-117-AXE-MARKDOWN-FIX
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- El primer run del script instrumentado falló antes de ejecutar axe por un error de sintaxis en la lista Markdown del reporte.
- Se corrige el literal de salto de sección; el parser RGB/RGBA ya está corregido en el commit anterior.
- No cambia código productivo ni el umbral 4.5:1.
- Reejecutar QA Chromium y revisar resultados del nuevo commit.

### MAN-CP-MAN-UX114-117-AXE-TABLE-CONTRAST-CLOSED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit QA final: 6640f32c2a00f31432b1b41bead9c70f3aea2a94.
- Run 47109886548 SUCCESS: axe-core SUCCESS, Chromium responsive 67/67 PASS, navegación/teclado 105/105 PASS; Pages 47109885247 SUCCESS.
- Verificación explícita de contraste: M8 18/18 celdas y M10 10/10 celdas en 390/1366; contraste mínimo observado 13.57:1, máximo reportado 14.82:1, umbral 4.5:1.
- M8/M10 conservan scroll horizontal accesible. El incomplete axe en móvil se mantiene documentado como limitación del algoritmo por celdas recortadas; la medición independiente confirma contraste sobrado.
- M7: cuatro iframes externos con title, axe incomplete por contenido cross-origin no inspeccionable desde el origen.
- No se modificó HTML/CSS productivo.
- Subtarea de contraste completada; MAN-UX114/117 global sigue abierta para revisión visual final y cualquier incidencia confirmada.

### MAN-CP-MAN-UX114-117-TABLE-SCROLL-HINT-START
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD base: 3d5d785de78ced916a1e430dbb25c0a8b2bafccf.
- Capturas Chromium M8/M10 móvil: las tablas se desplazan y son accesibles, pero las columnas fuera de pantalla no muestran indicación visual.
- Respaldos: M8 518916cbf7e0ee4b8055567840078125fd144e08; M10 345b86c17f943a246e343353aeeb63ba993d48ef; CSS 1fe6bfe51447f74a161fc38da9efc627e6fd5167; mockup M8 3a90a0c2bc580c8eb4ddbc8700e68853005e9623; mockup M10 565a2dcfab9461707e58200db3c712ce3e49d6db; QA 00bf4b7eea40aa27871f4027d097c1cd4b8cddb0.
- Se añade texto de ayuda debajo de ambas tablas en producción y mockups, visible solo en móvil; QA valida 390/1366.
- No se cambia contenido, ancho, scroll, contraste ni navegación por teclado.
- Ejecutar QA Chromium y revisar capturas.

### MAN-CP-MAN-UX114-117-TABLE-SCROLL-HINT-CLOSED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit implementación/QA: 00ccd61b8a5c967931a6246a62ae12994a96fb6a.
- QA Chromium run 47111390734 SUCCESS: 67 ejecuciones/0 incidencias; navegación/teclado 105/105 PASS; axe-core SUCCESS; Pages run 47111388237 SUCCESS.
- M8/M10 producción y mockups: indicación visible a 360/390 px, oculta a 768/1366 px; sin overflow ni regresiones.
- Capturas M8/M10 móvil inspeccionadas: texto bajo la tabla, alineado a la derecha, legible y sin superponer contenido.
- Se mantiene scroll horizontal y foco accesible; no se modifica el contenido de las tablas ni el contraste.
- Subtarea completada. Continuar inspección visual global M1–M10 MAN-UX114/117.

### MAN-CP-MAN-UX114-117-VISUAL-CLOSE
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- HEAD base: `98eba40cfd1dc2fcd06c37430ee015c5dee11f51`; commit de cierre documental pendiente de publicar en esta actualización.
- MAN-UX114/117 inspección visual global M1–M10: COMPLETADA con Chromium run 47111390734, artefacto 15722008638.
- Responsive 67/67 PASS; navegación/teclado 105/105 PASS; axe sin violaciones; Pages run 47111388237 SUCCESS.
- Se revisaron mockups y páginas productivas M1–M10 a 390/1366 px. No hay defectos generales confirmados, imágenes rotas, alt ausentes, overflow ni errores JS/locales; no se requieren cambios de código.
- M7 conserva cuatro iframes externos titulados que aparecen negros en las capturas automatizadas; comprobar carga y reproducción en la lista Beta posterior al despliegue, sin bloquear desarrollo.
- Se corrigió el falso positivo visual inicial de M2–M5: el ancho aparente provenía de la escala del visor, no de CSS.
- Siguiente etapa independiente: MAN-UX-PRESABERES-002, ejecutar/cerrar QA real de M1 con evidencia del run global; después continuar MAN-UX-INTRO-IMG-001 y su matriz de imágenes. Los bloqueos OEM/P0 permanecen separados y no detienen estas tareas.
- `main` no se modifica.

### MAN-CP-MAN-UX-PRESABERES-002-TOOLS-IMG-HEIGHT-CLOSE
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- HEAD base: `3fe3a6914d8c27cb51778c5e1f3f419521da255e`; evidencia Chromium run 47111390734, artefacto 15722008638.
- MAN-UX-PRESABERES-002: COMPLETADA; M1 390/1366 HTTP 200, cuatro apartados 1.1.1–1.1.4 en orden, sin overflow, imágenes rotas, alt ausentes ni errores JS.
- MAN-UX-TOOLS-MULTIMETER-001: COMPLETADA; SVG original de multímetro visible en M5 390/1366, sin imágenes rotas, alt ausentes ni overflow. La foto image13 con marca de agua queda excluida.
- MAN-UX-IMG-HEIGHT-002: COMPLETADA; 20 escenarios M1–M10 × 390/1366 con cero desviaciones de altura editorial 260 px, warning 34×34 px o remote icon 24 px.
- MAN-UX-RECEPTION-012: QA responsive/teclado PASS en M3; lector de pantalla pendiente, no se declara cierre integral.
- Próxima tarea: MAN-UX-IMG-FLOW-003, revisión semántica individual de imágenes y su contexto. El artefacto registra 120 contextos; no se detectan gaps negativos ni solapamientos generales. No modificar código hasta hallar un defecto concreto.
- `main` permanece intacta.

### MAN-CP-MAN-UX-IMG-FLOW-STRUCTURE-NAV-CLOSE
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD base: 6b52a4af4d6ae667d9c995e7969882033335ddb5.
- MAN-UX-IMG-FLOW-003: COMPLETADA tras revisar 120 contextos de imagen y capturas M1–M10 móvil/escritorio; cero gaps negativos/solapamientos; sin cambios JS/CSS.
- MAN-UX-STRUCTURE-004: COMPLETADA; decisión M1–M10/glosario conservada; navegación Chromium 105/105 PASS.
- MAN-UX-NUMBERING-001: COMPLETADA; H1 1–10 y prefijos de acordeones verificados; deep links 10/10.
- MAN-UX-SIDEBAR-INTRO-001: COMPLETADA; introducción justificada en escritorio y drawer móvil.
- MAN-UX-NAV-INDEX-001: sigue abierta; falta prueba explícita de retorno al índice en escritorio con sidebar visible. Se añade test Playwright dedicado, sin cambios productivos.
- Próximo: ampliar scripts/qa/navigation-manual.cjs, respaldar blob original y ejecutar el workflow por push en la rama de trabajo.
- main no se modifica.

### MAN-CP-MAN-UX-NAV-INDEX-001-START
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD inicial: 0b133f07039dabf344897ab3bc60d8a324054b0b.
- Tarea atómica: añadir aserción de retorno desde M1 al índice en viewport 1366 y verificar sidebar visible, TOC cargado (10 grupos) y ausencia de errores JS.
- QA previo: navigation run 47111390734 PASS 105/105; el retorno está cubierto en móvil, pero no en escritorio.
- Respaldo exacto de scripts/qa/navigation-manual.cjs: blob 6fc876b9bd3a50d511445c7ef6483f8e29074a6a.
- Plan: añadir solo el caso Playwright desktop, conservar todas las pruebas existentes y ejecutar el workflow por push.
- No modificar código productivo ni main.

| 2026-12-03 | scripts/qa/navigation-manual.cjs, documentos/gestion/Tareas_activas_21.md, Plan_implementacion_MAN-UX-NAV-INDEX-001-QA.md, Auditoría.md, checkpoint.md | MAN-UX-NAV-INDEX-001 | Se agrega test Playwright de retorno desktop a index.html; se valida sidebar visible y TOC cargado; sin cambios productivos. |

### MAN-CP-MAN-UX-NAV-INDEX-001-CLOSE-IMG-LOCK-START
- Fecha: 2026-12-03. HEAD QA: c2dd705b2571ac9d313a7f7ca219f1fb1695cf01.
- MAN-UX-NAV-INDEX-001: COMPLETADA; Chromium run 47120405152 navigation 110/110; sidebar visible tras retorno desktop, TOC 10 grupos/60 enlaces, sin overflow ni errores JS.
- QA adicional: responsive 67/67 PASS; Pages run 47120403215 SUCCESS; axe 0 violaciones/0 fatales, estado REVIEW por tres nodos incomplete (M7 iframe, M8/M10 tablas).
- MAN-UX-INDICATORS-001: COMPLETADA; EPC M3 y testigo de motor M7 visibles y contextualizados.
- Próxima: MAN-UX-IMG-LOCK-001. Omisión confirmada en M7 §7.2.1 paso 4: falta icono lock después de «Accione el cierre remoto»; mockup M7 sí lo incluye y M7 §7.2.2 ya tiene unlock.
- Respaldo M7: blob 1f5a34cc3cefe10ab0b044b89ae8c2e44e1da971. Asset lock: blob 3fddedb439eec12475725e66aa8ce292cfea5b01; asset unlock: blob 1ef42c5543ada7d9be67a98716709639e3c96e12.
- Cambio mínimo inline autorizado; no alterar texto ni procedimientos técnicos. main no se modifica.

### MAN-CP-MAN-UX-IMG-LOCK-001-IMPLEMENTED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- M7 respaldo previo: blob 1f5a34cc3cefe10ab0b044b89ae8c2e44e1da971.
- Se inserta el PNG original lock en M7 §7.2.1 paso 4, inmediatamente después de «Accione el cierre remoto»; alt contextual y clase remote-control-icon.
- M7 §7.2.2 conserva el PNG unlock. No se altera contenido técnico, CSS ni mockup.
- QA estático inicial: 1 referencia lock, 1 referencia unlock, ambos alt presentes y clase CSS remote-control-icon existente.
- Próximo: revisar diff, ejecutar Chromium responsive y comprobar 390/1366, carga de ambas imágenes y ausencia de overflow.

### MAN-CP-MAN-UX-IMG-LOCK-WARN-DOC-CONTROL-CLOSE
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD QA: 69525b2aa1362fb398ba0f1a6dc746f7f6afe37e; Chromium run 47121400697; artefacto visual 15730456591; nav 15730086715; a11y 15730492337.
- M7 lock/unlock: COMPLETADO; ambos PNG originales visibles en sus acciones a 390/1366; 0 imágenes rotas, alt ausentes u overflow.
- MAN-UX-PARTV-IMG-006C: COMPLETADA; recursos Sleep Mode y testigo motor visibles.
- MAN-UX-WARN-CLASS-002: COMPLETADA; 17 cuadros (13 advertencias, 4 notas), cero desajustes de icono.
- MAN-UX-DOC-CONTROL-001: COMPLETADA; tabla M10 de 4 registros/2 columnas, sin fecha/autor; M1 sin tabla histórica.
- MAN-UX-RECEPTION-012: responsive/teclado completados; screen reader movido a Beta post-despliegue, no bloquea.
- MAN-UX-INDICATORS-001: COMPLETADA CON LIMITACIÓN; sin fuente EPC dedicada, no se inventa ni se equipara con Check Engine.
- Workflow: responsive 67/67 PASS; navigation 110/110 PASS; Pages 47121400273 SUCCESS. axe 0 violaciones/0 fatales, estado REVIEW por 3 incomplete (iframes M7, tablas M8/M10); se registran pruebas Beta.
- Siguiente tarea: MAN-UX-RECEPTION-IMG-009F, mejorar legibilidad del formulario de recepción en móvil con enlace a recurso original.
- M3 respaldo: blob 346443f3b66d5a981fe65b30f7b9004f885bc64a. main no se modifica.

### MAN-CP-MAN-UX-RECEPTION-IMG-009F-START
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD inicial: aa808af4e1d3251b0f78d14d9691ce23ae72bb10.
- Hallazgo: el formulario assets/images/m3_formato_orden_trabajo_recepcion.webp (1200×1031) se renderiza a 308×265 px en viewport 390; los campos pequeños pierden legibilidad en la vista previa.
- Respaldo exacto de modulos/modulo3.html: blob 346443f3b66d5a981fe65b30f7b9004f885bc64a.
- Cambio propuesto: añadir enlace accesible «Ver formulario ampliado» al WebP original en pestaña nueva; conservar la vista previa y no editar/redibujar el formulario.
- Aceptación: href original, target seguro, popup HTTP 200, foco teclado, M3 390/1366 sin overflow ni errores; sin cambios de contenido técnico.
- Beta de lector de pantalla M3 y tablas M8/M10 permanece posterior al despliegue, no bloquea.

### MAN-CP-MAN-RECEPTION-IMG-009F-START
- Fecha: 2026-12-03. HEAD inicial: a7dfb34daf20c79e443a1f31ef8151695293c204.
- Respaldo M3: blob 346443f3b66d5a981fe65b30f7b9004f885bc64a.
- Se inicia mejora de legibilidad del formulario de orden de trabajo en móvil mediante enlace al recurso original, sin modificar el contenido ni el archivo de imagen.
- Siguiente: inspeccionar CSS del contenedor, añadir enlace accesible y test Playwright de popup/HTTP 200; luego Chromium responsive y checkpoint de cierre.

### MAN-CP-MAN-UX-RECEPTION-IMG-009F-IMPLEMENTED
- Fecha: 2026-12-03. HEAD base de implementación: 9addf860d3b6b7ea6c9bb381eff30fe6ae7ec978.
- M3 previo: blob 346443f3b66d5a981fe65b30f7b9004f885bc64a. Se añade enlace accesible «Ver formulario ampliado» al mismo WebP original, target=_blank, rel=noopener noreferrer y aria-label.
- Navigation script previo: blob af219ab22cced139d88d802169071763f5f5b032. Se agregan pruebas Playwright de enlace, atributos y popup con imagen original 1200×1031.
- No se modifica el formulario, el texto técnico ni el asset. QA automático pendiente.

### MAN-CP-MAN-UX-RECEPTION-IMG-009F-AXE-FIX-START
- Fecha: 2026-12-03. HEAD de inicio: 8279f28588757f0801a270265d0db90e14973d97.
- M3 respaldo: blob 85a70a233bb11c0ed68ca42606d6e1a406c7288c; navigation-manual.cjs respaldo: blob df14e15148b60b40c1a4941fb41369f695b1f9d9.
- Run 47123754804: navigation 115/115 PASS; responsive 67/67 PASS; axe FAIL por dos violaciones serias label-content-name-mismatch en M3 (390/1366), atribuibles al aria-label que no contiene el texto visible.
- Acción: eliminar aria-label redundante, mantener «Ver formulario ampliado» como nombre accesible nativo y adaptar la aserción Playwright. No tocar asset ni contenido técnico.
- Se preservan los cuatro documentos fuente añadidos en commit 8279f285 (Dashcam JC371 Manual v2 y GPS Tracker ST, DOCX/PDF).

### MAN-CP-MAN-UX-RECEPTION-IMG-009F-AXE-FIX-IMPLEMENTED
- Fecha: 2026-12-03. HEAD base: 24b673c9747d480264f9dc94901ead4102fb63d5.
- M3 previo con aria-label: blob 85a70a233bb11c0ed68ca42606d6e1a406c7288c; script previo: df14e15148b60b40c1a4941fb41369f695b1f9d9.
- Se elimina aria-label redundante del enlace «Ver formulario ampliado»; el texto visible es el nombre accesible nativo.
- Se refuerza la prueba de visibilidad efectiva y coherencia entre texto visible/nombre accesible, manteniendo popup y verificación del WebP original.
- Sin cambios al formulario, asset ni contenido técnico. Nueva ejecución QA pendiente.

### MAN-CP-MAN-UX-RECEPTION-IMG-009F-CLOSE
- Fecha: 2026-12-03. Commit de corrección: b52b4d71d1ea1fa0a97057bb075a50bd07480804.
- Navigation run 47125309976: 115/115 PASS; popup del WebP original 1200×1031; texto visible usado como nombre accesible nativo.
- Responsive run: 67/67 PASS; 0 imágenes rotas, alt ausentes, overflow o errores JS/consola.
- axe-core: 0 violaciones/0 críticas/serias; REVIEW por 3 incomplete (M7 iframes, M8/M10 tablas), con Beta manual no bloqueante.
- Pages run 47125307949 SUCCESS. MAN-UX-RECEPTION-IMG-009F COMPLETADA.
- Próxima etapa: QA visual de los recursos M3 image14/image15, image17, image18/image21 e imágenes de seguridad/encendido; M5 herramientas. No modificar contenido si no se detecta incidencia.

### MAN-CP-M3-M5-QA-AND-TOOLS-AUDIT-NEXT
- Fecha: 2026-12-03. HEAD de QA: b52b4d71d1ea1fa0a97057bb075a50bd07480804; run 47125309976; artifacts visual 15731514925, navigation 15731014599, accessibility 15731109945; Pages 47125307949 SUCCESS.
- M3 009C, 009E y IMG-MATRIX-004D: COMPLETADAS por QA visual responsive; M3 009D queda parcialmente abierta por cotejo de image23/image25 y collages 27–30.
- M5 TOOLS-IMG-001: responsive PASS; pendiente auditoría de origen/licencia del multímetro y correspondencia relay image8 vs M7.
- Próxima tarea: revisar assets de M5 y documentos fuente recién añadidos (Dashcam JC371 Manual v2 y GPS Tracker ST) solo para determinar si sustentan los recursos; no atribuir licencias sin evidencia.
- main permanece protegido y sin modificaciones.

### MAN-CP-MAN-UX-TOOLS-IMG-001-SOURCE-AUDIT-START
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD de inicio: 22fc132e4ca4c1a3db18cf08e87b4d826278b401.
- QA M5 responsive ya completado en run 47125309976; 0 imágenes rotas, alt ausentes, overflow o errores JS/consola.
- Pendiente funcional/documental: cotejar relay image8 con el diagrama de M7 y verificar procedencia/licencia del asset de multímetro. No sustituir ni atribuir licencia sin evidencia.
- Revisar si los nuevos documentos Dashcam JC371 Manual v2 y GPS Tracker ST son fuentes aplicables; conservarlos sin modificar.
- Siguiente: inventario exacto de archivos, metadatos, historial Git y fuentes; registrar decisión antes de cualquier cambio.

### MAN-CP-MAN-UX-TOOLS-IMG-001-CLOSE-SOURCE-TRIGGER-NEXT
- Fecha: 2026-12-03. HEAD: cadffddcdbc2eba3efcb3aac74c9a7fc26aa742c.
- M5 QA responsive PASS; multímetro SVG original del proyecto, commit 18f5897e9b86a722294870d9f81e062262629f6f; licencia de tercero no aplica.
- image8.jpeg de Parte V es una foto de caja de fusibles/conector y cables, no un relé; se transfiere a M7 bomba/fusilera en MAN-UX-PARTV-IMG-006D, pendiente de OEM/derechos.
- Próxima mejora: añadir `documentos/fuentes/**` a los paths del workflow extraccion-fuentes.yml, porque los dos nuevos documentos fuente no dispararon la extracción. Después revisar su contenido extraído.
- Backup workflow: blob 9ae4722228b0f88e2a257ccbb61dd721c211e51b. main permanece protegido.

### MAN-CP-MAN-UX-SOURCE-EXTRACT-TRIGGER-001-START
- Fecha: 2026-12-03. HEAD inicial: 9cbeaf063d61a52299600fedfac710cdc71b61ca.
- Los documentos Dashcam JC371 Manual v2 y GPS Tracker ST (DOCX/PDF) se añadieron en commit 8279f285, pero el workflow `.github/workflows/extraccion-fuentes.yml` no se ejecutó porque `documentos/fuentes/**` no figura en `on.push.paths`.
- Backup workflow: blob 9ae4722228b0f88e2a257ccbb61dd721c211e51b.
- Cambio previsto: añadir `documentos/fuentes/**` al trigger y publicar un artefacto pequeño de texto/trazabilidad además del paquete completo, para revisar las fuentes sin descargar todos los medios.
- Los integradores existentes ya tienen evidencia de idempotencia; verificar que el nuevo run no cambie HTML/assets existentes. main no se modifica.

### MAN-CP-MAN-UX-SOURCE-EXTRACT-TRIGGER-001-IMPLEMENTED
- Fecha: 2026-12-03. HEAD base de implementación: 005f313ea8ef6008b8fd5a6b6f3acb0ecdc57f58.
- Se añade `documentos/fuentes/**` al filtro de rutas de `.github/workflows/extraccion-fuentes.yml`.
- Se conserva `fuentes-extraidas` y se añade `fuentes-texto-trazabilidad` para TXT/TSV.
- Backup workflow: blob 9ae4722228b0f88e2a257ccbb61dd721c211e51b; nuevo blob 52476c81308b1f460aefac23f302eb1448edabe4.
- Acciones pendientes: ejecutar y revisar extracción de Dashcam JC371/GPS Tracker ST; comprobar que M3/M5/M7 permanecen sin cambios duplicados.

### MAN-CP-MAN-UX-SOURCE-EXTRACT-TRIGGER-001-RETRY-START
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD de inicio de corrección: effe125a93b40374bca900df3a5117b76b4bb845.
- Run 47127959034: extracción DOCX/PDF y mapa/inventario completados (296 referencias DOCX; 645 filas de inventario; 0 errores); falla el integrador image16/image17 antes de publicar artefactos.
- Auditoría: scripts/integrar_infografia_m3.py blob 7665a85d91621a108dc42854449b86d27defd14b. La comparación CSS inversa deja RULE16 al retirar solo RULE17; además, M3 ya contiene las dos inserciones exactas y CSS contiene cada selector una sola vez con regla funcional.
- M3 blob e445333b34cfc45a1f748b9c9d60444e18684ef9; CSS blob a7076183714c802902c3f299ed63e776a26b400f; assets image16/image17 existentes (blobs 1d18362f106989747527ef2bc2da527ad0391a1b / c3e71059d3939709c47431ac5ae56ef46aa4db50).
- Acción: corregir solo la detección de idempotencia/comparación del integrador; no duplicar selectores ni alterar M3/CSS/assets si ya cumplen.
- Próximo: ejecutar Code Review, repetir Actions, verificar ambos artefactos y confirmar cero cambios productivos/commits duplicados. main intacta.

### MAN-CP-MAN-UX-SOURCE-EXTRACT-TRIGGER-001-RETRY-IMPLEMENTED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD base: 1b679268ab702e54bace8c0feeb62542ae96f0db.
- Respaldo exacto de scripts/integrar_infografia_m3.py: blob 7665a85d91621a108dc42854449b86d27defd14b.
- Se corrige la idempotencia: reconoce HTML exacto, WebP existente 1200×1600 y selectores CSS únicos; no duplica reglas ya existentes.
- En estados parciales, añade CSS solo si el selector falta; bloquea selectores duplicados. La comparación inversa retira todas las reglas añadidas y exige igualdad exacta del resto.
- M3/CSS/assets productivos se conservan sin cambios.
- Code Review estático: PASS; py_compile y workflow de repetición pendientes.
- Próximo: repetir run 47127959034 mediante push de corrección, revisar integradores restantes y ambos artefactos; registrar resultados. main intacta.

### MAN-CP-MAN-UX-SOURCE-EXTRACT-TRIGGER-001-WORKFLOW-QA-START
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD de inicio: d70e60c21e0d7b2a116c487a54211d80886ae58c.
- La corrección de idempotencia está en d70e60c21e0d7b2a116c487a54211d80886ae58c. El commit no disparó Actions porque scripts/integrar_infografia_m3.py no estaba incluido en on.push.paths.
- Se añade el integrador a las rutas del workflow y a py_compile para que las correcciones futuras activen QA sintáctico y funcional.
- Respaldo del workflow: blob 52476c81308b1f460aefac23f302eb1448edabe4.
- Próximo: push de la actualización documental/workflow, revisar Actions, extracción y ambos artefactos; comprobar cero commits duplicados. main intacta.

### MAN-CP-MAN-UX-RECEPTION-IMG-009C-INTEGRATOR-RETRY-START
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD de inicio: bda35e2a37d8c93ac9964626ac6ab5eb86fd1b73.
- Run 47128863827: py_compile, extracción, mapeo e inventario PASS (645 filas; 0 errores). image16/image17 idempotencia PASS.
- Nuevo bloqueo: scripts/integrar_imagenes_recepcion_m3.py blob a08f828742611520ece101683ff01b07e1219dc0; comparación inversa elimina inserciones image14/image15 que ya existen en el archivo base.
- M3 blob e445333b34cfc45a1f748b9c9d60444e18684ef9: inserciones exactas únicas. CSS blob a7076183714c802902c3f299ed63e776a26b400f: selector recepción con reglas preexistentes en base/editorial/media query; selector identidad presente.
- Assets image14/image15 existen (blobs 836e3ceef4c7684ff23dab7b25925be92c694b21 / 95cf1e1c30e5e83c949f73a2da30f256ef61b82c).
- Acción: corregir tracking de inserciones añadidas y condición idempotente; no duplicar CSS ni alterar M3/assets ya integrados.
- Próximo: Code Review, nuevo workflow, revisar integradores restantes y artefactos. main intacta.

### MAN-CP-MAN-UX-RECEPTION-IMG-009C-INTEGRATOR-RETRY-IMPLEMENTED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD base: 800d2e34b15df209c77133a0b33ae94ed23d6212.
- Respaldo exacto de scripts/integrar_imagenes_recepcion_m3.py: blob a08f828742611520ece101683ff01b07e1219dc0.
- Se corrige la comparación inversa HTML: ahora retira solo inserciones agregadas en esta ejecución y exige igualdad exacta del resto del archivo.
- Idempotencia: reconoce inserciones únicas, assets WebP válidos con dimensiones esperadas y presencia de selectores CSS existentes; conserva estilos base/editoriales/media query y evita reglas duplicadas.
- En estado completo ejecuta validaciones de IDs, alt, referencias y assets antes de salir sin commit duplicado.
- Workflow: se agrega el integrador a on.push.paths y a py_compile.
- M3/CSS/assets productivos no se modifican por esta corrección. Code Review/py_compile y Actions pendientes.
- Próximo: repetir workflow y revisar integradores restantes/artefactos. main intacta.

### MAN-CP-USER-REQUESTS-2026-12-03-REGISTERED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD base: d2d2b2e262ece745dd898411d863627e30ada3c6.
- Se registran ocho tareas nuevas en documentos/gestion/Tareas_activas_26.md: retirar comandos SMS/programación GPS; módulos ST-907 y Dashcam JC371; dimensiones de cuatro infografías; sustituir formulario duplicado; igualar altura de dos imágenes; retirar frase redundante lock/unlock; alinear imágenes 21/22 horizontalmente sin reducir tamaño.
- Fuentes DOCX/PDF confirmadas en documentos/fuentes. Run 47129713277 extrajo texto y medios; artefactos pendientes por bloqueo de integrador.
- No se modifica contenido productivo en este commit. Siguiente paso: reparar MAN-UX-SOURCE-EXTRACT-TRIGGER-001, integrador scripts/integrar_imagenes_seguridad_m3.py; el run 47129713277 falló porque la ancla esperada no existe en el HTML vigente.
- README.md no está en raíz; README.txt existe y debe revisarse.
- main intacta.

### MAN-CP-MAN-UX-RECEPTION-IMG-009D-INTEGRATOR-AUDIT-FIX
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD base: d60a96a3dc6172cea2d42aa9057cdecb0289eaa5.
- Respaldo exacto de scripts/integrar_imagenes_seguridad_m3.py: blob 37c9cb2430992bf7eb4e1366e2b86d6ffb0c00cc.
- Run 47129713277 falla porque el integrador busca un ancla HTML obsoleta; M3 ya usa figuras dentro de listas de pasos.
- Evidencia: las cuatro imágenes están integradas en M3 con referencia única en figure; assets WebP existen en HEAD. La tarea 009D ya tenía cierre histórico (commit 80b045d, Actions 46794312159 SUCCESS).
- Se reemplaza el integrador de inserción por auditor idempotente de hash/dimensiones fuente, WebP, alt, referencias únicas, figuras e IDs. No duplica imágenes ni modifica HTML/CSS/assets.
- Code Review estático preliminar; py_compile y workflow completo pendientes.
- Próximo: repetir Actions, revisar integradores siguientes y artefactos TXT/TSV. Después iniciar auditoría de las nuevas tareas registradas en Tareas_activas_26.md. main intacta.

### MAN-CP-MAN-UX-RECEPTION-IMG-009D-WORKFLOW-COVERAGE
- Fecha: 2026-12-03. HEAD base: ab9a7040a91fb5390ec50c34bec48d0a8684e1fc.
- La auditoría del integrador de seguridad/encendido ya está corregida; se detecta que el workflow no incluía ese script en on.push.paths ni en py_compile.
- Se añade scripts/integrar_imagenes_seguridad_m3.py a ambos puntos para asegurar activación y validación sintáctica en próximos pushes.
- Respaldo workflow anterior: blob 9f23e77fe9a97424a80f2e1ea394a8e23b304b4f.
- Próximo: push, confirmar extracción Actions, idempotencia de todos los integradores y artefactos. main intacta.

### MAN-CP-MAN-UX-RECEPTION-IMG-009E-IDEMPOTENCE-FIX
- Fecha: 2026-12-03. HEAD base: e87bd1a10cb19d556a829c37e170e90666966676.
- Respaldo exacto del integrador vectorial: blob 034debf0fdc7944fa39f164e1a7047c3044cdba3.
- M3 ya contiene image18/image21 en figuras asociadas a pasos; la tarea 009E tenía cierre histórico (commit 48af679c1223a6dda15f52b7ead14c3d9a0eeb35, Actions 46795675689 SUCCESS).
- Se sustituye el integrador con ancla obsoleta por auditor idempotente de fuentes, WebP, referencias, alt, figuras e IDs; no duplica ni modifica M3/assets.
- Se agrega script a on.push.paths y py_compile. Próximo: validar run completo, artefactos y siguientes integradores. main intacta.

### MAN-CP-MAN-UX-RECEPTION-IMG-009F-IDEMPOTENCE-FIX
- Fecha: 2026-12-03. HEAD base: d0741b5885f79fbcc2f63f33aaaf24bb2cdb7eaa.
- Respaldo del integrador: blob 21417d5eec9bbe55ba8ceb05c1b2de216c62bed4.
- M3 ya incluye una imagen WebP única y el enlace «Ver formulario ampliado» seguro. El comparador anterior no reconocía el enlace añadido y podía insertar un duplicado.
- El script se convierte en auditor idempotente de fuentes duplicadas, WebP, alt, contenedor, enlace, CSS e IDs; no modifica contenido productivo.
- Se incorpora a on.push.paths y py_compile. Próximo: workflow completo y artefactos. main intacta.

### MAN-CP-MAN-UX-TOOLS-IMG-001-IDEMPOTENCE-FIX
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD base: 69bb5386435cb011db53aca9ccaca47d0c5fecae.
- Run 47131638220: extracción/mapeo/inventario e integradores M3 (image16/17, image14/15, seguridad, vectoriales y formulario) PASS.
- Nuevo bloqueo M5: condición de idempotencia basada en bloques/encabezados antiguos; el contenido actual ya está reorganizado por secciones.
- Respaldo del script: blob 455a7d37a73fa51bc92f863d1fe994572e3c927d.
- Se reemplaza la lógica de inserción por auditoría sin escritura: hash/dimensiones de fuente, WebP, IDs, CSS, cinco referencias únicas, alt y sección correcta.
- Workflow añade el integrador M5 a on.push.paths y py_compile.
- Próximo: repetir workflow; revisar M7 y artefactos TXT/TSV. main intacta.

### MAN-CP-MAN-UX-PARTV-IMG-006C-IDEMPOTENCE-FIX
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD base: 5a2d16589d79a2b55a16db4f90b6651f1351491e.
- Auditoría confirma que M7 conserva los PNG individuales lock/unlock y m7_testigo_motor.webp; el WebP compuesto de candados fue retirado por indicación expresa y no debe regenerarse.
- Respaldo script: blob 32ef4beddc6a1a65f8505f5ba91b7d411148b99c.
- Se convierte el integrador en auditor sin escritura: hash de fuente de testigo, PNG individuales, WebP, refs/alt exactos, IDs y CSS; bloquea el asset compuesto.
- Workflow añade el script a on.push.paths y py_compile.
- Próximo: validar run completo y artefactos TXT/TSV. main intacta.

### MAN-CP-MAN-UX-SOURCE-EXTRACT-TRIGGER-001-REMOVE-OBSOLETE-LO-DEPENDENCY
- Fecha: 2026-12-03. HEAD base: a13a224e63a8739621791a5d2c7edbb60d8c1661.
- Los integradores WMF/EMF 009E y M5/M7 ya son auditores de los assets publicados y no convierten fuentes durante el workflow.
- Se elimina la instalación de LibreOffice Draw, que ya no tiene consumidor en el flujo actual; la extracción DOCX/PDF sigue usando python-docx/PyMuPDF/Pillow.
- Respaldo workflow anterior: blob 268f9f938938f7e85fe7bbcdabbfe5c7b1dcb072.
- Próximo: validar el workflow completo sin dependencia de apt/LibreOffice; revisar artefactos TXT/TSV. main intacta.

### MAN-CP-MAN-UX-SOURCE-EXTRACT-TRIGGER-001-COMPLETE
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit de workflow: e510c262b85e269b15b4897d55941c81cd39acf3.
- Run 47132772301 SUCCESS; dynamic Pages run 47132768904 SUCCESS.
- Extracción y mapeo: DOCX/PDF de 9 fuentes; 296 referencias DOCX mapeadas; inventario 645 filas, 293 PDF únicos nuevos, 24 páginas fallback, 261 medios DOCX, 97 duplicados reutilizados, 0 errores. Prueba local: 645 referencias, 524 archivos únicos, 97 duplicados reutilizados.
- Los integradores image16/17, image14/15, seguridad M3, vectoriales WMF/EMF, formulario M3, herramientas M5 e iconos M7 finalizaron PASS, sin commits de contenido duplicado. Paridad Word/HTML generada y artefactos publicados.
- Artefactos: fuentes-texto-trazabilidad ID 15739955147; fuentes-extraidas ID 15738585405 (expiran 2026-12-08).
- Se descargaron y cotejaron DOCX/PDF de ST-907 y JC371; auditoría en documentos/gestion/Auditoria_MAN-UX-ST907-JC371-SOURCES-001.md; planes M11/M12 creados. DOCX es fuente canónica de medios; PDF cotejo y visual; no se duplican recursos.
- Hallazgo M12: contradicción en ubicación de la unidad (parte inferior central vs superior central detrás del retrovisor); confirmar antes de publicar.
- Siguiente: ejecutar auditoría del bloque SMS/programación GPS y las correcciones editoriales/gráficas ya registradas; redactar M11/M12 tras revisión técnica. main intacta.

### MAN-CP-MAN-EDITORIAL-GPS-COMMANDS-001-AUDIT
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD base: 0968d0ad2c711bebd17801f4e4136200b13376be.
- Auditoría M1–M10: único bloque de comandos SMS en M1 líneas 70–103 (APN, servidor/IP y frecuencia con AT+APN/AT+SERVER/AT+REPORT).
- Respaldo exacto de modulos/modulo1.html: blob 5f694327d8831e39875a4ffb3971d54d9881e274.
- M6 §6.7 reprogramación autorizada y M10 definiciones de comandos remotos son menciones generales sin instrucciones internas; se conservan. M1 definiciones IMEI/ICCID también se conservan.
- Cambio autorizado: retirar solo el bloque SMS específico de modelo, sin sustitución.
- Próximo: implementar diff mínimo, comparar contra respaldo, buscar de nuevo M1–M10, validar HTML/Pages. main intacta.


## Archivo adicional de checkpoint — 2026-12-03

Se traslada el registro más antiguo para conservar 30 registros recientes. Contenido íntegro:

### MAN-CP-MAN-EDITORIAL-GPS-COMMANDS-001-IMPLEMENTED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Archivo: modulos/modulo1.html.
- Respaldo exacto pre-cambio: blob 5f694327d8831e39875a4ffb3971d54d9881e274.
- Se elimina exclusivamente el bloque «Configuración vía SMS (ejemplos estándar)», su introducción y los tres comandos AT+APN, AT+SERVER y AT+REPORT con sus descripciones.
- Se conserva la transición entre «Diferenciación de Usos» y «GPS vs. Rastreador», las definiciones IMEI/ICCID y las menciones generales de M6/M10.
- Diff local: solo rango auditado; no se modifican CSS, JS ni otros módulos.
- Próximo: búsqueda global M1–M10, Code Review y QA Pages/responsive. main intacta.


## Archivo adicional de checkpoint — 2026-12-03

Se traslada el registro más antiguo para mantener 30 registros recientes. Contenido íntegro:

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


## Archivo adicional de checkpoint — 2026-12-03

Se traslada el registro más antiguo para mantener 30 registros recientes. Contenido íntegro:

### MAN-CP-MAN-IMG-SIZE-ALIGN-001-IMPLEMENTED
- Fecha: 2026-12-03. HEAD base: 237fd590fd5aca410d5bcb6946f01113b6f0a310. Rama: redesign/manual-ux-2026-11-30.
- Backups exactos: assets/css/style.css blob a7076183714c802902c3f299ed63e776a26b400f; scripts/qa/visual-manual.cjs blob 1e53bb4bc8d60ffcf894f3b54405f1351be21dd2.
- CSS nuevo blob 0cd0b0234e753299c4b30c4996bf9842fde4487c; QA nuevo blob 3ff566ba35a06e8062d097662fc6da14b9c1732f.
- Cuatro infografías M3 ahora comparten los límites de presentación del formulario de referencia; raster intactos, proporción preservada. Se consolidan y eliminan reglas CSS duplicadas.
- QA añade comprobación de límites calculados de las cuatro infografías y alturas 120px/100px de imágenes de encendido.
- MAN-IMG-SIZE-ALIGN-001: IMPLEMENTADA; QA pendiente. MAN-IMG-HEIGHT-001: aserción añadida; QA pendiente.
- Próximo: push, revisar run responsive, axe, navegación, capturas y Pages; corregir cualquier regresión antes de cerrar. main intacta.


## Archivo adicional de checkpoint — 2026-12-03

Se traslada el registro más antiguo para conservar 30 registros recientes. Contenido íntegro:

### MAN-CP-MAN-IMG-FORM-REPLACE-001-IMPLEMENTED
- Fecha: 2026-12-03. HEAD base: 91a888babab46a5d0e22e7d7d5f7415fbb72ce2c. Rama: redesign/manual-ux-2026-11-30.
- Respaldo exacto M3: blob e445333b34cfc45a1f748b9c9d60444e18684ef9. QA script previo: blob 3ff566ba35a06e8062d097662fc6da14b9c1732f.
- M3 nuevo blob 3625f223092bdc9211638132e4445e0601ca365a; QA nuevo blob 78a6d85be735b5b67832c5186a0a7584de2a7a2f.
- M3 §3.1.2 ahora presenta una sola fuente WebP canónica con enlace ampliado; se elimina la presentación repetida en §3.1.4. PNG antiguo retenido sin referencias M1–M10.
- QA exige una sola instancia, imagen cargada y enlace visible con href correcto, target _blank y rel noopener noreferrer.
- MAN-IMG-FORM-REPLACE-001: IMPLEMENTADA; QA pendiente. Próximo: ejecutar Actions y revisar captura móvil/escritorio. main intacta.


## Archivo adicional de checkpoint — 2026-12-03

Se traslada el registro más antiguo para conservar 30 registros recientes. Contenido íntegro:

### MAN-CP-MAN-IMG-PAIR-001-IMPLEMENTED
- Fecha: 2026-12-03. HEAD base: 76c9e9f97bc9ce0c3eeba311d6bc1321ed8019f4. Rama: redesign/manual-ux-2026-11-30.
- Backups: M3 3625f223092bdc9211638132e4445e0601ca365a; CSS 0cd0b0234e753299c4b30c4996bf9842fde4487c; QA script 78a6d85be735b5b67832c5186a0a7584de2a7a2f.
- Nuevos blobs: M3 b9bf3c675b9d3d40b552ac479a4bc1f43d8b3d35; CSS 5172b4f0e377c4dd7f9dcdfc189add51d5444111; QA script 5df3cf8725e84a81de0b453cf9735673baff1820.
- M3 §3.1.8.1: imágenes 21/22 en fila horizontal con scroll interno accesible, sin reducción del tamaño 260px; móvil desplaza el contenedor, no la página.
- QA verifica 2 imágenes, carga, alineación, altura, rol/label/tabindex y scroll interno móvil.
- MAN-IMG-PAIR-001: IMPLEMENTADA; QA pendiente. Próximo: Actions responsive, navegación, axe, Pages y capturas 390/1366. main intacta.


## Archivo adicional de checkpoint — 2026-12-03

Se traslada el registro más antiguo para conservar 30 registros recientes. Contenido íntegro:

### MAN-CP-MAN-REMOTE-ICON-COPY-001-IMPLEMENTED
- Fecha: 2026-12-03. HEAD base: 973eebd0054204cd8d9fd4651849d5d91c5e6810. Rama: redesign/manual-ux-2026-11-30.
- Backups M3/QA: b9bf3c675b9d3d40b552ac479a4bc1f43d8b3d35 / 5df3cf8725e84a81de0b453cf9735673baff1820.
- Nuevos blobs M3/QA: 382f94d2f58d7b66da6ef01460c7ffb4f41078fa / 9ad8b6752275227046cd6316b39ffa08d16d45db.
- Se retira solo el párrafo redundante de referencia del control remoto en M3; fotografía y demás textos intactos. M4/M7 mantienen iconos operativos lock/unlock.
- QA añade comprobación de ausencia del párrafo en M3.
- MAN-REMOTE-ICON-COPY-001: IMPLEMENTADA; QA pendiente. main intacta.


## Archivo adicional de checkpoint — 2026-12-03

Se traslada el registro más antiguo para conservar 30 registros recientes. Contenido íntegro:

### MAN-CP-MAN-IMG-FORM-REPLACE-001-QA-ASSERTION-FIX
- Fecha: 2026-12-03. HEAD base: 37d852e463b019d3f4c746c8b80c1ba2ed1d8cea.
- Run 47137406802: 3 suites Chromium concluyeron; navegación/axe PASS; responsive FAIL únicamente por test que contaba m1_inspeccion_de_vehiculo_4.png como formulario duplicado porque comparte la clase CSS img-formulario-orden.
- Producción correcta: el PNG antiguo target fue sustituido; existe una sola instancia de m3_formato_orden_trabajo_recepcion.webp con enlace ampliado; m1_inspeccion_de_vehiculo_4.png es un ejemplo diferente que se conserva.
- Backup QA script: 9ad8b6752275227046cd6316b39ffa08d16d45db. Nuevo blob QA corregido: 0365a00272e827116b0f13a7238a481db8e6098b. El filtro de prueba se restringe al archivo canónico.
- Siguiente: commit de corrección QA y repetir workflow completo. No se revierte ni altera contenido productivo. main intacta.


## Archivo adicional de checkpoint — 2026-12-03

Se traslada el registro más antiguo para conservar 30 registros recientes. Contenido íntegro:

### MAN-CP-MAN-IMG-ALIGNMENT-QA-BASE-PASS
- Fecha: 2026-12-03. HEAD base: d61579c9f4fb3bf254a8f2aefeb0c5faa42d17a7. Rama: redesign/manual-ux-2026-11-30.
- Actions run 47138604866: 67/67 PASS; navegación/teclado SUCCESS; axe-core SUCCESS. Pages run 47138598679 SUCCESS.
- M3 responsive 390/1366: 4 infografías con límites del formulario; 1 formulario WebP canónico y enlace seguro; alturas 100/120 px de imágenes de encendido; pareja 21/22 horizontal y 260px; scroll móvil 812/308px; 0 overflow documento; frase redundante ausente.
- Artefacto QA: 15744465285. Capturas inspeccionadas: production-module-m3-390.png y production-module-m3-1366.png.
- Se agrega hint móvil «Desliza horizontalmente para ver la segunda imagen.» y aria-describedby; CSS/script nuevos pendientes de QA.


## Archivo adicional de checkpoint — 2026-12-03

Se traslada el registro más antiguo para conservar 30 registros recientes. Contenido íntegro:

### MAN-CP-MAN-IMG-ALIGNMENT-COMPLETE
- Fecha: 2026-12-03. HEAD base: d020603c54f3309f8825a64fba1b91a9e0777a51. Rama: redesign/manual-ux-2026-11-30.
- Run final 47139830559: 67/67 PASS; navegación/teclado SUCCESS; axe-core SUCCESS; Pages run 47139825964 SUCCESS.
- M3 390/1366: cuatro infografías con límites del formulario; formulario único WebP canónico con enlace ampliado; alturas 100/120px de las imágenes de encendido; párrafo redundante ausente y M4/M7 preservados.
- Pareja 21/22: 2 imágenes cargadas, 260px, misma fila; scroll interno móvil 812/308px, hint visible solo móvil, aria-describedby/region/tabindex correctos; sin overflow de página.
- Artefacto QA visual: 15745415758. QA navigation: 15744471572. QA accessibility: 15744181146.
- Bloque de imágenes M3 COMPLETADO. Siguiente prioridad: redactar e integrar M11 ST-907; después M12 JC371 requiere resolver discrepancia de ubicación del parabrisas antes de fijar el punto de montaje. main no modificada.


## Archivo adicional de checkpoint — 2026-12-03

Se traslada el registro más antiguo para conservar 30 registros recientes. Contenido íntegro:

### MAN-CP-MAN-IMG-HORIZONTAL-GROUPS-002-REGISTERED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30. HEAD de inicio: a17cb33022eed5f72e544fcb54b712983ff2175b.
- Se registra la alineación horizontal de seis imágenes M7 (cuatro de configuración de relé y dos de empalmes) y la auditoría global de M1–M10.
- Regla de aceptación: vertical solo para infografías, órdenes de instalación y órdenes de trabajo; otras imágenes agrupadas por tema deben quedar horizontales. Móvil: scroll interno accesible si es necesario, sin reducir imágenes ni causar overflow de página.
- Archivos a auditar: módulos M1–M10, assets/css/style.css, scripts/qa/visual-manual.cjs y scripts que procesan layout.
- Próximo: auditar secuencias/contexto en todos los módulos, estilos y scripts; documentar grupos legítimos, excepciones y cambios mínimos antes de editar. main intacta.


## Archivo adicional de checkpoint — 2026-12-03

Se traslada el registro más antiguo para conservar 30 registros recientes. Contenido íntegro:

### MAN-CP-MAN-IMG-HORIZONTAL-GROUPS-002-AUDIT-COMPLETE
- Fecha: 2026-12-03. HEAD auditado: 60b7ea28120cf44ef472378b61b628afda46fcf8. Rama: redesign/manual-ux-2026-11-30.
- Auditoría: documentos/gestion/Auditoria_MAN-IMG-HORIZONTAL-GROUPS-002.md; plan: documentos/gestion/Plan_implementacion_MAN-IMG-HORIZONTAL-GROUPS-002.md.
- Respaldos: M7 4a3abcb81295cce9766b35cacae744a30a800c8d; CSS feef9900d81f1121fb5040b0a6e05335b94966e8; clasificador 9311e0f5d4d6156f657e3ea37c4c2851633a1423; QA 45f5ddf2a17146e09201e5cf772d89f61512d915.
- Hallazgo: image-layout.js solo procesa .text-block; las tres parejas M7 son hijos contiguos de .panel. CSS móvil apila .image-sequence.
- Próximo: detectar grupos contiguos en .panel y .text-block, agregar región accesible/aviso móvil, CSS horizontal sin reducción y QA global M1–M10 a 390/1366. Excepciones verticales: infografías y órdenes independientes. main intacta.


## Archivo adicional de checkpoint — 2026-12-03

Se traslada el registro más antiguo para conservar 30 registros recientes. Contenido íntegro:

### MAN-CP-MAN-IMG-HORIZONTAL-GROUPS-002-IMPLEMENTED
- Fecha: 2026-12-03. HEAD base: 09aee7b8f774fa98cd1ab06ddb9afb0a760e8272. Rama: redesign/manual-ux-2026-11-30.
- Respaldos exactos: image-layout.js 9311e0f5d4d6156f657e3ea37c4c2851633a1423; CSS feef9900d81f1121fb5040b0a6e05335b94966e8; QA 45f5ddf2a17146e09201e5cf772d89f61512d915.
- image-layout.js procesa .text-block y .panel; crea grupos para hijos img-container contiguos y añade región role=region, aria-label, tabindex=0 y aviso móvil.
- CSS mantiene cada grupo en una sola fila, scroll interno y tamaño de imagen no limitado por el viewport; aviso visible en móvil y oculto en escritorio.
- QA inspecciona grupos en M1–M10 a 390/1366px, carga/alineación/accesibilidad y las seis imágenes requeridas de M7.
- Pendiente: Code Review y Actions (responsive, navegación, axe, Pages), inspección de capturas y correcciones si fallan. main intacta.


## Archivo adicional de checkpoint — 2026-12-03

Se traslada el registro más antiguo para conservar 30 registros recientes. Contenido íntegro:

### MAN-CP-MAN-IMG-HORIZONTAL-GROUPS-002-QA-FIX
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30. Commit padre: 73b47028e60f9ac2600f3b939e415bb96df58b54.
- Causa: `visual-manual.cjs` calculaba `imageSequences` en el bloque productivo, pero no lo incluía en el objeto `metrics` retornado. Las aserciones accedían a `metrics.imageSequences` y generaban fallos por propiedad undefined en M1–M10, móvil/escritorio.
- Cambio: se agrega `imageSequences` al retorno productivo, reutilizando el cálculo existente de grupos, carga/alineación, role, aria-label, tabindex, overflowX y aviso móvil.
- No se modificaron estilos ni contenido del manual y no se relajaron controles. Próximo: ejecutar Chromium responsive, inspeccionar capturas, repetir navegación/axe y confirmar Pages. No cerrar sin PASS.


## Archivo adicional de checkpoint — 2026-12-03

Se traslada el registro más antiguo para conservar 30 registros recientes. Contenido íntegro:

### Preparación de validación automática
- Tras el commit `3a06bd13f3ba40f5afe80ac386dff043e83fab4c`, se prepara un nuevo push sobre la rama de trabajo para activar el workflow `qa-visual-manual.yml` (trigger por cambios en `scripts/qa/visual-manual.cjs`).
- El cambio funcional ya está aplicado; esta fase busca obtener ejecución real de Chromium, axe y navegación desde Actions. No marcar validación como PASS hasta leer sus resultados.

- Commit de activación CI: a05c7a46a16ef92c830b50f29e6403ee5d6f8dbb (comentario explícito del contrato `imageSequences`; push diseñado para activar QA visual). Pendiente resultado Actions.


## Archivo adicional de checkpoint — 2026-12-03

Se traslada el registro más antiguo para conservar 30 registros recientes. Contenido íntegro:

### MAN-CP-MAN-IMG-HORIZONTAL-GROUPS-002-ACCESSIBLE-LABELS
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30. Commit padre: c1cd9d7eb3fa06c334d2e9162113a1b23dcee69f.
- QA run 47166943252: responsive 67/67 PASS; navegación/teclado 115/115 PASS; GitHub Pages SUCCESS.
- Axe-core: 10 violaciones moderadas `landmark-unique` en M2, M3, M4, M5 y M7 (dos viewports por módulo), por reutilizar el mismo `aria-label` en varias regiones `.image-sequence`. Sin hallazgos críticos/serios. Los casos `incomplete` de contraste se conservan para revisión manual.
- Cambio: `image-layout.js` genera nombres accesibles descriptivos y únicos por grupo, usando el acordeón/encabezado contextual y un consecutivo por página. QA responsive verifica que los nombres existan y no se repitan.
- Próximo: ejecutar de nuevo axe, responsive y navegación; inspeccionar capturas e incomplete. No cerrar hasta axe sin violaciones y Pages SUCCESS. main intacta.

- Ajuste de revisión estática: se corrige el escape de la expresión regular usada para normalizar el texto de contexto de los `aria-label`; debe colapsar espacios en blanco reales (`/\s+/g`). La validación automatizada queda pendiente.

## MAN-CP-CHECKPOINT-ARCHIVE-2026-12-05 — traslado de 224 registros
- Fecha: 2026-12-05.
- Delimita el histórico previo del lote de 224 registros trasladados desde checkpoint.md.
- Backups de origen: checkpoint 26a85923c77e975b0e8d747209a2c0544727c4a2; histórico 3dca831eaad5c36f50a73e66b938e7bf9fa934a5.
- Registros de trabajo históricos: 938; este marcador suma un encabezado independiente.

Se trasladan 224 registros antiguos desde checkpoint.md al histórico, manteniendo el orden original. Se conservaron los 29 registros más recientes en el checkpoint activo y se añadirá allí el registro de esta operación. Se eliminaron únicamente bloques de registro exactamente duplicados; no se eliminaron actualizaciones distintas que comparten el mismo identificador de tarea.

### Notas previas del checkpoint activo

### Activación QA — nombres accesibles únicos
- El commit de corrección `897cdbe00b2bf0e704af90efba37e9d5e26ec356` añade nombres contextuales únicos para regiones `.image-sequence`; `6228209917e5c84649ec90e18c1f178b8b250603` corrige el normalizador de espacios.
- Se prepara un push en el script de QA para activar las suites Chromium, navegación y axe sobre esos cambios. Esperar resultados del run nuevo y revisar capturas/incomplete.

- Commit de activación axe/Chromium: 47b04a7eb37803d4ed594a0ec79643851196ddb4.


### Corrección de sintaxis QA
- Run 47167812392: responsive falló antes de ejecutar pruebas por un `\\n` literal insertado al añadir un comentario dentro del `page.evaluate`; Node 22 reportó `SyntaxError: await is only valid in async functions` en la siguiente línea.
- Se corrige el separador comentario/return para restaurar la estructura del callback; no cambia el cálculo ni los criterios.
- Repetir las tres suites y verificar el resultado de axe y las capturas.

- Commit de corrección sintáctica QA: 9a65e2e5fe2485744d9d5d974bd147f5a53785a6.

### Registros trasladados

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


## MAN-CP-CHECKPOINT-ARCHIVE-2026-12-05 — registros anteriores a MAN-UX-DASHCAM-ALT-016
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


## MAN-CP-CHECKPOINT-ARCHIVE-2026-12-05 — registros anteriores a la reauditoría visual de grupos
## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — inicio lote 10, Parte I / unidades obsoletas (2026-12-05)
- HEAD auditado: a6e78b40a311dec379b512660ae2dff0f10a0132; rama redesign/manual-ux-2026-11-30; main protegida en 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 y fuera del alcance.
- Normas de desarrollo y repositorio revisadas; README real del proyecto es README.txt (no existe README.md).
- Fuente: documentos/fuentes/Manual Borrador_parte I.docx, Parte I §II.1.1–1.2. Destino: M2 «Unidades Descontinuadas».
- Hallazgo: falta el protocolo de reporte a Central de Monitoreo y superior y reemplazo de unidad descontinuada ante fallas de comunicación, reinicios constantes o daños físicos.
- M1/M2 fueron cotejados para evitar duplicar presaberes, glosario, consulta de ubicación, modelos, funciones y pines. La expresión fuente «Pooling» se conserva como ambigua, sin reinterpretación.
- Backup exacto M2 previo a edición: blob 114b1b08eaabbf52754737103224598bab58ec37, coincide con SHA de M2 en HEAD.
- Auditoría y plan lote 10 creados. Producción sin cambios en el commit de inicio.
- Próximo paso: implementar el único párrafo faltante en M2, comparar backup, Code Review y ejecutar QA completo.


## MAN-CP-CHECKPOINT-ARCHIVE-2026-12-05 — registros anteriores a MAN-IMG-GROUP-ORDER-004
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


## MAN-CP-CHECKPOINT-ARCHIVE-2026-12-05 — registro anterior a MAN-UX-011
## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — inicio lote 11, Parte II / funciones eléctricas M3 (2026-12-05)
- HEAD auditado: c37185db57c9ca62871eca17ce41908f11708ecf; rama redesign/manual-ux-2026-11-30; main permanece protegida.
- Fuente: Parte II §7–8 y láminas 27–28. Destino: M3 «VI. Aspectos y funcionalidades».
- Hallazgo: las ilustraciones ya están presentes, pero falta la instrucción de comunicar anomalías de funciones eléctricas al cliente, superior o encargado y registrarlas en la OT.
- Backup M3 previo a edición: 31a34c1272da78ceb85c32c813a76628cc1856f4, coincide con M3 en HEAD auditado (SHA 31a34c1272da78ceb85c32c813a76628cc1856f4).
- Auditoría y plan lote 11 creados. No hay cambios de producción en el commit de inicio.
- Próximo: insertar un párrafo acotado, comparar backup, Code Review y ejecutar QA automatizado completo.


## MAN-CP-CHECKPOINT-ARCHIVE-2026-12-05 — registro anterior a MAN-UX-012
## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — implementación lote 11 M3 (2026-12-05)
- Commit de auditoría/inicio: 5965466d42f977f2645b0ebcc77f7666b5f0d4f0.
- Backup exacto M3 previo: 31a34c1272da78ceb85c32c813a76628cc1856f4.
- Se añade un solo párrafo en «VI. Aspectos y funcionalidades» indicando revisar las funciones disponibles, comunicar anomalías al cliente/superior/encargado y registrarlas en la OT.
- No se modifican imágenes, listas de funciones, otros apartados, CSS ni scripts.
- Estado: implementación preparada; comparación post-cambio, Code Review y QA pendientes.


## MAN-CP-CHECKPOINT-ARCHIVE-2026-12-05 — registros trasladados para iniciar MAN-UX-CSS-103
## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — inicio lote 12, Parte III / distribución de arnés M4 (2026-12-05)
- HEAD auditado: fc28b9825fc237d86633e3ac636871aadf215ead; rama redesign/manual-ux-2026-11-30; main protegida e intacta.
- Fuente: Parte III §2.2–2.3. Destino: M4, tendido/distribución del arnés.
- Hallazgo: falta la nota de planificación para evitar concentrar unidad GPS, alimentación, conexiones, relé y botón de pánico en un único punto.
- Backup exacto M4: 384074acaf23c57fd5f9e322203ec141c1005c9f, coincide con SHA auditado 384074acaf23c57fd5f9e322203ec141c1005c9f.
- Auditoría y plan de lote 12 creados; no hay cambios productivos en el commit de inicio.
- Próximo: implementar una nota breve sin instrucciones de ocultamiento encubierto ni ubicaciones concretas; comparar backup, Code Review y QA.


## MAN-CP-CHECKPOINT-ARCHIVE-2026-12-05 — registro anterior al cierre MAN-UX-CSS-103
## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — cierre lote 11 M3 (2026-12-05)
- Commit funcional probado: fc28b9825fc237d86633e3ac636871aadf215ead; HEAD documental posterior: 8d19ac4842473441254fcbdce17bf28eb05f76a6.
- Backup M3: 31a34c1272da78ceb85c32c813a76628cc1856f4. Comparación: 1 inserción, 0 eliminaciones. Code Review favorable.
- HTML5 run 47465902325 SUCCESS: 154 informativos, 0 errores/0 warnings; CSS 0 errores.
- Responsive run 47465902294 SUCCESS: 136 ejecuciones, 0 incidencias. Navegación/teclado 200/200 PASS. Axe 26 escaneos, 0 violaciones/0 críticas-serias; REVIEW por incomplete.
- Pages run 47465902155 SUCCESS.
- Lote 11 COMPLETADO. main protegida e intacta.
- Lote 12 ya iniciado: Parte III §2.2–2.3, M4 distribución del arnés; backup exacto M4 384074acaf23c57fd5f9e322203ec141c1005c9f; auditoría/plan en commit 8d19ac4.


## MAN-CP-CHECKPOINT-ARCHIVE-2026-12-05 — registro previo a MAN-UX-JS-104
## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — implementación lote 12 M4 (2026-12-05)
- Commit de auditoría/inicio: 8d19ac4842473441254fcbdce17bf28eb05f76a6.
- Backup exacto M4 previo: 384074acaf23c57fd5f9e322203ec141c1005c9f.
- Se añade una nota en «Distribución, tendido y protección del cableado» para evitar concentrar unidad GPS, puntos de alimentación, conexiones, relé y botón de pánico en una sola zona o detrás de un mismo panel.
- El texto no especifica ubicaciones concretas ni instrucciones de ocultamiento; condiciona la distribución al diseño del vehículo y al mantenimiento.
- Estado: implementación preparada; comparación post-cambio, Code Review y QA pendientes.


## MAN-CP-CHECKPOINT-ARCHIVE-2026-12-05 — registro previo a corrección ESLint
## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — cierre lote 12 M4 (2026-12-05)
- HEAD validado de implementación: `76a2794f8eb59c0cde4857be346121228395492b`; rama `redesign/manual-ux-2026-11-30`.
- Backup exacto M4 previo: `384074acaf23c57fd5f9e322203ec141c1005c9f`; SHA final M4: `8d7e203433fe7ce2d42fe3e2d50f6b3676fb2346`.
- Comparación: una inserción, cero eliminaciones. Code Review favorable.
- QA run HTML5 `47466752395`: 154 informativos, 0 errores/0 warnings; CSS tinycss2 0 errores.
- QA run Chromium `47466752465`: responsive 136/136 PASS; navegación/teclado 200/200 PASS; axe 26 escaneos, 0 violaciones/0 críticas-serias, REVIEW por incomplete.
- Artefactos grandes no descargados; se revisaron logs y metadatos para limitar RAM. No se ejecutó Pages en este commit. Beta física y lector de pantalla siguen pendientes.
- Lote 12 COMPLETADO para implementación, comparación, Code Review y QA automatizado.
- Próximo: cotejo textual de bloques no auditados de Partes I–IV, sin repetir auditorías cerradas ni inferir procedimientos no respaldados.


## MAN-CP-CHECKPOINT-ARCHIVE-2026-12-05 — registro previo al cierre MAN-UX-JS-104
## MAN-CP-MAN-DEV-RESOURCE-EFFICIENCY-001 — norma de uso eficiente de memoria (2026-12-05)
- Se añade una sección a `Normas_repositorio.md` con límites operativos para lecturas, descargas, concurrencia, procesamiento de artefactos y presentación de resultados.
- Se mantiene como requisito que ninguna prueba se omita y que no se alteren workflows/artefactos sin auditoría previa.


## MAN-CP-CHECKPOINT-ARCHIVE-2026-12-05 — registro previo a MAN-UX-A11Y-105
## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — inicio lote 13 M2 (2026-12-05)
- HEAD de inicio: `3bca3c76f50824840919a921fd4bec7e644f90bc`; rama `redesign/manual-ux-2026-11-30`; `main` permanece fuera del alcance.
- Fuente: Parte IV §5.5, ubicaciones del botón de pánico. Destino: M2 §2.3.1.
- Hallazgo: M2 solo presenta «debajo del volante»; faltan tres alternativas de la fuente (tapa/panel desmontable, base/lateral del asiento, consola central/apoyabrazos).
- Auditoría y plan creados en este commit. Sin cambios productivos.
- Próximo: crear backup exacto de M2, insertar solo las tres alternativas y ejecutar comparación, Code Review y QA.


## MAN-CP-CHECKPOINT-ARCHIVE-2026-12-05 — registro previo a corrección de sintaxis del resumen axe
## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — resultado lote 13, Parte IV §5.5 (2026-12-05)
- La lectura ampliada de M2 §2.3.1 (líneas 292–344) confirmó las cuatro ubicaciones de botón de pánico ya descritas por Parte IV §5.5.
- El hallazgo inicial fue un falso positivo por inspección parcial de dos listas separadas por imágenes. No se modificó producción, no se creó backup ni se ejecutaron pruebas de implementación.
- Lote 13 cerrado como CONTENIDO YA CUBIERTO. Continuar cotejo de otros bloques no auditados de Partes I–IV.


## MAN-CP-CHECKPOINT-ARCHIVE-2026-12-05 — registro previo al cierre MAN-UX-A11Y-105
## MAN-CP-MAN-ELECTRICAL-CONTENT-102 — inicio lote 14 M4 (2026-12-05)
- HEAD de inicio: `7580d0af7f35c86013b177b25a753b4a42a254b3`; rama `redesign/manual-ux-2026-11-30`; `main` fuera del alcance.
- Fuente: Parte III §2.5 «Elección de Cables y Terminales». Destino: M4 4.1.
- Hallazgo: falta el criterio general de dimensionamiento del calibre según corriente y aislamiento adecuado. M4 4.3 y M5 ya cubren compatibilidad de terminal/herramienta.
- Los calibres 16/22 y color café de la fuente no se universalizan sin datos técnicos de carga, longitud, aislamiento y variante.
- Auditoría y plan creados en este commit; sin cambios productivos.
- Próximo: crear backup exacto M4, insertar párrafo general y ejecutar comparación, Code Review y QA.


# Archivo de checkpoint — registros anteriores trasladados el 2026-12-05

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




## MAN-CP-CHECKPOINT-ARCHIVE-2026-12-05-MEDIA-RECONCILIATION
## Estado actual — 2026-12-05
- Repositorio: infogpstech/Manual.
- Rama de trabajo: redesign/manual-ux-2026-11-30. Rama protegida main sin modificaciones.
- Último HEAD verificado: `e8e5e15de9d8fd07cfe538b6a4f6c79411fac5d5`; `main` permanece en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`. Prioridad vigente: implementar el contenido Word/PDF pendiente; pruebas locales limitadas a mockups e inspección manual, sin depender de GitHub Actions. Lote 17 M4 §4.5 micrófono implementado; Beta M11 mantiene aceptación manual pendiente.
- MAN-UX-ACCORDION-AUTONEXT-001 completado; autoavance, navegación 213/213, responsive 136/136 y axe sin violaciones críticas/serias.
- MAN-ELECTRICAL-CONTENT-102: migración documental general segura de Partes I–VII completada; las integraciones selectivas posteriores añaden medios y aclaraciones sin publicar procedimientos universales dependientes de modelo.
- Pruebas Beta físicas y validaciones con dispositivos reales siguen pendientes; no se declaran como ejecutadas por CI.
- Retención normativa: máximo 30 registros recientes en este archivo; registros anteriores preservados en checkpoint_historico.md.
- Estrategia de trabajo: priorizar implementación y trazabilidad de brechas reales de Word/PDF; pruebas locales solo con mockups e inspección manual focalizada. No esperar GitHub Actions. Lote 17: M4 §4.5, micrófono coordinado solo con titular/contratante; no divulgar el servicio a terceros ajenos al contrato. Estrategia RAM: leer rangos concretos, evitar artefactos grandes y eliminar temporales.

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


## MAN-CP-CHECKPOINT-ROLLING-2026-12-05 — compactación y archivo
- Fecha: 2026-12-05. Rama: redesign/manual-ux-2026-11-30. Commit padre: d3609a906d09e975835c2ef27e83caf80c980499.
- Backups exactos previos: checkpoint.md 26a85923c77e975b0e8d747209a2c0544727c4a2; checkpoint_historico.md 3dca831eaad5c36f50a73e66b938e7bf9fa934a5.
- Conteo previo: 254 registros activos y 716 históricos. Se detectó 1 bloque exactamente duplicado en el checkpoint y 2 en el histórico; se conserva una sola copia de cada bloque idéntico. Repeticiones de MAN-CP con contenido diferente son actualizaciones distintas y se preservan.
- Resultado: 253 registros activos únicos; se trasladan los 224 más antiguos y se conservan los 29 más recientes. Se añade este registro: checkpoint activo queda en 30 registros.
- Histórico: 938 registros de trabajo (714 previos únicos + 224 trasladados) más 1 marcador de archivo = 939 encabezados; cero bloques exactamente duplicados con el checkpoint activo.
- No se descarta contenido: todo registro trasladado queda preservado en checkpoint_historico.md. La retención de 30 cumple Normas_repositorio.md.
- Próximo: auditoría editorial/visual M1–M12 conforme al plan; conservar Beta físico como pendiente hasta validación real.


## MAN-CP-MAN-UX-EDITORIAL-MOCKUPS-001 — inicio de auditoría editorial
- Fecha: 2026-12-05. Rama: redesign/manual-ux-2026-11-30. Commit padre: 5c5b9fd0cedb3396b06c103799db752cf4bfae0b.
- Fase previa MAN-UX-ACCORDION-AUTONEXT-001 completada con navegación 213/213, responsive 136/136 y axe 0 violaciones.
- Auditoría estructural M1–M12: 12 H1; 55 H2; 93 H3; 22 H4; 154 imágenes; 11 tablas; 99 listas; 64 acordeones emparejados.
- CSS base existente: paleta neutral y tipografía system-ui, layout lateral responsivo, paneles/accordions, warning-box, control-table, img-container, image-sequence, inspection-image-pair, procedure-steps, source-image-figure y table-scroll.
- Hallazgo: el sistema base es consistente, pero los módulos varían en jerarquía y componentes editoriales especializados; no forzar conteos idénticos ni modificar contenido técnico. Crear primero un prototipo de referencia reutilizando CSS y componentes existentes.
- Próximo: crear Mockup_Editorial_M1-M12.html autocontenido en documentos/gestion/mockups, probar 390/768/1366, teclado, ARIA y overflow; no tocar HTML de producción hasta validar el patrón.


## MAN-CP-MAN-UX-EDITORIAL-MOCKUPS-001 — prototipo creado; QA pendiente
- Fecha: 2026-12-05. Rama: redesign/manual-ux-2026-11-30. Commit padre: 8fe465f95d0efab5a9c0231826e1b7f4f7b68748.
- Prototipo creado: documentos/gestion/mockups/Mockup_Editorial_M1-M12.html. Reutiliza assets/css/style.css y assets/js/main.js; no carga navegación.js ni modifica módulos de producción.
- Componentes: introducción, acordeones, warning-box, pasos con medios, tabla accesible, figura con pie y secuencia horizontal; placeholders locales, sin recursos externos.
- QA ampliado: accessibility-manual.cjs incluye el prototipo; navigation-manual.cjs prueba 390/768/1366, overflow interno, recursos locales, autoavance y teclado; qa-html5-manual.yml valida el HTML.
- Backups: accessibility-manual.cjs 30eefa89f0c96fd86cd3dca515efcfdf0104658f; navigation-manual.cjs 16575dedbcba958de622195913b01f3a254f74bc; qa-html5-manual.yml 19fef7ba001d7b944bce1ba67bd7984e2e4bb881; checkpoint  cf582dcc5556a352f3a40d8837289536211d6390; histórico e1e15e30836433520948ef3f6893cb16468f55f6.
- Próximo: ejecutar las tres suites y corregir hallazgos antes de integrar patrones en producción.


## MAN-CP-MAN-UX-EDITORIAL-MOCKUPS-001 — ajuste del escenario de autoavance
- Fecha: 2026-12-05. Rama: redesign/manual-ux-2026-11-30. Commit padre: 7106e7ccbf6c29c3c14cb443f3dc00a1df692e3a.
- QA run 47488083915: HTML5 SUCCESS (154 informativos, 0 errores; JS syntax PASS; CSS 0 errores). Navegación falló en el autoavance del mockup, timeout en el waitForFunction del segundo panel.
- Ajuste de QA: el primer panel está abierto por defecto; la prueba ahora lo cierra y vuelve a abrir manualmente para armar el acordeón activo, y después desplaza hasta el umbral. Esto elimina ambigüedad entre estado visual inicial y activación por usuario.
- No se modifica main.js ni el comportamiento de producción. Backup navigation-manual.cjs: 8708df6e59b82e54d4907cce875480f1312f44b4; nuevo blob: b2bae5dbbfdd9b0de43227aaa593a3e87124db56.
- Próximo: repetir navegación, axe y responsive; confirmar si el problema estaba en el escenario o en la lógica compartida.


## MAN-CP-MAN-UX-EDITORIAL-MOCKUPS-001 — cierre QA y continuidad
- Fecha: 2026-12-05. Rama: redesign/manual-ux-2026-11-30. Commit padre: f629c8c9798a3fc1bd7dd3380b8fb2b54176e583.
- QA run 47488536686 SUCCESS: navegación/teclado 230/230; responsive 136/136, 0 incidencias; axe 28 escaneos, 0 violaciones y 0 críticas/serias. Nu HTML Checker run 47488083869: 0 errores; JS syntax PASS; CSS 0 errores.
- Comparación M1/M3/M8/M12 realizada. Auditoría M1–M12: cero imágenes sin atributo alt; tablas existentes dentro de regiones accesibles. 32 figuras sin figcaption (M3 4, M12 28) tienen alt descriptivo; no se añadieron pies redundantes.
- Sin cambios en módulos de producción. Prototipo editorial queda COMPLETADO en alcance automatizado. Beta manual y lector de pantalla siguen pendientes globales.
- Siguiente: MAN-UX-CONSOLE-101 — validar instrumentación de errores de consola, revisar artefacto y ejecutar suites.


## MAN-CP-MAN-UX-CONSOLE-101 — instrumentación completa; QA pendiente
- Fecha: 2026-12-05. Rama: redesign/manual-ux-2026-11-30. Commit padre: 062aa92478446bcbb3d669747625b1aedca4d3b5.
- Se detectó una omisión en el primer cambio: el listener del recorrido productivo M1–M12 aún solo guardaba texto. Se corrige para que todos los listeners del harness capturen tipo, texto, URL, línea y columna disponibles.
- Cobertura: mockups M1–M10, M5 específico, páginas productivas M1–M12, presentaciones y embeds M7. El reporte JSON/Markdown muestra origen local/externo-otro/sin ubicación sin inferir cuando no hay URL.
- Se añade control de consistencia entre mensajes legibles y detalles; no se suprimen errores ni se altera el criterio de bloqueo. Sin cambios productivos.
- Backup scripts/qa/visual-manual.cjs: 94378a487cf0d1276518d47830455f197d0659a8. Blob corregido: da877eb9152b07b767d2f25d2622b02a53797199.
- Próximo: ejecutar CI responsive, navegación y axe; inspeccionar artefacto y confirmar procedencia del mensaje compute-pressure.


## MAN-CP-CONTINUIDAD-MANUAL-2026-12-05 — cierre de consola y avance de contenido
- Fecha: 2026-12-05. Rama: redesign/manual-ux-2026-11-30. Commit padre: 58a270aae6926ace73c8bc198c134940bb967b47.
- Run 47518416195: navegación 230/230 PASS; axe 28 escaneos, 0 violaciones/0 críticas-serias. Responsive terminó con ReferenceError en M7 porque consoleErrors/consoleErrorDetails no estaban declarados en el bloque especial de embeds.
- Corregido: arreglos declarados y listener `location()` conectado para M7. Backup `scripts/qa/visual-manual.cjs`: da877eb9152b07b767d2f25d2622b02a53797199. Blob corregido: 2781b985cc6b0502ff0312c9c5774778d3b69d73.
- Artifact visual de 243,781,426 bytes no descargado; logs identificaron la causa. Se evita cargar un ZIP de 243 MB en el contexto.
- Run 47519066150 SUCCESS: responsive 136 ejecuciones/0 incidencias; navegación 230/230; axe 28 escaneos/0 violaciones/0 críticas-serias. Corregido ReferenceError de M7. Artifact visual 243,878,393 bytes conservado en Actions y no descargado para proteger memoria.
- Paso siguiente: añadir resumen compacto consoleDiagnostics al stdout CI y repetir workflow para verificar procedencia/origen; no atribuir compute-pressure sin esa evidencia.
- Cierre confirmado con run 47520500769: responsive 136/136 sin incidencias; navegación 230/230; axe 28 escaneos, 0 violaciones/0 críticas-serias. El único error de M7/768 procede de `youtube-nocookie.com/.../base.js`, línea 5163, columna 0: reproductor externo, no código local. MAN-UX-CONSOLE-101 cerrada; no se descargó artefacto de ~244 MB.
- Nueva norma registrada: priorizar inspección directa y mockups visuales; ejecutar QA automatizado selectivo/proporcional y evitar suites completas repetidas sin cambios relevantes, sin degradar cobertura ni calidad.
- Próximo: MAN-ELECTRICAL-CONTENT-102, cotejo de Partes V–VII y medios, evitando duplicar lotes 4, 6, 8 y 9.

- Continuidad iniciada: MAN-ELECTRICAL-CONTENT-102, lote 16, cotejo final Partes V–VII. Se reconciliaron lotes 4/6/8/9 y auditorías previas; se detectó y corrigió la omisión de comprobación general de indicadores LED en M4 §4.4.2, condicionada a la documentación del modelo/servicio. Requisitos fotográficos específicos por servicio quedan pendientes de cotejo operativo.



## Cierre de adenda fotográfica — validación puntual (2026-12-05)
- Run HTML5 `47522222484`, commit `53c1195183bddbd61fa5a035e60410cc669365e4`: Nu HTML Checker exit 0; 154 mensajes informativos, 0 errores y 0 warnings. CSS tinycss2: 0 errores.
- El job `html5-conformance` terminó SUCCESS. El alcance del validador incluyó index, M1–M12 y el mockup editorial.
- No se ejecutó una suite responsive/axe adicional para esta modificación exclusivamente textual. El workflow visual iniciado por el push no se usa como criterio de aceptación de esta adenda.
- Lote 16 queda COMPLETADO en su alcance documental y de validación HTML5; quedan aparte las pruebas físicas/Beta y las validaciones OEM de medios excluidos.
- Integridad del árbol: el commit intermedio `429b5b6` se creó con una base de árbol incorrecta y generó una instantánea incompleta. Se restauró inmediatamente con `53c1195`, usando el árbol completo de su padre. La comparación entre `7dc4b80` y `53c1195` confirma únicamente seis archivos modificados; todos los demás archivos del repositorio están presentes. La rama `main` no fue modificada.

- MAN-SOURCE-EXTRACT-IDEMPOTENCE-004: run 47522222504 extrajo texto/medios con 0 errores (645 registros), pero el paso ST-907 falló por buscar una figura antigua de M11. Se corrigió el integrador para conservar la figura vigente y se extendió `[parity-only]` a ST-907/Dashcam/motocicletas. Validado en run 47522657129 SUCCESS: py_compile/self-test PASS; extracción, mapeo e inventario 645 filas/0 errores; paridad 35 bloques; integradores productivos SKIPPED en [parity-only]. Sin cambios productivos ni commits automáticos.

- MAN-ELECTRICAL-CONTENT-102: cierre global para migración documental general segura. Partes I–IV (lotes 1–15) y V–VII (lote 16 + adenda fotográfica) completados. QA run 47522222483: responsive 136/136 sin incidencias, navegación 230/230, axe 28 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete); HTML5 run 47522222484: 154 info/0 errores/0 warnings, CSS 0; Pages 47522221647 SUCCESS. Artefacto visual ~245 MB no descargado. OEM/licencias de medios y Beta física/lector de pantalla permanecen independientes.

- Beta manual actualizado con comprobaciones M4 §4.4.2, §4.4.6 y §4.4.7: LED según modelo/servicio, canal autorizado para evidencias y separación de listas Tracklink/ControlCar; verificación explícita de que no se publiquen identificadores ni ubicaciones sensibles.



## MAN-CP-MAN-UX-DASHCAM-ALT-016 — inicio de corrección de textos alternativos M12 (2026-12-05)
- HEAD de inicio: `76486046a53bcaee136f020ca1d81ee898e95557`; commit documental de inicio: `f68d20688aec8abd990f049a127d7e30e42780f0`; rama `redesign/manual-ux-2026-11-30`; base protegida `main` sin modificaciones.
- Se recuperó la observación pendiente de la auditoría MAN-UX-DASHCAM-AI-010 sobre alts genéricos de M12. Inspección visual individual de siete assets publicados y cotejo con sus contextos HTML.
- M12 blob previo exacto: `ca4d3f54a7c9c7bfc68d62d8b1e3b081f00bb504`. Assets y blobs registrados en `Auditoria_MAN-UX-DASHCAM-ALT-016.md`.
- **Implementación aplicada:** se reemplazaron exclusivamente los siete atributos `alt` por descripciones visuales específicas de accesorios, unidad/cables, cámaras opcionales, esquema de habitáculo, caja de fusibles, camión y formulario.
- Comparación normalizada del HTML contra el respaldo: PASS; al normalizar los valores `alt`, ambos archivos son idénticos. No cambian rutas, bytes de assets, texto técnico, orden, estructura, estilos ni IDs.
- **QA y Code Review:** pendientes; el formulario conserva sus bytes y los datos visibles no se reproducen en el alt. Sigue pendiente confirmar si sus valores son ficticios; anonimización fuera del alcance.
- Próximo: validar HTML5/atributos y realizar Code Review; después actualizar cierre y continuar la siguiente tarea editorial prioritaria.


## MAN-CP-MAN-UX-DASHCAM-ALT-016 — QA parcial y continuidad (2026-12-05)
- Commit de implementación: `bbf4f49c6fd76f45a8f4785f8872612f71ba7404`; módulo M12 blob `cc86bef92d66350584dc2773e73c80df85420d81`.
- Code Review interno favorable: siete descripciones concisas y visualmente respaldadas; no se reproducen valores del formulario ni se infieren funciones eléctricas.
- HTML5 run `47523880589` SUCCESS: Nu HTML Checker exit 0, 154 mensajes informativos, 0 errores y 0 warnings; JS syntax PASS; CSS tinycss2 0 errores.
- Navegación/teclado run `47523880703`: 230/230 PASS. axe-core: 28 escaneos, 0 violaciones y 0 hallazgos críticos/serios; estado REVIEW por comprobaciones incompletas.
- Pages run `47523880259` SUCCESS (build/deploy).
- Responsive Chromium run `47523880703` SUCCESS: 136 ejecuciones, 0 incidencias. MAN-UX-DASHCAM-ALT-016 queda COMPLETADA en su alcance automatizado.
- Los siete assets mantienen sus SHA originales; diff normalizado confirma solo siete atributos alt. Datos de formulario con apariencia personal/vehicular quedan pendientes de confirmar como ficticios o anonimizar por tarea independiente.
- Cierre MAN-UX-DASHCAM-ALT-016: HTML5, JS/CSS, navegación 230/230, responsive 136/136, axe 28 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete) y Pages SUCCESS. Beta física/lector de pantalla y confirmación de anonimización del formulario siguen como seguimientos independientes.
- MAN-IMG-GROUP-ORDER-004: implementación aplicada en commit `25df091a59d48c18541ad0cc6c5886837009a4c1`; HTML5 run `47524748899` SUCCESS; Chromium run `47524748894` en ejecución.



## MAN-CP-MAN-IMG-GROUPS-AUDIT-003 — cierre de revisión visual de grupos (2026-12-05)
- HEAD de revisión: `25df091a59d48c18541ad0cc6c5886837009a4c1`; commit de registro: `8da307812e7e4acce9855a368a7db2f08adce5d3`.
- `assets/js/image-layout.js` crea dinámicamente `.image-sequence` a partir de `.img-container` consecutivos dentro de `.text-block` y `.panel`; añade región accesible, nombre contextual, foco y hint móvil.
- Revisión visual de M2/M3/M4/M5/M7 completada; M1/M6/M8/M9/M10/M11 no contienen secuencias adyacentes de este tipo.
- M2 cuatro grupos coherentes; el orden invertido de IMAGEN 1/2 y 3 se corrigió en MAN-IMG-GROUP-ORDER-004.
- M3 tres secuencias coherentes: materiales 1–3; collages de funciones 14/15; interior 16–19. El grupo 14/15 mide 924 px frente a 914 px disponibles (10 px de scroll interno); visualmente los collages son complementarios y el texto sigue legible, por lo que se conserva altura 260 px. El par exterior 21/22 usa wrapper propio y cabe en escritorio; el scroll móvil es intencional.
- M4 cuatro grupos coherentes; M5 siete grupos coherentes; M7 tres grupos coherentes. No se detecta otra inversión de orden que justifique cambios. No se modifica CSS/JS.
- **QA del commit M2:** HTML5 SUCCESS; responsive 136/136 sin incidencias; navegación 230/230; axe 28 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete); Pages SUCCESS.
- **Estado:** COMPLETADA para revisión manual y QA disponible.

## MAN-CP-MAN-IMG-GROUP-ORDER-004 — cierre de corrección de orden de figuras M2 (2026-12-05)
- Commit de implementación: `25df091a59d48c18541ad0cc6c5886837009a4c1`; commit de registro: `8da307812e7e4acce9855a368a7db2f08adce5d3`; rama `redesign/manual-ux-2026-11-30`; `main` sin cambios.
- Backup M2 exacto: `f26444e986c28532dacdcf0010fe2d1fd0aee89d`.
- **Implementación:** en M2 §Serie GV300, orden corregido a `_5.png` (IMAGEN 1/2) → `_6.png` (IMAGEN 3), conforme al DOCX fuente.
- **Diff:** al retirar ambos bloques, el resto de M2 es idéntico; los 18 src y alt se conservan; solo cambia la posición de los dos contenedores.
- **Code Review:** favorable; orden comprobado contra el texto fuente y rótulos visibles.
- **QA:** HTML5 run `47524748899` SUCCESS; responsive run `47524748894` SUCCESS (136 ejecuciones, 0 incidencias); navegación/teclado 230/230 PASS; axe 28 escaneos, 0 violaciones/0 críticas-serias (REVIEW por incomplete); Pages run `47524748851` SUCCESS.
- **Estado:** COMPLETADA para implementación, revisión y QA automatizado.


## MAN-CP-MAN-UX-011 — cierre visual y transferencia a Beta (2026-12-05)
- Commit CSS: `3db59fae5f5de79bc38a9d251189adcbfa6272da`; commit de cierre documental: `3bb0e43d20608dcad064079306870f5d32050c42`.
- Capturas finales artifact `qa-navigation-manual-207.zip`, ID `15935029682`: 360/768/1366 muestran el título en dos líneas centradas.
- HTML5/CSS SUCCESS; navegación 230/230; responsive 136/136, 0 incidencias; axe 28 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete); Pages SUCCESS.
- MAN-UX-010/011 cerradas para implementación y QA automatizado. Prueba física y lector de pantalla quedan en Beta.
- `Pruebas_Beta_Manual.md` actualizada con comprobación específica de portada y orden de figuras M2.


## MAN-CP-MAN-UX-012 — completar matriz responsive de ocho anchos (2026-12-05)
- HEAD de inicio: `4ff2913d889250c56802da7136e863bfcb94c708`; rama `redesign/manual-ux-2026-11-30`; `main` protegida.
- QA actual de M1–M12: responsive 136/136 PASS (run `47526513791`), con siete anchos productivos `[320,375,390,768,851,1280,1366]`.
- La matriz de `MAN-UX-012` requiere `[320,360,390,430,768,850,1024,1440]`; se autoriza sustituir la lista por los ocho anchos requeridos; aumenta la cobertura productiva de 84 a 96 ejecuciones y el total de 136 a 148 (+12).
- Backup exacto de `scripts/qa/visual-manual.cjs`: blob `4d688ddb549ef42890f671980ce3af92d99b79e7`.
- Alcance: cambiar solo `PRODUCTION_WIDTHS` y los dos checks que consideran 1366 como escritorio para que usen 1440. No modificar VIEWPORTS de mockups, presentaciones ni embeds.
- **Implementación aplicada:** `PRODUCTION_WIDTHS` actualizado a `[320,360,390,430,768,850,1024,1440]`; los dos checks de hint desktop pasan a 1440. No se modifica VIEWPORTS de mockups, presentaciones ni embeds.
- Comparación contra backup `4d688ddb549ef42890f671980ce3af92d99b79e7`: PASS; diff limitado a la lista y dos comparaciones desktop.
- **QA:** pendiente; total esperado 148 ejecuciones.## MAN-CP-MAN-UX-CSS-103 — auditoría de validación CSS formal (2026-12-05)
- HEAD de inicio: `649afd04ed4a73a516e20a10e3442768b0e935af`; rama `redesign/manual-ux-2026-11-30`; base protegida `main` sin modificaciones.
- Tarea: MAN-UX-CSS-103, cerrar brecha de validación CSS en UX013-B sin reformatar ni alterar estilos productivos.
- Auditoría: `assets/css/style.css` (blob `68ce91ef7a76ef094f92082922e594f37addf151`, 24,341 bytes/372 líneas) es la única hoja de estilos en `assets/css/`. El workflow `qa-html5-manual.yml` solo usa tinycss2 para parseo sintáctico; no ejecuta reglas semánticas CSS.
- Respaldo exacto del workflow: `d041a1f1f4fbf8f9e9847498d77a9b408c266265`. No se modifica producción en esta fase.
- Alcance propuesto: integrar validación Stylelint acotada a errores objetivos (propiedades, at-rules, media features, pseudo-selectors, funciones/unidades desconocidas, hex inválidos y declaraciones duplicadas), sin reglas de formato, orden o estilo.
- Próximo: crear config QA aislada y workflow; ejecutar CI; corregir únicamente defectos reales y estrictamente necesarios; actualizar UX013 y Beta según resultados.


## MAN-CP-MAN-UX-CSS-103-R1 — corregir captura del reporte Stylelint (2026-12-05)
- Commit de integración inicial: `335b5d63e79c20fa215574f55ff73273ff3dd29e`; workflow run `47540704965`, job `145738096227`.
- Stylelint se ejecutó contra `assets/css/style.css`, pero la salida JSON llegó por stderr mientras el workflow solo redirigía stdout. El parser intentó leer archivo vacío y falló.
- Defecto adicional: después del fallo del parser se ejecutó `exit $code` con el código 0 de Stylelint, ocultando el fallo de procesamiento. El job quedó SUCCESS sin interpretar el resultado.
- Evidencia: logs muestran JSON válido de Stylelint con `errored=false` y `warnings=[]`, pero parser JSON lanzó `JSONDecodeError`. No se certifica aún el resultado.
- Respaldo workflow: blob `b551ad2c011621a854636914a8020220dccdbcbf`; config: `a0563fda83462f8d862db655f7523fbd4cbc057d`.
- Próximo: capturar stdout y stderr por separado, seleccionar JSON válido, fallar si no se puede interpretar y propagar código del linter/parser; repetir CI.


## MAN-CP-MAN-UX-CSS-103 — cierre de validación semántica CSS (2026-12-05)
- Commit de integración corregida: `45f342eb21c7e3fe77afe39553f33aaeb4d8048e`; run HTML5 `47540902420`, job `145738712617` SUCCESS.
- Stylelint 16 con nueve reglas objetivas: `files=1 warnings=0 invalid_options=0 parse_errors=0 stylelint_exit=0`.
- Captura corregida: stdout/stderr separados, JSON leído desde el canal válido; parser falla explícitamente si no hay JSON; errores del linter, opciones y parser CSS propagan fallo al job. La incidencia del primer intento queda registrada y resuelta.
- Nu HTML Checker: exit 0, 154 informativos, 0 errores/0 warnings. JavaScript `node --check` 3/3 PASS. tinycss2: 0 errores de sintaxis.
- CSS productivo intacto; no se necesitaron excepciones ni reformatos. Code Review favorable de config/workflow y manejo de errores.
- Próximo: verificar Pages del commit; actualizar Plan UX013; continuar únicamente con verificaciones manuales Beta pendientes, sin repetir suites automatizadas sin cambios.


## MAN-CP-MAN-UX-JS-104 — auditoría de lint estático JavaScript (2026-12-05)
- HEAD de inicio: `b0e0c5d654f739252ce214adecde5ffecf60f6db`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios.
- MAN-UX-CSS-103 cerrada: Stylelint 1 archivo, 0 warnings; tinycss2 0; Nu HTML 0 errores/0 warnings; JS `node --check` 3/3; Pages run `47540901596` SUCCESS.
- UX013-B conserva brecha: los tres scripts tienen comprobación sintáctica con `node --check`, pero no lint estático JavaScript con reglas de errores objetivas.
- Inventario: `main.js` blob `e983d990f11afa7cbe75bfa4bbb6f64e5bc88c55` (6,899 bytes/215 líneas); `navigation.js` blob `fab8baeb9a876f85f33ad8676973b6a1bedcfcbf` (19,758 bytes/456 líneas); `image-layout.js` blob `e3ab9c3baa9cec1187c6ce1a79aa16f8603625ca` (4,348 bytes/112 líneas).
- Respaldo workflow: `f11cf660194dc2983fd0ba0439565278afd0eeee`. Sin cambios de producción en esta fase.
- Alcance: añadir ESLint temporal a CI con reglas de defectos objetivos; declarar explícitamente globals de navegador usadas; no aplicar formato ni cambios automáticos.
- Próximo: auditar globals/compatibilidad, integrar configuración aislada, ejecutar CI y corregir únicamente errores reales.


## MAN-CP-MAN-UX-JS-104-R1 — completar globals del navegador en ESLint (2026-12-05)
- Commit de integración inicial: `df67a78cba10f5f1bb54d9ebb186d6addcda1747`; workflow run `47541219512`, job `145739692118`.
- Stylelint y tinycss2 completaron correctamente; ESLint ejecutó los tres archivos y detectó solo dos referencias globales faltantes en `navigation.js`: `CSS` línea 178 y `DOMParser` línea 344.
- Inspección de código confirma que son APIs estándar del navegador usadas como `CSS.escape()` y `new DOMParser()`; no son variables locales ni errores productivos.
- Reporte: 3 archivos, 2 errores no-undef, 0 warnings, 0 errores fatales. No se modificó JS productivo.
- Próximo: declarar únicamente ambos globals como readonly en configuración ESLint y repetir workflow.


## MAN-CP-MAN-UX-JS-104 — cierre de lint estático JavaScript (2026-12-05)
- Commit de configuración final: `70394239fe358ab977a184fdc3d8a57ecdc62f65`; workflow run `47541337201`, job `145740059037` SUCCESS.
- ESLint 9 en `main.js`, `navigation.js`, `image-layout.js`: 3 archivos, 0 errores, 0 warnings, 0 errores fatales. Se declararon únicamente los globals del navegador usados, incluidos `CSS` y `DOMParser` tras revisión de sus usos.
- No se modificaron scripts productivos. Code Review favorable de configuración y reglas objetivas; sin formato ni autofix.
- Stylelint: 1 archivo, 0 warnings/opciones inválidas/parse errors. tinycss2: 0 errores. Nu HTML Checker: 154 info, 0 errores/0 warnings. `node --check` 3/3 PASS.
- Pages del commit `70394239fe358ab977a184fdc3d8a57ecdc62f65` sigue en ejecución al registrar este checkpoint.
- Próximo: confirmar Pages; continuar revisión de accesibilidad manual/Beta, que no puede certificarse mediante CI.


## MAN-CP-MAN-UX-A11Y-105 — hacer accionable el resumen de axe incomplete (2026-12-05)
- HEAD de inicio: `86f93f3b8e715888bb4e6aaf673a955a1fe99a2f`; rama `redesign/manual-ux-2026-11-30`; base protegida `main` intacta.
- MAN-UX-CSS-103 y MAN-UX-JS-104 completadas en QA automatizado; UX013 sigue abierta por revisión manual de accesibilidad/Beta.
- Auditoría del harness `scripts/qa/accessibility-manual.cjs` (blob `64752b7eb453a7d236cddd6e73cd1530e1df124d`): el reporte conserva `incompleteRules` en JSON, pero el resumen final concatena `report.scans` (array) en vez de `report.scans.length`, por lo que el log muestra `[object Object]` repetidos. El Markdown solo muestra el conteo por scan, no enumera las reglas incomplete.
- Alcance: corregir resumen del conteo y agregar un resumen agregado de reglas incomplete por ID, páginas, anchos y nodos, manteniendo los detalles completos en JSON. No cambiar criterios de aceptación ni ignorar findings.
- Próximo: implementar, ejecutar QA de accesibilidad y revisar el resumen en logs; mantener explícito que axe incomplete requiere revisión manual.


## MAN-CP-MAN-UX-A11Y-105-R1 — corregir sintaxis del resumen axe (2026-12-05)
- Commit del cambio: `7c2e0a3b4199a12aa09b4d2bfec9d590aae1aa48`; workflow run `47541663899`, job `145741062546`.
- La suite de accesibilidad falló al cargar `accessibility-manual.cjs`: `SyntaxError: Invalid or unexpected token` en el log final. El bloque de resumen insertó dos instrucciones console.log separadas por la secuencia literal `\\n` fuera de una cadena, no por un salto de línea JavaScript.
- No se llegó a ejecutar axe; no hay resultado nuevo de accesibilidad. No afecta código productivo.
- Backup exacto: blob `3ddcf7f644d0718a1ba378d77536b296aee3b537`.
- Próximo: separar correctamente las dos instrucciones, validar sintaxis con node --check y repetir workflow.


## MAN-CP-MAN-UX-A11Y-105 — cierre del resumen accionable axe (2026-12-05)
- Commit de implementación: `2c877ff929fae248d8d3041c4c6e2ba145f15887`; workflow run `47541808858`, job axe `145741521149` SUCCESS.
- Corrección: el resumen usa `report.scans.length` y agrega reglas incomplete por ID, páginas, anchos y nodos; conserva el detalle por nodo en JSON y lo refleja en Markdown.
- Resultado: `AXE REVIEW: 28 escaneos, 0 violaciones, 0 críticas/serias`. Incomplete: `color-contrast` en M10/M12/M2/M8/editorial-mockup, anchos 390/1366, 36 nodos; `frame-tested` en M7, anchos 390/1366, 8 nodos.
- El primer intento de este cambio falló por SyntaxError en el script; se corrigió la secuencia de salto de línea y el rerun confirmó sintaxis y ejecución. Sin cambios productivos.
- Navegación/teclado del mismo run: SUCCESS. Responsive del run `47541808858` sigue en ejecución al registrar este checkpoint.
- Próximo: revisar resultado responsive; transferir a Beta el lector de pantalla, el iframe M7 y el prototipo editorial; no declarar WCAG global.



## MAN-CP-MAN-UX-A11Y-105 — cierre de QA responsive y publicación (2026-12-05)
- HEAD base verificado: `d41ec49041b281d682df5402d946cb795b0676f6`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin modificaciones.
- QA visual run `47541808858`: axe job `145741521149` SUCCESS (28 escaneos, 0 violaciones, 0 críticas/serias; REVIEW por incomplete); navegación/teclado job `145741521361` SUCCESS; responsive job `145741521405` SUCCESS.
- Pages build/deploy run `47542200843` SUCCESS sobre HEAD `d41ec49041b281d682df5402d946cb795b0676f6`.
- MAN-UX-A11Y-105 queda cerrada para resumen y validación automatizada; UX013-E sigue abierta para lector de pantalla real, revisión visual del prototipo editorial y reproductor externo M7. Beta física sigue pendiente.
- No se descargaron artefactos grandes ni se modificó código productivo en este cierre.
- Próximo: continuar tareas abiertas no bloqueadas del registro; no repetir suites completas sin cambios relevantes.





## MAN-CP-CHECKPOINT-ARCHIVE-2026-12-05 — registros anteriores al corte
## Continuidad de implementación — 2026-12-05, actualización M7 y lotes de medios
- HEAD verificado: `f0f124a30f527807833c1a0a86933f17b58e0254`; rama `redesign/manual-ux-2026-11-30`; `main` intacta en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`.
- MAN-MEDIA-FUEL-IGNITION-001 completado en binarios: imágenes originales image15/image16 (Ford Territory 2025 RY02/F29 10 A) e image31 (Honda Africa Twin 2022 FUEL PUMP 10 A) integradas como WebP en `assets/images/`; image17 sigue retenida por correspondencia no confirmada.
- M7 §7.5 amplía la explicación didáctica de lectura de las tablas y el diagrama: identificación de la caja, consulta separada de relés/fusibles y verificación OEM. La referencia Honda se limita al modelo/año documentado. No incluye instrucciones de corte ni conexiones.
- Flujo de extracción run `47554689750` SUCCESS. Commits automatizados: `78440390394092d1a123b9774fd5c9285e1559ef` (ST-907), `962e7e77c98611ea14a6aa5fcbdc3514477cf762` (Dashcam JC371 M12), `83f75800eb83bf9d7617610336c4bfc0b9dcd482` (relé motocicletas M4), `887c0f8e032a9cac7c8061c49b42cec00a7af35e` (medios M7).
- La revisión estática de M7 confirma los tres archivos y pies/alt. Beta visual en navegador móvil/escritorio sigue pendiente.
- Auditoría Partes V–VI: los pasos fuente de corte de bomba, Push Start, señal positiva/negativa, relé y CDI no se publican como instrucciones generales por depender de modelo y arquitectura. Se conserva el flujo seguro de identificación documental y se incorporan ejemplos específicos sin universalizar.
- Próximo: cotejar contenido restante no condicionado por modelo de Partes II–VI y corregir brechas reales en módulos, priorizando herramientas, recepción, preinstalación, instalación y pruebas. Mantener la validación visual focalizada; no esperar CI para implementar.

- Actualización de trazabilidad M7 (lote 18): auditoría y matriz de imágenes de Parte V reconciliadas con los binarios publicados; image15/image16/image31 integradas, image17 retenida y image5/image6 excluidas por marcas de agua. La explicación de lectura de las tablas se encuentra en M7 §7.5. Beta visual pendiente.


## Continuidad — auditoría estática de medios M7 y reconciliación de HEAD (2026-12-05)
- Rama de trabajo: `redesign/manual-ux-2026-11-30`; HEAD verificado antes de este checkpoint: `ae83bdba0875a7de5c9709c5f783bb5d7692cd86`. Rama base protegida `main`: `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`; no se modifica.
- Comparación de ramas: divergencia confirmada; la rama de trabajo contiene el historial de desarrollo y `main` tiene cuatro commits posteriores respecto de la base común. No se realiza merge, rebase ni actualización de `main`.
- Auditoría estática de `modulos/modulo7.html`: se confirman las referencias únicas a las tres figuras integradas (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP), cada una con texto alternativo, pie y carga diferida. Los tres binarios existen en `assets/images/` y sus SHA de blob son: RY02 `7d953d10a47beb036076d958bc78071c2dfa6235`; F29 `b19f4e8c2f52bbd8e1998db7f9e5217533ce10aa`; Honda `2a397a72b0f658e566da466472deef0935ab4499`.
- CSS: `.m7-source-figure` limita el ancho al contenedor, usa imagen al 100% con altura automática, `object-fit:contain`, máximo 75vh y pie legible. El contenedor general `.img-container` también mantiene ancho máximo y comportamiento responsive. No se modificó HTML, CSS ni binarios.
- Resultado: integración binaria ya estaba completada en el HEAD real, aunque algunos registros históricos conservan el estado previo de “pendiente”. La comprobación realizada es estática; no equivale a una prueba visual real en navegador móvil/escritorio.
- Pendiente inmediato: reconciliar las entradas antiguas de `Tareas_activas_34.md`, `Matriz_trazabilidad_fuentes_web.md` y planes/auditorías para que reflejen la integración ya existente; después ejecutar la aceptación visual Beta en navegador/dispositivos reales cuando estén disponibles. Mantener image17 retenida y image5/image6 excluidas.
- Siguiente trabajo de contenido: la auditoría global de MAN-ELECTRICAL-CONTENT-102 declara cerrado el cotejo general seguro; no reabrir secciones ya implementadas. Los bloqueos independientes son estados LED sin modelo/firmware, diagramas/pinouts sin validación OEM, medios retenidos y pruebas Beta físicas.
- **Reconciliación ejecutada:** `Tareas_activas_34.md` actualiza MAN-MEDIA-FUEL-IGNITION-001 a integración binaria completada; la matriz de trazabilidad, auditoría global, plan del lote 19 y changelog reflejan el mismo estado. Beta visual permanece pendiente.
- **Commits de documentación:** checkpoint de auditoría `28eb65ee14870ef93a82668a2a591a2bdb5bf133`; registro de tareas `72a5dc11e936797637928383b0c516f14e0ada53`; matriz `1d3ed3855cb50d8cb4acdb787a6e9cd0ad530448`; auditoría `768ca6020b58e7633e53ebbb01194e8bc2dcff55`; changelog `a5c7a7457a12511e344e969e35c2c83c49e9227e`; plan `8e3e04f83bc9ba9b056472f1d16dfd8927a88dbf`.
- **Mantenimiento de checkpoint:** se trasladaron 28 registros antiguos a `checkpoint_historico.md`; `checkpoint.md` queda en el límite normativo de 30 registros. Commits: histórico `f8302edef55db27da695b065bededd3062a194d5`; compactación `3b60018b13e1a02f482d6274e2fe649bdfc3d023`.
- **HEAD posterior a los cambios anteriores:** `3b60018b13e1a02f482d6274e2fe649bdfc3d023`. `main` continúa en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9` y no fue modificada.
- **Beta M7:** `Pruebas_Beta_Manual.md` ahora separa lo verificado estáticamente (alt, pies, carga diferida, límites de modelo/año, image17 retenida y ausencia de instrucciones universales) de lo que requiere navegador/dispositivo real (carga, proporción renderizada, legibilidad y responsive). Commit: `8e14f284d17498252a5167889c8a46b6ccdf30be`.
- **HEAD posterior:** `8e14f284d17498252a5167889c8a46b6ccdf30be`. No se ejecutó ni simuló una aceptación visual Beta.
- **Beta M11:** verificación estática adicional confirma el binario del arnés (blob `e8e377577aaefe415655c080b823f43d1dadead9`), alt, pie, tabla de pines y ausencia de PDF/iframe. La lista Beta y el plan separan esos hechos de la inspección visual real, que continúa pendiente. Commits: lista `b5adb0afe165222507836f258a3e3ad151ba46c8`; plan `a565362d8536d4be6c8326f006e40c893b5f812b`.
- **HEAD posterior:** `a565362d8536d4be6c8326f006e40c893b5f812b`. No se ejecutó ni simuló aceptación visual Beta para M7 ni M11.
- **Beta M1/M2/M5:** verificación estática del contenido HTML completada para precisión GNSS/A-GPS/IMEI-ICCID, conectores GV58LAU/GV75W y seguridad del multímetro. La lista Beta mantiene pendientes la revisión responsive/legibilidad y la práctica supervisada con instrumento real. Commits: checklist `08d7d6323ecfdfd4aa05e2db8658e7d682c3aa1a`; changelog `e3e22b0f7e59b41e68a192af57a6a1049f0d4405`.
- **HEAD posterior:** `e3e22b0f7e59b41e68a192af57a6a1049f0d4405`. No se declara aceptación visual ni práctica de M1/M2/M5/M7/M11.

- **Continuidad 2026-12-05 — reconciliación de trazabilidad lotes 27–30:** rama verificada `redesign/manual-ux-2026-11-30`; HEAD inicial `c8c85eb610708e7d4d582778e217e41128529aaf`; `main` protegida no modificada. La matriz ahora refleja M7 §7.5 con image15/image16/image31 integradas, M9 §9.1, M4 §4.4.6 y M8 §§8.2–8.3 según los lotes 27–30. Se corrigieron estados históricos que aún indicaban binarios pendientes y se registró la reconciliación en tareas activas y changelog.
- **Commits de esta actividad:** matriz `458a40c37be794acce42d4e02646aaf05c1a03c8`; tareas `9d258d877970ed93bf2a3eb7a939e709cbe1c2f3`; changelog `fdca621a48151bbecd007a8cec744cf04ceae449`.
- **Pendientes:** aceptación visual real M7/M11 y responsive M1/M2/M5; práctica supervisada con multímetro; validación OEM de diagramas/pinouts; estados LED por modelo/firmware; image17 retenida. La reconciliación documental/estática no equivale a Beta física.
- **Siguiente:** continuar el cotejo fuente→módulo en las brechas pendientes de Partes I–VI, priorizando contenido no condicionado por pinouts/modelos, y registrar cualquier hallazgo antes de modificar módulos.

- **Siguiente bloque auditado — Parte V.3 / área de trabajo:** inspección estática de `modulos/modulo3.html` localiza §3.1.3, cinco verificaciones y la infografía `m3_aseguramiento_area_trabajo.webp`; la matriz deja de indicar «No localizado». No se modificó producción ni se declaró paridad DOCX. Beta registra presencia HTML como verificada y mantiene pendientes cotejo fuente, revisión de figura, responsive y aplicación práctica. Commits: matriz `10f337e31a8e1901f16a5f8797f06c1988191cde`; Beta `378f12eb2a9c6349ecb7070b8eb60cbc40cb9cbc`; tareas `5abab7d1b3d3e6e3be4b2c1d2d7c0b82a61934c4`; changelog `ed56489d43b909fc7341f42d42582532d4bcaaa7`.
- **Siguiente paso:** obtener el bloque V.3 de la fuente original para cotejarlo, o continuar con la próxima brecha no bloqueada de Parte IV/V si la fuente no puede recuperarse; no inferir contenido a partir del HTML existente.

- **Implementación siguiente — MAN-CONTENT-PARITY-PART-II-002:** cotejo de `Manual Borrador_parte I.docx`, párrafos 210–216, detectó que M2 omitía el supuesto de tecnología de comunicación obsoleta. M2 ahora define unidades descontinuadas como equipos que el fabricante ya no suministra para nuevas instalaciones o cuya tecnología quedó obsoleta, con ejemplo 2G/apagón tecnológico. El flujo de reemplazo y reporte existente permanece intacto.
- **Respaldo y revisión:** blob original M2 `3e3481fae46f9887ad11c6a90e7b6bd27b00c6ac`; copia exacta en `documentos/gestion/respaldo/2026-12-05_MAN-CONTENT-PARITY-PART-II-002/modulos__modulo2.html`. Auditoría `Auditoria_MAN-CONTENT-PARITY-PART-II-002.md`; plan `Plan_MAN-CONTENT-PARITY-PART-II-002.md`. Diff de producción único: primer párrafo del bloque «Unidades Descontinuadas»; Code Review favorable.
- **Commits:** auditoría `52f9a4f7de0d4e225099853850f9f8d6c5307684`; plan `2d4d2901c0b23e20b2da4d55699085725bb5fa33`; respaldo `546506a635d16cd289bce6777df5a449aad17d1f`; M2 `de62932fc7514f5aec07714dab4309436ee177f7`; matriz `b0de237a3d5e93f5e905ea5f9d31936c831f0c73`; tareas `665146def5d692026f2ff92c57dab27253c867b1`; Beta `ab2ffdfee81d757dfe46b7445f3d719f84ae124d`; changelog `6a9ec5b7905cd585511014c46d021b2d02ee92d0`.
- **Próxima brecha:** Parte I, V.3 (área de trabajo) tiene texto/figura en M3; la fuente Parte II DOCX conserva el contenido en image16, cuyo contenido visual todavía requiere inspección. No declarar paridad hasta revisar esa figura. Continuar después con la siguiente brecha no bloqueada.

- **Siguiente bloque — MAN-CONTENT-PARITY-PART-II-003:** Parte I DOCX, párrafos 276–279 y 317–319, exige comparar el arnés GV300 con la infografía lateral antes de energizar. M2 incorpora esa comprobación y la limita a etiqueta/ficha técnica de variante y revisión exactas; no se alteran pinouts, tablas, colores ni imágenes. Respaldo M2 blob `5cc6e5ede29a70b255ce72499818a8ec86776a83`; Code Review focalizado favorable.
- **Auditoría/plan/respaldo:** `Auditoria_MAN-CONTENT-PARITY-PART-II-003.md`; `Plan_MAN-CONTENT-PARITY-PART-II-003.md`; respaldo en `documentos/gestion/respaldo/2026-12-05_MAN-CONTENT-PARITY-PART-II-003/modulos__modulo2.html` (commit `3a0c1cd6e6228caa88886908fca679269d17b12f`).
- **Commits:** auditoría `4d224a46b1a38a8acdde907e1815f51fcda7a518`; plan `bb83a3f5b1ff71fbc9fe7ba18fc0706e533ba92b`; M2 `3dc134b8810ad5d8d6671d8a1c1798931e6383be`; matriz `7807fcfb27bd8d088835ab070a530c82dce2468e`; tareas `71010fefb584f788f163523ae2b8cdc3ee39182c`; Beta `cff786f8a34cfc7cac5d6be5e38d7a96b410230a`; changelog `e156232263ce0d029610d882f981069615d24781`.
- **Pendiente:** validación OEM y eléctrica de la unidad física; no se ha ejecutado. Continuar con otra brecha de fuente no bloqueada.

- **Reconciliación siguiente — Parte I, III / herramientas M5:** se cotejó la fuente, párrafos 419–476, con M5. La cobertura de multímetro digital y probador de línea, incluyendo funciones y precauciones, ya estaba implementada; la matriz pasó de parcial a implementado en el alcance textual seguro. Se mantiene la corrección de seguridad que distingue resistencia/continuidad desenergizadas de corriente medida en serie. Práctica real pendiente. Commits: matriz `f4733c53d3ddee51ac476a109f6607e0dd7c6366`; tareas `17d5936e770bd62dbf50ad63818565c5b5e90ea3`; changelog `9bd596dacd8b930d9cba7beac15afec3381485a2`.

- **Reconciliación siguiente — Parte II, V.1 / recepción:** se cotejó `Manual Borrador_parte II.docx`, párrafos 182–205, con M3 §3.1.4. El HTML cubre taller/domicilio, saludo, presentación formal, solicitud de llaves/control y documentación del vehículo. Matriz y Beta se actualizaron; infografía y práctica supervisada siguen pendientes. Commits: matriz `5f31949622290e475f92d80cf51d87fbd2ef85bd`; Beta `15ac56f0d44046aa7075afa3ad1a4facab0575fb`; tareas `27b125ce50f51163e2aa7db5801f1516b3879d2e`; changelog `bf7468dcd19209e3b711f6f9ef0622cda1651433`.

- **Reconciliación siguiente — Parte II, V.5 / encendido:** cotejo de `Manual Borrador_parte II.docx`, párrafos 239–245, con M3. El HTML cubre llave mecánica en START, Smart Key según fabricante, freno/embrague cuando corresponde y registro de testigos persistentes. Se evita una secuencia universal de pulsaciones. Matriz y Beta actualizadas; el resto de V.4–V.8 y la prueba supervisada quedan pendientes. Commits: matriz `d3123b63b91834a5fbe5159aab75f1627ebb87d8`; Beta `2380e0152f30cf33db06b86e82b9172e0f047ed1`; tareas `d533be6d856b5575ce358934486c7862cb3e26f8`; changelog `d15e685b77e50bebb356693b551655faba716f24`.

- **Implementación de seguridad — M3 / batería:** auditoría de `Manual Borrador_parte III.docx` párrafos 50–62 y `Normas_repositorio.md` detectó la ausencia de la regla de no desconectar la batería. M3 ahora advierte que no debe desconectarse durante la instalación; limita el riesgo de testigos a determinados modelos y el ejemplo Honda a algunos vehículos; prohíbe conducir para apagarlos y remite a escalamiento autorizado. Diff limitado a una advertencia. Respaldo M3 blob `4fe6cf8156f6a67cc529b0040e91022e11f10d77`; auditoría/plan y copia exacta registrados.
- **Commits:** auditoría `36e397dafaa03bbc230bad2aaf461590d252eda9`; plan `cf969f87458303973c4cfdfbee8681a4747e30d3`; respaldo `bb8a8814eef1ca5f0e1f2c96744f6e0a34b53bf2`; M3 `50fa194678d9c2ea292b758cb627825d35af6ee1`; matriz `b1bd1daf5868855e4d7bcbe44f9c738cfefc4f62`; Beta `c5bb379d03a8554c8bd9536660bae5e24eb876f7`; tareas `cb72ee2a1ec56f78d6eb0a9b026a4ab5095c2eaf`; changelog `ed2b595c9c4f30447dbedfd31c4197d4b7c7e91e`.
- **Pendiente:** prueba práctica autorizada sin desconectar batería; revisar las demás brechas de Parte III y seguir con el siguiente bloque no bloqueado.

- **Reconciliación siguiente — Parte III, VI.4.4 / higiene:** cotejo de `Manual Borrador_parte III.docx`, párrafos 136–161, con M4 §4.4.5 confirmó cobertura textual de limpieza durante y después de instalación, protección de superficies, retiro de residuos/adhesivos y checklist de entrega. La matriz se actualizó de parcial a implementado; Beta registra la inspección física pendiente. Commits: matriz `3ac25e9fd5c0692784f4018bcba1d296c640bd10`; Beta `2a51e1885bd3af18e0fe2fa0b8d2fa5e6fa2a9ce`; tareas `f5b3b68af8d6ad7d5a587552cf6fb80562f8478c`; changelog `e9d13a31499b9cb6ff65b519456f035b4d33b3ff`.

- **Reconciliación siguiente — Parte III, VI.4.1–4.3 / conductores:** cotejo de `Manual Borrador_parte III.docx`, párrafos 108–131, con M5. Se confirma cobertura textual de coaxial, fibra óptica y conductores comunes, junto con advertencias para sensores trenzados, líneas sensibles y SRS/airbag. La matriz y Beta se actualizaron; figura responsive y práctica supervisada siguen pendientes. Commits: matriz `6ce0c576c9c8d3e2994dd5662b3f784d4ea311b3`; Beta `a82bd3186473c33a90e9894359e3106dfb5ae595`; tareas `26acade1c286d37695b8784b59e8aed3dfa6ec60`; changelog `3b8c19fda895b37685e4a301d8ca4f70660e3a9b`.

- **Reconciliación siguiente — Parte III, VII.1.1–1.6 / desmontaje:** cotejo de `Manual Borrador_parte III.docx`, párrafos 163–193, con M6 §§6.1–6.5 confirmó herramientas plásticas, fijaciones ocultas, fuerza gradual, protección de superficies, desconexión segura, fotos de referencia, almacenamiento y reporte de daños. La matriz y Beta se actualizaron. Se excluye la sugerencia de lubricante en aerosol sin validación de compatibilidad. Prueba práctica y revisión visual pendientes. Commits: matriz `3b3e8cc6b908721f187879f275577f519ac7a198`; Beta `091770fa06c0ec5a4ef5248dda0d3a6d87266993`; tareas `1984a042ecd4c7624add447f7cd7a78b7ac9a432`; changelog `8a4542037ba7ea8bce98325ec84f643b32531890`.


### Cierre MAN-ELECTRICAL-CONTENT-102 — M3 §3.1.3 / figura de área de trabajo (2026-12-05)
- Rama: `redesign/manual-ux-2026-11-30`; `main` permanece sin modificaciones.
- Extracción selectiva: workflow `47561905399` SUCCESS; artifact `parte-ii-image16-selectiva` ID `15950236500`. PNG recuperado: 1,751,641 bytes, 1090 × 1042 px, SHA-256 exacto `61bbbe5d18d6e31b8d20f9fed98c3b05b566862716d0fbc34e9e651282433cad`.
- Cotejo visual con `assets/images/m3_aseguramiento_area_trabajo.webp` (blob `1d18362f106989747527ef2bc2da527ad0391a1b`): cinco bloques, textos, iconografía, fotografías, marca y orden coinciden; no se detectan omisiones ni añadidos. Sin cambios de producción.
- La diferencia de indexación TSV (240) frente al párrafo DOCX (226) se conserva como discrepancia de metadatos.
- Auditoría, plan, tareas, Beta y changelog actualizados. Validación de figura cerrada; aceptación práctica y responsive en dispositivos reales sigue pendiente.
- Próxima tarea: continuar la siguiente actividad editorial/UX no bloqueada, sin reabrir lotes completados.


### Continuidad de fuente→M7 — MAN-ELECTRICAL-CONTENT-102 / relé Parte III §2.6–2.8 (2026-12-05)
- HEAD de inicio: `15abe160a66fd2fe696dbc106b9c3b9fc254b89e`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios.
- Se cotejaron los párrafos 241–294 de Parte III. La topología 30/87a y puente 30–85 se contradice con la excepción L200 2025 descrita en la misma fuente, que exige otra configuración.
- M7 §7.5 ya establece la selección según arquitectura y documentación OEM exacta. Se excluyen pines, puentes y colores de cualquier regla general; no hubo cambios productivos ni QA de código.
- Auditoría/plan: `Auditoria_MAN-ELECTRICAL-CONTENT-102-LOTE31-PARTEIII-RELAY.md` y `Plan_MAN-ELECTRICAL-CONTENT-102-LOTE31-PARTEIII-RELAY.md`. Próximo: extracción selectiva de image16.png para M3 §3.1.3.
- **Cierre de image17 Parte V:** run `47562251079` SUCCESS; artifact `15951310143`; PNG SHA-256/tamaño exactos, 755×947 px. La foto muestra una caja de fusibles/relés y flecha naranja, pero no permite identificar modelo/variante ni referencia de caja. Se mantiene excluida; sin cambios productivos. Solo reconsiderar con evidencia OEM verificable.



### Continuidad MAN-ELECTRICAL-CONTENT-102 — extracción selectiva M3 image16 (2026-12-05)
- HEAD de inicio: `cafdaf43d50f3d805b7516ef93e7f5ba30299173`; rama `redesign/manual-ux-2026-11-30`; `main` sin modificaciones.
- Se inspeccionó el workflow de extracción y se confirmó que la fuente DOCX original está versionada. Para evitar descargar el artifact general de 181,774,337 bytes, se añadió un paso que extrae únicamente `word/media/image16.png`, valida SHA-256 y tamaño conocidos y publica un artifact selectivo.
- El commit documental usa `[parity-only]` para impedir que se ejecuten los integradores productivos. No se modifican módulos, CSS ni assets.
- Estado: extracción selectiva preparada; ejecución CI y comparación visual pendientes. Próximo: revisar exclusivamente el artifact `parte-ii-image16-selectiva`; después continuar la siguiente brecha fuente no bloqueada.

### MAN-ELECTRICAL-CONTENT-102-PARTEII-V4-IMG-001 — extracción selectiva instrumentada (2026-12-05)
- Respaldo exacto del workflow antes del cambio: blob `4d7d188958280e90aff49ff7b6dcfdcab0fb7952`.
- Se añadió un paso aislado para extraer `word/media/image17.png` de Parte II DOCX, verificar 9,103,894 bytes y SHA-256 `95ea05805a1dd07ea80b10f4109e0a5242c2d566bb9bd77c868977fb1722666a`, y publicar `parte-ii-image17-selectiva` (retención 5 días).
- El commit de workflow debe usar `[parity-only]` para impedir que se ejecuten integradores productivos.
- Sin cambios en módulos ni assets.

### Inicio — MAN-ELECTRICAL-CONTENT-102-PARTEII-V2-IMG-001 (2026-12-05)
- HEAD auditado: `1efbc59cf6cadbc05909e3556f58bbfe1e352d5e`; rama de trabajo exclusiva; `main` intacta.
- Fuente: Parte II DOCX §V.2, image15.png, 1,386,998 bytes, SHA-256 `3be90545ca18e2fae785c240b3384671308d2721b20f3c1ee37f910ccba312e3`.
- Destino: M3 §3.1.6.1, `m3_identificacion_vehiculo.webp` blob `95cf1e1c30e5e83c949f73a2da30f256ef61b82c`.
- Auditoría/plan registrados; sin cambios productivos. Siguiente: extracción selectiva y cotejo visual.

### MAN-ELECTRICAL-CONTENT-102-PARTEII-V2-IMG-001 — extracción selectiva instrumentada (2026-12-05)
- Respaldo exacto del workflow antes del cambio: blob `4d7d188958280e90aff49ff7b6dcfdcab0fb7952` (secuencia previa de instrumentación).
- Se añade extracción aislada de Parte II `word/media/image15.png`, validación de 1,386,998 bytes y SHA-256 `3be90545ca18e2fae785c240b3384671308d2721b20f3c1ee37f910ccba312e3`, artifact `parte-ii-image15-selectiva`.
- Ejecutar con `[parity-only]`; no se modifican módulos ni assets productivos.


## MAN-ELECTRICAL-CONTENT-102-PARTEII-V2-IMG-001 — extracción y cotejo semántico parcial (2026-12-05)
- Rama `redesign/manual-ux-2026-11-30`; HEAD de instrumentación `54a658699068a52a1d16875a1f3ba06ef5ef196c`. Base `main` sin modificaciones.
- Workflow `47563230602` SUCCESS; artifact `15950883092` (`parte-ii-image15-selectiva`). PNG: 1,386,998 bytes; SHA-256 `3be90545ca18e2fae785c240b3384671308d2721b20f3c1ee37f910ccba312e3`.
- La figura contiene marca/fabricante, modelo, color, año, placa y VIN; incluye comparación con orden de trabajo/vehículo físico y reporte inmediato de discrepancias. M3 cubre semánticamente esos seis campos y exige detener recepción, registrar/reportar discrepancias antes de intervenir.
- **Pendiente:** comparación visual directa con `m3_identificacion_vehiculo.webp` (blob `95cf1e1c30e5e83c949f73a2da30f256ef61b82c`) porque no se logró recuperar el binario WebP en esta sesión. No marcar cotejo visual completo ni modificar producción.
- Próximo: recuperar WebP y terminar cotejo gráfico; luego continuar V.5–V.8 de Parte II.


## MAN-ELECTRICAL-CONTENT-102-PARTEII-V5-IMG-001 — procedimiento de encendido
- **Estado:** AUDITORÍA/PLAN Y EXTRACCIÓN SELECTIVA INSTRUMENTADOS; CI y cotejo visual pendientes.
- Fuente: Parte II DOCX §V.5, párrafo 239 y párrafos 241–245; image18.wmf, image19.png, image20.jpeg, image21.emf, image22.jpeg, image23.png, image24.jpeg.
- Destino: M3 §3.1.6, procedimiento de encendido.
- Alcance: verificar secuencia mecánica/Smart Key, testigos y registro posterior; revisar procedencia y marcas de agua. No universalizar procedimientos Smart Key ni requisitos de embrague.
- Auditoría: `Auditoria_MAN-ELECTRICAL-CONTENT-102-PARTEII-V5-IMG-001.md`; Plan: `Plan_MAN-ELECTRICAL-CONTENT-102-PARTEII-V5-IMG-001.md`.
- Siguiente: validar CI, descargar artifact selectivo y cotejar cada figura antes de cualquier cambio productivo.


## Inicio MAN-ELECTRICAL-CONTENT-102-PARTEII-V5-IMG-001 (2026-12-05)
- Próxima tarea editorial: cotejar Parte II V.5 / M3 §3.1.6, procedimiento de encendido. Fuente image18–image24; siete archivos, dos vectoriales WMF/EMF.
- Se crea auditoría/plan y se instrumenta extracción selectiva con validación de SHA-256/tamaño por archivo. Activar con commit `[parity-only]`; integradores productivos quedan omitidos.
- No se modifica producción hasta inspección y cotejo.


## MAN-ELECTRICAL-CONTENT-102-PARTEII-V5 — fallo de validación del workflow (2026-12-05)
- Las ejecuciones `47571712792` y `47571842258` terminaron FAILURE sin jobs/artifacts; no se generó extracción selectiva. El fallo ocurrió antes de iniciar el job.
- Se restaura `.github/workflows/extraccion-fuentes.yml` a la versión conocida como válida, blob `a1f2f882bcf9099e5faa67d750a9edc2c26be015`. No se modifica contenido productivo.
- V.5 permanece abierta. Próximo: rediseñar instrumentación y validar el workflow antes de reintentar. `main` permanece intacta.


## MAN-WORD-MIGRATION-002-GV58LAU-VOLTAGE-001 — migración complementaria iniciada (2026-12-05)
- Fuente: Parte I DOCX, blob `49f85292df0ae2eabe6e7ec538f9025ef462ce84`; tabla 4 del bloque GV58LAU registra conductor rojo como positivo 8–32 V. Extracción run `47522657129`, artifact `15933674195`.
- Destino: M2, bloque «Modelo GV58LAU». Los seis colores ya estaban migrados; faltaba expresar el rango en texto.
- Cambio: una frase en el elemento «Rojo» registra 8–32 V y exige confirmar etiqueta/ficha técnica de la revisión exacta. No se extrapola a otros modelos.
- Ambigüedad preservada: el párrafo 373 llama «GV50Lau» al modelo, aunque el encabezado/contexto identifica GV58LAU. No se normaliza sin confirmación.
- Respaldo exacto M2: blob `0273c2f491102fe0b8b45c172f0004f8bc6d76e1`. Code Review focalizado sin bloqueantes; inspección visual y validación OEM pendientes.
- Auditoría/plan: `Auditoria_MAN-WORD-MIGRATION-002-GV58LAU-VOLTAGE-001.md` / `Plan_MAN-WORD-MIGRATION-002-GV58LAU-VOLTAGE-001.md`.


## MAN-WORD-MIGRATION-002-PARTEII-V6-V8-TEXTO-001 — conciliación textual (2026-12-05)
- Fuente Parte II, párrafos 248–259; artifact de trazabilidad `15933674195`, run `47522657129`.
- V.6 testigos: M3 ya enumera los indicadores y exige registrar los que persisten tras el arranque. V.7 funciones eléctricas: M3 ya requiere revisar, comunicar y registrar anomalías. V.8 aspectos/funciones: M3 ya requiere revisar funciones disponibles y documentar anomalías.
- Resultado: cobertura textual existente; sin cambios de producción ni duplicación de texto.
- Medios: image25 SHA `e465472c...`; image26 SHA `c2f882e0...`; image27/29 duplicados SHA `f41d1f48...`; image28/30 duplicados SHA `10f1e7f6...`. Paridad visual y responsive pendiente.
- Auditoría/plan: `Auditoria_MAN-WORD-MIGRATION-002-PARTEII-V6-V8-TEXTO-001.md` / `Plan_MAN-WORD-MIGRATION-002-PARTEII-V6-V8-TEXTO-001.md`.


## MAN-CP-ARCHIVE-2026-12-05 — registro anterior a la recuperación local

## MAN-CP-MAN-ELECTRICAL-CONTENT-102-PARTEII-V5-V6V8 — continuidad y auditoría (2026-12-05)
- HEAD verificado al cierre: `e9c0b494e13aaeae9245e5919ced867c685c2acf`; rama `redesign/manual-ux-2026-11-30`; base protegida `main` permanece en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`. La comparación indica rama de trabajo divergida (2,489 commits ahead / 4 behind); no se modificó `main`.
- Normas y README revisados: `README.txt` es el README real; no existe `README.md` en la raíz. Se conservan los 30 registros activos y se archivaron 8 antiguos en `checkpoint_historico.md`.
- V.2 / image15: COTEJO VISUAL PRIMARIO COMPLETADO. Artifact `15950883092`, run `47563230602`; PNG 1,386,998 B, 1047×1203, SHA-256 `3be90545ca18e2fae785c240b3384671308d2721b20f3c1ee37f910ccba312e3`. Coincide visualmente con `m3_identificacion_vehiculo.webp`; sin cambios productivos. Beta responsive/práctica pendiente.
- V.5: M3 §3.1.6 y siete assets actuales revisados; coincidencia temática secundaria con la presentación derivada. Cotejo primario image18–image24 del DOCX sigue pendiente; no fijar pulsaciones Smart Key por inferencia.
- V.6–V.8: texto y assets M3 12/14/15 revisados secundariamente; originales DOCX image25–image30 aún no cotejados. La imagen compacta de testigos está dañada: `m3_testigos_tablero_compacto.webp`, 5,817 B frente a 9,044 B declarados por RIFF; no reemplazar sin image25 original (148,181 B, SHA-256 `e465472c14e16dfd91019d3e76a0aa5ad5bb30ba39c7db5e65540183e3444609`).
- GV58LAU: M2 incorpora 8–32 V únicamente en su bloque textual; la imagen de etiqueta muestra rojo/VIN sin rango numérico. Persiste «GV50Lau»/«GV58LAU»; validación OEM de revisión exacta pendiente.
- MAN-IMG-ASSET-TESTIGOS-001: se localizó el panel de siete testigos en `Modulo 1.pdf`, página impresa 28, objeto xref125 (JPEG 889×377, 36,320 B). Se usará como recuperación secundaria conservadora; DOCX image25 sigue siendo la fuente prioritaria para cotejo posterior.
- No se realizaron cambios productivos en HTML/assets durante esta continuidad; se actualizaron auditorías, planes, tareas, Beta, matriz y changelog. Los workflows V.5 fallaron antes de crear jobs; no se depende de Actions para aceptar trabajo.
- Commits de esta continuidad: `1c025ab568278b54e9984bd26493f066d69b2a23`, `f2121001edf782d3747f5c7dd1aa777343a719e3`, `a965426efe6aeee47786c0a6ba86484e8c3d4d1e`, `1799fc84498f8294c55721a89cd93508fbf8b04f`, `89cf9cc78c8fe00a267b29d3a973499be66a92cc`, `14882fb16dc463705299b81c876176ca425eaa68`, `aa555314bbe603e9c46e24774bd0e78b6ac8083a`, `d0ea5b720a9a9a8938d5e3626c92b31faae13063`, `142b16813bcfaf2a7bf7aead45a2da9b1cb89e14`, `eb1a84a58188ab6c55fbe531660c6e9713985d40`, `4a77cd762890e28f62d7cdab8c2ae722578b6836`, `8bab6f82283784a2380ab2708ac2d3cbf311ee76`, `a89035cdfa19ed92a232acd192012a1eefd896fe`, `3dc3c6be8ef26707c9ed7b575ab94b387520e36a`, `c2f272bd5a91e3e3a1131eced44410deb90a73a6`, `d43df39b30070c1bbb54b235496115aaa6805743`, `1f88123c56a185e6674ff9cceecf8ee0dc1ff7fe`, `0e3230942886d33d3eb4d1ff55d9f97d0eab2ce9`, `09121298185f5d3912212575c8234397701b32bd`, `0fccb35b3b39bdf19703bd2e3993911f6910af28`, `84abd8e4415a67f15b52ce5e8c2a37cdecd91d3d`, `787df9396630599ade9ac77b667f4cce3cffc99a`, `e9c0b494e13aaeae9245e5919ced867c685c2acf`.
- Siguiente: recuperar image18–image24 y image25 del DOCX mediante extracción local/selectiva; reparar el WebP de testigos desde su fuente original; después cotejar image26–image30, validar OEM GV58LAU y ejecutar Beta responsive real.




## MAN-CP-ARCHIVE-2026-12-05-PRIMARY-IMAGE25 — checkpoint previo a recuperar la fuente primaria

## MAN-CP-MAN-IMG-ASSET-TESTIGOS-001 — recuperación local secundaria (2026-12-05)
- HEAD de inicio: `13a6a269daee62a23f65329f6758a8d94873be1e`; rama `redesign/manual-ux-2026-11-30`; `main` protegida en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`. Rama divergida 2,491 ahead / 4 behind; no se sincroniza ni modifica main.
- Asset `m3_testigos_tablero_compacto.webp` truncado; blob actual de respaldo `662b9d5544cebf14fe07e9a6ccd186e1a5241c43`. HTML M3 inspeccionado: referencia y alt correctos, sin edición.
- PDF secundario `Modulo 1.pdf`, página física 8 / impresa 28, xref125: JPEG 889×377, 36,320 B, SHA-256 `d2638c1b65e617ce9131689da65145745265692b3f38394ec0cca10c33ca931c`.
- WebP generado localmente: 889×377, 20,056 B, SHA-256 `ab7603ac32f8837ac490716fc2358f88b9e1599c8d410ceae2dcca35eb2b4fc2`; siete símbolos/rótulos verificados; decodificación y RIFF/tamaño PASS.
- El nuevo binario todavía no está publicado en GitHub; no se declara reparación productiva. DOCX image25 (148,181 B, SHA-256 `e465472c14e16dfd91019d3e76a0aa5ad5bb30ba39c7db5e65540183e3444609`) sigue pendiente y prevalece si difiere.
- Auditoría, plan, tareas, Beta, matriz y changelog actualizados. Beta responsive pendiente.
- Próximo: publicar el WebP reconstruido; recuperar/cotejar image25 y continuar cotejo image18–image24.
- Este checkpoint queda incluido en el commit documental de cierre de esta etapa.

## MAN-CP-ARCHIVE-2026-12-07-001 — compactación del checkpoint
- Fecha: 2026-12-07.
- Rama: `redesign/manual-ux-2026-11-30`; HEAD de referencia: `cb9b5c72c7b49560c8ba0ab49879c32238bfa085`.
- Se trasladan íntegramente los 240 registros más antiguos de `checkpoint.md` a este histórico.
- Se conservan los 29 registros más recientes en el checkpoint activo y se añade la nueva entrada de continuidad (30 en total).
- No se elimina ni se reescribe el contenido de los registros trasladados.

## MAN-CP-MAN-CONTENT-PARITY-PART-III-PREINSTALL-001 — inicio de implementación controlada (2026-12-05)
- HEAD al iniciar: `ddb8b4f59ac1e514943837ecbf5af52108afc93a`; rama `redesign/manual-ux-2026-11-30`; `main` protegida.
- Auditoría y plan creados: `Auditoria_MAN-CONTENT-PARITY-PART-III-PREINSTALL-001.md` (commit `256bbe52323be1fdcba92048ae509aeb8108f402`) y `Plan_MAN-CONTENT-PARITY-PART-III-PREINSTALL-001.md` (commit `ddb8b4f59ac1e514943837ecbf5af52108afc93a`).
- Respaldos exactos por blob inmutable: M3 `5973ec12135cc5ed603680f1ee6393ad7cf44d41`; M5 `94901a907a0986001a7b9e0efb8d795a68903040`.
- Alcance autorizado: corregir contradicción de desconexión de batería en M3 para adoptar criterio OEM no automático, y añadir en M5 advertencia de no identificar CAN/coaxial/fibra óptica solo por apariencia; confirmar con etiquetas/diagrama OEM y no cortar/probar/empalmar sin autorización. No alterar cableados específicos, imágenes ni estilos.
- Cobertura ya confirmada sin cambios: sistemas 12/24 V, serie/paralelo (M3 expresa correctamente tensión y capacidad Ah), multímetro para medición de tensión y selección de relé por voltaje. No reintroducir estimación por brillo del probador de línea.
- Próximo inmediato: aplicar dos cambios textuales mínimos, revisar diffs frente a los blobs de respaldo y ejecutar validación HTML/Code Review.



## MAN-CP-MAN-CONTINUITY-2026-12-05 — V6–V8 y Parte III §§9–12 (2026-12-05)
- HEAD de inicio de esta continuación: `bffff98edb84e319dcda8b659b9eb259513facd2`; rama `redesign/manual-ux-2026-11-30`; `main` continúa protegida.
- **MAN-WORD-MIGRATION-002-PARTEII-V6-V8-TEXTO-001:** cotejo visual primario image25–image30 completado. image25 original recuperado del artifact `15933803623` (148,181 B, 889×523, SHA-256 `e465472c14e16dfd91019d3d76a0aa5ad5bb30ba39c7db5e65540183e3444609`). Candidato WebP generado (33,328 B, SHA-256 `34993f9c6f61961aa42478df4864379851365a22d39e49cac8fdfd3e0f1231ae`), siete testigos/precaución preservados y decodificación/RIFF PASS. image26 corresponde a bloque ya publicado; image27=image29 e image28=image30 duplicados exactos y corresponden a grupos existentes. No se duplican figuras ni se cambia HTML/CSS.
- La publicación del WebP sigue pendiente: el asset remoto continúa siendo el blob truncado `662b9d5544cebf14fe07e9a6ccd186e1a5241c43`. La extracción ZIP ahora está disponible localmente; el conector permite crear blobs Git, pero el paso de transferencia del binario al contenido de la acción aún no se ha completado. No declarar reparación productiva.
- Registros V6–V8 actualizados: auditoría commit `0581f2375b61554d42250365e4f87ddbd07d2413`; plan `42e31cb501c16a45c14cc3fb20cedebfab70a165`; Beta `10e1c4e6c246c7e22180d7b23185d262d8a70e8d`; matriz `5339ecd6816588fd1ae28d009c815a8684d57700`; changelog `2e4e65af634df31d3ecc42916d0053cc1f5f40c1`.
- **MAN-CONTENT-PARITY-PART-III-INSPECTION-001:** cotejo de Parte III, párrafos 1–49 (§§9–12), con M3 §3.1.7–3.1.10 completado. Inspección interior/exterior, herramientas/repuesto, registro, comunicación, teléfono, firma y condición previa al inicio están cubiertos. No se requiere cambio productivo.
- Auditoría Parte III commit `ef1d1ee8d173d908b7e1ae369015b258c642ab3a`; plan `505e1edb3d21e360a997d24c07fe40fdcfb7313e`; tareas `fd22ce34981775630897266faa20610c2feeaba1`; Beta `77b6068877563f843a2308e55731456b8e800308`; matriz `fac6715f32ba8de838823d1644785b1a62616ea0`; changelog `7e6cc326f8df54877fdb5ddeff38716ab93596ee`.
- Beta real móvil/escritorio y prueba práctica siguen pendientes; no se marcan PASS.
- **Siguiente tarea:** cotejar Parte III sección VI (consideraciones pre-instalación) con M3/M2/M5: voltaje operativo 12/24 V, configuración de baterías, selección de relé, métodos de verificación y advertencias de cableado/coaxial/fibra óptica. Revisar cada instrucción eléctrica contra fuente y normas de seguridad; no generalizar pinouts ni recomendar desconexión de batería.
- Checkpoint actualizado desde HEAD `7e6cc326f8df54877fdb5ddeff38716ab93596ee`.




## MAN-CP-MAN-ELECTRICAL-CONTENT-102-PARTEII-V5-IMG-001 — cotejo visual primario completado (2026-12-05)
- HEAD de inicio: `77c533603a64655c639e9e5ad94ceb868e0811c3`; HEAD documental previo: `ee3480127147a21639bf671bb58b48e8c9c02e0c`; rama `redesign/manual-ux-2026-11-30`; `main` protegida en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`.
- Fuente primaria image18–image24 recuperada del artifact `15933803623`; tamaños y SHA-256 coinciden con el inventario de auditoría. WMF/EMF convertidos únicamente en copias de inspección.
- Correspondencias visuales confirmadas con los siete recursos existentes de M3: image18 llave/tablero; image19 freno de estacionamiento; image20 pedal; image21 cambio manual; image22 selector automático; image23 posiciones LOCK/ACC/IGN/START; image24 botón Start/Stop. No se detectan omisiones visuales relevantes ni marcas de agua visibles; no se modifican HTML/CSS/assets.
- Smart Key continúa condicionado a instrucciones OEM; no se adopta secuencia fija de pulsaciones de la presentación derivada.
- Auditoría, plan, Beta, matriz, changelog y registro Tareas_activas_36 actualizados. Commits documentales: `914245400b4094180fe664623c44eebc60ee5f35`, `9e2ea45e69436432707553c1de59627609583c0d`, `32e8a30a3d509c33a7b40e4c3c9685c8685d728e`, `e22f10b93e2b42feb56205837ca7bc0ecbabecc5`, `ee3480127147a21639bf671bb58b48e8c9c02e0c`, `b6d7a93c6fb1a034f3166084d5dd06e689a19a4e`.
- Beta responsive móvil/escritorio y prueba práctica supervisada siguen pendientes; no se declaran ejecutadas.
- La tarea independiente `MAN-IMG-ASSET-TESTIGOS-001` sigue abierta solo por publicación del WebP primario; image25 y candidato están verificados localmente, pero la transferencia binaria al repositorio sigue sin ruta directa en el conector.
- Próximo: resolver publicación binaria de image25 sin alterar `main`; después continuar con la siguiente brecha no bloqueada de las fuentes Parte II.
- Checkpoint actualizado desde HEAD `b6d7a93c6fb1a034f3166084d5dd06e689a19a4e`.




## MAN-CP-MAN-IMG-ASSET-TESTIGOS-001 — cotejo de medios y revisión responsive estática (2026-12-05)
- HEAD de inicio verificado: `5ec6fde963f09a5ed866ce10f8f0e89062ce4114`; rama `redesign/manual-ux-2026-11-30`; base protegida `main` en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`. Comparación: 2,493 commits ahead / 4 behind; no se sincroniza ni modifica main.
- Fuente primaria image25 extraída del artifact `15933803623`: 148,181 B, 889×523, SHA-256 `e465472c14e16dfd91019d3e76a0aa5ad5bb30ba39c7db5e65540183e3444609`. Se verifican los siete testigos y la precaución integrada.
- WebP candidato reproducido desde image25 con calidad 88/método 6: 33,328 B, SHA-256 `34993f9c6f61961aa42478df4864379851365a22d39e49cac8fdfd3e0f1231ae`; decodificación PASS, RIFF declarado = 33,328 B, dimensiones 889×523 y revisión visual PASS.
- Cotejo visual de image26–image30 contra el bloque vigente de M3: image26 corresponde al diagrama del habitáculo ya publicado como `m1_inspeccion_de_vehiculo_12.png`; image27=image29 son el mismo grupo de seis funciones ya representado por `m1_inspeccion_de_vehiculo_14.png`; image28=image30 son el mismo grupo de controles ya representado por `m1_inspeccion_de_vehiculo_15.png`. No se detecta una brecha que justifique duplicar esos grupos.
- M3 HTML conserva la referencia/alt de testigos y las tres figuras ya existentes. CSS revisado: `.dashboard-warning-layout` usa grid adaptable, ancho máximo 680 px, columna lateral de 96 px (72 px hasta 480 px), y la imagen se ajusta al 100% sin alterar proporción. La revisión es estática; no equivale a prueba real en navegador/dispositivo.
- El WebP primario aún no se publicó: el conector GitHub disponible no expone una acción de transferencia directa de archivo binario y no se simula un commit de asset. El blob productivo truncado `662b9d5544cebf14fe07e9a6ccd186e1a5241c43` permanece sin cambios. No se modificaron HTML/CSS ni recursos productivos.
- Estado: fuente primaria y candidato validados; cotejo de image26–30 sin duplicación completado; publicación binaria y Beta responsive real pendientes. Auditoría/plan/tareas/Beta/matriz/changelog previos conservan sus registros; actualizar con el cierre de publicación.
- Próximo: resolver una ruta de transferencia binaria compatible, reemplazar el WebP manteniendo respaldo, inspeccionar el diff/Code Review y ejecutar revisión visual móvil/escritorio; después continuar con la siguiente brecha no bloqueada de las fuentes Parte II.
- Checkpoint actualizado desde HEAD `5ec6fde963f09a5ed866ce10f8f0e89062ce4114`.




## MAN-CP-MAN-IMG-ASSET-TESTIGOS-001 — fuente primaria recuperada (2026-12-05)
- HEAD de inicio: `f321836b402e3374e2cfd2dd4fe603496bd2285a`; rama `redesign/manual-ux-2026-11-30`; `main` protegida en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`. No se modificó main ni se sincronizó la divergencia.
- Artifact GitHub Actions `15933803623` recuperado. Se extrajo DOCX Parte II image25 y se confirmó el hash primario registrado: 148,181 B, 889×523, SHA-256 `e465472c14e16dfd91019d3e76a0aa5ad5bb30ba39c7db5e65540183e3444609`.
- Candidato WebP local desde image25: 33,328 B, SHA-256 `34993f9c6f61961aa42478df4864379851365a22d39e49cac8fdfd3e0f1231ae`; siete testigos + precaución integrada preservados; decodificación y RIFF PASS.
- Image26–30 recuperadas. image27=image29 (622,800 B, 979×567, SHA-256 `f41d1f489e5a24a39fb2495b0c3e6949c725616e4666148bf081e8735cb2cf02`); image28=image30 (334,942 B, 711×403, SHA-256 `10f1e7f6c980d443cb2e0d8d7213f03510e41cd9c3d67892fa891a0ad045dab9`). Image26: 306,804 B, 923×635, SHA-256 `c2f882e0a7381f5717e4fbce3f929041151517e7bfcd9bc88e07035d61bb7d69`.
- La fuente primaria image25 ya está recuperada; el WebP candidato aún no se publicó. El asset productivo de rama sigue truncado (blob `662b9d5544cebf14fe07e9a6ccd186e1a5241c43`).
- Auditoría, plan, tareas, Beta, matriz y changelog actualizados. Beta responsive pendiente.
- Próximo: resolver transferencia binaria y publicar el candidato WebP; después cotejar image26–30 con M3 y revisar responsive sin duplicar grupos.
- Checkpoint incluido en este commit documental.



## Cierre — MAN-ELECTRICAL-CONTENT-102-PARTEII-V4-IMG-001 (2026-12-05)
- HEAD de inicio: `7d2a0013a51a04e3c8dcec56412f2a2b9d6c095a`; instrumentación: `47256df0271c0414e90407c79aed9d46e891e89c`.
- Workflow `47562891291` SUCCESS; artifact selectivo `15951076975`; PNG 9,103,894 bytes, 2398×3198 px, SHA-256 `95ea05805a1dd07ea80b10f4109e0a5242c2d566bb9bd77c868977fb1722666a`.
- Cotejo visual directo con WebP M3 blob `c3e71059d3939709c47431ac5ae56ef46aa4db50`: título, objetivo, ilustración, ocho componentes, pertenencias y registro obligatorio coinciden en contenido y orden; sin omisiones/añadidos observados.
- El OCR TSV mezclaba texto adyacente de encendido; no corresponde al contenido de image17 V.4. Encendido sigue en M3 §3.1.6/V.5.
- Decisión: conservar recurso actual; sin cambios productivos. Cotejo de figura V.4 cerrado; Beta responsive/práctica independiente pendiente.
- Próxima brecha: Parte II V.2 / M3 §3.1.6.1, figura `word/media/image15.png` contra `m3_identificacion_vehiculo.webp`; auditoría/plan iniciados.





## MAN-CP-MAN-EDITORIAL-GPS-COMMANDS-001 — cierre verificado (2026-12-05)
- HEAD de inicio: `91f344b289b4b3e9946c6e68c4f8df6887226813`; rama de trabajo `redesign/manual-ux-2026-11-30`; base protegida `main` sin modificaciones.
- Implementación original en commit `77b3320e5c31fe84950c327c3a074159463a5ec0`: retiro exclusivo del bloque de configuración SMS y comandos AT no universales de M1.
- Revisión del HEAD actual: M1 conserva continuidad entre «Diferenciación de Usos» y «GPS vs. Rastreador»; definiciones generales IMEI/ICCID y contenido posterior permanecen. Búsqueda literal en M1–M10: 0 ocurrencias de `AT+APN`, `AT+SERVER`, `AT+REPORT` y «Configuración vía SMS».
- QA del commit de implementación: workflow Chromium run `47135012339` SUCCESS; axe, navegación/teclado y responsive SUCCESS. Regresión posterior: Nu HTML Checker run `47522222484` SUCCESS (0 errores/0 warnings); QA visual run `47541808858` SUCCESS; Pages run `47542200843` SUCCESS.
- Auditoría y plan actualizados para corregir su estado contradictorio. MAN-EDITORIAL-GPS-COMMANDS-001 COMPLETADA. Sin cambios productivos adicionales en este cierre.
- Próximo: revisar la tarea Beta M11 y los demás pendientes manuales sin simular pruebas de navegador/dispositivo.




## MAN-CP-MAN-BETA-TESTS-M11-001 — reconciliación de alcance (2026-12-05)
- HEAD de inicio: `0e460f37c9f4ddc641883c86227653e1290bb4e2`; rama `redesign/manual-ux-2026-11-30`; `main` protegida.
- La auditoría del 2026-12-03 indicaba dos visores PDF embebidos. El historial de M11 muestra el commit `4063dceb7fcea7e2af7fe5077b604acb8c37a153` («retirar visor PDF del ST-907») el 2026-12-03; el HTML vigente no contiene `iframe`, `.pdf` ni enlaces de visor.
- M11 vigente contiene la figura local `../assets/images/imagen%20st907_referencia_arnes2.png`, con texto alternativo y pie descriptivos. La prueba Beta debe comprobar carga/legibilidad de esa figura, presentación responsive y continuidad del contenido, no el renderizado de PDFs inexistentes.
- QA automatizada actual: responsive 149/149 en matriz de ocho anchos (run `47527518399`); QA visual posterior run `47541808858` SUCCESS, incluyendo axe/navegación/responsive; Pages `47542200843` SUCCESS. Estas ejecuciones no sustituyen prueba manual en navegador/dispositivo.
- **Estado:** alcance estático reconciliado; aceptación Beta real pendiente de ejecución humana. No se sustituye la figura ni se modifica producción.




## MAN-CP-MAN-BETA-TESTS-M11-001 — reconciliación final de lista Beta (2026-12-05)
- HEAD base: `ad19a75696410d56364148a3b1f7b87c77ce2d4a`; rama `redesign/manual-ux-2026-11-30`; `main` no modificada.
- Corregida la lista Beta: M11 tiene una única figura local del arnés ST-907, no dos imágenes estáticas ni visor PDF. Se mantienen pruebas manuales de carga, ampliación, legibilidad, proporción, tabla de pines y responsive.
- Auditoría estática: cero iframe/rutas PDF en M11; una figura local con alt y figcaption.
- QA: responsive 149 ejecuciones/0 incidencias (run `47527518399`); QA visual `47541808858` SUCCESS; Pages `47542200843` SUCCESS.
- Estado: reconciliación documental completada; aceptación Beta física/navegador real pendiente. Sin cambios productivos.
- Próximo: continuar tareas activas no bloqueadas; no marcar como ejecutada la aceptación Beta manual.




## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE18 — Parte V / fusibles (2026-12-05)
- HEAD de inicio: `b61b4e5edef9037101d6a428448a7768e8621c76`; rama `redesign/manual-ux-2026-11-30`; `main` protegida.
- M7 §7.5 ampliado con pasos de localización de cajas, lectura de leyendas, distinción entre fusible/relé/módulo y límites del ejemplo Ford Territory 2025.
- Se cotejó con Parte V y PDF páginas 63–68. La información base de comportamiento de bomba y criterios de ignición ya estaba presente; se evitó duplicarla.
- Imágenes originales identificadas por metadatos, pero sus binarios no están disponibles en los medios de la rama. Integración visual pendiente de recuperación de originales.
- Revisión estática/manual focalizada; no se ejecutaron suites locales ni GitHub Actions.
- **Estado:** texto integrado; imágenes pendientes. Próximo: recuperar los binarios originales de Parte V y después continuar con el siguiente bloque fuente no integrado.




## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE19 — Parte V / bomba e ignición (2026-12-05)
- Sesión: MAN-20261205-S01. Rama: `redesign/manual-ux-2026-11-30`; base protegida `main` intacta (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`).
- HEAD de inicio real: `190b975bf6cafee581483eadbb11ec9879867439` (el checkpoint anterior apuntaba a un commit anterior; se verificó la referencia remota antes de continuar).
- Tarea: MAN-ELECTRICAL-CONTENT-102, lote 19. Fuente: Parte V DOCX §§6.5.2–6.5.3; artifact 15596249451 / run 46871152142 / SHA-256 `72f654a610a28087df2d87b1ddb1dd4345e880eee91f281812cc39e95504f375`.
- Archivo productivo: `modulos/modulo7.html`. Backup exacto previo: blob `ac6d43ff76d4df4b62e4322c9800601fd9c7e358`.
- Implementación: se añadieron los comportamientos de alimentación de bomba tradicional, tipo ignición y temporizada; reconocimiento de IGN/IG1/IG2; ejemplo Ford Territory 2025 limitado a RY02 y F29 10 A. No se añadieron procedimientos de corte exploratorio, puentes, pinouts ni colores.
- Medios: image5/image6 excluidas por marca de agua; image7 Kia sin año/modelo; image15–17 inspeccionadas como ejemplo Ford Territory 2025; integración binaria y revisión de procedencia pendientes.
- Pruebas: revisión estática/manual del fragmento, cotejo textual y visual de medios. No se ejecutaron suites locales ni Actions.
- Estado: texto complementario implementado; imágenes pendientes. Próximo: resolver integración binaria/procedencia de image15–17 y continuar con la siguiente brecha fuente no bloqueada.




## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE20 — Parte V / bloqueo y motocicletas (2026-12-05)
- HEAD de inicio: `0d513cee25f78d835de88245fe14587ac5501487`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`). Lote anterior Lote19: commit `0d513cee25f78d835de88245fe14587ac5501487`.
- Fuente: Parte V DOCX §§6.5.4–6.5.5; artifact 15596249451 / run 46871152142.
- Archivo productivo: `modulos/modulo7.html`; backup exacto: `f19f802ea64c3a9162c35d0151750b1a33384887` (blob previo `f19f802ea64c3a9162c35d0151750b1a33384887`).
- Implementación: diferencia entre START y alimentación del switch; ubicación orientativa de fusilera; Kill Switch; precaución sobre señal Shock; acceso a paneles/tanque; EFI y ejemplo Honda Africa Twin 2022 FUEL PUMP 10 A, no extrapolable.
- Medios: image22, image25–28, image30–31 inspeccionadas; image23 excluida como pinout genérico; image29 QR no verificable. No se publican asignaciones de colores ni diagramas universales.
- Pruebas: cotejo textual, inspección visual de medios y revisión estática del fragmento; no se ejecutaron suites locales ni Actions.
- Estado: texto integrado; medios pendientes. Próximo: seguir con la siguiente brecha fuente de Parte V no integrada y revisar las imágenes publicables sin detener el desarrollo.




## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE21 — Parte VII / desinstalación y reactivación (2026-12-05)
- HEAD de inicio: `c00947caf2afe52149c13d441f75342763956976`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`). Lote20: `c00947caf2afe52149c13d441f75342763956976`.
- Fuente: Parte VII DOCX, secciones VIII (desinstalación) y IX (reactivación), artifact 15596249451 / run 46871152142.
- Archivo productivo: `modulos/modulo9.html`; backup exacto: `ed8624efcdf9fee70fe7e8ede50201e3a66aa15a` (blob previo `ed8624efcdf9fee70fe7e8ede50201e3a66aa15a`).
- Implementación: M9 §9.4 desinstalación y §9.5 reactivación. Se documentan localización, inventario, restauración de circuitos, pruebas, OT, evidencia, notificación a Monitoreo, evaluación de unidad, REC, autorización de reprogramación y cierre.
- Privacidad: no publicar IMEI/SIM ni fotos identificables; resguardo solo en sistemas internos autorizados.
- Matriz: filas 367–464 y 465–481 actualizadas de ausentes a implementadas en texto.
- Pruebas: cotejo documental y revisión estática del HTML; sin suites locales ni Actions.
- Estado: texto implementado; prueba Beta de navegación/lectura pendiente. Próximo: continuar con pruebas de instalación/monitoreo y demás brechas Parte VII.




## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE22 — Parte VII / pruebas manuales y Monitoreo (2026-12-05)
- HEAD de inicio: `ceef54ebf90a9149018501f9d57a8c1fc3691842`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`). Lote21: `ceef54ebf90a9149018501f9d57a8c1fc3691842`.
- Fuente: Parte VII DOCX, pruebas de funcionamiento 144–155 y Monitoreo 204–227; artifact 15596249451 / run 46871152142.
- Archivo productivo: `modulos/modulo4.html`; backup exacto: `61aea080354dadb416cf184643d9bcfb6a28a70e`.
- Implementación: M4 §4.4.1 incorpora comunicación y GNSS al checklist; separa resultados por función instalada y advierte que LED no acredita ubicación. M4 §4.4.6 ya contiene flujo de coordinación remota.
- Matriz y Beta: actualización pendiente para el siguiente checkpoint.
- Pruebas: cotejo fuente y revisión estática; no se ejecutaron suites locales ni Actions. Beta física de funciones sigue pendiente.
- Próximo: actualizar matriz/Beta, revisar puesta en marcha/estados LED y campos de OT; continuar Parte VII.




## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE23 — Parte VII / autodescarga de batería (2026-12-05)
- HEAD de inicio: `e3c3bf26a6bb09eb09373836f8cf3de227b4cfc4`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`). Lote22: `e3c3bf26a6bb09eb09373836f8cf3de227b4cfc4`.
- Fuente: Parte VII DOCX, estado de batería/autodescarga 806–829; artifact 15596249451 / run 46871152142.
- Archivo productivo: `modulos/modulo8.html`; backup exacto: `a41e830800a0b30c1c651598170ba647b1de8835`.
- Implementación: M8 §8.4.5 incorpora la comprobación de autodescarga de 24–48 h con condiciones de banco y autorización OEM; advierte sobre desconexión de batería en el vehículo y exige confirmar con prueba de capacidad/conductancia.
- La tabla de 0,58 mA, comparación 180/35/145 mA y tablas de tensión/carga ya estaban implementadas; no se duplicaron.
- Matriz de trazabilidad: pendiente de reconciliación en el siguiente commit.
- Pruebas: cotejo de fuente y revisión estática; sin suites locales ni Actions.
- Próximo: actualizar matriz y continuar con los bloques restantes de diagnóstico Parte VII.




## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE24 — Parte VII / protección y reinstalación (2026-12-05)
- HEAD de inicio: `cefa5af16f4971e4ae7bbe9e319ec64bb89f110e`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`). Lote23: `cefa5af16f4971e4ae7bbe9e319ec64bb89f110e`.
- Fuente: Parte VII DOCX §§8.5–8.7; artifact 15596249451 / run 46871152142.
- Archivo productivo: `modulos/modulo4.html`; backup exacto: `315762ce25d713a671e284dd79a3651b2311b290`.
- Implementación: M4 §§4.4.2–4.4.4 amplía ocultamiento, accesibilidad de mantenimiento, recorrido del arnés, protección de conectores, reinstalación de paneles y verificación de mecanismos/funciones.
- Pruebas: cotejo documental y revisión estática; sin suites locales ni Actions. Beta física pendiente.
- Próximo: actualizar matriz y continuar con requisitos de aceptación y brechas de diagnóstico de Parte VII.




## MAN-CP-MAN-ELECTRICAL-CONTENT-102-TRAZABILIDAD-PARTEVII-2026-12-05
- HEAD de inicio: `e30b5fb6831719807cd9d0985d923e565e22af5d`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`).
- Reconciliación documental de lotes 21–24: M4 pruebas/OT/Monitoreo/protección/reinstalación; M9 desinstalación/reactivación; M8 diagnóstico de dispositivo/reclamos/batería.
- Se actualizó la sección de estado vigente en `Matriz_trazabilidad_fuentes_web.md`; las notas históricas anteriores se conservan.
- Beta manual: puntos M4/M8/M9 agregados, todos pendientes de ejecución física; no se simulan como PASS.
- Pendientes: criterios de aceptación 305–366, estados LED por modelo/firmware, pinouts OEM y valores contradictorios. Próximo: continuar con aceptación de instalación y no reabrir bloques ya cubiertos.




## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE25 — Parte VII / criterio de aceptación (2026-12-05)
- HEAD de inicio: `3fec7722db2a24236df7faf6bb04f26358916a36`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`).
- Fuente: Parte VII DOCX §§8.8–8.9; artifact 15596249451 / run 46871152142.
- Archivo productivo: `modulos/modulo4.html`; backup exacto: `b981d70b70d94340698d1b2260f199ce4b148c62`.
- Implementación: nuevo M4 §4.4.8 consolida criterio de aceptación por seguridad, electricidad, arnés, componentes, integridad física, pruebas, documentación y limpieza. §4.4.6 aclara que pruebas obligatorias pendientes/fallas sin corregir impiden declarar la instalación aprobada.
- Matriz/Beta: actualización pendiente en el siguiente checkpoint.
- Pruebas: cotejo fuente y revisión estática; sin suites locales ni Actions.
- Próximo: continuar con la siguiente brecha Parte VII y actualizar trazabilidad.




## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE25-CIERRE (2026-12-05)
- Commit de implementación: `ab5fb66311899da4d6cd0a8a838ad8801ebf2681` en `redesign/manual-ux-2026-11-30`; `main` sigue protegida.
- M4 §4.4.8 implementado y §4.4.6 alineado con criterio de aceptación de Parte VII §§8.8–8.9.
- Matriz 305–366 actualizada a implementado en texto; Beta incluye verificación manual pendiente.
- No se ejecutaron pruebas físicas ni se marca aceptación Beta.
- Próximo: auditar la brecha 515–592 de diagnóstico de instalación/relé/periféricos, sin añadir pinouts ni procedimientos OEM no verificados.




## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE26 — Parte VII / no arranca tras bloqueo (2026-12-05)
- HEAD de inicio: `467341e8fe9b99d519d39fa0e18ac5f92ccc2245`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`).
- Fuente: Parte VII DOCX, fallas de instalación 515–592; artifact 15596249451 / run 46871152142.
- Archivo productivo: `modulos/modulo8.html`; backup exacto: `8722422c83ceaaca129bb32cd65b138585027cc1`.
- Implementación: M8 §8.3 incorpora flujo de parada/escalamiento ante no-arranque después de prueba de bloqueo, consulta de fusibles OEM, comprobación segura, reemplazo de igual tipo/amperaje y derivación.
- Bloqueado/no incorporado: pinout 87a e instrucción de invertir terminales; requiere validación de la configuración específica.
- Pruebas: cotejo documental y revisión estática; sin suites locales ni Actions.
- Próximo: actualizar matriz/Beta y continuar con fallas de instalación/periféricos no bloqueadas por pinout OEM.




## MAN-CP-MAN-ELECTRICAL-CONTENT-102-TRAZABILIDAD-LOTE25-26 (2026-12-05)
- HEAD de inicio: `e47c8c5b98e7fadb6ba0e2f7501489e035d714d4`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`).
- Lote25: M4 §4.4.8 criterio de aceptación y §4.4.6 cierre condicionado; matriz 305–366 implementado.
- Lote26: M8 §8.3 diagnóstico seguro de no-arranque después de bloqueo; matriz 515–592 parcial con pinout 87a e inversión genérica excluidos.
- Beta manual actualizada; ninguna prueba física se marca ejecutada.
- Próximo: continuar con causas de instalación/periféricos sin pinouts no validados y revisar estados LED únicamente cuando se identifique modelo/firmware.




## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE27 — PDF páginas 63–68 / localización de bomba (2026-12-05)
- HEAD de inicio: `b8b801cae07d865437703da849b6281767071448`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`).
- Fuente: Manual Borrador.pdf, páginas 63–68; Parte V DOCX §§6.5.2–6.5.3; artifact 15596249451 / run 46871152142.
- Archivo productivo: `modulos/modulo7.html`; backup exacto: `59c854809cce87b335cd90d36982e9db141d9267`.
- Implementación: M7 §7.5 amplía la localización de fusibles/relés de bomba, consulta de diagrama OEM, identificación por variante, acceso a fusilera, recorrido de arnés y restricciones de continuidad.
- No se añadieron cortes, pinouts, colores, pruebas en vivo ni simulación manual de pestillos.
- Próximo: actualizar matriz/Beta, integrar medios originales aprobados y continuar cotejo PDF.




## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE28 — PDF páginas 74–76 / motocross 2T (2026-12-05)
- HEAD de inicio: `e8b7d8594cb7537cd2901290b83170c20714ae98`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`).
- Fuente: Manual Borrador.pdf páginas 74–76; Parte V DOCX §§6.5.5–6.5.6.
- Archivo productivo: `modulos/modulo9.html`; backup exacto: `f8db617f565e57ed347842ab50292078033c467f`.
- Implementación: M9 §9.1 especifica restricción para motocross de competición 2T sin DC/batería compatible y alternativa GPS Móvil.
- No se añadieron procedimientos eléctricos específicos de CDI/bobina ni pinouts.
- Próximo: actualizar matriz/Beta y continuar cotejo PDF.




## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE29 — PDF páginas 97–98 / coordinación Monitoreo (2026-12-05)
- HEAD de inicio: `2abc2a037e666467a7daa9005913b155ffd89f9f`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`).
- Fuente: Manual Borrador.pdf páginas 97–98; Parte VII §8.4.
- Archivo productivo: `modulos/modulo4.html`; backup exacto: `242098d632d9e2191f8aaa772e7485853db687fa`.
- Implementación: M4 §4.4.6 añade modelo de mensaje con campos editables y referencia de ubicación/puntos cercanos para comparación GNSS.
- Privacidad: datos identificables solo en canales/sistemas corporativos autorizados.
- Próximo: actualizar matriz/Beta y continuar revisión del PDF.




## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE30 — PDF páginas 109–115 / revisión por falla (2026-12-05)
- HEAD de inicio: `93a040f1d099ff8eaebdb2d0b20bdc6292a35034`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`).
- Fuente: Manual Borrador.pdf páginas 109–115; Parte VII sección X.
- Archivo productivo: `modulos/modulo8.html`; backup exacto: `f82d7cb91f7a60a4257d41ca9872334552fae297`.
- Implementación: M8 §§8.2–8.3 amplía REC, señal IGN/movimiento falso, botón de pánico y causas externas al GPS.
- No se incorporan pinouts, colores, pruebas de corte ni reparación mecánica fuera de competencia.
- Próximo: actualizar matriz/Beta y continuar cotejo de las páginas restantes del PDF.




## MAN-CP-MAN-ELECTRICAL-CONTENT-102-COBERTURA-PDF-63-115 (2026-12-05)
- HEAD de inicio: `bc64085d34cdac93702fb4dd9b3e437e5fd529d7`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`).
- Reconciliación PDF 63–115: M7 §7.5 (bomba/ignición); M9 §§9.1/9.3/9.4/9.5 (restricciones, desinstalación y reactivación); M4 §§4.4.1–4.4.8 (pruebas, Monitoreo, protección, aceptación); M8 §§8.2–8.4 (diagnóstico).
- Matriz de trazabilidad y Beta actualizadas. Pruebas físicas permanecen pendientes; no se marcan PASS.
- Medios candidatos: image15–17 Ford Territory 2025 e image31 Honda Africa Twin 2022; integración binaria pendiente. image5/6 excluidas por marca de agua; diagramas de pinout no se generalizan.
- Próximo: resolver incorporación de medios, identificar LED por modelo/firmware y seguir con los archivos fuente Word/PDF aún no cotejados.




## MAN-CONTENT-PARITY-PART-I-001 — precisión GNSS y glosario (2026-12-05)
- HEAD de inicio: `13dd691e142cae945251f20b166fac8de5c5d632`; rama `redesign/manual-ux-2026-11-30`; `main` protegida, sin cambios en esta tarea.
- Fuente: `Manual Borrador_parte I.docx`, §§1.1–1.3 y términos GNSS/A-GPS/IMEI/ICCID; extracción cotejada en artifact `fuentes-texto-trazabilidad`, run `47522657129`, artifact `15933674195`.
- Archivo productivo: `modulos/modulo1.html`; backup exacto: blob `c4a427dc75945600818d3421c263a0c7c470aab7`.
- Implementación: M1 §1.1.2 corrige «triangulación» por trilateración, explica el cálculo con tiempos/distancias satelitales y distingue GNSS de las constelaciones GPS, GLONASS, Galileo y BeiDou. Se aclara el papel auxiliar de A-GPS sin atribuir a la red celular el cálculo de posición.
- Glosario M1 incorpora GNSS, trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID, con nota de tratamiento de identificadores por canales autorizados.
- No se alteran pines, cableados, procedimientos eléctricos ni datos de conexión de equipos.
- Revisión: cambios textuales localizados y anclas HTML verificadas; Beta visual/lectura y cotejo editorial pendientes. No se declara prueba física ni accesibilidad manual.
- Próximo: continuar cotejo Parte I–II, especialmente diferencias de pinout por modelo, y revisar herramientas/recepción en Partes III–V.



## MAN-CONTENT-PARITY-PART-II-001 — capacidades y seguridad de conectores (2026-12-05)
- HEAD de inicio: `f89ff1b12a15252a2d231f32f4bf2a2fa13d2da7`; rama `redesign/manual-ux-2026-11-30`; `main` no modificada.
- Fuente: `Manual Borrador_parte I.docx`, Parte II, párrafos 199–228 y secciones GV58LAU/GV75W; artifact `15933674195`, run `47522657129`.
- Archivo productivo: `modulos/modulo2.html`; backup exacto: blob `7468584ab01020cddd5675eb37e2e11ac881c069`.
- Implementación: M2 explicita las cuatro áreas funcionales de la fuente (localización, alertas/conducción, comunicación/seguridad y telemetría/sensores) y aclara que dependen del modelo, accesorios y configuración.
- Seguridad: se elimina la instrucción genérica de suprimir el conector GV75W y empalmar directamente; se indica detener y solicitar conector/arnés compatible o procedimiento aprobado. Se sustituye la secuencia universal de conexión por color en GV58LAU por referencia a ficha técnica y secuencia del fabricante.
- Revisión: cambios textuales exactos y HTML estático; pinouts existentes no se han ampliado ni generalizado. Beta visual y verificación de hardware pendientes.
- Próximo: continuar cotejo de Parte II, revisar periféricos y avanzar a Parte III herramientas.



## MAN-CONTENT-PARITY-PART-III-001 — medición segura de corriente (2026-12-05)
- HEAD de inicio: `7f8dd7928e780b180715c23795815a4f22075ced`; rama `redesign/manual-ux-2026-11-30`; `main` protegida.
- Fuente: `Manual Borrador_parte I.docx`, Parte III, párrafos 423–444; artifact `15933674195`, run `47522657129`.
- Archivo productivo: `modulos/modulo5.html`; backup exacto: blob `b97bd50176a3beedd4f809930229bf61559afde8`.
- Implementación: M5 distingue mediciones de resistencia/continuidad (circuito desenergizado) de medición de corriente (circuito energizado y multímetro en serie). Añade límites de rango, bornes, fusible interno, prohibición de colocar el amperímetro en paralelo con batería, exclusión de corrientes de arranque y restauración de la punta roja al borne V/Ω.
- La medición de consumo en reposo queda condicionada a tiempos y estados definidos por el fabricante del vehículo.
- Revisión: bloque HTML localizado y advertencia corregida; no se realizaron mediciones físicas ni pruebas Beta.
- Próximo: continuar con las herramientas restantes de Parte III y el cotejo de las Partes IV–VI.



## MAN-MEDIA-FUEL-IGNITION-001 — identificación de figuras OEM fuente (2026-12-05)
- HEAD de inicio: `1fa86e0be3cb2865c24f58d970490c6241d6d3f0`; rama `redesign/manual-ux-2026-11-30`; `main` protegida.
- Fuente: `Manual Borrador_parte V.docx`, mapa `docx_image_context.tsv`, artifact `15933674195` / run `47522657129`; medios extraídos del artifact `15933803623`.
- Archivo productivo: `modulos/modulo7.html`; backup exacto: blob `5c63205cd5708a0bd1a34aa4cf651d3f6811ca7f`.
- Revisión visual: image15 = tabla de relé Ford Territory 2025, RY02 relé de encendido n.º 1; image16 = tabla/diagrama Ford Territory 2025, F29 10 A fusible principal de encendido; image31 = fusilera Honda Africa Twin 2022, FUEL PUMP 10 A.
- M7 incorpora el contexto textual específico y limita los datos a esos modelos/años. No extrapolar ubicación ni amperaje a otros vehículos.
- image17 (foto de caja Ford) queda pendiente de validar correspondencia exacta con el diagrama antes de publicación. image5/image6 siguen excluidas por marcas de agua.
- Los binarios image15/image16/image31 todavía no se han incorporado al árbol del sitio; pendiente el flujo de transferencia/publicación de medios. La revisión visual confirma contenido, no calidad final responsive en el manual.
- Próximo: resolver integración de los tres binarios y después revisar visualmente M7 en móvil/escritorio.




## MAN-SOURCE-MIGRATION-NO-PDF-003 — M11 con medios independientes
- Las figuras M11 se generan desde image2.jpeg (unidad/arnés) e image3.png (formulario) del DOCX ST-907; el texto operativo permanece como HTML. No se usan páginas PDF renderizadas. QA pendiente.




## MAN-MODULE-JC371-001 — M12 integrado
- Se genera modulos/modulo12.html desde el DOCX fuente, con 18 secciones, 29 referencias de imagen y 28 WebP únicas.
- Inventario y SHA-256: documentos/gestion/Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md.
- QA pendiente; ubicación de montaje no se declara definitiva.




## MAN-WORD-MIGRATION-002-PARTE-IV-MOTO
- M4 incorpora configuración de relé para motocicletas con pulso negativo, dos imágenes originales del DOCX y advertencias de aplicación por modelo.
- Auditoría: documentos/gestion/Auditoria_MAN-WORD-MIGRATION-002-PARTE-IV-MOTO.md. Respaldo temporal no versionado.
- QA responsive, navegación y axe pendientes.





## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.





## MAN-CP-MAN-CONTENT-PARITY-PART-III-PREINSTALL-001 — cierre estático (2026-12-05)
- HEAD previo a esta etapa: `62e09507038b3cde5ae8dedda9a9ec979ca99ec2`; rama `redesign/manual-ux-2026-11-30`; `main` no modificada.
- Auditoría/plan: `256bbe52323be1fdcba92048ae509aeb8108f402` / `ddb8b4f59ac1e514943837ecbf5af52108afc93a`; cierre de auditoría/plan: `3c43222bbea8bebedd3d4fed01d317af31e7d60e` / `7cef89dffdae3fba20cfec9c1239c2715730c5a1`.
- Respaldos inmutables: M3 `5973ec12135cc5ed603680f1ee6393ad7cf44d41`; M5 `94901a907a0986001a7b9e0efb8d795a68903040`.
- M3 commit `a0cea03696a62249ccd1bdbb789096dfbc3574fb`: desconexión de batería deja de ser una prohibición absoluta; se indica no desconectar automáticamente y consultar procedimiento OEM según tarea, distinguir mediciones energizadas/aislamiento y respetar límites SRS/airbag/líneas sensibles. Se conservan advertencias específicas Honda y escalamiento sin conducir el vehículo.
- M5 commit `620c60ecf4136b7b28571f7e50cfa7a9c7f2ca4e`: añadido criterio para no identificar CAN/coaxial/fibra óptica solo por apariencia; confirmar etiquetas/conectores/diagrama OEM y detener/escalar si no hay certeza.
- Cobertura sin cambios: 12/24 V, serie/paralelo y capacidad Ah, medición con multímetro y selección de relé por voltaje. No se adopta el brillo del probador de línea como medición.
- Code Review: PASS; diff limitado a un párrafo M3 y un elemento de lista M5. HTMLParser en ambos fragmentos: PASS. Beta de navegador/vehículo y validación OEM concreta: pendiente.
- Registros: tareas `35f95e7302ffefd09c2bae511bb49e3441f9fd73`; Beta `55ecddaf11e4351d926901373ef0b9abe29faa68`; matriz `61f1d478f60f75fc78021118f20194fbe52f6768`; changelog `4e8f5214bb286e7f6b994957b914efe0afc79a82`.
- **Siguiente:** Parte III, sección VII — desmontaje de paneles y ensamble de arnés. Cotejar herramientas plásticas, clips/tornillos, conectores, almacenamiento de piezas, daños accidentales, configuración de arnés y conexiones principales; mantener restricciones de SRS, CAN, especificaciones OEM y no generalizar colores/pinouts.
- Checkpoint actualizado desde HEAD `4e8f5214bb286e7f6b994957b914efe0afc79a82`.




## MAN-CP-MAN-CONTENT-PARITY-PART-III-INSTALL-001 — inicio (2026-12-05)
- HEAD al iniciar: `fb3f9994269758c2458491af506dcd6fbd3d3c86`; rama `redesign/manual-ux-2026-11-30`; `main` protegida.
- Auditoría/plan creados: `1441176f68a6ba233eb8a79a2297cde566cb3480` / `fb3f9994269758c2458491af506dcd6fbd3d3c86`.
- Respaldo M5 exacto previo al cambio: blob `19eb8df5ee828ddcea4113bdab1b4d9175c38b21`.
- Cobertura confirmada: M5 incluye desmontaje seguro de paneles, clips/tornillos, fotografías de orientación, almacenamiento de piezas y reporte de daños; M4 incluye ensamble, empalmes, selección de cable, tendido, fijación y distribución del arnés. No migrar colores, calibres ni puntos de conexión como reglas universales.
- Único cambio previsto: sustituir recomendación genérica de aerosol para clips rígidos por instrucción de no forzar y usar productos solo si fabricante confirma compatibilidad.



## MAN-CP-MAN-CONTENT-PARITY-PART-III-INSTALL-001 — cierre (2026-12-05)
- HEAD de inicio: `74ea7624fa5716ca33541c274ad3ed271b03233f`; rama de trabajo `redesign/manual-ux-2026-11-30`; `main` intacta.
- Auditoría/plan: `1441176f68a6ba233eb8a79a2297cde566cb3480` / `fb3f9994269758c2458491af506dcd6fbd3d3c86`; cierre de auditoría/plan `ce9214da80e853f94b196af08374265a7ef520d5` / `dc51a23393b181a28d27b9e49c1ae56f5df69098`.
- Respaldo M5: blob `19eb8df5ee828ddcea4113bdab1b4d9175c38b21`; M5 cambio commit `d7f076c334f9f18e201599455d3dc1ca027272b5`.
- M5 sustituye el consejo genérico de aplicar aerosol o girar clips rígidos por no forzar, consultar el método OEM y usar solo productos con compatibilidad confirmada para plásticos, acabados y componentes cercanos. Diff de una línea; Code Review y HTMLParser PASS.
- M5 cubre desmontaje, herramientas plásticas, clips/tornillos, fotografías de conectores, almacenamiento y reporte de daños. M4 cubre ensamble, empalmes, selección de cable por corriente/especificación, tendido, fijación y protección del arnés. No se generalizan colores, calibres ni puntos de conexión.
- Registros: tareas `24b55274c56b662b3a403f12d1e30a26bda1dc8f`; Beta `54ad266fb6717f1dc9da8ca8e8026b39ff849f7b`; matriz `47b3aac89ce69e92b2b95c0df53170ee09515edb`; changelog `a86f8937cd3153425520a52dd67fa43a34584120`.
- Beta práctica de desmontaje/reensamble y confirmación OEM de productos compatibles pendientes.
- **Siguiente:** revisar la continuación de Parte III después del párrafo 234 (calibre, empalmes y cableado) y los apartados siguientes del DOCX; cotejar con M4, sin introducir instrucciones universales de color/pinout.
- Checkpoint actualizado desde HEAD `a86f8937cd3153425520a52dd67fa43a34584120`.



## Nota de continuidad — Parte III §VII, subetapa de relés (2026-12-05)
- Durante la lectura continua de la fuente Parte III se confirmó que, después del párrafo 234, siguen selección de calibre/empalmes, advertencia calibre 16/22 y §§2.6–2.8 de configuración del relé, incluidos diagramas y un caso Mitsubishi L200 2025.
- M4 ya contiene ensamble y tendido del arnés con criterios por corriente/especificación, y una referencia de configuración Mitsubishi L200 2025. La siguiente auditoría debe comparar los pines/diagramas de la fuente con M4, verificar que el caso sea estrictamente específico y no convertirlo en procedimiento universal. No aplicar instrucciones de puente/polaridad sin validar documentación OEM y diagrama de la variante.
- El checkpoint previo que decía continuar tras el párrafo 234 se precisa: el siguiente punto exacto es Parte III §§2.5–2.8 (calibres, empalmes y configuración de relé), con prioridad en la revisión de seguridad del relay.




## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE31-RELAY-REVIEW — inicio de corrección complementaria (2026-12-06)
- Auditoría complementaria commit: `4b8dba06385d5a1b77c81d79d947bc56459fb4f3`.
- Hallazgo: M7 §7.1 aún publica topología genérica 30–85/señal negativa 86 y variante Mitsubishi L200 2025 con inversión 30/87a, aunque la decisión LOTE31 excluyó estas instrucciones por falta de evidencia OEM/variante.
- Respaldo exacto M7 antes de modificar: blob `fe0d8b4822591b8debeb35f95d15a429a4d8b935`.
- M4 §4.2–4.3 ya cubre empalmes y terminales; no generalizar calibres 16/22 ni color café. El contenido debe seleccionarse por corriente/especificación del equipo y vehículo.
- Próximo paso: plan complementario y neutralización de las instrucciones/figuras no validadas en M7 §7.1, conservando descripción general del relé y la sección independiente de motocicletas.
- `main` permanece protegida y sin escrituras.

- Plan complementario actualizado: `30d9a8fba80b2589ada85c9f8684cc5a672ca895`; alcance limitado a retirar el pinout genérico y el caso L200 no validados de M7 §7.1, manteniendo las referencias descriptivas y la sección de motocicletas.




## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE31-RELAY-REVIEW — implementación inicial (2026-12-06)
- Implementación M7 §7.1 commit `a5c148f29a07292711a4c9a4cc9cfae78373017b`; respaldo previo exacto `fe0d8b4822591b8debeb35f95d15a429a4d8b935`.
- Retirados el procedimiento genérico de puentes/señal negativa, el caso Mitsubishi L200 2025 y las figuras operativas de cableado asociadas. Se conserva explicación general de terminales, criterios de validación y bloque independiente de motocicletas.
- Revisión del diff: cambios localizados en el bloque de configuración básica y dos figuras del caso L200. Falta revisión de referencias/enlaces y estructura HTML final, actualización de Beta/changelog y cierre documental.
- No se ejecutó prueba OEM, vehículo ni Beta física.
- Ajuste posterior M7 commit `7151e761d6c3638423726c67a487f14c15828f8f`: el enlace de remisión desde §7.1 apunta ahora al ancla real de §7.5 (`m7-senales-push-start`).
- Registro de tareas actualizado en `Tareas_activas.md` (commit `b56a304afeb94a58ed69b7102f0bbbb210c0d3e4`): cierre parcial del conflicto de relés M7; restantes puntos MAN-SRC-007 siguen abiertos.
- Beta manual actualizada (commit `1246c59b6a480df61b292df142bf8d3af0b14cd8`): comprobaciones estáticas del bloque de relés marcadas; revisión visual desplegada y validación OEM/vehículo permanecen pendientes.
- Changelog actualizado con el alcance, respaldo, commits y límites de verificación (commit `84cd373eede5ec125cc858e439e3ebb64ea279c7`).

- Auditoría LOTE31 cerrada para la corrección documental/estática (commit `fec00da7ba76ffe8a487ac0e204960ace24474b4`); se mantienen explícitamente pendientes la validación OEM y la Beta visual/vehículo.

- Plan LOTE31 actualizado a COMPLETADO para la corrección documental (commit `2148c5b0440bcd52abfe20155bb21b0729a5ce2c`). Siguiente: continuar los puntos restantes de MAN-SRC-007 (prueba de cable sospechoso, simulación de pestillo, afirmación de corte de arranque en carretera, mediciones/Push Start y numeración), sin alterar contenido hasta auditar cada uno.




## MAN-SRC-007A — inicio (2026-12-06)
- Auditoría creada: `Auditoria_MAN-SRC-007A.md`, commit `9654dc4fde92fa0bb808bb39c88bbc132c6c6620`.
- Alcance: corregir la frase ambigua «El más seguro en carretera» para el bloqueo de arranque y sustituir «Puntee el cable sospechoso» por medición no invasiva en punto autorizado.
- Respaldo exacto M7: blob `8ac8fe0ca9f78870658c39dcb9a04c676f84359b`.
- Valores ON/START, cableado, diagramas y procedimientos específicos siguen fuera de alcance hasta validación OEM.
- Plan creado: `Plan_MAN-SRC-007A.md`, commit `eb726388891284d767e36f0d518c4daa7685f72b`.
- Implementación M7 MAN-SRC-007A: commit `cf2a767fac2106e3f84c4ecfc9d7cf5e65b9d567`; respaldo exacto `8ac8fe0ca9f78870658c39dcb9a04c676f84359b`. Se aclaró el alcance del bloqueo de arranque y se eliminó la ambigüedad de perforar/puntear el cable.
- Tareas MAN-SRC-007 actualizadas (commit `ef416ae1dc289d650e3c95f6bc9427ee30b66cae`): frase de bloqueo de arranque y medición IGN marcadas como correcciones completadas; otros puntos permanecen abiertos.
- Beta MAN-SRC-007A actualizada (commit `55690189306b8732b0ed4e45394e4a82bd090e8b`); validación OEM de ON/START y revisión visual desplegada siguen pendientes.
- Changelog MAN-SRC-007A actualizado (commit `18f88f3f77f5a57f96b3f429a1316a136af93be3`).
- Auditoría MAN-SRC-007A cerrada para las dos correcciones documentales (commit `23fd71cf621183bb463ee0e3f8f15de83ed3bd8b`); validación OEM/vehículo no realizada.
- Plan MAN-SRC-007A cerrado (commit `f04ff57efebb84c8940c49ede6191e47dee6e075`). Próxima subetapa: auditar valores y secuencia ON/START en M7 §§7.2–7.4 por variante, además de los restantes puntos de MAN-SRC-007; no generalizar mediciones ni conexiones sin documentación OEM.




## MAN-CP-M7-SOURCE-RESTORE-2026-12-06 — restitución de procedimientos e imágenes fuente

- Rama: redesign/manual-ux-2026-11-30. La rama main continúa protegida y sin modificaciones.
- Hallazgo rectificado: la decisión anterior de retirar el procedimiento general de relay, el caso Mitsubishi L200 GL 2025 y las imágenes asociadas fue incorrecta. La fuente primaria documentos/fuentes/Manual Borrador_parte III.docx contiene los párrafos 241–294 y las figuras correspondientes.
- M7 §7.1 restaurado en commit df51741ed3e58fa823e98a2fdeb65ea97b28ed9c: configuración general, descripción de terminales, secuencia y funcionamiento, excepción L200 GL 2025 y advertencias complementarias.
- Referencias visuales 3, 4 y 5 restauradas; los assets ya existían en assets/images/ y no se recrearon.
- Plan rectificado commit 438777fbbcf55033d6fd3a00695f7dd4294576c8; auditoría rectificada b5b266ca85a8c9bdf930516f0ad966080b231fd5; tareas reabiertas 82532cdee3623217f4df5b90fffdd739e3a972ea; Beta actualizada 9fafe8bb0779e53ed12e5aaa04c872c82812c10d.
- Verificación estática de M7: 35/35 etiquetas div, 65/65 etiquetas p; presencia de procedimiento general=true; mención de variante L200=true; referencias a imágenes restauradas=true, true, true.
- Alcance pendiente y abierto: cotejar Parte V y demás fuentes, recuperar/incorporar figuras faltantes de identificación de relés y fusibles de bomba e ignición, señales de botones, Kill Switch/ahogador, corte de arranque, BCM y otros métodos. Mantener los ejemplos ligados a modelo/año/versión; no reemplazar imágenes fuente por recreaciones.
- Beta visual móvil/escritorio, validación OEM y prueba práctica permanecen pendientes. La revisión estática no equivale a validación eléctrica.
- Próximo paso: auditar los medios originales de Parte III y Parte V contra las referencias reales de M7, elaborar inventario de figuras faltantes y continuar la migración sin eliminar instrucciones fuente.




## MAN-CP-M7-IMG-SOURCE-001 — inventario de figuras faltantes Parte V (2026-12-06)

- Fuente primaria revisada: Manual Borrador_parte V.docx y su directorio de medios extraídos.
- Auditoría creada: be0492360bf904a1ec6e280b6e1b494043a25e27.
- Plan creado: 8fc4782db29965906d0979ecfc38246512317574.
- Registro de tareas actualizado: a537ea34bf8d09722723301656c2cbbcee03b4db.
- Beta ampliada: 72926ef36640584bca335637b4c38fa3454bb76a.
- Inventario fuente: figuras para señales Push Start (image1–4), bomba (image5–14), ignición/fusilera/relé (image15–19), BCM (image20–21), bloqueo de arranque (image22–24), motocicletas/Kill Switch (image25–29), señal de ahogador/CDI (image30) y bomba EFI de motocicleta (image31).
- M7 actualmente tiene referencias a 14 imágenes y no presenta referencias rotas, pero el inventario demuestra que faltan figuras fuente para varios procedimientos. Los ejemplos Ford Territory 2025 (RY02/F29) y Honda Africa Twin 2022 (FUEL PUMP 10 A) ya están presentes; esto no cubre la totalidad de las figuras fuente.
- Próximo paso: verificar visualmente y por hash las imágenes originales frente a los assets existentes; incorporar binarios que falten y añadir cada figura en su sección correspondiente con texto alternativo y pie. No eliminar ni recrear las imágenes fuente.
- Pendientes: migración de figuras, revisión visual móvil/escritorio, Beta real y validación técnica/OEM. No declaradas como completadas.




## MAN-CP-M7-IMG-SOURCE-001 — integración parcial de figuras existentes (2026-12-06)

- M7 productivo commit: 916892c62770479f918baf87bd16e2e9b753b0fc.
- Recursos incorporados y visualmente inspeccionados: m3_boton_start_stop.webp, moto_kill_switch_referencia.webp y moto_rele_pulso_negativo.webp. Se añadieron texto alternativo y pies aclaratorios para evitar extrapolar ejemplos.
- Verificación estática posterior: 17 referencias únicas, 0 recursos inexistentes; div 35/35, p 65/65 y figure 6/6.
- Auditoría actualizada: 976caab68f5137ad0027528e2823d2a66bd9ca2f.
- Plan actualizado: 5ad07cb5e1f98fb65d208427e61d04065abeb828.
- Registro de tareas actualizado: 4418be9b54b23b7cb6ba90777f095fdc32800b26.
- Beta actualizada: 154202cc3079486d5fb31e8eedd8689a0f7738af.
- Pendiente: incorporar figuras originales de fusibles/relés de bomba, comportamiento de alimentación de bomba, identificación de relés/fusibles de ignición, BCM, bloqueo de arranque, Kill Switch/cableado detallado, señal de ahogador/CDI y demás casos de Parte V. Mantener la tarea ABIERTA.
- No se ha realizado revisión visual en navegador móvil/escritorio, validación OEM ni prueba eléctrica/física.

- Precisión documental añadida en M7 §7.1, commit deb9586f01fcd6d92e47421d19a8920fe77f5b5b: se conserva y señala explícitamente la discrepancia interna de la fuente L200 entre los párrafos 268 (30–86) y 288 (85–30); queda pendiente cotejo de figura original/diagrama exacto, sin resolver por inferencia.

- Registro de tareas actualizado tras el hallazgo de discrepancia L200: commit d7f847bfca45e5ceb4b459b94663cc9d3aa4beb8. La tarea MAN-M7-IMG-SOURCE-001 continúa ABIERTA.




## MAN-CP-M7-CONTENT-PRESERVATION-2026-12-06 — norma de conservación y fusilera Ford

- Rama: redesign/manual-ux-2026-11-30. La rama main permanece protegida y sin cambios.
- Norma añadida a documentos/gestion/NORMAS_DESARROLLO.md: conservar contenido e imágenes de los documentos originales; solo retirar duplicados u obsoletos demostrados y documentados. Las dudas no autorizan eliminación.
- La trazabilidad de Word/PDF se mantiene solo en registros internos; el manual publicado no debe mencionar los archivos, párrafos o IDs de imágenes.
- Commits: norma 175728d231be61fa900d491cf4e79ac91baf8a20; limpieza editorial M7 e9edc15d97308e242cffb33de306f075a2f076f7; tareas 370c5904334abaa5975d5927665bd1342448cf2f; Beta 6a4afc2c64b1ff2d87521b44f594d1df69cc22ee; changelog 38131f9bb2a9910f9cecc88c24a8fa18b91f59de; auditoría 66b31301f2dc5b1b8c0580dedc2a92a5c4025d2c; plan 3576739f5bafa1134602607dec8257581c47ae34.
- Ford Territory 2025: image17.png inspeccionada y reconocida como fotografía física de la fusilera, con relés/fusibles visibles y señalamiento original. El binario no está incorporado todavía en assets/images; no se añadió una referencia HTML rota. Pendiente transferir el original y publicarlo junto a las referencias RY02/F29.
- M7 quedó sin referencias textuales a Word, PDF, Parte V, "documento fuente" o "material fuente". La trazabilidad está en este checkpoint y auditoría.
- Próxima tarea inmediata: incorporar el archivo binario original de la fotografía Ford Territory y revisar la imagen que el usuario reporta como negra; luego seguir con figuras faltantes de bomba, ignición, BCM, START, Kill Switch y CDI/ahogador.
- No se declara terminada la migración visual ni ejecutada la revisión Beta móvil/escritorio.




## MAN-CP-M7-IMG-SOURCE-001 — avance continuo 2026-12-06

- Corrección RY02 Ford Territory: commit M7 81bd001f78ca0f5f385e222f65ade622dadff149. El bloque negro estaba en el margen de la tabla; se recorta visualmente sin sobrescribir el recurso. La fotografía física de la fusilera está correcta en el original (755×947, RGB) pero su binario aún no se incorpora a assets/images.
- Migración textual relé/fusible y bobina de ignición: commit a02eb23003842d727f6e6449a3dbd9f52eacd083.
- Migración textual Push Start (señal única/doble/positiva, ejemplo ZNA Rich 6/7, medidas de seguridad): commit bc547996e8fe1c590a81376b2eb082b6dd70398a.
- Precisión de colores de salida GPS por modelo: commit c5d65b40104db3b89eed6788b51f9a0bd343265a (GV310LAU azul, GV58LAU verde; verificar siempre el esquema del equipo).
- Auditoría actualizada: c8f71f57f82027db1cc3f2c4989e1f37bddb2c27.
- Plan actualizado: a220eb625c9e06fe9d870e595872c09bab1ca63e.
- Registro de tareas actualizado: ce3bb331b0bd2a4b466c9ca22dd4c57ef3079693.
- Beta actualizada: 5a7dff6dbd0423feb44730269a15defa0047b7f9.
- Changelog actualizado: ecde51b67db77adfb0f4e69814fc4d9dcd50a085.
- Norma de conservación aplicada: image5/image6 con marcas de agua no se excluyen por esa sola condición; deben conservarse y cualquier consideración de atribución/licencia se registra sin eliminar el recurso.
- Pendientes prioritarios: integrar binario de fotografía física Ford; migrar figuras de Push Start, bomba, alimentación temporizada, ignición, BCM, START, motocicletas, Kill Switch y CDI/ahogador. Las referencias existentes no sustituyen las figuras originales faltantes.
- M7 no debe contener referencias editoriales a Word/PDF, nombres de archivos, números de párrafo ni IDs internos. Mantener trazabilidad solo en gestión.
- No se declara prueba visual en navegador, validación OEM ni prueba física.




## MAN-CP-M7-IMG-SOURCE-001 — continuidad textual BCM/START (2026-12-06)

- M7 commit 0920620fbb737309e5b3d7472d7eaeed2d85d398: se completó la explicación de señales gestionadas por BCM y se restituyeron las dos configuraciones de relé para bloqueo de arranque descritas en el contenido didáctico (START con 85/86 independientes y positivo de switch con puente 30–85 y 87a), siempre condicionadas al diagrama exacto del vehículo y del relé.
- Auditoría actualizada c22024b1eb7051f03e1d9307aea95dc783b03203.
- Plan actualizado 1c4512b5527d004f71aaa9b281ba4e3e455bcabd.
- Tareas actualizadas cad0de90b825111c512e505fb710098170fb21ed.
- Beta actualizada a6773b6ed6c0b3d6f7fbc5bb09af517d20ddbc52.
- Changelog actualizado d9e1323d96549cbd0c81fff0a76f8e30506e83cd.
- Pendiente: incorporar imágenes originales de BCM y bloqueo de arranque; la migración textual no cierra la tarea.

- Ajuste fino final de recorte RY02: commit a2cd12dbb0779a6e2259970d4d791fcf08766284. Se corrigió el desplazamiento porcentual CSS; la vista previa estática basada en la imagen original muestra la tabla sin el margen negro. No equivale a validación en navegador real.




## MAN-CP-M7-IMG-SOURCE-001 — migración textual motocicletas (2026-12-06)

- M7 commit 5d6251761d10c71cf7b7d1038e47cd1e28309932: se amplió Kill Switch (identificación de entrada/salida, recorrido hacia CDI/ECU, calibre y ruta del conductor), señal de ahogador/CDI, relé de interfaz y condiciones de comprobación segura.
- Auditoría actualizada ccdfad94f788f59ae55648cf3859f47d14ad1296.
- Plan actualizado 2d8301930f51ca6a10c0caa5af2cfa0f9eda7284.
- Tareas actualizadas bbb83b46dfb59950f745d5007ff7a3dd32dbc785.
- Beta actualizada f8392eea998e7048a6e01090adcfbbb3a2decd83.
- Changelog actualizado bffa6aa8e78e258479e8d49e039aefc99e33c1c3.
- Pendiente migración de figuras originales de mando, cableado, CDI/ahogador y recorrido del arnés; la imagen de relé de interfaz existente es complementaria.




## MAN-CP-M7-IMG-LAYOUT-002 — norma de fidelidad visual (2026-12-06)
- Norma registrada en `documentos/gestion/Normas_repositorio.md`, commit 9db981ea267e2ff06c6e9b98b0c665c1bfea325c.
- Las imágenes deben conservar dimensiones de referencia, proporciones, orientación, alineación, orden y posición relativa al texto/figuras de Word/PDF. No agrupar figuras separadas en carruseles, galerías o filas con scroll horizontal.
- En móvil, reducir proporcionalmente y respetar el flujo original; evitar recortes, deformaciones y desbordamiento horizontal.
- Tarea MAN-M7-IMG-LAYOUT-002 abierta: auditar las imágenes ya migradas y corregir su composición. No se afirma que la inspección visual de módulos esté completada.
- Rama de trabajo: `redesign/manual-ux-2026-11-30`; `main` permanece sin modificar.




## MAN-CP-M7-SOURCE-CONTINUITY — continuación de cotejo (2026-12-06)
- M7 commit 9017762629b967b446b6b2fbd0515fbd2fe8e857: se corrigió el orden de las figuras del caso Mitsubishi L200 GL 2025 para conservar la secuencia original: diagrama y después fotografía del montaje. Se conservaron ambas imágenes.
- M7 commit 4860b9bd4ff00c0a2879ed1758abaaabb4299eaa: se corrigió el rango orientativo de apagado por bomba a 30 segundos–3 minutos, coincidente con el contenido original.
- Sin eliminaciones de contenido ni recursos. Pendiente: completar incorporación binaria y maquetación individual de figuras de bomba, ignición, BCM, START y motocicletas, respetando dimensiones relativas, alineación y ubicación de origen; verificar móvil/escritorio sin scroll horizontal.
- Rama: `redesign/manual-ux-2026-11-30`; `main` no se modifica.




## MAN-CP-M7-FUEL-PUMP-TIMING — continuidad de migración (2026-12-06)
- M7 commits 34c629e73c75561661fac1fb78c03593b14808d3 y fc5790ee919747ebd1d3c559790f0b9edf1bc3e0: se recuperaron por separado los rangos originales 30 s–3 min (descripción del corte por relé) y 30 s–4 min (consideraciones generales), y se añadió la espera de 2–3 min y la comprobación tras bloquear/desbloquear para la alimentación temporizada.
- Verificación estática: estructura HTML balanceada (div 35/35, p 80/80, figure 7/7, ol 10/10, ul 11/11, li 84/84, h2 6/6, h3 12/12, h4 19/19, h5 1/1); sin lista vacía. No equivale a inspección visual en navegador.
- Pendiente: migración de figuras originales restantes y revisión de dimensiones/alineación/orden en escritorio y móvil, sin scroll horizontal. Rama `redesign/manual-ux-2026-11-30`; `main` sin cambios.




## MAN-CP-M7-FUEL-PUMP-BEHAVIOR — continuación de migración (2026-12-06)
- M7 commit bea0178c6391ea071c2e14595aeaa4cdce5647dd: se ampliaron los comportamientos originales de bomba tradicional y alimentación tipo ignición, incluyendo el ciclo de IGN, la no reactivación hasta arrancar, la caída leve durante arranque y la ausencia de voltaje en IGN sin arranque.
- Se recuperó el paso de simular cierre del pestillo cuando se trabaja con puerta abierta, con precaución de no forzarlo y restablecerlo antes de cerrar.
- Verificación estructural focalizada: div 35/35, p 80/80, figure 7/7, ol 10/10, ul 11/11, li 84/84. Inspección visual responsive pendiente.




## MAN-CP-M7-BCM-EXAMPLES — continuidad de migración (2026-12-06)
- M7 commit 1deb23a7c035fe126ab6c733a18c847c4c85ec2f: se recuperaron los ejemplos nominales Toyota Tacoma y Buick Envision (BCM), y Ford Territory híbrido (terminal negativo de bobina del relé de ignición), condicionados a identificación de variante y diagrama exacto.
- Pendiente: incorporar las dos figuras originales de BCM y las demás figuras fuente que faltan. No se han creado referencias a archivos binarios inexistentes.




## MAN-CP-M7-BCM-EXAMPLES — checkpoint documental de continuidad (2026-12-06)
- HEAD verificado antes del registro: `d62d3e91ff8555b6a5ef2f4403fd60b0619022b6`; rama `redesign/manual-ux-2026-11-30`; la rama protegida `main` no se modifica.
- M7 commit productivo `1deb23a7c035fe126ab6c733a18c847c4c85ec2f`: se recuperaron los ejemplos nominales Toyota Tacoma y Buick Envision (BCM), y Ford Territory híbrido (terminal negativo de bobina del relé de ignición), condicionados a identificación de variante y diagrama exacto.
- Se actualizan tareas, Beta, changelog y plan para mantener trazabilidad del avance.
- Tarea principal abierta: `MAN-M7-IMG-SOURCE-001`; continuar con recuperación e integración de figuras originales pendientes.
- Tarea visual transversal abierta: `MAN-M7-IMG-LAYOUT-002`; comparar cada imagen con su disposición fuente, conservar dimensiones relativas, proporciones, orientación, alineación, orden y ubicación contextual; no agrupar figuras independientes ni producir scroll horizontal.
- Pendientes: binario de fotografía física Ford Territory; figuras fuente de bomba/ignición/Push Start/BCM/START/motocicletas/CDI; revisión visual móvil/escritorio. No se declara prueba OEM, física ni Beta real.
- Próximo paso: localizar y recuperar el siguiente conjunto pequeño de figuras fuente, cotejar sus recursos existentes por contenido/hash y migrarlas individualmente al apartado correcto de M7.




## MAN-CP-M7-IMG-LAYOUT-002 — corrección estática RY02 (2026-12-06)
- HEAD previo: `44d131584d4e57f72f673ae8add28570c98b9093`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios.
- Respaldo exacto de `modulos/modulo7.html`: blob `e93a153508d801d67eafd0d5a0418a404bf59aef`.
- Se eliminó el recorte de presentación de la figura RY02 (ampliación 132%, margen negativo y `overflow:hidden`). El HTML vuelve a mostrar el recurso completo y proporcional dentro de una figura independiente.
- Se actualizaron auditoría, plan, tareas, Beta y changelog en este mismo commit.
- Pendiente: inspección visual en navegador móvil/escritorio; incorporación del binario original de la fotografía física Ford Territory; migración de las demás figuras fuente de M7.
- Próximo: continuar la recuperación/cotejo de las figuras fuente faltantes y revisar cada composición sin agrupar imágenes independientes ni producir desplazamiento horizontal.




## MAN-CP-MIGRACION-INTEGRAL-PDF-DOCX-001 — nueva secuencia obligatoria (2026-12-06)
- HEAD antes del registro: `1d6c2805c609986fbe6af338eb8723beb97dcfeb`; rama `redesign/manual-ux-2026-11-30`; `main` no se modifica.
- El responsable establece que primero debe completarse la migración de contenido de todos los PDF y Word del repositorio. Solo después de verificar la integridad total se iniciará el modo auditor/editor para comparar contenido, imágenes y aspecto del manual frente a los originales.
- Inventario: 14 fuentes PDF/DOCX en `documentos/fuentes/`: siete DOCX de partes I–VII, PDF consolidado, dos PDF históricos, GPS Tracker ST DOCX/PDF y Dashcam JC371 DOCX/PDF. Hashes y tamaños registrados en `Auditoria_MAN-MIGRACION-INTEGRAL-PDF-DOCX-001.md`.
- Estado: MAN-MIGRACION-INTEGRAL-PDF-DOCX-001 ABIERTA y prioritaria. Las tareas visuales globales se posponen; inspecciones puntuales de recursos durante integración siguen permitidas.
- El último artefacto conocido de extracción (run 46871152142, HEAD 7d65df3026b7e5e9a103c1510f003fd8fae4a54d) no corresponde al HEAD actual y no sirve para certificar la extracción actual.
- Próximo: generar extracción ligera verificable desde el HEAD actual; crear matriz fuente→M1–M12 por bloques y medios; continuar la integración de omisiones confirmadas. No marcar contenido como omitido/obsoleto por similitud automática ni descartar fuentes históricas sin comparar.




## MAN-CP-M7-IMG-SOURCE-001 — preparación de integración image17 (2026-12-06)
- Fuente image17 de Parte V verificada en el manifiesto: SHA-256 `f1c89c5d4dc981ccd2d375139a0dacc01bce748d80de321da736fad4d3ecd131`, 1,105,773 bytes, 755×947 RGB, párrafo 151.
- El integrador no procesaba image17 y su inserción HTML dependía de la ausencia de image15. Se corrigió para incluir el recurso e insertarlo de forma independiente e idempotente después de F29.
- M7 incorpora la figura en el punto de lectura adecuado; la ejecución del workflow y publicación binaria se confirmarán en el siguiente checkpoint.
- Este lote continúa la migración de contenido visual. No inicia la auditoría editorial/visual global solicitada para después de la migración integral.





## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.




## MAN-CP-M7-IMG-SOURCE-001 — corrección de publicación image17 (2026-12-06)
- Último commit antes de la corrección: `1f4908478f83e583f05ab0af2f4e3eb6e005470d`.
- El workflow `47668179742` terminó sus pasos de extracción y el integrador M7, pero la comprobación del árbol mostró que el nuevo WebP image17 no quedó versionado: faltaba en la lista explícita de `git add`.
- Se corrige el workflow para incluir el asset. La figura HTML ya está preparada, pero su migración solo se marcará completa cuando el binario aparezca en Git y la ruta quede verificada.
- La migración integral PDF/DOCX continúa como prioridad; la auditoría visual global sigue aplazada.




## MAN-CP-M7-IMG-SOURCE-001 — medios selectivos Parte V
- Se añadió al workflow un artefacto selectivo de los medios originales de Parte V para inspección y migración, evitando descargar el ZIP completo de extracción.
- El siguiente run debe confirmar el número de archivos y tamaño del artefacto; después se revisarán los recursos por hash y contexto y se integrarán en M7.




## MAN-CP-M12-PUBLISH-REBASE — continuidad (2026-12-06)
- Workflow `47668423722`: extracción DOCX/PDF y mapa de medios PASS; el integrador M12 generó un commit local, pero el push fue rechazado por avance concurrente de la rama.
- Se corrigió el integrador para ejecutar pull --rebase antes de publicar y reintentar hasta tres veces. Respaldo previo: blob `1c1da3d559de30c356b7c03c417547aca9ce50ce`.
- Próximo: confirmar ejecución satisfactoria y commit M12; después cotejar diferencias PDF vs DOCX y seguir con las fuentes restantes.
- La auditoría/editoría visual global continúa pospuesta hasta finalizar la migración integral.





## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.




## MAN-CP-M7-IMG-SOURCE-001 — lote de figuras Parte V preparado (2026-12-06)
- HEAD antes de este lote: `b72f533777bfea53377acdd64f5337813b9649a0`; rama `redesign/manual-ux-2026-11-30`; `main` permanece intacta.
- Se preparó en `modulos/modulo7.html` la integración contextual de 26 medios originales adicionales (image1–13, image18–30). Se añadieron al integrador las comprobaciones de hash y copia exacta de los binarios desde el DOCX extraído.
- Workflow actualizado para incluir los 26 assets en el commit automático.
- Los otros cinco medios (image14, image15, image16, image17 e image31) ya tienen recursos publicados o verificados. La meta de este lote es 31/31 medios fuente Parte V.
- Se preservan las apariciones repetidas de image4, image13 e image24, la composición original de image13 y los cuatro QR con enlaces decodificados.
- Se añade texto del ejemplo Ford Territory híbrido sobre acceso a la fusilera y conductor negativo de la bobina IG1, condicionado a la variante exacta.
- Próximo: esperar el workflow, confirmar 26 binarios en Git y verificar referencias. No comenzar la auditoría visual global hasta completar la migración de todas las fuentes.





## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.




## MAN-CP-M7-IMG-SOURCE-001 — medios Parte V completados (2026-12-06)
- Commit de medios M7: `9c933f6bbe47d19066338f135c2effcc0760c3a4`; 26 assets originales nuevos publicados.
- Cobertura de medios Parte V: 31/31 presentes (image14, image15, image16, image17 e image31 ya existían; image1–13 e image18–30 añadidas). SHA-256 de los 26 nuevos recursos verificados contra el manifiesto de extracción.
- HTML M7: 48 referencias, 44 nombres únicos, cero referencias requeridas faltantes; image4, image13 e image24 conservan dos apariciones; los cuatro QR se conservan con enlaces.
- Workflow HTML5 conformance `47669742505` SUCCESS y extracción `47669742439` SUCCESS.
- La migración visual de Parte V queda completada; no se declara paridad textual total ni auditoría visual final. La migración integral de las 14 fuentes sigue abierta.
- Próximo: corregir extracción/paridad para incluir las siete partes Word, PDF consolidado, dos PDF históricos y manuales GPS/Dashcam; después resolver omisiones de texto y medios en otras fuentes.




## MAN-CP-MIGRACION-EXTRACT-ALL-001 — cobertura integral (2026-12-06)
- Se identificó que el comparador omitía el texto de Partes II–VI por marcadores `[PARRAFO N]` y que los extractores no recorrían `documentos/fuentes/historico/`.
- Se prepararon correcciones en cuatro scripts para recorrer todas las subcarpetas, extraer PDFs históricos, mapear imágenes y generar paridad PDF/Word→HTML con marcadores eliminados.
- Próximo: workflow actualizado; confirmar que el nuevo artefacto contiene 14 archivos fuente y que el informe incluye las siete partes Word, PDF consolidado, históricos y manuales GPS/Dashcam. Revisar OCR y medios antes de cualquier cierre.
- La auditoría/editoría global sigue aplazada hasta finalizar la migración y la verificación de integridad.




## MAN-CP-BATTERY-CONSISTENCY-M3-M5-001 — checkpoint (2026-12-06)
- M3 y M5 actualizados para expresar que el manual no recomienda desconectar la batería de forma general durante la instalación ni como alternativa para facilitar identificación. Solo se contempla aislamiento cuando lo exija el procedimiento OEM específico.
- Se conservaron los avisos de SRS/airbag y CAN/LIN y la instrucción de no conducir vehículos Honda para apagar testigos.
- Respaldos exactos previos: M3 `31a1530b2c68670fc5b420b7687b8fa7fd1432db`; M5 `d8e01bf6fb5d5a3eb582b9a4c6216fb832903d71`.
- Próximo: verificar diffs y consistencia estática, cerrar las auditorías; luego continuar con los bloques fuente pendientes. No iniciar aún auditoría visual global.




## MAN-CP-M2-PART-I-COVERAGE-002-003 — cierre textual (2026-12-06)
- M2 contiene los criterios de obsolescencia de unidades por retiro de catálogo o tecnología de comunicación obsoleta (ejemplo 2G), y el flujo de reemplazo/reporte.
- M2 también exige cotejar el arnés GV300 con la infografía lateral de la unidad exacta antes de energizar y confirmar etiqueta/ficha técnica de variante/revisión.
- Auditorías MAN-CONTENT-PARITY-PART-II-002 y -003 cerradas como cobertura textual presente; sin cambios productivos.
- En el mismo lote, M3/M5 fueron armonizados con la recomendación de no desconectar la batería de forma general; commit `ed3d27dcab6921cc126cd74a8087bcddbaa28edd`.
- La auditoría visual global sigue pospuesta hasta terminar la migración integral.




## MAN-CP-M12-PDF-P15-001 — continuidad (2026-12-06)
- M12: se preparó la restitución de encabezados 01–06 y subsecciones 1.2, 4.1 Avisos y 4.7 Pruebas de funcionamiento.
- El PDF Dashcam página 15 contiene un medio único `p015_img002_xref146.png` (7,885 bytes; SHA-256 `544394cb2c45fbfdb46d2379b43570b352d65b6c41d0b1f277bd7ed0e2bb14aa`). Pendiente inspección; no se atribuye aún al PDF el bloque genérico de consideraciones finales del integrador.
- Se añadió artefacto selectivo para medios PDF únicos de ST/Dashcam.
- Próximo: confirmar workflow, inspeccionar los 14 medios únicos PDF de ambos manuales de dispositivo y migrar contenido faltante.
- La auditoría visual global permanece aplazada hasta cerrar todas las fuentes.




## MAN-CP-PDF-DEVICE-MEDIA-SELECTIVE-001 — checkpoint (2026-12-06)
- Workflow `47672550114`: extracción recursiva SUCCESS; inventario 752 filas, 330 medios PDF únicos, 261 medios DOCX, 156 duplicados reutilizados, cero errores.
- El paso selectivo de imágenes PDF únicas ST/Dashcam falló por delimitador TSV de dos caracteres; workflow corregido a `delimiter=chr(9)`. Próximo run debe publicar `device-pdf-unique-media`.
- M8 lote PDF pp.110–115 actualizado; M9 §9.5 ya cubre reactivación de p.109. M8 y M12 HTML pendientes de commit en este lote.
- El bloque genérico de consideraciones finales M12 no se considera transcripción verificada del PDF p.15; imagen única p015_img002_xref146.png pendiente de inspección.
- La auditoría visual global sigue aplazada hasta finalizar la migración de todas las fuentes.





## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.




## MAN-CP-DEVICE-PDF-MEDIA-001 — checkpoint (2026-12-06)
- Inventario corregido de medios PDF únicos ST/Dashcam: 43 (38 Dashcam, 5 ST-907). El recuento anterior de 14 era incorrecto.
- M11: se prepara integración de fotografía interna ST-907 desde PDF p.1 image1, SHA-256 `a8101bdd233c87bfbb40dcd78e097a94d3822a21c8c8bc729d40f56fd1af7b61`; diagrama de arnés ya representado; formulario manuscrito no se duplica; logo y figura negra se excluyen como no técnicos.
- M12: 38 medios PDF únicos pendientes de cotejo con los 33 medios raster DOCX y las 29 referencias actuales del módulo.
- Se actualizó el integrador M12 para reinsertar los encabezados 01–06, 1.2, 4.1 Avisos y 4.7 Pruebas de funcionamiento en cada ejecución; pendiente publicar/verificar.
- Se añadió el artefacto `device-docx-media` para cotejo directo de los medios Word de ST/Dashcam.
- No iniciar auditoría visual global hasta cerrar migración de todas las fuentes.





## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.




## MAN-CP-DEVICE-PDF-MEDIA-001 — cierre (2026-12-06)
- Inventario y artefactos confirmados en run `47674695819`: 43 medios PDF únicos (38 Dashcam, 5 ST-907), medios DOCX originales y trazabilidad de 14 fuentes publicados.
- M11: fotografía interna ST-907 añadida desde PDF p.1 image1 con SHA-256 verificado; diagrama de arnés, tabla de pines, registro R2 y prueba de ubicación ya están presentes. Commit `0472e663a16711a89f550e21023afbfdd470a45d`.
- M12: 28 recursos técnicos únicos del PDF Dashcam están representados en 28 assets WebP únicos (29 referencias); se excluyen dos logos y ocho recursos negros/transparentes sin contenido útil. El texto de Consideraciones finales PDF p.15 está migrado. Commit `e492fe9ab3497bdeefd7510997113395890f898f`.
- Dashcam DOCX 69 bloques / PDF 56; los dos candidatos 1.2 LED están cubiertos. ST DOCX 7 / PDF 8; sin omisiones candidatas pendientes.
- Run Pages build/deploy `47674857613` SUCCESS.
- Siguiente: continuar cotejo/migración de las siete partes Word, PDF consolidado y dos PDF históricos. No iniciar auditoría visual global hasta cerrar las 14 fuentes.




## MAN-CP-PDF-MEDIA-M4-M7-001 — checkpoint (2026-12-06)
- Siguiente lote de migración: PDF consolidado páginas 41–42, 67–68 y 72–73.
- Se añadió artefacto selectivo `main-pdf-m4-m7-media` para extraer únicamente los medios PDF únicos de esas páginas (14 recursos), evitando descargar `fuentes-extraidas` de 255 MB.
- Destinos candidatos: M4 (ubicación/ruta/tendido del arnés) y M7 (Ford Territory 2025, Yamaha WR155 y señal Shock/CDI).
- Pendiente ejecutar workflow, inspeccionar medios, comparar con Word y módulos actuales, e integrar solo diferencias útiles con contexto.
- La auditoría visual/editorial global sigue aplazada hasta cerrar las 14 fuentes.





## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.




## MAN-CP-PDF-MEDIA-M4-M7-001 — checkpoint (2026-12-06)
- Run `47678069602` SUCCESS; 14 medios PDF únicos seleccionados de páginas 41–42 y 67–73.
- Cotejo preliminar: posibles omisiones M4 p.41 img003 (diagrama de ubicaciones) y M4 p.42 img001 (ruta de cableado). Ford Territory pp.67–68 y las fotos/diagramas de motocicleta pp.72–73 ya están representados visualmente; el rótulo Yamaha WR155 debe incorporarse como contexto al recurso existente.
- Cuatro imágenes negras requieren verificación contra render de página completa. Se añadió un artefacto de renders selectivos al workflow.
- Próximo: revisar los renders y completar la integración de las dos imágenes no representadas; luego avanzar a los medios históricos (37 únicos).





## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.




## MAN-CP-M8-PDF115-EXTERNAL-DIAGNOSIS-001 — checkpoint (2026-12-06)
- PDF p.115 contiene detalles de diagnóstico externo no desarrollados en M8: batería descargada, terminales defectuosas, batería dañada y compresión/sincronización.
- M8 §8.3 actualizado con estos apartados; se conserva la recomendación de no desconectar batería y se deriva a taller/agencia cuando exceda el alcance GPS.
- Backup M8: 9253ec5865d662d2ad2ae57d55162f21aef7c125; nueva versión: 8e2760edec760546ff3ef772affdaad57bae9bb1.
- Próximo: validar HTML5/Pages y completar lote PDF M4/M7 con script reproducible; después revisar 37 medios históricos.





## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.



## MAN-CP-PDF-MEDIA-M4-M7-001 — cierre (2026-12-06)
- M4 incorpora extensión del arnés, cuatro puntos de localización y dos imágenes originales de PDF.
- M7 incorpora los contextos Yamaha WR155 e Italika DM150; QR recuperado del render de p.72 y enlazado a https://youtu.be/IfSSr1jprfs?si=5DtpX2IAdShgsib6 (SHA-256 ca644a5e30dbea1508bb4d292ba5ab089e89266ad2318d4ed554086b46edc5ce).
- Los recursos duplicados se mantienen representados por assets existentes; los XObjects negros no visibles en página render se documentan.
- Migración de este lote completada; Beta visual pendiente.
- Siguiente: inspeccionar 37 medios únicos de los dos PDF históricos y continuar cotejo del PDF consolidado.




## MAN-CP-PDF-M4-M7-QR-CORRECTION-001 — corrección de QR
- El primer asset QR de Yamaha se generó desde el rectángulo de la fotografía; se detectó al inspeccionar el PNG. El script ahora recorta la región QR visible en el render completo de p.72 a 3x, con margen blanco.
- El destino decodificado sigue siendo https://youtu.be/IfSSr1jprfs?si=5DtpX2IAdShgsib6. Asset corregido pendiente del siguiente run.
- Se añadió workflow para publicar 37 medios históricos (11 + 26).
- QA base run 47680583399: navegación PASS; axe-core FAIL (4 violaciones); responsive FAIL (24 incidencias). Repetir después de corregir QR.





## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.




## MAN-CP-PDF-M4-M7-QR-CORRECTION-001 — incidencia de ejecución
- Run 47681791751: el integrador recuperó el recorte QR, pero terminó con NameError en el log (pix.width/pix.height). El script se corrigió para usar qr.width/qr.height.
- El paso de medios históricos se omitió al detenerse el job; el próximo run debe completar la integración y publicar historical-pdf-media (37 recursos).





## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.




## MAN-CP-HISTORICAL-PDF-MEDIA-001 — corrección de colisión
- El primer artefacto historical-pdf-media contenía 37 filas de índice pero 36 archivos por colisión entre p009_img002 de los dos PDF.
- Workflow corregido: prefijos exactos según documento y validación de 37 nombres/archivos únicos. Repetir publicación antes de inspeccionar.
- M7 incorpora rótulo de procedencia del manual de usuario Ford Territory 2025 en F29; queda por cotejar el orden PDF F29→RY02 frente a Word/M7 RY02→F29.





## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.



## MAN-CP-PDF-FORD-CAPTION-001
- M7 conserva el rótulo fuente del manual de usuario Ford Territory 2025 en la figura F29.
- Diferencia pendiente de cotejo visual: el PDF ordena F29 antes de RY02; el Word/M7 ordena RY02 antes de F29. No reordenar hasta la etapa auditor/editor.




## MAN-CP-HISTORICAL-PDF-MEDIA-002 — comparación cruzada
- Los 37 medios PDF históricos ya se publican sin colisiones (11 + 26).
- Workflow ampliado para publicar 221 medios DOCX verificados, 10 no estándar (8 WDP y 2 WMF/EMF) y assets de imágenes referenciados por M1–M12.
- Próximo: cotejar los 37 PDF con los 221 Word y assets actuales; resolver formatos no estándar; integrar solo recursos únicos vigentes y documentar duplicados/obsoletos.





## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.




## MAN-CP-PDF-MEDIA-M4-M7-002 — checkpoint (2026-12-06)
- Rama: `redesign/manual-ux-2026-11-30`; HEAD comprobado antes del commit documental: `c3c32fa9f1fc16d295655427adaa11130fab5450`. Base protegida `main` sin modificar.
- Run extracción selectiva `47678069602` SUCCESS; artefacto `main-pdf-m4-m7-media` con 14 recursos revisado.
- M4: imágenes de puntos de conexión p.41 y recorrido de cableado p.42 ya están integradas. M7: figuras de advertencia, Ford Territory, Yamaha WR155 e Italika DM150 ya tienen equivalentes; QR Yamaha decodificado y coincide con el enlace.
- Pendientes de migración: cotejar p.73 img003 (diagrama de relé con leyenda «No es necesario cortar ningún cable») contra las figuras actuales e integrarlo si es exclusivo; revisar cuatro recursos oscuros en renders de página completa.
- Diferencia registrada para auditoría/editoría: PDF ordena F29→RY02; Word/M7 RY02→F29. No reordenar aún.
- Pages build/deploy run `47683786933` SUCCESS.
- Siguiente: resolver el diagrama p.73 y los recursos oscuros; después continuar inspección de los 37 medios de los PDF históricos. No iniciar aún la auditoría visual/editorial global.




## MAN-CP-HISTORICAL-PDF-MIGRATION-002 — checkpoint (2026-12-06)
- Artefacto histórico corregido del run `47682674969` descargado e inspeccionado: 37 medios PDF únicos, sin colisión de nombres.
- Hoja de contacto revisada y mapeo preliminar de temas a M2–M7 registrado en la auditoría histórica.
- No se declara que los 37 recursos estén duplicados ni migrados: falta cotejo individual contra 221 medios DOCX y assets HTML actuales.
- Pendientes: resolver 8 WDP y 2 WMF/EMF; integrar recursos exclusivos vigentes; justificar exclusiones/supersesiones; mantener la auditoría/editoría global aplazada hasta terminar la migración.
- Siguiente: obtener el artefacto de comparación cruzada de medios DOCX verificados y sus índices; completar matriz por SHA/contenido visual.




## MAN-CP-HISTORICAL-PDF-CROSSCHECK-002 — checkpoint (2026-12-06)
- Estado rama antes de este commit: `4cbbc7b9935e7416af62a92d70181fefb5032f31`.
- Se confirmó que el workflow incluye pasos de publicación de 221 DOCX verificados, 10 medios no estándar y todos los assets referenciados por M1–M12; esos pasos no existían en la versión ejecutada por el run histórico previo.
- Se agregó comentario identificador sin efecto funcional para disparar la extracción actualizada por push.
- Siguiente: revisar run nuevo y recuperar solo los tres artefactos selectivos; comparar por hash/dimensiones y visualmente contra los 37 recursos históricos.





## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.




## MAN-CP-PDF-MEDIA-M4-M7-003 — checkpoint (2026-12-06)
- Hallazgo auditado: PDF p.73 img003 (PNG 69,768 bytes, SHA-256 `136db1811ae1fa26c4f9bd5e94303a331ed1355e7d4910b91987d35d02687681`) contiene diagrama de relé con leyenda «No es necesario cortar ningún cable».
- M7 tiene diagramas cercanos, pero no se ha demostrado equivalencia completa. Se considera posible omisión de imagen.
- Próximo: integrar el recurso original en M7, validar hash/tamaño, agregar pie contextual y modificar integrador para reproducibilidad/idempotencia.
- Respaldos: M7 blob `f21d46006616373981628e0140f3aac1afb3920b`; script blob `e0abe3e7547fecc81a503fb51b3a7924c0fce490`.




## MAN-CP-EXTRACTION-URL-DECODE-001 — checkpoint (2026-12-06)
- Run `47685114685`: los artefactos `historical-pdf-media` (37), `docx-media-verified` (221) y `docx-media-nonstandard` (10) se publicaron correctamente; el job terminó FAILURE al preparar `manual-assets-current` porque un `src` con espacio estaba codificado como `%20`.
- Respaldo workflow: blob `40d84ea73c404aa5650f172b167e164a76374e6a`.
- Corrección: usar `urllib.parse.unquote` para decodificar el atributo `src` antes de obtener el nombre del archivo. Repetir el workflow y confirmar los tres artefactos.





## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.




## MAN-CP-HISTORICAL-UNIQUE-IMAGE-001 — checkpoint (2026-12-06)
- Cruce SHA-256 de 37 medios PDF históricos: 36 coinciden exactamente con assets web actuales; uno no coincide: histórico II p.25 img001 (foto del conjunto del interruptor de encendido y conectores).
- La foto p.25 se integrará en M7 junto al bloque 12V+/ACC/IGN/START, con pie que limita su uso a referencia visual y exige confirmar funciones con diagrama/método no invasivo.
- También se integrará en M7 el diagrama PDF consolidado p.73 img003 con leyenda «No es necesario cortar ningún cable», manteniendo alcance específico.
- Respaldos M7/script: `f21d46006616373981628e0140f3aac1afb3920b` / `e0abe3e7547fecc81a503fb51b3a7924c0fce490`.
- Pendiente: actualizar integrador idempotente, integrar ambos recursos originales y ejecutar workflow/QA. 10 medios DOCX no estándar siguen abiertos.




## MAN-CP-PDF-MEDIA-M4-M7-004 — inicio implementación (2026-12-06)
- Respaldo script: `e0abe3e7547fecc81a503fb51b3a7924c0fce490`; respaldo M7: `f21d46006616373981628e0140f3aac1afb3920b`.
- Se actualiza el integrador para incorporar dos recursos PDF no representados: foto del conector del interruptor (histórico II p.25) y diagrama de relé p.73.
- Validación estricta de tamaño/SHA; inserción idempotente; pies limitan interpretación técnica y preservan leyendas fuente.
- Siguiente: ejecutar workflow de extracción/integración, revisar los cambios automáticos, confirmar referencias y pruebas de despliegue.





## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.




## MAN-CP-PDF-MEDIA-M4-M7-004B — checkpoint (2026-12-06)
- Run `47685986095`: el integrador terminó y generó los PNG, pero el paso de Git falló al ejecutar `git pull --rebase` porque los dos assets nuevos no estaban incluidos en `git add`.
- Respaldo del workflow antes de corrección: SHA blob `94a34b08d7d53ac0f53ef48fb49ee9f12d3e61c8`.
- Corrección: validar que M7 referencia ambos recursos y que los archivos existen; agregar explícitamente `m7_interruptor_ignicion_conectores.png` y `m7_moto_rele_sin_corte.png` al staging.
- Siguiente: repetir workflow; confirmar commit de módulo+assets y build Pages.





## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.




## MAN-CP-PDF-MEDIA-M4-M7-004C — checkpoint (2026-12-06)
- Run `47686519302`: el script generó los dos PNG y el commit local los incluyó correctamente (8 archivos), pero `git pull --rebase` falló porque la extracción deja archivos no rastreados en `extraccion/`.
- Corrección: retirar pull/rebase y hacer push directo fast-forward. El workflow ya serializa extracciones; un push no fast-forward se rechazará sin forzar ni sobrescribir.
- Siguiente: ejecutar workflow, verificar commit remoto y build Pages.





## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.




## MAN-CP-PDF-MEDIA-M4-M7-004D — checkpoint (2026-12-06)
- Se identificaron dos llamadas `git pull --rebase` en pasos de integración distintos. Ambas se retiraron para que los archivos temporales de `extraccion/` no bloqueen la publicación.
- Se mantiene push directo fast-forward, sin force; un cambio concurrente no fast-forward será rechazado.
- Próximo: repetir workflow y verificar commit remoto con M7 y los dos PNG.





## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.



## MAN-CP-PDF-MEDIA-M7-UNIQUE-002 — integración (2026-12-06)
- M7 integra dos recursos fuente antes no referenciados: histórico II p.25 img001 (foto del conector del interruptor) y PDF consolidado p.73 img003 (diagrama de relé con leyenda «No es necesario cortar ningún cable»).
- Assets: m7_interruptor_ignicion_conectores.png (577,445 bytes, SHA-256 8587ad985594b45e8f40885b4b8c9841fa5fc0f2817a2e72b757683c8d031a39); m7_moto_rele_sin_corte.png (69,768 bytes, SHA-256 136db1811ae1fa26c4f9bd5e94303a331ed1355e7d4910b91987d35d02687681).
- El integrador valida tamaño/hash y evita duplicar las figuras. Beta visual pendiente.




## MAN-CP-NONSTANDARD-MEDIA-001 — checkpoint (2026-12-06)
- M4/M7 y PDF históricos: migración de medios completada. Commit integración `4ba87284b08a8085334fc4e878e56fbef21c9b23`; extracción SUCCESS run `47687194942`; Pages deploy SUCCESS run `47687354139`.
- M7 añade foto de interruptor (histórico II p.25) y diagrama de relé p.73, con pies contextualizados y validación SHA-256.
- Los 37 medios históricos: 36 coinciden por SHA con assets web; el único no coincidente fue integrado. Cuatro XObjects oscuros no son visibles en renders de página completa.
- 10 medios Word no estándar inspeccionados: nueve resueltos por duplicación, marca o formulario de ejemplo ya representado limpio; queda `Manual Borrador_parte II.docx` `hdphoto1.wdp` (relé gris) pendiente de confirmar relación OOXML y contexto.
- Siguiente: resolver WDP gris; después cerrar migración de las 14 fuentes y entrar en auditoría/editoría global de contenido, figuras, orden, proporciones y presentación móvil/escritorio.




## MAN-CP-DOCX-NONSTANDARD-OOXML-001 — checkpoint (2026-12-06)
- 9 de 10 medios no estándar resueltos visualmente; único pendiente `Manual Borrador_parte_II__hdphoto1.wdp` (relé gris), sin contexto en el índice de imágenes.
- Se incorpora al workflow una auditoría OOXML de todas las relaciones de medios no estándar para identificar si el archivo está referenciado, sin relación o con relación no utilizada.
- Siguiente: revisar artefacto `docx-nonstandard-reference-audit`; si el WDP es huérfano, documentar y cerrar; si está referenciado, migrar según contexto.





## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.




## MAN-DOCX-NONSTANDARD-OOXML-002 — corrección de extracción (2026-12-06)
- La auditoría OOXML del run `47687812487` encontró 11 relaciones de medios WDP/WMF/EMF, todas referenciadas. Sin embargo, el ZIP de inspección solo contiene 10 archivos: falta `Manual Borrador_parte_II__hdphoto2.wdp` (rId16).
- Se corrige el workflow para extraer directamente todos los medios no estándar desde cada ZIP DOCX, con índice de relaciones y hash; se elimina el conteo fijo de 10 y la dependencia del inventario derivado.
- Próximo: ejecutar extracción, inspeccionar el recurso faltante y resolver individualmente los 11 recursos antes de cerrar el lote.





## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.




## MAN-CP-HISTORICAL-CROSSCHECK-002 — conciliación de medios históricos y DOCX (2026-12-06)
- Run `47693991502` SUCCESS. El artefacto `manual-assets-current` contiene 166 recursos; el ZIP histórico contiene 37 medios únicos.
- PDF históricos: 36/37 coincidencias binarias SHA-256 con assets actuales; el recurso distinto de histórico II p.25 img001 ya está integrado en M7 con hash validado. Cobertura gráfica histórica 37/37 resuelta, sin duplicar recursos.
- DOCX no estándar: extracción completa de 11/11 recursos WDP/WMF/EMF y auditoría OOXML con 11/11 relaciones REFERENCED. Parte II hdphoto2 es duplicado binario exacto de Parte I hdphoto1 (SHA-256 `8bc29505ea87bb8c6b759b513c9e41aa89b4a45598773f846fa717b026e3cebf`).
- Decisiones de no duplicación documentadas para logos, formularios diligenciados/ya limpios, advertencia repetida e ilustraciones equivalentes de inspección M3.
- Pendiente recuperar contexto OOXML de rId13/rId23/rId25/rId27 para resolver el relé gris y las fotografías de relés/prueba eléctrica; no se cierra todavía la cobertura semántica de esos recursos.
- Auditoría: `Auditoria_MAN-HISTORICAL-PDF-CROSSCHECK-002.md`.
- Próxima tarea: completar el contexto de las relaciones pendientes y continuar la matriz de paridad textual de las 14 fuentes. La auditoría visual/editorial global sigue bloqueada hasta cerrar la migración completa.




## MAN-CP-OOXML-CONTEXT-001 — contexto de párrafo en relaciones DOCX (2026-12-06)
- Se amplía el paso `Audit OOXML references for nonstandard DOCX media` para registrar, además del estado de la relación, cuántos párrafos usan cada rId y el texto del párrafo donde aparece.
- La salida `docx-nonstandard-reference-audit.tsv` ahora incluye `usos` y `contexto_parrafo`; el objetivo es ubicar los WDP/WMF/EMF sin inferir su destino por similitud temática.
- Commit workflow: `fab5a644dc1d7e2f2cb1d5faab59c35579d8524f`.
- Pendiente: ejecutar el workflow, recuperar los párrafos de rId13/rId23/rId25/rId27 y decidir integración con base en el contexto real.
- Se mantiene la restricción: no iniciar auditoría visual/editorial global hasta terminar la matriz de cobertura de las 14 fuentes.




## MAN-CP-DASHCAM-PUSH-002 — corregir rebase interno del integrador (2026-12-06)
- Run de extracción `47695257183`: extracción y paridad de las 14 fuentes se ejecutaron, pero el job terminó FAILURE en `Integrate Dashcam JC371 as module 12`.
- Causa: `scripts/integrar_dashcam_jc371.py` todavía ejecutaba `git pull --rebase`; el rebase chocó con cambios concurrentes en `CHANGESLOGS.md`. El commit local `71a746c` no se publicó.
- Corrección: retirar el pull/rebase interno y usar push fast-forward directo; si la rama avanzó, el paso falla de forma segura y se repite desde el HEAD remoto actual.
- Commit de corrección: `b80e17c682876c1ad0df9546aa68e0c43b7ea81f`.
- Siguiente: repetir el workflow y verificar el artefacto OOXML con contexto de párrafo. El commit local fallido no debe confundirse con una publicación remota.




## MAN-CP-DASHCAM-PUSH-003 — reintento desde HEAD actualizado (2026-12-06)
- Run `47695486153`: la extracción llegó a la integración M12; el nuevo push fast-forward fue rechazado porque el job había iniciado desde el commit `b80e17c` y la rama avanzó con commits documentales concurrentes.
- La corrección de no usar rebase funcionó como barrera de seguridad: no sobrescribió ni mezcló los cambios remotos. No hubo publicación de commit M12 desde ese job.
- Se prepara un nuevo run desde el HEAD actual. La entrada de changelog que el integrador añade si falta queda incorporada previamente para evitar un commit documental redundante.
- Próximo: confirmar que M12 no genera diff y que el workflow alcanza los pasos de publicación del artefacto OOXML ampliado.





## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.




## MAN-CP-DOCX-WDP-M7-003 — instrumentación de integración (2026-12-06)
- El informe OOXML ampliado del run `47695747574` recuperó los párrafos de uso de las relaciones WDP/WMF/EMF.
- Se identificaron tres imágenes con valor visual adicional: relé de carcasa sellada (Parte II rId13), probador con brillo alto (Parte III rId23) y pareja de relés ProLink (Parte III rId27). La vista de brillo tenue (rId25) ya está representada en M2.
- Se crea `scripts/integrar_medios_wdp_m7.py`, que valida los SHA-256 fuente, convierte WDP con ImageMagick e inserta las tres imágenes en M7 de forma idempotente.
- El workflow instala ImageMagick, compila el integrador y ejecuta el paso después de las integraciones M4/M7.
- Commit de creación del integrador: `a1e4025430d90ef8d9d4ff61ff9e78d734f2731d`.
- Próximo: confirmar ejecución, publicación de los tres PNG, QA HTML5/Pages y revisión Beta. La afirmación fuente sobre brillo/voltaje queda reservada para auditoría editorial.




## MAN-CP-WDP-WORKFLOW-YAML-001 — corrección de sintaxis del workflow (2026-12-06)
- Run `47696455107` falló antes de crear jobs porque el trigger `paths` contenía el texto literal `\\n` en lugar de un salto de línea YAML.
- Se corrige el salto de línea y se incorpora `scripts/integrar_medios_wdp_m7.py` al comando `py_compile`.
- La dependencia ImageMagick y el paso de integración WDP permanecen definidos.
- Próximo: repetir workflow y validar compilación/conversión de los tres recursos.





## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.




## MAN-CP-WDP-M7-004 — corregir detección idempotente del integrador (2026-12-06)
- Run `47696585396` SUCCESS, pero el paso WDP terminó sin cambios staged; verificación posterior en el HEAD remoto confirmó que las tres referencias no estaban publicadas en M7.
- Se fortalece el integrador: informa referencias y assets faltantes por separado, convierte cualquier asset ausente e inserta cada figura únicamente si su referencia falta.
- Próximo: repetir workflow y verificar por lectura remota que M7 referencia los tres PNG y que los tres archivos existen en el árbol remoto.





## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.




## MAN-CP-WDP-M7-005 — forzar staging y diagnóstico de publicación (2026-12-06)
- Run `47697038182` SUCCESS a nivel workflow, pero el integrador volvió a informar referencias/assets ausentes y terminó sin cambios staged; el HEAD remoto sigue sin las tres figuras.
- Se añade staging forzado de los PNG y registro de referencias, tamaños, estado Git y diff staged. Si faltan medios pero no hay diff, el integrador fallará en lugar de declarar éxito.
- Próximo: repetir y revisar el diagnóstico exacto del job antes de marcar integración.





## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.




## MAN-CP-DOCX-WDP-M7-006 — integración verificada en remoto (2026-12-06)
- Run de extracción `47697403455`: SUCCESS.
- El integrador `scripts/integrar_medios_wdp_m7.py` generó y validó los tres PNG desde los WDP originales, registró los hashes fuente y realizó push fast-forward.
- Commit de integración: `132b79470bdb1d3b5b3c5785f6e8a31a8eee472a`.
- Verificación remota del HEAD: existen `m7_rele_carcasa_sellada.png`, `m7_probador_linea_brillo_alto.png`, `m7_reles_prolink_12v_24v.png`; los tres nombres también aparecen referenciados en `modulos/modulo7.html`.
- Auditoría contextual: `Auditoria_MAN-DOCX-NONSTANDARD-OOXML-003.md`.
- Pendiente: Pages build `47697588816` y pruebas visuales responsive; revisar editorialmente la afirmación fuente sobre brillo del probador antes de la fase final.




## MAN-CP-PARIDAD-PARTE-I-001 — omisión confirmada y discrepancias de fuente (2026-12-06)
- Se contrastaron los candidatos de Parte I con M1/M2/M3/M4/M5/M10.
- Omisión confirmada: «Datos de instalación», incorporada como término 19 del glosario de M10.
- Las definiciones operativas, modelos GV300/GV58LAU/GV75W, multímetro y tipos de probador revisados ya tienen cobertura equivalente; no se duplican.
- Pendientes técnicos: identificar si «GV50Lau» es modelo distinto o error de rotulación frente al arnés GV58LAU de seis conductores; validar la explicación fuente del diodo LED en probadores digitales.
- Auditoría: `Auditoria_MAN-PARIDAD-PARTE-I-001.md`.
- No se declara cerrada toda la paridad de los 53 candidatos automatizados; se continúa con los candidatos restantes y otras fuentes.




## MAN-CP-PARTE-III-CABLES-001 — instrumentar integración de calibre/empalmes (2026-12-06)
- Se crea `scripts/integrar_medios_parte_iii_m4.py` para migrar image41/image42 de Parte III a M4 con validación SHA-256.
- El script incorpora calibre 16 café para relé/corte, calibre 22 para extensión del arnés y la advertencia de no sustituir 16 por 22 en el circuito de corte; también añade la figura de empalmes escalonados.
- El workflow incluye el script en paths, py_compile y un paso posterior a la integración WDP de M7.
- Commit de creación del integrador: `17f671932a559264a09d4ad8e2b6d6cdf7fcd0e7`.
- Pendiente: ejecutar el workflow y validar el commit con M4, los dos PNG y los registros.




## MAN-CP-WDP-YAML-006 — corrección preventiva del trigger M4 (2026-12-06)
- Al registrar el integrador M4 se detectó que la nueva ruta del trigger había quedado como texto literal `\\n`, no como salto de línea YAML.
- Se corrigió el separador antes de ejecutar el workflow; la lista `py_compile` ya incluye el script.
- Próximo: confirmar parseo del workflow y ejecución de `integrar_medios_parte_iii_m4.py`.





## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.




## MAN-CP-PARTE-III-CABLES-002 — corregir publicación del integrador M4 (2026-12-06)
- Run `47698457154` llegó a la conversión e integración de image41/image42, generó M4 y los dos PNG, pero el push falló después del commit local `4dadbc4` por `NameError: os is not defined`.
- Se añade el import faltante y se cambian los marcadores de documentación a `002` para que el commit publicado registre el cierre real en checkpoint, tareas, changelog y Beta.
- El commit local fallido no se publicó; el siguiente workflow repetirá la integración desde el HEAD remoto y hará push fast-forward.





## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.




## MAN-CP-MIGRACION-WDP-M4-M12-007 — ejecución completa de extracción e integraciones (2026-12-06)
- Workflow `47698792160`: SUCCESS; las 11 relaciones OOXML no estándar están registradas como REFERENCED y los 11 archivos originales aparecen en el artefacto, incluida Parte II `hdphoto2.wdp` que faltaba en la publicación anterior.
- Contexto por párrafo verificado para todas las relaciones: Parte II rId13/rId16/rId19/rId25/rId28; Parte III rId23/rId25/rId27; Parte I rId17; Dashcam rId39; GPS ST rId8.
- M7: tres WDP contextualmente pertinentes ya integrados y verificados en el HEAD: `m7_rele_carcasa_sellada.png`, `m7_probador_linea_brillo_alto.png`, `m7_reles_prolink_12v_24v.png`. Auditoría `Auditoria_MAN-DOCX-NONSTANDARD-OOXML-003.md`.
- M4: contenido de calibres 16/22, advertencia de no sustituir el calibre del circuito de corte e imágenes `m4_calibres_cableado_referencia.png` y `m4_empalmes_escalonados.png` integrados; commit `34c190585928f3e3b2cfa01aa85fd141793d3e5f`.
- M12: integración Dashcam JC371 publicada en commit `f7fa1cb5a54ecd20d55f3939135b650e6b9212cc`; se preservó la sección de consideraciones finales y las imágenes técnicas ya cotejadas.
- El run de Pages `47698791505` SUCCESS es anterior a los commits M12/WDP/M4 más recientes; run posterior `47698959112` quedó WAITING. No se declara todavía validación de despliegue final.
- La extracción de medios no estándar y las integraciones M4/M7/M12 quedan cerradas a nivel de migración técnica; sigue pendiente el cotejo semántico de texto de las 14 fuentes y las pruebas visuales Beta. No iniciar aún la auditoría visual global.




## MAN-CP-PARIDAD-PARTE-VI-001 — criterios de viabilidad de bloqueo migrados a M4 (2026-12-06)
- Omisión confirmada en Parte VI: no estaba explícita la separación entre viabilidad de instalación GPS y viabilidad del bloqueo remoto.
- M4 incorpora criterios de no improvisar, no intervenir alta tensión/propulsión, limitar a ubicación en vehículos sin método validado y evaluar únicamente alimentación auxiliar compatible de 12–36 V sin afectar sistemas críticos.
- Se ajustó editorialmente la referencia fuente a conexión directa a batería para evitar convertirla en regla universal; se exige alimentación autorizada, compatible y protegida.
- Auditoría: `Auditoria_MAN-PARIDAD-PARTE-VI-001.md`.
- Pendiente: pruebas HTML5/Pages y Beta; continúa la paridad de las otras fuentes.




## MAN-CP-PARIDAD-PARTE-VII-001 — triage de periféricos (2026-12-06)
- Se contrastaron grupos de micrófono, parlante, buzzer, sensor de temperatura y requisitos generales de instalación de Parte VII con M2/M4.
- La cobertura es equivalente en M2 §2.3.3–2.3.6 y M4; se evitan duplicados y se mantienen referencias de pin condicionadas al modelo/revisión exactos.
- No se migra automáticamente la recomendación de empalme «cola de rata» del bloque 4 porque no coincide con el estándar mecánico actual de M4; queda pendiente de validación técnica.
- Auditoría: `Auditoria_MAN-PARIDAD-PARTE-VII-001.md`.
- El cotejo solo resuelve los grupos enumerados; Parte VII sigue abierta y la auditoría visual global continúa aplazada hasta completar las 14 fuentes.




## MAN-CP-QA-PAGEDOWN-001 — prueba de autoavance con panel largo (2026-12-06)
- QA visual 47699430166: navegación/teclado 229/230; el único fallo fue «PageDown permite avanzar al siguiente acordeón» en M4.
- El test tenía un límite fijo de 8 pulsaciones, insuficiente tras ampliar el contenido del primer panel M4. Se ajusta para recorrer hasta 24 páginas, comprobar progreso de scroll y detenerse al final real del documento; no se altera la lógica de navegación del manual.
- Próximo: ejecutar nuevamente QA visual y comprobar si el autoavance ocurre antes de alcanzar el final del panel.




## MAN-CP-A11Y-M7-M12-001 — corrección de estructura semántica (2026-12-06)
- Auditoría axe-core run 47699430166: M7 presentó tres listas con figuras como hijos directos de `ol/ul` (impacto serious); M12 presentó salto de jerarquía h1→h3 (impacto moderate).
- M7: las figuras de apoyo se reubican dentro del elemento `li` al que ilustran, sin cambiar texto ni recursos.
- M12: los encabezados de sección se normalizan a nivel h2 para no saltar el nivel desde el h1 del módulo.
- La revisión PageDown se amplió para paneles largos; ejecución del QA actualizado pendiente.




## MAN-CP-M2-MIC-001 — auditoría de preparación y aislamiento del micrófono (2026-12-06)
- HEAD auditado: `5ba4632f488fceeaeb38edce0c2b22f2e891384f`; rama de trabajo: `redesign/manual-ux-2026-11-30`; `main` permanece fuera de alcance.
- Se cotejaron Parte VII, párrafos 3–7, con M2 §2.3.3. La sección ya cubre compatibilidad, diagrama, protección del recorrido, autorización, confidencialidad, ubicación y prueba.
- Omisión confirmada: preparación previa del micrófono unido al arnés y aislamiento individual de las uniones para evitar contacto entre terminales.
- La fuente menciona soldadura con estaño y empalme «cola de rata». Su traslado queda condicionado al estándar mecánico automotriz vigente de M4; no se presentarán como métodos universales ni como sustitutos automáticos de terminales aprobados.
- Se creó respaldo exacto de M2 en `documentos/gestion/respaldo_MAN-M2-MIC-001/modulo2.html`, blob original `edbb838834eea1c697aa6b0c65cf2cf57ba31315`.
- Auditoría: `Auditoria_MAN-M2-MIC-001.md`; plan: `Plan_MAN-M2-MIC-001.md`.
- Siguiente: implementar un párrafo acotado en M2 §2.3.3, revisar el diff y registrar el Code Review.




## MAN-CP-M2-MIC-001 — implementación de preparación y aislamiento (2026-12-06)
- Commit de auditoría/respaldo: `4fe35326dda54313b37d3b8c52175dd844a9d00d`.
- M2 §2.3.3 recibe un único párrafo con la preparación previa del micrófono unido al arnés, los métodos de unión mencionados en la fuente como referencias condicionadas y el aislamiento individual completo de cada unión.
- No se universaliza soldadura con estaño ni empalme «cola de rata»; la selección queda subordinada al estándar mecánico automotriz de M4, a las especificaciones de los conductores y al procedimiento aprobado.
- Backup exacto conservado: `documentos/gestion/respaldo_MAN-M2-MIC-001/modulo2.html`, blob `edbb838834eea1c697aa6b0c65cf2cf57ba31315`.
- Diff: un párrafo añadido, cero eliminaciones; imágenes, IDs, enlaces, estilos y scripts intactos. Comparación de reversibilidad contra el backup: PASS.
- Code Review focalizado: PASS.
- No se ejecutaron pruebas de navegador, físicas ni Beta; quedan pendientes la revisión visual y la comprobación técnica del método específico de unión.
- Siguiente brecha: continuar cotejo fuente→módulo de las partes pendientes, priorizando candidatos confirmados y no falsos positivos automáticos.




## MAN-CP-M2-SPK-001 — auditoría del soporte del parlante (2026-12-06)
- HEAD auditado: `aa113a9d3fccd86fac908297ea0243e706e18d2e`; rama `redesign/manual-ux-2026-11-30`; `main` permanece intacta.
- Cotejo Parte VII, párrafos 81–89, con M2 §2.3.4: el módulo ya cubre protección, propagación de sonido, fijación firme y exclusión de paneles móviles/desmontables.
- Omisión confirmada: la fuente especifica bastidor o tubo metálico fijo que sostiene el tablero; M2 no precisaba el material/estructura del soporte.
- Backup exacto de M2 creado en `documentos/gestion/respaldo_MAN-M2-SPK-001/modulo2.html`, blob `a56008b09d2fad56e9d96b68a7bc11328bc30f7e`.
- Auditoría: `Auditoria_MAN-M2-SPK-001.md`; plan: `Plan_MAN-M2-SPK-001.md`.
- Siguiente: añadir una precisión acotada en el párrafo de ubicación, sin crear puntos de montaje universales ni alterar otros apartados.




## MAN-CP-M2-SPK-001 — implementación del soporte del parlante (2026-12-06)
- Commit de auditoría/respaldo: `e2acb78ac7b3afe2e197cf422b7e85c0ae5a24c4`.
- M2 §2.3.4 precisa fijación al bastidor principal o al tubo/soporte metálico fijo que sostiene el tablero, cuando el diseño del vehículo lo permita.
- Se conserva la propagación del sonido y la exclusión de paneles plásticos móviles/desmontables. No se prescriben puntos universales ni perforaciones.
- Backup exacto: `documentos/gestion/respaldo_MAN-M2-SPK-001/modulo2.html`, blob `a56008b09d2fad56e9d96b68a7bc11328bc30f7e`.
- Diff: un párrafo sustituido; cero cambios ajenos. Code Review focalizado PASS.
- No se ejecutó navegador ni Beta; validación visual pendiente.
- Siguiente: continuar el cotejo de candidatos confirmados de las fuentes generales antes de auditoría visual global.




## MAN-CP-M2-BUZ-001 — auditoría de ejemplo funcional del buzzer (2026-12-06)
- HEAD auditado: `32594f6eaca98351215ea69dc00e19f8a22da4ce`; rama `redesign/manual-ux-2026-11-30`; `main` intacta.
- Parte VII, párrafos 95–98, confirma un ejemplo no expresado en M2 §2.3.5: alerta audible al superar una velocidad máxima previamente programada.
- M2 ya cubre el comportamiento general por eventos configurados; se añadirá solo el ejemplo, condicionado a la disponibilidad y habilitación del dispositivo/servicio.
- Backup exacto: `documentos/gestion/respaldo_MAN-M2-BUZ-001/modulo2.html`, blob `3f6a3e0ea72b6102c1f16b9de5648a6b8b81c842`; auditoría y plan creados.
- Próximo: añadir una oración sin valores de velocidad ni pinouts universales y registrar el diff/Code Review.




## MAN-CP-M2-BUZ-001 — implementación del ejemplo funcional (2026-12-06)
- Commit de auditoría/respaldo: `346cdd535864041b53383b94f7b4dbc54d7f09ad`.
- M2 §2.3.5 incorpora el ejemplo de alerta audible al superar una velocidad máxima previamente programada, sujeto a disponibilidad y habilitación del equipo/servicio.
- No se añaden umbrales numéricos ni asignaciones de conexión universales.
- Backup exacto: `documentos/gestion/respaldo_MAN-M2-BUZ-001/modulo2.html`, blob `3f6a3e0ea72b6102c1f16b9de5648a6b8b81c842`.
- Diff: un párrafo ampliado, sin cambios ajenos; Code Review focalizado PASS.
- No se ejecutó navegador ni Beta; validación visual pendiente.
- Siguiente: continuar con el cotejo de brechas confirmadas de Parte VII y fuentes generales.




## MAN-CP-M2-TEMP-001 — auditoría del sensor de temperatura (2026-12-06)
- HEAD auditado: `e1a91785aae7dfec7aadb7f46c50ac7ce4449dbd`; rama `redesign/manual-ux-2026-11-30`; `main` sin cambios.
- Parte VII, párrafos 113–120, confirma dos detalles faltantes en M2 §2.3.6: registro de temperatura en tiempo real y detección de variaciones que puedan afectar la conservación de la carga.
- La sección ya cubre vehículos refrigerados, interfaz/módulo adicional, compatibilidad y asociación/configuración en plataforma.
- Backup exacto: `documentos/gestion/respaldo_MAN-M2-TEMP-001/modulo2.html`, blob `e3461bdb1b7dba901a0390f8485fa7c69f77d940`; auditoría y plan creados.
- Siguiente: ampliar solo el primer párrafo, sin inventar rangos ni especificaciones.




## MAN-CP-M2-TEMP-001 — implementación de información del sensor de temperatura (2026-12-06)
- Commit de auditoría/respaldo: `2ccdddb0b0e5f14673d290b2bb5eab11ac590ac5`.
- M2 §2.3.6 incorpora registro de temperatura en tiempo real y supervisión de variaciones que puedan afectar la conservación de la carga.
- Se conserva la posible necesidad de interfaz/módulo adicional; no se inventan rangos ni parámetros.
- Backup exacto: `documentos/gestion/respaldo_MAN-M2-TEMP-001/modulo2.html`, blob `e3461bdb1b7dba901a0390f8485fa7c69f77d940`.
- Diff: un párrafo ampliado; Code Review focalizado PASS; sin cambios ajenos.
- No se ejecutó navegador ni Beta; validación visual pendiente.
- Siguiente: continuar cotejo de brechas confirmadas en fuentes generales.




## MAN-CP-M2-SPK-ISO-001 — auditoría de aislamiento de conexiones del parlante (2026-12-06)
- HEAD auditado: `5cb7475583b5c9e9c318ea9432089a83d1597c8e`; rama `redesign/manual-ux-2026-11-30`; `main` intacta.
- Parte VII, párrafos 68–71, confirma que M2 §2.3.4 debe explicitar la verificación conductor-pin y el aislamiento completo de cada unión para evitar contactos entre circuitos y falsos contactos.
- La sección ya exige diagrama de modelo/revisión exactos y protección de conectores; no se modifican pinouts.
- Backup exacto: `documentos/gestion/respaldo_MAN-M2-SPK-ISO-001/modulo2.html`, blob `ddc89449a8d1325739b3fc8d144eeb81b1e8a799`; auditoría y plan creados.
- Próximo: insertar una instrucción breve y registrar diff/Code Review.




## MAN-CP-M2-SPK-ISO-001 — implementación de aislamiento del parlante (2026-12-06)
- Commit de auditoría/respaldo: `4d8426aa1906d3ba2801c31d302766f535bf3981`.
- M2 §2.3.4 añade la verificación de correspondencia conductor-pin según diagrama exacto y aislamiento completo de cada unión para evitar contactos entre circuitos y falsos contactos.
- No se alteran pinouts ni asignaciones condicionadas.
- Backup exacto: `documentos/gestion/respaldo_MAN-M2-SPK-ISO-001/modulo2.html`, blob `ddc89449a8d1325739b3fc8d144eeb81b1e8a799`.
- Diff: un párrafo añadido; Code Review focalizado PASS; sin cambios ajenos.
- No se ejecutó navegador ni Beta; validación visual pendiente.
- Siguiente: continuar cotejo de información fuente faltante en módulos restantes.




## MAN-CP-M2-FUEL-001 — auditoría del sensor de nivel de combustible (2026-12-06)
- HEAD auditado: `9635ac1b0430269277f5744871a1667eb7d74757`; rama `redesign/manual-ux-2026-11-30`; `main` sin cambios.
- Parte VII, párrafos 125–133, añade información no explícita en M2 §2.3.6: integración descrita para GV300W/GV310LAU (sujeta a revisión exacta), uso poco frecuente y ausencia de procedimiento único por variación de sensores y módulos.
- M2 ya exige compatibilidad, documentación específica y no usar pinouts/calibraciones genéricos.
- Backup exacto: `documentos/gestion/respaldo_MAN-M2-FUEL-001/modulo2.html`, blob `ba69c15e3c8930a00040280d3b279863072cd2ec`; auditoría y plan creados.
- Próximo: completar el párrafo descriptivo con esas restricciones sin introducir conexiones ni parámetros.




## MAN-CP-M2-FUEL-001 — implementación del alcance del sensor de combustible (2026-12-06)
- Commit de auditoría/respaldo: `d417c7e94b5421ff839ef8faf1e0021e64b676f6`.
- M2 §2.3.6 indica que la integración se describe para GV300W/GV310LAU, condicionada a la revisión exacta; añade uso poco frecuente y ausencia de procedimiento único por variación de sensor/tanque/módulo.
- Se mantienen consulta de documentación técnica y restricciones contra pinouts/calibraciones genéricos.
- Backup exacto: `documentos/gestion/respaldo_MAN-M2-FUEL-001/modulo2.html`, blob `ba69c15e3c8930a00040280d3b279863072cd2ec`.
- Diff: un párrafo sustituido; Code Review focalizado PASS; sin cambios ajenos.
- No se ejecutó navegador ni Beta; validación visual pendiente.
- Siguiente: continuar cotejo de información faltante en fuentes restantes.




## MAN-CP-M2-SPK-PRE-001 — auditoría de preparación previa del parlante (2026-12-06)
- HEAD auditado: `45fc8080567152425ec3653fa07cf6a374b7840d`; rama `redesign/manual-ux-2026-11-30`; `main` intacta.
- Parte VII, párrafo 77, añade que para trabajos fuera del taller los conductores de señal del parlante pueden prepararse previamente junto al arnés. M2 no expresa este flujo logístico.
- La fuente menciona soldadura con estaño; su uso no se universaliza y queda subordinado al estándar mecánico automotriz de M4 y al procedimiento aprobado.
- Backup exacto: `documentos/gestion/respaldo_MAN-M2-SPK-PRE-001/modulo2.html`, blob `b696311eb5c4d193cd5a9d3bd47f80d542a2a1e6`; auditoría y plan creados.
- Próximo: añadir la preparación previa sin modificar pinouts ni convertir la soldadura en método general.




## MAN-CP-M2-SPK-PRE-001 — implementación de preparación previa del parlante (2026-12-06)
- Commit de auditoría/respaldo: `15e849cae7d7027964ecb15507fac3c96fad9f1c`.
- M2 §2.3.4 permite preparar previamente los conductores de señal junto al arnés para trabajos fuera del taller, usando el método aprobado para los conductores y sin universalizar soldadura con estaño.
- Se conserva sin cambios la verificación conductor-pin y aislamiento individual.
- Backup exacto: `documentos/gestion/respaldo_MAN-M2-SPK-PRE-001/modulo2.html`, blob `b696311eb5c4d193cd5a9d3bd47f80d542a2a1e6`.
- Diff: un párrafo añadido; Code Review focalizado PASS; sin cambios ajenos.
- No se ejecutó navegador ni Beta; validación visual pendiente.
- Siguiente: continuar cotejo de contenido faltante de las fuentes generales.




## MAN-CP-PARTE-VII-M2-BATCH-001 — cierre de lote de brechas confirmadas (2026-12-06)
- HEAD de trabajo tras el lote: `3bf3f33fe9584eaf6f7a9c5a2b2c3c6dbd143a33`.
- M2 §2.3.3–2.3.6 recibió siete correcciones de información confirmada en Parte VII: preparación/aislamiento del micrófono; soporte metálico del parlante; ejemplo de buzzer por velocidad configurada; registro de temperatura en tiempo real y conservación de carga; verificación conductor-pin y aislamiento del parlante; alcance del sensor de combustible; preparación previa del arnés del parlante.
- Cada cambio productivo tiene backup exacto, auditoría/plan, registro de tareas, changelog y checkpoint en el commit respectivo. Code Review focalizado estático PASS.
- No se ejecutó navegador, prueba física ni Beta; validación visual pendiente.
- La auditoría central `Auditoria_MAN-PARIDAD-PARTE-VII-001.md` recibió adenda con la trazabilidad del lote.
- La migración integral sigue ABIERTA: triage de 231 candidatos Parte VII y paridad textual de 14 fuentes pendiente. La auditoría visual/editorial global no inicia hasta completar migración.
- Rama protegida `main` no fue modificada. No se hizo merge ni force push.
- Siguiente: continuar cotejo de brechas confirmadas en las fuentes generales y registrar cada cambio con respaldo y checkpoint.




## MAN-CP-M3-RECEPTION-001 — auditoría de saludo y presentación (2026-12-06)
- HEAD auditado: `b0bc5e09cf46774165ed499a8cae719e099cf6c6`; rama `redesign/manual-ux-2026-11-30`; `main` intacta.
- Parte II, párrafos 189–190, describe saludo cordial y presentación formal del técnico. M3 §3.1.3 no lo expresa antes de las verificaciones de recepción.
- Backup exacto: `documentos/gestion/respaldo_MAN-M3-RECEPTION-001/modulo3.html`, blob `cbaf01f78fe5bb4b45f7cd374f6036e9921dbfd7`; auditoría y plan creados.
- Próximo: añadir un párrafo breve al inicio de §3.1.3 y registrar diff/Code Review.




## MAN-CP-M3-RECEPTION-001 — implementación de saludo y presentación (2026-12-06)
- Commit de auditoría/respaldo: `f188b705ef8789eb98f1cf3be804fa5e8799c72e`.
- M3 §3.1.3 incorpora saludo cordial, presentación profesional y comunicación respetuosa antes de inspección y registro.
- Backup exacto: `documentos/gestion/respaldo_MAN-M3-RECEPTION-001/modulo3.html`, blob `cbaf01f78fe5bb4b45f7cd374f6036e9921dbfd7`.
- Diff: un párrafo añadido; Code Review focalizado PASS; sin cambios ajenos.
- No se ejecutó navegador ni Beta; validación visual pendiente.
- Siguiente: continuar cotejo de omisiones confirmadas de Parte II y fuentes restantes.




## MAN-CP-M5-SCREW-001 — auditoría de herramientas de desmontaje (2026-12-06)
- HEAD auditado: `64c8074dc42fe372d03be6c8cecd9d7ebfcc71fc`; rama `redesign/manual-ux-2026-11-30`; `main` intacta.
- Parte II, bloque 21, añade prohibición expresa de cinceles durante el desmontaje. M5 ya prohíbe palanca excesiva y herramienta de impacto, pero no menciona cinceles.
- Backup exacto: `documentos/gestion/respaldo_MAN-M5-SCREW-001/modulo5.html`, blob `9b522f3bcb5bf1181fbf1b60c7b7a5ded7a20b92`; auditoría y plan creados.
- Próximo: ampliar una viñeta de precauciones y registrar diff/Code Review.




## MAN-CP-M5-SCREW-001 — implementación de precaución sobre cinceles (2026-12-06)
- Commit de auditoría/respaldo: `429047d3108e580f440ca98eac9b5520b66538d1`.
- M5 amplía una viñeta para prohibir cinceles y herramientas de impacto al desmontar paneles o clips; conserva la prohibición de palanca excesiva y la preferencia por herramientas plásticas.
- Backup exacto: `documentos/gestion/respaldo_MAN-M5-SCREW-001/modulo5.html`, blob `9b522f3bcb5bf1181fbf1b60c7b7a5ded7a20b92`.
- Diff: una viñeta sustituida; Code Review focalizado PASS; sin cambios ajenos.
- No se ejecutó navegador ni Beta; validación visual pendiente.
- Siguiente: cerrar la matriz de candidatos revisados de Parte II y continuar con las partes III–VI.




## MAN-CP-PARIDAD-PARTE-II-001 — cierre de triage de Parte II (2026-12-06)
- HEAD previo: `3672a913e6861f184925b313796e7d6ad2fb9c7b`; rama de trabajo `redesign/manual-ux-2026-11-30`.
- Se revisaron manualmente los ocho bloques `POSIBLE_OMISION` de Parte II del informe de paridad. Siete tenían equivalencia suficiente o eran resumen sin instrucción adicional; dos requirieron precisión: saludo/presentación del técnico en M3 y prohibición de cinceles en M5.
- Cambios productivos: M3 commit `64c8074dc42fe372d03be6c8cecd9d7ebfcc71fc`; M5 commit `3672a913e6861f184925b313796e7d6ad2fb9c7b`.
- Code Review focalizado PASS; respaldos exactos y registros por tarea creados.
- Auditoría nueva: `Auditoria_MAN-PARIDAD-PARTE-II-001.md`.
- No se ejecutó navegador ni Beta. El cierre se limita a estos ocho candidatos, no a la migración integral de las 14 fuentes.
- Siguiente: continuar el cotejo dirigido de las partes restantes y los candidatos del PDF consolidado.




## MAN-CP-PDF-GV58LAU-CONNECTION-SEQUENCE-001 — advertencia pendiente de validación (2026-12-06)
- HEAD auditado: `be8e7ba907615eadfb008f8f0bd273d7978f2413`; rama `redesign/manual-ux-2026-11-30`; `main` intacta.
- El PDF consolidado p.13 contiene una advertencia de que GV58LAU no tiene fusible aéreo y de conectar primero la terminal negativa en versiones sin conector. No aparece en el DOCX Parte I ni en M2.
- La redacción es ambigua y puede ser riesgosa si se interpreta como secuencia de conexión a bornes de batería; no existe documentación OEM de la variante exacta en el repositorio.
- Se crea `Auditoria_MAN-PDF-GV58LAU-CONNECTION-SEQUENCE-001.md`. No se modifica contenido productivo ni se convierte la frase en procedimiento.
- Siguiente: validar con ficha/manual oficial de GV58LAU y revisar la discrepancia de denominación GV50Lau antes de decidir migración.




## MAN-CP-PDF-GV75W-CONNECTOR-001 — discrepancia de conector pendiente (2026-12-06)
- HEAD auditado: `44ddaf57c19f488a8a6d211e2168cb4e38a56d5b`; rama `redesign/manual-ux-2026-11-30`; `main` intacta.
- El PDF consolidado p.14 exige empalmes directos por una supuesta vulnerabilidad del conector GV75W; M2 prohíbe esa solución como regla general y exige validar arnés/conector compatible.
- No existe evidencia OEM, número de parte, boletín ni revisión que permita resolver la contradicción. No se modifica M2 para no promover una reparación potencialmente no autorizada ni comprometer IP67/garantía.
- Auditoría creada: `Auditoria_MAN-PDF-GV75W-CONNECTOR-001.md`.
- Siguiente: obtener documentación OEM de la revisión exacta antes de decidir migración.




## MAN-CP-MIGRACION-14-FUENTES-002 — continuidad tras lote M2/M3/M5 y PDF (2026-12-06)
- HEAD auditado antes de esta actualización: `ea985141c83f614bd45b9f87522d1a700da72600`; rama de trabajo `redesign/manual-ux-2026-11-30`.
- M2: siete brechas confirmadas de Parte VII migradas; respaldos, auditorías, planes, tareas y Code Reviews focalizados registrados.
- M3: saludo y presentación del técnico añadidos al inicio de la recepción del vehículo.
- M5: prohibición explícita de cinceles y herramientas de impacto añadida a precauciones de desmontaje.
- Parte II: ocho candidatos automáticos triageados manualmente; 8/8 resueltos dentro del alcance, dos precisiones migradas.
- PDF consolidado: dos instrucciones específicas permanecen pendientes OEM: GV58LAU (fusible/orden de terminal negativa) y GV75W (empalme directo por supuesto defecto del conector). No se modificó contenido productivo por falta de documentación oficial.
- Auditoría global actualizada: `Auditoria_MAN-MIGRACION-INTEGRAL-PDF-DOCX-001.md`.
- La migración de 14 fuentes no está cerrada. Parte VII conserva 231 candidatos por triage; los candidatos automáticos no se tratan como omisiones confirmadas.
- No se ejecutó navegador, prueba física ni Beta; las validaciones visuales siguen pendientes.
- `main` no se modificó; no se hizo merge ni force push.
- Siguiente: continuar con el cotejo de contenido único del PDF consolidado y las partes restantes, priorizando omisiones reales y validación OEM para discrepancias técnicas.




## MAN-CP-MAN-PARTE-III-HARNESS-ROUTING-002 — inicio de migración textual (2026-12-06)
- HEAD de inicio: `4ee46cbac6e10a7a9462bd0d0df77f3af0173489`; rama `redesign/manual-ux-2026-11-30`; `main` intacta.
- Fuente: Parte III, bloques 114 y 122–124; destino M4, «Distribución, tendido y protección del cableado».
- Hallazgos: falta especificar fajillas/sujetadores y completar la condición de que los componentes no queden visibles ni fácilmente accesibles. M4 ya cubre el recorrido original, riesgos físicos y no concentración en un solo panel.
- Backup exacto M4: blob `1b2f52a41fa7363d0f4e1e8e6f424346154a7e60`.
- Auditoría y plan creados. Próximo: cambio acotado a una viñeta y un párrafo; comparar y revisar.




## MAN-CP-MAN-PARTE-III-HARNESS-ROUTING-002 — migración completada (2026-12-06)
- Commit de auditoría/plan: `7f9ba882c8fb1f153a3fcc332d75d70de6617e3d`.
- M4, distribución/tendido del arnés: se especifican fajillas o sujetadores adecuados y que GPS, alimentación, conexiones, relé y botón de pánico no queden visibles ni fácilmente accesibles.
- Backup M4: blob `1b2f52a41fa7363d0f4e1e8e6f424346154a7e60`.
- Diff acotado: una viñeta y un párrafo; comparación PASS; Code Review focalizado PASS.
- No se ejecutó Beta visual.
- Siguiente prioridad: continuar el cotejo de bloques fuente de Parte III y IV con M4/M7, después seguir con las partes V y VI; la matriz de 14 fuentes continúa abierta.




## MAN-CP-MAN-PARTE-III-HARNESS-CONFIG-003 — inicio de migración textual (2026-12-06)
- HEAD de inicio: `815d85be572820ed212b604fbfcfd5d5f52a58e5`; rama `redesign/manual-ux-2026-11-30`; `main` intacta.
- Fuente: Parte III, bloque 106; destino M4, introducción de «Ensamble del arnés».
- Brecha: el párrafo solo enumera relés, botón de pánico y micrófonos; falta hacer explícitos el modelo GPS, las funciones de bloqueo/apertura y los accesorios altavoz y antenas.
- Backup M4: blob `037b06fb830b5264a76cb4562a22b60938ec8ef0`.
- Próximo: sustituir solo el párrafo introductorio, cotejar diff y revisar.




## MAN-CP-MAN-PARTE-III-HARNESS-CONFIG-003 — migración completada (2026-12-06)
- Commit de auditoría/plan: `1543bc44aae312f81ac976e9324514e6d0248571`.
- M4 introduce la definición previa del modelo GPS, funciones de bloqueo/apertura y accesorios (micrófono, altavoz, antenas, botón de pánico) antes del ensamble físico.
- Backup M4: blob `037b06fb830b5264a76cb4562a22b60938ec8ef0`.
- Diff de un párrafo; comparación PASS; Code Review focalizado PASS. Beta visual pendiente.
- Siguiente: continuar triage de los candidatos de Parte III, especialmente los pasos de preparación/desmontaje que aún no tienen cobertura demostrada; después seguir con Parte IV.




## MAN-CP-MAN-PARTE-III-RELAY-MARKING-004 — inicio de migración textual (2026-12-06)
- HEAD de inicio: `3011874fc167b4ffbb39d136b6b308bf8c6287be`; rama `redesign/manual-ux-2026-11-30`; `main` intacta.
- Fuente: Parte III, párrafo 294; destino M7, configuración especial L200 GL 2025.
- M7 ya pide identificar y señalizar las líneas switch/arranque, pero falta el método de marcar un solo conductor, preferentemente pin 30, tras retirar parcialmente el aislante.
- Backup M7: blob `409d3d06c6b680bc30f291d7fa4a3b0b3c36afff`.
- Próximo: añadir una frase acotada sin cambiar el diagrama/topología, revisar diff y Code Review.




## MAN-CP-MAN-PARTE-III-RELAY-MARKING-004 — migración completada (2026-12-06)
- Commit de auditoría/plan: `53d2aaf150fb40a8db60e834efa3721d83d71a6f`.
- M7, configuración especial L200 GL 2025: se añadió la instrucción de retirar parcialmente el aislante y marcar un solo conductor, preferentemente el pin 30, para distinguir líneas switch/arranque.
- Backup M7: blob `409d3d06c6b680bc30f291d7fa4a3b0b3c36afff`.
- Diff de una frase; comparación y Code Review focalizado PASS. Beta visual pendiente.
- Siguiente: continuar el triage de los candidatos restantes de Parte III; resolver solo omisiones verificadas y documentar diferencias técnicas no autorizadas.




## MAN-CP-MIGRATION-BATCH-PART-III-003 — cierre de lote y continuidad (2026-12-06)
- HEAD de implementación verificado: `1e81baf863c90e4be8c4e5837e2a39ad32e3e6d2`; rama `redesign/manual-ux-2026-11-30`; base protegida `main` sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`).
- Migraciones completadas en M4: fajillas/sujetadores adecuados; condición de que GPS, alimentación, conexiones, relé y botón de pánico no queden visibles ni fácilmente accesibles; planificación previa por modelo GPS, funciones y accesorios (micrófono, altavoz, antenas y botón de pánico).
- Migración completada en M7: marcado de un único conductor, preferentemente pin 30, para distinguir líneas switch/arranque en la configuración específica L200 GL 2025.
- Commits de auditoría/inicio: `7f9ba882c8fb1f153a3fcc332d75d70de6617e3d`, `1543bc44aae312f81ac976e9324514e6d0248571`, `53d2aaf150fb40a8db60e834efa3721d83d71a6f`. Commits de implementación: `815d85be572820ed212b604fbfcfd5d5f52a58e5`, `3011874fc167b4ffbb39d136b6b308bf8c6287be`, `1e81baf863c90e4be8c4e5837e2a39ad32e3e6d2`.
- Respaldos exactos M4/M7: `1b2f52a41fa7363d0f4e1e8e6f424346154a7e60`, `037b06fb830b5264a76cb4562a22b60938ec8ef0`, `409d3d06c6b680bc30f291d7fa4a3b0b3c36afff`. Auditorías y planes individuales registrados; diffs acotados y Code Review focalizado PASS.
- HTML5 conformance run `47704071255`: SUCCESS. Pages run `47704070187` y QA visual responsive `47704071335`: en ejecución al registrar este checkpoint; no declarar resultados aún.
- La matriz de las 14 fuentes sigue abierta. Continúa el triage de candidatos de Parte III–VII y el PDF consolidado; las discrepancias técnicas no verificadas permanecen pendientes OEM. No iniciar auditoría visual global antes del cierre textual/gráfico.
- Siguiente: continuar el cotejo de Parte IV/V y los candidatos restantes de Parte III; integrar solo omisiones confirmadas, con prioridad en contenido fuente→módulo.




## MAN-CP-MAN-PARTE-V-PUSHSTART-ACCESS-001 — inicio de migración (2026-12-06)
- HEAD de inicio: `995942e377af0cf87cb110e40c064de89bb0d610`; rama `redesign/manual-ux-2026-11-30`; `main` sin cambios.
- Fuente: Parte V, bloque 3; destino M7, introducción de apagado remoto Push Start.
- Brecha confirmada: falta advertir que el acceso al conector puede requerir desmontar paneles; M5 ya contiene el procedimiento general de desmontaje.
- Backup exacto M7: blob `654329e9450fd770f1ecb6036f846a51c5d38475`.
- Criterio de seguridad: no migrar la prueba genérica de aplicar señal negativa del DOCX; M7 exige esquema OEM y método aprobado.
- Próximo: añadir una sola oración y remitir a M5; validar diff y Code Review.




## MAN-CP-MAN-PARTE-V-PUSHSTART-ACCESS-001 — migración completada (2026-12-06)
- Commit de auditoría/plan: `ca35aac322d6a2e73d3101bc83422ac5363b3fea`.
- M7 advierte que el acceso al conector Push Start puede requerir desmontar paneles interiores y remite a las técnicas de desmontaje/protección de M5.
- Backup M7: blob `654329e9450fd770f1ecb6036f846a51c5d38475`.
- Diff de una oración; comparación PASS; Code Review focalizado PASS. Beta visual pendiente.
- No se migró la prueba genérica de aplicar señal negativa del DOCX; se mantiene el requisito de diagrama OEM y método aprobado.
- Siguiente: continuar el cotejo de Parte V y Parte VI; verificar los detalles de bomba/ignición que ya cuentan con cobertura equivalente o fueron restringidos por seguridad antes de añadir más contenido.




## MAN-CP-MAN-PARTE-IV-CRIMP-TERMINAL-002 — inicio de migración (2026-12-06)
- HEAD de inicio: `a0056b1630fd6d56393f3946afb61420a422d9d9`; rama `redesign/manual-ux-2026-11-30`; `main` intacta.
- Fuente: Parte IV, párrafo 107; destino M4, «Técnicas para remachar».
- M4 ya explica entrelazar/peinar las hebras al unir dos conductores; falta advertir que no deben cortarse para forzar el ajuste.
- Backup M4: blob `f50d296ecfc5500c8b4bfd3b29784e28b5710185`.
- Criterio: terminal apto para la cantidad y calibre de conductores; no migrar la configuración de colores/pines 85/30 por falta de contexto universal.
- Próximo: añadir una oración condicionada y revisar diff.




## MAN-CP-MAN-PARTE-IV-CRIMP-TERMINAL-002 — migración completada (2026-12-06)
- Commit de auditoría/plan: `df7e4f076a0d2641a7f47776366b3e5f96824f26`.
- M4 indica no cortar hebras para forzar dos conductores en un terminal y exige que este sea apto para la cantidad y calibre; si no caben sin forzar, usar conexión aprobada alternativa.
- Backup M4: blob `f50d296ecfc5500c8b4bfd3b29784e28b5710185`.
- Diff de una oración; comparación PASS; Code Review focalizado PASS. Beta visual pendiente.
- No se migró la asignación de cables blanco/café a pines 85/30 por ser una configuración específica sin contexto suficiente para generalizar.
- Siguiente: continuar Parte IV/V con los candidatos restantes, y después completar el triage de Parte VI y el PDF consolidado.




## MAN-CP-MAN-PARTE-VI-MOTO-CDI-AC-001 — inicio de migración (2026-12-06)
- HEAD de inicio: `e5b25dd60985ed5ee8209abd15bb32e9a3daab19`; rama `redesign/manual-ux-2026-11-30`; base protegida `main` sin cambios.
- Fuente: Parte VI, párrafos 3–5; destino M7, apartado de señal CDI/ahogador.
- M7 ya contempla el riesgo de apagado accidental y el uso de interfaz validada; falta explicar que ciertas señales CDI–bobina pueden ser AC/pulsantes y variar con RPM.
- Backup M7: blob `e5d6dcbb1d7c6c84c4e3a210d36791a56e2db57d`.
- Criterio: no migrar un método universal de corte ni asignación de pines; advertir sobre compatibilidad eléctrica y procedimiento OEM.
- Próximo: añadir advertencia contextual y revisar diff.




## MAN-CP-MAN-PARTE-VI-MOTO-CDI-AC-001 — migración completada (2026-12-06)
- Commit de auditoría/plan: `93d5fd4d9bffd467606de5400e26b5987d57c831`.
- M7 advierte que algunas señales CDI–bobina de alta son AC pulsantes y varían con RPM; no tratarlas como DC constante ni usar interfaz genérica sin verificar compatibilidad con documentación del modelo.
- Backup M7: blob `e5d6dcbb1d7c6c84c4e3a210d36791a56e2db57d`.
- Diff de un párrafo; comparación PASS; Code Review focalizado PASS. Beta visual pendiente.
- Siguiente: revisar las restantes fuentes de Parte VI y luego los candidatos del PDF consolidado; mantener la revisión visual global en espera del cierre de migración.




## MAN-CP-MIGRATION-CURRENT-2026-12-06 — estado consolidado y continuidad
- HEAD verificado: `8c6b8ae96066e85ecce25cadf99165b10ba31336` en `redesign/manual-ux-2026-11-30`; `main` protegida permanece en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9` (sin modificaciones).
- Migración más reciente: Parte VI, párrafos 3–5 → M7, advertencia de que ciertas señales CDI–bobina de alta pueden ser AC pulsantes y variar con RPM. Commit de auditoría/plan `93d5fd4d9bffd467606de5400e26b5987d57c831`; implementación `8c6b8ae96066e85ecce25cadf99165b10ba31336`; backup M7 blob `e5d6dcbb1d7c6c84c4e3a210d36791a56e2db57d`.
- Revisión del párrafo Parte VI sobre señal IGN: cobertura equivalente ya existe en M7 (la entrada IGN del GPS debe ser independiente del circuito interrumpido); no duplicar.
- Revisión de antena/periféricos Parte V: cobertura ya existe entre M8 y M9; no duplicar.
- Migraciones textuales previas: M4 fajillas/discreción/planificación del arnés; M7 marcado del conductor en caso L200 GL 2025; M7 acceso a conector Push Start y referencia a M5; M4 conservación de hebras al remachar.
- Checkpoint previo contenía registros históricos de inicio/implementación, pero no identificaba el HEAD actual; este registro consolida el punto de continuación.
- Pruebas del commit `8c6b8ae96066e85ecce25cadf99165b10ba31336`: HTML5, QA visual responsive y Pages en ejecución al actualizar este checkpoint; no declarar resultados hasta su cierre. Beta visual de las migraciones anteriores sigue pendiente.
- Siguiente prioridad: completar triage de los párrafos restantes de Parte VI (incluyendo restricciones de vehículos, procedimiento de apertura y conexiones), luego Parte VII y PDF consolidado; migrar solo brechas confirmadas y no duplicar contenido ya cubierto.




## MAN-CP-PARTE-VI-TRIAGE-CLOSE-2026-12-06
- HEAD antes de registro: `d2804685c079f507940ba33dcd0ef05faf86c23a`; `main` protegida en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9` (sin cambios).
- Parte VI: triage textual de contenido restante cerrado. Cobertura confirmada de IGN independiente, señales de apertura, pruebas, antenas y micrófono; no se duplican apartados existentes.
- No se migraron procedimientos de forzar pestillos/desconectar sensores ni pruebas invasivas con lámpara incandescente; M7 mantiene procedimientos OEM y no invasivos.
- La brecha CDI AC/pulsante se integró en M7 mediante commit `8c6b8ae96066e85ecce25cadf99165b10ba31336`; checkpoint de estado anterior `d2804685c079f507940ba33dcd0ef05faf86c23a`.
- Pendiente: gráficos y Beta de Parte VI; seguir con triage Parte VII y PDF consolidado.




## MAN-CP-PARTE-VII-CRIMP-DECISION-2026-12-06
- HEAD de inicio del registro: `58cb9b242769a7d78222055b14588fb0fe3d12ba`; rama `redesign/manual-ux-2026-11-30`; `main` no modificada.
- Discrepancia «cola de rata» de Parte VII resuelta: no migrar como alternativa general, por falta de especificación de retención mecánica, alivio de tensión y resistencia a vibración automotriz.
- M2 ya cubre sensor de combustible con compatibilidad condicionada y documentación específica; no crear método único.
- Las pruebas con lámpara incandescente y los cortes BCM no se migran como instrucciones universales; requieren método OEM y evaluación del circuito.
- Continúa abierta la revisión de candidatos restantes de Parte VII y PDF consolidado.




## MAN-CP-MAN-PDF-PANEL-REASSEMBLY-001 — inicio de migración (2026-12-06)
- HEAD de inicio: `78462d4fa057cad8d811778a8fd888a24d256fbb`; rama `redesign/manual-ux-2026-11-30`; `main` sin cambios.
- Fuente: PDF consolidado, bloque de paridad 548; destino M6, panel 6.2.
- Brecha: M6 contiene desmontaje, pero no checklist de reinstalación de paneles/fijaciones/conectores.
- Backup M6: blob `6c9104e99cd06d92386bca2686b8bd5415f2d28c`.
- Alcance: añadir checklist compacto sin renumerar acordeones; limpieza remite a 6.4.
- Próximo: implementar y revisar diff.




## MAN-CP-MAN-PDF-PANEL-REASSEMBLY-001 — migración completada (2026-12-06)
- Commit de auditoría/plan: `9606762bc3ba06a217d9e3ebbfeb3260b635e102`.
- M6 §6.2 incluye ahora checklist de reinstalación de paneles y componentes: fijaciones, tornillos, alineación, clips, arnés, conectores y daños visibles; limpieza remite a 6.4.
- Backup M6: blob `6c9104e99cd06d92386bca2686b8bd5415f2d28c`.
- Diff de un bloque compacto; comparación PASS; Code Review focalizado PASS. Beta visual pendiente.
- Próximo: continuar cotejo del PDF consolidado con M3/M4/M7/M8/M9; priorizar brechas de checklist de entrega y pruebas con monitoreo que no estén ya cubiertas.




## MAN-CP-PDF-TRIAGE-2026-12-06
- HEAD de implementación: `6dbbb2402759d29e76523ca6841b59cdc9df2f08`; `main` protegida permanece en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`.
- PDF consolidado: bloque 548 confirmado como omisión y migrado a M6 §6.2 (reinstalación de paneles). Bloques 531/558, 580, 616/642 tienen cobertura equivalente en M4/M6/M8.
- Se excluyen como instrucciones universales los cortes BCM, intervenciones de bobina sin procedimiento de modelo y pruebas con lámpara incandescente en líneas electrónicas.
- Implementación M6 commit `6dbbb2402759d29e76523ca6841b59cdc9df2f08`; backup blob `6c9104e99cd06d92386bca2686b8bd5415f2d28c`.
- HTML5, QA responsive y Pages para el commit de implementación están en ejecución al registrar este checkpoint.
- Siguiente: continuar triage de candidatos PDF de menor puntuación/longitud y candidatos restantes Parte VII; luego cotejo gráfico de 14 fuentes.




## MAN-CP-MAN-PARTE-VII-RELAY-CHATTER-001 — inicio de migración (2026-12-06)
- HEAD de inicio de tarea: `07c360700d0d246dfc70531bf154cd637aad9a25`; rama `redesign/manual-ux-2026-11-30`; `main` protegida permanece en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`.
- Fuente: Parte VII, bloques 509–521; destino M7 §7.1.
- Omisión confirmada: diagnóstico de zumbido/vibración del relé por ciclo repetitivo de activación y desactivación cuando la bobina depende del circuito conmutado.
- Auditoría: `Auditoria_MAN-PARTE-VII-RELAY-CHATTER-001.md`; plan: `Plan_MAN-PARTE-VII-RELAY-CHATTER-001.md`.
- Backup M7: blob `26dad755f40d03a6dba967e23123c6d09deea433`.
- Alcance: añadir diagnóstico y criterios de verificación; no prescribir inversión universal de terminales ni cambiar topologías existentes.
- Próximo: implementar el bloque, comparar con el respaldo y realizar Code Review focalizado.




## MAN-CP-MAN-PARTE-VII-RELAY-CHATTER-001 — migración completada (2026-12-06)
- HEAD de implementación: `63973e5c3e0af8fa024ff0a49a2a563cb90ac96a`; commit de auditoría/plan: `f1b542d79e947bbdd43dd8418ed71b902dc9b729` / `a2669fd7c7ca75557ab28915e44f149818a6477a`.
- M7 §7.1 incorpora diagnóstico de zumbido/vibración del relé por ciclo repetitivo de alimentación de bobina, revisión condicionada al diagrama y verificación de funcionamiento estable.
- Backup M7: blob `26dad755f40d03a6dba967e23123c6d09deea433`; comparación exacta PASS al retirar el bloque agregado.
- Code Review focalizado PASS. Beta visual/práctica pendiente; no se declara validación de navegador ni prueba física.
- Siguiente: continuar triage de los bloques restantes de Parte VII, priorizando los grupos de diagnóstico de fallas 471–521 y verificando cada instrucción frente a M7/M8 antes de migrar.




## MAN-CP-MAN-PARTE-VII-NOSTART-FUSE-001 — inicio de migración (2026-12-06)
- HEAD documental de inicio: `c06c193b93c0b89bb2cd960132f9c1d996b93008`; rama `redesign/manual-ux-2026-11-30`; `main` permanece en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`.
- Fuente: Parte VII, bloques 479–508; destino M7 §7.1. M8 mantiene el triage y remite al procedimiento autorizado.
- Brecha: falta el diagnóstico técnico de no arranque posterior a intervenir ignición/bomba y la comprobación segura de fusibles.
- Auditoría: `Auditoria_MAN-PARTE-VII-NOSTART-FUSE-001.md`; plan: `Plan_MAN-PARTE-VII-NOSTART-FUSE-001.md`; registro: `Tareas_activas_37.md`.
- No recomendar desconexión de batería; no medir continuidad con circuito energizado; no puentear ni sobredimensionar fusibles.
- Próximo: respaldar M7, implementar el diagnóstico acotado y revisar el diff.




## MAN-CP-MAN-PARTE-VII-NOSTART-FUSE-001 — migración completada (2026-12-06)
- HEAD de implementación: `6bc518aee963177ae0fe6ef250ccc9572fe66748`; auditoría/plan: `ba98d0aea49cc6594376e9d8f9672cf6e6690c4e` / `964e603890edb6d918f81c8e962927ba1556c0ad`.
- M7 §7.1 incorpora diagnóstico de no arranque posterior al bloqueo, comprobación de fusibles y criterios de sustitución segura. M8 no se modificó.
- Backup M7: blob `df0916fce3ed9a38f902ef6c59b94377065e93a4`; comparación exacta PASS al retirar el bloque agregado.
- Code Review focalizado PASS. Beta visual/práctica pendiente; no se declara prueba física ni QA de navegador.
- Siguiente: continuar el triage de Parte VII, en particular los bloques 471–521 restantes y grupos de periféricos/diagnóstico; cotejar cada grupo con M2/M4/M7/M8 antes de decidir migración.




## MAN-CP-MAN-PARTE-VII-BATTERY-IGN-TRIAL-001 — inicio de migración (2026-12-06)
- HEAD documental de inicio: `8c4cce9bb0c0f3f9f1f12ba64aae500132b6d577`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios.
- Fuente: Parte VII, bloques 706–720; destino M8 §8.4.4. El resto del diagnóstico de consumo parasitario ya está cubierto en M8 §8.4.
- Brecha: falta documentar la prueba temporal y opcional de alimentar el GPS desde ignición verificada, con coordinación de Monitoreo y restauración de funciones.
- Auditoría/plan: `Auditoria_MAN-PARTE-VII-BATTERY-IGN-TRIAL-001.md` / `Plan_MAN-PARTE-VII-BATTERY-IGN-TRIAL-001.md`.
- Backup M8: blob `8e2760edec760546ff3ef772affdaad57bae9bb1`.
- Próximo: implementar el bloque sin instrucciones de conexión física y sin cambiar configuración permanente por defecto.




## MAN-CP-MAN-PARTE-VII-BATTERY-IGN-TRIAL-001 — migración completada (2026-12-06)
- HEAD de implementación: `0d635eb5bc6bc2b39f7637848b1aecda61611eb4`; auditoría/plan: `ae8a06e0bb7ba530591dafcbf67a003e6853f8ea` / `55f2626f5a62af9c346b232fe40e9ce8c97ed067`.
- M8 §8.4.4 incorpora prueba temporal y autorizada de alimentación por ignición, coordinación con Monitoreo, efectos sobre funciones de estacionamiento/alertas y restauración final.
- Backup M8: blob `8e2760edec760546ff3ef772affdaad57bae9bb1`; comparación exacta PASS al retirar el bloque agregado.
- Code Review focalizado PASS. Beta visual/práctica pendiente; no se declara prueba física ni QA de navegador.
- Siguiente: continuar triage de los bloques de Parte VII sobre diagnóstico de descarga de batería y periféricos, separando cobertura existente, omisiones reales y recomendaciones incompatibles con las normas del manual.




## MAN-CP-MAN-PARTE-VII-DIAGNOSTIC-TRIAGE-002 — conciliación de bloques 522–808 (2026-12-06)
- HEAD al iniciar este registro: rama `redesign/manual-ux-2026-11-30`; `main` permanece en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`.
- Se cotejaron bloques 522–808 de Parte VII contra M2/M4/M7/M8. La cobertura de periféricos, no arranque, movimiento con vehículo apagado y descarga de batería se encuentra mayoritariamente integrada.
- Brechas ya migradas: zumbido del relé → M7 (`6bc518aee963177ae0fe6ef250ccc9572fe66748`); diagnóstico de fusibles/no arranque → M7 (`6bc518aee963177ae0fe6ef250ccc9572fe66748`); prueba temporal por ignición → M8 (`0d635eb5bc6bc2b39f7637848b1aecda61611eb4`).
- No se generalizan los casos específicos de cable blanco/café/pin 85; quedan pendientes de cotejo por modelo. La paridad gráfica continúa pendiente.
- Se documentó que el criterio ±0,60 mA no debe usarse como umbral universal y que la prueba de batería aislada 24–48 h no se aplica automáticamente en el vehículo.
- Auditoría actualizada: `Auditoria_MAN-PARIDAD-PARTE-VII-001.md`; registro de tarea: `Tareas_activas_37.md`.
- Siguiente: continuar el triage restante de Parte VII y luego cotejo gráfico de las fuentes; no iniciar rediseño visual global todavía.




## MAN-CP-MAN-PARTE-VII-PARKING-AREA-CLEANUP-001 — inicio de migración (2026-12-06)
- HEAD de inicio: `f2c1c3874c930ff040231f0fc58c83685516b2e5`; rama `redesign/manual-ux-2026-11-30`.
- `main` protegida verificada en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`; no se modifica.
- Fuente: Parte VII, párrafos 536–539. Destino: M4 §4.4.5.
- Omisión confirmada: la limpieza de M4 contempla residuos dentro del vehículo, pero no exige expresamente revisar el área donde estuvo estacionado y retirar restos de cable.
- Auditoría: `Auditoria_MAN-PARTE-VII-PARKING-AREA-CLEANUP-001.md`; plan: `Plan_MAN-PARTE-VII-PARKING-AREA-CLEANUP-001.md`.
- Backup exacto de M4: blob `fbe99e9e3eb87f7a5a662ad5a803ae8bd4cbf1c2`.
- Alcance: añadir un único punto de limpieza exterior; no alterar procedimientos eléctricos ni duplicar la limpieza interior.
- Próximo: implementar el punto en M4 §4.4.5, comparar contra el respaldo y realizar Code Review focalizado.




## MAN-CP-MAN-PARTE-VII-PARKING-AREA-CLEANUP-001 — migración completada (2026-12-06)
- M4 §4.4.5 incorpora la revisión del área donde estuvo estacionado el vehículo y la retirada de recortes/restos de cable.
- Commit de implementación: `03a4fd57398948f9e80a6e35375fdfddea5ebb83`.
- Backup exacto M4: blob `fbe99e9e3eb87f7a5a662ad5a803ae8bd4cbf1c2`; diff: una línea agregada, ninguna eliminada.
- Code Review focalizado PASS; no se modificaron procedimientos eléctricos ni la limpieza interior.
- Beta visual/operativa pendiente; no se declara validación de navegador ni prueba de campo.
- Siguiente: continuar con la siguiente omisión confirmada de Parte VII/PDF consolidado y mantener aplazada la auditoría visual global.




## MAN-CP-MAN-PARTE-VII-GPS-STARTUP-001 — inicio de migración (2026-12-06)
- HEAD de inicio: `03a4fd57398948f9e80a6e35375fdfddea5ebb83`; rama `redesign/manual-ux-2026-11-30`.
- `main` protegida verificada en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`; no se modifica.
- Fuente: Parte VII, párrafos 264–279. Destino: M4 §4.4.2.
- Cobertura parcial: el módulo ya exige verificar indicadores por modelo y no usar secuencias universales, pero falta expresar que se debe esperar el inicio y la comunicación antes de continuar con las pruebas.
- Auditoría: `Auditoria_MAN-PARTE-VII-GPS-STARTUP-001.md`; plan: `Plan_MAN-PARTE-VII-GPS-STARTUP-001.md`.
- Backup exacto M4: blob `ecf9d1bebfe1d6174adccc27e981295a891fc3d3`.
- Límite: no generalizar los estados LED ni la instrucción de no encender el vehículo; no recomendar desconectar la batería.
- Próximo: añadir el párrafo de puesta en marcha en M4 §4.4.2, revisar el diff y realizar Code Review focalizado.



## Trazabilidad de MAN-PARTE-VII-PARKING-AREA-CLEANUP-001
- Commit de implementación confirmado: `03a4fd57398948f9e80a6e35375fdfddea5ebb83`.
- Auditoría, plan y registro de tareas vinculados a ese commit; Beta visual/operativa continúa pendiente.




## MAN-CP-MAN-PARTE-VII-GPS-STARTUP-001 — migración completada (2026-12-06)
- Commit de auditoría/plan: `aebc68a69ae23fa99ce7e6866a3e9d63fb0aba79`.
- M4 §4.4.2 incorpora la puesta en marcha posterior a conectar el arnés: conector asegurado, espera de inicio/comunicación y derivación de estados anormales a M8/Monitoreo.
- Commit de implementación: `967e12dcde21b4acd4ab3d4726b74efcef181ae0`.
- Backup exacto M4: blob `ecf9d1bebfe1d6174adccc27e981295a891fc3d3`; diff: un párrafo agregado, ninguna eliminación.
- Code Review focalizado PASS. La conexión con vehículo apagado se condiciona al procedimiento del modelo; no se generalizan los colores LED ni se recomienda desconectar la batería.
- Beta visual pendiente; no se declara validación de navegador ni prueba de campo.
- Siguiente: continuar el triage de contenido faltante de Parte VII y del PDF consolidado.




## MAN-CP-MAN-PDF-BLOCK-ACTIVE-LOCK-001 — inicio de migración (2026-12-06)
- HEAD de inicio: `967e12dcde21b4acd4ab3d4726b74efcef181ae0`; rama `redesign/manual-ux-2026-11-30`.
- `main` protegida verificada en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`; no se modifica.
- Fuente: PDF consolidado, bloque de paridad 627. Destino: M8 §8.1.2.
- Cobertura parcial: la fila actual ya remite a Monitoreo para confirmar el bloqueo, pero falta el contexto de solicitudes vigentes de usuarios autorizados o terceros autorizados conforme al servicio.
- Auditoría: `Auditoria_MAN-PDF-BLOCK-ACTIVE-LOCK-001.md`; plan: `Plan_MAN-PDF-BLOCK-ACTIVE-LOCK-001.md`.
- Backup exacto M8: blob `d32b7f544d775282aff73e0fb0d567f96d801e5a`.
- Próximo: ampliar solo la celda existente; no instruir a eludir el bloqueo ni intervenir relés/fusibles durante el triage.



## Trazabilidad de MAN-PARTE-VII-GPS-STARTUP-001
- Commit de implementación confirmado: `967e12dcde21b4acd4ab3d4726b74efcef181ae0`.
- HTML5 conformance run `47707652312`: success; QA visual responsive run `47707652342`: en ejecución.




## MAN-CP-MAN-PDF-BLOCK-ACTIVE-LOCK-001 — migración completada (2026-12-06)
- Commit de auditoría/plan: `70b889fa72e038d8e76f10b57912dc2deb0999b7`.
- M8 §8.1.2 amplía la fila «Vehículo no enciende después de activar el bloqueo» con el contexto de solicitudes vigentes de usuarios o terceros autorizados según el servicio.
- Commit de implementación: `d3147433f112b90d6c2f90c0ddeaaa9f0a5d8220`.
- Backup exacto M8: blob `d32b7f544d775282aff73e0fb0d567f96d801e5a`; diff: una celda modificada, sin filas agregadas/eliminadas.
- Code Review focalizado PASS; se mantiene la consulta a Monitoreo y la prohibición de modificar relés/fusibles durante el triage.
- Beta de tabla móvil/escritorio pendiente.
- Siguiente: continuar con el siguiente candidato de omisión confirmado del PDF consolidado y verificar cobertura antes de modificar.




## MAN-CP-MAN-PARTE-VII-FUSE-FORMATS-001 — inicio de migración (2026-12-06)
- HEAD de inicio: `6d99740d90377e58338dde17261284bbb8ca301b`; rama `redesign/manual-ux-2026-11-30`.
- `main` protegida verificada en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`; no se modifica.
- Fuente: Parte VII, imagen 23 / párrafo 838. Destino: M7, sección de localización documental de fusibles.
- Omisión confirmada: M7 no enumera los formatos físicos comunes de fusibles que aparecen en la fuente.
- Auditoría: `Auditoria_MAN-PARTE-VII-FUSE-FORMATS-001.md`; plan: `Plan_MAN-PARTE-VII-FUSE-FORMATS-001.md`.
- Backup exacto M7: blob `a10c1cdd7c96551f43e013beae98ad637981a3c9`.
- Límite: no migrar la tabla de colores/amperajes y cargas protegidas de la imagen 22 como regla universal.
- Próximo: añadir la lista textual de formatos y la advertencia de compatibilidad; comparar el diff y realizar Code Review.



## MAN-DOCX-MEDIA-CROSSCHECK-001 — estado de medios (2026-12-06)
- 221 imágenes únicas Word cotejadas contra 170 recursos gráficos actuales.
- 18 coincidencias exactas SHA-256; 133 coincidencias perceptuales preliminares (incluyen las exactas); 88 candidatos sin coincidencia cercana.
- Los 88 candidatos no son omisiones confirmadas: requieren revisión visual/contextual por lotes.
- Lote A: Parte VII y Parte VI. No eliminar ni reemplazar recursos existentes durante el cotejo.



## Trazabilidad MAN-PDF-BLOCK-ACTIVE-LOCK-001
- Commit de implementación confirmado: `6d99740d90377e58338dde17261284bbb8ca301b`.
- HTML5 conformance run `47707958293`: success; QA visual responsive run `47707958348`: en ejecución.




## MAN-CP-MAN-PARTE-VII-FUSE-FORMATS-001 — migración completada (2026-12-06)
- M7 enumera los siete formatos físicos de fusibles y exige confirmar formato, amperaje y especificación OEM.
- No se incorporó la tabla de colores/amperajes y cargas protegidas de la imagen 22.
- Commits de implementación: `f1374f98d475370a39e2f7f198b66e2e134fc611` y `bfa45b632714221fcd2bbb4db4f44107542c41bf`.
- Backup exacto M7: blob `a10c1cdd7c96551f43e013beae98ad637981a3c9`; diff aditivo, sin eliminaciones.
- Code Review focalizado PASS; Beta de lectura móvil/escritorio pendiente.
- Siguiente: continuar el cotejo visual del lote A de medios Word (Partes VII y VI), sin declarar los candidatos perceptuales como omisiones automáticas.




## MAN-CP-MAN-PARTE-VII-FUSE-TEST-001 — inicio de migración (2026-12-06)
- HEAD de inicio: `d3147433f112b90d6c2f90c0ddeaaa9f0a5d8220`; rama `redesign/manual-ux-2026-11-30`.
- `main` protegida verificada en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`; no se modifica.
- Fuente: Parte VII, imágenes 20–21. Destino: M7, sección de fusibles.
- Omisión confirmada: falta el procedimiento de inspección visual y comprobación de un fusible sospechoso.
- Auditoría: `Auditoria_MAN-PARTE-VII-FUSE-TEST-001.md`; plan: `Plan_MAN-PARTE-VII-FUSE-TEST-001.md`.
- Backup exacto M7: blob `251ffadde407ea560697b24523063f422dd03d8d`.
- Límites: no universalizar llave/tierra/indicador de prueba; continuidad solo con circuito desenergizado según OEM; no desconectar batería como paso general; no aumentar amperaje ni puentear.
- Próximo: añadir la subsección y verificar el diff.




## MAN-CP-MAN-PARTE-VII-FUSE-TEST-001 — migración completada (2026-12-06)
- M7 incluye inspección visual, uso condicionado de probador/multímetro y sustitución por el mismo formato/capacidad OEM.
- No se universalizaron posición de llave, tierra de referencia ni patrón de iluminación de un extremo.
- Commit de implementación: pendiente de publicación en este registro.
- Backup exacto M7: blob `251ffadde407ea560697b24523063f422dd03d8d`; diff aditivo, sin eliminaciones.
- Code Review focalizado PASS; Beta de lectura móvil/escritorio pendiente.
- Siguiente: continuar el cotejo visual del lote A de medios Word (Partes VII y VI).




## MAN-CP-MAN-PARTE-VII-FUSE-TEST-001 — ampliación de seguridad (2026-12-06)
- Se precisa apagar el vehículo antes de retirar/sustituir el fusible.
- Antes de volver a encender, revisar cableado y conexiones intervenidas; si el fusible nuevo vuelve a fundirse, suspender pruebas y localizar la causa.
- No se recomienda desconectar la batería como paso general.
- Backup de esta revisión M7: blob `71f4faf579ea1e4a789f5513795b0a1193e03f6c`; la corrección se limita al paso de inspección y al paso de verificación antes de reiniciar.



## Trazabilidad MAN-PARTE-VII-FUSE-FORMATS-001
- Commit de implementación confirmado: `d3147433f112b90d6c2f90c0ddeaaa9f0a5d8220` (HTML5 conformance PASS; QA visual responsive run `47708996131` en ejecución al último chequeo).




## MAN-CP-MAN-PARTE-VII-MEDIA-TRIAGE-001 — lote A1 (2026-12-06)
- 20 imágenes fuente de Parte VII revisadas y clasificadas.
- La información de imágenes 20–21 y 23 ya se migró en texto a M7; imagen 22 se excluye como tabla universal; LED/sensor combustible requieren validación de modelo y la instrucción de ocultar el micrófono queda pendiente de privacidad/aviso.
- Auditoría: `Auditoria_MAN-PARTE-VII-MEDIA-TRIAGE-001.md`; plan: `Plan_MAN-PARTE-VII-MEDIA-TRIAGE-001.md`.
- Siguiente: Parte VI, lote A2 (21 candidatos); no declarar cerrada la integración visual.




## MAN-CP-MAN-DOCX-MEDIA-CROSSCHECK-001 — clasificación inicial completada (2026-12-06)
- 221 imágenes únicas fuente comparadas con 170 recursos gráficos actuales.
- 18 coincidencias exactas SHA-256; 133 coincidencias perceptuales; 88 candidatos sin coincidencia cercana.
- Los 88 candidatos fueron revisados y clasificados por fuente; seis pares atípicos se inspeccionaron visualmente y se confirmaron equivalentes tras diferencias de compresión/recorte.
- No se integraron imágenes duplicadas ni se eliminaron recursos. Se documentaron los casos pendientes de privacidad/modelo y las figuras cuyo contenido ya está representado.
- Auditoría: `Auditoria_MAN-DOCX-MEDIA-CROSSCHECK-001.md`; plan: `Plan_MAN-DOCX-MEDIA-CROSSCHECK-001.md`.
- Siguiente: continuar el triage textual del PDF consolidado, empezando por el siguiente lote de bloques con baja cobertura.




## MAN-CP-MAN-PDF-GV50LAU-VALIDATION-001 — validación pendiente (2026-12-06)
- HEAD de análisis: `abf9779a9b51d9be6d32a3ded98e265d8261477e`; rama `redesign/manual-ux-2026-11-30`.
- `main` protegida: `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`; sin cambios.
- Fuente: PDF consolidado, bloques 54–56.
- M2 no incluye GV50LAU y no se encontraron referencias en M1–M12.
- Backup M2: blob `37059a661acf464fc40e4b36cdc355880615243a`.
- No migrar pinout ni orden de conexión hasta confirmar vigencia, variante exacta y ficha OEM.
- Auditoría y plan: `Auditoria_MAN-PDF-GV50LAU-VALIDATION-001.md` y `Plan_MAN-PDF-GV50LAU-VALIDATION-001.md`.
- El triage del resto de candidatos continúa.




## MAN-CP-MAN-PARTE-VII-TRIAGE-BATCH-001 — primer lote textual (2026-12-06)
- 60/231 candidatos de Parte VII revisados, priorizados por menor similitud automática.
- 59 cubiertos o migrados en M1–M9; bloque 9 retenido por privacidad/aviso (micrófono oculto).
- Bloque 564 ya migrado a M8 §8.1.2 en commit `6d99740d90377e58338dde17261284bbb8ca301b`.
- Auditoría: `Auditoria_MAN-PARIDAD-PARTE-VII-001.md`; plan: `Plan_MAN-PARIDAD-PARTE-VII-001.md`.
- Siguiente: candidatos 61–120; continuar sin duplicar contenido ni generalizar secuencias/modelos.




## MAN-CP-MAN-PARTE-VII-TRIAGE-BATCH-001 — lote 2 (2026-12-06)
- Candidatos 61–120 revisados; 60/60 tienen cobertura equivalente o son encabezados/acciones ya integradas.
- Acumulado: 120/231; 119 cubiertos/migrados y 1 retenido por privacidad (micrófono oculto); 111 pendientes.
- Auditoría: `Auditoria_MAN-PARIDAD-PARTE-VII-001.md`; plan: `Plan_MAN-PARIDAD-PARTE-VII-001.md`.
- Próximo: candidatos 121–180.




## MAN-CP-MAN-PARTE-VII-TRIAGE-BATCH-001 — lote 3 (2026-12-06)
- Candidatos 121–180 revisados; 60/60 tienen cobertura equivalente en M1–M12.
- Acumulado: 180/231; 179 cubiertos/migrados y 1 retenido por privacidad; 51 pendientes.
- Auditoría: `Auditoria_MAN-PARIDAD-PARTE-VII-001.md`; plan: `Plan_MAN-PARIDAD-PARTE-VII-001.md`.
- Próximo: candidatos 181–231.




## MAN-CP-MAN-PARTE-VII-TRIAGE-BATCH-001 — cierre (2026-12-06)
- 231/231 candidatos textuales de Parte VII revisados.
- 230 cubiertos/migrados o clasificados como específicos/no universales; 1 retenido por privacidad/aviso (micrófono oculto).
- Auditoría: `Auditoria_MAN-PARIDAD-PARTE-VII-001.md`; plan: `Plan_MAN-PARIDAD-PARTE-VII-001.md`.
- Siguiente prioridad: triage de otras fuentes Word y del PDF consolidado; el candidato GV50LAU sigue pendiente de confirmación operativa/OEM.




## MAN-CP-MAN-PARIDAD-PARTE-I-001 — cierre de triage (2026-12-06)
- 52/52 candidatos vigentes de Parte I revisados; el total anterior de 53 era de una extracción previa y se corrige.
- 1 omisión confirmada (Datos de instalación) ya migrada a M10; 48 candidatos cubiertos o no técnicos.
- 2 validaciones abiertas: GV50Lau/GV50LAU vs GV58LAU y explicación del diodo LED interno de probadores digitales.
- Auditoría: `Auditoria_MAN-PARIDAD-PARTE-I-001.md`; plan: `Plan_MAN-PARIDAD-PARTE-I-001.md`.
- Siguiente prioridad: continuar triage de Parte III y resolver en paralelo las validaciones técnicas sin generalizar pinouts.




## MAN-CP-MAN-PART-I-DIGITAL-TESTER-LED-VALIDATION-001 — validación pendiente (2026-12-06)
- Fuente: Parte I, bloque 172.
- La afirmación sobre polarización/retorno por el diodo LED depende del circuito interno del probador; M5 no la generaliza.
- No migrar sin marca/modelo y ficha técnica del instrumento.
- Auditoría y plan: `Auditoria_MAN-PART-I-DIGITAL-TESTER-LED-VALIDATION-001.md` y `Plan_MAN-PART-I-DIGITAL-TESTER-LED-VALIDATION-001.md`.
- El triage de otras partes continúa.




## MAN-CP-MAN-PARTE-III-M6-DISASSEMBLY-001 — inicio de implementación (2026-12-06)
- HEAD auditado: `89f906966e5e0b827c7e98aaefda6db20958d836`; rama `redesign/manual-ux-2026-11-30`; `main` protegida.
- Fuente: Parte III, párrafos 175–177; candidatos 92–94. Destino M6 §§6.2 y 6.5.
- Respaldo exacto M6: blob `a5fc86155170e2c22e2f5e6087f539d6146df82d`.
- Omisiones: localización de tapas/fijaciones alrededor de manijas y portavasos; registro de orientación/posición de piezas; fotografías de paneles, clips y tornillos.
- Párrafo 172: sugerencia de lubricante en aerosol en conflicto con la prohibición vigente de lubricantes genéricos; no generalizar.
- Auditoría: `Auditoria_MAN-PARTE-III-M6-DISASSEMBLY-001.md`; plan: `Plan_MAN-PARTE-III-M6-DISASSEMBLY-001.md`.
- Próximo: aplicar únicamente las dos ampliaciones textuales, comparar contra backup y realizar Code Review focalizado.




## MAN-CP-MAN-PARTE-III-M6-DISASSEMBLY-001 — implementación completada (2026-12-06)
- HEAD documental de inicio: `b2d44d76d6f7e95debb7bf8b83b56742da7efb33`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios.
- M6 §6.2: ejemplos de fijaciones alrededor de manijas, portavasos y accesorios; uso de desarmador condicionado al diseño de la tapa.
- M6 §6.5: conservar orientación/posición y tomar fotografías de paneles, clips y tornillos cuando sea necesario.
- Backup exacto M6: blob `a5fc86155170e2c22e2f5e6087f539d6146df82d`.
- Diff: dos reemplazos de texto; estructura HTML, estilos, imágenes y scripts sin cambios.
- Code Review focalizado: PASS. No se recomienda lubricante genérico.
- Beta visual móvil/escritorio pendiente.
- Auditoría: `Auditoria_MAN-PARTE-III-M6-DISASSEMBLY-001.md`; plan: `Plan_MAN-PARTE-III-M6-DISASSEMBLY-001.md`.
- Siguiente: continuar el triage textual de Parte III con los candidatos no cubiertos; después cotejar Partes IV–VI.




## MAN-CP-MAN-PARTE-III-M3-TACHOMETER-001 — inicio (2026-12-06)
- HEAD de auditoría: `e067166158c9dc9b4aa1af0107749590048b843c`; rama `redesign/manual-ux-2026-11-30`; `main` protegida.
- Fuente: Parte III, párrafo 87; candidato 38. Destino M3, identificación del voltaje operativo.
- Backup exacto M3: blob `8f6ffb03dcebec0b839d068f75ba330b0aa03fc6`.
- Se añadirá únicamente la referencia al tacómetro como posible ubicación del indicador, manteniendo confirmación con multímetro.
- Auditoría: `Auditoria_MAN-PARTE-III-M3-TACHOMETER-001.md`; plan: `Plan_MAN-PARTE-III-M3-TACHOMETER-001.md`.




## MAN-CP-MAN-PARTE-III-M3-TACHOMETER-001 — implementación completada (2026-12-06)
- HEAD documental de inicio: `369c7a602377146d17c7a65b1c8d665ca3ae0c90`; rama `redesign/manual-ux-2026-11-30`; `main` protegida.
- M3 incluye el tacómetro como posible ubicación del indicador de voltaje, solo cuando el vehículo disponga de esa función.
- La lectura se conserva como referencia y se confirma con multímetro; no se reintroduce la estimación por brillo del probador.
- Backup exacto M3: blob `8f6ffb03dcebec0b839d068f75ba330b0aa03fc6`.
- Diff: una sustitución de frase; sin cambios en estructura, estilos, imágenes ni scripts.
- Code Review focalizado: PASS. Beta visual móvil/escritorio pendiente.
- Auditoría: `Auditoria_MAN-PARTE-III-M3-TACHOMETER-001.md`; plan: `Plan_MAN-PARTE-III-M3-TACHOMETER-001.md`.
- Siguiente: continuar triage de candidatos restantes de Parte III; revisar en paralelo las figuras originales y la paridad textual de las demás partes.




## MAN-CP-MAN-PARIDAD-PARTE-III-001 — cierre de triage textual (2026-12-06)
- Fuente verificada: DOCX SHA `3d1e74284d2afffedefe45fd91a540a8b7f69047`; artefacto de extracción workflow `47674695819` (commit `656fe4793ac435fc7cd7e5742e19dc05b8a57caf`).
- 91/91 candidatos textuales revisados: 85 cubiertos/sin contenido técnico independiente, 4 migrados y 2 retenidos por conflicto técnico.
- M6 candidatos 92–94: commit `e067166158c9dc9b4aa1af0107749590048b843c`.
- M3 candidato 38: commit `6e989bece93d5dfbfe91ddaf8a43e2e7a8f086fb`.
- Candidatos retenidos: 40 (brillo del probador como estimación de voltaje) y 89 (lubricante aerosol sin compatibilidad identificada).
- Candidatos 114 y 152 ya cubiertos en M4 y M7.
- Auditoría: `Auditoria_MAN-PARIDAD-PARTE-III-001.md`; plan: `Plan_MAN-PARIDAD-PARTE-III-001.md`.
- Siguiente prioridad: cotejo visual de 13 medios originales de Parte III; después continuar Partes IV–VI.




## MAN-CP-MAN-PARTE-III-MEDIA-001 — inicio de cotejo visual (2026-12-06)
- HEAD de inicio: `c3c8479ac12b939307c5d42d7db04b48886ffc3c`; rama `redesign/manual-ux-2026-11-30`; `main` protegida.
- Fuente Parte III DOCX SHA Git: `3d1e74284d2afffedefe45fd91a540a8b7f69047`.
- Auditoría global: 13 medios de Parte III sin coincidencia perceptual cercana; el triage textual 91/91 no cierra la paridad visual.
- Se añade al workflow una extracción selectiva de medios originales con hash/contexto; backup del workflow: blob `ad409925a7992fe9ab4c73bc5511298748869d3e`.
- Auditoría: `Auditoria_MAN-PARTE-III-MEDIA-001.md`; plan: `Plan_MAN-PARTE-III-MEDIA-001.md`.
- Siguiente: ejecutar extracción, inspeccionar los medios y comparar con los recursos actuales sin recrear ni alterar los originales.




## MAN-CP-MAN-PARTE-III-MEDIA-001 — corrección del workflow (2026-12-06)
- Primer run: `47738899788`, fallo en `Prepare selective Parte III media` porque el inventario aún no existía.
- Causa: el paso se ejecutaba antes de `extraer_medios_fuentes.py`; el log confirma `FileNotFoundError: extraccion/inventario_medios_fuentes.tsv`.
- Corrección: mover el paso selectivo después de generar el inventario; los pasos previos y la verificación del DOCX pasaron.
- No se alteró el documento fuente ni los medios.
- Siguiente: commit de corrección y rerun `[parity-only]`.




## MAN-CP-MAN-PARTE-III-MEDIA-001 — selección visual (2026-12-06)
- Extracción selectiva completada en workflow run `47739108297`: 49 medios únicos, 58 contextos de párrafo; 11 candidatos seleccionados para integración y 2 clasificados como equivalentes visuales.
- 11 imágenes: 5 M3 (baterías serie/paralelo, indicador de voltaje, toma 12/24 V), 3 M2 (arnés GV300/GV58LAU), 3 M7 (relé GV58LAU).
- Imagen 22 equivalente a la figura coaxial/fibra de M5; imagen 26 equivalente a los guantes ya mostrados en M5/M6. No duplicar.
- Se creó `scripts/integrar_medios_parte_iii_visuals.py` para copiar y verificar los bytes originales y actualizar M2/M3/M7.
- Backup del workflow previo a la nueva integración: blob `27dbe1ce1ca755ee37a7ee302349492c52a0aea0`.
- Próximo: ejecutar validación `--dry-run`, integrar y registrar el commit generado por Actions.




## MAN-CP-MAN-PARTE-III-MEDIA-001 — ejecución automatizada preparada
- Commit de script/workflow: `5b884704d3ade7e3e5f4fe0abd0b2abf8b20a784`.
- El workflow ejecutará el integrador solo cuando el mensaje incluya `[part-iii-media-only]`; `[parity-only]` excluye los demás integradores.
- Se ajustó el mensaje del dry-run para informar los grupos pendientes de inserción.
- Próximo: disparar la ejecución selectiva, verificar el dry-run y revisar el commit de imágenes generado por Actions.




## MAN-CP-MAN-PARTE-III-MEDIA-001 — corrección de configuración del workflow
- Se detectó un error de edición en el filtro de rutas: el script visual quedó concatenado en la ruta del integrador M4 y faltaba en py_compile.
- Corrección: rutas separadas y script añadido a py_compile; no se modifican las funciones del integrador.
- Run disparado con commit `ee22859be8b2f14c4164302bc4128fc611fa3440` queda como intento previo; el siguiente commit vuelve a disparar la ejecución aislada.




## MAN-CP-MAN-PARTE-III-MEDIA-001 — integración ejecutada
- Workflow run: 47740334163; fuente DOCX verificada por SHA Git 3d1e74284d2afffedefe45fd91a540a8b7f69047.
- Se copiaron 11 imágenes originales con SHA-256 verificado: 5 a M3, 3 a M2 y 3 a M7.
- Imagen 22 (coaxial/fibra) e imagen 26 (guantes) se reconocieron como equivalentes visuales existentes; no se duplican.
- Las figuras nuevas mantienen el archivo original y reciben alt/pie contextual; no se alteraron los binarios.
- QA visual móvil/escritorio pendiente. El hash del commit de integración se añadirá en el checkpoint de seguimiento.




## MAN-CP-MAN-PARTE-III-MEDIA-001 — commit de integración verificado (2026-12-06)
- Commit de integración generado por Actions: `6c3e22b9a7f8c396059b6075209b9791570941b0`.
- Workflow run `47740334163`: **success**, 46 pasos completados, 0 fallos.
- Integración: 11 archivos originales, 5 figuras en M3, 3 en M2 y 3 en M7.
- Los pasos de validación de medios, verificación de referencias de imágenes del manual y publicación de assets terminaron correctamente.
- El script comprobó SHA Git del DOCX, tamaño y SHA-256 de los 11 medios; los bytes copiados coinciden con los originales.
- Imagen 22 (coaxial/fibra) e imagen 26 (guantes) no se duplicaron porque ya tienen equivalentes visuales.
- Rama de trabajo HEAD: `6c3e22b9a7f8c396059b6075209b9791570941b0`; `main` continúa en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`, sin cambios.
- Pendiente: QA visual/Beta en móvil y escritorio; revisar composición y legibilidad de las figuras nuevas.




## MAN-CP-DOCX-NONSTANDARD-OOXML-003 — cierre de trazabilidad OOXML (2026-12-07)
- HEAD de trabajo verificado antes del registro: `2ee9a614559c9db4cabcc7d5a729d450925d50c8`; rama `redesign/manual-ux-2026-11-30`.
- `main` permanece en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`; no se modifica.
- Se contrastó la tarea pendiente antigua con `Auditoria_MAN-DOCX-NONSTANDARD-OOXML-003.md` y el árbol actual de Git.
- Parte II `rId13` / `hdphoto1.wdp` está contextualizado en párrafo 151 y su figura `m7_rele_carcasa_sellada.png` existe y está referenciada en M7.
- Parte II `rId16` / `hdphoto2.wdp` es duplicado SHA-256 del icono de advertencia ya representado; exclusión justificada.
- Los tres WDP únicos aprobados están presentes en assets y M7; las relaciones restantes tienen decisión de integración o exclusión documentada.
- Se actualiza `Tareas_activas.md` para cerrar la brecha de trazabilidad/migración binaria; no se marca Beta visual como completada.
- Próxima prioridad normativa: continuar la migración y cotejo de contenido fuente pendiente de las 14 fuentes; mantener la auditoría visual global para después de completar esa migración.




## MAN-CP-MAN-PARTE-IV-IGNITION-CUT-001 — inicio de auditoría (2026-12-07)
- HEAD de inicio: `027a304c6db310611b6504ddfff9e53deaca5234`; rama de trabajo `redesign/manual-ux-2026-11-30`.
- `main` protegida y sin modificaciones.
- Se verificó el DOCX Parte IV: blob Git `8cd3a2a4a845585b8d93b209df58bc72fbb9642e`.
- Brechas confirmadas: distancia de 20 cm desde el conector más cercano (párrafo 229), ubicaciones alternativas (párrafo 230) y ejemplo Ford Escape 2013–2019 (párrafo 265).
- Dos figuras originales por inspeccionar: image34.png (998,173 bytes; SHA-256 `3cd143097b273cb310b0b3bec7cfd439eaca4874274f17470079cf67ed53080f`) e image36.png (702,303 bytes; SHA-256 `83fd187790f3114fe0bed1dddabea66bf84fe6fec4fa9c811db87f573b1796d4`).
- M7 no contiene actualmente los textos «20 cm» ni «Ford Escape 2013»; no se modifica M7 en esta fase.
- Próximo: extracción selectiva, inspección visual de los dos binarios y cotejo de duplicados antes de integrar.




## MAN-CP-MAN-PARTE-IV-IGNITION-CUT-001 — extracción selectiva preparada (2026-12-07)
- Commit documental de auditoría/plan: `ef67f65a7bc4cecccaa9fc8a70e4f306b5c348e8`.
- Backup exacto del workflow previo: blob `0b5b8f4c03938820d3ffc439a744e36605deb2e8`.
- Se añade una extracción de solo dos PNG originales de Parte IV; valida SHA Git del DOCX, tamaño, SHA-256 y contexto OOXML antes de publicar el artefacto.
- No se modifica M4/M7 ni se integran imágenes en esta fase.
- Próximo: revisar el artefacto selectivo, confirmar contenido/duplicados y definir integración mínima.





## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.




## MAN-CP-MAN-PARTE-IV-IGNITION-CUT-001 — integrador preparado (2026-12-07)
- Artefacto selectivo `parte-iv-ignition-media-selective`, run `47811936404`, publicado correctamente.
- Inspección visual: image34 es una fotografía de arnés/conexiones detrás del tablero (1280 × 573); image36 es un diagrama de Ford Escape 2013–2019 con tres ubicaciones (886 × 571).
- Se conserva la composición completa y se integran como figuras independientes; no hay recreación ni recorte.
- Script: `scripts/integrar_parte_iv_ignition_cut_m7.py`, valida DOCX, hashes, contexto OOXML y backup M7 antes de editar.
- Backup exacto workflow previo: blob `7678de5026fbd711998496e4d347fdd1f0e7432f`.
- Siguiente: ejecutar únicamente este integrador con etiquetas `[parity-only][part-iv-ignition-media-only]`.



## MAN-CP-MAN-PARTE-IV-IGNITION-CUT-001 — implementación (2026-12-07)
- M7 backup exacto previo: blob 7e26eaa46f3e4274d2f0d4ddae6a77103a74e1b6.
- Se integran los originales image34 (1280 × 573) e image36 (886 × 571), con tamaño y SHA-256 comprobados contra el DOCX.
- M7 conserva el criterio de 20 cm, ubicaciones alternativas y el ejemplo Ford Escape 2013–2019; ambas figuras permanecen independientes y en orden.
- No se migra la prueba de corte con motor encendido ni el pinout 30/87a genérico.
- Beta visual móvil/escritorio pendiente.




## MAN-CP-MAN-PARTE-IV-IGNITION-CUT-001 — cierre técnico (2026-12-07)
- Commit de integración: `ad25f49796738d7ad1d10f79ad5502b66960cb71`.
- Commit de registro/checkpoint: pendiente de publicación en esta actualización.
- Workflow run `47813044576`: SUCCESS, 0 pasos fallidos.
- M7 final blob: `97ea05ac10a4156426e05a70968cf5dbf42a8c90`.
- Dos figuras originales publicadas: image34 (1280 × 573) e image36 (886 × 571); bytes sin transformar, SHA-256 verificados.
- Texto y figuras contextualizados en M7; referencias HTML únicas y assets presentes.
- La revisión visual en navegador móvil/escritorio no se declara completada; queda como tarea Beta.
- `main` permanece intacta en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`.




## MAN-CP-MAN-PARTE-IV-MOTO-RELAY-001 — migración textual (2026-12-07)
- M7 backup previo: blob `97ea05ac10a4156426e05a70968cf5dbf42a8c90`.
- Fuente: Parte IV, sección 2.9; se cotejaron los párrafos sobre relé de pulso negativo.
- Se añade junto al diagrama original que 87a no se utiliza en esta configuración, que no se corta el conductor original y que la referencia negativa recomendada es el borne negativo de la batería.
- La configuración queda condicionada al diagrama exacto del vehículo y del GPS; no se universalizan terminales ni polaridad.
- No se migra la prueba exploratoria de apagado con motor encendido.
- Próximo: comprobar diff, HTML y build de Pages; Beta visual queda pendiente.




## MAN-CP-MAN-PARIDAD-PARTE-IV-001 — triage 20/20 (2026-12-07)
- Se revisaron los 20 candidatos POSIBLE_OMISION del informe Word→HTML de Parte IV.
- Resultado: 11 cubiertos, cinco migrados/completados, una referencia de página obsoleta y tres excluidos/bloqueados por riesgo o falta de contexto técnico.
- Las migraciones están registradas en MAN-PARTE-IV-IGNITION-CUT-001 y MAN-PARTE-IV-MOTO-RELAY-001.
- No se publica el pinout blanco/café 85/30 ni el esquema 30/87a sin validación específica; tampoco se migra la prueba de corte con motor encendido.
- El triage de POSIBLE_OMISION está cerrado, pero los candidatos REVISAR_PARAFRASIS y PROBABLEMENTE_PRESENTE aún requieren revisión.
- Siguiente prioridad: continuar la paridad textual de Parte IV y luego Parte V; auditoría visual global permanece aplazada.




## MAN-CP-MAN-PARTE-IV-CUT-SAFETY-001 — migración textual (2026-12-07)
- M7 backup previo: blob `07fe776f0c5bdc2c1f19091753150d9ff1a47fec`.
- Fuente: Parte IV, párrafos 219 y 250.
- Se añade la precaución de mantener separados y aislados los extremos de un conductor cuando un procedimiento autorizado requiera interrumpirlo.
- Si el conductor no corresponde a la función buscada, M7 indica suspender la intervención y restaurar la continuidad con conector/terminal aprobado conforme al procedimiento del vehículo.
- No se migran pruebas exploratorias con el motor encendido.
- Beta visual/editorial pendiente.




## MAN-CP-MAN-PARTE-IV-CUT-ENDS-001 — inicio (2026-12-07)
- Fuente Parte IV DOCX blob: `8cd3a2a4a845585b8d93b209df58bc72fbb9642e`.
- Se detectó una figura adicional image35.png en el contexto de identificación de extremos del conductor (párrafo 263), 1,026,898 bytes, SHA-256 `ebf07867cc7bbbdf62e6c3401a43676f944209d3c565cd81ed63413d65edd72f`.
- M7 no contiene una referencia a image35 ni el paso explícito de identificación de extremos después del aislamiento.
- Backup exacto del workflow previo: blob `dd040d966c185de025e5a293530669f1e4cee929`.
- Próximo: extraer image35 selectivamente, inspeccionar su contenido y verificar duplicados antes de integrarla.




## MAN-CP-MAN-PARTE-IV-CUT-ENDS-001 — preparación de integración (2026-12-07)
- HEAD verificado: `7c9cf415829e6167eff33995b50e3ae52acf1ef5`; rama `redesign/manual-ux-2026-11-30`.
- Extracción selectiva run `47815186048`, artefacto ID `16057770927`, SUCCESS.
- Inspección visual: PNG 1280 × 572, probador de línea aplicado a conductor del arnés; tamaño y SHA-256 verificados.
- Backup M7: blob `da8dc21d7e45ad5a91cf29ed6835beff04c04bb2`.
- Integrador y workflow aislado `[part-iv-image35-only]` preparados; siguiente paso: commit, ejecución, diff/Code Review.




## MAN-CP-MAN-PARTE-IV-CUT-ENDS-001 — ejecución selectiva (2026-12-07)
- Commit de preparación: `66395a2fdfe1753cdf6a08c3cf1ddfd33b233421`.
- Integrador `scripts/integrar_parte_iv_cut_ends_m7.py` y workflow preparados; la compilación sintáctica incluye el script.
- Se dispara exclusivamente el paso `[part-iv-image35-only]`; el script valida el backup M7 y el DOCX antes de copiar la imagen.
- Próximo: revisar run, commit generado, diff y resultados del Code Review.




## MAN-CP-MAN-PARTE-IV-CUT-ENDS-001 — disparo del integrador (2026-12-07)
- Commit de preparación `66395a2fdfe1753cdf6a08c3cf1ddfd33b233421` validado por workflow de extracción: SUCCESS; compilación sintáctica completada.
- El commit de activación previo `9d0c203ef3645cef889dc676143496528f3f8cc0` ejecutó Pages correctamente, pero no disparó Extracción porque solo modificaba registros (filtro de rutas).
- Se modifica únicamente un comentario de trazabilidad del script para incluir una ruta de código en el push y activar el workflow aislado.
- El integrador sigue validando el blob original de M7 antes de escribir.




## MAN-CP-MAN-PARTE-IV-CUT-ENDS-001 — ajuste del filtro de rutas
- El push `8013ea3150c272eb7a6fcb7740c080defb334dbb` no disparó el workflow de extracción: el nuevo integrador estaba en py_compile y en los pasos, pero faltaba en el filtro `paths`.
- Se añade `scripts/integrar_parte_iv_cut_ends_m7.py` al filtro de rutas para que el próximo push active la ejecución aislada.
- No se modifica el código funcional del integrador.



## MAN-CP-MAN-PARTE-IV-CUT-ENDS-001 — implementación (2026-12-07)
- M7 backup exacto: blob da8dc21d7e45ad5a91cf29ed6835beff04c04bb2.
- image35 inspeccionada: fotografía de probador de línea sobre conductor de arnés, 1280 × 572 px.
- Tamaño 1,026,898 bytes y SHA-256 ebf07867cc7bbbdf62e6c3401a43676f944209d3c565cd81ed63413d65edd72f verificados contra DOCX.
- Figura original integrada en M7 después de la precaución de separación/aislamiento, con alt y pie contextualizados.
- No se migra asignación universal +12 V/30/87a ni prueba con motor encendido.
- Pendiente: Code Review/diff y Beta visual móvil/escritorio.




## MAN-CP-MAN-PARTE-IV-CUT-ENDS-001 — cierre técnico (2026-12-07)
- Commit de integración: `5b92e5cd2633f968f70fc9daf2266583ef69dcb2`.
- Workflow de extracción run `47826251466`: SUCCESS; integrador ejecutado sin pasos fallidos.
- Diff revisado: solo se añadió la figura image35 después de la precaución existente y se actualizaron auditoría, plan, tarea, changelog y checkpoint.
- M7 referencia el PNG una sola vez; la clase CSS existente mantiene `width:100%`, `height:auto`, `object-fit:contain` y `max-height:75vh`.
- Code Review focalizado: PASS; no se alteró el procedimiento existente ni se publicó asignación universal +12 V/30/87a.
- Pages build del commit de integración: run `47826526938`, pendiente al registrar este checkpoint.
- Beta visual móvil/escritorio sigue pendiente; no se declara verificada.
- Siguiente tarea prioritaria: continuar triage de paridad textual Parte IV para candidatos `REVISAR_PARAFRASIS` y `PROBABLEMENTE_PRESENTE`.




## MAN-CP-MAN-PARTE-IV-CUT-ENDS-001 — complemento textual (2026-12-07)
- Backup M7 previo: blob `650757544b444bd251e5fb56d44bb36561694e66`.
- Se añade después de la precaución de aislamiento la identificación de ambos extremos mediante diagrama OEM e instrumento compatible.
- No se determina función por color/posición ni se publica mapeo universal +12 V/30/87a.
- La figura image35 permanece inmediatamente después del texto, con CSS responsive existente.
- Próximo: diff/Code Review focalizado y registro del commit.

## MAN-CP-ARCHIVE-2026-12-07-002 — registro previo a addendum de auditoría
- Se traslada íntegramente un registro antiguo para mantener 30 entradas activas tras añadir el addendum F-014.

## MAN-CP-MAN-PARTE-IV-CUT-ENDS-001 — corrección de salto de línea (2026-12-07)
- Code Review del commit `93e80feb1cf83d833e2c6466b38cf6f79b45db50` detectó que el complemento textual introdujo los caracteres literales `\\n` en el HTML en lugar de un salto de línea.
- Se corrige únicamente ese separador; contenido, figura y orden permanecen sin cambios.
- Backup exacto del M7 con el defecto: blob `c7a2208758fb2c5ad75203c89af78d4f18c5d91c`.
- Los workflows HTML5, QA visual y Pages del commit previo están en ejecución; sus resultados se revisarán tras la corrección.




