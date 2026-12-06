# Auditoría MAN-SRC-007A — seguridad de inmovilización y medición de IGN (2026-12-06)

- Rama: `redesign/manual-ux-2026-11-30`.
- Archivo auditado: `modulos/modulo7.html`.
- HEAD de referencia del archivo: blob `8ac8fe0ca9f78870658c39dcb9a04c676f84359b`.
- Dependencias internas: M7 §7.5, M7 §§7.2–7.4 y tarea MAN-SRC-007 en `Tareas_activas.md`.

## Hallazgos
1. M7 §7.1 describe el corte del motor de arranque como «El más seguro en carretera», frase que puede interpretarse como autorización para actuar durante la marcha. M7 §7.5 aclara correctamente que el bloqueo de arranque solo impide un nuevo arranque después de apagar el motor y nunca debe utilizarse para detener un vehículo en movimiento.
2. M7 §7.3 indica «Puntee el cable sospechoso» durante la medición de IGN. El término es ambiguo y puede interpretarse como perforar el aislamiento, mientras que §7.5 exige métodos de medición no invasivos.
3. La secuencia ON/START y valores 12 V se mantienen pendientes de revisión por variante y sistema de arranque; esta tarea no los valida ni amplía.

## Acción mínima aprobada
- Sustituir la afirmación «El más seguro en carretera» por la descripción no ambigua de bloqueo de arranque, sin atribuirle seguridad superior.
- Sustituir «Puntee el cable sospechoso» por medición en punto de prueba autorizado con método no invasivo, sin perforar aislamiento ni dañar el conductor.
- No alterar los umbrales ON/START, cableado, diagramas ni otros apartados en esta subetapa.

## Riesgos y dependencias
- La selección de método de apagado depende del diagrama OEM y validación para vehículo/servicio exactos.
- La prueba de señal IGN debe respetar procedimiento del fabricante y excluir SRS, CAN/LIN y otras líneas sensibles.
- No se dispone de vehículo, variante ni documentación OEM concreta para validar valores de tensión.

## Verificación prevista
Diff mínimo contra respaldo, revisión de consistencia con M7 §7.5, conteo de etiquetas y revisión de anclas. No declarar prueba OEM, eléctrica ni Beta física.


## Resultado (2026-12-06)
- M7 actualizado en commit `cf2a767fac2106e3f84c4ecfc9d7cf5e65b9d567`; respaldo `8ac8fe0ca9f78870658c39dcb9a04c676f84359b`.
- Frase de bloqueo de arranque y término de medición IGN corregidos conforme al alcance.
- Revisión estática del diff focalizado: PASS. No se alteraron los valores ON/START ni otros procedimientos.
- Tareas, Beta y changelog actualizados.
- Estado: corrección documental completada; validación OEM y prueba física pendientes.
