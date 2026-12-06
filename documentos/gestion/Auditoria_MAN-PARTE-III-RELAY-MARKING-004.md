# Auditoría MAN-PARTE-III-RELAY-MARKING-004 — identificación de conductores del relé

- Fecha: 2026-12-06.
- Rama: `redesign/manual-ux-2026-11-30`; HEAD auditado: `3011874fc167b4ffbb39d136b6b308bf8c6287be`.
- Fuente: Parte III, párrafo 294 (bloque 152 del informe de paridad).
- Destino: M7, «Configuración especial: Mitsubishi L200 GL 2025 con encendido de llave».
- Backup exacto M7: blob `409d3d06c6b680bc30f291d7fa4a3b0b3c36afff`.

## Hallazgo
M7 ya indica identificar y señalizar la línea que proviene del switch y la que continúa hacia el circuito de arranque, pero omite el método concreto de la fuente: retirar parcialmente el aislante y marcar un solo conductor, preferentemente el asociado al pin 30.

## Riesgo y alcance
La indicación debe permanecer dentro del contexto de identificación del circuito descrito, sin sugerir cortes, empalmes ni modificar el pinout. Se añadirá una frase breve y no se cambiará el diagrama ni la topología del relé.

## Estado
AUDITORÍA COMPLETADA; implementación pendiente.


## Implementación y Code Review — 2026-12-06
- M7 incorpora el método fuente de retirar parcialmente el aislante y marcar un solo conductor, preferentemente el correspondiente al pin 30, después de explicar la identificación de las líneas switch/arranque.
- Diff: una frase añadida al párrafo de configuración especial L200 GL 2025; sin cambios de pinout, diagramas, imágenes ni otras secciones.
- Backup blob `409d3d06c6b680bc30f291d7fa4a3b0b3c36afff`: PASS; al retirar la frase nueva se recupera exactamente el archivo anterior.
- Code Review focalizado: PASS; se mantiene el alcance de identificación y señalización.
- Inspección estática: PASS. Beta visual pendiente.

**Estado:** MIGRACIÓN TEXTUAL COMPLETADA.
