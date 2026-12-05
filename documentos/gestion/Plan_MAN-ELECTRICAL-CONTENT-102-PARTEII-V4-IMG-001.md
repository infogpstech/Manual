# Plan — MAN-ELECTRICAL-CONTENT-102-PARTEII-V4-IMG-001

## Fase 1 — extracción verificable
1. Añadir al workflow una extracción aislada de `word/media/image17.png` desde `Manual Borrador_parte II.docx`.
2. Comprobar exactamente 9,103,894 bytes y SHA-256 `95ea05805a1dd07ea80b10f4109e0a5242c2d566bb9bd77c868977fb1722666a`.
3. Publicar artifact pequeño e independiente; no descargar el paquete general de 181 MB.

## Fase 2 — cotejo visual
1. Descargar solo el artifact image17.
2. Comparar la imagen original con `m3_protocolo_inspeccion_visual_interior.webp`.
3. Verificar número/orden de pasos, texto legible, iconos, fotografías, marca y relación con V.4.
4. Contrastar con M3 §3.1.5 y §3.1.6 para evitar duplicaciones o desplazar instrucciones de encendido.

## Fase 3 — decisión
- Si hay equivalencia visual, conservar el WebP y cerrar el cotejo.
- Si hay diferencias verificables, documentarlas y preparar una tarea de implementación independiente; no modificar producción dentro de esta auditoría.
- No interpretar como universales las secuencias Smart Key; remitir al procedimiento OEM.

## Fase 4 — trazabilidad
Actualizar auditoría, plan, matriz, tareas, Beta, changelog y checkpoint. Cada commit incluye checkpoint. No depender de Actions para continuar trabajo editorial independiente.
