# Registro de tareas activas — continuación 42

## MAN-QA-VISUAL-FUNCIONAL-002 — auditoría visual comparativa por módulos
- **Rama:** redesign/manual-ux-2026-11-30.
- **Fase:** auditoría observacional y comparación visual renderizada; no modificar ni corregir código, contenido, estilos, imágenes o estructura.
- **Auditoría única:** documentos/gestion/Auditoria_QA_Visual_Funcional_2026-12-07.md.
- **Normas:** documentos/gestion/NORMAS_DESARROLLO.md y documentos/gestion/Normas_repositorio.md.

### Estado
- **M1: CERRADO — QA-VIS-055.**
- **M2: CERRADO — QA-VIS-070.**
- **M3: CERRADO — QA-VIS-072.**
- **M4: EN CURSO.** Arnés, conexiones, calibres, tendido, empalmes, encintado, terminales y periféricos.

### Fuentes y alcance M4
- **HTML/PDF convertido:** índices de página 10–12 (pinout de accesorios de audio), 35–50 (relés, cables, arnés y conexiones) y 84–90 (micrófono, parlante, buzzer y sensores). Confirmar el contenido real de cada página en el render.
- **Word:** Manual Borrador_parte III.docx, párrafos 194–236; Manual Borrador_parte IV.docx, párrafos 21–138.
- **Web:** modulos/modulo4.html y sus recursos.
- **Viewports mínimos:** 360, 390, 768 y 1366 px; expandir todos los acordeones.

### Antecedentes que deben revalidarse
- **QA-VIS-014:** advertencia general contra soldadura que contradice la recomendación fuente específica para micrófono.
- **QA-VIS-015:** faltan detalles de conexión y ubicación del micrófono en su sección web.
- **QA-VIS-016:** afirmación «Norma Técnica» sobre Western Union sin referencia normativa identificada.
- **QA-VIS-072:** imagen del relé general 12/24 V no localizada en M3/M4/M5; M4 debe verificar si existe un recurso específico.

### Próximos pasos
1. Inspeccionar modulos/modulo4.html, assets/css/style.css, recursos, acordeones y navegación.
2. Renderizar las páginas HTML/PDF 10–12, 35–50 y 84–90; revisar imágenes, tablas, texto posicionado y dimensiones.
3. Renderizar Word Parte III párrs.194–236 y Parte IV párrs.21–138; identificar páginas Word exactas y correspondencia.
4. Capturar M4 web a 360, 390, 768 y 1366 px; comprobar overflow, imágenes rotas/alt, escala, orden, recortes, navegación y contenido de periféricos.
5. Comparar arnés, calibres 16/22, puntos de conexión, tendido, empalmes, encintado, terminales, relés y periféricos con las fuentes.
6. Revalidar QA-VIS-014–016, registrar nuevos hallazgos con IDs únicos y actualizar Beta/changelog/checkpoint.
7. Cerrar M4 solo cuando todas sus secciones y medios del alcance tengan evidencia renderizada.

### Restricciones
- No corregir durante la auditoría observacional.
- No dar por resueltas recomendaciones eléctricas sin validación del responsable/fabricante.
- No modificar main.
- Continuar con la siguiente sección no bloqueada una vez registrado cada bloque.
