# Auditoría — MAN-CORR-C07
- Fecha: 2026-12-08.
- Rama: `redesign/manual-ux-2026-11-30`.
- Base protegida: `main` — NO MODIFICAR.
- Fase: 3 — M2: modelos, pinout, periféricos e imágenes.
- Archivo evaluado: `modulos/modulo2.html`, bloque «Configuración de instalación estándar» al final de 2.3.1.
- Fuentes revisadas: siete partes DOCX extraídas, HTML fuente convertido y trazabilidad del artefacto `fuentes-texto-trazabilidad` del run 47971849430 (artifact 16127633465). QA-VIS-064 y QA-VIS-069 ya identifican este bloque; no se crean IDs duplicados.

## 1. Hallazgos por instrucción

### C07-01 — medir la ubicación oculta del dispositivo antes de cortar cables
- **Ubicación web:** M2, apartado 2.3.1, bloque «Configuración de instalación estándar».
- **Fuente DOCX:** no se encontró instrucción equivalente en las siete partes.
- **HTML fuente convertido:** no se localizaron coincidencias.
- **Coincidencia parcial:** Parte IV ¶155 indica que el botón de pánico incluye cables de longitud suficiente y recomienda seleccionar cuidadosamente la ubicación del botón antes de cortar o ajustar su cable. El párrafo se limita al botón; no respalda medir la ubicación oculta del dispositivo GPS.
- **Impacto:** afirmación operativa sin trazabilidad directa localizada.
- **Recomendación:** mantener sin cambios hasta aprobación técnica o fuente específica.

### C07-02 — cortar diagonalmente los conductores no utilizados
- **Ubicación web:** M2, apartado 2.3.1, segundo punto del bloque.
- **Fuente DOCX:** Parte I ¶318 indica que el técnico debe identificar las funciones requeridas y aislar correctamente los conductores no utilizados para evitar falsos contactos o interferencias eléctricas.
- **Resultado:** la fuente respalda el aislamiento, pero no el corte diagonal ni la necesidad de cortar los conductores.
- **Impacto:** la instrucción web añade un método de preparación no localizado en la fuente.
- **Recomendación:** no sustituir «aislar» por «cortar» ni eliminar el procedimiento por iniciativa propia; solicitar validación del responsable.

### C07-03 — mantener longitud de reserva para futuras expansiones o mantenimientos
- **Ubicación web:** M2, apartado 2.3.1, tercer punto del bloque.
- **Fuente DOCX:** Parte III ¶213 requiere calcular el tamaño del arnés según los puntos de conexión y el recorrido hasta el dispositivo, garantizando longitud suficiente y conductores sin tensión. Parte III ¶220 menciona longitud adicional según los puntos y funciones previamente definidos.
- **Resultado:** existe respaldo para dimensionar longitud suficiente/adicional en función de la instalación actual; no se localizó que la finalidad sea reservar cable para futuras expansiones o mantenimientos.
- **Impacto:** amplía el propósito descrito por la fuente.
- **Recomendación:** conservar hasta recibir aprobación; cualquier ajuste debe mantener la planificación de longitud suficiente documentada.

## 2. Riesgos y dependencias
- No modificar el procedimiento del manual por inferencia ni por ausencia de coincidencia textual.
- No convertir la coincidencia parcial de Parte IV ¶155 en una regla general sobre ubicación del GPS.
- No presentar el corte diagonal como práctica validada por Parte I ¶318.
- No confundir longitud suficiente/adicional de montaje con una reserva para ampliaciones futuras.
- Dependencia para cerrar: fuente técnica identificable o aprobación escrita del responsable.

## 3. Decisión de auditoría
Las tres instrucciones se conservan en el HTML sin cambios. La evidencia disponible no permite validarlas íntegramente ni autoriza su eliminación. C07 queda bloqueada para implementación hasta recibir una decisión técnica. La auditoría de fuentes y la trazabilidad quedan completadas.

## 4. Evidencia y procedimiento reproducible
- Artifact: `fuentes-texto-trazabilidad`, run 47971849430, artifact 16127633465.
- Se inspeccionaron los archivos de texto extraídos de las siete partes DOCX y el HTML fuente convertido; los párrafos exactos se contrastaron en Parte I ¶318, Parte III ¶213/220 y Parte IV ¶155.
- Se usó extracción selectiva del ZIP y búsqueda por etiquetas `[PARRAFO n]`; no se modificaron documentos fuente.
- La comparación visual contextual M2 ya está registrada en QA-VIS-070. No se atribuye equivalencia visual a las tres instrucciones, porque no existe bloque correspondiente en la fuente.

## 5. Alcance no realizado
No se editó el bloque HTML, no se alteraron los documentos fuente y no se inventó aprobación. El cierre de la auditoría no equivale a aprobación técnica del contenido.
