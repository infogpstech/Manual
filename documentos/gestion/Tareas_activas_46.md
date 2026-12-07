# Registro de tareas activas — continuación 46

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
- **M7: CERRADO — QA-VIS-076.**
- **M8: EN CURSO.** Configuración, diagnóstico y atención de reclamos.

### Fuentes y alcance M8
- **Web:** modulos/modulo8.html.
- **HTML/PDF convertido:** índices 109–115 se renderizan como contexto documental. No se ha identificado todavía una sección Word fuente directa para todo M8; no atribuir el contenido a un documento que no lo respalda.
- **Referencias cruzadas a revisar:** M4 §4.5 (periféricos), M5 (multímetro y probador), M6 §§6.6–6.7 (desinstalación/reactivación) y M7 §7.5 (fusibles/circuitos).
- **Viewports mínimos:** 360, 390, 768 y 1366 px; expandir todos los acordeones.

### Contenido a cotejar
1. Diagnóstico inicial y tabla de fallas comunes.
2. Unidad sin ubicación, reportes con saltos/retrasos y funcionamiento irregular.
3. Atención de reclamos: vehículo que no arranca tras prueba de bloqueo.
4. Movimiento registrado con vehículo apagado y revisión de señal IGN.
5. Botón de pánico sin respuesta/alertas constantes, descarga de batería y relé con zumbido.
6. Límites de triage: no modificar circuitos, no desconectar batería, no puentear, no atribuir la causa al GPS sin evidencia.
7. Uso de fusibles y relés: instrumento correcto, estado de energización, terminales 30/87a solo cuando el diagrama exacto lo permita.
8. Escalamiento a responsable técnico y coordinación con Monitoreo.

### Próximos pasos
1. Inspeccionar modulos/modulo8.html, CSS, tablas, acordeones, imágenes y navegación.
2. Renderizar HTML/PDF índices109–115 y capturar M8 a 360, 390, 768 y 1366 px.
3. Comprobar overflow de tablas, scroll horizontal, imágenes rotas/alt, escala, orden, recortes y sticky.
4. Verificar que las instrucciones de diagnóstico no contradigan las restricciones de M4/M5/M6/M7 ni conviertan ejemplos en asignaciones universales.
5. Confirmar la trazabilidad de criterios de reemplazo, REC, señales IGN, fusibles y relés con las secciones fuente disponibles.
6. Registrar hallazgos con IDs únicos, actualizar Beta/changelog/checkpoint y continuar.

### Restricciones
- No corregir durante la auditoría observacional.
- No inventar una fuente Word para contenido que no aparece en ella.
- No convertir la tabla de primera verificación en autorización para intervenir.
- No modificar main.
