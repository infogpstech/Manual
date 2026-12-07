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
- **M7: CERRADO — QA-VIS-076.** Se completó el cotejo visual renderizado de 33 páginas PDF/HTML, 39 páginas Word y web M7 en 360/390/768/1366 px.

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

### Evidencia y cierre M7 — QA-VIS-076
- 33 páginas PDF/HTML y 39 páginas Word renderizadas; web M7 en cuatro viewports.
- Web: 5 acordeones, 53 imágenes, 0 rotas, 0 alt ausentes, 1 alt vacío decorativo, 0 overflow, 0 errores y 6 iframes (4 IDs únicos).
- Los iframes se ven negros en capturas automatizadas; existen enlaces alternativos de YouTube, pero no se certifica reproducción.
- Sticky «Contenido» se solapa con encabezado en 360/390/768 px; galerías horizontales presentan espacios verticales excesivos.
- Trazabilidad confirmada para relés, L200, Escape, Territory, bomba, BCM, bloqueo de arranque, motocicletas y señales.
- Se resuelve QA-VIS-072: M7 incorpora imágenes de relé general 12/24 V.
- M7 queda CERRADO en fase observacional.

### Próximos pasos
1. M7 cerrado mediante QA-VIS-076; la reproducción de videos y el diseño de galerías quedan pendientes de verificación/corrección.
2. Continuar con M8: configuración y diagnóstico, resolución de fallas, atención de reclamos y derivación técnica.
3. Revisar el contenido M8 como material web ampliado; cotejar referencias con M6/M7 y páginas fuente 109–115, sin atribuirle una fuente inexistente.
4. Renderizar M8 en 360/390/768/1366 px y actualizar Beta/checkpoint.

### Restricciones
- No corregir durante la auditoría observacional.
- No convertir ejemplos de vehículos en reglas universales.
- No asumir que un video externo es evidencia válida si no se puede reproducir o verificar.
- No modificar main.
