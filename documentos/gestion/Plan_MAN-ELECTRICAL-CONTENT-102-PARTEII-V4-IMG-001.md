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


## Implementación de extracción (2026-12-05)
- Workflow: `.github/workflows/extraccion-fuentes.yml`; respaldo previo blob `4d7d188958280e90aff49ff7b6dcfdcab0fb7952`.
- Paso añadido para extraer solo Parte II `word/media/image17.png`, validar bytes y SHA-256, y publicar artifact `parte-ii-image17-selectiva`.
- El commit que active el workflow debe incluir `[parity-only]` para omitir integradores productivos.
- Resultado CI y cotejo visual pendientes; no hay cambios de producción.


## Resultado y cierre de cotejo (2026-12-05)

- Run `47562891291` SUCCESS; artifact `15951076975`; PNG 9,103,894 bytes, 2398×3198 px, SHA-256 verificado.
- La comparación visual directa confirma correspondencia de título, objetivo, ilustración, ocho componentes, pertenencias y registro fotográfico obligatorio con el WebP de M3. Sin omisiones ni añadidos observables.
- La información OCR de cuatro pasos de encendido se atribuye al contexto de párrafos adyacentes, no a la imagen V.4. M3 §3.1.6 conserva el encendido separado.
- **Estado:** cotejo visual de figura V.4 COMPLETADO; no se modifica producción. Beta responsive/práctica pendiente por separado.
