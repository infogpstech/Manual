# Auditoría del integrador de recepción — MAN-UX-SOURCE-EXTRACT-TRIGGER-001
Fecha: 2026-12-03
Rama: redesign/manual-ux-2026-11-30
HEAD auditado: bda35e2a37d8c93ac9964626ac6ab5eb86fd1b73
Run: 47128863827

## Resultado de la ejecución
- La compilación Python, extracción DOCX/PDF, mapeo DOCX e inventario de medios finalizaron correctamente.
- Inventario: 645 filas; 293 archivos PDF únicos nuevos; 24 páginas fallback; 261 medios DOCX auditados; 97 duplicados reutilizados; 0 errores.
- Integrador image16/image17 superó el bloqueo previo: reconoció las infografías existentes y omitió el commit duplicado.
- El workflow falló en integrar_imagenes_recepcion_m3.py con «BLOCKING: comparación inversa HTML de image14/image15 no coincide». Los siguientes integradores y la publicación de artefactos quedaron omitidos.

## Hallazgo bloqueante
- Archivo: scripts/integrar_imagenes_recepcion_m3.py.
- Respaldo exacto: blob SHA a08f828742611520ece101683ff01b07e1219dc0.
- M3 ya contiene exactamente una inserción de image14 y una de image15 con el HTML esperado.
- El script, incluso cuando las inserciones ya existen en el HTML original, ejecuta una comparación inversa que elimina ambas inserciones y compara el resultado con el original. Al retirar contenido que ya pertenecía al archivo base, la comparación necesariamente falla.
- La detección de idempotencia también exige las reglas CSS completas exactas, aunque los selectores ya están definidos en CSS.
- CSS contiene cinco apariciones del selector .img-container.img-procedimiento-recepcion img distribuidas entre regla base, estilo editorial y media query; el selector .img-container.img-identificacion-vehiculo img aparece una vez. Son reglas preexistentes y no deben duplicarse ni reestructurarse en esta corrección.
- No se detectó fallo de extracción ni inconsistencia de hash de medios.

## Evidencia de estado
- modulos/modulo3.html: blob e445333b34cfc45a1f748b9c9d60444e18684ef9; INSERT14 e INSERT15 exactas presentes una vez.
- assets/css/style.css: blob a7076183714c802902c3f299ed63e776a26b400f; ambos selectores presentes. El selector de recepción tiene reglas adicionales preexistentes en CSS editorial y media query.
- assets/images/m3_procedimiento_recepcion_vehiculo.webp: blob 836e3ceef4c7684ff23dab7b25925be92c694b21, 153478 bytes.
- assets/images/m3_identificacion_vehiculo.webp: blob 95cf1e1c30e5e83c949f73a2da30f256ef61b82c, 120130 bytes.
- El integrador falló antes de escribir HTML/CSS, crear commits o publicar artefactos.

## Corrección autorizada
1. Respaldar el integrador con el blob indicado.
2. Rastrear únicamente las inserciones HTML añadidas durante la ejecución; la comparación inversa debe retirar solo esas inserciones nuevas.
3. Reconocer la integración existente mediante inserciones exactas únicas, assets WebP válidos con dimensiones esperadas y presencia de selectores CSS.
4. No exigir que la regla CSS completa coincida literalmente ni agregar un segundo selector si ya existe; preservar las reglas de responsive y media query existentes.
5. En estado completo, ejecutar las verificaciones de IDs, alt, referencias y recursos preexistentes antes de salir sin commit duplicado.
6. Repetir el workflow; revisar el resto de integradores y publicar los artefactos si pasan.

## Clasificación
- Blocking: falso positivo de comparación inversa HTML e idempotencia CSS.
- Non-blocking: warning deprecación de fitz; no afecta extracción.
- Sin cambios en main.

## Corrección aplicada — 2026-12-03
- La comparación inversa HTML elimina solo las inserciones creadas en la ejecución; ya no retira image14/image15 del contenido original.
- El estado idempotente exige inserciones exactas únicas, assets WebP con dimensiones esperadas y selectores CSS existentes.
- El script no añade reglas si el selector ya está definido en CSS, preservando las reglas base/editoriales/media query.
- Validaciones estáticas de IDs, alt, referencias y assets se ejecutan antes de omitir el commit duplicado.
- Respaldo script: a08f828742611520ece101683ff01b07e1219dc0.
- Workflow añade el integrador a on.push.paths y py_compile. Ejecución pendiente.
