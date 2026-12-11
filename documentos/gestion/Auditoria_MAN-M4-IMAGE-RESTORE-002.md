# Auditoría — MAN-M4-IMAGE-RESTORE-002

Fecha: 2026-12-11
Rama: `redesign/manual-ux-2026-11-30`
Archivo principal: `modulos/modulo4.html`

## Solicitud y alcance
Corregir la distribución de la imagen `m2_prevencion_de_corto_circuito_6.png` y el texto introductorio de §4.1.6. La imagen debe conservar su ubicación original junto a `m2_prevencion_de_corto_circuito_4.png`, dentro del contenedor horizontal de §4.1.5. El texto introductorio debe permanecer como contenido textual de §4.1.6, sin que la imagen 6 forme parte de ese bloque.

## Auditoría inicial
- El estado actual coloca la imagen 4 en un `figure` independiente al final de §4.1.5.
- La imagen 6 aparece en un `.m4-pair` junto al párrafo introductorio de §4.1.6.
- El párrafo introductorio de §4.1.6 ya está presente, pero el movimiento previo de la imagen cambió indebidamente la ubicación visual de esa imagen.
- El respaldo previo de `MAN-M4-REGRESSION-FIX-001` confirma que las imágenes 4 y 6 pertenecían a un contenedor `.m4-image-row` en §4.1.5; el marcado del respaldo estaba truncado, por lo que se restaurará una estructura válida, no el fragmento malformado.
- Se debe conservar sin cambios la tabla comparativa, advertencias, contenido restante de §4.1.6 y secciones 4.2/4.3.

## Riesgo y dependencias
- Riesgo principal: alterar la estructura HTML o duplicar/perder una referencia de imagen.
- Dependencias: estilos existentes de `.m4-image-row`, `.m4-figure` y `.m4-pair`.
- Alcance mínimo: reubicar únicamente el `figure` de la imagen 6 al contenedor horizontal junto a la imagen 4 y dejar el párrafo introductorio de §4.1.6 en un bloque de texto independiente.

## Plan de ejecución
1. Guardar copia exacta del HTML actual.
2. Restaurar la fila horizontal con imágenes 4 y 6 en §4.1.5.
3. Mantener el texto introductorio en §4.1.6, sin imagen asociada.
4. Comparar con el respaldo, revisar balance de etiquetas y contar referencias de imágenes.
5. Ejecutar Code Review estático y actualizar checkpoint/changelog.

## Estado
Auditoría inicial completada. Implementación pendiente.
