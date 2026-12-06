# Auditoría MAN-PARTE-IV-CRIMP-TERMINAL-002 — evitar recorte de hebras al crimpar dos conductores

- Fecha: 2026-12-06.
- Rama: `redesign/manual-ux-2026-11-30`; HEAD auditado: `a0056b1630fd6d56393f3946afb61420a422d9d9`.
- Fuente: Parte IV, párrafo 107.
- Destino: M4, apartado «Técnicas para remachar».
- Backup exacto M4: blob `f50d296ecfc5500c8b4bfd3b29784e28b5710185`.

## Hallazgo
M4 ya explica cómo entrelazar y peinar uniformemente las hebras al remachar dos conductores juntos, pero no indica expresamente que no deben cortarse hebras para hacerlos caber en el terminal. La fuente sí lo señala en el ejemplo de dos conductores unidos a una terminal hembra.

## Criterio técnico
La indicación se generalizará con una condición necesaria: no recortar hebras para forzar el ajuste; utilizar un terminal dimensionado y especificado para la cantidad y calibre de conductores. Si no caben sin forzar, elegir una conexión aprobada alternativa. No se migrará el esquema específico blanco/café ni la asignación a pines 85/30, porque depende de una configuración de relé no suficientemente contextualizada para convertirla en regla general.

## Estado
AUDITORÍA COMPLETADA; implementación pendiente.


## Implementación y Code Review — 2026-12-06
- Se añadió que no deben cortarse hebras para forzar dos conductores dentro de un terminal; se exige terminal dimensionado/especificado para la cantidad y calibre, o una conexión aprobada alternativa.
- Diff: una oración añadida al párrafo de técnicas de remachado; no se añadió el esquema específico de cable blanco/café ni pines 85/30.
- Backup M4 blob `f50d296ecfc5500c8b4bfd3b29784e28b5710185`: PASS; la reversión exacta de la oración recupera el archivo anterior.
- Code Review focalizado: PASS; evita el recorte de conductores y no autoriza sobrecargar terminales.
- Inspección estática: PASS. Beta visual pendiente.

**Estado:** MIGRACIÓN TEXTUAL COMPLETADA.
