# Auditoría MAN-IMG-LAYOUT-004 — distribución responsive común

Fecha: 2026-12-08  
Rama: `redesign/manual-ux-2026-11-30`  
HEAD auditado antes del cambio: `49ff38672de77fa0c437b3fcdb882aab8f831fe4`

## Alcance
Inspección focalizada de la lógica compartida que distribuye imágenes en los módulos. La corrección se inicia con M2 y debe verificarse después en M5 y M7, donde existen antecedentes medidos de galerías con contenido más ancho que el contenedor.

## Hallazgos
1. `assets/js/image-layout.js`: los contenedores consecutivos se convierten en una galería `.image-sequence`; el algoritmo no calcula el ancho útil disponible ni clasifica las imágenes por proporción respecto del espacio restante.
2. `assets/css/style.css`: `.image-sequence` usa `flex-wrap:nowrap`, `overflow-x:auto` y elementos de ancho natural. Las imágenes mantienen una altura común fija de 260 px. Esto provoca desplazamiento horizontal interno en grupos con imágenes anchas.
3. `inspection-image-pair` repite el mismo patrón de fila sin ajuste y scroll horizontal.
4. Evidencia histórica: M5 registra cinco grupos desplazables; M7 registra un grupo GV58LAU con 2241 px de contenido frente a 575/988 px disponibles a 1024/1440 px. M2 registra siete galerías y 18 figuras, aunque el reporte previo solo certificó ausencia de overflow del documento, no ausencia de scroll interno.

## Criterio de cálculo
El ancho útil se obtiene del contenedor real de texto/panel, después de descontar su padding. Ese contenedor ya está dentro de la columna de contenido del layout, por lo que el ancho del panel lateral y el gap externo no se vuelven a restar. Aplicar:
- >65% del ancho útil: imagen centrada al 80%.
- >50% y ≤65%: imagen al 50%.
- ≤50%: conservar tamaño natural limitado al 50% y acomodar en filas cuyo total, con gaps, no exceda el 95%.
- Infografías y órdenes/formularios identificados: altura máxima 90vh, con proporción conservada.

## Implementación
Se modifican únicamente `assets/js/image-layout.js` y `assets/css/style.css`. Se mantienen los elementos, orden y textos alternativos; no se reemplazan recursos. El cálculo se vuelve a aplicar al cambiar el tamaño del contenedor.

## Verificación y limitaciones
- Revisión estática del algoritmo y selectores CSS: realizada.
- Chromium/capturas en 320/390/768/1024/1440 px: pendiente.
- Paridad visual fuente/web de cada módulo: pendiente de cotejo focalizado.
- No se declara PASS ni se cierra el recorrido M1–M12 hasta inspeccionar el render.

## Próximas acciones
1. M2: revisar las siete galerías y 18 figuras con el nuevo layout.
2. M5: verificar orden fuente p.35–36, grupos históricos y triángulo amarillo/rojo.
3. M7: verificar secuencia GV58LAU y galerías de relés/motocicletas.
4. Continuar con los módulos siguientes y actualizar este registro con evidencia por módulo.


## MAN-IMG-LAYOUT-004C — corrección de expectativa M7 (2026-12-08)

- La ejecución `qa-rendered-m7-479` (run `48167899679`, artifact `16221726133`) confirmó que el nuevo layout ya no genera scroll horizontal en los cuatro grupos M7 y conserva el orden 4/3/2/4.
- El grupo GV58LAU de tres figuras ahora coincide con la fuente p.45: imagen general primero y dos detalles debajo; en escritorio los detalles comparten fila cuando el ancho lo permite, y en 1024 px pueden apilarse. En móvil se apilan todos.
- El job falló porque la aserción antigua exigía que todos los elementos de cada grupo estuvieran en una sola fila en escritorio; eso contradice la composición de la fuente. Se cambia la prueba para validar orden no decreciente, composición principal→detalles, y `scrollWidth <= clientWidth`.
- Se mantiene la comprobación de cuatro grupos y cantidades 4/3/2/4, imágenes cargadas, alt, iconos y ausencia de overflow global.
- Backup exacto del workflow previo: blob `f796f3e0578c6422b57996296ae12156d7bb9b4a`. No se modifica el HTML/CSS/JS del manual en este ajuste de QA.


## MAN-IMG-LAYOUT-004D — corrección de prueba de navegación para secuencias (2026-12-08)

- Run `48168123100`, job navegación `147838440430`, artifact `qa-navigation-manual-481` ID `16219959713`: 232/233 comprobaciones. Único fallo: mockup editorial 390 px esperaba que tabla y secuencia de imágenes tuvieran scroll interno (`table=true`, `sequence=false`).
- La nueva regla responsive elimina el scroll horizontal de las secuencias de imágenes y conserva scroll en tablas; este comportamiento es el requerido por las normas del proyecto. No es una regresión funcional.
- Se actualiza la aserción del mockup para exigir `table=true` y `sequence=false`, manteniendo el resto de las 232 comprobaciones.
- Backup exacto de `scripts/qa/navigation-manual.cjs`: blob `cea77ee2f582811ee2991d8c50ffc85d9519370e`. No se modifica el manual productivo en este ajuste.


## MAN-IMG-LAYOUT-004E — límite natural de imagen Volvo M7 (2026-12-08)

- QA M7 run `48169423135`, artifact `qa-rendered-m7-484` ID `16220807386`: el layout de secuencias pasó la verificación de wrapping y scroll interno en 8 viewports; el único incumplimiento restante fue que `m7_volvo_distribucion_fusibles_reles.png` (432 px naturales) se renderizó a 442 px en 1024 px.
- Causa: las reglas genéricas `.figure-layout-medium img` y `.img-container img` posteriores prevalecían sobre la regla específica `.m7-volvo-distribution img` y permitían ampliar la imagen.
- Corrección acotada: `width:auto!important; max-width:432px!important; height:auto` al final de `style.css`. Mantiene el tamaño natural máximo y no altera las otras figuras.
- Backup exacto previo de `assets/css/style.css`: blob `fd34d795ea9e28689d4bab1c2f783a1ea52e9a4e`. QA M7 posterior pendiente.


## MAN-IMG-LAYOUT-004F — M4 accesibilidad tras eliminar scroll (2026-12-08)

- QA M4 run `48169423135`, artifact `qa-m4-visual-484` ID `16220522785`: siete fallos idénticos, uno por viewport, todos por una expectativa obsoleta: el test exigía `role=region`, `tabIndex=0` y `overflow:auto/scroll` para la pareja de fotos del arnés.
- El layout nuevo crea un grupo estático `role=group`, con `aria-label`, `tabIndex=-1` y `overflow:visible`; al no existir desplazamiento horizontal, no debe entrar en el orden de tabulación. Las fotos se ajustan dentro del contenedor.
- Se actualiza `scripts/qa/m4-visual-layout.cjs` para exigir `role=group`, etiqueta accesible, ausencia de tab stop, `overflow:visible` y `scrollWidth <= clientWidth`.
- Se amplía el límite de M7 para que tanto figura como imagen Volvo queden limitadas a 432 px, sin ampliar la imagen fuente en 1024 px.
- Backups exactos: M4 QA `8c28d48aff2ecda5fc78d851792f2d13a4832497`; CSS `e7e60b14f5f0ad07d83814b93c9edd1106f033d9`. Re-test pendiente.


## MAN-IMG-LAYOUT-004G — límite Volvo responsivo en móvil (2026-12-08)

- QA M7 run `48170247150`, artifact `qa-rendered-m7-487` ID `16220583360`: la figura Volvo ya no supera 432 px en desktop/tablet, pero el primer ajuste `max-width:432px!important` permitió que el recurso conservara 432 px en 320–430 px y generó overflow horizontal de página.
- Corrección: el contenedor mantiene `max-width:432px`; la imagen usa `width:auto!important; max-width:100%!important`, de modo que conserva su ancho natural en desktop y se reduce al ancho disponible en móvil.
- Backup exacto previo de `assets/css/style.css`: blob `893ae7c4ea177ad60414ef7dfc28576bc9dff408`. Re-test M7 y global pendiente.
