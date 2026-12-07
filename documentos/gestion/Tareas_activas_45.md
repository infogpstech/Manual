# Registro de tareas activas — continuación 45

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
- **M6: CERRADO — QA-VIS-075.**
- **M7: EN CURSO.** Señales, relés e inmovilización.

### Fuentes y alcance M7
- **HTML/PDF convertido:** índices 35, 40–50, 60, 63–72, 80–83, 94–98 y 115. La selección es inicial y debe ajustarse si el cotejo identifica páginas adicionales.
- **Word:** Manual Borrador_parte III.docx párrs.242–270; Parte IV párrs.1–300; Parte V párrs.37–255; Parte VI párrs.1–174.
- **Web:** modulos/modulo7.html y recursos.
- **Viewports mínimos:** 360, 390, 768 y 1366 px; expandir todos los acordeones.
- **Elementos multimedia:** registrar imágenes, videos, iframes y recursos externos; distinguir fallos de red de defectos locales.

### Contenido a cotejar
1. Relé automotriz de cinco pines y configuración de corte de ignición.
2. Configuración especial Mitsubishi L200 GL 2025 con encendido de llave.
3. Alimentación positiva constante, apertura de seguros, Central Lock y Sleep Mode.
4. Señales del interruptor de encendido y sistemas Push Start.
5. Localización documental de fusibles, relés y circuitos; ejemplos Ford Escape 2013–2019 y Ford Territory 2025.
6. Corte a bomba de combustible, corte de ignición, BCM y bloqueo de arranque.
7. Inmovilización en motocicletas, Kill Switch, CDI y bomba EFI.
8. Condiciones para detener la intervención y advertencias de seguridad.

### Próximos pasos
1. Inspeccionar modulos/modulo7.html, CSS, scripts, acordeones, imágenes y videos.
2. Renderizar páginas HTML/PDF de la lista inicial y revisar su correspondencia real con las secciones M7.
3. Renderizar Word Parte III/IV/V/VI en los rangos indicados y mapear páginas.
4. Capturar M7 web a 360, 390, 768 y 1366 px; comprobar overflow, imágenes rotas/alt, videos, iframes, navegación, escala, orden y recortes.
5. Comparar pines, señales, diagramas, ejemplos de vehículos y métodos de inmovilización con las fuentes; identificar adiciones y contradicciones.
6. Registrar hallazgos con IDs únicos, actualizar Beta/changelog/checkpoint y continuar.

### Restricciones
- No corregir durante la auditoría observacional.
- No convertir ejemplos de vehículos en reglas universales.
- No asumir que un video externo es evidencia válida si no se puede reproducir o verificar.
- No modificar main.
