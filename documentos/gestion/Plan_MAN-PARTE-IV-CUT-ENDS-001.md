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

## Resultado de implementación — 2026-12-07
- Integrada la fotografía PNG original image35 en M7, inmediatamente después de la precaución de separación y aislamiento.
- Se conserva la composición completa de 1280 × 572 px y los bytes originales; SHA-256 verificado.
- El pie aclara que la imagen es ilustrativa y no determina por sí sola la función del conductor.
- No se migra el mapeo universal de +12 V/terminales 30/87a ni se incorporan pruebas con motor encendido.
- Revisión visual Beta en móvil/escritorio pendiente.


## Complemento textual del paso de identificación — 2026-12-07
- M7 incorpora la identificación de cada extremo después de la separación y aislamiento, condicionada al diagrama OEM y a un instrumento compatible.
- Se conserva la figura original image35 junto al texto.
- Se excluye la correspondencia genérica +12 V/30/87a; no se publican instrucciones de prueba de corte con motor encendido.
