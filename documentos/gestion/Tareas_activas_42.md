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
- **M4: CERRADO — QA-VIS-073.** Se completó el cotejo visual renderizado de PDF/HTML índices 10–12, 35–50 y 84–90; Word Parte III párrs.194–236 y Parte IV párrs.21–138; y web M4 en 360/390/768/1366 px. Los hallazgos permanecen para validación/corrección posterior, sin bloquear el cierre observacional.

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

### Evidencia y cierre M4 — QA-VIS-073
- 26 páginas fuente HTML/PDF renderizadas; 14 páginas Word renderizadas; 5 acordeones web expandidos en cuatro viewports.
- Web: 24 imágenes cargadas, 0 rotas, 0 alt ausentes, 4 alt vacíos decorativos, 0 overflow y 0 errores JS/consola.
- QA-VIS-014/015/016 confirmados: contradicción sobre soldadura del micrófono, periféricos 4.5 sin imágenes/pinouts/ubicación y afirmación «Norma Técnica» Western Union sin referencia.
- El relé general 12/24 V sigue sin imagen equivalente; el diagrama de relé de motocicleta no es equivalente.
- M4 queda CERRADO en fase observacional; no se corrigen hallazgos durante esta fase.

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
