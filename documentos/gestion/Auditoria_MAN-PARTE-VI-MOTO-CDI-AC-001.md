# Auditoría MAN-PARTE-VI-MOTO-CDI-AC-001 — naturaleza de la señal CDI–bobina de alta

- Fecha: 2026-12-06.
- Rama: `redesign/manual-ux-2026-11-30`; HEAD auditado: `e5b25dd60985ed5ee8209abd15bb32e9a3daab19`.
- Fuente: Parte VI, párrafos 3–5.
- Destino: M7, sección «Señal de ahogador (Shock)» en el apartado de motocicletas.
- Backup exacto M7: blob `e5d6dcbb1d7c6c84c4e3a210d36791a56e2db57d`.

## Hallazgo
M7 ya cubre el riesgo de apagado inesperado, la necesidad de aislar la salida GPS mediante interfaz cuando corresponda y la obligación de validar el diagrama específico del CDI. Sin embargo, no explica que algunas configuraciones CDI–bobina pueden manejar señales de corriente alterna y pulsos cuya frecuencia cambia con las revoluciones del motor. Esa diferencia evita tratar el conductor como una alimentación DC constante o aplicar un relé genérico sin validar compatibilidad.

## Migración segura
Añadir una advertencia breve y contextual: el tipo de señal puede ser AC/pulsante y variar con RPM; no asumir DC ni utilizar una interfaz estándar sin especificación compatible. Exigir procedimiento de servicio y validación eléctrica del modelo. No copiar el punto de corte descrito en la fuente ni los detalles de terminales del relé como regla general.

## Estado
AUDITORÍA COMPLETADA; implementación pendiente.


## Implementación y Code Review — 2026-12-06
- Se añadió una advertencia de que algunas señales CDI–bobina de alta pueden ser AC pulsantes y variar con RPM; no deben tratarse como DC constante ni conectarse con relés/interfases genéricos sin validar compatibilidad en la documentación del modelo.
- Diff: un párrafo añadido al contexto existente de señal de ahogador/CDI; no se incorporaron puntos de corte ni asignaciones universales de pines.
- Backup M7 blob `e5d6dcbb1d7c6c84c4e3a210d36791a56e2db57d`: PASS; al retirar el párrafo nuevo se recupera exactamente el archivo anterior.
- Code Review focalizado: PASS; advertencia técnica, sin nuevas instrucciones de conexión.
- Inspección estática: PASS. Beta visual pendiente.

**Estado:** MIGRACIÓN TEXTUAL COMPLETADA.
