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


## Auditoría de compactación — 2026-12-05

### Estado previo verificado
- checkpoint.md SHA 26a85923c77e975b0e8d747209a2c0544727c4a2: 254 registros MAN-CP; 1 bloque exactamente duplicado; 1067 caracteres de notas previas fuera de los registros.
- checkpoint_historico.md SHA 3dca831eaad5c36f50a73e66b938e7bf9fa934a5: 716 registros; 2 bloques exactamente duplicados.
- Solapamiento de bloques exactos entre activo e histórico: 0. Los IDs de tarea repetidos con contenido diferente representan actualizaciones distintas y no se eliminan.

### Operación
- Backups exactos: checkpoint 26a85923c77e975b0e8d747209a2c0544727c4a2; histórico 3dca831eaad5c36f50a73e66b938e7bf9fa934a5.
- Se eliminaron solo 1 bloque duplicado exacto del checkpoint y 2 del histórico.
- De 253 registros activos únicos, 224 antiguos se trasladaron al histórico y 29 recientes permanecen activos; se agrega un nuevo registro de mantenimiento: 30 activos exactos.
- Histórico final: 714 registros previos únicos + 224 trasladados = 938; cero bloques exactamente duplicados.
- Las notas previas (1067 caracteres) también se preservan en el histórico. No se perdió contenido.

### Resultado
COMPLETADO. Se cumple la norma de máximo 30 registros recientes en checkpoint.md. Los archivos de respaldo conservan el estado anterior íntegro. La fecha y conteos reemplazan la estimación antigua de 93 registros de la auditoría inicial, que quedó desactualizada por commits posteriores.


### Delimitación del lote archivado
Se añadió un marcador de archivo MAN-CP-CHECKPOINT-ARCHIVE-2026-12-05 entre el histórico previo y los 224 registros trasladados. Así, el último registro histórico previo conserva su límite exacto. Conteo: 938 registros de trabajo históricos + 1 marcador = 939 encabezados; checkpoint activo permanece en 30. La verificación de preservación se realiza por bloques normalizados y contenido completo.
