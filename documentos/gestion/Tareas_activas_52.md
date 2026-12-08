# Registro de tareas activas — continuación 52

## MAN-QA-CORRECTIVO-002 — convertir auditoría visual completa en backlog ejecutable y plan por fases

- **Fecha:** 2026-12-07.
- **Rama:** `redesign/manual-ux-2026-11-30`.
- **Base:** `main` — NO MODIFICAR.
- **Fase actual:** planificación de ejecución; no se realizan cambios productivos en esta tarea.
- **Auditoría:** `Auditoria_QA_Visual_Funcional_2026-12-07.md` (QA-VIS-001–090).
- **Backlog ejecutable:** `Backlog_ejecutable_QA_VIS_001-090.md`.
- **Plan por fases:** `Plan_MAN-QA-CORRECTIVO-002.md`.
- **Checkpoint de inicio:** MAN-CP-MAN-QA-CORRECTIVO-002-INICIO-111.

### Objetivo
Convertir cada hallazgo accionable de la auditoría visual en una tarea atómica con identificadores, archivos, acciones, dependencias y aceptación. Distinguir defectos reales de registros de auditoría, evidencia y cierres observacionales. Ordenar la implementación por fases sin repetir trabajos ya cerrados.

### Entregables
- [x] Backlog ejecutable con mapeo completo QA-VIS-001–090.
- [x] Tareas agrupadas por archivo/área, con acción concreta y criterio de aceptación.
- [x] Dependencias técnicas y editoriales identificadas; contenido sin fuente queda bloqueado.
- [x] Colisiones históricas QA-VIS-016/023/024/031 desambiguadas mediante alias sin renumerar.
- [x] Plan por fases 0–7 con dependencias, orden, criterios de salida y ciclo de control.
- [x] Tarea siguiente indicada en checkpoint y plan.

### Tarea siguiente
**MAN-CORR-A02 — corrección del solapamiento sticky/encabezados en móvil/tablet.**
- Primero inspeccionar causa real y selectores en `assets/css/style.css`, `assets/js/navigation.js` y módulos afectados.
- Preparar respaldo exacto de los archivos involucrados.
- Implementar el cambio mínimo en lote aislado, revisar diff/Code Review y capturar vista móvil/escritorio.
- No mezclar esta corrección con contenido técnico.
- Esta tarea se inicia en una fase de implementación posterior con checkpoint de inicio.

### Restricciones
- No modificar `main`.
- No alterar Word/PDF fuente.
- No modificar producción durante la conversión del backlog.
- No resolver contradicciones técnicas por suposición.
- No cerrar hallazgos solo porque se cerró la auditoría observacional.
- No marcar pruebas manuales/Beta como PASS sin evidencia.

