# Consolidación de prioridades, dependencias y lotes — Manual UX

Fecha: 2026-12-01
Rama: redesign/manual-ux-2026-11-30
Checkpoint origen: MAN-CP-UX-AUD-048

## Alcance y estado
Auditoría estática avanzada, pero no cerrada. No hay validación de navegador, cotejo integral verificable DOCX II–VII, ni revisión OEM integral.

## Priorización
| Nivel | Ámbito | Dependencias y criterio |
|---|---|---|
| P0 — seguridad/exactitud | Procedimientos eléctricos, relés, cortes, Smart Key, SRS/HV, mediciones | Fuente legible y revisión OEM/experta antes de editar/aprobar |
| P1 — bloqueo editorial | Cobertura partes II–VII, figuras, tablas, pinouts | Recuperar fuentes verificables y mapear párrafo/figura |
| P1 — UX funcional | Navegación, panel, hashes, índice, acordeones, responsive | Pruebas de navegador, evidencia por viewport, consola/red |
| P2 — editorial | Numeración, glosario, estructura/orden, comunicación | Cotejo fuente y pruebas de índice/hash |
| P2 — recursos | Presentaciones, imágenes, cobertura, alt | Existencia local y verificación visual |
| P3 — refinamiento | Portada, espaciado, consistencia | Capturas comparativas y regresión |

## Dependencias
1. Fuente editorial legible precede a reconciliación editorial/técnica.
2. Validación OEM precede a publicar instrucciones de pinout, corte, relé, alimentación, ignición o compatibilidad.
3. Inventario y evidencia preceden a cambios de imágenes/rutas.
4. Corrección HTML requiere auditado, respaldo y tarea atómica.
5. Cambios UX requieren pruebas de teclado, hash, panel, viewport, consola/red y regresión.
6. No se cierra lote con pruebas no realizadas.

## Lotes
- A: recuperar DOCX/PDF verificables II–VII y mapa fuente→módulo→figura; no alterar fuentes.
- B: someter procedimientos sensibles y pinouts a revisión OEM/experta.
- C: numeración, glosario, jerarquía, comunicación y referencias; cambios tras cotejo.
- D: rutas de presentaciones, alt, recursos huérfanos y correspondencia.
- E: navegación, acordeones, responsive, foco/teclado y accesibilidad; evidencia de navegador.
- F: regresión intermodular, consola/red, comparación contra respaldos y Code Review.

## Aceptación
Respaldo exacto; tarea delimitada; cotejo documental/OEM; prueba local reproducible; diff limpio; Code Review favorable; registros actualizados y evidencia cuando corresponda.

## Bloqueos y alternativas
No se pudo recuperar íntegramente DOCX II–VII por el canal GitHub consultado. Alternativas: exportación autorizada a texto/PDF con OCR verificable, lectura por visor/adjunto o copia fiel. Pruebas de navegador requieren entorno accesible.

## Próximo
Desbloquear fuente (Lote A), iniciar cotejo trazable por fragmentos recuperables y ejecutar en paralelo auditorías que no alteren contenido fuente/técnico.