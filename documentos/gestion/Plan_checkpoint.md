# Plan — mantenimiento de checkpoint

1. Contar registros del checkpoint: 93.
2. Comparar identificadores con histórico: 0 duplicados.
3. Respaldar ambos documentos mediante blobs exactos no versionados.
4. Trasladar los 64 registros más antiguos íntegros al histórico.
5. Mantener los 29 más recientes y añadir registro de la operación: 30 en total.
6. Comparar conteos y revisar que el histórico conserve todos los registros anteriores: pendiente de verificación post-commit.
