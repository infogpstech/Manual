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


### MAN-CP-UX-AUD-068 — higiene y limpieza en fuente PPTX
- Fecha: 2026-12-01. Cotejadas diapositivas 11–12 de presentación 3 con términos/variantes en M1–M10.
- Fuente detalla guantes/manos limpias, protectores, organización de herramientas, cuidado de piezas, prohibición de alimentos/bebidas, retiro de residuos y limpieza final. En el manual web solo se encontró mención aislada a guantes en M5; no se localizó el procedimiento completo.
- Se registra como posible omisión global, pendiente confirmar ubicación editorial y búsqueda complementaria de sinónimos/figuras. Sin cambios HTML.
- Siguiente: completar cotejo de figuras y confirmar contenido del bloque técnico de preinstalación; continuar recuperación de fuentes II–VII.


### MAN-CP-UX-AUD-069 — cotejo de preinstalación, cableado sensible y limpieza
- Fecha: 2026-12-01. Cotejadas diapositivas 4–12 de `Modulo1_Presentacion_3_Pre_Instalacion.pptx` y extractos de `Modulo 1.pdf` con M3, M5 y M7.
- **Voltaje/relé:** M3 contiene inspección de baterías serie/paralelo, verificación en cabina y selección de relé (aprox. líneas 184–207); no es una omisión. El probador de línea aparece como referencia visual de intensidad luminosa, pero M3 lo expresa como indicio de voltaje mayor/menor. No equivale a medición cuantitativa; requiere revisión técnica antes de mantener esa inferencia.
- **Batería:** M5 presenta una regla matizada: no desconectar automáticamente y decidir según procedimiento del fabricante/circuito; también advierte no trabajar energizado cuando el procedimiento exija aislamiento. La diapositiva 4 de PPTX usa un encabezado más absoluto («NO DESCONECTAR… COMO PROCEDIMIENTO GENERAL») y atribuye la necesidad de mantener energía a ciertas identificaciones. Registrar como diferencia editorial/técnica a armonizar, no como ausencia. No sustituir el procedimiento OEM.
- **Cables:** M5 cubre coaxial, fibra óptica, cables comunes y advertencias de conectores amarillos/cables trenzados (aprox. líneas 215–237). M7 vuelve a desarrollar identificación de señales/cables y mediciones, por lo que existe solapamiento entre módulos. La repetición puede ser intencional (prevención vs. procedimiento), pero debe delimitarse para evitar contradicciones.
- **Riesgo M7:** se localiza una instrucción de cortar el cable sospechoso e intentar encender el vehículo como prueba de confirmación de ignición. Se mantiene bloqueada para validación técnica; no se recomienda ejecutarla ni convertirla en instrucción general. Revisar además afirmaciones de señales Push Start y valores eléctricos por modelo.
- **Higiene:** M5 sí describe organización y almacenamiento de piezas durante desmontaje, pero no cubre la lista completa de higiene ni la limpieza final de la fuente. La instrucción de colocar piezas retiradas en asiento trasero debe distinguirse de la prohibición de dejar tornillos/clips/conectores sueltos sobre asientos/tablero. El procedimiento completo de limpieza y entrega sigue sin localizarse.
- **Estado:** auditoría de contenido; sin cambios HTML ni técnicos. Fuentes PPTX consultadas mediante extractos indexados, no inspección visual integral. Validación experta/OEM pendiente para instrucciones eléctricas.
- **Siguiente:** completar el cotejo visual de figuras y secuencias de diapositivas 4–12, revisar duplicaciones M5/M7 y preparar tareas editoriales separadas de los puntos bloqueados por seguridad. Continuar UX013 con validadores estáticos reproducibles sin declarar pruebas de navegador no ejecutadas.


### MAN-CP-UX-AUD-070 — validación estática UX013-A/B
- Fecha: 2026-12-01. Se ejecutaron comprobaciones estáticas sobre index.html, M1–M10, los tres scripts JS compartidos y style.css.
- **HTML/semántica:** 89 imágenes en M1–M10; 8 informativas sin alt (M3:2, M4:5, M7:1). 30 botones accordion sin type explícito. No se detectaron IDs duplicados. Se confirmaron 16 hashes locales sin destino en M2/M3/M4/M5/M7/M8/M9.
- **Encabezados:** saltos de nivel detectados en M2, M3, M4, M5, M7 y M8. No se modificó HTML.
- **JavaScript:** los tres archivos compartidos compilaron sin error mediante comprobación sintáctica `new Function`; esto no ejecuta ni valida el comportamiento en navegador.
- **CSS:** llaves balanceadas (balance 0, profundidad mínima 0); comprobación léxica simple, no validador CSS completo.
- **Límites:** no hay validador HTML/CSS, suite ni navegador automatizado configurado en el repo. No se declara conformidad HTML5/WCAG ni prueba responsive, teclado, foco o consola real.
- **Estado:** UX013-A parcialmente ejecutada; UX013-B sintaxis JS estática completada y CSS solo comprobación básica. Sin cambios funcionales.
- **Siguiente:** revisar reglas responsive/overflow y recursos, localizar validador HTML/CSS disponible y continuar el cotejo visual de figuras; mantener los 16 hashes, alt y type como tareas atómicas pendientes.


### MAN-CP-UX-AUD-071 — responsive CSS y comportamiento de foco
- Fecha: 2026-12-01. Revisión estática de `assets/css/style.css` y `assets/js/navigation.js`.
- CSS incluye breakpoints a 700, 760, 850 y 851–1100 px; el layout cambia de dos columnas a una columna en <=850 px y el menú lateral pasa a panel fijo. Imágenes usan max-width 100%; tablas tienen width 100%, pero no se localizó regla explícita de overflow horizontal para tablas.
- Existe media query `prefers-reduced-motion: reduce` para `scroll-behavior:auto` y transiciones; sin embargo, navigation.js solicita `scrollIntoView({behavior:"smooth"})` explícitamente. No se garantiza que la preferencia del sistema suprima ese desplazamiento JS.
- El cierre por Escape y por toggle restaura foco al control; cierre por clic exterior y selección de enlace llaman `closeMenu()` sin restaurar foco. El control manual de Tab solo actúa cuando el foco está exactamente en el primer/último elemento; no constituye una prueba de diálogo modal ni garantiza contención completa del foco.
- **Límites:** inspección estática; no se ejecutaron viewports 320/375/768/851/1280 px, lector de pantalla, teclado real ni pruebas de overflow. No se declara responsive validado.
- Sin cambios CSS/JS. Siguiente: preparar correcciones atómicas de reduced-motion y restauración de foco; revisar tablas a 320/375 px y verificar menú con navegador real. Continuar auditoría de figuras.


### MAN-CP-UX-AUD-072 — inspección visual de figuras de preinstalación
- Fecha: 2026-12-01. Se convirtieron y revisaron visualmente las diapositivas 4–12 de `Modulo1_Presentacion_3_Pre_Instalacion.pptx` y las páginas impresas 35–37 de `Modulo 1.pdf` (páginas PDF 15–17).
- **Voltaje/baterías:** diapositiva 5 muestra conexiones serie/paralelo; M3 incluye `m1_inspeccion_de_vehiculo_8.png`, concordante con ese tema. Diapositiva 6 muestra tablero, toma de encendedor y probador de línea; M3 contiene el texto de esos métodos, pero no se localizó una figura específica equivalente en la secuencia (la referencia `m1_inspeccion_de_vehiculo_9.png` no existe en el árbol). Diapositiva 7 muestra selección de relé; M3 incluye `m1_inspeccion_de_vehiculo_10.png` con relés.
- **Cableado:** PDF p.35 incluye fotografía de coaxial y esquema comparativo coaxial/fibra óptica. M5 explica ambos tipos, pero sus imágenes 7/9/10 cubren arnés, conectores amarillos y conductores trenzados; no se localizó en `assets/images` un recurso con nombre/tema identificable como diagrama coaxial-fibra ni una figura web equivalente inequívoca. La explicación textual está presente; la correspondencia visual queda parcial.
- **Señales sensibles:** PDF p.36 muestra conector amarillo y cables entrelazados; M5 incluye `m2_prevencion_de_corto_circuito_9.png` y `_10.png`, cuyos alt describen esos dos motivos. Correspondencia temática confirmada por la referencia/alt, no inspección directa del PNG web.
- **Higiene/entrega:** diapositivas 11–12 y PDF p.37 contienen secuencia completa de protección, orden, retiro de residuos, limpieza y revisión final. No se localizó sección ni figuras de higiene/limpieza equivalente en M1–M10; sigue como brecha confirmada por cotejo de texto e inspección visual de fuente.
- **Estado:** inspección visual de fuente completada para estas páginas/diapositivas; no se inspeccionaron visualmente los PNG web porque no se materializaron. Sin cambios de imágenes ni HTML.
- **Siguiente:** inventariar recursos web sin uso y verificar candidatos visuales de diagramas; decidir si se recupera la figura original de coaxial/fibra y si higiene/limpieza se integra editorialmente. Mantener validación técnica de batería/cables por separado.


### MAN-CP-UX-AUD-073 — inventario de activos visuales y alt faltantes
- Fecha: 2026-12-01. Se compararon 84 activos de imagen en `assets/images/` con referencias src/href de index.html y M1–M10.
- 82 activos únicos están referenciados; 2 no se encontraron referenciados: `intro_manual_borrador_i_1.png` y `tracklink_logo.png`. No se propone eliminarlos sin verificar dependencias CSS/JS/documentación y su función histórica.
- Se detallaron las 8 imágenes informativas sin atributo alt: M3 líneas 281 (`m1_inspeccion_de_vehiculo_21.png`) y 284 (`m1_inspeccion_de_vehiculo_22.png`); M4 líneas 126 (`m2_empalmes_3.png`), 152 (`m2_empalmes_6.png`), 204 (`m2_uso_de_terminales_remachables_2.png`), 219 (`m2_uso_de_terminales_remachables_4.png`) y 228 (`m2_uso_de_terminales_remachables_7.png`); M7 línea 157 (`m2_configuracion_del_relee_4.png`).
- No se inspeccionaron visualmente los ocho PNG en esta pasada; no se redactan alt por inferencia del nombre de archivo.
- **Estado:** inventario estático; sin eliminación ni cambios de alt. Siguiente: inspeccionar individualmente los ocho PNG, redactar alt descriptivo basado en contenido visual y verificar los dos activos no referenciados antes de cualquier limpieza.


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


### MAN-CP-UX-AUD-075 — navegación global, rutas y ciclo de hash
- Fecha: 2026-12-01. Revisión estática completa de `assets/js/navigation.js`, index.html y M1–M10.
- **Rutas:** en index el script construye enlaces `modulos/moduloN.html`; dentro de un módulo usa `moduloN.html` relativo a `/modulos/`. Los diez destinos existen en el árbol. El fetch maneja respuesta no OK/excepción y presenta aviso `role=status` con módulos no cargados.
- **Hash/historial:** genera IDs deterministas para acordeones, procesa hash inicial, `hashchange` y `popstate`; usa `pushState` y llama manualmente a navegación para hash de la página actual. Revisión de código, no prueba real de recarga/atrás/adelante.
- **Hallazgo de foco:** al seleccionar un enlace del TOC, el manejador llama `closeMenu()` sin restaurar foco. Si el destino es un acordeón de la misma página, el sidebar móvil se oculta y el foco puede permanecer en el enlace oculto; la función desplaza la vista pero no enfoca el destino. Clic exterior también cierra sin restaurar foco si el elemento pulsado no recibe foco.
- **Estado:** las rutas están presentes y los manejadores de hash/historial están implementados; interacción/fetch real sigue sin validar. Sin cambios JS.
- **Siguiente:** diseñar cierre accesible con foco trasladado al destino en navegación interna (o al toggle si corresponde), comprobar hash directo, recarga, atrás/adelante y fetch fallido con navegador real. No modificar la rama base.


### MAN-CP-UX-AUD-076 — contraste de colores de texto principales
- Fecha: 2026-12-01. Se calcularon relaciones de contraste de muestras de colores declarados en `assets/css/style.css` mediante fórmula WCAG sRGB.
- Texto principal #25282b sobre fondo #f3f4f5: 13.46:1; texto sobre superficie blanca: 14.82:1; texto muted #646a70 sobre blanco: 5.47:1; heading #3f454b sobre blanco: 9.70:1; enlace #333b42 sobre blanco: 11.38:1; texto blanco sobre botón #454b50: 8.84:1; texto de advertencia #51452f sobre #faf7ef: 8.75:1.
- Muestras calculadas superan 4.5:1 para texto normal. No se verificaron todos los estados hover/focus/disabled, colores dinámicos, imágenes, ni cada combinación de componentes.
- **Estado:** muestreo estático favorable; no equivale a auditoría WCAG completa ni reemplaza inspección visual/lector de pantalla. Sin cambios CSS.
- **Siguiente:** completar verificación de contraste de estados interactivos y componentes secundarios; después pruebas de teclado/lector de pantalla cuando haya navegador real.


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


### MAN-CP-UX-AUD-078 — destino de enlaces «Volver al Índice»
- Fecha: 2026-12-01. Se rastrearon las 19 referencias `href="#intro_manual_borrador_i"` en M1–M10 y el destino del portal index.
- M1 contiene el ID `intro_manual_borrador_i` y sus 3 enlaces resuelven localmente. M2 (3), M3 (1), M4 (4), M5 (4), M7 (1), M8 (1) y M9 (2) suman 16 enlaces sin destino en su propio documento.
- El portal `index.html` no contiene ID `contenido-manual` ni `intro_manual_borrador_i`; el selector CSS `#contenido-manual` existe pero no tiene elemento correspondiente. Por tanto, no debe proponerse `../index.html#contenido-manual` sin crear/verificar ese destino.
- **Decisión pendiente:** determinar si «Volver al Índice» debe abrir el portal principal `../index.html`, dirigir a la introducción del módulo o usar un ancla estable nueva. La etiqueta actual sugiere índice principal, pero no se cambia sin definir destino único.
- **Estado:** hallazgo de navegación confirmado; sin cambios HTML/CSS. Siguiente: definir destino canónico, actualizar enlaces de forma atómica y validar navegación/historial.


### MAN-CP-UX-AUD-079 — secuencia de recepción y orden de trabajo
- Fecha: 2026-12-01. Cotejadas visualmente las seis diapositivas de `Modulo1_Presentacion_1_Protocolo_y_Orden.pptx` y las diapositivas 2–8 de presentación 2 con M3.
- **Orden/formulario:** presentación 1 detalla datos de cliente, vehículo, instalación y técnico; M3 contiene explicación e imágenes de formulario. Correspondencia general localizada.
- **Identidad:** fuente 1 y presentación 2 enumeran marca, modelo, color, año, placa y VIN. M3 línea aprox. 157 instruye comparar marca, modelo, placa y color; año y VIN no aparecen explícitos en esa lista, aunque puedan figurar en el formulario. Cobertura textual parcial.
- **Flujo:** presentación 2 establece 11 pasos específicos de recepción/inspección. M3 tiene un flujo de seis pasos bajo «Protocolo de Inspección y Recepción», pero incluye «Identificación de Señales y Puntos de Tierra» e «Instalación Eléctrica y Soldadura», que pertenecen a etapas posteriores. Además, el texto subsecuente enumera 1,2,3,4,6,7,8,9,10, sin apartado 5 explícito. Puede ser un flujo general reubicado o un esquema heredado; requiere decisión editorial, no renumerar por inferencia.
- **Caso de discrepancia:** presentación 1 incluye actividad donde placa de orden y vehículo no coinciden y pregunta si debe iniciar instalación; M3 ordena comparar y verificar, pero no desarrolla explícitamente el criterio de detener/escalar ante discrepancia en el bloque revisado.
- **Estado:** diferencias editoriales registradas; no se modificó M3. Siguiente: aclarar alcance del flujo, completar identidad (año/VIN) y criterio ante discrepancia con responsable editorial/técnico.


### MAN-CP-UX-AUD-080 — contenedores de texto vacíos
- Fecha: 2026-12-01. Búsqueda estática de contenedores `.text-block` sin contenido en M1–M10.
- M2: un bloque vacío en línea 300, inmediatamente después de la imagen `m1_modelos_de_gps_y_sus_funciones_11.png`.
- M5: dos bloques vacíos, líneas 166 y 289; uno sigue a la imagen de prevención de accidentes y otro a la secuencia de imágenes de desmontaje.
- No se localizaron encabezados, enlaces o botones vacíos ni imágenes sin src en esta comprobación.
- **Impacto:** marcado/espaciado innecesario y ruido estructural; posible residuo de edición. No se elimina hasta verificar que no funciona como separador intencional.
- **Estado:** análisis estático; sin cambios HTML. Siguiente: revisar efecto visual y retirar únicamente si no cumple función de espaciado.


### MAN-CP-UX-AUD-081 — verificación de rutas locales HTML
- Fecha: 2026-12-01. Se comprobaron 144 referencias locales href/src en index.html y M1–M10 contra el árbol actual de la rama.
- Resultado: 144 destinos existentes; 0 rutas de archivo locales rotas.
- Los fragmentos `#...` se evaluaron por separado; permanecen los 16 enlaces «Volver al Índice» sin destino local registrados en CP-078.
- **Límite:** comprobación estática del árbol; no valida carga HTTP, mayúsculas/minúsculas del servidor, permisos, MIME ni comportamiento del navegador.
- **Estado:** revisión estática de rutas completada; sin cambios. Siguiente: conservar este resultado como línea base y validar en navegador durante UX013-C.


### MAN-CP-UX-AUD-082 — asociación estructural de acordeones
- Fecha: 2026-12-01. Se verificó en M1–M10 la estructura de cada botón `.accordion` y su elemento hermano inmediato.
- Resultado: 30 botones accordion; los 30 están seguidos inmediatamente por un elemento `.panel`. No se detectaron asociaciones botón/panel incorrectas en esta pasada.
- Se mantienen 9 paneles sin ID (M6:3, M7:3, M10:3), por lo que la estructura existe pero `main.js` no puede asignar `aria-controls` a esos nueve casos.
- **Estado:** comprobación estática favorable para asociación estructural; sin cambios HTML/JS. Siguiente: asignar IDs únicos y comprobar relación ARIA después de corrección en navegador.


### MAN-CP-UX-AUD-083 — inicialización de navegación bloqueada por fetch
- Fecha: 2026-12-01. Revisión de orden de ejecución en `assets/js/navigation.js`.
- El callback `DOMContentLoaded` es async y ejecuta `await Promise.all` para obtener los nueve módulos restantes antes de registrar los listeners del botón toggle, TOC, clic exterior, teclado, resize, hashchange y popstate.
- Aunque cada fetch tiene catch y el script muestra un aviso si falla, los controles de navegación no reciben listeners hasta que todas las solicitudes resuelven o rechazan. Una solicitud lenta o pendiente puede retrasar la apertura/cierre del menú y el manejo de teclado/hash.
- **Impacto:** posible demora de interacción inicial, especialmente con conexión lenta o recursos de módulos pesados. No se midió en runtime; hallazgo de secuencia de código.
- **Estado:** análisis estático; sin cambios JS. Siguiente: separar la inicialización inmediata de controles del fetch del índice y renderizar el TOC progresivamente o con timeout controlado; medir con red lenta en navegador.


### MAN-CP-UX-AUD-084 — Pages deployment y límite de pruebas de navegador
- Fecha: 2026-12-01. GitHub Actions run `46705837660` para commit `3787fc127be8aa5cc514ee7b650638af9302dc0d` terminó con conclusión `success` (build/deploy de GitHub Pages).
- El workflow ejecutado se denomina «pages build and deployment»; su éxito acredita publicación, no pruebas UX, HTML, accesibilidad ni JavaScript.
- Se descargó el artifact `github-pages` del run exitoso anterior `46705273337` (commit `eed0e2e61b6fb091159de49f8fb2669ac4940604`) y se extrajo para intentar validar el sitio localmente. La versión contiene el mismo código HTML/CSS/JS; los commits posteriores de este tramo solo actualizan documentación.
- Chromium bloqueó el origen local `127.0.0.1` con el mensaje «Your organization doesn’t allow you to view this site»; el intento con archivo local no permitió completar la carga/automatización. No se sortearon las restricciones del entorno.
- **Resultado:** prueba de navegador no ejecutada; no se reportan mediciones de viewport, navegación, foco, teclado ni consola. UX013-C/D permanecen pendientes de un entorno de navegador autorizado.
- **Estado:** deployment de Pages exitoso; validación UX sin ejecutar. Sin cambios funcionales.


### MAN-CP-UX-AUD-085 — landmarks y metadatos básicos
- Fecha: 2026-12-01. Revisión estática de index.html y M1–M10.
- Las once páginas declaran `lang="es"`, meta viewport, title único, un `main`, un `header`, un `footer` y un `aside` con etiqueta accesible; el nav global declara `aria-label="Temas por módulo"`.
- **Resultado:** estructura base de página y metadatos consistentes en 11/11 archivos.
- **Límite:** no confirma orden real de lectura, anuncio por lector de pantalla, visibilidad/foco ni conformidad WCAG. Sin cambios.
- **Siguiente:** validar landmarks y nombres accesibles en lector de pantalla tras resolver issues de foco/encabezados.


### MAN-CP-UX-AUD-086 — consolidación del estado del plan UX013
- Fecha: 2026-12-01. Se actualizó `Plan_implementacion_UX013.md` con estado real de lotes A–F.
- A/B parcialmente ejecutados con análisis estático; C/D/E revisados estáticamente pero sin runtime; F pendiente hasta correcciones y entorno de prueba.
- Se documenta bloqueo de Chromium local por política organizacional y se distingue Pages build/deploy de pruebas UX.
- No se declara aceptación HTML5, WCAG, responsive ni navegador. Sin cambios funcionales.
- Siguiente: continuar auditoría estática restante y preparar backlog de correcciones; luego conseguir entorno autorizado para UX013-C–F.


### MAN-CP-UX-AUD-087 — parser HTML/CSS y syntax check JS
- Fecha: 2026-12-01. Se procesó el artifact Pages del commit `eed0e2e61b6fb091159de49f8fb2669ac4940604`; compare contra rama actual confirma que solo variaron archivos de gestión, no los archivos del sitio.
- `lxml/libxml2 HTMLParser(recover=False)`: 0 errores de parseo en index.html y M1–M10. Límite: no es parser/validador HTML5 de conformidad.
- `tinycss2`: 0 errores de parseo en `assets/css/style.css`.
- `node --check`: 3 scripts JS pasan sintaxis (`main.js`, `navigation.js`, `image-layout.js`).
- **Estado:** validación estática A/B ampliada; no se ejecutó runtime por bloqueo de Chromium local. Sin cambios funcionales.
- Siguiente: conservar validador HTML5 y pruebas de runtime como pendientes; completar revisión semántica/visual y mantener C–F bloqueadas hasta entorno autorizado.


### MAN-CP-UX-AUD-088 — consolidación de backlog MAN-069–087
- Fecha: 2026-12-01. Se actualizó `Consolidacion_prioridades_UX.md` con el estado de fuentes, validación estática y bloqueo de navegador, y se priorizaron hallazgos recientes.
- Se separaron P0 técnicos/OEM, P1 de cobertura editorial y UX funcional, P2 semántica/recursos y P3 regresión/pulido.
- No se implementaron correcciones funcionales. La fase de auditoría sigue abierta por fuentes II–VII y falta de pruebas de navegador autorizadas.
- Siguiente: continuar la auditoría de módulos/recursos y convertir el backlog P1 en tareas atómicas; no iniciar cambios P0 sin aprobación técnica.


### MAN-CP-UX-AUD-089 — densidad y apoyo visual por módulo
- Fecha: 2026-12-01. Se compararon métricas estructurales de M1–M10 (tamaño HTML, acordeones, paneles, imágenes, bloques de texto, tablas, avisos y listas).
- M6: 3 acordeones, 3 paneles, 0 imágenes, 3.3 KB. M8: 1 acordeón, 1 panel, 0 imágenes, 1 tabla de 2 fallas, 2.1 KB. M9: 2 acordeones, 2 paneles, 1 imagen (icono de advertencia), 2.3 KB. M10: 3 acordeones, 3 paneles, 0 imágenes, 2.4 KB.
- M2–M5 son más extensos y visuales (15–27 imágenes por módulo), M7 contiene 7 imágenes; la diferencia de densidad es marcada.
- **Interpretación:** posible desbalance de cobertura/soporte visual en M6/M8/M9/M10, pero no se clasifica como defecto confirmado sin las fuentes completas II–VII. No añadir imágenes ni texto por inferencia.
- **Estado:** diagnóstico estructural; sin cambios. Siguiente: cotejar esos módulos con fuentes originales cuando se recuperen y determinar si su brevedad es intencional o si falta contenido/figuras.


### MAN-CP-UX-AUD-090 — disponibilidad de extracción de fuentes II–VII
- Fecha: 2026-12-01. Se revisó `.github/workflows/extraccion-fuentes.yml`.
- El workflow extrae DOCX/PDF de `documentos/fuentes/`, texto y medios, y publica artifact `fuentes-extraidas`; está configurado con `workflow_dispatch` y push solo cuando cambia el propio archivo del workflow en la rama de trabajo.
- Las herramientas GitHub disponibles en esta sesión permiten lectura y cambios de repositorio, pero no exponen acción de dispatch de workflow. No se modificó el workflow ni se hizo un commit artificial para dispararlo.
- **Impacto:** no se puede ejecutar la extracción de fuentes II–VII desde esta sesión; continúa la limitación documentada en A.
- **Siguiente:** solicitar/usar un canal autorizado para ejecutar manualmente el workflow y descargar `fuentes-extraidas`; luego cotejar los DOCX/PDF con M2–M10 y medios visuales.


### MAN-CP-UX-AUD-091 — inventario real de fuentes del repositorio
- Fecha: 2026-12-01. Se consultó el árbol Git completo de la rama de trabajo.
- Se confirma que los originales II–VII existen en `documentos/fuentes/`: DOCX II (23,084,740 B), III (19,950,742 B), IV (22,324,821 B), V (23,977,682 B), VI (22,243,863 B), VII (12,177,399 B), además de `Manual Borrador.pdf` (13,957,866 B).
- **Corrección de estado:** las fuentes II–VII no están ausentes; el problema es que el conector no permite extraer/leer estos binarios de forma útil. La vía definida es `extraccion-fuentes.yml`, pero falta ejecutar el dispatch.
- Se añadió el inventario y la aclaración a `Consolidacion_prioridades_UX.md`.
- **Siguiente:** ejecutar workflow de extracción por UI/API autorizada, descargar artifact y comparar texto/medios con M2–M10.


### MAN-CP-UX-AUD-092 — profundidad del índice lateral en M3
- Fecha: 2026-12-01. Se cotejó la lógica de TOC (`navigation.js` consulta solo `.accordion`) con la estructura de M1–M10.
- M3 contiene un único acordeón para todo el bloque «7. Protocolo de Inspección y Recepción del Vehículo», con subsecciones internas, 11 bloques de texto y 22 imágenes. El TOC lateral solo ofrece ese único enlace y no permite saltar a los subtemas internos.
- M8 también tiene un solo acordeón, pero su contenido es breve (una tabla); no se clasifica igual de prioritario.
- **Impacto:** navegación profunda limitada y desplazamiento largo dentro de M3, especialmente en móvil.
- **Estado:** hallazgo UX confirmado por estructura/código; sin cambios. Siguiente: definir si se divide M3 en acordeones por etapas o si el TOC incorpora encabezados internos con IDs estables, cuidando no duplicar contenido ni alterar el orden fuente.


### MAN-CP-UX-AUD-093 — reduced-motion también en openSection
- Fecha: 2026-12-01. Se amplió la revisión de movimiento a `assets/js/main.js`.
- La función global `openSection(id)` también llama `panel.scrollIntoView({behavior:"smooth", block:"start"})` sin consultar `prefers-reduced-motion`. Por tanto, el hallazgo de CP-071 no se limita a `navigation.js`.
- La inicialización de acordeones en `main.js` asigna `aria-expanded` y solo establece `aria-controls` si el panel tiene ID; los nueve paneles sin ID continúan sin relación ARIA.
- **Estado:** revisión estática; sin cambios JS. Siguiente: centralizar desplazamiento accesible para navigation.js y main.js y respetar preferencia del sistema en ambos caminos.


### MAN-CP-UX-AUD-094 — verificación de uso de openSection
- Fecha: 2026-12-01. Se buscó `openSection(` en index.html, M1–M10 y los tres scripts compartidos.
- Resultado: solo aparece la definición en `main.js`; no hay invocaciones desde el HTML/JS actual.
- **Corrección de alcance:** el scroll suave de `openSection` no se activa en el flujo actual. Se conserva como deuda preventiva/dead code, no como defecto de runtime reproducido. El uso activo de scroll suave sin reduced-motion está en `navigation.js:navigateToHash`.
- **Siguiente:** decidir en revisión de código si se conserva y adapta `openSection` o se elimina como función sin uso; no priorizarlo sobre el camino activo de navegación.


### MAN-CP-UX-AUD-095 — smoke test HTTP del sitio compilado
- Fecha: 2026-12-01. Se levantó servidor HTTP local sobre el artifact Pages del commit `eed0e2e61b6fb091159de49f8fb2669ac4940604`; compare con la rama actual confirma que solo cambiaron documentos de gestión.
- Index + M1–M10: 11/11 HTTP 200.
- Referencias locales `href/src`: 144/144 HTTP 200; cero fallos.
- **Límite:** smoke test de archivos en artifact local; no prueba el dominio público, ejecución JS, interacción, responsive, foco, consola ni accesibilidad. Chromium sigue bloqueado por política.
- **Estado:** smoke test de rutas/recursos completado; sin cambios de código.


### MAN-CP-UX-AUD-096 — inicio de implementación reduced-motion
- **Fecha:** 2026-12-01. **Rama:** `redesign/manual-ux-2026-11-30`. **Commit base:** `8e9757921bb288a97d7444b8af550adc9e8b00c9`.
- Estado GitHub verificado: rama con 716 commits ahead y 1 behind respecto a main; no se modifica ni sincroniza main.
- Auditoría de `main.js` y `navigation.js` completada. Se confirma que navigation.js es el camino activo de hash/TOC; openSection no tiene llamadas internas localizadas.
- **Decisión:** conservar openSection como función global de compatibilidad y adaptar su scroll junto con navigateToHash.
- **Respaldos exactos:** main.js blob `6841e7e1c419323160f7952dd81b9f97ebf0c160`; navigation.js blob `f53bd7f9faaba5a1ca964a657293b986f7b61295`.
- **Plan:** `Plan_implementacion_UX014.md`.
- **Estado:** checkpoint de inicio; no se modifica código en este commit.
- **Siguiente:** implementar el cambio mínimo en ambos scripts y ejecutar pruebas de sintaxis y comportamiento simulado.
