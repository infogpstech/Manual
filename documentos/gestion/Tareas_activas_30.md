# Tareas activas — continuación 30

Repositorio: infogpstech/Manual  
Rama: redesign/manual-ux-2026-11-30  
Base protegida: main (NO MODIFICAR).  
Fecha: 2026-12-04.

## MAN-WORD-MIGRATION-002 — revisión focalizada partes II–IV
- **Estado:** cobertura editorial cerrada; sin omisiones materiales confirmadas en el alcance revisado.
- **Auditoría:** `Auditoria_MAN-WORD-MIGRATION-002-PARIDAD-II-IV-002.md`.
- **Plan:** `Plan_MAN-WORD-MIGRATION-002-CIERRE-II-IV-002.md`.
- Parte II: herramientas M5 y preparación/OT M3.
- Parte III: inspección y recepción M3; preinstalación M4.
- Parte IV: arnés, empalmes, encintado y terminales M4; botón de pánico M2; criterios generales de corte/señales M7.
- Restricción: no incorporar instrucciones específicas de corte, conexión por colores/pines ni compatibilidad de motocicletas sin validación OEM.
- QA del cambio M4 commit `9c374db1742e09a9b8fa2dcd8e485c520cf1e4c6`: axe, navegación/teclado y responsive SUCCESS; Pages SUCCESS.
- Respaldo de M4: blob `467ba52cd2b82c69da33bf44759d2c57128a0a59`.

## MAN-A11Y-ARIA-GROUP-M3-001
- **Estado:** corrección aplicada; QA posterior pendiente.
- Commit: `fe26a71faddaa2991a3c9b04745f6dfd9aaabc1d`.
- Cambio: `role="group"` añadido a `.dashboard-warning-layout` para validar semánticamente el nombre accesible de comparación de testigos.
- Siguiente: confirmar axe-core, navegación/teclado, responsive y Pages en este commit.

## Siguiente tarea — MAN-BETA-M3-RECEPCION-001
- Ejecutar revisión Beta manual de M3 en móvil (390 px) y escritorio (1366 px).
- Revisar legibilidad, orden de secciones, imágenes/captions, enlaces profundos, interacción/teclado y coherencia del formulario de recepción.
- Registrar evidencia y defectos reproducibles. No declarar Beta física del vehículo completada: requiere validación de operación real.
