# Plan — MAN-ELECTRICAL-CONTENT-102, lote 22 / Parte VII: pruebas manuales y Monitoreo

- Rama: `redesign/manual-ux-2026-11-30`; `main` protegida.
- Fuente: Parte VII DOCX, «6. Pruebas de funcionamiento» y «8.4 Pruebas con Monitoreo».
- Destino: M4 §4.4.1; reconciliación de M4 §4.4.6.

## Auditoría
M4 ya incluía alimentación, ignición, bloqueo, apertura, pánico y periféricos. La lista fuente añade comunicación y señal GNSS explícitas; también conviene distinguir funciones instaladas de no aplicables y separar comprobación manual de validación remota.

## Implementación
- Añadir comunicación y posicionamiento GNSS al checklist manual.
- Precisar el registro de resultado por función y el alcance de periféricos.
- Mantener pruebas de bloqueo bajo procedimiento autorizado, sin vehículo en movimiento.
- Reconciliar la fila de Monitoreo, ya cubierta en M4 §4.4.6, para que refleje el flujo real.

## Resultado
Checklist ampliado; sin cambios en JS/CSS ni en otros módulos. Beta física de funciones permanece pendiente.
