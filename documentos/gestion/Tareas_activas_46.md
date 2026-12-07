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
- **M8: CERRADO — QA-VIS-077.** Se completó el cotejo de PDF/HTML índices109–115 y web M8 en 360/390/768/1366 px.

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

### Evidencia y cierre M8 — QA-VIS-077
- PDF/HTML índices109–115 (7 páginas) corresponden al capítulo fuente X «Revisión por falla»; no se identificó DOCX específico para M8.
- Web: 4 acordeones, 3 tablas, 3 iconos de advertencia, 0 rotas, 0 alt ausentes, 0 overflow y 0 errores JS/consola.
- La tabla principal se desplaza horizontalmente en móvil y muestra el aviso correspondiente; no hay overflow del documento.
- Sticky «Contenido» se solapa con el encabezado 8.1.1 en 360/390/768 px.
- El contenido coincide con el capítulo fuente y refuerza las restricciones de triage; M8 queda CERRADO en fase observacional.

### Próximos pasos
1. M8 cerrado mediante QA-VIS-077; no se identificó DOCX específico y se usó el capítulo fuente X PDF/HTML índices109–115.
2. Continuar con M9: casos especiales, híbridos/start-stop, vehículos restringidos, desinstalación y reactivación.
3. Revalidar la lista de modelos restringidos contra Word Parte VI párrs.23–75; comparar M9 §§9.4–9.5 con M6 y Word Parte VII párrs.555–721.
4. Investigar la sección 9.2 sobre parabrisas térmicos, que parece incompleta; renderizar M9 en cuatro viewports.

### Restricciones
- No corregir durante la auditoría observacional.
- No inventar una fuente Word para contenido que no aparece en ella.
- No convertir la tabla de primera verificación en autorización para intervenir.
- No modificar main.
