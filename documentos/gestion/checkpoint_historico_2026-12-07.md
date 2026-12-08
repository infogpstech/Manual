# Histórico de checkpoints archivados — 2026-12-07

Registros trasladados desde checkpoint.md para conservar un máximo de 30 registros recientes, conforme a Normas_repositorio.md. No se elimina información histórica.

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










## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-CIERRE-M2-INICIO-063 (2026-12-07)
- QA-VIS-055: auditoría visual M1 CERRADA. Se completó el cotejo registrado de introducción, presaberes, competencias, glosario, fundamentos 1.2.1–1.2.10 y HTML convertido pp.5–9. Hallazgos correctivos, dudas técnicas y Beta permanecen abiertos individualmente y no bloquean el cierre visual.
- QA-VIS-056: inicio de auditoría visual M2 con HTML convertido pp.9–13 y recursos web de modelos/pines. Se registró variación del orden CalAmp/GMT100 y posible diferencia en vistas de etiquetas GV300; se identificaron equivalentes para conectores, mapa de pines, GV58 B1 y GV75W.
- Las imágenes fuente manual011.png–manual013.png ya están disponibles en HEAD bbe1fed; se inspeccionaron junto con manual009.png/manual010.png. No se dispone de captura Chromium renderizada de M2, por lo que posición web y responsive permanecen pendientes.
- No se modificó código, contenido web, CSS, imágenes ni fuentes. M1 cerrado; M2 activo.











## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M2-PERIFERICOS-064 (2026-12-07)
- QA-VIS-057: cotejo visual de periféricos M2. Las imágenes fuente manual055–056 contienen cuatro vistas del botón de pánico; M2 tiene cuatro recursos equivalentes, pero el orden DOM de los tres primeros difiere de la secuencia visual fuente.
- Se inspeccionaron manual084–090: antena externa, cableado/terminales y ubicaciones del micrófono, parlante, buzzer y sensores de temperatura/combustible. Estos recursos gráficos aparecen en la fuente, pero no se encuentran referenciados en el HTML de M2; se registran como omisiones visuales por sección.
- M2 continúa en curso. Sin captura Chromium renderizada; no se certifica posición ni responsive. Sin cambios productivos.











## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M2-COTEJO-RECURSOS-065 (2026-12-07)
- QA-VIS-058: ampliación de la comparación visual M2. Las etiquetas GV300W/GV300LAU que inicialmente parecían no reproducidas sí están en recursos separados `m2_etiqueta_gv300w_redacted.webp` y `m2_etiqueta_gv300lau.webp`; se corrige la observación provisional de QA-VIS-056.
- Los recursos de arnés GV300/GV58 se relacionan visualmente con fuentes de la sección de ensamble de arnés (HTML p.40); su ubicación web dentro de M2 es una diferencia de contexto/orden frente a la fuente. El recurso GV58 con portafusible no tiene equivalente exacto identificado en páginas revisadas; registrar su contexto visual junto a la precaución fuente de ausencia de fusible aéreo.
- QA-VIS-057 mantiene omisiones visuales en M2 2.3.2–2.3.6. Sin captura Chromium M2 y sin cambios productivos.












## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M2-ESTRUCTURA-TABLAS-066 (2026-12-07)
- QA-VIS-059: cotejo estructural/visual de M2 2.1–2.2. La fuente p.9 organiza introducción, clasificación/capacidades y unidades descontinuadas; la web distribuye esos temas entre los acordeones 2.1/2.2 y amplía la introducción. Los temas de capacidades se mantienen en cuatro grupos de lista.
- En las páginas fuente 11–13, los pines GV300, pines comunes GV300, GV58 y GV75W aparecen en tablas; el HTML M2 los presenta como imágenes de referencia y listas de elementos, sin tablas HTML. Se registran cambios de formato/jerarquía, no omisiones automáticas: los 16 pines aparecen enumerados en las listas web y en el diagrama.
- M2 continúa abierto. No hay captura Chromium M2; sin evaluación de maquetación final ni responsive. Sin cambios productivos.












## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M2-PERIFERICOS-CONTENIDO-067 (2026-12-07)
- QA-VIS-060: comparación textual y visual de páginas fuente manual084–manual090 con M2 2.3.2–2.3.6.
- Registradas omisiones de asignación específica del micrófono (rojo→pin 1 MICP; dorado→pin 2 AGND), detalles de antena/parlante, requisito del módulo de temperatura, ampliación CAN/BCM sin trazabilidad en la sección de sensores y figuras/triángulos amarillos ausentes.
- QA-VIS-057 se complementa con la identificación visual de cada figura de antena, micrófono, parlante, buzzer y sensores.
- M2 continúa abierto. No existe captura Chromium renderizada; no se afirma escala/posición/responsive. Sin cambios productivos.













## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M2-MODELOS-PERIFERICOS-068 (2026-12-07)
- QA-VIS-061: cotejo de botón de pánico páginas fuente 55–57; texto mayormente conservado, con omisión de condición de pulsador dañado, condensaciones y referencia naranja añadida.
- QA-VIS-062: diferencia de pin 10 GV300 (morado/línea blanca en fuente; morado/línea negra en web), omisión de puntos de conexión pin 6, precauciones GV58 omitidas y discrepancia sobre empalmes del conector GV75W.
- Pendiente validación técnica independiente para discrepancias de conexión; no resolver ni modificar en fase de auditoría.
- M2 continúa abierto; sin captura Chromium renderizada. Sin cambios productivos.













## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M2-AVISOS-069 (2026-12-07)
- QA-VIS-063: inspección de triángulos amarillos en páginas fuente 12–13 y avisos M2. CSS web fija .warning-icon en 34×34 px; la figura fuente ocupa aproximadamente 75–80 px sobre página de 918 px y se presenta junto a marco horizontal. Diferencia de escala/tratamiento registrada, sin captura Chromium.
- M2 sigue en curso; no se modificó CSS ni HTML.














## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M2-TRAZABILIDAD-070 (2026-12-07)
- QA-VIS-064: el bloque «Configuración de instalación estándar» de M2 no tiene coincidencia localizada en el HTML fuente convertido tras buscar sus frases/variantes. Pendiente cotejo DOCX para descartar redacción alternativa.
- M2 continúa abierto; no eliminar ni modificar contenido durante auditoría.














## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M2-MICROFONO-PARLANTE-071 (2026-12-07)
- QA-VIS-065: cotejo de M2 2.3.3–2.3.4 con fuente pp.10–14. Se documenta omisión de pinout específico de micrófono, diferencia en requisito de invisibilidad y redacción ampliada de autorización/confidencialidad; parlante conserva las cuatro asignaciones de conductores/pines y criterios principales de ubicación.
- No se modificó HTML/CSS/JS ni recursos. M2 continúa en auditoría.















## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M2-FIGURAS-PERIFERICOS-072 (2026-12-07)
- QA-VIS-066: comparación directa de PNG fuente p.14–15 con M2 2.3.4–2.3.6. Se identifican cuatro figuras sin referencia web: ubicación del parlante, buzzer, conjunto sensor de temperatura y sensor de nivel de combustible.
- M2 continúa en auditoría; no se modificaron HTML/CSS/JS ni recursos.

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-07).

## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M2-BUZZER-SENSORES-073 (2026-12-07)
- QA-VIS-067: cotejo textual de M2 2.3.5–2.3.6 con fuente p.15. Se confirma conservación de conexiones buzzer, módulo/configuración del sensor de temperatura y compatibilidad/variabilidad del sensor de combustible. Sin omisiones textuales sustantivas identificadas.
- M2 continúa en auditoría; sin cambios productivos.

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-07).

## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M2-ORDEN-MODELOS-074 (2026-12-07)
- QA-VIS-068: comparación visual de modelos M2 p.9–10. Se registra inversión de orden CalAmp/GMT100 en el bloque web; GV300W, GV310LAU, GV58LAU y GV75W están representados.
- Sin captura Chromium responsive ni cambios productivos.

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-07).

## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M2-DOCX-076 (2026-12-07)
- QA-VIS-069: revisadas las siete extracciones DOCX del artefacto fuentes-texto-trazabilidad (run 47842603679; SHA-256 981d64e6e6563f7000d72b20e6aaaacf7a8d24d6bb768cf3ed4120ec327ffc19).
- No se localizaron las instrucciones generales de medir antes de cortar, corte diagonal de conductores no utilizados ni longitud de reserva. Parte IV párr.155 solo aborda el cable del botón de pánico.
- QA-VIS-064 complementado. Sin cambios productivos. M2 sigue en curso por falta de comparación renderizada móvil/escritorio.
- HEAD de inicio: 13fc7fdae408f7189227606a6e5c0501accf0cf0; main continúa intacta en 9371492ebe968f9b4f6913d1d6f5e319c5e063e9.

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-07).

## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M2-RENDER-INICIO-077 (2026-12-07)
- Inicio de continuidad verificado sobre HEAD `e5f68fe34f5749453e3af6e0ae0d5b0dbabfa245` en `redesign/manual-ux-2026-11-30`; `main` verificada en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9` y no se modificará.
- Normas vigentes leídas: `NORMAS_DESARROLLO.md` y `Normas_repositorio.md`; README real del repositorio: `README.txt` (no existe README.md).
- Estado recuperado: M1 cerrado visualmente (QA-VIS-055); M2 en curso (QA-VIS-056–069), con cotejo fuente y DOCX avanzado, pero falta evidencia Chromium renderizada móvil/escritorio para completar la inspección de posición, escala, recortes, flujo y responsive.
- Se verificó que `documentos/fuentes/manual/manual.html` está disponible (915,074 caracteres en lectura UTF-8) y contiene páginas fuente con IDs `page9-div`–`page13-div` y `page84-div`–`page90-div`; se usará como fuente visual comparativa complementaria, no como plantilla ni sustituto del manual web.
- Método disponible identificado: workflow `.github/workflows/qa-visual-manual.yml` con Playwright/Chromium y script `scripts/qa/visual-manual.cjs`; se preparará una ejecución focalizada para M2 y renderizar páginas fuente convertidas con texto posicionado y sus imágenes de fondo.
- Fase actual observacional: no modificar HTML/CSS/JS, contenido ni recursos productivos. Los hallazgos existentes QA-VIS-056–069 se conservan sin corrección durante esta auditoría.
- Próximo paso inmediato: obtener capturas Chromium del M2 web en móvil/escritorio y renders de páginas fuente pertinentes; inspeccionar visualmente los artefactos y registrar diferencias verificadas. Mantener M2 abierto hasta completar evidencia.

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-07).

## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M2-RENDER-HERRAMIENTA-078 (2026-12-07)
- Commit de inicio: e55613013e825c4b214e6ad7141c4ad5d2e29f76.
- Se preparó un flujo auxiliar aislado para obtener evidencia Chromium de M2 sin alterar HTML/CSS/JS ni recursos productivos: captura fuente HTML convertida pp.9–13 y 84–90, más M2 web en viewports 390, 768 y 1366 px con acordeones expandidos.
- El flujo publica capturas y métricas JSON como artefacto temporal de QA; no cambia contenido publicado. La inspección y clasificación de hallazgos se realizará después de revisar el artefacto.
- Próximo: verificar ejecución del workflow, descargar/inspeccionar capturas reales y completar QA-VIS-070 con resultados concretos. Si falla el render, registrar causa y probar alternativa técnica antes de declarar bloqueo.

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-07).

## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M2-RENDER-INSPECCION-079 (2026-12-07)
- Workflow QA visual M2 ejecutado: run 47934538966; job de render completado y artefacto 16112170139 publicado (SHA-256 af1777d9d6994202837bf599908306fd42cba8d3867a7549c2f14f305e4d35fc).
- Primera salida: 12 páginas fuente (IDs 9–13 y 84–90), cada una 918×1188 px; tres capturas web (390, 768 y 1366 px). Métricas web: 4/4 acordeones expandidos, 21 imágenes cargadas, 0 imágenes rotas, 0 overflow horizontal, 0 errores JS y 0 errores de consola en los tres viewports.
- Inspección visual directa detectó que la barra fija del visor fuente se superponía a la parte superior de las páginas capturadas. Por tanto, esa primera tanda no se utilizará como evidencia comparativa definitiva de la zona superior; se corrige el script auxiliar para ocultar la barra durante el render y repetir la captura.
- Observación preliminar de M2 móvil: el contenido se mantiene dentro del viewport; se observan cortes silábicos/guiones de línea por el texto justificado y secuencias de texto interrumpidas por imágenes insertadas en el flujo. Se verificará en la segunda tanda y se documentará con capturas puntuales.
- No se modificó manual web ni recursos productivos. Próximo: repetir render sin superposición, inspeccionar páginas fuente y M2 web lado a lado y registrar QA-VIS-070.

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-07).

## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M2-RENDER-COMPARACION-080 (2026-12-07)
- Segunda ejecución Chromium completada: run 47934861813; artefacto 16111052688, SHA-256 640d0cefe2466be7dce437fbe6ed9d11a84b4959a786523f8fa349c5b1c552ec.
- Se corrigió la superposición de la barra fija del visor fuente ocultando `.toolbar` únicamente en la página de captura. Las 12 páginas fuente (índices 9–13 y 84–90) se renderizaron completas a 918×1188 px y ya permiten leer simultáneamente la imagen de fondo y el texto HTML posicionado.
- M2 web se renderizó en 390×844, 768×1024 y 1366×900: 4 acordeones expandidos, 21 imágenes cargadas, sin imágenes rotas, sin overflow horizontal y sin errores JS/consola. La página mantiene el ancho del viewport en los tres tamaños.
- Cotejo visual directo: fuente páginas impresas 9–13 y 9–15 (índices HTML 9–13 y 84–90) contra M2 2.1–2.4. Se revalidan diferencias de secuencia CalAmp/GMT100 (QA-VIS-068), representación de tablas de pines como imágenes/listas (QA-VIS-059) y ausencia en M2 2.3.2–2.3.6 de las figuras de antena, micrófono, parlante, buzzer y sensores ya inventariadas en QA-VIS-057/060/066. No se duplican IDs ni se cambian hallazgos previos.
- La captura móvil muestra texto justificado con división silábica automática y separación irregular de palabras en líneas cortas; es un aspecto visual observable, sin modificación CSS en esta fase. Se añade comprobación puntual del botón sticky de navegación frente al encabezado 2.3.6 para evitar inferir solapamiento a partir de la captura full-page.
- Sin cambios en HTML/CSS/JS productivo, contenido ni recursos. Próximo: revisar evidencia focalizada del encabezado 2.3.6, consolidar QA-VIS-070, actualizar tareas/Beta/changelog y checkpoint; decidir si M2 queda cerrado según el criterio de cobertura visual.

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-07).

## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M2-RENDER-FOCO-081 (2026-12-07)
- Tercera ejecución Chromium: run 47935162914; artefacto 16112795168, SHA-256 462d0ee03b3f77c736a452f97a3373ef8f75aff7c49370b560ad41ae555d5bd4.
- La captura focalizada de M2 §2.3.6 confirmó solapamiento del control sticky «Contenido» con el encabezado en móvil 390 px y tablet 768 px: botón x=12–152/y=8–56; encabezado x=41–349/y=16–64 en móvil y x=49–719/y=16–40 en tablet. En escritorio 1366 px el control no se muestra y no hay solapamiento. Hallazgo visual nuevo para registrar en QA-VIS-070; no corregir durante auditoría.
- El render anterior cubría páginas fuente HTML 9–13 y 84–90, pero faltaba la fuente impresa pp.55–57 correspondiente al botón de pánico (QA-VIS-061). Se amplía el script auxiliar para renderizar también los índices HTML 55–57 antes de consolidar el cierre visual.
- Las capturas M2 siguen sin overflow horizontal, con 21 imágenes cargadas y 0 errores de render/JavaScript. M2 permanece abierto hasta completar las fuentes de botón de pánico y registrar la evidencia.

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-07).

## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M2-RENDER-WORD-082 (2026-12-07)
- La comparación visual renderizada PDF/HTML y M2 web ya está completa con 15 páginas fuente y tres viewports. Para respetar la secuencia mínima de la norma, se añade un render complementario del DOCX Parte I, párrafos 199–395, que el plan identifica como fuente textual de M2 2.2.
- Se utilizará LibreOffice headless para convertir el DOCX original a PDF y PyMuPDF para seleccionar las páginas que contienen esos párrafos; el mapa de párrafos y las capturas se publicarán como artefacto separado. No se altera el DOCX fuente ni el manual web.
- Próximo: inspeccionar las páginas Word renderizadas, contrastarlas con la fuente HTML y M2 web, y después consolidar el cierre de M2. Mantener la fase observacional.

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-07).

## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M2-RENDER-WORD-CODE-REVIEW-083 (2026-12-07)
- Revisión del nuevo job de render DOCX detectó un escape doble en la expresión regular de normalización antes de aceptar el resultado; se corrige el patrón para reconocer espacios, tabulaciones y saltos de línea en el texto extraído.
- La ejecución que contiene el patrón previo no se utilizará como evidencia si no localiza los párrafos objetivo; se repetirá con el flujo corregido. El código del manual y los documentos fuente no se modifican.

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-07).

## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M2-CIERRE-084 (2026-12-07)
- M2 queda CERRADO en la fase de auditoría visual tras completar QA-VIS-070. Se renderizaron fuente HTML/PDF (15 páginas: índices 9–13, 55–57 y 84–90), Word Parte I (páginas 10–15) y manual web M2 a 390, 768 y 1366 px.
- Resultados web: cuatro acordeones expandidos, 21 imágenes cargadas, cero imágenes rotas/sin alt, cero overflow horizontal y cero errores JS/consola.
- Hallazgo nuevo: el control sticky «Contenido» se solapa con el encabezado 2.3.6 en móvil/tablet. Las demás diferencias permanecen en QA-VIS-057/059/061/063/065/066/068/070. No se corrigió código productivo.
- Evidencia web: run 47936007594, artefacto 16112901093, SHA-256 b6ea22f2a0f6e6485bb699a22c8eb6e645f7756ed009159613704b49e46ccfed. Evidencia Word: artefacto 16111492718, SHA-256 7d69d53b6188fc4ce9fb08e245c7d6a4945586aec7daef0e778e5f03510f6a84.
- Los auxiliares scripts/qa/visual-m2.cjs y .github/workflows/qa-visual-m2.yml se retiran después de completar la evidencia. main permanece intacta.

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-07).

## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M3-INICIO-085 (2026-12-07)
- Siguiente etapa iniciada automáticamente: M3, continuación del mismo ciclo de auditoría visual comparativa.
- Tarea activa: Tareas_activas_41.md. Fuentes previstas: PDF pp.20–35 y DOCX Parte II; web modulos/modulo3.html; utilizar documentos/fuentes/manual/manual.html para localizar y renderizar páginas exactas.
- Antecedentes a revalidar: QA-VIS-010–013 y QA-VIS-042. No asumir que sus conclusiones siguen vigentes sin cotejo actual.
- Próximo paso: inspección de M3 HTML/CSS/recursos y localización de páginas fuente PDF/Word antes de generar evidencia. No modificar código ni contenido productivo.

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-07).

## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M3-RENDER-INICIO-086 (2026-12-07)
- M3 inicia la inspección visual renderizada. Fuente HTML/PDF a renderizar: páginas 20–35; fuente Word: Manual Borrador_parte II.docx, párrafos 155–259; web: modulos/modulo3.html.
- Se preparó un flujo auxiliar que captura M3 en 360, 390, 768 y 1366 px, expande el acordeón principal, registra las 38 referencias de imagen, errores, overflow y posible solapamiento sticky con el encabezado 3.1.6.1.
- Próximo: ejecutar los dos jobs, inspeccionar visualmente los artefactos y registrar los hallazgos actuales. No modificar el manual web ni los documentos fuente.

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-07).

## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M3-RENDER-SELECTOR-087 (2026-12-07)
- La revisión estática del M3 HTML confirmó que el encabezado 3.1.6.1 es h3, no h2. Se corrige el selector del render focalizado antes de aceptar evidencia; el primer run iniciado con h2 no se considerará válido si falla en esa comprobación.
- El cambio es exclusivamente en el script auxiliar de QA. No modifica el manual web ni los recursos productivos.

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-07).

## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M3-RENDER-RESULTADO-088 (2026-12-07)
- Workflow run 47937089125 completado con éxito en ambos jobs. Se renderizaron PDF/HTML pp.20–35 (16 páginas, 918×1188 px), Word Parte II párrafos 155–259 (páginas 6–15, 1102×1426 px) y M3 web a 360, 390, 768 y 1366 px.
- Web M3: un acordeón expandido, 38 imágenes cargadas, 0 rotas, 0 alt ausentes, 3 alt vacíos decorativos, 0 overflow horizontal y 0 errores JS/consola.
- Hallazgos: sticky «Contenido» cubre encabezado 3.1.6.1 en 360/390/768; tarjetas de procedimiento estrechas en móvil; el orden del procedimiento y del bloque baterías/voltaje difiere de fuente. Los grupos de imágenes horizontales muestran indicación de deslizamiento.
- QA-VIS-013 se revalida y cierra: m1_inspeccion_de_vehiculo_8.png contiene las dos fotografías reales de baterías; QA-VIS-042 permanece por orden de fotos/diagramas. QA-VIS-011/012 y asignación de herramientas/relé siguen pendientes.
- Evidencia web: artefacto 16111408977, SHA-256 bcd047a033bfba4dae30569e7733071d1d2855d9ef2528695ab0b99923b9f5c5. Evidencia Word: artefacto 16112502131, SHA-256 159541c9bc6ddbe3c2aa2724d7784dbbcfbd70e8dce6f6440e4162277642dda6.
- M3 permanece EN CURSO. No se modificó el manual web ni los documentos fuente.

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-07).

## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M3-CIERRE-089 (2026-12-07)
- M3 queda CERRADO en auditoría visual mediante QA-VIS-072. Evidencia: PDF/HTML pp.20–35, Word Parte II párrs.155–259, web 360/390/768/1366 px.
- QA-VIS-013 se cierra: m1_inspeccion_de_vehiculo_8.png contiene las dos fotos reales de baterías. QA-VIS-042 permanece por el orden de fotos/diagramas.
- Verificación cruzada: herramientas de ratchet/llaves/palanca y cable coaxial/fibra óptica aparecen en M5; relé general 12/24 V no localizado en M3/M4/M5.
- Diferencias Smart Key, voltaje y secuencia quedan registradas, sin corrección durante auditoría. main permanece intacta.

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-07).

## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M4-INICIO-090 (2026-12-07)
- Siguiente etapa iniciada: M4, arnés y conexiones. Tarea activa: Tareas_activas_42.md.
- Fuentes previstas para render: HTML/PDF índices 10–12, 35–50 y 84–90; Word Parte III párrs.194–236 y Parte IV párrs.21–138.
- Web: modulos/modulo4.html. Viewports 360, 390, 768 y 1366 px; revalidar QA-VIS-014–016 y revisar imágenes, periféricos, responsive y pruebas.
- No modificar código ni recursos productivos durante la fase observacional.

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-07).

## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M4-CIERRE-091 (2026-12-07)
- M4 queda CERRADO mediante QA-VIS-073. Evidencia: HTML/PDF índices 10–12, 35–50 y 84–90 (26 páginas), Word Parte III párrs.194–236 y Parte IV párrs.21–138 (14 páginas), web 360/390/768/1366.
- Resultados: 5 acordeones, 24 imágenes cargadas, 0 rotas, 0 alt ausentes, 4 alt vacíos decorativos, 0 overflow y 0 errores JS/consola.
- Hallazgos: sticky cubre el encabezado de tendido en móvil/tablet; periféricos 4.5 sin imágenes/pinouts/ubicación; soldadura micrófono contradice fuente; Western Union se denomina norma sin referencia; relé general 12/24 V no localizado.
- Evidencia web: artefacto 16112996856, SHA-256 ac0c7ac883d41cb19ad25010f69c97d49ad98f0c96d476d544f50e2ef0054cab. Word: 16113161667, SHA-256 9464d7a3688fd0e7ff8704b1bbe52e2558fa81c157d9dca63588db0e4ee08e33.
- M4 queda cerrado en fase observacional; no se modificó código productivo.

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-07).

## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M5-INICIO-092 (2026-12-07)
- Siguiente etapa iniciada: M5, seguridad y herramientas. Tarea activa: Tareas_activas_43.md.
- Fuentes: HTML/PDF pp.14–20, Word Parte II párrs.1–151; web modulos/modulo5.html.
- Revalidar QA-VIS-016/017/018 y revisar duplicación de cable coaxial/fibra óptica con M4 y desmontaje con M6.
- No modificar código ni recursos productivos durante la fase observacional.

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-07).

## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M5-CIERRE-093 (2026-12-07)
- M5 queda CERRADO mediante QA-VIS-074. Evidencia: PDF/HTML pp.14–20, Word Parte II párrs.1–151 y web 360/390/768/1366.
- Resultados: 4 acordeones, 33 imágenes cargadas, 0 rotas, 0 alt ausentes, 5 alt vacíos decorativos, 0 overflow y 0 errores JS/consola.
- QA-VIS-016: medidas Torx/hex/sockets y ejemplo Ford Escape 2008–2012 sin respaldo fuente. QA-VIS-017: brillo del probador coincide con fuente p.15 y contradice M3. QA-VIS-018 se cierra como no duplicación sustantiva.
- Evidencia web: artefacto 16113247664, SHA-256 86f6828fcb92343dae1758138e9c8124dcb4ebabbe7c3cf85c29627f2166c0e0. Word: 16113971132, SHA-256 8a03b5a2237c58bbc5c9f639a5833fb97e0049b47d329e3298483b0814a5db91.
- M5 queda cerrado en fase observacional; no se modificó código productivo.

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-07).

## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M6-INICIO-094 (2026-12-07)
- Siguiente etapa iniciada: M6, desmontaje/desinstalación, restauración, pruebas, documentación y reactivación. Tarea activa: Tareas_activas_44.md.
- Fuentes: HTML/PDF pp.100–108; Word Parte VII párrs.555–721; web modulos/modulo6.html.
- Revalidar QA-VIS-019/020/021, especialmente localización por botón de pánico, figura, umbral de un mes, uso de unidad REC y contenido adicional.
- No modificar código ni recursos productivos durante la fase observacional.

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-07).

## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M6-CIERRE-095 (2026-12-07)
- M6 CERRADO por QA-VIS-075. Evidencia: PDF/HTML pp.100–108, Word Parte VII párrs.555–721 (páginas principales 22–28), web 360/390/768/1366.
- 7 acordeones, 2 imágenes, 0 rotas, 0 alt ausentes, 1 alt vacío decorativo, 0 overflow, 0 errores.
- QA-VIS-019: falta método/figura de localización por botón de pánico. QA-VIS-020: falta umbral de un mes o más y unidad REC. QA-VIS-021 se cierra por respaldo en PDF pp.25–28.
- Web artefacto 16113868693 SHA-256 1c91b97d7d0319498ac0da9054a42889acf63bcb50bdb38fbfb5983fa0b2445d. Word artefacto 16113781932 SHA-256 14f6f197fa53e3f4aded0d5f2c5d4f306de8472a64c9a9084d057a2f0fd86795.

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-07).

## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M7-INICIO-096 (2026-12-07)
- M7 iniciado; tarea activa Tareas_activas_45.md. Web modulos/modulo7.html.
- Fuentes provisionales: HTML/PDF índices 35, 40–50, 60, 63–72, 80–83, 94–98 y 115; Word Part III/IV/V/VI.
- Auditar relés, señales, corte de ignición, bomba, BCM, apertura de seguros, motocicletas, imágenes y videos.
- No modificar código productivo durante la fase observacional.

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-07).

## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M7-CIERRE-097 (2026-12-07)
- M7 CERRADO por QA-VIS-076. Evidencia: 33 páginas PDF/HTML, 39 páginas Word (Partes III/IV/V/VI), web 360/390/768/1366.
- Web: 5 acordeones, 53 imágenes, 0 rotas, 0 alt ausentes, 1 alt vacío decorativo, 0 overflow, 0 errores; 6 iframes, 4 IDs únicos. Los reproductores aparecen negros en capturas automatizadas, con enlaces alternativos de YouTube.
- Sticky se solapa en móvil/tablet y las galerías muestran espacios verticales excesivos. La trazabilidad de relés, L200, Escape, Territory, bomba, BCM, motocicletas y señales se confirma.
- QA-VIS-072 se cierra: M7 incluye m7_rele_carcasa_sellada.png y m7_reles_prolink_12v_24v.png, relé general 12/24 V.
- Web artefacto 16113249254 SHA-256 4539762545b83e907d1aca0033ec9ee60aeae70c266d893e3431ecb2039fd5bb. Word artefacto 16114323798 SHA-256 4f84168603bc43dd20ec1fa77acee343b808e339b9ca1ae13db9ed110be69a17.

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-07).

## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M8-INICIO-098 (2026-12-07)
- M8 iniciado; tarea activa Tareas_activas_46.md. Web modulos/modulo8.html.
- Alcance: diagnóstico inicial, fallas comunes, GPS sin ubicación, reportes retrasados, reclamos, batería, relé, bloqueo, botón de pánico y derivación técnica.
- Fuente Word específica no identificada; renderizar HTML/PDF índices109–115 como contexto y reutilizar evidencias M6/M7 para referencias cruzadas. No atribuir fuente inexistente.
- No modificar código productivo durante la fase observacional.

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-07).

## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M8-CIERRE-099 (2026-12-07)
- M8 CERRADO por QA-VIS-077. Evidencia: PDF/HTML índices109–115 (7 páginas), web 360/390/768/1366.
- Web: 4 acordeones, 3 tablas, 3 iconos de advertencia, 0 rotas, 0 alt ausentes, 0 overflow y 0 errores JS/consola. Tabla principal con scroll horizontal y aviso visible en móvil.
- Sticky se solapa con 8.1.1 en 360/390/768. M8 corresponde al capítulo X «Revisión por falla»; no se identificó DOCX específico.
- Web artefacto 16115617635 SHA-256 514988e50e75fccfbf49d2ce07013c39cb550139dc26de1c45297c89593d5b5a.

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-07).

## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M9-INICIO-100 (2026-12-07)
- M9 iniciado; tarea activa Tareas_activas_47.md. Web modulos/modulo9.html.
- Fuentes: Word Parte VI párrs.23–75 (casos especiales/modelos restringidos); Word Parte VII párrs.555–721 y PDF M6 pp.100–108 (desinstalación/reactivación).
- Revisar 9.2 «parabrisas térmicos» (aparenta título sin desarrollo) y duplicación M6/M9 §§6.6–6.7 / 9.4–9.5.
- Capturar 360/390/768/1366 px. No modificar código productivo durante fase observacional.

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-07).

## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M9-CIERRE-M10-INICIO-101 (2026-12-07)
- M9 cerrado mediante QA-VIS-078; workflow 47943983075 completado. Evidencia Word Parte VI párrs.23–75 (págs.1–4), Parte VII párrs.555–721 (págs.14 y 22–28), PDF/HTML índices100–108 contextual y web M9 a 360/390/768/1366.
- M9: cinco acordeones, tres iconos decorativos cargados, cero imágenes rotas, cero overflow y cero errores JS/consola. Sticky se superpone a «Evaluación previa» en 360/390/768.
- Hallazgos: 9.2 contiene solo el enunciado de interferencia por parabrisas térmico, sin desarrollo; 9.3 coincide con la lista de modelos fuente; 9.4/9.5 amplían M6 sin duplicación completa; falta en web el paso explícito de seguir el cable del botón de pánico hasta el arnés GPS descrito en Word Parte VII pp.22–23.
- M9 cerrado en fase observacional; no se modificó contenido productivo. M10 abierto para fabricantes, glosario y control documental.

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-07).

## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M10-CIERRE-M11-INICIO-102 (2026-12-07)
- M10 cerrado mediante QA-VIS-079; workflow 47945151004 completado. Evidencia PDF/HTML contextual índices66–73 y94–98 (13 páginas) y web a 360/390/768/1366.
- M10: cinco acordeones, cero imágenes, cero overflow y cero errores JS/consola. Sticky se solapa en móvil/tablet; glosario 10.4 es extenso y genera paneles de 4466/4044 px en 360/390.
- No se identificó fuente directa para 10.1–10.5; índices PDF renderizados pertenecen a contenido M7. M10 cerrado con limitación documental explícita.
- M11 abierto con fuentes GPS Tracker ST.docx y GPS Tracker ST.pdf; comparar unidad de respaldo ST-907, pines, cableado, independencia, imágenes y pruebas.

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-07).

## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M11-CIERRE-M12-INICIO-103 (2026-12-07)
- M11 cerrado mediante QA-VIS-080; workflow 47945668846 completado. Artefacto 16116104021 (SHA-256 91026bdfda8f54b2bcf1bed03733af82ff76abb54b24368303391958a79edf63).
- PDF ST-907: 2 páginas; Word: 3 páginas renderizadas, página 2 en blanco. Web M11: 3 acordeones, 3 imágenes, 4 viewports, cero imágenes rotas, overflow o errores JS/consola.
- Coinciden alcance CrediQ, separación del GPS principal, pinout (86 rojo +12 V; 85 negro GND; 30 verde y 87a azul no utilizados), prefijo R2 y pruebas de monitoreo solo ubicación.
- Hallazgos: diagrama web no muestra etiqueta pin 87a azul que sí aparece en PDF; «\\n» literal en HTML antes de la primera figura; sticky se solapa en 360/390/768; texto justificado se fragmenta en móvil.
- No se modificó contenido productivo. M12 abierto para auditoría de Dashcam JC371 con PDF/Word fuente.

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-07).

## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M12-CIERRE-104 (2026-12-07)
- M12 queda CERRADO mediante QA-VIS-088 tras comparar PDF (15 páginas), Word (16 páginas convertidas) y web en 360/390/768/1366 px.
- Se expandieron 19 acordeones; 29 referencias de imagen, 28 WebP únicos; 0 imágenes rotas, 0 alt ausentes/vacíos, 0 overflow, 0 errores JS/consola y 0 solicitudes fallidas.
- Hallazgos QA-VIS-081–087 registrados: tabla de operación ubicada bajo accesorios; todos los estados LED representados en rojo; numeración duplicada en pasos 1–3; pares de imágenes fuente apilados; figura celular duplicada/pixelada y texto alt repetido; encabezado 4.7 fuera de secuencia; sticky superpuesto en 360/390/768 px.
- Primer artefacto: run 47946450268, artifact 16116716375, SHA-256 8cf1462c565f5428f786b152caf6ab5869191cb1670870ce635a00a93c400f46. Sus capturas corresponden a M12 aunque sus nombres tienen prefijo m11; se corrigió el auxiliar para próximos renders.
- No se modificó el manual productivo ni los documentos fuente. Los hallazgos quedan reservados para una fase correctiva con autorización expresa; la aceptación Beta física sigue pendiente.
- HEAD verificado antes del commit: 62bf8c6986eec29d079fdc18a9d7493d88726894; main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-07).

## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-MAESTRO-105 (2026-12-07)
- Se actualizó `Tareas_activas.md` para apuntar a `Tareas_activas_50.md`, que es el registro vigente tras el cierre M12. El maestro anterior apuntaba incorrectamente a Tareas_activas_39.md y conservaba M2 como tarea actual.
- Auditoría visual M1–M12 cerrada observacionalmente; QA-VIS-081–088 quedan en la auditoría única. Incidencias correctivas y aceptación Beta física siguen abiertas.
- Próxima actividad sin alterar producción: consolidar y priorizar el backlog correctivo. La implementación requiere autorización expresa del responsable.
- Commit anterior de cierre M12: cea02980951467808e233d77b80f34329c767a60. Rama main verificada en 9371492ebe968f9b4f6913d1d6f5e319c5e063e9; no modificada.

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-07).

## MAN-CP-MAN-QA-CORRECTIVO-001-INICIO-106 (2026-12-07)
- Cierre M12 revalidado: run 47948110709 SUCCESS; 4 capturas M12, 0 fallos; artifact 16116703377, SHA-256 43b9ffb68e5672e690fac6a5cd4d4a3918e83d4f2b1931bae10734bcad12e2b1.
- El script auxiliar cambió solo dos literales m11→m12; respaldo temporal exacto y diff revisado, node --check PASS. Sin cambios productivos.
- QA-VIS-089 registra colisiones históricas de IDs 016, 023, 024 y 031; se definieron alias de desambiguación sin renumerar ni borrar historial.
- Siguiente tarea MAN-QA-CORRECTIVO-001: consolidar y priorizar backlog M1–M12, identificar dependencias y validaciones técnicas requeridas. Fase de análisis/planificación solamente; no implementar sin autorización expresa.
- main permanece en 9371492ebe968f9b4f6913d1d6f5e319c5e063e9; no se modificó.

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-07).

## MAN-CP-MAN-QA-CORRECTIVO-001-MATRIZ-107 (2026-12-07)
- Se creó `Matriz_backlog_correctivo_M1-M12.md` con priorización provisional P1–P4, dependencias, validaciones técnicas, hallazgos en espera de fuente y pruebas Beta pendientes.
- `Tareas_activas_51.md` y `Plan_MAN-QA-CORRECTIVO-001.md` continúan en fase de análisis/planificación. No se aplicaron cambios productivos.
- Pendiente: convertir la matriz en tareas atómicas por archivo y preparar lotes de implementación; detenerse antes de editar y solicitar autorización expresa.
- HEAD anterior: e8aef5271e7562318237252e278070654adc389a; main permanece 9371492ebe968f9b4f6913d1d6f5e319c5e063e9.

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-08).

## MAN-CP-MAN-QA-CORRECTIVO-001-ATOMIZACION-108 (2026-12-07)
- Se creó `Lista_cambios_atomicos_MAN-QA-CORRECTIVO-001.md`, desglosando hallazgos por archivo, IDs, dependencias y secuencia de lotes.
- La matriz M1–M12 y la lista atómica se consideran entregables de análisis completados; la matriz sigue siendo provisional hasta revisar decisiones técnicas y dependencias con el responsable.
- Pendiente: validar decisiones técnicas P1, construir lotes finales y solicitar autorización antes de modificar producción. No hubo cambios productivos.
- HEAD anterior: f5d262c2246222784636eca25cfcf2cb296f0d07; main continúa sin cambios.

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-08).

## MAN-CP-MAN-QA-CORRECTIVO-001-LOTES-109 (2026-12-07)
- Se completó la propuesta de lotes 0–4 en `Plan_MAN-QA-CORRECTIVO-001.md`: decisiones técnicas, modelos/conexiones, contenido/medios, UX compartida y Beta.
- `Tareas_activas_51.md` marca como preparados matriz, lista atómica y lotes propuestos. No se modificó producción.
- Estado de salida de esta fase: backlog desambiguado y planificado; implementación bloqueada hasta autorización expresa y resolución de decisiones P1.
- HEAD anterior: ab57b03c0431fdbc7944dcb71bf306278e28fe9c; main sin cambios.

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-08).

## MAN-CP-MAN-QA-CORRECTIVO-001-RECONCILIACION-110 (2026-12-07)
- QA-VIS-090 registra una contradicción de fuente y web sobre ubicación de montaje JC371: «inferior central» en PDF p.7/Word p.8 frente a «superior central detrás del retrovisor» en diagrama y paso 6 PDF p.9/Word p.10.
- Se añadió la decisión P1 a la matriz, lista atómica, plan y pruebas Beta. No seleccionar una ubicación por inferencia.
- Se reconciliaron planes heredados: MAN-UX-TEST-086/UX013, revisión manual de grupos de imágenes, privacidad de image11, MAN-UX-EDT-141 y recursos OEM M10 pendientes. MAN-UX-SAFETY-011 y MAN-ELECTRICAL-CONTENT-102 están cerradas; no reabrir.
- No se modificó producción. La fase sigue en análisis/planificación, pendiente de validación técnica y autorización expresa.
- HEAD anterior: 0c1c5dded1995725b0557fd6e10047a0c55217cc; main permanece sin cambios.

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-08).

## MAN-CP-MAN-QA-CORRECTIVO-002-PLAN-112 (2026-12-07)
- **Tarea realizada:** MAN-QA-CORRECTIVO-002. Se convirtió la auditoría QA-VIS-001–090 en tareas ejecutables, agrupadas por paquetes A–G, con archivos, acciones, dependencias y criterios de aceptación.
- **Plan creado:** `Plan_MAN-QA-CORRECTIVO-002.md`, fases 0–7: decisiones técnicas; UX transversal; M1; M2; M3–M5; M6–M10; M11–M12; Beta/accesibilidad.
- **Backlog:** `Backlog_ejecutable_QA_VIS_001-090.md`. Los registros de proceso/evidencia/cierre no se convirtieron artificialmente en defectos; alias QA-VIS-016/023/024/031 conservados.
- **Archivos de gestión actualizados:** `Tareas_activas_52.md`, `Tareas_activas.md`, `CHANGESLOGS.md`. Sin cambios productivos ni modificaciones a Word/PDF fuente.
- **Siguiente tarea:** MAN-CORR-A02 — inspeccionar y corregir el solapamiento del control sticky «Contenido» con encabezados en móvil/tablet. Antes de editar: auditar selectores y módulos afectados, crear respaldos exactos, preparar checkpoint de inicio y aislar el cambio.
- **Estado:** planificación completada; implementación aún no iniciada. Las decisiones técnicas de conexiones/medición/soldadura/Smart Key/alternador/JC371 siguen bloqueadas individualmente hasta validación autorizada.
- **HEAD anterior:** a0caa44815a63a8c3c9d6837f5ffabff2297c0d8. `main` debe permanecer en 9371492ebe968f9b4f6913d1d6f5e319c5e063e9.

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-08).

## MAN-CP-MAN-QA-CORRECTIVO-002-TRAZABILIDAD-113 (2026-12-07)
- **Ajuste realizado:** se fortaleció la matriz de trazabilidad del backlog para mostrar cada identificador QA-VIS-001–090 de forma individual, no solo mediante rangos abreviados.
- Se conservaron las colisiones como alias: QA-VIS-016-M4/M5, QA-VIS-023-HALLAZGO/EXTRACCION/MATRIZ, QA-VIS-024-CONTENIDO/OBSERVACIONES y QA-VIS-031-CAPTURAS/METODOS.
- Se distinguieron defectos accionables de registros de procedimiento, evidencia y cierre observacional; no se generaron tareas correctivas ficticias.
- **Tarea principal:** MAN-QA-CORRECTIVO-002, backlog y plan por fases.
- **Siguiente tarea:** MAN-CORR-A02, inspección focalizada y corrección del solapamiento sticky/encabezados en móvil/tablet, con respaldo y checkpoint de inicio antes de modificar código.
- HEAD anterior: 7c6b8826839f3b6390f631e0fe4f21956a932c01; main permanece intacta.

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-08).

## MAN-CP-MAN-CORR-A02-INICIO-114 (2026-12-07)
- **Tarea:** MAN-CORR-A02, Fase 1 UX transversal, corrección del solapamiento del control sticky «Contenido» con encabezados en móvil/tablet.
- **Autorización:** recibida del responsable al indicar «Bien, continua» después de que MAN-CORR-A02 fuera identificada expresamente como siguiente tarea.
- **Auditoría completada antes de editar:** QA-VIS-070–080 y QA-VIS-087 documentan el solapamiento en módulos 2–12, viewports 360/390/768 px; en 1366 px no aparece el control ni el defecto.
- **Causa localizada:** `assets/css/style.css` línea 17 aplica `position:sticky; top:8px` a `.manual-nav-toggle` en móvil/tablet; el documento conserva `scroll-padding-top:1rem` en la línea 1 y no define margen de desplazamiento para destinos internos. `assets/js/navigation.js` líneas 145–180 utiliza `scrollIntoView({block:"start"})`; los IDs de acordeones se asignan dinámicamente y los paneles/encabezados tienen IDs directos. El destino queda alineado en el borde superior y pasa debajo del control sticky.
- **Alcance aprobado:** corrección CSS localizada para reservar un margen superior de desplazamiento en encabezados/targets internos de módulos; no cambiar JavaScript, contenido técnico, navegación de hash, ni la portada.
- **Archivos auditados:** `assets/css/style.css` (376 líneas, SHA `1f0e46677acdb6e7dc0b67785c6d57c8e278d8d7`); `assets/js/navigation.js` (456 líneas, SHA `fab8baeb9a876f85f33ad8676973b6a1bedcfcbf`); módulos 1, 2, 3, 9, 11 y 12 confirman estructura común del control y del contenedor.
- **Respaldo previo a cambios:** pendiente de crear inmediatamente antes de modificar el CSS; no se versionará.
- **Pruebas disponibles:** inspección de evidencia QA previa en 360/390/768/1366 px; no se ejecutarán suites automatizadas. La vista previa visual real queda pendiente si no hay navegador disponible en el entorno de edición.
- **Tarea realizada en este commit:** auditoría focalizada, diagnóstico de causa y checkpoint de inicio; todavía no se modifica código.
- **Siguiente paso inmediato:** crear respaldo exacto de `style.css`, aplicar regla de `scroll-margin-top` solo a destinos internos del contenido de módulos en ≤850 px, comparar el diff y realizar Code Review.
- **HEAD anterior:** c132b9b42874f5989eb90efdb8c3e513fec2554d. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-08).

## MAN-CP-MAN-CORR-A02-IMPLEMENTACION-115 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A02 — se implementó una corrección CSS focalizada para el solapamiento sticky/encabezados en móvil/tablet.
- **Archivo:** `assets/css/style.css`; se añadió una única regla dentro de `@media(max-width:850px)`: `.manual-layout .container>header[id],.manual-layout main [id],.manual-layout main .accordion{scroll-margin-top:4.5rem}`.
- **Respaldo exacto:** SHA `1f0e46677acdb6e7dc0b67785c6d57c8e278d8d7`; comparación PASS, 376→377 líneas y ninguna otra diferencia.
- **Code Review estático:** PASS; targets cubiertos incluyen encabezado, IDs de contenido y acordeones dinámicos. No se modificó JS, HTML, portada ni estilos de escritorio.
- **Limitación:** inspección visual real en navegador pendiente por falta de navegador/previsualizador integrado. No declarar aceptación visual ni PASS en 360/390/768/1366 hasta verificar.
- **Siguiente tarea:** MAN-CORR-A01 — sincronizar navegación activa con scroll, después de completar la inspección visual pendiente de A02. Mantener A02 abierto solo para esa verificación visual.
- **HEAD anterior:** 12394a0dab8e7690df21f28bce0fd899d0deccaf. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).

> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-08).

## MAN-CP-MAN-CORR-A02-PREVIEW-116 (2026-12-07)
- **Ajuste de precisión:** el offset CSS se afinó de 4.5rem a 3.5rem porque el documento ya aporta `scroll-padding-top:1rem`; el offset combinado queda en 4.5rem (72 px), evitando espacio superior excesivo.
- **Previsualización:** mockup local con estructura y reglas CSS relevantes, Playwright 1.57.0 / Chromium 144.0.7559.96.
- **Viewports:** 360×800, 390×844, 768×1024 y 1366×900. Targets: accordion, panel y encabezado. En 360/390/768, target y=72.2 px; borde inferior del sticky y=56.4 px; cero intersecciones. En 1366 el botón no aparece.
- **Inspección visual:** capturas 390×844 y 768×1024 revisadas. Es un mockup focalizado, no una captura del sitio completo; falta confirmación integrada porque el navegador local no pudo resolver acceso a GitHub por red.
- **Estado:** regla ajustada; mockup PASS; inspección del sitio completo pendiente. No se declara aceptación integrada total.
- **Siguiente tarea:** MAN-CORR-A01 — sincronizar navegación activa con scroll, con auditoría y checkpoint de inicio separados.
- HEAD anterior: 08138048eabbebd9dd800518c65d92776983ef52. main sin cambios.
