# Plan — MAN-WORD-MIGRATION-002-PARTEII-V6-V8-TEXTO-001

1. Leer los párrafos V.6–V.8 y sus contextos de imagen en la extracción de fuente: completado.
2. Comparar las instrucciones textuales con M3: completado.
3. Confirmar cobertura de inspección de testigos, revisión de funciones eléctricas y registro de anomalías: completado.
4. Identificar duplicados visuales por SHA-256: completado; no duplicar image27/29 ni image28/30.
5. Mantener el HTML sin cambios al no existir omisión textual confirmada: completado.
6. Cotejar visualmente las figuras fuente con los assets de M3 y revisar composición responsive: pendiente.


## Inspección visual secundaria (2026-12-05)
1. Revisar las diapositivas 9 y 10 de la presentación derivada: completado.
2. Registrar categorías visuales y compararlas con el texto/alt y referencias de M3: completado a nivel temático.
3. No usar la presentación derivada para modificar ni declarar equivalencia con los medios del DOCX: completado.
4. Recuperar image25/image26/image27–image30 directamente del DOCX, verificar sus hashes y compararlos con los assets M3: pendiente.
5. Revisar el orden de los recursos y su legibilidad/responsive en móvil y escritorio: pendiente.
6. Mantener los duplicados image27=image29 e image28=image30 sin duplicar archivos publicados.


## Revisión de recursos M3 (referencia secundaria) (2026-12-05)
1. Recuperar/inspeccionar `m1_inspeccion_de_vehiculo_12.png`, `m1_inspeccion_de_vehiculo_14.png` y `m1_inspeccion_de_vehiculo_15.png`: completado.
2. Comparar visualmente con las diapositivas derivadas 9–10: coincidencia temática/visual confirmada.
3. Recuperar y visualizar `m3_testigos_tablero_compacto.webp`: pendiente; la respuesta base64 fue truncada.
4. Recuperar image25/image26/image27–image30 directamente del DOCX y comparar cada original con el asset M3: pendiente.
5. Revisar orden, procedencia y responsive: pendiente.


## Cotejo visual primario DOCX — resultado (2026-12-05)
1. Recuperar image25–image30 desde el artifact fuente y verificar hash/tamaño: completado.
2. Comparar image25 con el WebP candidato generado desde el PNG primario: completado; siete testigos y precaución conservados, decodificación/RIFF PASS.
3. Comparar image26 con el recurso M3 de inspección interior: correspondencia visual confirmada.
4. Comparar image27–image30 con los grupos M3; duplicados image27=image29 e image28=image30 confirmados y no duplicados: completado.
5. Cotejo visual primario: COMPLETADO. No se requieren cambios de contenido HTML ni incorporación duplicada de figuras.
6. Publicar el WebP de image25 y verificar el asset en GitHub: pendiente; el archivo productivo aún es el blob truncado.
7. Ejecutar revisión responsive real móvil/escritorio: pendiente.
