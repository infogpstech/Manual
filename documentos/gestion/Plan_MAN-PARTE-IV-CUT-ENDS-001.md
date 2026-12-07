# Plan MAN-PARTE-IV-CUT-ENDS-001 — identificar extremos y recuperar figura

1. Extraer image35.png del DOCX Parte IV, validando SHA Git de la fuente, tamaño, SHA-256 y contexto OOXML.
2. Inspeccionar visualmente la figura y comparar con los assets actuales para descartar duplicados.
3. Si es exclusiva, integrar el PNG original en M7, sin recorte ni conversión, junto al paso de identificación de extremos.
4. Añadir una instrucción limitada: identificar los extremos mediante instrumento adecuado y diagrama OEM, sin publicar pinout 30/87a genérico.
5. Actualizar auditoría, plan, tareas, Beta, changelog y checkpoint.
6. Ejecutar HTML5, build y QA responsive; no declarar prueba visual manual sin inspección real.

**Estado:** extracción selectiva en curso.


## Preparación de integración — 2026-12-07
- Script `scripts/integrar_parte_iv_cut_ends_m7.py` valida blob DOCX, backup M7, tamaño y SHA-256; inserta la figura una sola vez y actualiza registros.
- Workflow compila el script y lo ejecuta solo con `[part-iv-image35-only]`.
- El pie impide inferir función/polaridad del cable a partir de la fotografía.
