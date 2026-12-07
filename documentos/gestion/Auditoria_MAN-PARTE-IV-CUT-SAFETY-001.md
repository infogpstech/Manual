# Auditoría MAN-PARTE-IV-CUT-SAFETY-001 — separación y aislamiento de extremos

- Fecha: 2026-12-07.
- Fuente: Parte IV, párrafos 219 y 250; DOCX blob Git `8cd3a2a4a845585b8d93b209df58bc72fbb9642e`.
- Destino: M7, apartado de ubicación y corte de ignición.
- M7 previo: blob `07fe776f0c5bdc2c1f19091753150d9ff1a47fec`.

## Hallazgo
La fuente indica separar y aislar los extremos del conductor después de un corte para evitar contacto con el chasis u otros circuitos. También indica restaurar la continuidad si el conductor no corresponde al circuito buscado. M7 no conservaba expresamente esta precaución en el apartado de corte de ignición.

## Implementación
Se añade una advertencia condicionada a que exista un procedimiento autorizado para interrumpir el conductor. Si la identificación no corresponde, se indica suspender la intervención y restaurar la continuidad mediante un conector o terminal aprobado, siguiendo el procedimiento de servicio del vehículo.

No se migra la prueba de corte con el motor encendido ni se instruye realizar cortes exploratorios. No se conserva la referencia a picos de tensión como justificación técnica porque no se necesita para transmitir la precaución de aislamiento.

## Estado
Migración textual implementada; revisión Beta pendiente.
