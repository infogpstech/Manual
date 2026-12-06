# Plan — MAN-ELECTRICAL-CONTENT-102-PARTEII-V5-IMG-001

1. Extraer selectivamente image18–image24 del DOCX Parte II, verificando bytes y SHA-256 por archivo.
2. Publicar un artifact pequeño e independiente; no descargar `fuentes-extraidas`.
3. Inspeccionar las siete figuras, convirtiendo WMF/EMF solo a copias de revisión y conservando originales.
4. Cotejar la secuencia V.5 con M3 §3.1.6: llave/ignición, observación de testigos, arranque mecánico, Smart Key y registro de testigos persistentes.
5. Revisar atribución/marcas de agua y correspondencia de cada figura antes de integración.
6. Si la información coincide, conservar los recursos actuales; si hay diferencias, documentar corrección separada.
7. Actualizar checkpoint, tareas, Beta, matriz y changelog en cada commit.


## Revisión estática y ruta alternativa (2026-12-05)
1. Inspeccionar el bloque vigente de M3 §3.1.6 y registrar las referencias de imágenes y secuencia: completado.
2. No volver a activar el workflow fallido ni depender de Actions.
3. Obtener el DOCX original desde una copia local o medio binario accesible; extraer únicamente image18–image24 con una herramienta ZIP local.
4. Verificar individualmente tamaño y SHA-256 contra el inventario de la auditoría.
5. Convertir copias de WMF/EMF únicamente para visualización; conservar originales intactos.
6. Comparar cada original con los recursos M3, registrando correspondencia, orden, textos, marcas de agua y procedencia.
7. Resolver la discrepancia Smart Key de la presentación derivada únicamente con la fuente DOCX primaria y el procedimiento vigente; no fijar pulsaciones universales por inferencia.
8. Si existe diferencia demostrada, crear tarea de corrección específica y respaldar los assets/HTML antes de implementar. Si no, cerrar cotejo sin tocar producción.
9. Actualizar tareas, Beta, matriz, changelog y checkpoint en el commit de resultado.


## Inspección visual secundaria de assets M3 (2026-12-05)
1. Visualizar las siete imágenes actuales usadas en §3.1.6: completado.
2. Confirmar correspondencia temática con los cuatro pasos visuales de la diapositiva 8 derivada: completado.
3. Mantener el tratamiento Smart Key dependiente del fabricante; no adoptar pulsaciones fijas de la presentación: completado.
4. Recuperar image18–image24 del DOCX primario, verificar hashes y comparar cada original con los assets M3: pendiente.
5. Revisar marcas de agua, procedencia, atribución y orden de cada original: pendiente.
6. No modificar producción hasta contar con evidencia primaria: vigente.


## Resultado del cotejo primario — 2026-12-05
1. Extracción selectiva image18–image24 y validación de tamaños/SHA-256: PASS.
2. Conversión temporal de WMF/EMF para inspección sin alterar originales: PASS.
3. Comparación visual individual contra las siete figuras M3: PASS; correspondencias documentadas en Auditoria_MAN-ELECTRICAL-CONTENT-102-PARTEII-V5-IMG-001.md.
4. Revisión de orden, contenido y marcas de agua visibles: PASS; no se detectan omisiones ni diferencias relevantes.
5. Smart Key: se conserva la instrucción dependiente del fabricante; no se adopta número fijo de pulsaciones de la presentación secundaria.
6. Implementación productiva: no necesaria; HTML/CSS/assets permanecen intactos.
7. Beta móvil/escritorio y prueba práctica supervisada: pendientes; no se declaran ejecutadas.
