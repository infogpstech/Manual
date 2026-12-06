# Plan de implementación — MAN-PARTE-VII-PARKING-AREA-CLEANUP-001

- Rama: `redesign/manual-ux-2026-11-30`.
- Base protegida: `main` (NO MODIFICAR).
- Fuente: Parte VII, párrafos 536–539.
- Destino: M4 §4.4.5 «Higiene, herramientas y limpieza».

## Alcance

Migrar el requisito explícito de retirar restos de cable del área donde estuvo estacionado el vehículo. La lista actual ya contempla residuos dentro del vehículo; la nueva indicación complementa esa cobertura sin repetirla.

## Pasos

1. Respaldo exacto de M4 antes de modificar: blob `fbe99e9e3eb87f7a5a662ad5a803ae8bd4cbf1c2`.
2. Añadir un solo elemento a la lista «Limpieza al finalizar el trabajo», indicando que se revise el área de estacionamiento y se retiren los recortes/restos de cable generados durante la instalación.
3. Comparar el archivo modificado contra el respaldo y confirmar que no haya cambios colaterales.
4. Ejecutar Code Review focalizado y verificar la estructura HTML de la lista por inspección del diff.
5. Actualizar checkpoint, changelog, tarea activa y Beta en el commit de implementación.
6. Continuar con la siguiente omisión confirmada de Parte VII o del PDF consolidado, respetando la prioridad y las dependencias.

## Criterios de aceptación

- La zona donde estuvo estacionado el vehículo queda incluida explícitamente en la revisión de limpieza final.
- No se duplican los requisitos de limpieza del interior del vehículo.
- No se altera ningún procedimiento eléctrico ni contenido ajeno a la tarea.
- La fuente Word queda trazada y el respaldo permanece identificable.

**Estado:** listo para implementación.


## Cierre — 2026-12-06

- Implementación completada en M4 §4.4.5 con un único punto de revisión del área de estacionamiento.
- Diff contra el backup exacto: una adición y ninguna eliminación; Code Review focalizado PASS.
- Beta visual/operativa pendiente.

- Commit de implementación: `03a4fd57398948f9e80a6e35375fdfddea5ebb83`.

- Commit de implementación: `03a4fd57398948f9e80a6e35375fdfddea5ebb83`.
