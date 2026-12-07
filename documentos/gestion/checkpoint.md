# Checkpoint de continuidad — Manual

## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-SOURCE-REPO-AVAILABLE (2026-12-07)
- El árbol Git recursivo confirma los originales: `documentos/Manual Borrador.pdf` y `documentos/fuentes/Manual Borrador.pdf` (13,957,866 bytes; blob 2fb4f9e24421a53108803d5e1a4c140c560a8def); Word Parte I `documentos/fuentes/Manual Borrador_parte I.docx` (2,213,477 bytes; blob 49f85292df0ae2eabe6e7ec538f9025ef462ce84).
- La anotación anterior de búsqueda sin resultados en Library solo aplica a esa biblioteca, no al repositorio. La limitación es descargar/renderizar los binarios desde la conexión actual, no la ausencia de fuentes.
- Continúa pendiente render PDF pp.5–8 y páginas Word Parte I párrs.109–182. Buscar alternativa local/automatizada sin pedir intervención y sin modificar fuentes/manual.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-ICONOGRAPHY-EDITORIAL-RULES (2026-12-07)

- Se aclaró que «Imágenes para referencia visual» y rótulos equivalentes no deben aparecer en el manual web: todas las imágenes del repositorio son referencias visuales por su naturaleza. Se deben localizar y registrar; retirar esos rótulos solo en una fase de corrección autorizada. No retirar imágenes ni pies técnicos.
- Criterio de triángulos: amarillo = nota importante que requiere atención; rojo = advertencia cuyo incumplimiento puede causar daño al sistema eléctrico del vehículo. `warning_icon.png` fue verificado visualmente como amarillo; `warning_icon1.png` es el segundo recurso, asignado a la categoría roja por indicación del responsable.
- Se identificaron iconos independientes: `assets/images/m7_sleep_mode_locks.png` (Lock) y `assets/images/m7_sleep_mode_unlocks.png` (Unlock). Cada uno debe utilizarse para su función y revisarse en contexto, tamaño, proporción y alineación.
- QA-VIS-032 debe reevaluarse con la clasificación semántica nueva; no se cambia el manual durante la auditoría.
- Se actualizaron Normas, auditoría única, tareas y plan. Sin cambios a HTML/CSS/JS/assets ni documentos fuente. M1 continúa abierto; M2 bloqueado hasta cerrar M1.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-QA-VIS-036 (2026-12-07)

- Recorrido estático de M1–M12: no aparece el rótulo literal «Imágenes para referencia visual». Se registraron pies descriptivos M4/M7 y un intro de grupo M7 para evaluar si la frase genérica puede retirarse sin perder información técnica.
- Triángulo amarillo encontrado en M1/M3; triángulo rojo en M2–M9. Se debe clasificar cada aviso según si ignorarlo puede causar daño al sistema eléctrico, sin basarse solo en el rótulo «importante»/«precaución».
- M7 usa m7_sleep_mode_locks.png con cierre remoto (línea 239) y m7_sleep_mode_unlocks.png con apertura (línea 343). La figura compuesta m7_bloqueo_seguros_iconos.png no reemplaza los dos iconos independientes.
- QA-VIS-032 queda pendiente de clasificación contextual. Sin cambios al manual. M1 abierto; M2 bloqueado.

 
## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002 — PRIORIDAD DE COTEJO VISUAL Y RENDER M1 (2026-12-07)

- Norma prioritaria: comparación lado a lado de PDF/Word renderizados frente al manual web renderizado, para comprobar contenido y fidelidad gráfica. HTML, CSS y texto extraído no reemplazan evidencia visual.
- Se resolvió el bloqueo de acceso binario creando una herramienta auxiliar en la rama de trabajo: `.github/workflows/qa-source-visual-m1.yml`. GitHub Actions tiene acceso al PDF y DOCX fuente; el flujo convierte Word a PDF con LibreOffice y renderiza mediante PyMuPDF.
- PDF objetivo: páginas 5–8. Word objetivo: páginas que contengan párrafos 109–182 de `Manual Borrador_parte I.docx`. El artefacto `qa-source-render-m1` debe incluir PNG/TXT y `word-page-paragraph-map.txt`.
- Ejecución #47890510692 en curso al crear este checkpoint. Próximo paso obligatorio: consultar estado, descargar artefacto, inspeccionar renders, comparar con capturas web desktop/móvil y registrar hallazgos en la auditoría única.
- Procedimiento reusable: abrir Actions → workflow «QA visual de fuentes — M1» → ejecución/artefacto `qa-source-render-m1`; o modificar el workflow/fuentes en la rama de trabajo para activar push. Mantener M1 abierto hasta evidencia comparativa. No iniciar M2.
- No se cambió HTML/CSS/JS/assets ni documentos fuente; solo se agregó herramienta auxiliar QA y se actualiza gestión documental. `main` permanece protegida.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-RENDER-DIAG-038 (2026-12-07)
- HEAD verificado al iniciar: c63ba8b5e5bdbde0634d2d79164ba23f4cac00a6, rama `redesign/manual-ux-2026-11-30`; `main` intacta.
- Se consultó run 47890510692/job 146879157604: FAILURE. Checkout e instalación completados; el render falló al abrir DOCX con python-docx por `BadZipFile: Bad CRC-32 for file 'word/media/image5.png'`. No se publicó artefacto (0 artifacts).
- El commit c63ba8b ya contiene la solución: extraer solo `word/document.xml` mediante zipfile/lxml, evitando validar medios corruptos que no son necesarios para extraer párrafos. Ese commit no disparó el workflow porque el filtro push no incluía archivos de gestión.
- Se amplía el filtro push con `documentos/gestion/checkpoint.md`; este commit de checkpoint debe iniciar una ejecución con el código corregido. Reutilizar el workflow `.github/workflows/qa-source-visual-m1.yml`, revisar el artefacto `qa-source-render-m1` y el mapa `word-page-paragraph-map.txt`.
- Pendiente inmediato: comprobar nuevo run y artefacto; comparar renders PDF pp.5–8 y Word párrs.109–182 contra capturas Chromium M1 desktop/móvil; registrar hallazgos en la auditoría única. Sin evidencia de fuente renderizada no hay PASS.
- Sin cambios a HTML/CSS/JS/assets ni documentos fuente; M1 abierto, M2 bloqueado.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-RENDER-TRIGGER-039 (2026-12-07)
- Commit documental anterior: faa58c54a2d9f90d82f808177b4bf466d4f557dc. El workflow no apareció entre las ejecuciones asociadas a ese SHA; solo se observó Pages build. Se inspecciona el disparador en un commit separado para asegurar que GitHub registre la actualización del workflow.
- Se conserva el filtro de checkpoint y se añade revisión identificable del workflow. El código de extracción XML directa de HEAD c63ba8b permanece vigente.
- Próximo: consultar Actions para este nuevo SHA; si no se inicia automáticamente, la conexión disponible no ofrece dispatch manual. M1 abierto; M2 bloqueado.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-VISUAL-SOURCE-039 (2026-12-07)
- HEAD anterior: f3a6920d2cc9158335c2fc83e543c557f7ac0ab9; rama de trabajo exclusiva. `main` permanece sin cambios.
- Se resolvió el bloqueo del render Word: run 47893102337/job 146888333452 SUCCESS. Artifact 16091319603 `qa-source-render-m1` (1.8 MB; SHA-256 51eb151d13f95cc2142e2d67251d44f91c37b290a204711dc0081a7c5959f833). Procedimiento: checkout de rama → LibreOffice headless DOCX→PDF → PyMuPDF PDF pp.5–8 a 2× y Word páginas que contienen párrafos 109–182 a 1.8× → mapa `word-page-paragraph-map.txt`.
- Causa resuelta de run anterior: python-docx validaba medios DOCX y fallaba por CRC en `word/media/image5.png`. La versión actual lee solo `word/document.xml` con zipfile/lxml, evitando recorrer medios. El nuevo run confirma la corrección.
- Se inspeccionaron visualmente renders PDF pp.5–8, Word Parte I páginas 6–9 y capturas web M1 desktop 1440 y móvil 390. QA-VIS-039 documenta el cotejo. En ese tramo no hay figuras didácticas fuente; el texto principal está presente; se confirman visualmente las diferencias editoriales ya registradas en QA-VIS-002/003/004/034. M1 sigue abierto.
- Siguiente etapa obligatoria: M1 1.2.1–1.2.10. Renderizar PDF pp.32–33 y DOCX Parte III párrs.53–64,106–107,204–217,241–259; Parte VI 108–170; Parte VII 159–163,209–210,825–877,1072–1075,1222–1230,1266–1291. Comparar con web 1.2 a escritorio/móvil; no pasar a M2.
- Sin modificaciones productivas ni a documentos fuente. Herramientas auxiliares QA únicamente en rama de trabajo.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-RENDER-MERGE-040 (2026-12-07)
- El workflow auxiliar separado para M1 1.2 no generó ejecución en el push de prueba; solo se inició Pages. Para evitar depender de un workflow recién agregado, se integra el job de render eléctrico como segundo job del workflow ya registrado y ejecutado `.github/workflows/qa-source-visual-m1.yml`.
- Se amplían sus filtros a las fuentes Word Partes III, VI y VII. El nuevo job renderiza PDF pp.32–33 y fragmentos DOCX de los rangos registrados en QA-VIS-039. Se corrigen escapes del script para normalización de texto y saltos de línea.
- Se retira el workflow separado no ejecutado. El próximo push de checkpoint debe activar ambos jobs en el workflow conocido. M1 sigue abierto; M2 bloqueado.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-ELECTRICAL-RENDERS-040 (2026-12-07)
- Commit de inicio del render eléctrico: 5aa247dde0583414a8e7444a0aacf1baa24596ea. Run 47894752310 SUCCESS; jobs 146894171973 (M1 1.2) y 146894172768 (Parte I, repetido), artifact 16094590575 `qa-source-render-m1-electrical` (22,143,437 bytes; SHA-256 4fc10783d9a6b6ce4709a3078c55235f0e5856242f3adbb9b87388d27de597d9).
- Render: PDF pp.32–33; Parte III páginas 3,4,6,12,13,16,17; Parte VI pp.5–8; Parte VII pp.8,9,33,34,35,37,47,50,51,56,57,58. Mapas por párrafo y PNG/TXT en artifact. El flujo combinado ya funciona.
- Se inspeccionaron las páginas renderizadas y capturas web M1 1440/390. QA-VIS-040 documenta clasificación de figuras: baterías de PDF p.33/Parte III p.4 están en preinstalación; imágenes de arnés/empalmes/ignición/fusibles/relés/alternador corresponden a procedimientos/diagnóstico. No se deben copiar a M1 fundamentos solo por similitud temática.
- Confirmada la compresión móvil de tabla 1.2.10 (QA-VIS-033) y observación de glosario móvil. M1 abierto por tablas, avisos y navegación/interacción. M2 bloqueado.
- No se modificó el manual productivo ni las fuentes. Herramientas auxiliares QA únicamente.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-TRIGGER-CLEANUP-041 (2026-12-07)
- Tras validar los renders de M1 Parte I y 1.2, se retiran del filtro push los disparadores por cambios en checkpoint y en el propio workflow. Mantener únicamente los cuatro archivos fuente PDF/DOCX relevantes (Manual Borrador.pdf y Partes I/III/VI/VII) para evitar repetir renders por commits documentales.
- El flujo conserva `workflow_dispatch` para ejecuciones manuales desde GitHub Actions. Los cambios de normas, auditoría, tareas o checkpoint ya no lanzan automáticamente renderizaciones costosas.
- Resultado de la última ejecución de render: run 47894752310 SUCCESS, ambos jobs y artefactos publicados. M1 abierto; M2 bloqueado.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-REPO-STATE-042 (2026-12-07)
- Verificación final de ramas por GitHub API: rama de trabajo HEAD 6f663e3753f88c700d8604d3a40f6f6f4aa3742b; `main` HEAD 9371492ebe968f9b4f6913d1d6f5e319c5e063e9, sin cambios realizados. La API informa `protected=false` tanto para la rama de trabajo como para `main`; aunque la instrucción del responsable es tratar `main` como protegida y no modificarla, la protección técnica no aparece activada en GitHub. No cambiar configuración sin autorización.
- El repositorio no contiene `README.md` en la raíz; el documento existente es `README.txt`, que se consultó para arquitectura y checklist.
- Estado de los renders: run 47893102337 SUCCESS (PDF pp.5–8/Word Parte I); run 47894752310 SUCCESS (PDF pp.32–33/Word Partes III/VI/VII). QA-VIS-039 y QA-VIS-040 registrados. M1 abierto; M2 bloqueado.


## MAN-CP-MAN-DEV-BLOCKER-LOG-001-043 (2026-12-07)
- Se crea documentos/gestion/Registro_bloqueos_y_metodos_resolucion.md con procedimiento acumulativo e incidentes BLK-001 a BLK-004.
- BLK-001 CRC DOCX: RESUELTO con extracción directa de word/document.xml mediante zipfile/lxml + LibreOffice/PyMuPDF; run 47893102337 SUCCESS.
- BLK-002 workflow eléctrico sin ejecución: RESUELTO integrando el job al workflow M1 conocido; run 47894752310 SUCCESS.
- BLK-003 README.md ausente: RESUELTO para lectura usando README.txt.
- BLK-004 API informa protected=false en main y rama de trabajo: PARCIAL; main permanece intacta, no se cambia configuración sin autorización.
- Se agrega regla de continuidad en Normas_repositorio.md. NORMAS_DESARROLLO.md no se modifica por prohibición expresa.
- Continuación M1: inspección de modulos/modulo1.html identifica dos avisos con warning_icon.png amarillo; QA-VIS-041 registra clasificación contextual pendiente. No hay cambios productivos.
- Próximo: cerrar clasificación de avisos, responsive de tablas, navegación/acordeones y QA-VIS-024/025. M1 abierto; M2 bloqueado.


## MAN-CP-MAN-DEV-BLOCKER-LOG-001-M1-CONTINUITY-044 (2026-12-07)
- Registro de bloqueos y norma de continuidad creados en commit 9ee632db21294600ec7917e0915db815a4f68bc5.
- Se documentan BLK-001 a BLK-004 y la regla de diagnosticar, cambiar método y continuar tareas independientes sin simular resultados.
- Continuación M1: inspección de modulo1.html líneas 235–243 y 302–305; QA-VIS-041 separa el cuestionamiento Add-a-Fuse de la nota de ubicación. Sin cambios productivos.
- Siguiente: revisión de avisos, responsive, acordeones/navegación y QA-VIS-024/025. M1 abierto; M2 bloqueado.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-QA-VIS-041-045 (2026-12-07)
- Se agregó QA-VIS-041 al informe único: ambos avisos de M1 1.2 usan triángulo amarillo; «REGLA DE FUSIBLES» queda vinculado a QA-VIS-024 y la nota de ubicación requiere clasificación por consecuencia, no por el rótulo «Importante».
- Evidencia: modulos/modulo1.html líneas 235–243 y 302–305; capturas web M1 desktop 1440 y móvil 390 ya inspeccionadas en el bloque QA-VIS-040.
- No se cambió HTML, CSS, JS ni assets. Próximo: resolver clasificación contextual con evidencia técnica, revisar responsive/interacción de tablas, acordeones y panel lateral; M1 abierto, M2 bloqueado.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-BETA-CHECKS-046 (2026-12-07)
- Se amplía Pruebas_Beta_Manual.md con cinco controles específicos de M1: tabla 1.2.10, glosario 1.4, cuatro acordeones, enlaces profundos/retorno, sincronización de panel al scroll y clasificación de triángulos.
- Revisión estática adicional: main.js inicializa aria-expanded/aria-controls y contiene apertura progresiva del siguiente acordeón; navigation.js gestiona hash/popstate, apertura del panel por enlaces, menú móvil, Escape y ciclo de foco. La prueba real de interacción y scroll sigue pendiente, no se declara aprobada.
- CSS de M1: .table-scroll--wide aplica min-width:520px, pero la tabla 1.2.10 usa solo .table-scroll; el problema responsive está registrado en QA-VIS-033. No se modifica código durante auditoría.
- Siguiente: validar semántica de avisos, QA-VIS-024/025 y comportamiento en navegador/Beta cuando se disponga de entorno. M1 abierto; M2 bloqueado.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-PLAN-UPDATE-047 (2026-12-07)
- Se actualiza el plan de auditoría para incluir el registro de bloqueos y QA-VIS-041. La prueba Beta M1 ahora incluye tabla 1.2.10, glosario, cuatro acordeones, navegación por hash/scroll y clasificación de triángulos.
- HEAD registrado tras commits de esta continuidad: 5b04408bb064dcb4b97f681cff0c5940aa3e9383. Los commits anteriores incluyen 9ee632db (documento de bloqueos/norma), 91cbf8de (tarea transversal) y 9bb5f1f4 (QA-VIS-041).
- No se modificó manual productivo ni fuentes. M1 abierto; M2 bloqueado.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-RENDERS-CONTINUITY-048 (2026-12-07)
- Se descargó y abrió el artefacto GitHub Actions 16094590575 qa-source-render-m1-electrical (run 47894752310; SHA-256 4fc10783d9a6b6ce4709a3078c55235f0e5856242f3adbb9b87388d27de597d9). ZIP de 22,143,437 bytes; herramientas de inspección local unzip y visor de imágenes.
- Se inspeccionaron los renders fuente: PDF p.33 (1224×1584) y Word Parte III p.4 (1024×1448) contienen las mismas cuatro figuras de baterías, en orden diagramas serie/paralelo y luego fotografías serie/paralelo. Están bajo «Verificación del Sistema de Baterías» dentro de preinstalación; no corresponden a M1 fundamentos 1.2.4. QA-VIS-042 registra el cotejo y remite verificación de destino a M3.
- Se inspeccionó Word Parte VII p.56: encabezado 2.5.7 y desarrollo de diagnóstico de alternador/carga, lista de causas y comienzo de medición de tensión. El PDF pp.32–33 no presenta ese desarrollo. M1 1.2.5 es una introducción que remite diagnóstico al módulo correspondiente; QA-VIS-043 mantiene pendiente la prevalencia de versiones y cotejo del módulo de destino.
- QA-VIS-044: aviso «Importante: la ubicación no es universal» clasificado como advertencia roja según la norma por el riesgo de dañar circuitos al intervenir sin confirmar el diagrama; actualmente usa warning_icon.png amarillo. El aviso «Use siempre Add-a-Fuse» no se clasifica hasta validar técnicamente alcance y consecuencias. Sin cambios productivos.
- Evidencia web de M1 usada: capturas Chromium del run 47858867300 (1440/390), previamente registradas en QA-VIS-040; no se generó nueva captura de navegador en esta continuación.
- Siguiente: revisar visualmente M3 para el destino de las figuras de batería y el módulo de diagnóstico para alternador; cerrar QA-VIS-024/025, QA-VIS-033/034 y pruebas funcionales de M1. M1 abierto; M2 bloqueado.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-NAV-AUTOMATION-049 (2026-12-07)
- Descargado y examinado artefacto 16076068382 qa-navigation-manual-303.zip del run 47858867300 (commit de prueba 77d4caf380e859a52d523e4957a4957d87caf1c9).
- report.md: PASS, 230/230 comprobaciones. Para M1 confirma deep link HTTP 200, hash conservado, acordeón destino expandido, ubicación activa, retorno al índice, Enter/Espacio, autoavance al final del panel, no avance por clic/scroll ascendente, no cascada y conservación de foco/hash.
- QA-VIS-045 registra la evidencia. QA-VIS-001 sigue abierto porque no se verificó sincronización del panel lateral con scroll manual. La apertura/cierre de los cuatro acordeones de M1 y la revisión visual responsive siguen pendientes.
- Se actualizó Pruebas_Beta_Manual.md separando checks automatizados aprobados de verificaciones manuales restantes. No se modificó código ni recursos.
- M1 abierto; M2 bloqueado.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-RESPONSIVE-REPORT-050 (2026-12-07)
- Descargado el artifact 16077667877 qa-visual-manual-303.zip del run 47858867300/job 146767196119. SHA-256 ZIP 0ff8c5cc76b70197696fa9caf73f37dd6cb2cab82a7a6e2bd79bd440fc388894.
- Reporte: Chromium/Playwright, 149 ejecuciones, FAIL, 34 incidencias; cero errores de consola. En las 96 páginas productivas M1–M12: HTTP 200, sin overflow global, imágenes rotas ni alt ausente según métricas generales.
- M1: ocho viewports (320/360/390/430/768/850/1024/1440) sin overflow global, imágenes rotas, alt ausente ni JS. Dos triángulos de 34×34. Tabla 1.2.10 a 320 px: 238 px de ancho; a 390 px: 308 px; no tiene scroll interno en ninguno de los dos casos. La captura 390 confirma palabras fragmentadas y filas altas; el mensaje «Desliza horizontalmente» aparece sin scroll real. QA-VIS-033 confirmado.
- QA-VIS-046 registra 34 señales en M4/M7/M11, aún sin clasificar como defectos: M4 dos imágenes de 127/161 px frente a expectativa fija 260; M7 imágenes con alturas naturales diversas, dos grupos con 11 px de diferencia vertical y seis iframes frente a cuatro esperados; M11 muestra tres figuras ST-907 cargadas mientras el script espera dos. Se exige cotejo de fuentes antes de aceptar o descartar.
- M1 sigue abierto por QA-VIS-001/002/003/004/024/025/029/033/034, clasificación de Add-a-Fuse, validación documental, responsive y pruebas manuales restantes. M2 bloqueado. Sin cambios productivos.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-CHECKPOINT-051 (2026-12-07)
- Último commit documental previo: b7c74a218629fb6338cbe0e642f2a96af2d7e421.
- Se consolidan QA-VIS-042 a QA-VIS-046 y la actualización de QA-VIS-033 en el informe único. El artefacto fuente M1 eléctrico fue descargado e inspeccionado; se confirmaron visualmente las figuras PDF p.33 ↔ Word Parte III p.4 y el desarrollo Word Parte VII p.56.
- QA-VIS-044: aviso de ubicación no universal debe usar triángulo rojo en la futura fase autorizada; el aviso Add-a-Fuse permanece sin clasificación hasta validación técnica.
- QA-VIS-045: navegación M1 automatizada PASS 230/230; scroll manual del panel lateral y revisión manual de cuatro acordeones siguen pendientes.
- QA-VIS-046: QA responsive FAIL con 34 señales, concentradas en M4/M7/M11. M1 no tiene fallos de carga, overflow global, alt ausente ni errores JS en 8 viewports; QA-VIS-033 sí permanece confirmado por compresión visual de tabla 1.2.10 y mensaje de scroll sin scroll interno.
- No se modificaron HTML, CSS, JS, recursos ni fuentes. M1 sigue abierto; M2 bloqueado por secuencia de auditoría.
- Próximo: cerrar los pendientes M1 QA-VIS-001/002/003/004/024/025/029/033/034 y completar Beta manual. Reutilizar artefactos y procedimientos ya registrados; no repetir extracción/renderizado.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-AXE-ACCESSIBILITY-052 (2026-12-07)
- Descargado y revisado artefacto 16077167032 qa-accessibility-manual-303.zip, run 47858867300/job 146767195828.
- axe-core/Chromium: M1 a 390 y 1366 px, HTTP 200, cero violaciones (críticas, serias, moderadas o menores) y cero incomplete. QA-VIS-047 registrado como PASS automatizado.
- El job general quedó REVIEW por 4 violaciones moderadas en M6/M12 y nodos incomplete en otras páginas; no son hallazgos de M1. La revisión manual de lector de pantalla/teclado/contenido alternativo sigue pendiente.
- M1 abierto por QA-VIS-001/002/003/004/024/025/029/033/034, clasificación de Add-a-Fuse y Beta manual. Sin cambios productivos.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-CHECKPOINT-053 (2026-12-07)
- Commit documental anterior: cc88b544a2322f9c9f631095ab924dee4204fd3c.
- QA-VIS-047: M1 obtuvo PASS de axe-core en 390 y 1366 px, sin violaciones ni nodos incomplete. La revisión manual de accesibilidad sigue pendiente.
- QA-VIS-045: navegación automatizada 230/230 PASS; no acredita scroll manual del panel lateral ni prueba individual de los cuatro acordeones.
- QA-VIS-046: el QA responsive general falla por 34 señales de M4/M7/M11; M1 no reporta fallos generales de carga/overflow/alt/JS en ocho viewports. QA-VIS-033 sigue confirmado por compresión de tabla 1.2.10 y aviso de scroll sin overflow interno.
- M1 sigue abierto; no iniciar M2. Próxima prioridad M1: revisión manual de navegación/scroll y cierre de las validaciones QA-VIS-001/002/003/004/024/025/029/033/034. Sin cambios productivos.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-SKILLS-GLOSSARY-VISUAL-054 (2026-12-07)
- Se reutilizaron los artefactos qa-source-render-m1.zip y qa-visual-manual-m1.zip; se inspeccionaron directamente renders PDF pp.7–8, Word Parte I pp.8–9 y capturas web M1 390/1440 px.
- QA-VIS-048: 1.3 mantiene siete competencias y orden general; la web añade introducción/cierre y condensa detalles ya registrados en QA-VIS-002. 1.4 transforma doce definiciones numeradas fuente en tabla de dos columnas y agrega términos complementarios; se confirman diferencias QA-VIS-003. En móvil la tabla es alta/estrecha, sin recorte lateral observado.
- No se identifican figuras fuente omitidas en las páginas cotejadas. No se modificó código, contenido ni recursos.
- M1 permanece abierto por QA-VIS-001/002/003/004/024/025/029/033/034, avisos, validaciones técnicas y pruebas manuales. M2 bloqueado.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-PRESABERES-VISUAL-055 (2026-12-07)
- Se inspeccionaron renders PDF p.6 y Word Parte I p.7, comparándolos con capturas Chromium web M1 390/1440 px.
- QA-VIS-049: los cuatro apartados fuente 1.1.1–1.1.4 mantienen orden general en web. En 1.1.2 la fuente presenta dos viñetas («Triangulación» y «Sincronización de Tiempo»); la web amplía a tres bloques, sustituye el término por «Trilateración y cálculo de posición» y no explicita altitud en la frase de coordenadas. No hay figuras fuente omitidas en esa página.
- QA-VIS-004 sigue pendiente de validación técnica; no se modificó contenido ni código.
- M1 abierto; M2 bloqueado por secuencia.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-CHECKPOINT-056 (2026-12-07)
- Commits documentales recientes: fa6e96b5a5ecea48fd068fc4cfeb5c522b230a9b (QA-VIS-048) y c7d15962a43c95af9ba99d7a132ed0b5b34c65e7 (QA-VIS-049).
- QA-VIS-048: cotejados renders PDF pp.7–8, Word Parte I pp.8–9 y capturas web 390/1440 px. M1 1.3 conserva siete competencias y orden general, con condensaciones ya descritas en QA-VIS-002; M1 1.4 convierte doce definiciones numeradas en tabla de dos columnas y agrega términos complementarios, con pérdidas/cambio de términos ya descritos en QA-VIS-003. Sin figuras fuente omitidas en estas páginas.
- QA-VIS-049: cotejados PDF p.6, Word Parte I p.7 y web 390/1440. M1 1.1 conserva cuatro apartados; 1.1.2 amplía dos viñetas fuente a tres bloques, cambia «Triangulación» por «Trilateración» y no explicita altitud en la frase de coordenadas. QA-VIS-004 sigue pendiente de validación técnica.
- Evidencia fuente reutilizada: qa-source-render-m1.zip; evidencia web: qa-visual-manual-m1.zip y qa-visual-manual-303.zip. No se repitieron renders ni capturas. Se inspeccionaron directamente los PNG de fuente y web.
- Sin cambios en HTML/CSS/JS, imágenes ni documentos fuente. Fase de auditoría exclusivamente observacional.
- M1 continúa abierto: QA-VIS-001/002/003/004/024/025/029/033/034, QA-VIS-041/044 y pruebas manuales siguen pendientes. M2 permanece bloqueado.
- Siguiente: completar cotejo visual de las subsecciones M1 1.2.1–1.2.10 frente a las fuentes que realmente contienen contenido equivalente, confirmar explícitamente las secciones que son ampliaciones web sin equivalente fuente y mantener abiertas las validaciones técnicas que requieran aprobación. No confundir secciones adicionales con omisiones del original.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-ELECTRONICA-VISUAL-057 (2026-12-07)
- HEAD previo verificado: 1130c49c701a8ea1918906c9505b201eb3214325; `main` permanece en 9371492ebe968f9b4f6913d1d6f5e319c5e063e9. Solo se actualiza la rama de trabajo.
- QA-VIS-050: cotejados visualmente los renders PDF pp.32–33, Word Parte III/VI/VII indicados en el informe y captura web M1 390 px (con referencia a 1440 px). Se revisaron las imágenes PNG completas de fuente y los tramos 1.2.1–1.2.10 de la captura web.
- La sección 1.2 web es una síntesis conceptual ampliada; las fuentes de batería, fusibles, relés, arnés, alimentación y alternador pertenecen a procedimientos concretos. No se trasladan ni se declaran omitidas en M1 por similitud temática. Queda pendiente comprobar su paridad en los módulos de destino.
- QA-VIS-033 se mantiene confirmado: tabla 1.2.10 móvil con palabras fragmentadas, columnas comprimidas/filas altas y aviso de desplazamiento sin scroll interno real.
- QA-VIS-024/025/033/034 y Beta manual permanecen abiertos. M1 no se cierra; M2 sigue bloqueado por secuencia.
- Sin cambios en HTML/CSS/JS, imágenes ni documentos fuente. Auditoría visual observacional; evidencia reutilizada desde `qa-source-render-m1-electrical.zip` y `qa-visual-manual-m1.zip`.
- Siguiente prioridad: continuar cotejo visual M1 y cerrar los hallazgos abiertos con evidencia directa; después verificar manualmente la interfaz cuando haya navegador real. No iniciar M2.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-INTRODUCCION-VISUAL-058 (2026-12-07)
- QA-VIS-051: comparación visual de PDF p.5, Word Parte I p.6 y web M1 390/1440 px.
- Los cuatro párrafos y su orden se conservan; el subtítulo «Propósito del manual» es editorial adicional. No hay figuras fuente en esa página.
- Hallazgo: la web presenta fragmentación de palabras con guiones en cortes de línea, muy visible a 390 px y también presente a 1440 px. No se detectó pérdida o recorte de párrafos en el tramo inspeccionado.
- Se registra únicamente el hallazgo; no se modifica HTML/CSS/JS, contenido ni recursos. No se determina causa CSS ni se propone como corrección ejecutada.
- M1 sigue abierto; M2 no inicia. QA-VIS-001/002/003/004/024/025/029/033/034 y QA-VIS-041/044 permanecen activos, además de QA-VIS-051 y Beta manual.
- Siguiente: continuar cotejo visual M1 con las evidencias fuente disponibles y registrar diferencias sin resolver código.


- Ampliación QA-VIS-051: inspeccionados los recortes de M1 320/360/390/430/768/1024/1440 px. El patrón de división de palabras con guion aparece en los siete; impacto visual mayor en 320/360 px. Sin cambios productivos.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-FUENTE-HTML-PDF-059 (2026-12-07)
- Se localizó y verificó `documentos/fuentes/manual/manual.html` (920,066 bytes) y sus 115 PNG asociados `manual001.png`–`manual115.png`.
- El HTML reproduce páginas del documento original con imagen de página y texto posicionado como capa HTML. En varias páginas el PNG es blanco/casi blanco y el texto está en nodos HTML; por tanto, para cotejo visual se inspeccionan ambas capas y nunca se interpreta el PNG aislado.
- Mapeo inicial: p.5 introducción; p.6 presaberes 1.1–1.2; p.7 conocimientos para instalación; p.8 términos; p.9 inicio de parte II. PNG 001 y 009–010 visualizados como prueba de que el método permite recuperar imágenes/ubicación original.
- Desde este checkpoint, `documentos/fuentes/manual/manual.html` es fuente visual complementaria prioritaria junto a PDF/Word. Uso exclusivo de referencia, no plantilla para convertir o reemplazar el manual web actual.
- Método alternativo documentado: fetch_file del HTML, localizar pageN-div y extraer el PNG asociado mediante encoding base64 para inspección directa. No se modificó código, contenido, imágenes ni fuentes.
- M1 sigue abierto; M2 bloqueado. Continuar auditoría solo registrando hallazgos.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-ESTRUCTURA-FUENTE-060 (2026-12-07)
- QA-VIS-053: el HTML convertido de la fuente presenta p.6 «I-PRESABERES» con cuatro temas numerados 1.1–1.4; la web los numera 1.1.1–1.1.4. Fuente p.7 ubica siete competencias bajo 2.1; web las presenta como 1.3. Fuente p.8 titula glosario «3. Términos y conceptos claves»; web lo presenta como 1.4.
- La correspondencia temática y orden se conserva, pero la jerarquía/numeración difiere. No se decide prevalencia hasta cotejar PDF Manual Borrador y Word vigentes.
- Páginas 5–8 del HTML fuente no tienen imágenes de contenido visibles; PNG casi blanco con texto HTML posicionado. Página 9 sí contiene cuatro imágenes de GPS, pertenecientes a Parte II.
- La fuente HTML se mantiene como referencia visual adicional, no plantilla ni reemplazo del manual web. Sin cambios productivos.
- M1 abierto; M2 bloqueado. Continuar registrando hallazgos, sin resolver código.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-CONTROL-FUENTES-061 (2026-12-07)
- Se verificó que las dos rutas del PDF consolidado (`documentos/Manual Borrador.pdf` y `documentos/fuentes/Manual Borrador.pdf`) apuntan al mismo blob SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`; no son versiones distintas.
- QA-VIS-049 ya aporta render PDF p.6 y Word Parte I p.7 y confirma los cuatro temas/orden, pero no especifica la numeración individual. No se afirma que PDF/Word confirmen una de las jerarquías numéricas.
- QA-VIS-053 permanece abierto como diferencia observada entre HTML convertido y web, sin prevalencia definida. No se modifica producción ni se inicia M2.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-COTEJO-COMPLEMENTARIO-062 (2026-12-07)
- QA-VIS-054: cotejo dirigido de M1 1.2.8–1.2.10 con las páginas 5–9 de `documentos/fuentes/manual/manual.html` y revisión estática del HTML/CSS web.
- 1.2.8–1.2.10 no tienen bloque/figuras equivalentes en las páginas fuente 5–8; se clasifican como ampliaciones editoriales web. La página 9 inicia Parte II y sus cuatro dispositivos no se trasladan a M1.
- 1.2.10 usa tabla de tres columnas y aviso contextual; QA-VIS-033 ya confirma compresión y ausencia de scroll interno funcional en móvil. No se generó captura nueva ni se probó interacción manual.
- QA-VIS-024 y QA-VIS-044 permanecen abiertos. M1 sigue ABIERTA; M2 bloqueado. Sin cambios en HTML/CSS/JS/assets ni documentos fuente.
- Siguiente: continuar los pendientes de M1 y sus controles Beta; no iniciar M2 hasta el cierre secuencial.
