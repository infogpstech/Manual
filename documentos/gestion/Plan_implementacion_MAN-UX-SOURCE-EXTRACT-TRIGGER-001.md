# Plan de implementación — MAN-UX-SOURCE-EXTRACT-TRIGGER-001

Fecha: 2026-12-03  
Rama: redesign/manual-ux-2026-11-30

## Hallazgo
Los documentos fuente añadidos en commit 8279f285 (Dashcam JC371 Manual v2 y GPS Tracker ST, DOCX/PDF) no dispararon `extraccion-fuentes.yml`: el filtro `on.push.paths` solo contempla el workflow y scripts, no `documentos/fuentes/**`.

## Cambio
1. Añadir `documentos/fuentes/**` a `on.push.paths`.
2. Mantener el artefacto completo `fuentes-extraidas`.
3. Añadir un artefacto ligero `fuentes-texto-trazabilidad` con `extraccion/*.txt` y `extraccion/*.tsv` para inspeccionar texto, contexto e inventario sin descargar todos los medios.

## Validación
- El push del workflow debe iniciar Actions.
- Verificar que los cuatro archivos nuevos se extraen a texto.
- Verificar que el mapa `docx_image_context.tsv` e inventario `inventario_medios_fuentes.tsv` incluyen los medios de los nuevos documentos.
- Revisar que los integradores idempotentes omitan M3/M5/M7 ya integrados; no permitir duplicados ni cambios no autorizados.
- Confirmar que main permanece intacta.
