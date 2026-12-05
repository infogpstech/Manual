# Plan — MAN-WORD-MIGRATION-002-GV58LAU-VOLTAGE-001

1. Confirmar fuente DOCX y bloque GV58LAU en destino: completado.
2. Auditar si el rango 8–32 V ya estaba en el texto M2: omisión textual confirmada.
3. Crear respaldo exacto de M2 antes de modificar: completado; blob `0273c2f491102fe0b8b45c172f0004f8bc6d76e1`.
4. Incorporar el rango al conductor rojo, limitado al bloque GV58LAU: completado.
5. Conservar la verificación de etiqueta/ficha técnica de la revisión exacta y no generalizar a otros modelos: completado.
6. Revisar diff y Code Review focalizado: completado; un solo elemento modificado, sin bloqueantes.
7. Actualizar trazabilidad, changelog, checkpoint, tareas y Beta: incluido en este commit.
8. Inspección visual y validación OEM de la unidad/revisión: pendientes; no declarar QA ni validación física.


## Inspección visual de etiqueta y comprobación OEM (2026-12-05)
1. Inspeccionar el recurso M2 del GV58LAU: completado.
2. Registrar los textos de etiqueta: rojo/VIN, negro/GND, blanco/IGN, verde/OUT1, amarillo/OUT2, naranja/IN1-OUT3.
3. Contrastar con tabla fuente: el rótulo rojo/VIN no presenta rango numérico; la tabla textual indica rojo/positivo 8–32 V.
4. Mantener el rango limitado al bloque GV58LAU y sujeto a verificación de la revisión exacta: vigente.
5. Obtener ficha técnica oficial/etiqueta de la revisión física exacta para confirmar el rango y resolver «GV50Lau»/«GV58LAU»: pendiente.
6. Revisar el bloque en móvil/escritorio y documentar Beta: pendiente.
7. No cambiar la imagen ni afirmar validación OEM sin evidencia adicional.
