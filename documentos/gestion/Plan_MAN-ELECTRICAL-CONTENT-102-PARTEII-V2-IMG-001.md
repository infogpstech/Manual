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


## Resultado parcial (2026-12-05)
- Extracción selectiva y validación exacta completadas (run `47563230602`, artifact `15950883092`).
- Cobertura semántica confirmada: seis campos de identidad y regla de contraste/reportar discrepancias están presentes en la fuente y en el texto/alt de M3.
- No se obtuvo el binario WebP destino para comparación visual directa. No cerrar el cotejo gráfico ni cambiar producción.
- Siguiente acción: habilitar recuperación/inspección local del WebP del branch; cotejar iconos, textos, secuencia y datos de ejemplo. Solo entonces cerrar o abrir corrección productiva.


## Inspección visual secundaria (2026-12-05)
1. Inspeccionar la diapositiva 4 de la presentación derivada y registrar los seis campos y regla de discrepancia: completado.
2. Comparar la cobertura temática con M3 §3.1.6.1: completado; seis campos y detención/registro/reporte presentes.
3. No copiar valores ilustrativos ni sustituir el recurso M3 con la imagen de la presentación: completado.
4. Recuperar el PNG image15 del DOCX original y verificar SHA-256/tamaño: pendiente.
5. Comparar el PNG original con el WebP M3, incluyendo iconos, composición, textos, orden y datos de ejemplo: pendiente.
6. Revisar presentación responsive en móvil y escritorio: pendiente.


## Resultado del cotejo visual primario (2026-12-05)
1. Recuperar artifact selectivo `15950883092` y verificar PNG: completado.
2. Confirmar tamaño, dimensiones y SHA-256: completado.
3. Comparar PNG original con WebP M3: completado; campos, textos, iconos, vehículo, marca, regla y distribución coinciden.
4. Verificar datos de ejemplo: completado; se conservan como ilustrativos y no se interpretan como datos reales.
5. Corregir M3 si se detectan diferencias: no aplica; no se observaron diferencias relevantes.
6. Cerrar cotejo visual sin cambios productivos: completado.
7. Revisar responsive móvil/escritorio y comprensión en Beta real: pendiente independiente.
