# Plan de implementación MAN-PARTE-VII-NOSTART-FUSE-001

## Fase 1 — Preparación
- Rama: `redesign/manual-ux-2026-11-30`; base protegida `main` sin cambios.
- Destino: `modulos/modulo7.html`, sección 7.1.
- Respaldo: capturar el blob exacto de M7 antes de editar.
- M8 se mantiene sin cambios; su tabla de triage seguirá derivando la revisión eléctrica al procedimiento autorizado.

## Fase 2 — Implementación
Añadir un bloque acotado que cubra:
- causas posibles de no arranque después de intervenir ignición/bomba;
- inspección inicial del circuito intervenido;
- identificación del fusible con manual del vehículo, leyenda de caja o fuente técnica confiable;
- comprobación de los puntos de prueba con instrumento adecuado y con el circuito en el estado requerido;
- interpretación de tensión en ambos lados, incluyendo el caso en que ninguno tenga tensión;
- prohibición de medir continuidad con circuito energizado;
- reemplazo solo por tipo y amperaje especificados, sin puentes ni sobredimensionamiento;
- revisión del cableado antes de volver a energizar y suspensión si el fusible vuelve a abrirse.

No recomendar desconexión de batería ni pruebas invasivas sobre circuitos electrónicos.

## Fase 3 — Revisión
- Comparar M7 con el respaldo y confirmar que el único cambio sea el bloque nuevo.
- Code Review focalizado sobre exactitud, seguridad, compatibilidad con M8 y coherencia con las normas del manual.
- Inspección estática manual del HTML y de la ubicación.
- Beta visual/práctica queda pendiente; no declarar pruebas físicas.

## Fase 4 — Registro y continuidad
Actualizar tarea, auditoría, changelog y checkpoint; commit final y continuar con los siguientes candidatos de Parte VII.
