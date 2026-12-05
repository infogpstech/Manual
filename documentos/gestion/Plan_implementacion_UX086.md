# Plan UX086 — recuperación segura de contenido M8–M10

**Tarea:** MAN-SRC-011-G-M8-M10  
**Rama:** redesign/manual-ux-2026-11-30  
**Commit de inicio:** e8998484375cf7514dd04d69b704c16ce6c8facc

## Alcance
Reconciliar la matriz de trazabilidad con la recuperación editorial segura ya implementada en M8, M9 y M10. No reabrir cambios funcionales ni copiar procedimientos eléctricos sin aprobación.

## Evidencia
- M8: commit 16fc2c17847c038eb76d9da43443361f0fa00438; flujo de seis pasos y ocho síntomas.
- M9: commit 61ba35d91de85e16a7cd24e0879c18119f8aeafe; evaluación de factibilidad y suspensión.
- M10: commit 5828ffa0c760f8d182377117331f84cae02bf0d3; afirmaciones no respaldadas sustituidas por consulta OEM.

## Decisión editorial
- M8 conserva solo primera verificación no invasiva y derivación; no publica procedimientos de fusibles, relés, cortes, restauración, medición de corriente o batería.
- M9 separa instalación de ubicación GPS y función de bloqueo; detener si no hay procedimiento validado.
- M10 no generaliza características eléctricas por marca; remite a documentación oficial específica.

## Verificación
Actualizar matriz y registros sin cambios de código. Mantener QA de navegador pendiente y procedimientos OEM bloqueados.

## Resultado
- La matriz refleja el alcance implementado de M8, M9 y M10 con referencias de commit.
- Se separa la recuperación editorial segura de procedimientos eléctricos que requieren OEM.
- Sin cambios funcionales en este commit documental.
