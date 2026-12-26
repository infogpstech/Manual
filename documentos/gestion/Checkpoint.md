## Continuidad — MAN-M6-DESMONTAJE-001 (2026-12-26)
- Repositorio `infogpstech/Manual`; rama de trabajo `redesign/manual-ux-2026-11-30`; `main` no modificada.
- M6 reorganizado conforme a las páginas 38–39 de la fuente: preparación, herramientas, identificación de puntos de acceso/fijación, desmontaje, precauciones, reinstalación y limpieza.
- Las dos secuencias compuestas se separaron en seis recursos SVG individuales a partir de los objetos 385 y 387 del PDF. Los compuestos originales permanecen en el repositorio, pero ya no se muestran en M6.
- Desinstalación/reactivación consolidadas en M9 §§9.4–9.5; se integraron los detalles únicos del contenido anterior de M6.
- Archivos: M6, M9, CSS, seis SVG en `assets/images`, changelog y auditoría.
- Validación estática de referencias, estructura y alcance; QA visual real en navegador escritorio/móvil pendiente.
- Auditoría: `documentos/gestion/Auditoria_MAN-M6-DESMONTAJE-001.md`.

---

## Continuidad — MAN-M5-TERMINALES-REDONDAS-GALERIA-028 (2026-12-16)
- Repositorio: `infogpstech/Manual`; rama de trabajo `redesign/manual-ux-2026-11-30`; `main` protegida y sin modificaciones.
- En M5 §5.5, añadidas `m5_terminales_redondas3.jpg` y `m5_terminales_redondas4.jpg` después del último párrafo y antes del cierre del apartado / acordeón 5.6. Ambas se muestran lado a lado en una galería de dos columnas también en móvil.
- Archivos de código: `modulos/modulo5.html`, `assets/css/style.css`. Texto existente preservado; sin cambios de JavaScript.
- Auditoría: `documentos/gestion/Auditoria_MAN-M5-TERMINALES-REDONDAS-GALERIA-028.md`. Respaldos creados, comparados y eliminados tras Code Review estático.
- Validación estática: PASS — recursos existentes, referencias únicas, orden correcto, HTML balanceado y CSS previo conservado. QA visual real en navegador pendiente.
- Commits: HTML `7a4faf72de5281bc34ccb4c74bd08716bbd36aee`; CSS `8a5a97da011a1d85df4be773a1ea607904138d1b`.

---

## Continuidad — MAN-M5-REMACHES-REDONDAS-027 (2026-12-16)
- Repositorio: `infogpstech/Manual`; rama de trabajo `redesign/manual-ux-2026-11-30`; rama protegida `main` sin modificaciones.
- M5 §5.5: `m5_remaches_tecnica_remachado3.png` a la derecha del último párrafo anterior a «Importancia de las terminales en conexiones especiales»; retirada del HTML web la imagen `m2_uso_de_terminales_remachables_3.png`.
- Se conserva la posición del encabezado. `m5_terminales_redondas1.png` queda debajo del título, a la izquierda del primer párrafo; `m5_terminales_redondas2.png` queda a la derecha del segundo párrafo. Columnas de imagen al 38 % máximo en escritorio y móvil.
- Texto de los párrafos conservado. Archivos modificados: `modulos/modulo5.html`, `assets/css/style.css`, `CHANGESLOGS.md`, auditoría y checkpoint. Sin cambios de JavaScript.
- Auditoría: `documentos/gestion/Auditoria_MAN-M5-REMACHES-REDONDAS-027.md`. Respaldos creados, comparados y eliminados después del Code Review estático.
- Validación estática y Code Review: PASS — referencias, orden, clases, párrafos, estructura HTML y CSS verificados. QA visual real en navegador escritorio/móvil pendiente.
- Commits HTML `37e326747c8dff5c38429d554095961636d6002d`; CSS `56885b0e2ae51828f12c35958a5ab531a6f2d14a`.

---

## Continuidad — MAN-M5-ENCINTADO-LAYOUT-025 (2026-12-16)
- Repositorio: `infogpstech/Manual`; rama de trabajo `redesign/manual-ux-2026-11-30`. Rama protegida `main` sin modificaciones.
- M5 §5.4 «Encintado»: la lista de recomendaciones se presenta junto a `assets/images/m5_encintado1.png` a la derecha, en columna del 40 %. Se conservó el orden y texto de la lista.
- §5.4.1: `m5_encintado_tecnica_1.png` queda a la izquierda del bloque «Fijación inicial de la cinta»; `m5_encintado_tecnica_2.png` debajo del párrafo «Corte preciso de la cinta» y `m5_encintado_tecnica_3.png` debajo de «Encintado de empalmes», ambas a ancho completo.
- Se retiraron del HTML web las figuras y captions de `manual050.png` y `manual051.png`; los archivos de fuente permanecen en `documentos/fuentes/manual/`.
- Archivos modificados: `modulos/modulo5.html`, `assets/css/style.css`, `CHANGESLOGS.md`. Sin cambios de JavaScript.
- Auditoría: `documentos/gestion/Auditoria_MAN-M5-ENCINTADO-LAYOUT-025.md`. Respaldos: `documentos/gestion/respaldos/MAN-M5-ENCINTADO-LAYOUT-025/`.
- Validación de navegador pendiente. Realizar QA visual de escritorio/móvil antes de declarar el diseño aprobado.
- Commits de implementación: HTML `a045ce0ba01b374087b5b94a101bc24cb6d949dd`; CSS `bbc842fd6fee665ffee88101a4aed29b29af487e`; auditoría inicial `8472ac23f58b59becb605fe236e6a9ea2ee5dc5f`; changelog `5d36a559c7ace9e0a0e1667e55e40051bfd14711`; limpieza de respaldos `59d2378113eb206492b1d6067a9952527bb26948` y `00772e5e7275f3b7fc3c2eb3458c0df5299aed22`.
- Revisión estática y Code Review: PASS — etiquetas HTML y llaves CSS balanceadas; imágenes únicas; composiciones antiguas ausentes del HTML de §5.4; contenido textual preservado; CSS limitado al bloque nuevo. Respaldos temporales eliminados tras comparar.
 
---

## Continuidad — MAN-M5-REMACHADO-019 (2026-12-15)
- En M5, apartado 5.5 «Uso de Terminales Remachables», se completó «Técnicas para remachar»: entrelazar y peinar uniformemente las hebras de dos conductores antes de introducirlas en el orificio del terminal; no cortar filamentos ni forzar la entrada.
- Se incorporó la composición visual fuente de la página 53 (`documentos/fuentes/manual/manual053.png`), con tenazas, punto de prensado y secuencias para uno y dos conductores. Se reutiliza `.m5-source-page-figure`; no se modificó CSS ni JS.
- Las 38 referencias de imágenes anteriores se conservan y se añade una nueva; M5 queda con 39 referencias. Se mantienen seis acordeones, HTML balanceado e IDs únicos.
- Auditoría: `documentos/gestion/Auditoria_MAN-M5-REMACHADO-019.md`. Changelog: registro MAN-M5-REMACHADO-019 en `CHANGESLOGS.md`.
- Commit M5: `0e0612cde8e4d8ff3abf76375f21d14003e2fe03`.
- Respaldo temporal comparado y eliminado tras Code Review estático.
- QA visual en navegador pendiente. Rama `main` sin modificaciones.

---

## Continuidad — MAN-M5-M7-REORG-018 (2026-12-15)
- Repositorio: `infogpstech/Manual`.
- Rama de trabajo: `redesign/manual-ux-2026-11-30`; rama protegida `main` sin modificaciones.
- M5: retirados los acordeones 5.7 «Evaluación de viabilidad del corte remoto de motor» y 5.8 «Selección de la fuente de alimentación». «Botón de pánico» (5.6) queda como último tema; su contenido se conserva idéntico al respaldo.
- M7: «Selección de la fuente de alimentación» integrada en 7.2.1 «Alimentación positiva constante». «Evaluación de viabilidad del corte remoto de motor» integrada en 7.5 «Métodos de Apagado Remoto: Criterios y Restricciones», antes de los criterios de localización y métodos.
- Título de documento y encabezado principal de M7: «7. Proceso de Instalación».
- Seis acordeones por módulo. Imágenes conservadas: 38 referencias en M5 y 58 en M7, sin cambios de ruta ni orden. Sin cambios en CSS, JS, índice ni otros módulos.
- Auditoría: `documentos/gestion/Auditoria_MAN-M5-M7-REORG-018.md`. Changelog: registro MAN-M5-M7-REORG-018 en `CHANGESLOGS.md`.
- Respaldos exactos creados, comparados y eliminados después de Code Review.
- Validación estática y Code Review: PASS — HTML balanceado, IDs únicos, temas trasladados una sola vez y contenido técnico conservado.
- QA visual real en navegador, escritorio y móvil: pendiente.
- Commits M5 `5380f0b45bf847ced97cfe8b5221e92c1db93ec7`; M7 `0a1278c4b6f31c6991907da2e27ed4475d788a99`.
- main intacta.

---

## Continuidad — MAN-M5-REVISION-REDACCION-017 (2026-12-15)
- Repositorio: `infogpstech/Manual`.
- Rama de trabajo: `redesign/manual-ux-2026-11-30`; `main` sin cambios.
- Se revisó y corrigió la redacción de `modulos/modulo5.html`, §§5.1–5.8: ensamble, cableado, relé, configuración Mitsubishi L200 GL 2025, motocicletas, empalmes, encintado, terminales remachables, botón de pánico, viabilidad del corte remoto y alimentación.
- Terminología unificada: relé, interruptor de encendido, panel de instrumentos, caja de fusibles del habitáculo, interruptor de paro, corte de encendido y corte remoto de motor.
- Se concretaron referencias a Orden de Trabajo, diagrama del modelo, asignación de conductores y tipo de señal. La explicación del botón de pánico distingue el contacto sin polaridad propia de la señal negativa requerida por la entrada del GPS.
- Conservados ocho acordeones, IDs, 38 referencias de imágenes, conexiones, valores de pines, advertencias y pasos técnicos. Sin cambios en CSS, JS, imágenes, fuentes ni otros módulos.
- Auditoría: `documentos/gestion/Auditoria_MAN-M5-REVISION-REDACCION-017.md`; changelog: `CHANGESLOGS.md`.
- Validación estática y Code Review: PASS — HTML balanceado y estructura, IDs e imágenes idénticos al respaldo; términos ambiguos e inconsistentes auditados ausentes.
- QA visual real en navegador: pendiente.
- Respaldo temporal comparado y eliminado conforme a normas.
- Commits HTML: `5c952470c85cad65580ec35e4477c2d307c0df3d`, `02fadb8a6d8c306c24c7038b17dbecb2048849cd`, `ba6f1a951ae23c605faeabde69a9d177da4df6b1`.
- `main` permanece intacta.

---

## Continuidad — MAN-M5-MIGRACION-EMPALMES-PANICO-016 (2026-12-15)
- Repositorio: `infogpstech/Manual`.
- Rama de trabajo: `redesign/manual-ux-2026-11-30`; `main` sin cambios.
- Fuente cotejada: `documentos/fuentes/manual/manual.html` y páginas visuales `manual047.png`–`manual057.png`; PDF y siete DOCX fuente se conservaron intactos.
- M5: creados acordeones 5.3 Empalmes y 5.4 Encintado; contenido de empalmes tipo T trasladado desde terminales sin duplicación.
- Secuencia actual: 5.1 Ensamble; 5.2 Configuración del relé; 5.3 Empalmes; 5.4 Encintado; 5.5 Terminales remachables; 5.6 Botón de pánico; 5.7 Evaluación de viabilidad; 5.8 Selección de alimentación.
- Terminales: contenido de cables blanco/café a pines 85/30 e imagen de conexión añadidos. Botón de pánico: funcionamiento temporal, polaridad, instalación y ubicaciones completados; figuras existentes preservadas.
- Imágenes de página 49–51 y 57 incorporadas para conservar la composición original; imágenes individuales existentes de terminales y pulsadores conservadas.
- CSS: reglas específicas .m5-splice-*, .m5-source-page-figure y .m5-terminal-relay-figure en `assets/css/style.css`; sin cambios en JS.
- Auditoría: `documentos/gestion/Auditoria_MAN-M5-MIGRACION-EMPALMES-PANICO-016.md`. Changelog: `CHANGESLOGS.md`.
- Validación estática y Code Review: PASS; 8 acordeones con panel adyacente, HTML balanceado, CSS balanceado, imágenes referenciadas existentes y sin duplicación del contenido tipo T.
- Observación: fotografía aislada de Wester Short en página 47 no localizada como archivo independiente; la secuencia gráfica incorporada sí muestra la unión completa. Se deja anotado para cotejo final.
- QA visual real en navegador (escritorio/móvil): pendiente.
- Respaldos previos creados, comparados y eliminados tras el Code Review. `main` intacta.

---

## Continuidad — MAN-M5-RELAY-IMAGE-RESIZE-012 (2026-12-11)
- Rama de trabajo: `redesign/manual-ux-2026-11-30`; rama protegida `main` intacta.
- `assets/css/style.css`: las cuatro imágenes ProLink/GV58LAU reducidas exactamente un 10 % en los tres breakpoints. Altura común: escritorio `clamp(64.8px,20.7vw,225px)`; tablet `clamp(64.8px,13.5vw,144px)`; móvil `clamp(64.8px,20.7vw,144px)`. Se usa `width:auto; max-width:100%; object-fit:contain` para conservar proporción y altura común.
- `modulos/modulo5.html`: sin cambios; las cuatro referencias y captions siguen intactas. `m2_empalmes_2.png` se mantiene por ahora: la fotografía aparece en la página 47 de la fuente original. La retirada requiere justificar duplicación/obsolescencia o autorizar una excepción expresa a la norma de conservación.
- Auditoría: `documentos/gestion/Auditoria_MAN-M5-RELAY-IMAGE-RESIZE-012.md`; changelog: `CHANGESLOGS.md`.
- Validación estática y Code Review: PASS — alturas reducidas 10 %, selector compartido, proporción conservada, HTML sin cambios y cuatro referencias presentes.
- QA visual navegador: pendiente/no disponible. Respaldos temporales comparados y eliminados. `main` intacta.

## Continuidad — MAN-M5-RELAY-IMAGE-RESIZE-012 (2026-12-11)
- Rama de trabajo: `redesign/manual-ux-2026-11-30`; rama protegida `main` intacta.
- `assets/css/style.css`: las cuatro imágenes ProLink/GV58LAU reducidas exactamente un 10 % en los tres breakpoints. Altura común: escritorio `clamp(64.8px,20.7vw,225px)`; tablet `clamp(64.8px,13.5vw,144px)`; móvil `clamp(64.8px,20.7vw,144px)`. Se usa `width:auto; max-width:100%; object-fit:contain` para conservar proporción y altura común.
- `modulos/modulo5.html`: sin cambios; las cuatro referencias y captions siguen intactas. `m2_empalmes_2.png` se mantiene por ahora: se comprobó que la fotografía aparece en la página 47 de la fuente original y las normas prohíben retirarla sin justificar duplicación/obsolescencia. Pendiente de excepción expresa.
- Auditoría: `documentos/gestion/Auditoria_MAN-M5-RELAY-IMAGE-RESIZE-012.md`; changelog: `CHANGESLOGS.md`.
- Validación estática: PASS — alturas 10 % menores en los tres breakpoints, selector compartido, proporción conservada, HTML idéntico al respaldo y cuatro referencias presentes.
- QA visual navegador: pendiente/no disponible. Respaldos temporales pendientes de limpieza al resolver la solicitud de retirada. `main` intacta.

## Continuidad — MAN-M5-RELAY-ALIGN-FIX-011 (2026-12-11)
- Rama de trabajo: `redesign/manual-ux-2026-11-30`; rama protegida `main` sin modificar.
- Se corrigió el fallo del ajuste MAN-M5-RELAY-ALIGN-010: `40vh` no garantizaba la misma altura efectiva porque las figuras tenían anchos de contenedor distintos.
- `assets/css/style.css`: las cuatro imágenes ProLink/GV58LAU comparten altura responsiva `clamp(72px,23vw,250px)`, con `width:100%` y `object-fit:contain`. En tablet (hasta 1100 px): altura común `clamp(72px,15vw,160px)`; el GV58LAU principal usa ancho completo y las vistas de detalle se apilan; la columna ProLink se amplía al 40 %. En móvil (hasta 700 px): altura común `clamp(72px,23vw,160px)` y columna ProLink al 34 %.
- `modulos/modulo5.html`: sin cambios en esta corrección; cuatro referencias, orden, captions y el título «Configuración especial» permanecen intactos.
- Auditoría: `documentos/gestion/Auditoria_MAN-M5-RELAY-ALIGN-FIX-011.md`. Changelog: `CHANGESLOGS.md`.
- Comparación con respaldos: HTML idéntico; CSS revisado por diff. Validación estática y Code Review: PASS (llaves CSS, selectores, altura común, layout móvil y cuatro referencias).
- QA visual navegador: pendiente/no disponible en esta ejecución; no se afirma comprobación visual.
- Respaldos temporales se eliminarán tras la revisión final. `main` intacta.

## Continuidad — MAN-M5-RELAY-ALIGN-010 (2026-12-11)
- **Repositorio:** `infogpstech/Manual`.
- **Rama de trabajo:** `redesign/manual-ux-2026-11-30`.
- **Rama protegida:** `main` — NO MODIFICAR.
- **Alcance:** `modulos/modulo5.html` y `assets/css/style.css`.
- **Imágenes ProLink/GV58LAU:** ProLink, conjunto GV58LAU, vista inferior y vista lateral ahora comparten caja de altura `40vh`; la vista lateral ya tenía ese límite. Se conserva proporción con `object-fit:contain`.
- **Configuración especial:** el título se movió encima de las imágenes 5 y 4. Se mantiene el orden, tamaño, alineación, atributos y posición de las figuras; el subtítulo «Mitsubishi L200 GL» permanece en el bloque de texto.
- **Auditoría:** `documentos/gestion/Auditoria_MAN-M5-RELAY-ALIGN-010.md`. **Changelog:** MAN-M5-RELAY-ALIGN-010.
- **Comparación con respaldos:** exacta y sin cambios no solicitados. **Validación estática y Code Review:** PASS. **QA visual navegador:** pendiente.
- **Respaldos:** creados, cotejados y eliminados después de la revisión. `main` intacta.

## Continuidad — MAN-M5-CUT-REORG-009 (2026-12-11)
- **Repositorio:** `infogpstech/Manual`.
- **Rama de trabajo:** `redesign/manual-ux-2026-11-30`.
- **Rama protegida:** `main` — NO MODIFICAR.
- **Alcance productivo:** `modulos/modulo5.html`, `modulos/modulo7.html` y reglas responsive específicas en `assets/css/style.css`.
- **M5:** retirado «Estrategias de Inmovilización» y su lista para trasladarlos a M7. Añadido el subtítulo «Algunos modelos de moto»; el texto de relé para motocicletas se conserva junto a `moto_kill_switch_referencia.webp` a la izquierda, con caption.
- **M5:** el texto «Funcionamiento» se conserva a la izquierda de `m2_empalmes_1.png`, con caption. `m2_empalmes_2.png` permanece como figura independiente con caption.
- **Duplicado:** se retiró de M5 la segunda aparición de `moto_rele_pulso_negativo.webp`; el recurso permanece en M7. No había una segunda referencia de `m2_empalmes_1.png` en el bloque original; queda una sola.
- **M7:** estrategias agregadas antes de «Corte a la bomba de combustible», en el contexto de tipos de corte.
- **Auditoría:** `documentos/gestion/Auditoria_MAN-M5-CUT-REORG-009.md`. **Changelog:** `CHANGESLOGS.md`, registro MAN-M5-CUT-REORG-009.
- **Validación estática:** PASS — M5 y M7 sin errores de anidamiento; CSS balanceado; imágenes, captions y presencia única de la lista comprobadas.
- **Code Review estático:** PASS, sin bloqueos. **QA visual navegador:** pendiente.
- **Respaldos:** creados antes de editar, comparados y eliminados después del Code Review. `main` permanece intacta.

## Continuidad — MAN-M5-RELAY-FIGURES-008 (2026-12-11)
- **Repositorio:** `infogpstech/Manual`.
- **Rama de trabajo:** `redesign/manual-ux-2026-11-30`.
- **Rama protegida:** `main` — NO MODIFICAR.
- **Alcance:** M5 y estilos exclusivos del módulo 5; M3 inspeccionado, sin modificaciones.
- **Configuración especial:** las imágenes `m2_configuracion_del_relee_5.png` y `m2_configuracion_del_relee_4.png` quedaron apiladas en un contenedor a la izquierda del texto. Encabezado «Configuración especial» y subtítulo «Mitsubishi L200 GL». Se preservaron los párrafos, la nota importante y la indicación de seguridad.
- **GV58LAU:** párrafo y figura general en fila horizontal; caption conservado y tamaño natural disponible. Las vistas lateral e inferior quedaron en una pareja horizontal inferior, con captions.
- **Probador:** retirado de M5 el uso de `m7_probador_linea_brillo_alto.png`; archivo retenido. La referencia exacta no estaba en M3, que usa las imágenes `m3_probador_luz_tenue_fuente.png` y `m3_probador_luz_intensa_fuente.png`.
- **CSS:** reglas responsive nuevas limitadas a `.m5-module`.
- **Auditoría:** `documentos/gestion/Auditoria_MAN-M5-RELAY-FIGURES-008.md`.
- **Changelog:** registro MAN-M5-RELAY-FIGURES-008 en `CHANGESLOGS.md`.
- **Validación estática:** PASS; M5/M3 balanceados, CSS balanceado, referencias únicas y recursos presentes. Code Review estático sin bloqueos.
- **QA visual navegador:** pendiente. Respaldos previos creados, cotejados y eliminados tras Code Review. `main` intacta.

## Continuidad — MAN-M5-RELAY-DIAGNOSTICS-007 (2026-12-11)
- **Repositorio:** `infogpstech/Manual`.
- **Rama de trabajo:** `redesign/manual-ux-2026-11-30`.
- **Rama protegida:** `main` — NO MODIFICAR.
- **Alcance:** `modulos/modulo5.html`, `modulos/modulo8.html`, `assets/css/style.css`, auditoría y changelog.
- **M5:** retirada la nota de polaridad de la bobina; imagen ProLink trasladada junto al texto de selección por voltaje; retirados los dos temas de diagnóstico que corresponden a M8.
- **M8:** integrados en §8.3 los detalles complementarios del zumbido/oscilación del relé y de la falla de arranque posterior al bloqueo, aprovechando los apartados existentes.
- **Imagen del esquema de corte:** aumento del 10 % relativo (32 % a 35.2 % escritorio; 30 % a 33 % móvil; altura máxima 300 px a 330 px), con proporción y adaptación conservadas.
- **Auditoría:** `documentos/gestion/Auditoria_MAN-M5-RELAY-DIAGNOSTICS-007.md`.
- **Changelog:** `CHANGESLOGS.md`, registro MAN-M5-RELAY-DIAGNOSTICS-007.
- **Validación estática:** PASS — M5 283/283 etiquetas; M8 287/287; CSS balanceado; temas en M8 y ausentes en M5; imágenes en las posiciones previstas.
- **Code Review estático:** PASS. **QA visual navegador:** pendiente.
- **Fuente original específica M5/M8:** no localizada en la biblioteca accesible; no se declara cotejo documental externo.
- **Estado:** implementación registrada; respaldos temporales comparados y eliminados tras revisión final. `main` sin cambios.

## Continuidad — MAN-M4-ORDEN-001 (2026-12-10)
- **Repositorio:** `infogpstech/Manual`.
- **Rama de trabajo:** `redesign/manual-ux-2026-11-30`.
- **Rama protegida:** `main` — NO MODIFICAR.
- **Alcance productivo:** únicamente `modulos/modulo4.html`; M5, estilos compartidos y navegación permanecen sin cambios.
- **Estructura:** 4.1 Principios y medidas de seguridad; 4.2 Orden e higiene; 4.3 Verificación y entrega.
- **Organización:** identificación de cables especiales integrada en seguridad; higiene separada; checklist post-instalación único que consolida pruebas manuales, dispositivo, arnés, paneles e inspección visual.
- **Conservación:** las 22 referencias de imágenes del respaldo se mantienen con igual frecuencia. Las cuatro imágenes de higiene permanecen en secuencia y junto a bloques de texto relacionados.
- **Respaldo previo:** `documentos/gestion/respaldos/MAN-M4-ORDEN-001/modulo4.html.bak`, blob `7b8d8b14d50dddff9e484baa2751b76bf00d4af1`.
- **Validación estática:** PASS — tres acordeones, IDs únicos, contenedores y estilos balanceados, 18 composiciones texto-imagen, 22 referencias de imágenes sin diferencias frente al respaldo y rutas presentes.
- **Code Review estático:** sin blocking issues detectados.
- **Pendiente:** QA visual real en móvil/escritorio. `scripts/qa/m4-visual-layout.cjs` conserva expectativas antiguas (estructura de ensamble/empalmes/periféricos y 33 imágenes), por lo que requiere actualizarse antes de ejecutar una prueba válida. La inspección visual individual de las cuatro imágenes de higiene también queda pendiente.
- **Normas:** `NORMAS_DESARROLLO.md` y CONTEXT-001 consultadas y sin modificar. `Normas_repositorio.md` no existe en esta rama; el archivo README disponible es `README.txt`.
- **Estado:** reorganización y validación estática aplicadas; no declarar aprobación visual hasta completar render de navegador.
 
# Checkpoint — 2026-12-09

- **Repositorio:** `infogpstech/Manual`
- **Rama de trabajo:** `redesign/manual-ux-2026-11-30`
- **Rama base protegida:** `main` — NO MODIFICAR.
- **HEAD de partida de implementación:** `34010c8e2f696082a31b2d2ce4aae5a006b92d73`.
- **Norma permanente:** CONTEXT-001 en `documentos/gestion/Norma_contextual_contenido.md`. Cuando se detecte contenido fuera de su tema contextual, debe reubicarse e integrarse en la explicación correspondiente, corregir jerarquía/numeración y registrarse; no modificar `NORMAS_DESARROLLO.md`.
- **Tarea:** MAN-M2-CONTEXT-001 — completar contenido de modelos GPS y corregir presentación de imágenes de generaciones anteriores.
- **Fuentes cotejadas:** `documentos/fuentes/manual/manual.html`, páginas 9–10; contenido actual de `modulos/modulo2.html`; imagen compuesta y recurso GMT100.
- **Cambio textual:** se integró la introducción «II - Modelos de GPS y sus funciones», selección por arquitectura eléctrica y requerimientos del servicio, síntesis de capacidades y sus detalles con el contenido existente. Se conserva la explicación de localización, telemetría, sensores, control, seguridad y audio.
- **Jerarquía:** 1. Clasificación y capacidades; 1.1. Unidades descontinuadas y reemplazo técnico; 1.2. Protocolo ante unidades obsoletas; 2. Unidades actualmente en uso.
- **Cambio gráfico:** imagen 1 se presenta completa y adaptable al ancho disponible, sin recorte ni desbordamiento horizontal. Se retira imagen 2 porque duplica el GMT100 ya incluido en la imagen compuesta 1.
- **Respaldo previo:** `modulos/modulo2.html` blob `f116cd096ed3a88038644889e9a2a0575f162099`; `assets/css/style.css` blob `7bb0e5e433bfb3fc6867d4282649c020e577577d`.
- **Validación:** se verificaron encabezados, capacidades solicitadas, secuencia, unicidad de la imagen 1, ausencia de referencia a imagen 2 y reglas CSS responsive. Diff limitado a módulo 2, CSS de la galería inicial, recurso duplicado y registros. Revisión visual en navegador pendiente.
- **Estado:** implementación aplicada; validación estática aprobada; sin aprobación visual.

- **Commits de la tarea:** auditoría y CONTEXT-001 `34010c8e2f696082a31b2d2ce4aae5a006b92d73`; implementación `567205a320cd2d324a3b9f9960eb4a0daa869a3f`; corrección de checkpoint `b149b97d47b69cf2ed38a37687cdac3e3f59bce3`; ajuste de jerarquía/ancho `27a30451f2a2c87be153c241dcfbb22cfd8d62fe`.
- **HEAD de cierre consultado:** `c52b882b8a272d3d788f6045c99609b8ba6e2fff`.
- **Revisión final:** referencias de imágenes comparadas antes/después; solo se retiró la referencia duplicada solicitada. La imagen 2 ya no existe en el árbol. CSS con llaves balanceadas; jerarquía y presencia de capacidades verificadas. No se ejecutaron pruebas locales ni revisión visual de navegador.



## Continuidad — MAN-M2-PIN-TABLE-001 (auditoría)
- **Rama:** `redesign/manual-ux-2026-11-30`; `main` permanece protegida y sin modificaciones.
- **HEAD observado antes de esta auditoría:** `187de8fd5cb294650ca0974441a629074fc197a6`.
- **Tarea:** convertir «Pines que se utilizan comúnmente» de M2 en la tabla de cuatro columnas que aparece en la página 12 del manual fuente.
- **Cotejo:** fuente `documentos/fuentes/manual/manual.html`, página 12. Diez filas: pines 1, 2, 3, 6, 8, 9, 10, 11, 13 y 14.
- **Conservación:** los seis pines web adicionales (4, 5, 7, 12, 15 y 16) se mantienen fuera de la tabla principal bajo un subtítulo independiente.
- **Respaldo previo a implementación:** `modulos/modulo2.html` blob `a3ee3196bf8d41dd8f0c4c15afcc954b2286f3a4`; `assets/css/style.css` blob `0421d7d339e9bcdf0c36d8cd64902380c2efd8b6`.
- **Estado:** auditoría registrada; implementación pendiente. Siguiente paso: crear la tabla semántica y estilos responsive exclusivos de M2, ejecutar verificación estática y Code Review, y actualizar registros.


## Cierre de implementación — MAN-M2-PIN-TABLE-001
- **Rama:** `redesign/manual-ux-2026-11-30`; la rama protegida `main` no fue modificada.
- **Commit de auditoría previo:** `0d982f8f7298ed9a8815ba62f1542aa51c7337ed`.
- **Fuente cotejada:** `documentos/fuentes/manual/manual.html`, página 12.
- **Implementación:** «2.3. Pines que se utilizan comúnmente» ahora utiliza una tabla de cuatro columnas y diez filas, conforme a la fuente.
- **Contenido conservado:** pines adicionales 4, 5, 7, 12, 15 y 16 reubicados bajo «Otros pines del conector», sin pérdida de sus asignaciones.
- **CSS:** clase exclusiva `.m2-pin-table`, tabla de ancho disponible y cuatro columnas adaptables; en móvil reduce tipografía y espaciado, permite ajuste de palabras y no establece ancho mínimo.
- **Respaldos:** módulo 2 blob `a3ee3196bf8d41dd8f0c4c15afcc954b2286f3a4`; CSS blob `0421d7d339e9bcdf0c36d8cd64902380c2efd8b6`.
- **Pruebas estáticas:** PASS — diez registros, cuatro encabezados, un encabezado de sección, preservación de los seis pines extra y presencia de reglas móviles. Render real en navegador no ejecutado; aprobación visual pendiente.
- **Siguiente paso:** revisar el diff del commit y ejecutar Code Review; después actualizar este checkpoint con el SHA del commit de implementación.


## Revisión adicional — MAN-M2-PIN-TABLE-001-R1
- **Hallazgo:** Code Review detectó la omisión accidental del icono de masa asociado al pin 6 durante la conversión de la lista en tabla.
- **Respaldo del archivo a corregir:** `modulos/modulo2.html` blob `87b196a1b31f304567d2c3166d595527a33631f1`.
- **Acción delimitada:** restaurar `assets/images/m1_modelos_de_gps_y_sus_funciones_7.png` con su texto alternativo original dentro de la celda del pin 6. No cambiar texto, filas, estilos ni otros recursos.
- **Estado:** hallazgo registrado; corrección puntual pendiente.


## Resolución de revisión — MAN-M2-PIN-TABLE-001-R1
- **Commit de implementación inicial:** `d7a8e364bfab87343458590646ba3d5ddea9b522`.
- **Commit de registro del hallazgo:** `ef1ba726d93851b4a9ec5a146e28ef373719c610`.
- **Corrección:** icono de masa restaurado en la fila del pin 6 con ruta y texto alternativo originales.
- **Integridad de recursos:** PASS; la comparación de todas las referencias de imagen contra el respaldo anterior a la conversión confirma que no se eliminó ni sustituyó ninguna imagen.
- **Siguiente paso:** revisar el diff de la corrección, registrar su commit y verificar el estado final de la rama.


## Cierre verificado — MAN-M2-PIN-TABLE-001
- **HEAD de implementación/corrección:** `f4e99ac378c2ba71bb3711cc9e2278c72aeb12e1`.
- **Commits de esta tarea:** auditoría `0d982f8f7298ed9a8815ba62f1542aa51c7337ed`; tabla `d7a8e364bfab87343458590646ba3d5ddea9b522`; registro del hallazgo `ef1ba726d93851b4a9ec5a146e28ef373719c610`; restauración del icono `f4e99ac378c2ba71bb3711cc9e2278c72aeb12e1`.
- **Code Review:** PASS después de restaurar el icono de masa original del pin 6.
- **Verificación estática final:** PASS — 10 filas, 4 encabezados, 6 pines adicionales, icono de masa y texto alternativo originales; 14 referencias de imagen idénticas al respaldo; llaves CSS balanceadas.
- **Rama base:** `main` no fue modificada.
- **CI de GitHub:** al momento del cierre, los flujos de QA visual responsive, conformidad HTML5, QA visual M1 y extracción de fuentes se encontraban queued/pending; resultados aún no disponibles.
- **Pendiente:** inspección visual real del módulo 2 en navegador y seguimiento de los flujos CI; no se declara aprobación visual.
- **Siguiente paso de continuidad:** completar auditoría visual del resto del módulo 2, comenzando por el apartado siguiente a §2.3, y verificar los resultados CI pendientes antes de cerrar visualmente el módulo.


## Continuidad — MAN-M2-OTHER-PINS-TABLE-001 (auditoría)
- **HEAD de partida:** `4b140334395d80d5ef7709a5227569c434849528`.
- **Tarea:** convertir «Otros pines del conector» en una tabla técnica más compacta y visual.
- **Respaldo previo a implementación:** `modulos/modulo2.html` blob `213a1c5847610e3b2fdf53bc99e80d2bb874a9de`; `assets/css/style.css` blob `0a2963c6bf0b7d118f267a07f2608e2d695b0d3a`.
- **Cotejo:** página 12 de `documentos/fuentes/manual/manual.html`; el subtítulo «Otros pines» y sus descripciones ampliadas son contenido web complementario, no se confunden con la tabla fuente.
- **Alcance:** convertir las once viñetas actuales en tabla de cuatro columnas, preservando textos, orden y agrupación de pines 9–10; no retirar las menciones de pines repetidos porque contienen notas adicionales.
- **Estilo:** tabla exclusiva, compacta, encabezado contrastante, filas alternas, números destacados, tipografía y padding reducidos; responsive sin scroll horizontal.
- **Estado:** auditoría registrada; implementación pendiente. La rama protegida `main` no se modifica.


## Implementación — MAN-M2-OTHER-PINS-TABLE-001
- **Commit de auditoría:** `ec0b47f9cc4c427b39cd611393c132fcb1b6df00`.
- **Commit intermedio conservado:** `22edd3477a63c909613d569cf9ba9fa6644a583b`; su actualización independiente del pie de figura del arnés se mantuvo sin sobrescribirla.
- **Respaldos previos a esta implementación:** HTML `b503aceecff187ebd3847b5f82ae28b66a18f9b2`; CSS `0a2963c6bf0b7d118f267a07f2608e2d695b0d3a`.
- **Cambio:** las once viñetas de «Otros pines del conector» se convirtieron en tabla de cuatro columnas, conservando textos, orden y fila agrupada de pines 9–10.
- **Estilo:** encabezado oscuro, badges numéricos, filas alternas y espaciado compacto; responsive con ajuste de texto, sin ancho mínimo ni scroll horizontal forzado.
- **Pruebas estáticas:** PASS — once filas, cuatro encabezados, once descripciones originales, referencias de imágenes idénticas (14), CSS balanceado.
- **Pendiente:** prueba visual de navegador en escritorio y móvil. La rama base main permanece intacta.


## Cierre técnico — MAN-M2-OTHER-PINS-TABLE-001
- **Commit de auditoría:** `ec0b47f9cc4c427b39cd611393c132fcb1b6df00`.
- **Commit intermedio preservado:** `22edd3477a63c909613d569cf9ba9fa6644a583b`, que actualizó el pie de figura del arnés; no fue sobrescrito.
- **Commit de implementación:** `b7adc7799f232ded1de1e46d826bb89c245b029d`.
- **Respaldos anteriores:** HTML `213a1c5847610e3b2fdf53bc99e80d2bb874a9de`; CSS `0a2963c6bf0b7d118f267a07f2608e2d695b0d3a`.
- **Code Review:** PASS estático; sin blocking issues. Se revisó el diff completo y se confirmó que la modificación productiva se limita a la lista y estilos de esta tabla.
- **Validación estática:** PASS — 11 filas, 4 encabezados, 11 descripciones conservadas, agrupación de pines 9–10, 14 referencias de imágenes idénticas y CSS balanceado.
- **CI:** QA responsive, conformidad HTML5 y QA visual M11 queued; extracción de fuentes pending al consultar. Sin resultados de aprobación todavía.
- **Prueba visual de navegador:** pendiente. No se declara validación visual en dispositivos reales.
- **Rama:** `redesign/manual-ux-2026-11-30`. La rama protegida `main` no se modificó.
- **Siguiente paso:** continuar con el siguiente apartado del módulo 2 después de cerrar la inspección visual de esta tabla cuando se disponga del render del navegador/CI.



## Corrección puntual — MAN-M2-CAPTION-001
- **Rama:** `redesign/manual-ux-2026-11-30`; `main` permanece protegida y sin modificaciones.
- **Archivo:** `modulos/modulo2.html`; figura `assets/images/m2_arnes_gv300_conexiones_fuente.png`.
- **Hallazgo:** el caption anterior generalizaba que las unidades compartían las mismas funciones y colores de cables; esa afirmación no era necesaria para identificar la imagen.
- **Corrección:** «Arnés de las unidades serie GV300 y sus variantes».
- **Integridad:** se conserva el recurso, `src`, `alt`, posición y estructura del elemento `figure`; solo cambia el texto de `figcaption`.
- **Validación estática:** el caption anterior se encontró una sola vez; sustitución exacta realizada. Revisión visual del render no ejecutada en esta tarea.
- **Siguiente paso:** continuar con la siguiente observación del módulo 2.


## Norma permanente — CAPTION-001
- **Documento:** `documentos/gestion/Norma_editorial_pies_imagen.md`.
- **Alcance:** captions de todas las imágenes de todos los módulos del manual web.
- **Regla:** identificar la figura con una frase breve, directa y neutral; evitar metacomentarios, expresiones que pongan en duda la autoridad del manual y generalizaciones técnicas innecesarias o no verificadas. La explicación técnica adicional debe ir en el cuerpo del contenido.
- **Integridad:** una corrección limitada al caption debe conservar imagen, ruta, texto alternativo, ubicación y estructura HTML.
- **Origen:** corrección MAN-M2-CAPTION-001 del pie de m2_arnes_gv300_conexiones_fuente.png.
- **Normativa protegida:** NORMAS_DESARROLLO.md no se modificó; la nueva regla se documenta en un archivo independiente, conforme a su prohibición expresa de edición.
- **Rama:** redesign/manual-ux-2026-11-30; main permanece sin cambios.


## Cierre técnico — MAN-M2-TABLE-CONSISTENCY-001
- **Tarea:** unificar la presentación de la tabla 2.3 «Pines que se utilizan comúnmente» con «Otros pines del conector».
- **Cambios:** reutilización del estilo `.m2-other-pins-table`, distintivos numéricos en los diez pines y anchos de columna específicos para escritorio/móvil. La tabla complementaria mantiene sus reglas.
- **Integridad:** diez filas, cuatro encabezados, textos y orden preservados; icono de masa del pin 6 conservado; 14 referencias de imagen idénticas antes/después.
- **Validación estática:** PASS; contenido HTML normalizado idéntico, diez distintivos y CSS balanceado. Code Review estático PASS, sin bloqueantes detectados.
- **Commits:** auditoría `806524a34a0c659bb358f52c01dfcbd549cc615c`; HTML `ada1d8482bfbfd7227d6c5c7d07c0ee7cfe5249b`; CSS `525d8c88458c7b09d19dedc6b87971edb063ce59`.
- **Pendiente:** inspección visual real en navegador en escritorio y móvil. No se declara aprobación visual.
- **Rama:** `redesign/manual-ux-2026-11-30`; `main` permanece sin cambios.

## Cierre técnico — MAN-M2-GV58LAU-COLOR-TABLE-001
- **Tarea:** convertir «Código de Colores GV58LAU» en tabla con el mismo estilo de las tablas anteriores del módulo 2.
- **Implementación:** tabla semántica de dos columnas (Color y Función) con la clase compartida .m2-other-pins-table y clase específica .m2-gv58lau-table para anchos responsive.
- **Contenido conservado:** seis asignaciones; nota de alimentación 8–32 V y confirmación en etiqueta/ficha técnica de la revisión exacta. Imagen, texto alternativo, ubicación y advertencia posterior sin cambios.
- **Respaldo previo:** HTML 84e86abf29625102f1a8a5bfe705bbc5d6d89020; CSS 44e5bd5a15b02b75447a545a477135e22d2c7c12. Copias temporales retiradas después de verificar la sustitución única.
- **Validación estática:** PASS — dos encabezados, seis filas, seis asignaciones, aclaración eléctrica preservada, 14 referencias de imágenes idénticas y CSS balanceado.
- **Code Review estático:** PASS, sin bloqueantes detectados. Render visual real en navegador pendiente.
- **Commits:** auditoría 0e5c200f062ddca0e68a48dbe0749740f665ce73; HTML 92d779cf651105530eb7149a920d3df66b3ede8e; CSS fb81074e68534b24a40f28c07ae68012915b0dee.
- **Rama:** redesign/manual-ux-2026-11-30; main no se modifica.



## Ajuste de rango de alimentación en tablas — MAN-M2-POWER-RANGE-001
- **Solicitud:** retirar de las tablas las frases que exigen consultar etiqueta o ficha técnica y usar un rango general único de 12–36 V.
- **Cambio:** en «Pines que se utilizan comúnmente», «Otros pines del conector» y «Código de Colores GV58LAU», el rango de alimentación se expresa como 12–36 V DC. Se eliminaron las variantes de 8–32 V y las instrucciones de confirmación documental dentro de esas tablas.
- **Conservación:** se mantienen las funciones, asignaciones y demás observaciones de cada fila; no se alteran imágenes, estilos ni estructura.
- **Validación estática:** PASS — se inspeccionaron las tres tablas del módulo; no quedan menciones a 8–32 V ni a consultar etiquetas/fichas técnicas para confirmar el rango dentro de ellas.
- **Commit HTML:** `a4c89d7c39c972204f8ba01852a4e1424a97e077`.
- **Rama:** `redesign/manual-ux-2026-11-30`; `main` permanece sin cambios.

## Cierre técnico — MAN-M2-GV75W-CABLE-TABLE-001
- **Tarea:** convertir «Configuración de Cables GV75W» en tabla con el mismo estilo de las tablas anteriores del módulo 2.
- **Implementación:** tabla semántica de dos columnas (Color y Función) con clase compartida `.m2-other-pins-table` y clase específica `.m2-gv75w-table`.
- **Asignaciones:** Rojo/Positivo (+), Negro/Negativo (-), Blanco/Ignición y Azul/Bloqueo de Motor.
- **CSS responsive:** anchos 30/70 en escritorio y 34/66 en móvil; reglas limitadas a la tabla GV75W.
- **Fuente cotejada:** `documentos/fuentes/manual/manual.html`, página 13, apartado 2.5 GV75W.
- **Integridad:** el HTML fuera del bloque objetivo coincide con el respaldo; 14 referencias de imagen idénticas; imagen, texto alternativo, ubicación y advertencia posterior sin cambios.
- **Validación estática:** PASS — dos encabezados, cuatro filas, asignaciones completas y CSS balanceado. Code Review estático PASS.
- **Pendiente:** inspección visual real en navegador. No se declara aprobación visual en escritorio o móvil.
- **Respaldos exactos previos:** HTML `8d8cb43a03778a11581367888038f707bc767f64`; CSS `d4908392d4cafc3004427dd7513befd57bc696ec`.
- **Commits:** auditoría inicial `8819d325cc581101dd9081a5224293018ffcb70b`; HTML `c5541c57810b7d134684c487ef1d065710f08c5e`; CSS `9e03c4a5ae8bc0356a90c837e0c8e58349716bbe`.
- **Rama:** `redesign/manual-ux-2026-11-30`; `main` permanece sin modificaciones.


## Cierre técnico — MAN-M2-GV75W-NEGATIVE-CONNECTOR-001
- **Tarea:** corregir la nota de advertencia al final del apartado GV75W para documentar el defecto del pin negativo del conector del arnés.
- **Cambio:** la nota indica realizar derivaciones o puentes para sortear el contacto negativo defectuoso y mantener instalado el conector.
- **Integridad:** únicamente cambió el párrafo de la advertencia; icono, estructura, ubicación, imagen y contenido restante preservados.
- **Validación estática:** PASS — comparación exacta con el respaldo confirma que la única sustitución corresponde al texto solicitado.
- **Pendiente:** inspección visual real en navegador; no se declara aprobación visual.
- **Respaldo exacto:** `modulos/modulo2.html` blob `4e5ec6d0b569caca423612064c028dadcb07447b`.
- **Commit HTML:** `af82be6a4df4f0c75b61e466ad4c09a9ca4f6ce7`.
- **Rama:** `redesign/manual-ux-2026-11-30`; `main` permanece sin modificaciones.


## Continuidad — MAN-M1-ACCORDION-DIVS-001
- **Rama:** `redesign/manual-ux-2026-11-30`; la rama protegida `main` no se modificó.
- **Archivo:** `modulos/modulo1.html`, apartado 1.4 «Herramientas y equipamiento técnico».
- **Hallazgo:** un cierre prematuro de `div` dejaba el acordeón cerrado después de las instrucciones iniciales del multímetro; los bloques de las demás herramientas y la preparación de materiales quedaban fuera del panel.
- **Corrección:** se reubicó el cierre de `div` para que el contenido completo del multímetro permanezca en su bloque y el panel abarque todos los apartados de herramientas y materiales hasta el final de la sección.
- **Presentación conservada:** imagen a la izquierda; título y primer párrafo en la columna derecha. Los seis títulos permanecen sobre sus respectivos primeros párrafos. Se reutiliza el CSS existente sin modificarlo.
- **Restricciones cumplidas:** no se modificaron textos, imágenes, atributos de imagen, rutas, CSS, JavaScript ni otros módulos.
- **Respaldo exacto previo:** blob de `modulos/modulo1.html` `a72907ece987fddb554c5a9631ed34d9885ae9d8`.
- **Validación estática:** PASS — etiquetas balanceadas; seis composiciones de herramienta y doce imágenes dentro del panel; siete encabezados de herramientas y preparación logística dentro del acordeón; panel cerrado antes de `</main>`.
- **Code Review estático:** PASS; sin cambios fuera del alcance.
- **Prueba visual en navegador:** pendiente. No se declara aprobación visual.
- **Commits:** auditoría `92c14a558f0472ccf9202c00fd799e5c2101cc9c`; HTML `2fb80aaa13d7dee0ff1c8f4a71721d8aa24a2b4a` y ajuste final `17c7186ab259492b83ef9e461dd854b371a3e7b1`; auditoría de cierre `9410eae8a9124be9521c6ceb28b25d375164c000`; changelog `e61811d2c57c086955904e5878f2bfe3009ffc4e`.
- **Siguiente paso:** inspección visual del acordeón en escritorio y móvil cuando esté disponible el render del navegador/CI.


## Continuidad — MAN-M4-M5-ORDER-SECURITY-001 (auditoría inicial, 2026-12-10)
- **Rama:** `redesign/manual-ux-2026-11-30`; **main:** protegida, no modificar.
- **HEAD observado al iniciar:** `01c8146d353bff4e96edb3ed0b704d13ecb5774f`.
- **Solicitud:** concentrar en el módulo 4 las medidas de orden, higiene, protección, seguridad y precaución; mover «Identificación de cables especiales y circuitos sensibles» después del bloque de higiene/seguridad; retirar del módulo 4 «Identificación del voltaje y selección del relé»; trasladar el bloque «Arnés y conexiones» al módulo 5.
- **Arquitectura actual:** módulo 4 tiene cuatro acordeones para ensamble, empalmes/encintado, terminales remachables y calidad/entrega. Módulo 5 tiene tres acordeones con seguridad personal/vehicular, prevención de accidentes y prevención de cortocircuitos/manejo de herramientas. El índice lateral solo genera sublistas de subtemas automáticamente para módulo 3.
- **Archivos respaldados:** `documentos/gestion/respaldos/MAN-M4-M5-2026-12-10/modulo4.html.bak` (blob original `e78be8458b41546e161f0084e4161e48cfc994aa`); `modulo5.html.bak` (blob original `0e0eb5ecce0d9e8d88d4e6c0f21a0726e5192dc4`); `navigation.js.bak` (blob original `4402fb4039f3fb11c6865c51e1435df44440004f`).
- **Fuente parcial cotejada:** `documentos/fuentes/manual/manual.html`, página 37, apartado 4.4 de higiene y limpieza. Los Word fuente IV y V existen, pero no pudieron decodificarse mediante el conector y requieren cotejo completo antes de cerrar la migración.
- **Imágenes:** existen los cuatro recursos `m4_higiene_orden1.png` a `m4_higiene_orden4.png`; su asociación individual al texto está pendiente de inspección visual.
- **Normativa:** se consultaron NORMAS_DESARROLLO, CONTEXT-001, VIS-REF-001, CAPTION-001 y README.txt. `Normas_repositorio.md` no está presente ni en la rama de trabajo ni en `main`.
- **Estado:** auditoría registrada; respaldos creados; implementación pendiente de completar el cotejo de las fuentes y la identificación visual de las cuatro imágenes. `main` no fue modificada.


## Continuidad — MAN-M4-M5-REORG-001 (2026-12-10)
- Rama de trabajo: `redesign/manual-ux-2026-11-30`; `main` permanece protegida.
- Reorganización aplicada: M4 inicia con 4.1 «Medidas de Orden, Seguridad y Precaución» y 4.2 «Identificación de cables especiales y circuitos sensibles»; calidad y protocolo de entrega queda en 4.3.
- M5 recibe ensamble del arnés, empalmes/encintado y terminales remachables como 5.1–5.3.
- Se retiraron del contenido publicado las dos entradas de «Identificación del voltaje y selección del relé».
- Imágenes m4_higiene_orden1.png a m4_higiene_orden4.png incorporadas en el segmento de higiene; su correspondencia visual exacta requiere inspección individual.
- Respaldos originales: `documentos/gestion/respaldos/MAN-M4-M5-2026-12-10/`.
- Pendiente antes de cierre: verificación contra la fuente completa, inspección visual de las cuatro imágenes, pruebas de navegación/acordeones, diff y Code Review.

- Ajuste posterior: numeración secundaria aplicada a los subtemas de M4 y M5. La navegación lateral utiliza los acordeones principales y refleja la nueva jerarquía.

- Cotejo completado: sección de higiene contrastada con la sección 4.4 de la fuente; se conservaron sus indicaciones principales. Validación estática confirma tres acordeones principales por módulo, ausencia de la sección de voltaje/relé, preservación de las 43 referencias de imágenes anteriores y adición de las cuatro imágenes de higiene.
- Pendiente de cierre: inspección visual individual de las cuatro imágenes, búsqueda completa de precauciones en la fuente, pruebas de navegador móvil/escritorio y Code Review.


## Continuidad — MAN-M4-IMAGE-PLACEMENT-001 (2026-12-11)
- **Rama:** `redesign/manual-ux-2026-11-30`; `main` permanece protegida y sin cambios.
- **Archivo:** `modulos/modulo4.html`, §4.1.3 «Protección personal y vestimenta».
- **Cambio:** `m2_tecnicas_de_prevencion_de_accidentes_1.png` quedó a la derecha del primer párrafo sobre pantalones de mezclilla y objetos en los bolsillos. El texto siguiente sobre guantes/vestimenta y su imagen de guantes permanecen juntos en una segunda composición.
- **Integridad:** textos, rutas y atributos de imagen conservados; comparación de referencias de imágenes antes/después idéntica.
- **Respaldo previo:** `documentos/gestion/respaldos/MAN-M4-IMAGE-PLACEMENT-001/modulo4.html.bak`.
- **Validación estática:** PASS — imágenes solicitadas presentes una vez; etiquetas `div` y `figure` balanceadas; estructura anterior corregida.
- **Code Review estático:** PASS, sin bloqueantes. Inspección visual real en navegador pendiente; no se declara aprobación visual.
- **Commit:** `d9a8106396dbea19774d1310b10b346d9fd163a6`.
- **Siguiente paso:** continuar con la siguiente instrucción de organización del módulo 4.


## Continuidad — MAN-M4-IMAGE-PLACEMENT-002 (2026-12-11)
- Rama: `redesign/manual-ux-2026-11-30`; `main` protegida y sin modificaciones.
- Archivo modificado: `modulos/modulo4.html`.
- §4.1.3: párrafos tercero y cuarto agrupados en el bloque de texto que comparte espacio horizontal con `m2_i_medidas_de_seguridad_3.png`.
- §4.1.4: `m2_prevencion_bateria_1.webp` acompaña al primer párrafo; `m2_prevencion_de_testigos_1_.webp` se ubica a la derecha del bloque con la lista no ordenada.
- §4.1.5: `m2_prevencion_de_corto_circuito_4.png` y `m2_prevencion_de_corto_circuito_6.png` comparten contenedor horizontal debajo del párrafo de protección de superficies. Las demás imágenes de §4.1.5 permanecen sin cambios de orden o asociación.
- Numeración secuencial: 4.1.1 Información del vehículo y planificación; 4.1.2 Preparación del área de trabajo; 4.1.3 Protección personal y vestimenta; 4.1.4 Precauciones; 4.1.5 Prevención de cortocircuitos y uso de herramientas; 4.1.6 Identificación de cables especiales y circuitos sensibles.
- Respaldo previo: `documentos/gestion/respaldos/MAN-M4-IMAGE-PLACEMENT-002/modulo4.html.bak` (blob `e300fb2349d744e04cfb9ab56c163b27e8f3321d`).
- Validación estática: PASS — 22 referencias originales, 24 finales, ninguna eliminada; dos nuevas referencias verificadas en el repositorio; imágenes 3, 4 y 6 presentes una vez; `div` y `figure` balanceados; seis subtemas en secuencia.
- Code Review estático: PASS. Inspección visual real en navegador pendiente.
- Commits: auditoría inicial `d7fa9fc8fa4d0690ce757d7198008fe0b765bff8`; distribución `ebf42c4fedc350214ef50d568ca7c2a6bbdc8ba7`; numeración `147bbb03eead159ea1bb9a986daecf037d5580e3`; cierre de auditoría y registros en curso.


## Continuidad — MAN-M4-CABLE-COMPARISON-001 (2026-12-11)
- Rama de trabajo: `redesign/manual-ux-2026-11-30`; `main` protegida, sin modificaciones.
- Archivo modificado: `modulos/modulo4.html`.
- §4.1.5: `m2_prevencion_de_corto_circuito_4.png` y `m2_prevencion_de_corto_circuito_6.png` comparten altura CSS de 220 px y conservan proporción (`object-fit:contain`). El orden y la cantidad de las demás imágenes de §4.1.5 no cambiaron.
- §4.1.6: contenido comparativo sustituido por una tabla con cuatro filas de datos: cables eléctricos comunes, par trenzado CAN Bus, coaxial y fibra óptica. La tabla compara estructura/identificación, uso y precauciones; es desplazable horizontalmente en pantallas estrechas.
- Se conservaron las cuatro imágenes ilustrativas de §4.1.6 con sus rutas, atributos, cantidades y orden. Los iconos de advertencia también se conservan; el icono de PRECAUCIÓN acompaña la nota reubicada al final.
- La nota IMPORTANTE de conectores amarillos SRS/airbags precede el contenido de conectores; la nota PRECAUCIÓN — CRITERIOS PARA SUSPENDER LA INTERVENCIÓN es el último bloque de §4.1.6.
- Respaldo previo: `documentos/gestion/respaldos/MAN-M4-CABLE-COMPARISON-001/modulo4.html.bak` (blob `9f12f5bdb909c12d610947647da6cf42d5484f58`).
- Validación estática y Code Review: PASS — cuatro filas de datos, todas las imágenes conservadas, orden de imágenes ilustrativas preservado, altura común definida y etiquetas HTML balanceadas. Revisión visual real en navegador pendiente.
- Commits de implementación: `640f58a5ea1d88319c243dd4f5bdcd3ef379bcd4` y `a952f7936c3db0e22d627a0bb4e486693b0d5af3`. Auditoría inicial `72cac27c2bd099cb7383ed6f0e96975daee9edec`.


## Continuidad — MAN-M4-REGRESSION-FIX-001 (2026-12-11)
- Rama de trabajo: `redesign/manual-ux-2026-11-30`; rama protegida `main` sin modificaciones.
- Archivo corregido: `modulos/modulo4.html`.
- Regresión identificada: la etiqueta `img` de `m2_prevencion_de_corto_circuito_6.png` quedó truncada y absorbió el encabezado de §4.1.6 en el atributo `alt`, provocando que el navegador dejara de interpretar correctamente el contenido posterior. También se encontró un fragmento de imagen residual y el marcado incompleto del bloque final de par trenzado.
- Corrección: imagen 6 trasladada desde §4.1.5 para acompañar el texto introductorio de §4.1.6; atributo alternativo y etiqueta reparados. Imagen 4 permanece en §4.1.5. Se restauró el bloque completo de texto e imagen 10 y se retiró el fragmento huérfano.
- Integridad: todas las referencias de imágenes y sus cantidades se conservan respecto al respaldo exacto de esta tarea. La tabla comparativa y las notas de advertencia permanecen.
- Secciones recuperadas estructuralmente: acordeones 4.1, 4.2 y 4.3; apartados 4.2.1–4.2.2 y 4.3.1–4.3.5.
- Respaldo exacto previo: `documentos/gestion/respaldos/MAN-M4-REGRESSION-FIX-001/modulo4.html.bak` (blob `6f5b8e5b7fb1fbdcac74629e68384b3e5ca954ed`).
- Auditoría: `documentos/gestion/Auditoria_MAN-M4-REGRESSION-FIX-001.md`.
- Validación estática y Code Review: PASS — cero desajustes en la pila de etiquetas HTML; referencias de imágenes preservadas; imagen 6 única y asociada a la introducción 4.1.6; imagen 10 completa; tabla con cuatro filas de datos; secciones posteriores presentes. Inspección visual en navegador pendiente.
- Commits HTML: `57af63704e49503722adcfaca0b30586ef0ac9d7`, `2e18d1dcfa99eaa14b9dd3d76a88d53030f2ddd9`, `711673dd6f706630fced39d482c8618c9e7ca4fd`, `b8075196993881479da937621c333a5dabeb5329`.
- Commits de respaldo/auditoría y actualización de auditoría: `db630dd01cae2ffd4cf5c180f6bd3a98a05d0867`, `8279d2ea3ff16a86bade452afbcd323d76c85d79`, `951afcaa7b2ce6a0823e5b5abeea3c05b8b646e4`.
- Siguiente paso: inspección visual real del módulo 4 en escritorio y móvil cuando el entorno de navegador esté disponible.


## Corrección de distribución de imágenes — MAN-M4-IMAGE-RESTORE-002 (2026-12-11)
- Aclaración que corrige el registro anterior de MAN-M4-REGRESSION-FIX-001: la imagen `m2_prevencion_de_corto_circuito_6.png` no debía trasladarse a §4.1.6. Debe permanecer en §4.1.5 junto a `m2_prevencion_de_corto_circuito_4.png`, dentro de `.m4-image-row`.
- La introducción textual de §4.1.6 se mantiene como un bloque independiente `.text-block`, sin imagen asociada.
- Implementación HTML: `8a88fb9196f3fcbfb8cbe342a51fd00662bff220`.
- Respaldo exacto: `documentos/gestion/respaldos/MAN-M4-IMAGE-RESTORE-002/modulo4.html.bak`.
- Auditoría: `documentos/gestion/Auditoria_MAN-M4-IMAGE-RESTORE-002.md`.
- Validación estática y Code Review: PASS — imágenes 4 y 6 una sola vez, en orden y dentro de `.m4-image-row` en §4.1.5; introducción independiente en §4.1.6; tabla, advertencias y secciones posteriores conservadas; cero desajustes HTML. Inspección visual en navegador pendiente.


## Continuidad — MAN-M4-TABLE-IMAGES-001 (2026-12-11)
- §4.1.5: `m2_prevencion_de_corto_circuito_6.png` queda a la izquierda y `m2_prevencion_de_corto_circuito_4.png` a la derecha, compartiendo `.m4-image-row`. La fila conserva dos columnas en móvil.
- Tabla §4.1.6: se añadieron imágenes bajo el nombre de cada tipo de cable en la primera columna: circuito común, CAN Bus, coaxial y fibra óptica.
- Los cuatro archivos de imagen fueron verificados en `assets/images/` de esta rama antes de insertarlos.
- Respaldo exacto: `documentos/gestion/respaldos/MAN-M4-TABLE-IMAGES-001/modulo4.html.bak`.
- Auditoría: `documentos/gestion/Auditoria_MAN-M4-TABLE-IMAGES-001.md`.
- Commit HTML: `abb3c3d2ac639bc83aac14e69dda9530f26fa11f`.
- Validación estática y Code Review: PASS — orden y posición de las imágenes confirmados; cuatro imágenes dentro de la primera columna y debajo del título correcto; tabla, secciones posteriores y estructura HTML conservadas. Inspección visual en navegador pendiente.


## Continuidad — MAN-M5-RELAY-CONTAINER-ALIGN-013 (2026-12-11)
- Rama de trabajo: redesign/manual-ux-2026-11-30; rama protegida main sin modificar.
- Se igualó la altura de los contenedores de las cuatro figuras ProLink/GV58LAU dentro de cada breakpoint. La altura de imagen sigue siendo común y responsiva; se reservan 4rem para captions.
- Se conserva la proporción con width:auto, max-width:100% y object-fit:contain. No se modificó el HTML ni se borraron recursos.
- QA visual en navegador pendiente.


## Continuidad — MAN-M5-REMOVE-MOTO-IMAGE-014 (2026-12-11)
- En la rama `redesign/manual-ux-2026-11-30` se retiró de `modulos/modulo5.html` la figura que mostraba `m2_empalmes_2.png`, por solicitud expresa del usuario.
- El recurso original `assets/images/m2_empalmes_2.png` permanece intacto en el repositorio; solo se quitó su presentación en el manual web.
- Se conservan el diagrama `m2_empalmes_1.png` y el resto de la sección.
- Verificar ausencia de referencia en el HTML y balance de etiquetas. QA visual en navegador pendiente. La rama protegida `main` no se modifica.


## Continuidad — MAN-M5-RELAY-HEADING-009 (2026-12-12)
- Rama de trabajo: `redesign/manual-ux-2026-11-30`; `main` protegida y sin modificaciones.
- §5.2 de `modulos/modulo5.html`: encabezado «Funcionamiento» colocado a la izquierda, encima del conjunto de imagen `m2_configuracion_del_relee_2.png` y tabla de terminales. Se eliminó el caption anterior.
- `assets/css/style.css`: regla específica para alinear el encabezado a la izquierda.
- Validación estática y Code Review: PASS; imagen y cinco terminales conservados; HTML/CSS balanceados. QA visual en navegador pendiente.
- Auditoría: `documentos/gestion/Auditoria_MAN-M5-RELAY-HEADING-009.md`.
- Commits: HTML `4befcbd73ea534dce466e2e638796d8459aeae39`; CSS `6d9aa9d0a3a3b3c2edb1e06e572af6dc73814506`.


## Continuidad — MAN-M5-SPECIAL-HEADING-010 (2026-12-12)
- Rama de trabajo: `redesign/manual-ux-2026-11-30`; rama protegida `main` sin modificaciones.
- En §5.2, «Configuración especial» quedó como encabezado independiente encima de las dos imágenes y del texto explicativo Mitsubishi L200 GL.
- CSS actualizado para conservar margen y tamaño móvil del encabezado en su nueva ubicación.
- Validación estática y Code Review: PASS; imágenes, subtítulo y párrafos conservados; HTML/CSS balanceados. QA visual en navegador pendiente.
- Auditoría: `documentos/gestion/Auditoria_MAN-M5-SPECIAL-HEADING-010.md`.
- Commits: HTML `fbaf945b28dc76b5889bb5bae2fa228d9abd7782`; CSS `d174582fd48955abfd0dc6324dfdf1d08ea58569`.


## Continuidad — MAN-M5-WESTERN-SHORT-LAYOUT-020 (2026-12-16)
- Rama activa: `redesign/manual-ux-2026-11-30`; `main` protegida y sin modificaciones.
- En `modulos/modulo5.html`, §5.3.1 «Empalme Western Short»: título alineado a la izquierda encima del contenido; los dos párrafos a la izquierda y `m2_empalmes_3.png` a la derecha, en columnas iguales.
- En `assets/css/style.css`: reglas aisladas para el apartado, sin alterar los estilos compartidos de otras figuras.
- Se conservaron los dos párrafos, la imagen y todos sus atributos y caption.
- Respaldo exacto: `documentos/gestion/respaldos/MAN-M5-WESTERN-SHORT-LAYOUT-020/modulo5.html.bak`.
- Auditoría: `documentos/gestion/Auditoria_MAN-M5-WESTERN-SHORT-LAYOUT-020.md`.
- Validación estática y Code Review: PASS; comparación con respaldo limitada al bloque solicitado, HTML balanceado, CSS agregado sin modificar reglas previas.
- QA visual en navegador: pendiente.
- Commits: auditoría `738634369e138eae74fcad7a30e13bb9c58246a4`; respaldo `d67a1f917315204e3dfd406da29561ff4267f119`; HTML `c5978ac8a8bf9b619a0e33b313cf967e49701a27`; CSS `9292faf366a26bc2581ae12537c13f8e5e6a6cdc`.
- Siguiente paso: continuar con la siguiente instrucción de presentación del módulo 5 y realizar QA visual en navegador cuando esté disponible.


## Continuidad — MAN-M5-WESTERN-SHORT-DETAIL-021 (2026-12-16)
- Rama: `redesign/manual-ux-2026-11-30`; `main` sin modificaciones.
- En §5.3.1 se añadió `assets/images/m5_empalme_wester_short1.jpg` debajo de los dos párrafos, dentro de la columna izquierda.
- `m2_empalmes_3.png` permanece a la derecha, sin cambios.
- Reglas CSS específicas para la imagen complementaria; no se tocaron estilos globales.
- Respaldo: `documentos/gestion/respaldos/MAN-M5-WESTERN-SHORT-DETAIL-021/modulo5.html.bak`.
- Auditoría y validación estática: PASS; QA visual de navegador pendiente.
- Commits: respaldo `345397088bd7be8802ee479f329bad7f094c517f`; HTML `2aaf2c3133a7d858d288e1a25bea89e588dbaf00`; CSS `e3a608c4f5dd699d4d4aad7edbaa044c6f281ac4`.
- Siguiente paso: continuar con el siguiente ajuste solicitado del módulo 5.


## Continuidad — MAN-M5-TIPO-T-IMAGE-LAYOUT-022 (2026-12-16)
- Rama: `redesign/manual-ux-2026-11-30`; `main` permanece fuera del alcance.
- §5.3.2: título alineado a la izquierda; `m5_empalme_tipoT_1.png` a la izquierda y cuatro párrafos originales a la derecha, en columnas 50/50.
- Se retiró la figura compuesta `manual049.png` del HTML y se eliminó `documentos/fuentes/manual/manual049.png` del árbol actual del repositorio. El historial Git no se reescribió.
- CSS específico agregado al final de `assets/css/style.css`; estilos compartidos sin cambios.
- Respaldos: `documentos/gestion/respaldos/MAN-M5-TIPO-T-IMAGE-LAYOUT-022/modulo5.html.bak` y `style.css.bak`.
- Auditoría: `documentos/gestion/Auditoria_MAN-M5-TIPO-T-IMAGE-LAYOUT-022.md`.
- Validación estática y Code Review: PASS — cuatro párrafos idénticos, imagen nueva única, imagen compuesta y referencias retiradas, HTML/CSS balanceados, CSS solo agregado y sin cambios globales. QA visual en navegador pendiente.


## Continuidad — MAN-M5-TIPO-T-PARAGRAPH-ORDER-023 (2026-12-16)
- Rama: `redesign/manual-ux-2026-11-30`; `main` permanece sin cambios.
- §5.3.2: se conservan la primera imagen y los párrafos 1 y 2 en su ubicación; imagen 2 al final del párrafo 2 en columna derecha.
- Párrafo 3 a la izquierda e imagen `m5_empalme_tipoT_derivacion.png` a la derecha, 50/50.
- Párrafo 4 a la izquierda e imagen `m5_empalme_tipoT_derivacion_panico.png` a la derecha, 50/50.
- Los cuatro párrafos se mantienen literalmente. Reglas CSS específicas agregadas; sin cambios globales.
- Respaldos: `documentos/gestion/respaldos/MAN-M5-TIPO-T-PARAGRAPH-ORDER-023/modulo5.html.bak` y `style.css.bak`.
- Auditoría: `documentos/gestion/Auditoria_MAN-M5-TIPO-T-PARAGRAPH-ORDER-023.md`.
- Validación estática y Code Review: PASS — cuatro párrafos idénticos, las cuatro imágenes en orden y una sola vez, HTML balanceado, CSS solo agregado y llaves balanceadas. QA visual en navegador pendiente.


## Continuidad — MAN-M5-TIPO-T-IMAGE-SIZE-024 (2026-12-16)
- Rama: `redesign/manual-ux-2026-11-30`; `main` permanece sin modificaciones.
- En §5.3.2, la imagen `m5_empalme_tipoT_2.png` se redujo al 50 % del ancho visual anterior y quedó centrada dentro de su columna.
- El HTML, textos, orden, atributos de imagen y demás estilos permanecen sin cambios.
- Respaldo previo de HTML y CSS: `documentos/gestion/respaldos/MAN-M5-TIPO-T-IMAGE-SIZE-024/`.
- Auditoría: `documentos/gestion/Auditoria_MAN-M5-TIPO-T-IMAGE-SIZE-024.md`.
- Validación estática: HTML idéntico al respaldo; CSS cambia únicamente el ancho de la figura objetivo (50 %) y su centrado; proporción de imagen conservada. QA visual en navegador pendiente.
- Commit CSS final: `e12fdcf87efcff7c45ce81c7197214dc0b939e5c`; auditoría actualizada en `ba19ffde93bab69d4e653d758339371000c083bb`.


## Continuidad — MAN-M5-REMACHES-LAYOUT-026 (2026-12-16)
- Rama de trabajo: `redesign/manual-ux-2026-11-30`; `main` permanece protegida y sin modificaciones.
- §5.5 «Terminales hembra»: imagen `m2_uso_de_terminales_remachables_1.png` reducida y `m5_remaches_config1.png` incorporada debajo, dentro de la misma columna.
- «Técnicas para remachar»: imagen de crimpadora después del primer párrafo; terminales a la derecha del segundo párrafo; técnica 1 a ancho completo debajo; técnica 2 a ancho completo debajo del párrafo de compatibilidad. Se conserva el párrafo final de conexión.
- Se retiraron del HTML las referencias a `manual053.png` y `m2_uso_de_terminales_remachables_2.png`. El archivo fuente `manual053.png` se conserva en el repositorio.
- CSS específico añadido al final de `assets/css/style.css`; sin cambios en JavaScript.
- Auditoría: `documentos/gestion/Auditoria_MAN-M5-REMACHES-LAYOUT-026.md`. Respaldos exactos de HTML y CSS en `documentos/gestion/respaldos/MAN-M5-REMACHES-LAYOUT-026/`.
- Comparación contra respaldos y Code Review estático: PASS; los cuatro párrafos se conservaron literalmente, HTML/CSS balanceados, IDs únicos, las cinco imágenes nuevas referenciadas una vez y sin referencias a las dos imágenes retiradas del apartado. CSS anterior intacto; sin JavaScript modificado. Respaldos comparados y eliminados conforme a la norma. QA visual real en navegador (escritorio y móvil) pendiente.


## Continuidad — MAN-PDF-WEB-MIGRATION-002 (2026-12-26)
- Repositorio: `infogpstech/Manual`; rama de trabajo `redesign/manual-ux-2026-11-30`; `main` protegida, no modificar.
- Plan persistente: `documentos/gestion/Plan_MIGRACION_PDF_WEB_002.md`. Auditoría inicial: `documentos/gestion/Auditoria_MAN-PDF-WEB-MIGRATION-002.md`.
- M1–M5 quedan cerrados y fuera de alcance. M6 ya integra páginas 38–39. M7 contiene páginas 56–90; siguiente trabajo: integrar/cotejar páginas 91–103 (normas, pruebas, puesta en marcha, documentación, Central de Monitoreo y cierre). M8 ya contiene diagnóstico de páginas 109–115; M9 ya contiene desinstalación/reactivación de páginas 104–108; ambos requieren cotejo de omisiones.
- M6 §6.6 se utilizará para referenciar reinstalación de paneles, sin duplicar el procedimiento en M7. M10–M12 se conservan como material complementario.
- Estrategia visual: cotejar páginas y objetos fuente, reutilizar imágenes idénticas existentes y extraer solo recursos faltantes a `assets/images`. No insertar páginas completas del PDF como sustituto de figuras.
- Limitaciones: PDF binario aún no procesado en esta sesión; se debe probar acceso base64/materialización antes de afirmar extracción. Sin navegador real, QA visual de escritorio/móvil queda pendiente.
- Próxima acción: implementar el cierre del proceso de instalación en M7, conservando la estructura de acordeones y el comportamiento responsivo.


## Continuidad — MAN-PDF-WEB-MIGRATION-002 (actualización 2026-12-26)
- Plan: `documentos/gestion/Plan_MIGRACION_PDF_WEB_002.md`; auditoría: `documentos/gestion/Auditoria_MAN-PDF-WEB-MIGRATION-002.md`.
- Rama: `redesign/manual-ux-2026-11-30`; no modificar `main`. M1–M5 permanecen cerrados.
- M7 §7.7 implementado: requisitos de instalación, pruebas manuales, puesta en marcha, registro/evidencia Tracklink y ControlCar, pruebas con Central de Monitoreo, protección del arnés y checklist final. La reinstalación remite a M6 §6.6.
- Validación estática M7: 7 acordeones, IDs únicos, HTML balanceado y enlace a M6 presente. Sin CSS/JS ni imágenes nuevas; las páginas 91–103 del HTML fuente solo muestran fondos de página completa, no figuras individuales.
- PDF recuperado por GitHub en base64 (SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`), pero el conector no permite transferir su respuesta al entorno local de extracción en esta sesión.
- Pendiente: cotejar M7 §§7.1–7.6 contra págs. 56–93; cotejar M8 contra 109–115; cotejar M9 contra 104–108; QA visual navegador escritorio/móvil.
- Último commit de implementación M7: `3dc86aa272c00f655b8c88ae4222965856a80576`. Reanudar desde el plan, sin repetir M7 §7.7.

## Continuidad — MAN-PDF-WEB-MIGRATION-002 (estado más reciente 2026-12-26)
- Plan: `documentos/gestion/Plan_MIGRACION_PDF_WEB_002.md`; auditoría: `documentos/gestion/Auditoria_MAN-PDF-WEB-MIGRATION-002.md`.
- Rama de trabajo `redesign/manual-ux-2026-11-30`; M1–M5 cerrados y no modificar; `main` protegida.
- M7 §7.7 implementado y con checklist final ampliado para comprobar encendido e indicadores del GPS. Commit de M7: `af9dddc3b3534e0b53edf368330c1d2f49646a09`.
- Validación estática anterior: siete acordeones, IDs únicos, etiquetas balanceadas y enlace de reinstalación a M6 §6.6. Repetir validación final después de cualquier cambio adicional.
- Siguiente trabajo: cotejar M7 §§7.1–7.6 contra PDF págs. 56–93; luego M8 contra págs. 109–115 y M9 contra págs. 104–108. No duplicar temas ya integrados.
- QA visual real en escritorio/móvil sigue pendiente. El PDF es recuperable por GitHub base64, pero no se pudo transferir al entorno local de extracción en esta sesión.


## Continuidad — MAN-PDF-WEB-MIGRATION-002 (revisión de estructura visual 2026-12-26)
- Se confirmó la rama de trabajo redesign/manual-ux-2026-11-30. M1–M5 permanecen fuera de alcance y no se modificaron.
- Se revisaron los patrones de composición de M1–M5: imágenes a ancho completo, imágenes junto al texto, columnas, parejas y galerías. El diseño de M7 en adelante debe elegir el patrón según el contenido de cada figura.
- En escritorio, las imágenes pueden acompañar al párrafo en columnas; en móvil deben apilarse cuando sea necesario y ocupar el ancho completo cuando la legibilidad lo requiera. No deformar, recortar información ni crear desplazamiento horizontal de página.
- Cotejo preliminar PDF págs. 56–93: pág. 56 corresponde al botón de pánico de M5; págs. 57–90 cubren los temas de instalación y periféricos de M7; págs. 91–93 forman parte del cierre ya integrado en §7.7. No se añadieron duplicaciones ni imágenes nuevas.
- Archivos de gestión actualizados: plan y auditoría MAN-PDF-WEB-MIGRATION-002. Commits de esta actualización se consignan en el changelog.
- Pendiente: concluir cotejo detallado M7 §§7.1–7.6; cotejar M8 págs. 109–115 y M9 págs. 104–108; QA visual real en escritorio y móvil.
- Próximo punto: continuar el cotejo detallado de M7, modificando solo omisiones demostrables y aplicando la composición responsiva por figura.


## Continuidad — MAN-PDF-WEB-MIGRATION-002 (avance M7/M8, 2026-12-26)
- Rama: redesign/manual-ux-2026-11-30. Rama protegida sin modificaciones; M1–M5 sin modificaciones.
- M7 §§7.1–7.6 cotejados preliminarmente contra PDF págs. 56–93. Pág. 56 (botón de pánico) y pág. 77 (terminales de unión/remachado) corresponden a contenidos ya cubiertos en M5; no duplicar. El cierre págs. 91–93 permanece en M7 §7.7.
- M7 §7.2.3 ahora presenta el listado de señales junto a la fotografía del conjunto del interruptor en escritorio; en móvil el bloque se apila y la imagen ocupa el ancho del contenido.
- M7 validación estática: HTML balanceado, IDs únicos y CSS responsivo presente. Commits de esta modificación: HTML fc973e0f268940bea65840181a7c0c03e04b34de; CSS abd8e4f0d491655890163d5017f58d9d3deed74c.
- M8 cotejado contra PDF págs. 109–115: contenidos de diagnóstico, fallas de instalación, causas externas y cierre presentes. El apartado de análisis de batería/consumo amplía la fuente y se conserva.
- No se añadieron imágenes nuevas ni capturas de página. QA visual de navegador sigue pendiente.
- Siguiente tarea: cotejar M9 §§9.4–9.5 contra PDF págs. 104–108 y registrar/implementar solo diferencias demostrables.


## Continuidad — MAN-PDF-WEB-MIGRATION-002 (cotejo M9, 2026-12-26)
- M9 §9.4 cotejado con PDF págs. 104–107: localización, identificación, retiro, restauración, pruebas, registro, evidencia, notificación y cierre cubiertos.
- M9 §9.5 cotejado con PDF pág. 108: reactivación, evaluación de unidad vigente/descontinuada, reprogramación/reemplazo y verificación cubiertos.
- Se mantienen los controles adicionales de seguridad y privacidad del manual web. No se detectaron figuras individuales faltantes ni se añadieron imágenes.
- M7 §7.2.3 tiene nueva composición texto/imagen responsiva. M8 cotejado con PDF págs. 109–115. M1–M5 sin cambios.
- QA visual real de escritorio/móvil sigue pendiente; no se declara aprobado sin navegador verificable.
- Próximo paso: QA integral de M6–M9, revisión de enlaces y recursos, y cierre de auditoría de migración.


## Checkpoint — cierre de cotejo detallado M7 §§7.1–7.6 (2026-12-26)

- **Repositorio:** `infogpstech/Manual`
- **Rama:** `redesign/manual-ux-2026-11-30`
- **HEAD confirmado al iniciar:** `3eb183124f3371e358f14f562abe001c727aa516` (commit `docs: log M9 PDF comparison`). Rama `main` observada en `cc2891420a52ec2418c6bebdba11a972cd7735f4`; no modificada.
- **M1–M5:** fuera de alcance; no modificados.
- **M7:** cotejo detallado de págs. 56–93 terminado. No se encontraron omisiones sustantivas que justifiquen modificar código.
  - Pág. 56: botón de pánico en M5.
  - Págs. 57–60: identificación de señales y corte en M7 §§7.2.3, 7.3–7.5; relés remiten a M5 §5.1.7.
  - Págs. 61–76: métodos de apagado/bloqueo y motocicletas en M7 §7.5; lista de modelos restringidos en M9 §9.3.
  - Pág. 77: terminales/remachado en M5.
  - Págs. 78–83: alimentación, IGN independiente y apertura en M7 §§7.2.1–7.2.3.
  - Págs. 84–90: periféricos en M7 §7.6.
  - Págs. 91–93: requisitos y pruebas en M7 §7.7.
- **Diferencias intencionales:** no se reproducen cortes exploratorios con motor en marcha; no se fuerza el reposo desconectando sensores o pestillos; no se universalizan tiempos de espera ni fusibles de 10 A o más. Se conserva el criterio OEM, la medición no invasiva y la protección conforme a la unidad/conductor.
- **M7 HTML SHA:** `8cedee97bd975af3033c454f04ae9ee4992a4f15`. 58 referencias de imagen (53 únicas), todas resuelven en el repositorio; IDs únicos, etiquetas balanceadas y enlaces a M5/M6 verificados.
- **M8:** cotejo previo con PDF págs. 109–115 registrado.
- **M9:** cotejo previo de §§9.4–9.5 con PDF págs. 104–108 registrado.
- **Imágenes:** no se añadieron capturas ni sustitutos. El PDF está disponible en base64 (SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`), pero no se pudo materializar localmente para extraer objetos incrustados.
- **QA visual:** escritorio/móvil pendiente; no declarar render aprobado.
- **Siguiente tarea exacta:** ejecutar QA estático integral de M6–M9 (rutas, enlaces locales, IDs, etiquetas y reglas CSS responsivas). Después, realizar QA visual real cuando exista navegador verificable. No repetir los cotejos M7/M8/M9 ya registrados.


## QA estático integral M6–M9 — 2026-12-26
- Rama verificada en HEAD `880fe191c1fdc80524cebc3ae7f12f9add060701`; rama de trabajo no protegida. `main` no modificada.
- Archivos comprobados: M6 `b5b26bb8f67502b70504c70cd171b9383808d2f2`; M7 `8cedee97bd975af3033c454f04ae9ee4992a4f15`; M8 `d5fe433915ab3f87a21f2aa948a0988ea512ad90`; M9 `c64b063888a7d65d25036e7d330b4d8add205f95`.
- Recursos: M6 10, M7 58, M8 3 y M9 3 referencias de imagen; no se detectaron rutas locales de imagen inexistentes. Las rutas locales de CSS, JavaScript, enlaces y archivos referenciados también resuelven en el árbol del repositorio.
- Estructura: IDs únicos en los cuatro módulos; etiquetas comprobadas balanceadas; no se detectaron anclas internas ni destinos entre M6–M9 rotos.
- CSS: `assets/css/style.css` (`66500faadcebfd6fb2fdbcd63c5f538a610a29fd`) con llaves balanceadas y reglas responsivas de `.m7-side-layout`; escritorio en columnas con figura en columna del 40 %, móvil en una columna con imagen al ancho del contenido.
- Interacción de imágenes: `assets/js/image-layout.js` (`8da2a5cb2f5a4664ca2bec7c25de2947d61c4bc4`) procesa figuras directas de `.text-block/.panel`; la figura de M7 §7.2.3 está dentro de un contenedor propio y no entra en el procesamiento automático, por lo que no se detecta colisión con su CSS de composición.
- Resultado: QA estático sin errores bloqueantes detectados. No equivale a validación visual ni prueba funcional en navegador.
- QA visual real escritorio/móvil sigue pendiente; no se dispone de navegador verificable en esta ejecución.
- Siguiente paso: cuando haya navegador, revisar render y legibilidad de M6–M9 en escritorio y móvil; después cerrar la fase visual. No repetir el cotejo textual M7/M8/M9 ya documentado salvo que aparezca un hallazgo concreto.


## Implementación de detalles faltantes — M7 (2026-12-26)
- `modulos/modulo7.html` se actualizó para cerrar tres detalles operativos detectados durante el cotejo:
  1. En §7.2.1 se añadió el método de comprobación de alimentación positiva constante con multímetro digital en V DC, referencia a masa verificada y repetición de la medición tras el tiempo de reposo especificado por el fabricante.
  2. En §7.2.1 se añadió referencia a M5 §5.3 (Empalmes) para realizar la derivación tipo T sin duplicar el procedimiento.
  3. En §7.2.3 se añadió la indicación de acceso al conector del interruptor de encendido con enlaces a M6 §6.4 (desmontaje) y §6.5 (precauciones), sin duplicar instrucciones de desmontaje.
- SHA del archivo actualizado: `b51a6123c696a684d4ee1f79f57cf4dee7ca44f2`.
- Respaldo temporal exclusivo de `modulo7.html`: commit `0afe6a2f3bf7a71ad8d2528e94c80412a1a8fd58`; comparación posterior confirmó que el respaldo coincidía exactamente con el archivo anterior y que el diff contenía solo los tres cambios previstos. Respaldo eliminado después de la comparación; commit de limpieza `017cc33740050709c4ffeb546626d8a398ab6031`.
- QA estático posterior: M6–M9 sin rutas locales faltantes, imágenes inexistentes, IDs duplicados, etiquetas desbalanceadas ni anclas internas rotas. Los tres destinos nuevos (M5 §5.3, M6 §§6.4–6.5) están presentes. CSS balanceado; el contenedor específico de M7 no entra en el selector automático de `image-layout.js`.
- M1–M5 no se modificaron; solo se añadieron enlaces desde M7. No se modificó `main`.
- QA visual real en navegador sigue pendiente.


## Regla editorial: iconos y autoridad del texto (2026-12-26)
- Los iconos son imágenes pequeñas reutilizadas en el manual, no figuras independientes. Respetar su uso histórico y su ubicación en el texto; no añadir pies, explicaciones de su función ni comentarios visibles al lector.
- Triángulo amarillo: nota importante. Triángulo rojo: advertencia. Mantenerlos junto al texto correspondiente.
- Check Engine y EPC representan visualmente los testigos mencionados; Lock y Unlock, los botones de cierre y apertura de seguros. Insertarlos en línea, sin superar la altura de la fila de texto.
- Conservar el texto del borrador como autoridad editorial. Corregir únicamente errores, contradicciones o fallas de lógica; no añadir autorreferencias al PDF, frases genéricas sobre normas externas, diagramas o recomendaciones del fabricante. Las referencias internas se reservan para normas o apartados ya desarrollados en el manual. No añadir explicaciones a los iconos.
