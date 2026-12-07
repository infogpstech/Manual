# Plan MAN-PARTE-IV-IGNITION-CUT-001 — completar ubicación y figuras del corte de ignición

## Fase 1 — extracción selectiva y verificación
1. Verificar el SHA Git del DOCX Parte IV.
2. Extraer únicamente `word/media/image34.png` y `word/media/image36.png`.
3. Validar tamaño y SHA-256 contra el inventario; publicar un artefacto selectivo pequeño con índice y contexto.
4. Inspeccionar las dos imágenes originales y contrastar con los assets actuales para descartar duplicados.

## Fase 2 — integración controlada
1. Respaldar `modulos/modulo7.html` y los assets afectados antes de editar.
2. Incorporar el criterio de distancia de 20 cm y las ubicaciones alternativas, conservando el alcance de la fuente.
3. Incorporar el ejemplo Ford Escape 2013–2019 como caso específico, sin universalizarlo.
4. Añadir las figuras originales independientes en el orden y contexto del documento; conservar bytes, proporción y composición completa.
5. Añadir alt y pies descriptivos sin mencionar documentos fuente ni identificadores internos en el manual publicado.

## Fase 3 — comparación y revisión
1. Comparar el diff contra el backup y limitar cambios a M7 y los dos recursos.
2. Revisar HTML, referencias, duplicados, orden y ubicación contextual.
3. Realizar inspección visual focalizada de los dos recursos y su contexto; registrar lo que no pueda verificarse en navegador.
4. Actualizar tareas, auditoría, Beta, changelog y checkpoint.

## Exclusiones
- No migrar en este lote la prueba de corte con motor encendido.
- No publicar el pinout de relé 30/87a como instrucción universal.
- No recortar, recrear, sustituir ni reordenar arbitrariamente las imágenes originales.

**Estado actualizado:** migración textual y gráfica implementada; inspección visual Beta móvil/escritorio pendiente.

## Resultado de implementación (2026-12-07)
- Integrados los dos PNG originales con bytes, tamaño y SHA-256 verificados.
- Añadida la distancia de 20 cm, las ubicaciones alternativas y el ejemplo Ford Escape 2013–2019 con sus figuras originales.
- Se conserva la composición completa, proporción y orden de ambas figuras.
- Beta visual real en móvil/escritorio permanece pendiente.


## Verificación final automatizada
- Workflow run `47813044576`: SUCCESS, sin pasos fallidos.
- Integrador aislado ejecutado bajo `[parity-only][part-iv-ignition-media-only]`.
- M7 final: blob `97ea05ac10a4156426e05a70968cf5dbf42a8c90`.
- Se verificó una referencia HTML por cada PNG, ambos binarios presentes y SHA-256 fuente validado.
- La revisión de navegador móvil/escritorio continúa pendiente.
