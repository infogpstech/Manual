# Auditoría MAN-M2-SPK-PRE-001 — preparación previa del arnés del parlante

- Fecha: 2026-12-06.
- Rama: `redesign/manual-ux-2026-11-30`; HEAD auditado: `45fc8080567152425ec3653fa07cf6a374b7840d`.
- Fuente: Parte VII, párrafo 77.
- Destino: M2 §2.3.4 «Servicio de parlante».
- Backup exacto: `documentos/gestion/respaldo_MAN-M2-SPK-PRE-001/modulo2.html`, blob `b696311eb5c4d193cd5a9d3bd47f80d542a2a1e6`.

## Hallazgo
M2 ya contiene compatibilidad, asignaciones condicionadas, verificación conductor-pin, aislamiento, ubicación y fijación del parlante. No indica que, cuando el trabajo se realiza fuera del taller, los conductores de señal puedan prepararse previamente junto al arnés para reducir el tiempo de intervención.

## Dependencia
La fuente menciona soldadura con estaño para preparar los cables de señal. M4 prioriza uniones mecánicas automotrices por el comportamiento ante vibraciones. La preparación previa debe conservarse como flujo logístico, pero el método de unión debe quedar condicionado al estándar mecánico vigente y al procedimiento aprobado; no se universaliza la soldadura.

## Alcance mínimo
Añadir una oración al bloque de conexión que permita preparar previamente el arnés cuando la instalación se realiza fuera del taller, usando el método de unión aprobado para los conductores y aislando cada conexión. No cambiar pinouts, imágenes ni otros contenidos.

## Estado
AUDITORÍA COMPLETADA; implementación pendiente.
