# Registro de tareas activas — continuación 44

## MAN-QA-VISUAL-FUNCIONAL-002 — auditoría visual comparativa por módulos
- **Rama:** redesign/manual-ux-2026-11-30.
- **Fase:** auditoría observacional y comparación visual renderizada; no modificar ni corregir código, contenido, estilos, imágenes o estructura.
- **Auditoría única:** documentos/gestion/Auditoria_QA_Visual_Funcional_2026-12-07.md.
- **Normas:** documentos/gestion/NORMAS_DESARROLLO.md y documentos/gestion/Normas_repositorio.md.

### Estado
- **M1: CERRADO — QA-VIS-055.**
- **M2: CERRADO — QA-VIS-070.**
- **M3: CERRADO — QA-VIS-072.**
- **M4: CERRADO — QA-VIS-073.**
- **M5: CERRADO — QA-VIS-074.**
- **M6: CERRADO — QA-VIS-075.** Se completó el cotejo visual renderizado de PDF/HTML pp.100–108, Word Parte VII párrs.555–721 y web M6 en 360/390/768/1366 px.

### Fuentes y alcance M6
- **HTML/PDF convertido:** páginas 100–108.
- **Word:** Manual Borrador_parte VII.docx, párrafos 555–721.
- **Web:** modulos/modulo6.html y recursos.
- **Viewports mínimos:** 360, 390, 768 y 1366 px; expandir todos los acordeones.

### Antecedentes que deben revalidarse
- **QA-VIS-019:** omisión del método fuente de localización del GPS siguiendo el cable del botón de pánico y de su figura.
- **QA-VIS-020:** falta el umbral de un mes para reactivación y las condiciones para reemplazar una unidad descontinuada por unidad REC.
- **QA-VIS-021:** procedimiento detallado de desmontaje/almacenamiento como contenido adicional sin fuente directa identificada en los pasajes cotejados.

### Evidencia y cierre M6 — QA-VIS-075
- PDF/HTML pp.100–108 (9 páginas); Word Parte VII párrs.555–721 (páginas principales 22–28; p.14 fue coincidencia repetida del párrafo 635); web en cuatro viewports.
- Web: 7 acordeones, 2 imágenes, 0 rotas, 0 alt ausentes, 1 alt vacío decorativo, 0 overflow y 0 errores.
- QA-VIS-019/020 confirmados: faltan método/figura del botón de pánico y umbral de un mes/condición REC. QA-VIS-021 se cierra: el procedimiento sí está respaldado por PDF pp.25–28.
- M6 queda CERRADO en fase observacional.

### Próximos pasos
1. Inspeccionar modulos/modulo6.html, assets/css/style.css, recursos, acordeones y navegación.
2. Renderizar HTML/PDF pp.100–108 y Word Parte VII párrs.555–721; identificar páginas Word exactas.
3. Capturar M6 web a 360, 390, 768 y 1366 px; comprobar overflow, imágenes rotas/alt, escala, orden, recortes, navegación y acordeones.
4. Comparar localización del GPS, botón de pánico, desmontaje, retiro, restauración del cableado original, pruebas posteriores, documentación y notificación al centro de monitoreo.
5. Revalidar umbral de un mes, reprogramación y reemplazo por unidad REC frente a la fuente.
6. Registrar hallazgos nuevos con IDs únicos, actualizar Beta/changelog/checkpoint y continuar.
7. Cerrar M6 solo cuando todas sus secciones y medios del alcance tengan evidencia renderizada.

### Restricciones
- No corregir durante la auditoría observacional.
- No dar por resueltas condiciones operativas sin validación del responsable.
- No modificar main.
- Continuar con la siguiente sección no bloqueada una vez registrado cada bloque.
