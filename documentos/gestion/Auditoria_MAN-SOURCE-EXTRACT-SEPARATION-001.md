# Auditoría — MAN-SOURCE-EXTRACT-SEPARATION-001

- Fecha: 2026-12-03.
- Repositorio: infogpstech/Manual.
- Rama auditada: redesign/manual-ux-2026-11-30.
- HEAD auditado: 9167fb4ad668d2e67452354a6dc07fd14c56b28c.
- Base protegida: main; no modificar.
- Normas leídas: documentos/gestion/NORMAS_DESARROLLO.md y documentos/gestion/Normas_repositorio.md.
- Arquitectura: README.txt; no existe README.md en la raíz.
- Fuentes verificadas: Manual Borrador PDF y DOCX partes I–VII; GPS Tracker ST DOCX/PDF; Dashcam JC371 DOCX/PDF.

## 1. Estado Git y continuidad

- La rama de trabajo existe y apunta al HEAD indicado.
- main apunta a 9371492ebe968f9b4f6913d1d6f5e319c5e063e9.
- La comparación informa rama divergida: 2,056 commits por delante y 4 por detrás de main. No se hará merge, rebase ni escritura en main; la divergencia se registra como condición preexistente.
- El workflow de extracción más reciente visible, run 72 (47222363981), terminó SUCCESS en el commit 92e1d82053eefe134e3463fd7304d9f7a8ad0c04. El HEAD actual avanzó después a 9167fb4.
- Pages run 47222740619 terminó SUCCESS en HEAD 9167fb4.
- El checkpoint no refleja los últimos avances M12/M4 que sí aparecen en Tareas_activas_28.md; requiere reconciliación incremental, sin borrar registros anteriores.

## 2. Hallazgos técnicos

### H-01 — El workflow exporta páginas PDF completas
- Archivo: .github/workflows/extraccion-fuentes.yml, líneas 89–94.
- Evidencia: el paso de extracción recorre todas las páginas PDF, obtiene texto con page.get_text() y además renderiza cada página (hasta 40) a PNG bajo extraccion/<archivo>.pdf_paginas/.
- Impacto: cada página completa se publica como imagen aunque el texto se haya extraído por separado. Este comportamiento contradice el requisito de extraer texto y medios independientemente.

### H-02 — El extractor PDF conserva páginas completas como fallback
- Archivo: scripts/extraer_medios_fuentes.py, líneas 140–148.
- Evidencia: cuando no detecta objetos de imagen, llama page.get_pixmap(), escribe pNNN_pagina_completa.png y registra PDF_PAGE_FALLBACK.
- Impacto: una página sin imágenes incrustadas se transforma en imagen completa. No existe distinción suficiente entre página escaneada, diagrama vectorial y página sin figuras.
- Antecedente: el inventario de una ejecución anterior registró 24 páginas fallback.

### H-03 — El extractor local repite la conversión de páginas
- Archivo: scripts/extraer_imagenes_fuentes_local.py, líneas 123–127.
- Evidencia: cuando found está vacío, renderiza toda la página y crea pNNN_pagina_completa.png.
- Impacto: la herramienta local puede volver a producir los mismos artefactos no permitidos aunque se corrija solo el workflow.

### H-04 — M11 convierte páginas enteras en figuras del manual
- Archivo: scripts/integrar_st907_sin_pdf.py, líneas 7 y 13–25.
- Evidencia: toma 001.png y 002.png desde GPS Tracker ST.pdf_paginas, los convierte a WebP y los inserta como figuras en M11.
- Impacto: se publica la página completa como imagen en vez de integrar texto operativo y recursos gráficos independientes. Los pies/alt también describen la imagen como página de referencia.

### H-05 — La extracción DOCX altera el orden de párrafos y tablas
- Archivo: .github/workflows/extraccion-fuentes.yml, líneas 58–76.
- Evidencia: el código agrega primero todos los elementos de d.paragraphs y después recorre d.tables.
- Impacto: el TXT de extracción no conserva el orden intercalado real del documento. Esto puede separar una tabla del texto que la introduce o explica.

### H-06 — El mapa de imágenes DOCX sí aporta contexto aprovechable
- Archivo: scripts/mapear_imagenes_docx.py.
- Evidencia: recorre párrafos, relaciones de imagen, texto anterior, texto del párrafo, texto siguiente, índice de párrafo y tabla.
- Impacto: existe una base para asociar imágenes a su posición y contenido. Debe ampliarse/consumirse de forma consistente por los integradores; el inventario de medios por sí solo no define la ubicación editorial final.

### H-07 — El integrador Dashcam genera descripciones editoriales genéricas
- Archivo: scripts/integrar_dashcam_jc371.py, líneas 23–64 y 72–75.
- Evidencia: procesa bloques del cuerpo DOCX y añade cada imagen tras el párrafo que contiene la relación, pero usa el título de la sección como alt y figcaption; no usa el texto alternativo original del objeto gráfico.
- Impacto: las imágenes pueden quedar asociadas a un encabezado amplio en vez de a la explicación específica; se pierde descripción accesible original cuando existe.

### H-08 — Se publican referencias editoriales al documento fuente
- Archivos: scripts/integrar_st907_sin_pdf.py, líneas 2, 23–25 y 30; scripts/integrar_dashcam_jc371.py, líneas 72 y 75.
- Evidencia: los integradores introducen expresiones sobre páginas fuente, traslado desde Word y contenido recuperado del PDF.
- Impacto: la interfaz muestra notas de procedencia/editoriales que no forman parte del contenido técnico y que el responsable ha prohibido expresamente.

## 3. Riesgos y dependencias

1. PDF escaneado o de solo imagen: al eliminar el fallback se debe recuperar el texto mediante OCR, no conservar una captura de página. Los diagramas deben identificarse y extraerse como recortes independientes; una página completa nunca será un activo publicable.
2. PDF con contenido vectorial: la ausencia de objetos raster no implica ausencia de diagramas. Debe auditarse el dibujo/vector por región antes de declarar que no hay imágenes.
3. DOCX con medios dentro de tablas, cuadros, encabezados, pies o formas: la extracción debe comprobar relaciones y posiciones sin asumir que todos los objetos están en párrafos simples del cuerpo.
4. Texto dentro de diagramas, iconos o señalizaciones forma parte de la imagen y debe conservarse integrado; el texto corriente debe extraerse como texto HTML.
5. La ubicación de una imagen se decide con su relación exacta con párrafos/tablas, el orden de lectura y una revisión visual del resultado; no por orden alfabético, por nombre del archivo ni por una decisión aleatoria.
6. Las fuentes originales permanecen en documentos/fuentes; no se presentan al lector como sustituto del contenido web.

## 4. Requisitos técnicos verificables

- R-01: ninguna página PDF completa se exporta como PNG/WebP de contenido.
- R-02: no se genera PDF_PAGE_FALLBACK ni pagina_completa como recurso publicable.
- R-03: el texto PDF se extrae como texto; para páginas escaneadas se incorpora OCR y se registra la calidad/estado de reconocimiento.
- R-04: las imágenes PDF se extraen por objeto/figura. Los objetos que cubran prácticamente toda la página se clasifican como escaneo, no como figura.
- R-05: los diagramas vectoriales y figuras rasterizadas dentro de escaneos se identifican por región y se recortan individualmente solo cuando sus límites puedan verificarse; si no, quedan como revisión pendiente y nunca como página completa.
- R-06: el DOCX conserva orden de párrafos, tablas y figuras; texto e imágenes permanecen separados, con vínculos de contexto.
- R-07: cada imagen integrada mantiene referencia a párrafo/tabla, texto anterior y posterior, alt original si existe y orden de aparición.
- R-08: no se publican pies, alt ni párrafos con frases de procedencia como «referencia visual extraída de un manual», «contenido recuperado de la página» o equivalentes.
- R-09: la figura se ubica junto al procedimiento o explicación exactos; se comprueba en una revisión visual por sección.
- R-10: las pruebas verifican que no existan páginas completas en la salida, que texto y medios estén separados y que no se pierda el orden de contenido.

## 5. Dictamen

Auditoría completada sin modificar código productivo. Se confirma que la causa no es únicamente de presentación: el workflow, ambos extractores y el integrador ST-907 generan/consumen páginas completas. La corrección debe hacerse en el origen y propagarse a todos los integradores. La extracción de PDF escaneados requiere OCR y revisión de regiones gráficas; no se autoriza sustituir ese trabajo por páginas completas.

## 6. Estado

- Auditoría: COMPLETADA.
- Implementación principal: aplicada y validada en el corpus actual.
- Code Review: PASS; se retiró el respaldo temporal versionado del integrador M4.
- QA responsive y navegación/teclado: PASS; axe-core pendiente de finalizar en Actions.
- main: sin modificaciones.
- main: sin modificaciones.


## 7. Resultados de implementación y validación

- Workflows de extracción: runs 47225051854, 47225857169, 47226322839, 47226823304 y 47228224304 PASS.
- Inventario: 261 medios DOCX, 360 imágenes PDF; 131 páginas con capa textual y una página OCR con confianza media 93.84. No se guardan páginas renderizadas como archivos.
- Verificación del ZIP completo: cero directorios *_paginas, cero archivos pagina_completa y cero registros PDF_PAGE_FALLBACK.
- Self-test PASS: escaneo de página completa excluido, figura PDF independiente extraída, orden DOCX párrafo/tabla preservado y marcas finas de encabezado/pie descartadas como falsos positivos.
- En el corpus actual, 24 registros de revisión vectorial correspondían a marcas decorativas; tras el filtro no quedan regiones vectoriales significativas sin resolver. El diagrama escaneado de Dashcam está representado por imágenes independientes image3.png/image4.png del DOCX.
- M11 ST-907: dos figuras independientes, sin duplicados; unidad/arnés junto a su apartado y formulario junto a Registro de IMEI y SIM. M12 JC371: 29 referencias y 28 medios WebP únicos en orden XML DOCX.
- M3/M5/M7/M11/M12 revisados en capturas responsive. QA visual run 131: 71 ejecuciones, cero fallos; cero desbordamientos horizontales, imágenes rotas o imágenes sin alt. M11 y M12 verificados en 390 y 1366 px.
- Navegación/teclado run 131: PASS. Pages build: PASS.
- Axe-core: job en progreso en el paso Instalar Chromium; no se declara PASS ni se simula su resultado.
- Se corrigió el integrador M4 para no generar respaldos temporales versionados; se retiró el archivo histórico del árbol actual. Blob histórico de recuperación: 467ba52cd2b82c69da33bf44759d2c57128a0a59.
- Limitaciones: Beta en dispositivos físicos pendiente; encabezados/pies, formas flotantes y tablas anidadas DOCX no forman parte de la cobertura completa del extractor estructural.

## 8. Dictamen actualizado

La extracción ya no convierte páginas completas en imágenes y el pipeline separa texto y medios. La ubicación de las imágenes intervenidas conserva el orden/contexto DOCX y pasó QA responsive y navegación. El cierre técnico queda condicionado al resultado axe-core y a la revisión Beta manual.


## 9. Revisión del informe axe-core

- Run 47226823167: los tres jobs de QA terminaron SUCCESS (axe-core, navegación/teclado y responsive).
- El informe detallado quedó en estado REVIEW, no PASS sin observaciones: detectó una violación moderada landmark-unique en M12 porque las tablas compartían el mismo nombre accesible. No se detectaron violaciones críticas ni serias.
- Se registraron elementos incomplete en M2, M3, M7, M8, M10 y M12. Los cuatro iframes de vídeo externos de M7 permanecen como frame-tested, lo que requiere comprobación manual del contenido externo; no es una violación confirmada.
- Corrección iniciada en el integrador M12: cada región de tabla recibirá un aria-label único con número y título de sección. Debe confirmarse con una nueva ejecución de QA.
