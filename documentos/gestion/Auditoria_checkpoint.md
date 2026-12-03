# Auditoría — mantenimiento de checkpoint

- Fecha: 2026-12-03.
- Rama: `redesign/manual-ux-2026-11-30`.
- Archivos afectados: `documentos/gestion/checkpoint.md` y `documentos/gestion/checkpoint_historico.md`.
- Norma aplicable: `Normas_repositorio.md`, que limita checkpoint a 30 registros recientes y ordena trasladar los antiguos al histórico.
- Respaldo exacto de `checkpoint.md` (blob no versionado): `91b772a42f3a52c250567ffda6d35bfc9128508d`.
- Respaldo exacto de `checkpoint_historico.md` (blob no versionado): `b643ffbd466b70707da8c7c450999bc749e694e2`.

## Hallazgo
El checkpoint contenía 93 registros encabezados (90 H3 y 3 H2), superando el límite de 30. El histórico tenía 611 encabezados y ninguno de los 93 registros actuales estaba duplicado allí.

## Acción
Trasladar los primeros 64 registros íntegros al final de `checkpoint_historico.md`, conservar los 29 registros más recientes y añadir un nuevo registro de archivo. El checkpoint queda con 30 registros. No se elimina ni reescribe información histórica.
