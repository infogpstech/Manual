# Auditoría MAN-M2-FUEL-001 — alcance de integración del sensor de nivel de combustible

- Fecha: 2026-12-06.
- Rama: `redesign/manual-ux-2026-11-30`; HEAD auditado: `9635ac1b0430269277f5744871a1667eb7d74757`.
- Fuente: Parte VII, párrafos 125–133.
- Destino: M2 §2.3.6, subsección «Sensor de nivel de combustible».
- Backup exacto: `documentos/gestion/respaldo_MAN-M2-FUEL-001/modulo2.html`, blob `ba69c15e3c8930a00040280d3b279863072cd2ec`.

## Hallazgo
M2 ya explica que el método depende del tipo de sensor, tanque e interfaz y exige compatibilidad y documentación específica. La fuente agrega tres precisiones no expresadas: la integración se describe para GV300W y GV310LAU, el periférico se utiliza con poca frecuencia y el manual no desarrolla un procedimiento general porque instalación/calibración varían por sensor.

## Alcance mínimo
Añadir esas precisiones de forma condicionada: los modelos citados no garantizan compatibilidad de todas las revisiones; confirmar ficha técnica exacta; no ofrecer un procedimiento único ni parámetros de calibración genéricos. Mantener la exigencia de consultar documentación del sensor y módulo.

## Verificación
Cotejo de párrafos 125–133; backup exacto; diff limitado al párrafo de descripción; Code Review focalizado e inspección estática. No depender de Actions ni declarar QA de navegador no ejecutado.

## Estado
AUDITORÍA COMPLETADA; implementación pendiente.


## Implementación y Code Review — 2026-12-06
- M2 §2.3.6 incorpora las referencias condicionadas a GV300W/GV310LAU, sujetas a compatibilidad de la revisión exacta.
- Se aclara que es un periférico de uso poco frecuente y que no existe procedimiento único de instalación/calibración, porque depende del sensor, tanque y módulo.
- Se mantienen las instrucciones existentes de consultar documentación técnica específica y no usar pinouts/calibraciones genéricos.
- Diff: un único párrafo sustituido; sin cambios de imágenes, IDs, enlaces, estilos, JavaScript ni otros apartados.
- Code Review focalizado: PASS; al revertir el párrafo nuevo se recupera exactamente el contenido del backup.
- Inspección estática: PASS. No se ejecutó navegador ni Beta.

**Estado:** MIGRACIÓN TEXTUAL COMPLETADA; validación visual/Beta pendiente.
