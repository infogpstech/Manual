# Plan — MAN-ELECTRICAL-CONTENT-102-PARTEII-V2-IMG-001

1. Añadir extracción selectiva de `word/media/image15.png` desde Parte II DOCX al workflow.
2. Validar 1,386,998 bytes y SHA-256 `3be90545ca18e2fae785c240b3384671308d2721b20f3c1ee37f910ccba312e3`.
3. Publicar artifact dedicado; descargar solo ese PNG.
4. Comparar visualmente contra `m3_identificacion_vehiculo.webp`: campos, textos, iconografía, secuencia y datos de ejemplo.
5. Si coincide, conservar el recurso y cerrar cotejo. Si hay diferencias, documentarlas y abrir implementación separada.
6. Actualizar matriz, tareas, Beta, changelog y checkpoint en el commit de resultado.


## Instrumentación de extracción (2026-12-05)
- Se añade paso selectivo para `word/media/image15.png` en el workflow, con validación de 1,386,998 bytes y SHA-256 exacto, artifact `parte-ii-image15-selectiva`.
- Activar con `[parity-only]` para omitir integradores productivos. Resultado CI y cotejo visual pendientes.
