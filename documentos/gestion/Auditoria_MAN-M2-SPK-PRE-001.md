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


## Implementación y Code Review — 2026-12-06
- M2 §2.3.4 incorpora la preparación previa de los conductores de señal junto al arnés cuando el trabajo se realiza fuera del taller.
- El método de unión queda condicionado a la técnica aprobada para los conductores; no se universaliza la soldadura con estaño.
- Se conserva el párrafo siguiente de verificación conductor-pin y aislamiento individual sin modificaciones.
- Diff: un párrafo añadido; sin cambios de pinouts, imágenes, IDs, enlaces, estilos, JavaScript ni otras secciones.
- Code Review focalizado: PASS; al retirar el párrafo nuevo se recupera exactamente el archivo previo.
- Inspección estática: PASS. No se ejecutó navegador ni Beta.

**Estado:** MIGRACIÓN TEXTUAL COMPLETADA; validación visual/Beta pendiente.
