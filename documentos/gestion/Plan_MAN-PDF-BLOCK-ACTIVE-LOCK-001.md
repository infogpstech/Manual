# Plan de implementación — MAN-PDF-BLOCK-ACTIVE-LOCK-001

- Rama: `redesign/manual-ux-2026-11-30`.
- Base protegida: `main` (NO MODIFICAR).
- Fuente: `Manual Borrador.pdf`, bloque de paridad 627.
- Destino: M8 §8.1.2, fila «Vehículo no enciende después de activar el bloqueo».
- Backup M8: blob `d32b7f544d775282aff73e0fb0d567f96d801e5a`.

## Alcance

Preservar el contexto operativo de que un bloqueo puede permanecer activo por una solicitud vigente de un usuario autorizado o de un tercero autorizado según las condiciones del servicio. La confirmación corresponde a Monitoreo.

## Pasos

1. Ampliar la celda existente sin crear una fila duplicada.
2. Indicar que Monitoreo confirme si existe una solicitud vigente de un usuario con permisos o de un tercero autorizado según el contrato; mencionar entidad financiera solo como ejemplo condicional.
3. Mantener el registro de la confirmación y la derivación de cualquier revisión eléctrica al procedimiento autorizado.
4. No instruir a desactivar, eludir o puentear el bloqueo; no modificar relés ni fusibles durante el triage.
5. Comparar el diff contra el backup y realizar Code Review focalizado.
6. Actualizar checkpoint, changelog, tareas y Beta en el commit de implementación.

## Criterios de aceptación

- Se conserva el motivo operativo de bloqueo activo que aporta la fuente PDF.
- La orden se verifica con Monitoreo y bajo las condiciones del servicio.
- No se confunde una orden válida con una falla de instalación.
- No se introducen acciones para eludir el bloqueo ni intervenciones eléctricas improvisadas.
- Solo cambia la celda de la fila existente.

**Estado:** listo para implementación.
