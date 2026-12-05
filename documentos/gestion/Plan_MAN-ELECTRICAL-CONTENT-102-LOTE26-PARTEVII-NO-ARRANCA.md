# Plan — MAN-ELECTRICAL-CONTENT-102, lote 26 / Parte VII: vehículo no arranca después de bloqueo

- Rama: `redesign/manual-ux-2026-11-30`; `main` protegida.
- Fuente: Parte VII DOCX, fallas de instalación (515–592), «El vehículo no enciende después de realizar el corte».
- Destino: M8 §8.3.

## Auditoría
M8 cubría atención de reclamos, fallas de periféricos y relé con zumbido, pero faltaba un flujo específico para la pérdida de arranque posterior a una prueba de bloqueo. La fuente incluye pinout 87a y una instrucción de invertir terminales; no se generalizan por depender del circuito/relé exacto.

## Implementación
- Suspender nuevas pruebas y mantener el vehículo detenido en lugar seguro.
- Registrar el evento y hacer inspección visual no invasiva.
- Identificar fusibles/relés solo con manual y diagrama OEM.
- Verificar fusibles con instrumento/estado correcto; continuidad solo en circuito desenergizado.
- Reemplazar únicamente con mismo tipo/amperaje si se confirma daño; no puentear ni aumentar capacidad.
- Escalar cualquier discrepancia o falla persistente.

## Resultado
M8 §8.3 ampliado. Sin pinouts ni instrucciones de inversión de conexiones.
