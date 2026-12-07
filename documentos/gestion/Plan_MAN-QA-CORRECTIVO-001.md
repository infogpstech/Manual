# Plan MAN-QA-CORRECTIVO-001 — consolidación y priorización del backlog

- **Fecha:** 2026-12-07.
- **Rama:** `redesign/manual-ux-2026-11-30`.
- **Base protegida:** `main` (NO MODIFICAR).
- **Fase:** análisis y planificación; sin implementación.
- **Fuente de hallazgos:** `Auditoria_QA_Visual_Funcional_2026-12-07.md`.
- **Tarea:** `Tareas_activas_51.md`.

## Objetivo
Convertir los hallazgos de la auditoría visual M1–M12 en un backlog único, desambiguado, priorizado y ejecutable. Mantener las diferencias técnicas sin resolver como decisiones pendientes y separar las pruebas Beta físicas de los defectos corregibles por código.

## Secuencia
1. Revisar los hallazgos no resueltos y conservar el estado de cada ID.
2. Desambiguar las colisiones QA-VIS-016, 023, 024 y 031 usando los alias de QA-VIS-089, sin renumerar el historial.
3. Separar decisiones técnicas (pines, alimentación, soldadura, medición de voltaje, alternador) de correcciones editoriales/visuales.
4. Agrupar los hallazgos responsive globales por componente/selector solo después de verificar que la causa sea común.
5. Definir dependencias, prioridad y criterios de aceptación por cambio atómico.
6. Identificar verificaciones Beta que requieren equipo/dispositivo o navegador real.
7. Preparar una matriz final y un plan por lotes.
8. Detenerse antes de editar producción y solicitar autorización expresa.

## Criterios de prioridad
- **P1:** discrepancias técnicas o de conexión que requieren decisión autorizada antes de modificar el procedimiento.
- **P2:** omisiones, contradicciones de contenido, estructura o medios fuente con impacto en la fidelidad del manual.
- **P3:** problemas responsive, navegación, legibilidad, jerarquía visual y presentación editorial.
- **P4:** pruebas manuales/Beta, accesibilidad física, trazabilidad y tareas de validación que no pueden declararse aprobadas por CI.

## Restricciones
- Esta fase no autoriza cambios en HTML, CSS, JavaScript, imágenes, contenido ni estructura productiva.
- No alterar fuentes Word/PDF.
- No cerrar hallazgos por el mero hecho de cerrar la auditoría del módulo.
- No afirmar que las pruebas manuales o físicas se ejecutaron si no hay evidencia.
- Cualquier implementación posterior requiere autorización expresa del responsable.
