# Registro de tareas activas — continuación 41

## MAN-QA-VISUAL-FUNCIONAL-002 — auditoría visual comparativa por módulos
- **Rama:** redesign/manual-ux-2026-11-30.
- **Fase:** auditoría observacional y comparación visual renderizada; no modificar ni corregir código, contenido, estilos, imágenes o estructura.
- **Auditoría única:** documentos/gestion/Auditoria_QA_Visual_Funcional_2026-12-07.md.
- **Normas:** documentos/gestion/NORMAS_DESARROLLO.md y documentos/gestion/Normas_repositorio.md.

### Estado
- **M1: CERRADO — QA-VIS-055.**
- **M2: CERRADO — QA-VIS-070.** Fuente HTML/PDF y Word Parte I renderizadas; web M2 capturada en móvil, tablet y escritorio. Los hallazgos quedan para fase de corrección posterior.
- **M3: EN CURSO.** Continuar el cotejo visual y responsive de recepción, identificación del vehículo, inspección, encendido, baterías y verificación de voltaje.

### Fuentes y alcance M3
- **Rango DOCX confirmado:** Parte II, párrafos 155–259. El texto extraído contiene recepción, formulario, aproximación, identificación, aseguramiento del área, inspección y procedimiento de encendido; las imágenes fuente se ubican en párrafos 171–259.
- PDF consolidado: pp.20–35, según el plan MAN-QA-VISUAL-FUNCIONAL-002.
- Word: Manual Borrador_parte II.docx, fragmentos que contienen recepción, aproximación al cliente, identificación del vehículo, inspección, encendido y preparación del vehículo.
- Web: modulos/modulo3.html y sus recursos referenciados.
- HTML convertido: documentos/fuentes/manual/manual.html; localizar y renderizar los índices exactos de página correspondientes a PDF pp.20–35.
- Viewports web mínimos: móvil 390 px, tablet 768 px y escritorio 1366 px. Revisar también 360 px cuando sea necesario para confirmar adaptación estrecha.

### Antecedentes que deben revalidarse, no copiarse sin cotejo
- QA-VIS-010: secuencia de recepción, aproximación al cliente y posible repetición del saludo.
- QA-VIS-011: dos secuencias distintas en la fuente para Smart Key; decisión técnica pendiente.
- QA-VIS-012: diferencia entre estimación de voltaje por brillo del probador y uso de multímetro; requiere validación técnica.
- QA-VIS-013: fotografía fuente de baterías reales en serie/paralelo ausente en M3.
- QA-VIS-042: correspondencia y ubicación editorial de figuras de baterías; las fuentes PDF/DOCX ya se renderizaron, pero debe cotejarse el destino y la presentación web M3.

### Próximos pasos
1. Inspeccionar modulos/modulo3.html, assets/css/style.css, recursos y navegación antes de cualquier cambio.
2. Localizar las páginas físicas exactas del PDF y los párrafos/páginas Word Parte II; renderizar únicamente las páginas pertinentes.
3. Capturar M3 web a 390, 768 y 1366 px, con acordeones expandidos; comprobar overflow, imágenes rotas/alt, alineación, proporciones, orden, recortes y navegación.
4. Comparar fuente PDF/HTML, Word y web lado a lado; registrar hallazgos nuevos con IDs únicos en la auditoría única.
5. Actualizar Beta, changelog y checkpoint; cerrar M3 solo cuando todas sus secciones y medios del alcance tengan evidencia renderizada.

### Restricciones
- No corregir durante la auditoría observacional.
- No dar por resueltos hallazgos técnicos sin validación del responsable/fabricante.
- No modificar main.
- Continuar con la siguiente sección no bloqueada una vez registrado cada bloque.
