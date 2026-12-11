# Auditoría — MAN-M4-TABLE-IMAGES-001

Fecha: 2026-12-11
Rama: `redesign/manual-ux-2026-11-30`
Archivo principal: `modulos/modulo4.html`

## Solicitud y alcance
1. En §4.1.5, mostrar `m2_prevencion_de_corto_circuito_6.png` a la izquierda y `m2_prevencion_de_corto_circuito_4.png` a la derecha, dentro del mismo contenedor y compartiendo una fila horizontal también en móvil.
2. En la primera columna de cada fila de datos de la tabla §4.1.6, colocar debajo del nombre del tipo de cable la imagen correspondiente:
   - Cables eléctricos comunes: `m4_prevencion_Circuito_comun_1.png`.
   - Par trenzado CAN Bus: `m4_prevencion_BUS_CAM_1.png`.
   - Cable coaxial: `m4_prevencion_Coaxial_1.png`.
   - Fibra óptica: `m4_prevencion_fiibra_obtica_1.png`.

## Auditoría inicial
- Archivo HTML actual: blob `bbca0a583d62a615a6c823f9aa8ea0ea222d5fb4`.
- §4.1.5 tiene ambas imágenes dentro de `.m4-image-row`, pero el orden actual es 4 y luego 6; una regla de media query cambia la fila a una sola columna en pantallas de hasta 700 px.
- La tabla `.m4-comparison-table` contiene una fila de encabezados y cuatro filas de datos. La primera columna utiliza `th scope="row"` con el nombre de cada tipo de cable, sin imágenes.
- Los cuatro archivos solicitados están presentes en `assets/images/` en esta rama; se verificaron sus blobs:
  - Circuito común: `8e347a9defbbf33efc4367c49c72d3a1357b72c5`.
  - CAN Bus: `8b449e7515a18eb2a9ca89080a4117a5b1c7dc61`.
  - Coaxial: `339b126376f3283153e8ec45b702c7ee2fef5d78`.
  - Fibra óptica: `8dea4a2c3022db2e759ff819b57dbecb358271c9`.

## Riesgos y dependencias
- La primera columna de la tabla tiene espacio limitado; las imágenes deben tener ancho y alto máximos, conservar proporción y no ensanchar la tabla.
- La fila de imágenes 4/6 debe conservar dos columnas en móvil para cumplir la disposición solicitada, evitando que el media query las apile.
- No modificar texto de la tabla, advertencias ni contenido posterior.

## Plan
1. Guardar respaldo exacto del HTML actual.
2. Reordenar las figuras 6 y 4 dentro de la misma fila.
3. Ajustar solo las reglas CSS de esa fila para mantenerla horizontal en móvil.
4. Insertar cada imagen dentro del `th scope="row"` correspondiente, debajo del nombre.
5. Validar referencias únicas, ubicación dentro de cada fila/primera columna, estructura HTML, tabla y secciones posteriores.
6. Actualizar auditoría, checkpoint y changelog.

## Implementación realizada
- §4.1.5: la imagen `m2_prevencion_de_corto_circuito_6.png` se colocó a la izquierda y `m2_prevencion_de_corto_circuito_4.png` a la derecha, dentro de la misma `.m4-image-row`.
- La regla móvil de esa fila mantiene dos columnas; se ajustó la altura de las imágenes a 145 px en pantallas estrechas para conservar el espacio horizontal.
- §4.1.6: se insertó cada ilustración debajo del nombre correspondiente dentro de su `th scope="row"` de la primera columna. Se añadió una regla CSS de tamaño máximo (110 × 110 px), manteniendo proporción y evitando ampliar la tabla.
- No se alteraron el texto comparativo, las columnas segunda/tercera, las advertencias ni las secciones posteriores.

## Respaldo y commits
- Respaldo exacto previo: `documentos/gestion/respaldos/MAN-M4-TABLE-IMAGES-001/modulo4.html.bak`; blob `bbca0a583d62a615a6c823f9aa8ea0ea222d5fb4`.
- Auditoría inicial: `b06dd3b7ef05a427ace30f8a160bc59b5e920a59`.
- Respaldo: `0abc23bd098eaae2080912eefcbfeb6f67434955`.
- Commit HTML: `abb3c3d2ac639bc83aac14e69dda9530f26fa11f`.

## Validación estática y Code Review
PASS:
- Imágenes 6 y 4 aparecen una vez en la misma fila y en el orden solicitado (6 izquierda, 4 derecha).
- Media query conserva dos columnas en móvil.
- Cada una de las cuatro imágenes de cable aparece una sola vez dentro del encabezado de fila correcto de la primera columna, debajo del texto de su título.
- Tabla conserva cinco filas HTML (encabezado y cuatro tipos de cable).
- Secciones 4.2 y 4.3 permanecen.
- Pila de etiquetas HTML balanceada; cero desajustes.
- No se detectaron cambios fuera del alcance descrito en el bloque modificado.

Inspección visual real en navegador: pendiente.
