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
