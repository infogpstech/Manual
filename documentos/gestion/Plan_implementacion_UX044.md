# Plan UX044 — comunicar anomalías eléctricas durante la inspección M3

**Tarea:** MAN-UX-AUD-036  
**Checkpoint de inicio:** MAN-CP-UX-AUD-036-START  
**Rama:** redesign/manual-ux-2026-11-30  
**Commit base:** 62e2bad94168a032c897bc56eade60be2ed6ab01

## Fuente primaria
Manual Borrador.pdf, página impresa 28, advertencia asociada a «Verificación de Funciones Eléctricas».

## Hallazgo
M3 solicita revisar los componentes eléctricos y registrarlos en la orden, pero omite comunicar las anomalías al cliente, a un superior o al encargado. La ilustración del habitáculo ya está presente.

## Alcance
Ampliar únicamente la frase «Importante» existente para indicar que cualquier anomalía debe reportarse al cliente, a un superior o al encargado y registrarse en la orden de trabajo. Mantener su ubicación junto a la verificación y la ilustración. No crear assets ni modificar estructura, imágenes, IDs, CSS o JS.

## Respaldo
Copia exacta de modulos/modulo3.html en documentos/gestion/respaldo/2026-12-01_MAN-UX-AUD-036/modulos__modulo3.html. Blob original: 6e8fa68873509f8a1333f31bb1af975a125bf2bb.

## Pruebas
Comparación inversa byte por byte; verificar frase de comunicación y registro; IDs únicos; HTML balanceado; Code Review estático. No afirmar prueba visual de navegador ni Beta.
