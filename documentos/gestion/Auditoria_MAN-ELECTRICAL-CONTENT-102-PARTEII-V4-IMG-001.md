# Auditoría — MAN-ELECTRICAL-CONTENT-102-PARTEII-V4-IMG-001

Fecha: 2026-12-05  
Rama: `redesign/manual-ux-2026-11-30`  
HEAD auditado: `7d2a0013a51a04e3c8dcec56412f2a2b9d6c095a`

## Fuente y evidencia
- Fuente: `documentos/fuentes/Manual Borrador_parte II.docx`.
- Sección V.4: «Protocolo de inspección visual interior del vehículo», párrafo 234.
- Medio: `word/media/image17.png`, relación contextual registrada en `docx_image_context.tsv` (índice 248).
- Tamaño: 9,103,894 bytes. SHA-256: `95ea05805a1dd07ea80b10f4109e0a5242c2d566bb9bd77c868977fb1722666a`.
- El OCR/contexto de imagen describe cuatro pasos y menciona posición de ignición/Smart Key, freno de estacionamiento, transmisión y pedales. La extracción textual no permite verificar disposición ni legibilidad.

## Destino auditado
- `modulos/modulo3.html`, sección 3.1.5 «Inspección visual interior».
- Recurso: `assets/images/m3_protocolo_inspeccion_visual_interior.webp`.
- El HTML enumera tablero, paneles, empaques, asientos, alfombrado, consola, techo, palanca y parabrisas; registra pertenencias y exige documentar daños/faltantes en orden de trabajo y fotografías.
- El alt actual describe tres bloques (componentes, pertenencias y registro fotográfico), mientras que el contexto de imagen fuente indica una secuencia de cuatro pasos relacionada con preparación/encendido. Es señal para inspección, no prueba de que el asset publicado sea incorrecto.

## Hallazgos, dependencias y riesgos
1. No se ha inspeccionado el PNG original de Parte II V.4 frente al WebP actual; la paridad visual no está demostrada.
2. El OCR de la imagen contiene instrucciones de preparación/encendido que pueden solaparse con M3 §3.1.6 y V.5. Evitar duplicar pasos o mezclar inspección interior con procedimiento de encendido.
3. Smart Key no se debe convertir en secuencia universal: prevalece el procedimiento del fabricante y el contenido reconciliado de V.5.
4. No ampliar ni reinterpretar el tratamiento de pertenencias del cliente.
5. No se autorizan cambios de cableado, procedimientos eléctricos ni intervención en sistemas del vehículo.

## Alcance permitido
- Extraer de forma aislada el PNG, comprobar tamaño y SHA-256 y cotejarlo visualmente con el WebP.
- Si coinciden, documentar paridad sin tocar producción.
- Si hay diferencias, registrar cada una y abrir una tarea de implementación separada antes de cambiar HTML o recursos.
- No crear imagen sustitutiva ni inferir instrucciones ilegibles.

## Pruebas
Cotejo binario/visual de fuente y recurso publicado. Navegador y Beta práctica son validaciones separadas; no bloquean esta revisión de archivo.


## Resultado de extracción y cotejo visual (2026-12-05)

- Workflow `47562891291`: SUCCESS; extracción selectiva y publicación del artifact SUCCESS. Los integradores productivos quedaron omitidos por `[parity-only]`.
- Artifact `parte-ii-image17-selectiva`, ID `15951076975`, tamaño ZIP 9,087,808 bytes; PNG extraído 9,103,894 bytes, 2398 × 3198 px. SHA-256 `95ea05805a1dd07ea80b10f4109e0a5242c2d566bb9bd77c868977fb1722666a`, coincide exactamente con inventario fuente.
- Comparación visual directa PNG fuente → `m3_protocolo_inspeccion_visual_interior.webp` (blob `c3e71059d3939709c47431ac5ae56ef46aa4db50`): composición coincidente; título, objetivo, ilustración, ocho componentes numerados, pertenencias del cliente y registro obligatorio de daños/faltantes/fotografías aparecen en el mismo orden. No se observan omisiones ni elementos añadidos.
- El recurso publicado es visualmente fiel al original en el contenido observado. No se requiere reemplazar imagen, cambiar alt ni modificar M3.
- Aclaración: el OCR/contexto TSV mezcla texto de párrafos adyacentes (incluye pasos de encendido) y no representa el contenido visual de image17. El procedimiento de encendido pertenece al bloque V.5 y se mantiene separado en M3 §3.1.6.
- **Decisión:** cotejo visual de V.4 COMPLETADO; sin cambios productivos. La aceptación responsive/práctica sigue siendo Beta independiente.
