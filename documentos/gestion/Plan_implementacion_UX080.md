# Plan UX080 — retirar la prueba invasiva de identificación de ignición en M7

**Tarea:** MAN-UX-SAFETY-011  
**Fase:** P0 — seguridad y exactitud técnica  
**Rama:** `redesign/manual-ux-2026-11-30`  
**Commit de inicio:** 2361b4148d2c88fc07da730c06cea1f3c8d862cf

## Alcance
Auditar y preparar la retirada o sustitución mínima del bloque «Prueba de confirmación de Ignición» en M7, que recomienda cortar un cable sospechoso e intentar arrancar el vehículo.

## Evidencia
- Archivo auditado: `modulos/modulo7.html`, bloque de prueba de confirmación de ignición, línea 361.
- Auditorías previas: `Auditoría.md` líneas 735, 871, 1149 y 1659.
- Priorización: `Consolidacion_prioridades_UX.md`, P0; exige fuente OEM y revisión experta antes de editar/aprobar.
- Respaldo exacto: blob `f2a07294533cfc709e2d1d330e17dbede6c4c94d`.

## Requisitos de implementación (sujetos a aprobación)
1. Eliminar la recomendación de cortar conductores para identificar señales.
2. No sustituirla por pinouts, colores, puentes, ubicaciones, puntos de corte ni mediciones no validadas.
3. La redacción mínima debe remitir a documentación OEM específica y aprobación técnica autorizada.
4. Preservar el resto del contenido y la estructura de M7.

## Bloqueo y decisión
La consolidación P0 establece que no se deben editar procedimientos eléctricos sin aprobación OEM/técnica. No hay en el entorno una ficha o diagrama OEM que permita aprobar un procedimiento alternativo. Por tanto, esta fase queda auditada y documentada, pero la modificación de M7 no se ejecutará hasta recibir esa validación. La instrucción de riesgo permanece identificada como pendiente crítica; este registro no implica que esté corregida.

## Validación prevista tras desbloqueo
- Respaldo exacto y comparación inversa del bloque.
- HTML balanceado, IDs sin cambios, diff limitado al párrafo objetivo.
- Code Review sin incidencias bloqueantes.
- Pruebas estáticas y build Pages; el deploy no sustituye QA visual/browser.

## Siguiente
Mientras se obtiene aprobación OEM/técnica, continuar con auditorías y correcciones no eléctricas que no alteren instrucciones técnicas.
