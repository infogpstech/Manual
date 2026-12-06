# Auditoría MAN-M5-SCREW-001 — prohibición de cinceles y herramientas de impacto en desmontaje

- Fecha: 2026-12-06.
- Rama: `redesign/manual-ux-2026-11-30`; HEAD auditado: `64c8074dc42fe372d03be6c8cecd9d7ebfcc71fc`.
- Fuente: Parte II, bloque 21.
- Destino: M5, apartado de uso y precauciones del desarmador.
- Backup exacto: `documentos/gestion/respaldo_MAN-M5-SCREW-001/modulo5.html`, blob `9b522f3bcb5bf1181fbf1b60c7b7a5ded7a20b92`.

## Hallazgo
M5 ya limita el uso del desarmador plano a tapas/puntos diseñados para la herramienta, prefiere útiles plásticos para clips y prohíbe usar el desarmador como palanca excesiva o herramienta de impacto. El bloque de fuente también menciona expresamente no utilizar cinceles ni herramientas de impacto para desmontar paneles; la prohibición de cinceles no está escrita en el apartado actual.

## Alcance mínimo
Ampliar una sola precaución para indicar que no se deben usar cinceles ni herramientas de impacto para liberar paneles o clips, ya que pueden deformar piezas y dañar componentes próximos. No añadir procedimientos de desmontaje nuevos.

## Verificación
Cotejo de bloque 21; backup exacto; diff limitado a una lista; Code Review e inspección estática. No depender de Actions ni declarar QA de navegador no ejecutado.

## Estado
AUDITORÍA COMPLETADA; implementación pendiente.


## Implementación y Code Review — 2026-12-06
- M5, precauciones del desarmador, ahora prohíbe expresamente usar cinceles o herramientas de impacto para desmontar paneles o clips.
- Se conserva la prohibición de utilizar el desarmador como palanca excesiva y se explicita el riesgo de deformar molduras y dañar componentes cercanos.
- Diff: una viñeta sustituida; sin cambios en imágenes, IDs, enlaces, estilos, JavaScript ni otros apartados.
- Code Review focalizado: PASS; al revertir la viñeta nueva se recupera exactamente el archivo previo.
- Inspección estática: PASS. No se ejecutó navegador ni Beta.

**Estado:** MIGRACIÓN TEXTUAL COMPLETADA; validación visual/Beta pendiente.
