# MAN-UX-EDITORIAL-001 — continuación UX101: cobertura de mockups M2/M4

- Fase: UX101 — implementación editorial delimitada.
- Estado: implementación de mockups completada; QA estática PASS; QA navegador pendiente.
- Rama: redesign/manual-ux-2026-11-30.
- HEAD base: 876863b47d75767587967b9b0c33860d0fc1c049.
- Auditoría: documentos/gestion/Auditoria_UX101_M2_M4.md.
- M2: añadir secciones 2.3.2 Antena GPS externa y 2.3.3 Servicio de micrófono, sintetizando solo contenido fuente.
- M4: añadir tendido/protección, ubicación/fijación GPS, referencia a protocolo GV300 sin pinouts, evidencia fotográfica y los cinco apartados del checklist post instalación.
- Respaldos exactos, comparación inversa, verificación de rutas/alt/IDs/responsive y Code Review obligatorios.
- Restricciones: no alterar contenido técnico, pinouts, tensiones, cableado, relés, procedimientos OEM ni prueba invasiva P0 de M7.
- QA navegador: pendiente por restricción del entorno; no declarar PASS visual.
- Plan: documentos/gestion/Plan_implementacion_UX101.md.


## C2 — implementación M2/M4 completada (2026-12-02)
- Estado: implementación de mockups completada; QA estática PASS; QA navegador pendiente.
- M2: añadidos 2.3.2 Antena GPS externa y 2.3.3 Servicio de micrófono. Jerarquía normalizada: 2.3 H2; 2.3.1–2.3.3 H3; subtítulos internos H4.
- M4: añadidos distribución/tendido/protección, ubicación/fijación, protocolo GV300 como referencia sin pinouts, evidencia fotográfica y checklist 4.4.1–4.4.5, incluida higiene/limpieza.
- Pruebas: 15/15 imágenes por módulo; 0 faltantes/extras, 0 alt incorrectos/ausentes, 0 rutas inexistentes, 0 IDs duplicados, etiquetas balanceadas, viewport y media query móvil.
- Respaldos exactos de la versión previa: M2 68d88a35243621e10ffe850a74137879943b9364; M4 27964f54d8c5526c9f0516feb2761e3404fb9bc9.
- Sin cambios en HTML productivo ni contenido OEM. Code Review estático sin bloqueantes.
- Siguiente: completar QA visual real, teclado/lector de pantalla en entorno autorizado; conservar P0 M7 y caso 1 M9 bloqueados.


## Resultado de implementación C2 — 2026-12-02
- M2 mockup: apartados 2.3.2 Antena GPS externa y 2.3.3 Servicio de micrófono incorporados; jerarquía 2.3 H2, 2.3.1–2.3.3 H3 y subsecciones H4.
- M4 mockup: distribución/tendido/protección, ubicación/fijación, referencia GV300 sin pinouts, evidencia fotográfica y checklist 4.4.1–4.4.5 incorporados.
- QA estática PASS: 15/15 imágenes por módulo, 0 faltantes/extras, 0 alt incorrectos/ausentes, 0 rutas inexistentes, 0 IDs duplicados, estructura balanceada y responsive.
- Code Review estático PASS. Sin cambios en módulos productivos ni procedimientos OEM.
- QA navegador, teclado y lector de pantalla pendiente por falta de entorno autorizado. Mantener UX101 abierta hasta completar.
- Referencias: commits 16ab40a7516e67136a3d979403034139d103afb5, 18ac1b565cfc5a942e412960a128ef3ded229b95, 23295b4b2b2b123d4da5ea7d641363833e486dcc y 92c0e33513b42ba1c9f81edf6281613d49134c98.


## Resoluciones adicionales — 2026-12-02
- M8: rótulo 8.3 confirmado únicamente como botón acordeón; no se duplica dentro del panel. Sin cambios productivos.
- MAN-UX-RECEPTION-012: Code Review independiente PASS; Pages run 46899989411 SUCCESS. La implementación M3 queda cerrada en alcance editorial estático; Smart Key permanece bloqueado y QA navegador pendiente.
- UX101 sigue abierta exclusivamente por QA visual/teclado/lector de pantalla y cotejo de medios restantes; no marcar como cerrada.


## MAN-UX-IMG-073 — resolución de alt y activos no referenciados (2026-12-02)
- Inspección visual individual de los siete recursos antes señalados completada. Los siete tenían alt no vacío; se mejoran M3 imágenes 21/22 y M4 empalmes_3 para describir elementos visibles con mayor precisión.
- Duplicado binario confirmado: M4 `m2_uso_de_terminales_remachables_2.png` y M7 `m2_configuracion_del_relee_4.png` comparten SHA `5a9a5f992da4bab600eced5a6e48d886cb6a952b`; se mantienen ambas rutas, no se elimina.
- Dos activos no referenciados son variantes del logo Tracklink; se conservan por posible uso histórico.
- Figura comparativa coaxial/fibra de PDF p.35 no tiene equivalente en M5; importación pendiente de autorización de reutilización. No se modifica contenido eléctrico.


### MAN-UX-IMG-073 — Code Review y pruebas posteriores
- Commit funcional: `d54a3f022bd9f509fe53e45a0738dff0b1bdb76b`.
- Diff limitado a tres descripciones alt; respaldos M3 `b3a0307cbd330d101fb39d994cfe64f156977a11` y M4 `e4eb7233b3241049a34a503a7aac3f571be8048d`.
- Validación estática PASS: M3 33 imágenes, M4 16, M7 12; 0 alt ausentes; alt vacíos solo en iconos decorativos; 0 IDs duplicados.
- El duplicado binario M4/M7 y las dos variantes de logo se conservan; no se eliminan recursos. La figura coaxial/fibra queda pendiente de autorización.
- QA navegador real pendiente; Pages run 46993867774 en progreso en el momento de registrar.


## MAN-UX-IMG-072 — revisión de fuente original M1 preinstalación (2026-12-02)
- Originales localizados en Library: Modulo1_Presentacion_3_Pre_Instalacion.pptx y Modulo 1.pdf; inspección visual de diapositivas 6–9 y páginas PDF 33–36.
- Slide 6: indicadores de voltaje, toma de encendedor y probador de línea; slide 7: selección de relé 12/24 V; slide 8: figura coaxial/fibra; slide 9: advertencias sobre cortes y líneas sensibles.
- M3 ya contiene la explicación del probador; M7 cubre relés; M5 describe coaxial/fibra, pero no tiene la figura comparativa. Las imágenes actuales M5 7/9/10 no son equivalentes.
- No importar recursos ni alterar procedimientos hasta recibir autorización de reutilización y validación OEM. Mantener advertencia sobre mediciones como indicativas, no cuantitativas.
- Los logos Tracklink no referenciados se conservan; no se eliminan.


## MAN-UX-IMG-074 — seguimiento documental de la corrección MAN-UX-IMG-LOCK-001 en M7
- **Fase:** UX101 — fidelidad editorial y correspondencia imagen→paso.
- **Prioridad:** P1.
- **Estado:** seguimiento documental asociado a MAN-UX-IMG-LOCK-001; implementación y QA estática completadas; QA visual en navegador pendiente.
- **Requisito inicial:** la imagen que muestra una fila de candados es un recurso extraído incorrectamente; la fuente original estaba recortada y los recursos correctos son los dos iconos individuales ya cargados en el repositorio el 2026-12-02: `m7_sleep_mode_locks.png` (cierre) y `m7_sleep_mode_unlocks.png` (apertura).
- **Requisitos derivados:** conservar el icono de cierre junto al paso que pulsa el botón de cierre para Sleep Mode (M7 §7.2.1); conservar el icono de apertura junto a la nota que pulsa el botón de apertura (M7 §7.2.2); retirar la imagen compuesta `m7_sleep_mode_locks.webp` de la presentación productiva y del mockup; representar ambos iconos en el mockup como referencias inline junto a sus acciones, no como galería o fila de candados.
- **Auditoría:** `modulos/modulo7.html` líneas 218–229 y 320; `documentos/gestion/mockups/mockup_editorial_m7.html` línea 9; CSS `.remote-control-icon` en `assets/css/style.css`. Los dos PNG individuales existen en `assets/images/` y corresponden visualmente a los botones lock/unlock. El WebP combinado contiene múltiples candados en dos filas y no representa el recurso individual solicitado.
- **Respaldos exactos:** M7 blob `8d3088da73860355d4e0289c9c12fe357413016a`; mockup blob `20ef0179cf8baab25f35c5f6160b26e66340028f`; CSS blob `3b86ddeac0e75a077b34548c65d5791f00c14799` (solo lectura, sin cambio previsto).
- **Alcance:** retirar únicamente el bloque independiente del WebP compuesto; mantener las referencias inline individuales y ajustar el mockup para mostrar los iconos al lado de las acciones. No cambiar instrucciones eléctricas, relés, cableado, señales, métodos de corte, CSS ni otros medios.
- **Criterios de aceptación:** 0 referencias al WebP compuesto en M7 y su mockup; un icono lock y uno unlock, cada uno en su contexto y con alt descriptivo; rutas locales válidas; HTML equilibrado; mockup responsive sin galería de candados; comparación inversa y Code Review sin cambios ajenos.
- **Nota de conservación:** no borrar el archivo WebP del repositorio hasta completar una búsqueda global de referencias en la rama.
- **Siguiente:** continuar la matriz QA UX101 en navegador autorizado (360/390/768/1366 px, teclado y lector de pantalla); ver el registro principal MAN-UX-IMG-LOCK-001 en Tareas_activas_7.md.


### Resultado MAN-UX-IMG-074 — iconos lock/unlock M7 (2026-12-02)
- **Estado:** implementación y QA estática completadas; QA navegador responsive pendiente.
- M7: eliminado el contenedor independiente de `m7_sleep_mode_locks.webp`; se conservan 1 referencia lock inline en §7.2.1 y 1 referencia unlock inline en §7.2.2.
- Mockup M7: iconos individuales integrados inline junto a las acciones correspondientes; eliminada la galería compuesta; regla compacta de icono replicada dentro del mockup sin cambiar CSS productivo.
- Comparación inversa: M7 coincide exactamente con el original salvo la eliminación del bloque WebP; mockup coincide exactamente con las dos sustituciones previstas (estilo del icono y sección de señales).
- Pruebas estáticas: rutas de ambos PNG existentes; 1 lock/1 unlock por archivo; 0 referencias al WebP en M7/mockup; 0 IDs duplicados; viewport y media query presentes; CSS productivo sin cambios.
- Code Review estático: 0 bloqueantes y 0 no bloqueantes; no se modificaron instrucciones técnicas, señales, relés, cableado, métodos de corte ni otros módulos.
- Se conserva el binario WebP hasta completar una búsqueda global de referencias. QA visual real en navegador pendiente de entorno autorizado.
- Commits funcionales: M7 `f1352921bf743a0720d6583e73e51c89de921873`; mockup `9ec66258979b68fc7afedc058f6092773e83b160`.
- Siguiente: continuar con la siguiente tarea P1 independiente; mantener UX101 abierto para QA navegador y bloqueos técnicos P0.


## MAN-UX-EDITORIAL-001 — regresión estática independiente M1–M10 (2026-12-02)
- **Estado:** QA estática global PASS; QA navegador/teclado/lector de pantalla pendiente.
- Diez mockups verificados contra el árbol Git: 0 rutas rotas, 0 alt ausentes/vacíos, 0 IDs duplicados, etiquetas estructurales comprobadas balanceadas, viewport y media query móvil 10/10.
- Conteos brutos img: M1 0, M2 15, M3 33, M4 17, M5 27, M6 1, M7 10, M8 0, M9 0, M10 0. Incluyen iconos inline; el conteo no debe equipararse al de medios informativos.
- Limitación: análisis estático por expresiones regulares y árbol Git; no sustituye parser HTML5 ni pruebas reales de visualización/interacción.
- Se mantiene abierta UX101 hasta ejecutar la matriz 360/390/768/1366 px y pruebas de teclado/lector de pantalla.


## MAN-UX104 — habilitar QA visual real con Chromium (2026-12-02)
- Fase UX / QA visual; prioridad P1.
- Estado: automatización incorporada; ejecución real pendiente de verificar.
- Rama `redesign/manual-ux-2026-11-30`; no modificar `main`.
- Ejecutar M1–M10 en 360, 390, 768 y 1366 px.
- Workflow `.github/workflows/qa-visual-manual.yml`; script `scripts/qa/visual-manual.cjs`; Playwright temporal, Chromium y servidor HTTP.
- Salidas: 40 capturas, `report.json` y `report.md`, artefacto Actions de 14 días.
- Bloqueantes: HTTP, overflow, imágenes rotas, alt ausente, errores JS y fallos locales. Consola queda registrada como diagnóstico.
- Cierre tras inspección de Actions/artefactos; teclado y lector de pantalla siguen requiriendo revisión manual.


### MAN-UX104 — primer resultado Chromium y corrección M5 (2026-12-02)
- Ejecución real GitHub Actions run `47004581380`, job Chromium completado. Chromium y Playwright instalaron correctamente; 40/40 páginas/viewport ejecutadas; 40 capturas y reportes JSON/Markdown publicados en artefacto `15670963673`.
- Resultado inicial FAIL con 3 incidencias: M5 overflow horizontal 937 px a viewport 360 y 390; 951 px a viewport 768. M1–M4 y M6–M10 sin overflow reportado. 0 imágenes rotas, 0 alt ausentes y 0 excepciones JS en las 40 ejecuciones.
- Inspección de captura M5 identifica imágenes dentro de `.tool .media` sin restricción de ancho; las reglas anteriores solo limitaban `.tool-media img` y `.safety img`.
- Corrección delimitada al mockup M5: `.tool .media img` recibe `max-width:100%`, `height:auto`, `object-fit:contain` y centrado; sin modificar contenido ni recursos.
- Se amplía el script para registrar elementos que exceden el viewport y facilitar diagnóstico si reaparece el problema.
- Repetir la matriz completa; no cerrar UX104 hasta PASS y revisión de capturas.


## MAN-UX105 — QA de navegación, enlaces profundos y teclado (2026-12-02)
- Prioridad P1; continuación de MAN-UX099. Estado: automatización añadida; ejecución Actions pendiente.
- Cubre TOC de diez módulos, carga/errores, menú responsive, ARIA, foco, Escape, Tab/Shift+Tab, enlaces profundos M1/M3, acordeón y retorno al índice.
- Chromium en 360 y 1366 px; deep link M3 en 390 px.
- Workflow `.github/workflows/qa-visual-manual.yml`; script `scripts/qa/navigation-manual.cjs`; informe y capturas como artefacto de 14 días.
- Sin cambios a navegación productiva, JS, CSS ni HTML.
- Cierre tras ejecución real, revisión de resultados y corrección de defectos; lector de pantalla manual sigue pendiente.


### MAN-UX105 — ajuste tras primera ejecución
- Run `47005115410` falló por defecto del script QA: referencia a `getAttribute()` sobre nodo DOM serializado. No se atribuye a la aplicación.
- El script ahora extrae el estado del acordeón dentro del contexto de página y retorna valores booleanos. Reejecución pendiente.


### MAN-UX105 — segundo ajuste del test
- Run `47005343455` avanzó por las pruebas iniciales y falló al leer `getAttribute()` de un nodo M3 serializado. Se corrige el estado M3 para devolver booleanos desde el contexto Chromium. No es defecto de la aplicación confirmado.
- Nueva ejecución pendiente.


### Cierre MAN-UX104 — QA responsive Chromium (2026-12-03)
- Estado: **PASS automatizado**. Run `47005493436`; 40/40 M1–M10 × cuatro viewports.
- 0 overflow, 0 imágenes rotas, 0 alt ausentes, 0 errores JS, 0 HTTP/recursos locales fallidos.
- M5 corregido en el mockup tras 3 desbordamientos iniciales; repetición completa aprobada. Artefacto `15672181056`.
- Queda pendiente revisión manual de lector de pantalla/contraste para cierre global UX101.


### Cierre MAN-UX105 — QA navegación/teclado (2026-12-03)
- Estado: **PASS automatizado**, 21/21 checks en run `47005493436`.
- TOC, menú móvil, ARIA, foco, Tab/Shift+Tab, Escape, enlaces profundos M1/M3, expansión de acordeón y retorno al índice aprobados.
- Artefacto `15671821388`. Lector de pantalla/WCAG requiere revisión manual.


### MAN-UX105 — ampliación de navegación M1–M10 y teclado nativo
- Se añaden pruebas directas para el primer acordeón de los diez módulos, HTTP/hash/expansión/panel, y capturas a 390 px.
- M1 añade activación Enter/Space y click real de retorno a index.html.
- Estado: test implementado; ejecución pendiente.


### Cierre MAN-UX105 — navegación M1–M10 y teclado (2026-12-03)
- Estado: **PASS automatizado / cerrada en alcance**. Run `47007025735`, 45/45 comprobaciones.
- TOC 10 módulos/60 enlaces; menú móvil ARIA/foco/Tab/Shift+Tab/Escape; M1 Enter/Space y retorno real al índice; deep links M1–M10 10/10 con HTTP 200, hash y acordeón expandido; 0 excepciones JS.
- Viewports 360/1366; enlaces profundos 390. Artefacto `15671498014`.
- Lector de pantalla y WCAG requieren revisión manual; no se declara accesibilidad integral.


## MAN-UX106 — auditoría automatizada axe-core (2026-12-03)
- Prioridad P1; estado: instrumentación incorporada, ejecución pendiente.
- 22 escaneos Chromium: index + M1–M10 en 390 y 1366 px; acordeones de módulos expandidos.
- Reglas WCAG 2.0/2.1 A/AA y best-practice; registra impactos, nodos y reglas incomplete.
- Hallazgos críticos/serios hacen fallar job; moderados/menores requieren triage. No equivale a certificación WCAG.
- Workflow `.github/workflows/qa-visual-manual.yml`; script `scripts/qa/accessibility-manual.cjs`; artefacto JSON/Markdown/capturas.
- Sin cambios de aplicación; primero analizar resultados y luego implementar correcciones seguras.


### MAN-UX106 — primera ejecución y corrección de jerarquía M6
- Run `47007561701`: 22 escaneos; 0 violaciones críticas/serias, una moderada `heading-order` en M6 (móvil/escritorio). M6 tenía h3 como primer encabezado dentro de 6.6 y 6.7.
- Se corrige semántica a h2 para «Preparación y localización» y «Evaluación inicial», manteniendo apariencia con regla CSS local; resto de subtítulos h3. Texto intacto.
- axe-core dejó `color-contrast` y `frame-tested` como incomplete en páginas específicas. El script ahora captura targets/HTML/resumen de nodos incomplete para revisión.
- Repetir auditoría; lector de pantalla y contraste manual siguen pendientes.


### MAN-UX106 — corrección M6 y triage de axe-core
- Primer barrido `47007561701`: 22 escaneos; 1 moderada `heading-order` M6; 0 critical/serious. M6 corregido a h2 para primeras subsecciones 6.6/6.7.
- Segunda ronda `47008111448`: 0 violaciones confirmadas en index/M1–M10 a 390/1366 px; 0 errores JS. `color-contrast` incomplete M5/M7/M9/M10 móvil; `frame-tested` incomplete en 4 iframes M7.
- El harness ahora desplaza al inicio antes de axe y registra títulos de iframes para distinguir problemas de layout/sticky y contenido cross-origin. Reejecución pendiente.
- Accesibilidad no se cierra hasta triage manual de incomplete, contraste y lector de pantalla.


### MAN-UX106 — resultados axe-core tras corrección M6 (2026-12-03)
- Run `47008489517` SUCCESS: 22/22 escaneos, index + M1–M10 en 390/1366 px. 0 violaciones confirmadas en todos los niveles de impacto.
- Heading-order M6 corregido; las dos primeras subsecciones 6.6/6.7 ahora son h2 con tamaño visual conservado.
- Scroll al top antes del análisis elimina incomplete de contraste en M5/M7/M9. M10 móvil conserva incomplete en cuatro celdas; contraste calculado desde CSS: texto #25282b/#ffffff 14.82:1; encabezado #202326/#eceeef 13.57:1. Requiere confirmación de renderizado manual.
- M7: 4 iframes con title no vacío; axe marca frame-tested incomplete por contenido YouTube cross-origin.
- Artefacto `15673022955`. Estado: REVIEW; no cerrar accesibilidad integral hasta lector de pantalla y revisión manual de iframes/contraste.


## MAN-UX107 — QA responsive de producción M1–M10 (2026-12-03)
- Estado: suite incorporada; ejecución Chromium pendiente.
- Cobertura adicional: 20 ejecuciones de módulos productivos M1–M10 en 390/1366 px, con todos los acordeones expandidos y carga de imágenes forzada.
- Controles: HTTP, overflow, imágenes rotas, alt ausente (alt vacío permitido para decorativas), acordeones abiertos, errores JS y fallos locales.
- Capturas full-page por módulo/viewports, reporte integrado con QA mockups/M5.
- Workflow `.github/workflows/qa-visual-manual.yml`; script `scripts/qa/visual-manual.cjs`.
- Corregir solo defectos demostrados y no alterar procedimientos OEM/técnicos.


### Cierre MAN-UX107 — QA responsive de módulos productivos (2026-12-03)
- Estado: **PASS / cerrada en alcance automatizado**. Run `47009179316`, 63/63 pruebas totales.
- M1–M10 productivos 20/20 en 390/1366 px con todos los acordeones expandidos; 0 overflow, imágenes rotas, alt ausentes, errores JS o fallos locales.
- Alt vacío de iconos decorativos se conserva como válido. Artefacto `15673493511` con 20 capturas productivas más el resto de la matriz.
- No sustituye evaluación manual con lector de pantalla/contraste.


## MAN-UX108 — QA de dimensiones de imágenes e iconos (2026-12-03)
- Estado: instrumentación añadida; ejecución pendiente.
- M1–M10 productivos, 390/1366 px: imágenes estándar 260 px con `object-fit:contain`; excepciones de formularios/infografías conservan tamaño automático.
- Warning icons 34×34 px; remote-control icons 24 px de alto y máximo 24 px de ancho.
- Registra métricas renderizadas por imagen y falla ante discrepancias no justificadas. No se cambia CSS hasta verificar el resultado.


### MAN-UX-IMG-HEIGHT-002 — corrección de lock/unlock inline en M3
- Run `47010051794` detectó dos iconos remotos lock/unlock en M3 de 203×260 px; el resto de figuras estándar 260 px y warning icons 34×34 estaban correctos.
- Causa: selector `.img-container img` más específico que `.remote-control-icon`.
- Se añade override `.img-container img.remote-control-icon` con altura/máximo 24 px, inline-block y alineación vertical. Los iconos remotos y de advertencia quedan fuera de la regla de altura editorial.
- Pendiente repetir matriz Chromium M1–M10.


### Cierre MAN-UX108 — QA dimensiones de imágenes e iconos (2026-12-03)
- Estado: **PASS / cerrada**. Run `47010605291`, 63/63 ejecuciones.
- M1–M10 producción 390/1366: imágenes estándar 260px, excepciones auto; warning icons 34×34; lock/unlock M3 20×24. 0 discrepancias.
- Corrección CSS aplicada y verificada: `.img-container img.remote-control-icon` anula correctamente la regla editorial general.
- Artefacto `15675376137`.


### MAN-UX106 — triage de incomplete (2026-12-02)
- Artefacto 15673022955 inspeccionado. 22/22 escaneos HTTP 200, cero violaciones axe y cero errores JS.
- M10: incomplete de contraste triageado; colores declarados #25282b/#ffffff = 14.82:1 y #202326/#eceeef = 13.57:1; captura móvil inspeccionada, sin superposición de texto aparente. No se cambia CSS.
- M7: cuatro iframes YouTube con títulos descriptivos/no vacíos; frame-tested permanece incomplete por cross-origin. Subtítulos y controles del reproductor pendientes.
- No se pudo ejecutar prueba manual con lector de pantalla. UX106 permanece REVIEW; no se declara accesibilidad integral.


## Consolidación de QA responsive, navegación e imágenes — 2026-12-02

**Ejecución de referencia:** GitHub Actions run `47013527856` — SUCCESS.
Artefactos: navegación `15675523022`, axe-core `15675503328`, responsive `15675392633`.

- **MAN-UX104 — CERRADA:** matriz de Chromium completa, 63/63 PASS, 0 incidencias.
- **MAN-UX105 — CERRADA:** navegación, enlaces profundos, teclado y buscador, 53/53 PASS.
- **MAN-UX107 — CERRADA:** 20 páginas productivas M1–M10 en 390/1366 px; HTTP 200, acordeones expandidos, 0 overflow, 0 imágenes rotas, 0 alt ausentes y 0 errores JS.
- **MAN-UX108 — CERRADA:** dimensiones verificadas en los diez módulos; imágenes editoriales 260 px, iconos de advertencia 34×34 px y controles remotos 20×24 px (dentro del máximo 24 px); cero discrepancias.
- **MAN-UX-HEIGHT-002 — CERRADA:** lock/unlock de M3 miden 20×24 px; cero discrepancias.
- **MAN-UX-IMG-074 — CERRADA en alcance de QA visual:** M7 revisado en captura móvil 390 px; iconos lock/unlock inline 20×24 px; cero overflow/medios rotos.
- **C2 M2/M4 — QA navegador CERRADA:** los dos mockups forman parte de la matriz de 40 páginas/4 viewports; 0 incidencias.
- **MAN-UX-EDITORIAL-001:** QA estática y responsive automatizada completadas; permanece abierta únicamente para prueba manual de lector de pantalla.
- **MAN-UX106:** 22 escaneos axe-core, 0 violaciones confirmadas; estado REVIEW por frame-tested M7 (contenido cross-origin) y color-contrast M10 móvil (incomplete ya triageado).
- **UX101 global:** sigue abierta por lector de pantalla real, revisión de reproductores/subtítulos y pendientes de fuentes/derechos; no declarar accesibilidad integral.

La matriz visual incluye 40 mockups M1–M10 en 360/390/768/1366 px, tres pruebas de figura/leyenda M5 y 20 páginas productivas M1–M10 en 390/1366 px. Resultado total: 63/63 PASS.
