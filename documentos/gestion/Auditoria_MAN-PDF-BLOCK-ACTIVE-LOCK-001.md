# Auditoría — MAN-PDF-BLOCK-ACTIVE-LOCK-001

Fecha: 2026-12-06  
Rama: `redesign/manual-ux-2026-11-30`  
Fuente: `Manual Borrador.pdf`, bloque de paridad 627, apartado «Posibles causas relacionadas con la instalación / Bloqueo activado».  
Destino: `modulos/modulo8.html`, §8.1.2 «Fallas comunes», fila «Vehículo no enciende después de activar el bloqueo».

## Hallazgo

La fuente consolidada indica que un vehículo puede no arrancar porque la función de bloqueo permanece activa. Añade que la solicitud puede proceder de otro usuario con acceso a la plataforma o de un tercero autorizado —por ejemplo, una entidad financiera— según las condiciones del servicio. La solución indicada es consultar con Monitoreo el estado actual del dispositivo y de la función, realizar las pruebas correspondientes y documentar el resultado.

M8 ya incluye la fila de «Vehículo no enciende después de activar el bloqueo» y ordena confirmar el estado con Monitoreo, derivar la revisión eléctrica al procedimiento autorizado y no modificar relés ni fusibles durante el triage. Falta conservar el contexto de que el bloqueo puede ser una orden vigente autorizada y no necesariamente una falla de instalación.

## Clasificación

- Estado: **COBERTURA PARCIAL; CONTEXTO OPERATIVO FALTANTE CONFIRMADO**.
- Tipo: diagnóstico de estado de bloqueo y autorización del servicio.
- El contexto de usuarios/terceros no debe interpretarse como autorización para que el técnico active, desactive o anule el bloqueo.
- La condición de una entidad financiera solo aplica cuando el contrato y el servicio la contemplen.
- No se añaden pasos eléctricos ni instrucciones para puentear, retirar relés o forzar el arranque.

## Decisión de migración

Ampliar la celda de primera verificación de M8 §8.1.2 para indicar que Monitoreo debe confirmar si existe una solicitud de bloqueo vigente emitida por un usuario autorizado o por un tercero autorizado según las condiciones del servicio (por ejemplo, una entidad financiera cuando corresponda). Registrar la confirmación y mantener la derivación de cualquier revisión eléctrica al procedimiento aprobado.

Conservar la prohibición actual de modificar relés o fusibles durante el triage.

## Evidencia y respaldo

- HEAD al iniciar: `967e12dcde21b4acd4ab3d4726b74efcef181ae0`.
- `main` protegida: `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`; no se modifica.
- Respaldo exacto previo de `modulos/modulo8.html` (blob): `d32b7f544d775282aff73e0fb0d567f96d801e5a`.
- M8 ya contempla consultar con Monitoreo el estado del bloqueo, pero no menciona una solicitud vigente de un usuario autorizado o de un tercero autorizado.
- Se revisaron las referencias de M1–M12; no aparece el contexto específico de usuarios con acceso o terceros/entidades financieras.
- La fuente PDF original no se modifica.

## Verificación prevista

1. Ampliar únicamente la celda de la fila existente en M8 §8.1.2.
2. Comparar el diff contra el backup y confirmar que solo cambie esa celda.
3. Code Review focalizado para asegurar que no se instruya a desactivar o eludir el bloqueo.
4. Añadir comprobación Beta de comprensión y lectura móvil/escritorio.

**Estado:** auditoría y plan completados; implementación pendiente.


## Cierre de implementación — 2026-12-06

- La fila existente de M8 §8.1.2 ahora contempla que el bloqueo puede mantenerse activo por una solicitud vigente de un usuario autorizado o de un tercero autorizado conforme al servicio; la entidad financiera se menciona solo cuando el contrato lo contemple.
- Se mantiene la consulta a Monitoreo, el registro del resultado y la derivación eléctrica al procedimiento aprobado.
- No se agregaron instrucciones para desactivar/eludir el bloqueo ni para modificar relés/fusibles durante el triage.
- Diff contra backup `d32b7f544d775282aff73e0fb0d567f96d801e5a`: una celda modificada, sin filas agregadas o eliminadas.
- Code Review focalizado: **PASS**.
- Pendiente: validación Beta de lectura de tabla en móvil/escritorio.
- Commit de implementación: se registrará en el checkpoint de cierre.

**Estado:** migración textual implementada; Beta pendiente.
