# Plan MAN-PARTE-VI-MEDIA-001 — extracción y cotejo visual

1. Verificar el SHA Git de Parte VI y extraer los medios propios únicos desde `word/media`.
2. Validar tamaño y SHA-256 con `inventario_medios_fuentes.tsv`; incluir todas las referencias repetidas en el índice contextual.
3. Publicar un artefacto pequeño y aislado que contenga únicamente los 25 medios propios únicos y su mapa de contexto.
4. Inspeccionar cada imagen y comparar con assets de M1–M12; verificar duplicados entre partes y orden de aparición.
5. Registrar decisiones individuales en una matriz `Matriz_imagenes_Parte_VI.md`.
6. Integrar solo medios faltantes y técnicamente publicables; no inferir pines, polaridades, colores o instrucciones por apariencia.
7. Actualizar Beta, changelog, auditoría, tarea y checkpoint en cada commit.

## Respaldo
- Workflow previo: blob `f8efde51edf4397c03201132b38c26f566312f8b`.
- DOCX Parte VI: Git blob `804fab4a4f43d580b198a750d0370ade2522cfed`.

**Estado:** plan preparado; extractor pendiente.



## Extractor selectivo
- Script `scripts/extraer_medios_parte_vi.py` preparado para extraer los 25 miembros únicos de Parte VI.
- Workflow aislado por etiqueta `[parity-only][part-vi-media-only]`; no ejecuta integradores productivos.
- Se publicarán `manifest.tsv`, `contexto.tsv` y los bytes originales para inspección.
- Próximo: revisar run/artifact, crear hojas de contacto y comparar los medios con M1–M12.


## Protección de salida
- Se añadió una comprobación previa para detectar nombres base duplicados entre miembros OOXML; no se permite sobrescritura silenciosa.
- Respaldo exacto: blob `b7126644a9b33c36d882c1a191365ded8b9b4f7d`.
- La extracción se ejecutará con etiqueta `[parity-only][part-vi-media-only]`; los integradores productivos quedan excluidos.
