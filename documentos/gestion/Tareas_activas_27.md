# Tareas activas — continuación 27

Repositorio: infogpstech/Manual  
Rama: redesign/manual-ux-2026-11-30  
Base protegida: main (NO MODIFICAR).  
Fecha: 2026-12-03.

## MAN-IMG-HORIZONTAL-GROUPS-002 — cierre QA global de grupos de imágenes
- **Estado:** IMPLEMENTACIÓN VISUAL Y ACCESIBILIDAD PASS; revisión visual manual de grupos M1–M11 pendiente.
- Responsive run 47166943252: 67/67 PASS, 0 incidencias; navegación/teclado 115/115 PASS; GitHub Pages SUCCESS.
- Axe reportó inicialmente 10 violaciones moderadas `landmark-unique` por etiquetas ARIA repetidas en grupos de M2, M3, M4, M5 y M7. Se corrigieron con etiquetas contextuales únicas por página en `assets/js/image-layout.js` y aserción en `scripts/qa/visual-manual.cjs`. Run final 47200306280: axe-core PASS, responsive 69/69 PASS y navegación/teclado PASS.
- Pendiente: completar cotejo visual manual de todos los grupos M1–M11 y revisar los casos axe incomplete. Las pruebas automatizadas y Pages ya están en PASS.
- Respaldos previos: `image-layout.js` blob 9311e0f5d4d6156f657e3ea37c4c2851633a1423; QA previo blob 45f5ddf2a17146e09201e5cf772d89f61512d915.

## MAN-MODULE-ST907-BACKUP-001 — M11 instalación GPS de respaldo ST-907
- **Estado:** IMPLEMENTADO; QA automatizado PASS; verificación manual de visor PDF pendiente.
- Fuente canónica: `documentos/fuentes/GPS Tracker ST.docx`; PDF homónimo para cotejo visual. Extracción validada en Actions run 47132772301.
- Contenido confirmado: uso solo en vehículos financiados por CrediQ como complemento GV58LAU/GV310LAU; instalación independiente, ubicación física distinta y oculta; +12 V constante pin 86/cable rojo; GND pin 85/cable negro; no usar pin 30/verde ni pin 87a/azul; +12 V y GND desde puntos distintos; orden de trabajo con prefijo R2 en IMEI y SIM, campos Serie 1/Serie 2; pruebas con monitoreo solo ubicación.
- Límites: no hay distancia mínima, amperaje/fusible, calibre, recorrido o secuencia de desmontaje en la fuente. No inventar esos detalles. No incluir comandos AT/APN/servidor/frecuencia ni consultas internas.
- Recursos DOCX verificados en el artefacto de extracción: image2.jpeg (500×500, SHA-256 a90f2e57436920630ca3b0ddd428b21c1d7c8cd6ebc11bc5428485c14a2f7934) unidad/arnés; image3.png (1280×622, SHA-256 69a39a34853f1646026dcb09cb0dbbafc2b6a0b248ae3d3d6b1d2c69e8aae04a) orden de trabajo. Decisión final documentada: usar las páginas 1 y 2 del PDF original en vez de importar imágenes raster duplicadas; conservar enlaces directos al PDF.
- Requisito del responsable: fuente de alimentación constante, segura e independiente/alejada de GPS principal; indicar que no se instale cerca de la unidad principal sin inventar una distancia numérica.
- Implementación existente: M11, navegación/índice/búsqueda y paginación M1–M11 completados. QA responsive, navegación/teclado y axe-core PASS en run 47200306280 (69/69); Pages build 47201395343 SUCCESS en HEAD f6d02b5. La captura headless muestra los iframes PDF en blanco; los enlaces directos a las páginas 1 y 2 están presentes. Verificar visualización en navegador real/Beta antes de sustituir la vista por image2/image3. Después continuar con M12 JC371, respetando la discrepancia de ubicación pendiente de validación técnica.

## MAN-MODULE-JC371-DASHCAM-001 — M12 JC371
- **Estado:** EN ESPERA de confirmación técnica sobre discrepancia de ubicación (parte inferior central vs parte superior central detrás del retrovisor).
- No fijar una ubicación única hasta confirmar. Excluir conexiones SOS y relé remoto, no presentar OBD2 como estándar.


## MAN-M2-INTRO-SECTION-001 — reescribir la introducción técnica de M2
- **Estado:** PASS en QA automatizado (run 47200306280).
- Hallazgo: `modulos/modulo2.html`, sección 2.1 «Introducción Técnica» (líneas 28–42 en el HEAD auditado), presenta nuevamente el propósito general del manual, el perfil del aspirante y el alcance global de la capacitación. No es una copia literal de M1, pero sí repite semánticamente la función de la introducción general.
- Referencia: M1, sección inicial «Propósito del manual».
- Acción: reescribir solo M2 §2.1 para introducir específicamente el tema «Sistemas GPS», anticipando brevemente los componentes y principios de funcionamiento que se desarrollarán y su relación con la instalación e integración vehicular. Debe servir de transición a los apartados técnicos siguientes, no de segunda introducción al manual.
- Restricciones: conservar título y ubicación; no repetir propósito ni público objetivo; no adelantar pinouts, procedimientos o especificaciones sin respaldo; no modificar apartados posteriores.
- Auditoría: `documentos/gestion/Auditoria_MAN-M2-INTRO-SECTION-001.md` (commit d18ac7527233540c4bc681b13df85518bbbde044).
- Respaldo exacto: `documentos/gestion/respaldo_previo/modulo2.html.pre-MAN-M2-INTRO-SECTION-001` (commit 8ad209b5a0ca1f2f4b07b5875decb64f2b1d7613). Implementación: commit 51ccdb803de2f0e74f070c5e1f167372b5da62a0. Se sustituyeron los tres párrafos generales por una introducción temática sobre receptor satelital, comunicación móvil, plataforma, componentes y relación con la arquitectura de hardware. No se alteró el resto de la sección. QA automatizado PASS (run 47200306280, 69/69; responsive, navegación y axe-core); no modificar `main`.


## MAN-WORD-MIGRATION-002 — migración editorial por lotes
- **Estado:** EN EJECUCIÓN; prioridad principal.
- Artefacto de extracción recuperado: `fuentes-extraidas.zip`, con los siete TXT Word, TXT PDF y reporte de paridad de 1,649 bloques. El cotejo automático se usa solo para localizar candidatos; cada integración se valida manualmente.
- **Lote 1 implementado:**
  - M1 §1.4: glosario de términos operativos integrado desde Parte I. Respaldo: `documentos/gestion/respaldo_previo/modulo1.html.pre-MAN-WORD-MIGRATION-002`; implementación visible en HEAD.
  - M5, sección «Probador de línea»: se añadieron diferencias y limitaciones entre probadores digitales e incandescentes, confirmación con multímetro y precauciones para circuitos electrónicos/CAN/LIN. Fuente: Parte I, bloque de probador de línea. Respaldo: `documentos/gestion/respaldo_previo/modulo5.html.pre-MAN-WORD-MIGRATION-002` (commit baf0578e346c05f38411486f55e91cface93ae5c). Implementación: 75f2a91bd0d4c1b942bc88e96939ae9d7a7c4914.
  - M8 §8.3: ampliación sobre diagnóstico de relé con zumbido/vibración y revisión de periféricos; fuente: Parte VII, apartado 2.4 y secciones de periféricos. Respaldo: `documentos/gestion/respaldo_previo/modulo8.html.pre-MAN-WORD-MIGRATION-002` (commit 3492391665ecb8546f600e97194b0307b1f2efa7). Implementación: 165374c7976bad59e854832067c8687e463aec55.
- **QA:** run 47200306280 PASS 69/69; navegación, responsive y axe-core SUCCESS. Los fallos anteriores quedaron corregidos. Lotes 2A, 2B y 2C, además de M4 §4.2, validados; la migración editorial continúa con los siguientes bloques.
- **Siguiente:** continuar con bloques confirmados de Partes I–VII, cotejando en especial herramientas, recepción del vehículo, preinstalación, arnés/empalmes y periféricos. No copiar pinouts, valores ni procedimientos de modelo sin confirmar variante y fuente técnica.


## MAN-QA-RESPONSIVE-M3-M11-001 — corrección de aserciones Chromium
- **Estado:** COMPLETADA; QA PASS (run 47200306280).
- Auditoría: `documentos/gestion/Auditoria_MAN-QA-RESPONSIVE-M3-M11-001.md`; plan: `documentos/gestion/Plan_implementacion_MAN-QA-RESPONSIVE-M3-M11-001.md`.
- Run auditado: `47194816151`, artefacto `qa-visual-manual-97` ID `15767869034`. Hallazgos: composición `img-testigos-compactos` (228×101 móvil; 564×250 escritorio) indebidamente sujeta a altura genérica 260 px; seis pasos reales M3 frente a aserción de cinco; filtro de aborto PDF M11 que no normalizaba URL codificada.
- Corrección limitada a `scripts/qa/visual-manual.cjs`: excepción de composición compacta, conteo de seis pasos conservando siete imágenes esperadas y decodificación de URL para filtrar solo `ERR_ABORTED` del visor. Se conserva el bloqueo por HTTP >=400.
- Sin cambios en HTML productivo, CSS, assets ni contenido técnico.
- Cierre validado en run 47200306280: 69/69 PASS; no quedan fallos automatizados en la suite actual.


## MAN-WORD-MIGRATION-002 — lote 2A: preparación logística M3
- **Estado:** PASS en QA automatizado (run 47197732692).
- Auditoría: `documentos/gestion/Auditoria_MAN-WORD-MIGRATION-002-BATCH-02A.md`.
- Fuente: `Manual Borrador_parte II.docx`, apartado «Preparación logística y materiales»; blob SHA verificado en HEAD y commit de extracción: `ca4b40a7f713224b93b77fc8923445afa6a94cf0`.
- M3 §3.1.1 se amplía desde una lista condensada a una lista verificable: GPS según modelo, arnés, OT impresa/digital, herramientas limpias/operativas, consumibles, terminales de tierra, relé de cinco pines con arnés y pulsador de señal negativa SOS.
- Respaldo exacto previo de `modulos/modulo3.html`: blob no versionado `b5ca13a6aeabb855b3dc97d49d4b828f883c3d5e`.
- Sin nuevos pinouts, valores, calibres ni procedimientos de conexión. Pendiente diff/Code Review y Actions; no cerrar hasta PASS.


## MAN-BETA-TESTS-M11-001 — cobertura de Beta para módulo ST-907
- **Estado:** lista actualizada; validación manual desplegada pendiente.
- Se amplía cobertura escritorio de M1–M10 a M1–M11 y se incorporan pruebas de las vistas PDF fuente enlazadas desde M11.
- Auditoría/plan: `Auditoria_MAN-BETA-TESTS-M11-001.md` y `Plan_MAN-BETA-TESTS-M11-001.md`.
- Respaldo exacto: blob no versionado `f6560e1978748031d5b281462180d6c62a2cab0d`.


### MAN-QA-RESPONSIVE-M3-M11-001 — segunda corrección del filtro PDF
- Run `47196707030`, artefacto `qa-visual-manual-99` ID `15770507675`: las dos aserciones M3 ya pasan; quedan dos fallos M11 por listeners adicionales de `requestfailed` en pruebas por página (módulos y presentaciones) que no aplicaban el filtro PDF.
- Causa identificada en `scripts/qa/visual-manual.cjs`: listeners adicionales alrededor de líneas 86 y 172.
- Respaldo previo: blob no versionado `85c81927a0aa2598aca749bedaa725e123aee81c`. Se aplica el mismo filtro decodificado a ambos listeners; respuestas HTTP >=400 siguen bloqueando.
- Estado: corrección implementada; nuevo Actions pendiente. No cerrar hasta 69/69 PASS.


## MAN-WORD-MIGRATION-002 — lote 2B: conservación de filamentos en M5
- **Estado:** PASS en QA automatizado (run 47197732692).
- Auditoría: `documentos/gestion/Auditoria_MAN-WORD-MIGRATION-002-BATCH-02B.md`; plan: `documentos/gestion/Plan_MAN-WORD-MIGRATION-002-BATCH-02B.md`.
- Fuente: `Manual Borrador_parte II.docx`, apartado «Pela cable o desguarnizador»; SHA verificado `ca4b40a7f713224b93b77fc8923445afa6a94cf0`.
- Hallazgo: M5 ya exige comprobar que los filamentos no estén dañados, pero no expresa el criterio fuente de conservar la mayor cantidad posible, especialmente en líneas de alimentación y tierra.
- Acción delimitada: añadir una sola frase en «Uso correcto» de Pelacables. Sin calibres, valores ni procedimientos nuevos.
- Respaldo exacto previo de `modulos/modulo5.html`: blob no versionado `39bad30c222eb50c0d88bf0ac4eb93311733e5bf`.
- Implementación: se agrega una sola viñeta de conservación de filamentos, sin otros cambios en M5. QA responsive, navegación y axe pendientes.


## MAN-WORD-MIGRATION-002 — lote 2C: protección de líneas al cortar
- **Estado:** PASS en QA automatizado (run 47198210320 y revalidación 47200306280).
- Auditoría: `Auditoria_MAN-WORD-MIGRATION-002-BATCH-02C.md`.
- Fuente: Parte II Word, SHA `ca4b40a7f713224b93b77fc8923445afa6a94cf0`.
- M5 «Navaja o cúter»: una viñeta nueva para evitar daños a líneas CAN, fibra óptica y cables coaxiales al cortar recubrimientos.
- Respaldo M5: blob no versionado `bcdc94bfa4cc3b16a44b3e4d23cceb333d5ea9e6`.
- Sin procedimientos de intervención ni reparación. Pendiente Actions.


### Resultados QA consolidados — run 47197732692
- Commit probado: `3e2fa1c61e569ff0aa41f45f38cd22d8afa1f7f1`.
- Responsive Chromium: PASS, 69/69 ejecuciones, cero incidencias.
- Navegación/teclado: PASS.
- Axe-core WCAG: PASS.
- Incluye lote 2A (preparación logística M3) y lote 2B (criterio de conservación de filamentos en M5).
- El lote 2C (protección de CAN/fibra/coax al cortar) se incorporó después del commit probado; permanece pendiente de su propio Actions.


### Ajuste editorial M3 §3.1.1 — eliminar repetición
- En la inspección de capturas del run 47197732692 se detectó que el párrafo introductorio «Para asegurar una instalación eficiente…» repetía el contenido de la nueva instrucción logística. Se elimina ese párrafo; permanece la instrucción explícita y la lista completa.
- Respaldo exacto M3: blob no versionado `57c6994767ab34c70249bc9bc9a810df01a206a6`. QA pendiente.


## MAN-IMG-GROUPS-AUDIT-003 — auditoría de grupos de imágenes
- **Estado:** fase automatizada PASS; revisión visual manual M1–M11 pendiente.
- Auditoría: `Auditoria_MAN-IMG-GROUPS-AUDIT-003.md`; plan: `Plan_MAN-IMG-GROUPS-AUDIT-003.md`.
- Evidencia: run 47197732692, artefacto qa-visual-manual-102 (69/69 PASS); run 47198210320, artefacto qa-visual-manual-103 (69/69 PASS).
- M3 Check Engine/EPC: composición sin scroll horizontal, con dimensiones responsive y sin overflow del documento. Grupos de imágenes con nombres accesibles e indicaciones de scroll.
- Pendiente cotejo visual y semántico de todos los grupos M1–M11. No cerrar con QA automatizado únicamente.


## Resultados de cierre QA — 2026-12-03
- Run `47198693799`, commit probado `59306d848f2e5948bdc85d90cb12872e78d68d5e`: 69/69 PASS; responsive, navegación/teclado y axe-core SUCCESS.
- Incluye lote 2C M5 (precaución CAN/fibra/coax) y limpieza editorial M3 §3.1.1 (eliminación de párrafo repetido). Ambos cambios quedan validados.
- Run `47198210320`, commit `35be35b093e14002f5b216427f91f7a4fced0db3`: 69/69 PASS para lote 2C.
- Lotes 2A, 2B y 2C están integrados y validados; no quedan fallos automatizados del QA visual actual.
- MAN-IMG-GROUPS-AUDIT-003: fase automatizada PASS; revisión visual manual de grupos M1–M11 sigue pendiente.
- MAN-BETA-TESTS-M11-001: lista actualizada; pruebas manuales en entorno desplegado pendientes.


## MAN-M4-SPLICE-STRUCTURE-001 — estructurar empalmes y encintado
- **Estado:** PASS en QA automatizado (run 47200306280).
- Auditoría: `Auditoria_MAN-M4-SPLICE-STRUCTURE-001.md`.
- Fuente Parte IV Word verificada: SHA `8cd3a2a4a845585b8d93b209df58bc72fbb9642e`.
- M4 §4.2 reestructurada con encabezados, párrafos y listas semánticas; se explicita el uso del Wester Short para extender el arnés y conectar el pulsador SOS.
- La medida no respaldada de 4–5 cm se sustituye por «longitud necesaria», conforme al criterio de Parte II. Los detalles de empalme T por calibres quedan pendientes de validación técnica.
- Respaldo exacto M4: blob no versionado `8ed35429ea3e878400b683fe657165f18cad95bb`. QA pendiente.


### MAN-M4-SPLICE-STRUCTURE-001 — preservación de detalles de encintado
- Revisión de Code Review detectó dos detalles de Parte IV que debían conservarse en la reestructuración: corte mecánico sin dejar espacio y cobertura de la unión junto con la guarda de goma.
- Se incorporan ambos detalles sin cambiar el procedimiento base. Respaldo exacto previo de M4: blob no versionado `01e5f6ff752aa1c03e991580e667330981f24a70`. QA pendiente.


### MAN-M4-SPLICE-STRUCTURE-001 — pulido editorial
- Se eliminaron las referencias metadiscursivas «Según la fuente de capacitación» y «La fuente describe» de las instrucciones visibles al técnico; el contenido operativo permanece igual.
- Respaldo exacto previo M4: blob no versionado `fd388d36ac641f79c302f8512add3597e28eb96b`. QA pendiente.


## MAN-M4-TERMINALES-REVIEW-001 — auditoría de terminales remachables
- **Estado:** AUDITADA; validación técnica pendiente. No modificar ni replicar las instrucciones ambiguas hasta resolver su vigencia.
- Auditoría/plan: `Auditoria_MAN-M4-TERMINALES-REVIEW-001.md`, `Plan_MAN-M4-TERMINALES-REVIEW-001.md`.
- Contenido general de selección/crimpado y terminales de anillo/horquilla está presente; requiere estructura semántica.
- Se bloquea la publicación del pinout blanco/café 85/30, expansión de terminal con probador de línea y modificación de terminal redonda hasta validación técnica específica.


## Cierre de QA — M4 4.2 y lotes previos (2026-12-03)
- Run `47200306280`, commit probado `a3f3591cca19d9e1290b4e145aa474d1b1059685`: responsive, navegación/teclado y axe-core SUCCESS; artefacto `qa-visual-manual-107` PASS 69/69.
- Valida M4 §4.2 estructurada, texto editorial final, Wester Short, T-splice general y encintado.
- Valida también M3 checklist depurado, M5 lotes 2B/2C y la corrección de listeners PDF M11.
- M2 introducción técnica, M3 lotes 2A y 2C, M5 lotes 2B/2C y M4 §4.2 quedan PASS.
- Pendientes principales: revisión visual manual de grupos M1–M11; validación técnica de detalles M4 §4.3; pruebas manuales Beta M11; migración de siguientes bloques fuente.


### Evidencia visual M11 y decisión de medios
- Los archivos originales image2.jpeg e image3.png se recuperaron del artefacto `fuentes-extraidas` y sus SHA-256 coinciden con la auditoría de fuentes.
- Se mantiene la decisión de no duplicar las imágenes raster porque el PDF original ya contiene las mismas vistas y los enlaces directos están presentes.
- Las capturas headless muestran los iframes vacíos; esto no demuestra que el visor falle en navegador real. Verificación manual de renderizado PDF en Pages/Beta pendiente.


### Reconciliación de estados — QA final
- MAN-IMG-HORIZONTAL-GROUPS-002: axe-core PASS y responsive 69/69 en run 47200306280; revisión visual manual de todos los grupos M1–M11 sigue pendiente.
- MAN-M2-INTRO-SECTION-001: PASS en run 47200306280.
- MAN-WORD-MIGRATION-002: lotes 2A, 2B y 2C PASS; M4 §4.2 PASS; migración continúa con los siguientes bloques.


## MAN-WORD-MIGRATION-002 — auditoría de Partes V–VI (métodos de apagado)
- **Estado:** AUDITADAS; contenido específico bloqueado para migración general.
- Auditoría/plan: `Auditoria_MAN-WORD-MIGRATION-002-PARTES-V-VI.md`, `Plan_MAN-WORD-MIGRATION-002-PARTES-V-VI.md`.
- M7 §7.5 ya contiene los criterios generales de seguridad y detención. No importar pasos de corte de bomba, Push Start, señal positiva/negativa, relay o CDI como procedimientos universales.
- Los ejemplos por modelo (p. ej. ZNA Rich 6/Rich 7) requieren diagrama, año, variante y validación técnica antes de publicación.
- No se modificó contenido productivo en esta auditoría.


## MAN-WORD-MIGRATION-002 — lote 2D: desarmadores y clips de presión
- **Estado:** implementado; QA pendiente.
- Auditoría: `Auditoria_MAN-WORD-MIGRATION-002-BATCH-02D.md`.
- M5 §5.1 aclara que los desarmadores planos se usan solo cuando el diseño lo permite y que los clips de presión deben liberarse con herramientas plásticas; se actualiza la identificación de clips ocultos.
- Respaldo exacto M5: blob no versionado `f420377cf4962b0d22358b8f4df87c23e12fad28`.
