# Auditoría — MAN-M5-RELAY-ALIGN-010

## Alcance
- Rama de trabajo: `redesign/manual-ux-2026-11-30`.
- Rama protegida: `main` — no modificar.
- Archivos productivos: `modulos/modulo5.html` y `assets/css/style.css`.
- En el bloque GV58LAU/ProLink de M5: igualar la altura visual de tres figuras a la altura actual de la vista lateral GV58LAU.
- En «Configuración especial»: mover únicamente el encabezado `h2` encima de las dos imágenes, conservando orden, tamaño, alineación y posición del par de figuras; el subtítulo `h3` permanece donde está.

## Hallazgos
1. `modulos/modulo5.html`, líneas 234–264: ProLink está en `.m5-relay-voltage-figure`; el conjunto GV58LAU está en `.m5-gv58-main-figure`; las vistas inferior y lateral están en `.m5-gv58-detail-figure`.
2. `assets/css/style.css`, líneas 1569–1580: las imágenes del bloque de voltaje tienen `max-height:300px`.
3. `assets/css/style.css`, líneas 1655–1663 y 1679–1695: imagen principal GV58LAU y vistas de detalle usan `max-height:40vh`. La vista lateral es la referencia solicitada; la inferior comparte la misma regla.
4. `modulos/modulo5.html`, líneas 265–279: «Configuración especial» (`h2`) está dentro de `.m5-special-copy`, antes del subtítulo «Mitsubishi L200 GL». Las dos figuras están en `.m5-special-images`, orden 5 y luego 4.
5. `assets/css/style.css`, líneas 1697–1728: la cuadrícula mantiene imágenes en columna izquierda y texto en derecha; los estilos de figuras definen tamaño y espaciado. El cambio de título puede hacerse moviendo el `h2` al contenedor de imágenes sin tocar las reglas de tamaño, orden o alineación de las figuras.

## Riesgos y controles
- No cambiar archivos PNG ni recomprimir imágenes: solo ajustar presentación CSS.
- Para obtener una altura común consistente, aplicar a las cuatro imágenes GV58LAU/ProLink una misma altura de caja de `40vh`, con `max-height:40vh`, `width:auto`, `max-width:100%` y `object-fit:contain`; así la lateral conserva su límite actual y las otras tres se ajustan a él sin deformación.
- Mantener las figuras de configuración especial en el mismo contenedor, orden y estilos. Mover únicamente el `h2`; dejar `h3` y el texto en `.m5-special-copy`.
- Comprobar anidamiento HTML, reglas CSS, diff frente a respaldos y Code Review.

## Tareas
1. Registrar auditoría y crear respaldos íntegros de M5 y CSS.
2. Unificar la altura de las cuatro imágenes ProLink/GV58LAU con referencia de 40vh.
3. Reubicar «Configuración especial» sobre las dos imágenes sin modificar las figuras; mantener «Mitsubishi L200 GL» en su posición.
4. Validar y revisar; registrar changelog y checkpoint; limpiar respaldos temporales.

## Estado inicial
Auditoría completada antes de cualquier cambio productivo.

## Implementación y Code Review
- `modulos/modulo5.html`: se movió únicamente `<h2>Configuración especial</h2>` desde `.m5-special-copy` al inicio de `.m5-special-images`, encima de las dos figuras.
- Se conservaron sin cambios el orden de las imágenes 5 → 4, sus elementos `figure`, clases, atributos, tamaño CSS, alineación y contenedor.
- El subtítulo `<h3>Mitsubishi L200 GL</h3>` permanece en `.m5-special-copy`, en la misma posición respecto del texto.
- `assets/css/style.css`: se agregó una regla acotada a las figuras ProLink y GV58LAU que fija una caja de imagen de `40vh`, igual al límite de altura que ya tenía la vista lateral. Se conserva `object-fit:contain` para no deformar los recursos. La regla abarca ProLink, conjunto GV58LAU, vista inferior y vista lateral.
- Se añadieron únicamente márgenes y tamaño móvil para el título trasladado.
- Comparación contra respaldos: PASS. Se reconstruyó el HTML esperado aplicando únicamente el movimiento del título; coincidencia exacta. El CSS actual coincide exactamente con el respaldo más el bloque nuevo de reglas.
- Validación estática: PASS — M5 sin errores de anidamiento; CSS con llaves balanceadas; cuatro imágenes referenciadas una sola vez; título encima del grupo; orden 5 → 4; subtítulo presente en su ubicación; atributos de imagen sin cambios.
- Code Review estático: PASS, sin blocking issues ni cambios fuera del alcance.
- QA visual real en navegador: pendiente; no se afirma haber comprobado el render visual en dispositivos.
- Los respaldos se crearon antes de editar y se utilizaron para comparar. Se eliminarán después de cerrar la revisión.
- `main` no fue modificada.

## Estado
Implementación, auditoría, comparación y revisión estática completadas. Pendiente únicamente QA visual en navegador.
