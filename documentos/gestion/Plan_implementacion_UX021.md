# Plan de implementación UX021 — extraer PNG web para inspección

**Tarea:** MAN-UX-IMG-073 / MAN-UX-SRC-115
**Checkpoint de inicio:** MAN-CP-UX-AUD-115
**Rama:** redesign/manual-ux-2026-11-30

## Objetivo
Habilitar inspección visual de ocho PNG del repositorio que carecen de alt, sin inventar descripciones ni copiar innecesariamente todos los assets.

## Auditoría
- assets/images contiene 84 archivos y 34,768,748 bytes.
- Ocho PNG candidatos suman aproximadamente 14 MB.
- fetch_file/fetch_blob no entregan bytes binarios utilizables por este canal.
- extraccion-fuentes.yml extrae DOCX/PDF y publica un artifact temporal de cinco días; no hay acción connector de workflow_dispatch.
- El workflow se dispara al cambiar su propio archivo en la rama de trabajo.

## Cambios
1. Añadir permissions.contents: read y timeout-minutes: 30.
2. Copiar solo los ocho PNG sin alt a extraccion/web_assets/.
3. Crear web_assets_manifest.tsv con tamaño, SHA-256 y estado.
4. Mantener extracción DOCX/PDF y artifact fuentes-extraidas.
5. El commit de este cambio activará el workflow por el trigger push ya existente.

## Pruebas
- Validar YAML/indentación y script Python.
- Verificar que el manifiesto incluya ocho entradas y hash SHA-256.
- Confirmar que no se copien los 84 assets completos.
- Verificar ejecución del workflow, descarga del artifact y apertura de las ocho imágenes.
- Solo después de inspección visual, redactar alt concreto y actualizar HTML.

## Aceptación
Artifact contiene ocho PNG correctos y manifiesto verificable; ejecución exitosa; las descripciones alt quedan pendientes hasta la inspección visual.