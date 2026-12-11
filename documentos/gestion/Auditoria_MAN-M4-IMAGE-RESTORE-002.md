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
Auditoría e implementación completadas.

## Implementación
- Se restauró `.m4-image-row` al final de §4.1.5 con las imágenes 4 y 6 juntas, en el orden original.
- La imagen 6 ya no forma parte de un `.m4-pair` con la introducción de §4.1.6.
- El párrafo introductorio permanece en §4.1.6 dentro de un `.text-block` independiente.
- No se modificaron la tabla, las advertencias ni el contenido posterior.

## Respaldo y commits
- Respaldo exacto: `documentos/gestion/respaldos/MAN-M4-IMAGE-RESTORE-002/modulo4.html.bak`; blob previo `f603068ecc64800217bf7b7a47dce72c64d8505e`.
- Auditoría inicial: `be14c7b2fbaf9f510ab2fb874bcf116360fac6e7`.
- Respaldo: `b9b05772523653e55136d3898b8c0b91c1c86148`.
- Implementación HTML: `8a88fb9196f3fcbfb8cbe342a51fd00662bff220`.

## Validación
PASS — verificación estática final: imagen 4 e imagen 6 aparecen una sola vez y en ese orden dentro de `.m4-image-row` en §4.1.5; el párrafo introductorio está en un `.text-block` independiente inmediatamente después del encabezado 4.1.6; imagen 6 no aparece en el bloque introductorio; tabla conservada (5 filas HTML, incluida cabecera); secciones 4.2 y 4.3 presentes; pila de etiquetas balanceada, cero desajustes. Code Review estático: PASS. Inspección visual real en navegador: pendiente.
