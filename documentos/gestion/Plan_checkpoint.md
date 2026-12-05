# Plan — mantenimiento de checkpoint

1. Contar registros del checkpoint: 93.
2. Comparar identificadores con histórico: 0 duplicados.
3. Respaldar ambos documentos mediante blobs exactos no versionados.
4. Trasladar los 64 registros más antiguos íntegros al histórico.
5. Mantener los 29 más recientes y añadir registro de la operación: 30 en total.
6. Comparar conteos y revisar que el histórico conserve todos los registros anteriores: pendiente de verificación post-commit.


## Ejecución y cierre — 2026-12-05
El conteo inicial de 93 registros del plan original quedó desactualizado por commits posteriores. Nueva medición: 254 registros activos y 716 históricos. Se realizó compactación segura: 1 duplicado exacto eliminado del activo, 2 del histórico; 224 registros trasladados; 29 retenidos más el registro de mantenimiento = 30 activos. Histórico final 938 registros, sin duplicados exactos. Backups: checkpoint 26a85923c77e975b0e8d747209a2c0544727c4a2; histórico 3dca831eaad5c36f50a73e66b938e7bf9fa934a5. Tarea COMPLETADA; no se eliminó contenido único.


### Ajuste de delimitación del histórico
Se incorpora un marcador MAN-CP-CHECKPOINT-ARCHIVE-2026-12-05 antes del lote trasladado para cerrar limpiamente el último registro anterior. El histórico contiene 938 registros de trabajo más 1 marcador (939 encabezados); el checkpoint activo sigue en 30.
