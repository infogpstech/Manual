# Plan de implementación — MAN-UX-CONT-089 / M8

## Objetivo
Completar en M8 dos causas de falla de instalación presentes en la unidad X fuente (páginas 112–113) y no desarrolladas explícitamente en el bloque de no-arranque.

## Cambios
1. Describir los terminales del relé defectuosos por conexión floja/incorrecta, corrosión, sarro o recalentamiento.
2. Describir el circuito expuesto o corto a tierra por aislamiento dañado/contacto con chasis y sus posibles efectos.
3. Mantener la inspección y corrección bajo el procedimiento autorizado; detener y escalar ante conductores expuestos o daño.

## Archivos
- Producción: `modulos/modulo8.html`.
- Evidencia: `documentos/gestion/Auditoria_MAN-UX-CONT-089_M8.md`.
- Continuidad: `documentos/gestion/checkpoint.md`.
- Registro incremental: `documentos/gestion/CHANGESLOGS.md`.

## Respaldo
Blob previo M8: `aa5849c4f91ace9fcceb662e4471312170d17721`. La edición se limita al apartado «El vehículo no arranca después de una prueba de bloqueo».

## Aceptación
- Ambas causas están respaldadas por la fuente.
- No se añaden procedimientos eléctricos invasivos ni se instruye puentear/reemplazar protecciones sin diagnóstico.
- La actuación queda limitada a inspección inicial y escalamiento técnico.
- Auditoría, plan, changelog y checkpoint se incluyen en el mismo commit que el cambio.

## Pruebas
Revisión estática del diff y del contexto. Sin navegador ni QA visual en esta fase.
