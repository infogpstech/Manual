# Tareas activas — continuación 4

Fecha de actualización: 2026-12-08.
Rama: `redesign/manual-ux-2026-11-30`.
Checkpoint: `MAN-IMPL-M1-M12-003`.

## MAN-M12-VISUAL-002 — figura del limpiaparabrisas

- Estado: COMPLETADO.
- El cotejo con la guía OEM confirma que `dashcam_9c5d15ec16c5277e.webp` corresponde a la imagen 20 y acompaña la indicación sobre parabrisas/limpiaparabrisas de vehículos grandes. El alt actualizado describe el diagrama real y la ubicación web coincide con la fuente.

## BLK-016 — recuperación selectiva de fuentes OEM y medios

- Estado: MÉTODO RESUELTO.
- Se recuperó `fuentes-texto-trazabilidad.zip` para localizar y cotejar texto de las partes Word I–VII y las guías ST-907/JC371. Para comprobar medios se extrajeron únicamente las imágenes necesarias de `fuentes-extraidas.zip`; no se usó el resultado de pruebas de Actions como criterio de aceptación.
- Este método permitió confirmar el pinout ST-907, la figura JC450 y la figura de limpiaparabrisas JC371. Para futuras consultas, buscar primero en el paquete de texto; descargar el paquete grande de medios solo cuando una imagen concreta sea crítica y extraer únicamente los archivos requeridos.


## MAN-M2-SOURCE-001 — ubicación y servicio de micrófono

- Estado: COMPLETADO.
- Part VI confirma compatibilidad GV300W/GV310LAU y conexión: rojo a MICP, dorado a AGND.
- Part VII confirma dos ubicaciones: esquina superior izquierda del parabrisas y panel central de la luz de cabina; exige ocultamiento, fijación firme, captación adecuada, instalación a solicitud del cliente y confidencialidad.
- Las imágenes web de ambas ubicaciones coinciden con los recursos originales image1/image2 de Part VII.
- Advertencia de airbags y validación por vehículo conservada.
- Auditoría: `Auditoria_MAN-M2-PERIF-001.md`.

## MAN-M10-SOURCE-001 — trazabilidad de fabricantes

- Estado: PARCIAL.
- Parte V menciona Audi, Volkswagen, Mercedes-Benz y BMW en el contexto de bombas de combustible con alimentación temporizada.
- Parte VI menciona BMW, Mercedes-Benz y Porsche en la recomendación de no intervenir sistemas de bloqueo sin método comprobado.
- No se localizaron Toyota/Lexus ni Mini en el texto extraído de las partes I–VII. Se aclaró en M10 que los tres apartados son precauciones generales, no procedimientos por marca/modelo ni sustituyen documentación OEM; no incluyen instrucciones de conexión.
- No se eliminaron esos apartados sin autorización; mantener la revisión abierta hasta confirmar si son ampliaciones aprobadas o deben retirarse.


## MAN-IMPL-M1-M12-005 — M7 (2026-12-08)

- Estado: IMPLEMENTADO; QA focalizado pendiente.
- M7-IMG-011: se retiraron del bloque posterior Honda la repetición textual y la figura Ford WEBP mal asignada. Se conserva la imagen Honda correcta en «Sistema EFI» y la fotografía PNG del ejemplo Ford.
- No se eliminaron archivos de assets ni se modificó CSS.
- Verificación estática: 1 referencia Honda correcta, 0 referencias al WEBP Ford incorrecto, 1 referencia PNG Ford y texto «Relé frente a fusible» conservado.
- Pendiente independiente: comparación del PNG Ford (4,045,294 bytes) con el WEBP (119,906 bytes); el payload PNG no pudo visualizarse por el límite de transporte.


## MAN-IMPL-M1-M12-005B — continuidad M3/M12 (2026-12-08)

### M3 — auditoría visual y editorial
- Estado: PARCIAL.
- Página 23 inspeccionada: dos fotos separadas (saludo y entrega de llaves); HTML conserva dos SVG separados en el mismo orden.
- Pendiente: captura real del módulo en escritorio/móvil para revisar límites de recorte, escala y flujo responsive. No declarar PASS sin render.
- MAN-M3-EDIT-001: dos encabezados principales comparten numeración 3.1.3. Confirmar numeración exacta en Parte III antes de modificar.

### M12 — privacidad de orden de trabajo
- Estado: PARCIAL — la presentación web está enmascarada, pero el recurso original permanece accesible en assets.
- El SVG oculta identidad, contacto, vehículo, seriales y SIM/IMEI; conserva etiquetas y campos. Para cerrar privacidad se necesita reemplazar/retirar la copia pública del original mediante una vía binaria segura o confirmar que los datos son ficticios.


## MAN-QA-EXPECTATIONS-001 — sincronización de pruebas con estructura vigente (2026-12-08)

- M7: cuatro secuencias reales con 4/3/2/4 figuras; la prueba esperaba tres grupos 4/2/4 y una figura .m7-relay-fuse-photo ya retirada. Se ajustó la expectativa y se añadió verificación de una imagen Honda correcta y cero WEBP Ford mal asignado.
- M6: inventario real de ocho imágenes (seis recursos formativos y dos iconos triangulares); la prueba esperaba siete. El resto de las comprobaciones pasó en siete viewports.
- M12: el único alt vacío pertenece al icono decorativo warning-icon dentro de .warning-box con texto Precaución. Se permite alt vacío únicamente en ese caso; no se relaja el criterio para imágenes informativas.
- M10: quedan tres acordeones formativos después de retirar control documental y glosario duplicado; la prueba esperaba cinco. El test de runtime informó tres IDs únicos y cero incidencias.
- Cambios en scripts/workflow: .github/workflows/qa-visual-manual.yml, scripts/qa/m6-visual-layout.cjs, scripts/qa/m12-structure-visual.cjs y scripts/qa/navigation-manual.cjs.
- Estado: correcciones de expectativas implementadas; re-ejecución automática pendiente. No declarar PASS hasta obtener el nuevo resultado.


## MAN-IMPL-M11-IMG-002 — referencia del arnés ST-907 (2026-12-08)

- Estado: IMPLEMENTADO; QA posterior pendiente.
- Se integró imagen st907_referencia_arnes2.png en el acordeón 11.2, después de la tabla de pines. Alt y pie identifican el pin 87a en azul.
- No se asigna función a los pines 30/87a; se conserva la advertencia de verificar la variante exacta.
- Cotejo Word/PDF: no existe fotografía frontal/posterior adicional; se cierra ese pendiente como no aplicable. La web contiene la vista del dispositivo, el arnés y el formulario fuente.


## MAN-QA-EXPECTATIONS-002 — conteo de acordeones por módulo (2026-12-08)

- Run 48153543327: M7 tiene cinco acordeones y M10 tres; la prueba corregida anterior aplicó el valor 3 a ambos módulos.
- Se ajustó navigation-manual.cjs a expectativas específicas: M6=7, M7=5 y M10=3. No se modificó el HTML de los acordeones ni sus relaciones ARIA.
- Re-ejecución automática pendiente; el run anterior no se declara PASS.


## MAN-IMPL-M11-SOURCE-003 — cierre de paridad visual y pinout (2026-12-08)

- Estado: presencia de imágenes completa; fidelidad de disposición pendiente. El cotejo detectó que la fuente muestra dispositivo y arnés lado a lado, mientras la web los apilaba en escritorio.
- La fuente Word/PDF contiene una vista del dispositivo, una imagen del arnés y el formulario; no existe foto frontal/posterior adicional. Se cierra el pendiente anterior como no aplicable.
- Pinout corregido: pin85 negro GND; pin86 rojo +12 V; pin30 verde no se utiliza. PDF presenta pin87a azul junto a «No se utiliza»; Word no incluye esa línea. Discrepancia registrada.
- Privacidad de st907_orden_trabajo.webp abierta: formulario rellenado con datos de vehículo e identificadores; autenticidad no confirmada y archivo original público. Confirmar datos ficticios o anonimizar y resolver acceso al original.


## MAN-QA-ACCESSIBILITY-003 — corregir expectativa M10 (2026-12-08)

- M10 no contiene tablas; conserva tres acordeones. Se eliminó la expectativa obsoleta de diez celdas en la prueba de contraste.
- El escaneo axe-core registró cero violaciones en 28 exploraciones. Permanecen incomplete color-contrast y frame-tested para revisión manual.
- Estado: corrección implementada; re-ejecución pendiente.


## MAN-M10-TRACE-002 — índice de fuentes y búsqueda de trazabilidad (2026-12-08)

- Estado: EN CURSO.
- Se confirmó que el conjunto de páginas 66–73 pertenece a M7 y 94–98 a M3; no utilizarlo como fuente M10.
- Se amplió el extractor para crear source_index.json/md con hashes, páginas PDF, métodos OCR, párrafos/tablas DOCX y medios.
- Próximo paso: ejecutar extracción [parity-only], buscar VAG/Audi/VW/Seat, Toyota/Lexus y BMW/Mini en todos los textos y registrar página exacta. No añadir recursos por inferencia.


## MAN-M11-LAYOUT-004 — disposición de figuras fuente ST-907 (2026-12-08)

- Estado: IMPLEMENTADO; inspección visual post-cambio pendiente.
- Las figuras del dispositivo y arnés se agruparon en una disposición de dos columnas antes del texto, como en Word/PDF p.1; en móvil se apilan sin scroll horizontal.
- Verificar visualmente tamaño relativo, proporción, orden y alineación en 390 y 1366 px antes de cerrar.


## MAN-M11-LAYOUT-005 — restituir composición visual de la fuente (2026-12-08)

- Objetivo: corregir la disposición introducida por MAN-M11-LAYOUT-004 tras comprobar que la interpretación «dos columnas lado a lado» no coincide con PDF/Word p.1.
- Fuente: `GPS Tracker ST.pdf` p.1 y `GPS Tracker ST.docx` p.1; artifact de cotejo 16213143111.
- Requisito: mostrar la vista del dispositivo junto al texto introductorio/recomendaciones; colocar el diagrama del arnés debajo de ese bloque, centrado y con sus etiquetas. Mantener los recursos originales, sus proporciones, alt y pies informativos.
- Responsive: escritorio permite ajuste de texto sin reducir excesivamente el dispositivo; móvil apila en el orden fuente sin anteponer el arnés al texto. Evitar overflow y cajas de altura forzada.
- Restricciones: no alterar el pinout, la tabla, los textos de seguridad ni la discrepancia documental PDF/Word del pin 87a. No editar los documentos fuente.
- Criterios de aceptación: comparación lado a lado con renders PDF/Word y web a 390/768/1366 px; posición y orden fuente reproducidos; tamaño relativo razonable; ambas imágenes cargan una vez; alt presente; cero overflow/errores; inspección manual de capturas. Code Review y QA posterior obligatorios.
- Respaldo previo obligatorio: conservar blobs exactos del HTML y CSS antes de modificar. El respaldo de la implementación actual es el HEAD auditado `b358f0354809364ba13e4d6968cb2b957048deec`; no reutilizar el backup anterior a MAN-M11-LAYOUT-004 como sustituto de la versión actual.


### MAN-M11-LAYOUT-005 — implementación inicial
- Estado: IMPLEMENTADO; QA renderizado/Code Review pendientes.
- El dispositivo acompaña el bloque introductorio; el arnés se presenta debajo del bloque 11.1, en el orden observado en PDF/Word p.1.
- No se modificaron tabla de pines, advertencias ni recursos originales.
- Pendiente: inspección comparativa en 390/768/1366 px y validación del flujo responsive.


### MAN-M11-LAYOUT-005 — cierre de composición
- QA render PASS, run 48159504758, artifact 16213064155; cuatro viewports, cuatro imágenes, cero rotas/overflow/errores.
- PDF/Word p.1 cotejados: dispositivo junto al texto; arnés debajo del bloque 11.1. Web conserva orden y proporción.
- HTML5/CSS conformance PASS; Code Review PASS. Cierre del alcance visual.
- Privacidad del formulario de orden de trabajo sigue como pendiente independiente.

### MAN-M10-TRACE-002 — trazabilidad de fabricantes
- Extracción completa de PDF y Word Partes I–VII revisada desde artifact 16214746499.
- Parte V p.82 / PDF p.66: Audi, Volkswagen, Mercedes-Benz y BMW, contexto M7.
- Parte VI p.34 / PDF p.75: BMW, Mercedes-Benz y Porsche, contexto M9.
- Toyota, Lexus, Mini y Seat no localizados en texto fuente. No retirar ni modificar las ampliaciones sin decisión editorial.
- El render M10 se ajustó a páginas contextuales 66 y 75; esperar resultado del run 48160079099. No añadir imágenes de M7/M9 a M10.


### MAN-M10-TRACE-002 — resultado de render y trazabilidad
- QA render actualizado PASS: run 48160079099, artifact 16214258110; páginas contextuales 66/75 renderizadas; M10 en 360/390/768/1366 px, tres acordeones, sin imágenes/tablas, cero overflow/roturas/errores.
- No se identifican figuras fuente omitidas de M10; las páginas anteriores 66–73/94–98 mezclaban contenido de M7/M3.
- Trazabilidad editorial parcial: Toyota/Lexus/Mini/Seat sin mención fuente localizada; VAG y BMW aparecen en otros módulos. No retirar contenido sin decisión.


### MAN-M12-VISUAL-001 / MAN-M12-VISUAL-003 — cierre de cotejo gráfico
- Estado: CERRADO para correspondencia, cobertura, orden y presentación de figuras.
- Medios Word image2–25, image27, image30, image32 presentes; image31 se muestra en SVG accesible con máscaras. image1 es icono PDF, image26 marcador diminuto, image33 logo duplicado sin referencia de párrafo.
- QA run 48159504574 artifact 16214002891 PASS en 390/768/1366: 28 imágenes, cero rotas/alt ausentes/overflow/errores; parejas responsive 1/2/2 columnas y tabla LED desplazable.
- Pendiente independiente: MAN-M12-PRIVACY-001 PARCIAL, porque el original de orden de trabajo sigue accesible en assets por URL directa aunque esté enmascarado en la página.


### MAN-M2-PERIF-QA-001 / MAN-M2-PERIF-QA-002 — cierre de cotejo y QA visual
- Estado: CERRADO para contenido fuente y presentación visual.
- Part VI/VII cotejadas: GV300W/GV310LAU; rojo MICP pin 1, dorado AGND pin 2; dos ubicaciones ilustradas como referencias sujetas a evaluación del vehículo; confidencialidad y solicitud del titular conservadas.
- QA run 48162302164 artifact 16219375298 PASS en ocho anchos (320–1440 px): 37 imágenes cargadas, 18 figuras/7 galerías, cinco imágenes de micrófono visibles, cero overflow/errores.
- El artefacto anterior con cajas blancas se descarta como evidencia incompleta; el nuevo fullPage muestra las imágenes cargadas.
- Sin cambios productivos M2. No aplicar ubicaciones como regla universal ni extrapolar pinout a otras revisiones.


## MAN-M3-SOURCE-CROPS-001 — QA comparativo cerrado (2026-12-08)

- Estado: CERRADO para correspondencia, recorte y presentación responsive de las fotografías de recepción p.23 y probador p.34.
- Evidencia: run `48162724041`, artifact `16217406698`; PASS en siete viewports (320–1440 px), capturas fuente y web inspeccionadas manualmente.
- Se conserva abierto MAN-M3-EDIT-001 por numeración duplicada pendiente de cotejo exacto con Word Parte III. No cambiar la numeración por inferencia.

## MAN-M2-EDIT-001 — metatexto detectado

- Estado: ABIERTO para fase de corrección autorizada.
- M2 §2.3.3 contiene «La Parte VI menciona como compatibles…». Conservar los modelos y la condición de compatibilidad, pero eliminar la referencia metatextual al documento fuente en una fase posterior.


## MAN-AUDIT-M1-M12-RESTART-001 — reinicio de auditoría visual completa desde M1
- Estado: EN CURSO; M1 iniciado.
- Alcance: volver a comparar cada módulo del 1 al 12 con PDF/Word y HTML fuente; revisar imágenes fuera de contexto, orden, posición respecto del texto, tamaño, proporción, alineación, recortes, iconos, tablas, títulos, navegación y scroll horizontal en móvil/escritorio.
- Los resultados de auditorías anteriores se conservan como antecedentes, pero no se consideran aprobación de este recorrido nuevo.
- Restricción de fase: solo observación, comparación visual y registro; no editar contenido, HTML, CSS, JS ni medios productivos durante la auditoría.
- Requisito de implementación: trasladar el glosario desde M1 al final del manual web, después de M12, manteniendo navegación y anclas. Implementado en M1.
- Términos nuevos: ACC, accesorios, ignición (IGN), START (aclarar que «STAR» se normaliza si el responsable se refiere a START) y SHOCK (apagado mediante halar un cable designado; no generalizar el método ni inventar un mecanismo).
- M1: revisión focalizada identificó tres iconos de aviso y ningún otro recurso `img`; glosario trasladado al final de M12 con cinco términos nuevos. Pendiente inspección visual responsive final. Auditoría: `Auditoria_visual_integral_MAN-M1-M12_RESTART-001.md`.
- Criterios de avance: completar un módulo, registrar hallazgos y tareas, luego pasar al siguiente. No declarar módulo aprobado sin evidencia visual comparativa.


### MAN-M1-GLOSSARY-END-001 — implementación completada
- Estado: IMPLEMENTADO; revisión visual responsive focalizada pendiente.
- El glosario completo se retiró de M1 y se añadió después de «Consideraciones finales» en M12, conservando la tabla original.
- Términos agregados: ACC (accesorios), Accesorios, Ignición (IGN), SHOCK (ahogador) y START (arranque).
- El índice lateral identifica el nuevo acordeón como tema final de M12 mediante el comportamiento existente de `navigation.js`; no se modificó el script de navegación.
- Próximo paso: revisión visual focalizada y continuidad con M2, especialmente imágenes fuera de contexto y scroll horizontal.


## MAN-M1-IMG-001 — cierre de iconografía y alcance visual (2026-12-08)
- Tres iconos de aviso M1: dos amarillos para notas importantes y uno rojo para riesgo eléctrico. QA 48162724041 midió 34×37 px con proporción natural; sin imágenes rotas/alt ausentes ni overflow. El commit de traslado del glosario no cambió estos recursos.
- Fuente HTML p.5–8 no es utilizable para figuras (marcadores en blanco); se utilizó Word Parte I y no se identificaron figuras técnicas dentro del contenido M1. Cotejo de iconos CERRADO; cotejo textual integral PARCIAL.
- «Use siempre Add-a-Fuse» continúa pendiente de decisión técnica/editorial.

## MAN-QA-EXPECTATIONS-003 — M12 acordeón adicional
- Tras mover el glosario al final de M12, el script dedicado esperaba 19 acordeones y encontró 20 en cuatro viewports. El job de estructura/figuras M12 pasó y las capturas muestran la tabla final sin overflow.
- Clasificación: expectativa obsoleta; ajustar el conteo en fase autorizada de herramientas, sin revertir el glosario.


## MAN-IMG-LAYOUT-004 — algoritmo común de distribución responsive
- Fecha: 2026-12-08. Fase: implementación focalizada transversal iniciada desde el cotejo M2.
- Estado: IMPLEMENTACIÓN EN RAMA; revisión renderizada pendiente.
- Requisito: calcular el ancho útil desde el contenedor real del contenido (ya descontados panel lateral, márgenes, padding y gaps del layout); no utilizar el ancho bruto del viewport.
- Regla: si el ancho de presentación natural supera 65% del espacio útil, centrar la imagen al 80%; si supera 50% y no excede 65%, limitarla al 50%; si ocupa 50% o menos, conservar su escala y distribuir las imágenes consecutivas en filas cuyo ancho total no supere 95%, incluidos los gaps.
- Infografías, formularios/órdenes de trabajo y órdenes de instalación: permitir altura máxima de 90vh y conservar proporción.
- Eliminar el desplazamiento horizontal interno de galerías de imágenes; no eliminar, sustituir ni reordenar recursos.
- Archivos: assets/js/image-layout.js y assets/css/style.css. Respaldos exactos registrados como blobs Git en checkpoint.
- Inspección M2: siete galerías/18 figuras según QA previo; no se acreditó paridad completa con la fuente en esta sesión. Se utiliza M2 como primer módulo afectado por la regla común. Revisar también M5 y M7, donde existen mediciones históricas de galerías desbordadas.
- QA pendiente: previsualización Chromium en 320/390/768/1024/1440 px; revisar distribución, centrado, altura de infografías, cero scroll horizontal del documento y de las galerías, orden y proporción de cada figura. No declarar PASS hasta inspección de capturas.

- Revisión estática adicional MAN-IMG-LAYOUT-004A: corregido el doble escalado de figuras grandes y establecido límite del 95% para filas de figuras medianas/pequeñas. Chromium pendiente.

- MAN-IMG-LAYOUT-004B: corregida la sintaxis detectada en revisión y actualizado el ResizeObserver para recalcular la clasificación y el ancho máximo de las filas. Compilación sintáctica JavaScript PASS; render Chromium pendiente.


## MAN-IMG-LAYOUT-004C — expectativa M7 alineada con fuente (2026-12-08)
- Se actualiza el QA M7: la secuencia GV58LAU debe mostrar la imagen general antes de los dos detalles; no se exige una sola fila en escritorio. Se verifica orden, wrapping y ausencia de scroll interno (`scrollWidth <= clientWidth`).
- Backup del workflow `.github/workflows/qa-visual-manual.yml`: blob `f796f3e0578c6422b57996296ae12156d7bb9b4a`.
- La prueba anterior falló por esperar todos los elementos en una misma fila, contrario a la fuente p.45. Se conserva el resto de aserciones.


## MAN-IMG-LAYOUT-004D — actualización de prueba de navegación
- El único fallo de navegación 48168123100 fue una expectativa antigua que exigía scroll horizontal también en la secuencia de imágenes del mockup. La norma vigente permite scroll en tablas, no en grupos de imágenes.
- La prueba ahora verifica `table=true` y `sequence=false`. Backup `scripts/qa/navigation-manual.cjs` blob `cea77ee2f582811ee2991d8c50ffc85d9519370e`.


## MAN-IMG-LAYOUT-004E — preservar ancho natural Volvo M7
- QA M7 run 48169423135: el nuevo layout eliminó scroll y mantuvo la composición; el único fallo fue ampliar una figura de 432 px naturales a 442 px en 1024 px.
- CSS específico añadido al final para limitar a 432 px (`width:auto!important; max-width:432px!important`). Backup CSS blob `fd34d795ea9e28689d4bab1c2f783a1ea52e9a4e`; re-test pendiente.


## MAN-IMG-LAYOUT-004F — M4 y M7 QA responsive
- M4: el job 48169423135 falló solo porque el test exigía una región desplazable (`role=region`, `tabIndex=0`, `overflow:auto/scroll`). El layout nuevo es un grupo estático accesible (`role=group`, aria-label, sin tab stop y sin scroll); se alinea la prueba y se verifica `scrollWidth <= clientWidth`.
- M7: se limita también el contenedor de la figura Volvo a 432 px, además de la imagen.
- Backups: `scripts/qa/m4-visual-layout.cjs` blob `8c28d48aff2ecda5fc78d851792f2d13a4832497`; `assets/css/style.css` blob `e7e60b14f5f0ad07d83814b93c9edd1106f033d9`. Re-test pendiente.


## M7-IMG-007 — cierre de correspondencia fotográfica (2026-12-08)
- Word Parte V image8.jpeg (párrafo55, 1626×3629) corresponde a `assets/images/m7_bomba_fusible_parte_posterior.jpeg`, mismo contenido y dimensiones naturales.
- HTML M7 la referencia una vez; QA 484 confirma carga en ocho viewports, alt y cero overflow. CERRADO en cuanto a presencia/posición fuente. El nombre `m7_fusilera_reles_foto_fuente.png` del registro anterior se corrige al nombre productivo real.


## MAN-IMG-LAYOUT-004G — corrección de overflow M7 móvil
- QA M7 run 48170247150: 320/360/390/430 px presentaban overflow por mantener la imagen Volvo a 432 px aunque el viewport era menor. Se conserva el límite de 432 px en el contenedor y se establece `max-width:100%` en la imagen para que reduzca en móvil.
- Backup CSS blob `893ae7c4ea177ad60414ef7dfc28576bc9dff408`; re-test pendiente.


## MAN-AUDIT-M1-M12-RESTART-001 — avance M1 (2026-12-08)

- Estado: AUDITORÍA DE FUENTES PARCIAL; comparación renderizada pendiente.
- Se confirmó el mapa fuente p.5 introducción, p.6 presaberes, p.7 conocimientos/habilidades y p.8 términos/glosario. El glosario sigue al final de M12.
- M1 web contiene tres iconos de aviso dentro de sus bloques; no hay figuras técnicas independientes en el contenido fuente HTML p.5–8. No se modificó contenido productivo.
- Se amplió \`.github/workflows/qa-source-visual-m1.yml\` para generar renders PDF/Word y capturas web M1 escritorio/móvil con métricas de imagen y overflow.
- Próximo paso: revisar visualmente los artefactos de fuente y web; registrar cualquier diferencia demostrada, implementar solo las correcciones necesarias y cerrar M1 antes de pasar a M2.


### MAN-AUDIT-M1-M12-RESTART-001 — ajuste del render web
- Run 48171075775, job render-m1-web: FALLÓ por sintaxis del script de captura (plantilla literal escapada); no se produjo evidencia ni se declara QA.
- Se corrige el nombre de captura por concatenación de cadenas. Repetir el workflow y revisar el artefacto antes de cerrar M1.


### MAN-AUDIT-M1-M12-RESTART-001 — resultado renderizado M1
- Run 48171276953: PDF p.5–8, Word Parte I p.6–9 y web M1 desktop/móvil generados; inspección de fuente confirma cero figuras técnicas fuente en M1.
- Tres iconos web cargados y contextualizados; 34×37.11 px, proporción preservada, cero overflow de página en 1366/390 px. Scroll de tabla interno en móvil.
- No se modifica HTML/CSS productivo por imágenes ausentes o fuera de lugar; pendiente revisar capturas individuales de los bloques de advertencia antes de cerrar M1.
- Se retirará del workflow M1 el job que renderizaba PDF p.32–33 y Word Partes III/VI/VII por no corresponder a este módulo.


## MAN-AUDIT-M1-M12-RESTART-001 — M1 CERRADO (2026-12-08)

- [x] Comparar PDF páginas 5–8 y Word Parte I páginas 6–9 con M1 web.
- [x] Inspeccionar todas las páginas fuente: no hay fotografías, diagramas ni figuras técnicas independientes que falten en M1 web.
- [x] Verificar tres iconos web: dos amarillos y uno rojo; todos cargan, permanecen dentro de su bloque y conservan proporción (34×37.11 px; error 0.00029).
- [x] Capturas Chromium escritorio 1366 px y móvil 390 px; cero overflow horizontal del documento y cero errores de consola.
- [x] Capturas viewport individuales confirman visibilidad de los tres iconos; el control sticky no los cubre en la vista normal.
- [x] Tabla móvil con scroll interno 520/308 px, sin overflow del documento.
- [x] Confirmar glosario como último acordeón de M12, con 36 términos.
- Resultado de implementación: no se modificó HTML/CSS/JS productivo porque no se demostró omisión ni desplazamiento de figuras fuente.
- Evidencia final: run 48172180752; artefactos fuentes 16221484027 y web 16220694440.
- Próximo módulo: M2 — modelos de GPS y sus funciones; revisar las dos imágenes de modelos, evitar duplicados y verificar disposición horizontal sin overflow.


## MAN-AUDIT-M1-M12-RESTART-001 — M2 en implementación (2026-12-08)

- Fuente HTML página 9 cotejada con el grupo inicial de modelos.
- Hallazgo: \`m1_modelos_de_gps_y_sus_funciones_1.png\` estaba duplicada en dos recortes; la secuencia horizontal cortaba el CalAmp en escritorio y requería desplazamiento en móvil.
- Implementación: el grupo queda con dos imágenes completas, \`_1.png\` y \`_2.png\`, una sola referencia por recurso, en cuadrícula estática 2:1 sin recorte ni scroll.
- QA M2 ampliado para verificar las dos imágenes, su proporción y ausencia de overflow interno/global en 8 anchos.
- Próximo paso: ejecutar Actions, inspeccionar capturas 390/1440 y corregir cualquier diferencia demostrada antes de cerrar M2.


### MAN-AUDIT-M1-M12-RESTART-001 — M2, segundo grupo de modelos (2026-12-08)

- También se detectó scroll horizontal en el grupo GV300W/GV310LAU/GV58LAU/GV75W de la fuente p.10.
- Se aplica la misma corrección: segundo grupo estático 2:1, dos imágenes completas, sin recortes ni secuencia.
- QA actualizado: dos grupos, cuatro recursos originales, una referencia por archivo, ocho anchos y capturas individuales de ambos grupos.
- Próximo paso: ejecutar el nuevo workflow y revisar las cuatro capturas focalizadas.


### MAN-AUDIT-M1-M12-RESTART-001 — M2 ajuste final de proporción (2026-12-08)

- QA 8 anchos confirmó que ambos grupos ya no generan scroll interno ni overflow de página; los cuatro recursos cargan.
- Tres fallos restantes (768/850/1440) corresponden a la proporción del GV75W por \`max-height\` combinado con ancho forzado.
- CSS corregido a ancho automático, máximo del contenedor, altura automática y límite de altura; falta repetir QA y revisar capturas.


## MAN-AUDIT-M1-M12-RESTART-001 — M2 CERRADO (2026-12-08)

- [x] Comparar HTML fuente páginas 9–13 con M2 web.
- [x] Corregir el grupo de modelos página 9: dos imágenes completas, sin duplicación, recorte ni scroll.
- [x] Corregir el grupo de modelos página 10: dos imágenes completas, sin secuencia horizontal.
- [x] Verificar los cuatro recursos \`_1.png\` a \`_4.png\`: una sola referencia por archivo, proporción preservada.
- [x] QA 8 viewports (320–1440): cero overflow global/interno, 36 imágenes cargadas, 7 galerías, 18 figuras, cero errores.
- [x] Revisar capturas enfocadas de ambos grupos a 390 y 1440 px.
- [x] HTML5 y CSS conformance PASS.
- Evidencia: run 48175178327, job 147863191320, artifact 16223878738; CSS 48175178461; HTML5 48175178414.
- Nota: el job responsive global del run 48175178327 sigue ejecutándose; se registrará por separado.
- Siguiente módulo: M3.


## MAN-AUDIT-M1-M12-RESTART-001 — M3 reauditoría desde fuente p.23 (2026-12-08)

- [x] Confirmar que las páginas 14–20 corresponden a M5 y no a M3.
- [x] Revisar visualmente páginas fuente 23–35.
- [x] Detectar dos SVG recortados desde \`manual023.png\` (recepción) y dos desde \`manual034.png\` (probador).
- [x] Localizar los originales de probador en Word Parte III: image19 (bajo) e image18 (alto).
- [ ] Extraer todos los medios originales de Word Parte II para localizar las dos fotos de recepción p.23.
- [ ] Reemplazar recortes por originales, sin alterar ubicación ni orden.
- [ ] Revisar los demás grupos de imágenes p.24–35 y cerrar M3 con QA visual/responsive.


## MAN-AUDIT-M1-M12-RESTART-001 — M3 hallazgos visuales confirmados (2026-12-08)

- [ ] Extraer medios Parte II usando rutas del inventario verificado; el primer intento falló por ruta asumida.
- [ ] Localizar originales de las dos fotos de recepción p.23.
- [ ] Sustituir SVG recortados de p.23 y p.34 por imágenes originales.
- [ ] Mostrar las cuatro imágenes del bloque 3.1.8 sin secuencia horizontal.
- [ ] Eliminar la repetición de \`m1_inspeccion_de_vehiculo_8.png\`; mostrar el compuesto una sola vez y conservar juntos los diagramas de baterías.
- [ ] Reordenar p.34: tablero, toma/adaptador y después probador; separar la imagen de relé bajo su encabezado.
- [ ] Ajustar QA global del par exterior p.31 para validar disposición vertical conforme a fuente.


## MAN-AUDIT-M1-M12-RESTART-001 — implementación M3 preparada

- [ ] Inspeccionar artifact \`main-pdf-m3-media\` para localizar fotos independientes p.23 y originales p.34.
- [ ] Reemplazar recortes p.23/p.34 por medios originales disponibles.
- [ ] Convertir grupo p.30 a layout estático con los cuatro recursos visibles.
- [ ] Corregir batería p.33: dos diagramas en fila y compuesto fotográfico una sola vez.
- [ ] Reordenar p.34 y separar relé p.35.
- [ ] Mantener par exterior p.31 vertical y actualizar QA global para reflejar fuente.
