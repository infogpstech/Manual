### MAN-CP-SRC11-012 — M3, segunda pasada editorial
- **Fecha:** 2026-11-30. Rama redesign/manual-ux-2026-11-30.
- **Avance:** reinspección textual de HTML de M3, recepción, encendido, voltaje, testigos, funciones e inspección interior.
- **Hallazgos:** encabezados h4 mezclan título y contenido; listas concatenadas en párrafos; numeración 4→6; VIN ausente; Smart Key y encendido no condicionados a OEM; «tacómetro» usado como indicador de voltaje; brillo del tester como orientación; explicación de paralelo ambigua; lista de funciones no es checklist de estados/evidencia; interior parcialmente cotejado.
- **Sin cambios:** M3 y archivos de contenido intactos.
- **Siguiente:** inspección completa de cada grupo de función, imágenes/figuras de la Parte III y fuentes restantes, reconstruyendo continuidad entre fragmentos. Cerrar matriz de cobertura antes de editar módulos.








### MAN-CP-SRC11-013 — revisión final de M3: exterior y comunicación
- **Fecha:** 2026-11-30. Se revisó el final de M3, inspección exterior, comunicación de resultados, firma y punto de inicio.
- **Hallazgos:** imágenes 21/22 sin alt; lista exterior (carrocería, faros, retrovisores, insignias, llantas y repuesto) concatenada; informe/contacto/firma en párrafo; el flujo inicial adelanta instalación y comandos antes de finalizar la recepción; falta un registro claro de autorización/traspaso.
- **Sin cambios:** no se editó M3; imágenes requieren inspección visual y el orden requiere cotejo con fuente continua.
- **Continuación:** completar matriz de cobertura de Partes II–VI y visuales, resolver trazabilidad, revisar consistencia entre módulos, recursos, referencias y pruebas; mantener validaciones técnicas/OEM bloqueadas.








### MAN-CP-UX-AUD-014 — inventario estructural M1–M10
- **Fecha:** 2026-11-30; análisis estático de los diez módulos de la rama de trabajo.
- **Resultados:** M3 22 imágenes/2 sin alt; M4 16/5 sin alt; M7 7/1 sin alt. M6, M8, M9 y M10 tienen estructura relativamente escasa (M6 3 acordeones/2 headings; M8 1 acordeón; M9 2 acordeones; M10 3 acordeones), requiriendo cotejo de cobertura, no necesariamente expansión por conteo.
- **Nota de método:** el conteo de imágenes en M1 es incompleto o no corresponde al patrón de extracción; verificar antes de usar como resultado definitivo. Conteos no equivalen a prueba visual.
- **Sin cambios de código/contenido.** Continúa auditoría de fuente y consistencia global; browser/mobile real y verificación de enlaces siguen pendientes.








### MAN-CP-UX-AUD-015 — revisión estática de enlaces
- **Fecha:** 2026-11-30. Se contrastaron rutas href/src y anchors en los diez módulos contra árbol de rama y `index.html`.
- **Hallazgo:** 16 enlaces `#intro_manual_borrador_i` sin destino en M2–M9 (M2:3, M3:1, M4:4, M5:4, M7:1, M8:1, M9:2). `navigation.js` no intercepta estos enlaces de retorno de contenido, solo links del TOC.
- **Resultado:** no se detectaron recursos relativos de archivo inexistentes en el tree. No equivale a verificación de navegador/network.
- **Sin cambios a HTML.** Siguiente: revisar destinos de retorno, links, hash y navegación dinámica en entorno de prueba, además de cobertura de contenido.








### MAN-CP-UX-AUD-016 — auditoría CSS estática
- **Fecha:** 2026-11-30. Revisión de reglas CSS responsive, figuras, tablas, panel y preferencias de movimiento.
- **Hallazgos:** tablas sin overflow wrapper explícito; accordion sin regla específica de wrap para textos extensos; figuras flotantes/secuencias requieren comprobación visual; `prefers-reduced-motion` en CSS no asegura que `scrollIntoView({behavior:'smooth'})` del JS respete la preferencia; contraste no probado.
- **Sin cambios CSS.** No se ha ejecutado browser, test Android, zoom ni auditoría WCAG.
- **Siguiente:** comprobar comportamiento real y contrastar tablas/títulos/figuras en viewport móvil/desktop; revisar JS para reduced-motion y enlaces.







### MAN-CP-UX-AUD-017 — revisión de alt e IDs
- **Fecha:** 2026-11-30. Revisión de las etiquetas img e IDs de M1–M10, diferenciando alt ausente y alt vacío.
- **Confirmado:** ocho imágenes sin atributo alt (M3:2, M4:5, M7:1). Diez warning_icon con alt vacío, apropiado si son decorativos y la advertencia se expresa en texto. No se detectaron IDs duplicados.
- **Corrección de método:** conteo anterior de imágenes M1 era incompleto; se retira como cifra fiable.
- **Sin cambios.** Alt-text requiere inspección visual de recursos; browser test pendiente.







### MAN-CP-UX-AUD-018 — movimiento reducido en navegación
- **Fecha:** 2026-11-30. Se inspeccionaron llamadas JS a scroll suave.
- **Hallazgo:** `navigation.js` y `main.js` solicitan `scrollIntoView` con behavior smooth y no consultan explícitamente preferencia reduced-motion. CSS no sustituye la opción JS explícita.
- **Acción:** respetar `prefers-reduced-motion` en helper de scroll y verificar navegación/accordion en ambos modos.
- **Sin cambios JS;** inspección estática.







### MAN-CP-UX-AUD-019 — asociación de acordeones
- **Fecha:** 2026-11-30. Comprobación textual aproximada de asociación accordion/panel en M1–M10.
- **Resultado:** 29 controles, ninguno con pareja cuestionable detectada por regex (M1:3, M2:4, M3:1, M4:4, M5:4, M6:3, M7:5, M8:1, M9:2, M10:3).
- **Limitación:** no confirma DOM válido, apertura/cierre, foco ni browser test. Sin cambios.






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
