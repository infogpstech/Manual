# Registro de tareas activas — continuación 43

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
- **M5: CERRADO — QA-VIS-074.** Se completó el cotejo visual renderizado de PDF/HTML pp.14–20, Word Parte II párrs.1–151 y web M5 en 360/390/768/1366 px. Las discrepancias quedan registradas para corrección posterior.

### Fuentes y alcance M5
- **HTML/PDF convertido:** páginas 14–20, verificar contenido de cada página y medios.
- **Word:** Manual Borrador_parte II.docx, párrafos 1–151.
- **Web:** modulos/modulo5.html y recursos.
- **Viewports mínimos:** 360, 390, 768 y 1366 px; expandir todos los acordeones.

### Antecedentes que deben revalidarse
- **QA-VIS-016:** medidas Torx/hex y sockets 5.5/7/10 mm, incluida referencia Ford Escape 2008–2012, sin respaldo claro en el pasaje fuente.
- **QA-VIS-017:** contradicción entre M3 (no usar brillo para determinar voltaje) y M5 (brillo como referencia aproximada).
- **QA-VIS-018:** duplicación de identificación coaxial/fibra óptica entre M4/M5 y desmontaje entre M5/M6; definir ubicación canónica y alcance.

### Evidencia y cierre M5 — QA-VIS-074
- PDF/HTML pp.14–20: 7 páginas; Word Parte II párrs.1–151: páginas 1–5; web M5 en cuatro viewports.
- Web: cuatro acordeones, 33 imágenes cargadas, 0 rotas, 0 alt ausentes, 5 alt vacíos decorativos, 0 overflow y 0 errores JS/consola.
- QA-VIS-016 confirmado: tamaños específicos y Ford Escape 2008–2012 no respaldados por las fuentes.
- QA-VIS-017 confirmado: brillo del probador coincide con PDF p.15 pero contradice M3; requiere decisión técnica.
- QA-VIS-018 se cierra como no duplicación: los contenidos de coaxial/fibra y desmontaje tienen propósitos complementarios en M4/M5/M6.
- Relé general 12/24 V mencionado en fuente y lista web, pero sin figura equivalente en M3/M4/M5.
- M5 queda CERRADO en fase observacional.

### Próximos pasos
1. Inspeccionar modulos/modulo5.html, assets/css/style.css, recursos, acordeones y navegación.
2. Renderizar HTML/PDF pp.14–20 y Word Parte II párrs.1–151; identificar páginas Word exactas.
3. Capturar M5 web a 360, 390, 768 y 1366 px; comprobar overflow, imágenes rotas/alt, escala, orden, recortes, navegación y comportamiento de acordeones.
4. Comparar multímetro, probador de línea, desarmadores, cúter, pelacables, remachadora, otras herramientas, materiales y medidas con la fuente.
5. Revalidar QA-VIS-016/017/018 y revisar ubicación canónica de cable coaxial/fibra óptica y desmontaje entre M4/M5/M6.
6. Registrar hallazgos nuevos con IDs únicos, actualizar Beta/changelog/checkpoint y continuar.
7. Cerrar M5 solo cuando todas sus secciones y medios del alcance tengan evidencia renderizada.

### Restricciones
- No corregir durante la auditoría observacional.
- No dar por resueltas recomendaciones eléctricas sin validación del responsable/fabricante.
- No modificar main.
- Continuar con la siguiente sección no bloqueada una vez registrado cada bloque.
