# Auditoría — normalización y consolidación de imágenes M3

Fecha: 2026-12-03  
Repositorio: infogpstech/Manual  
Rama: redesign/manual-ux-2026-11-30  
HEAD auditado: 77b3320e5c31fe84950c327c3a074159463a5ec0  
Base protegida: main (sin modificaciones).

## MAN-EDITORIAL-GPS-COMMANDS-001 — verificación posterior
- Búsqueda literal y por patrón en M1–M10: 0 coincidencias de AT+APN, AT+SERVER, AT+REPORT, «Configuración vía SMS» o instrucciones SMS de configuración.
- GitHub Actions run 47135012339: navegación 115/115 PASS; responsive 67/67 PASS con 0 incidencias; axe-core 22 escaneos y 0 violaciones/0 críticas/serias.
- Pages run 47135007485 SUCCESS. Tarea validada para cierre.

## MAN-IMG-SIZE-ALIGN-001 — cuatro infografías M3

### Inventario nativo verificado desde los encabezados de los archivos
| Recurso | Dimensiones nativas | SHA blob |
|---|---:|---|
| Referencia m1_inspeccion_de_vehiculo_5.png | 1294 × 1112 | 997a546bbfc89463195466fd067229fac23f5669 |
| m3_aseguramiento_area_trabajo.webp | 1090 × 1042 | 1d18362f106989747527ef2bc2da527ad0391a1b |
| m3_procedimiento_recepcion_vehiculo.webp | 842 × 1264 | 836e3ceef4c7684ff23dab7b25925be92c694b21 |
| m3_protocolo_inspeccion_visual_interior.webp | 1200 × 1600 | c3e71059d3939709c47431ac5ae56ef46aa4db50 |
| m3_identificacion_vehiculo.webp | 1047 × 1203 | 95cf1e1c30e5e83c949f73a2da30f256ef61b82c |

### Estado actual
- M3 contiene una referencia única por infografía en las clases .img-area-aseguramiento, .img-procedimiento-recepcion, .img-protocolo-inspeccion-visual y .img-identificacion-vehiculo.
- CSS base assets/css/style.css línea 28 fija altura 260 px a imágenes dentro de .img-container.
- Las reglas específicas de aseguramiento, protocolo e identificación limitan ancho a 680 px, pero heredan la altura fija de 260 px.
- Recepción tiene reglas posteriores (líneas 159–164 y 268–272) que cambian a height:auto, max-width:680px y max-height:min(82vh,900px), por lo que no comparte el mismo comportamiento de presentación que las otras tres.
- La referencia de formulario usada como patrón tiene clase .img-formulario-orden y el mismo límite de presentación 680 px / 82vh / 900px, con ajuste móvil de ancho completo y sin límite de altura.

### Hallazgo y riesgo
Las dimensiones nativas y relaciones de aspecto son distintas; igualar los archivos raster a un ancho/alto exacto deformaría o recortaría contenido. La corrección segura es unificar los límites CSS de presentación con los del formulario de referencia, preservando los archivos originales, sus proporciones y nitidez.

## MAN-IMG-FORM-REPLACE-001 — formulario duplicado
- m1_inspeccion_de_vehiculo_5.png: PNG 1294 × 1112, blob 997a546bbfc89463195466fd067229fac23f5669.
- m3_formato_orden_trabajo_recepcion.webp: WebP 1200 × 1031, blob 7d987280a1fecd2958e3e4199d9823aca750a0aa.
- Inspección visual lado a lado: ambos muestran el mismo formulario Tracklink con los mismos campos y anotaciones principales; las dimensiones difieren por la versión/exportación.
- El PNG antiguo se referencia una vez en M3 §3.1.2, bajo «Formulario de Tracklink» (línea 127); el WebP canónico aparece en M3 §3.1.4 (línea 184) y tiene enlace de ampliación.
- No se encontraron referencias adicionales en M1–M10 al PNG antiguo. El archivo físico se conservará por ahora como histórico; no se elimina sin búsqueda ampliada de consumidores de documentación/mockups.
- Propuesta: conservar una sola presentación canónica WebP en §3.1.2 «Formulario de Tracklink», mover allí el enlace de ampliación accesible y retirar la presentación repetida de §3.1.4. Mantener la imagen distinta m1_inspeccion_de_vehiculo_4.png de §3.1.2.

## MAN-IMG-HEIGHT-001 — alturas de imágenes del procedimiento de encendido
- Dimensiones nativas: m3_giro_llave_y_testigos.webp 1226 × 356; m1_inspeccion_de_vehiculo_7.png 807 × 241; referencia m3_pedal_freno_arranque.webp 768 × 576.
- Las tres imágenes aparecen en figuras .procedure-step__media; CSS líneas 236–237 aplica height:120px a todas. Media query móvil líneas 240–241 aplica height:100px a todas.
- No existe diferencia de altura CSS entre los recursos. La tarea ya está satisfecha por la regla común; se añadirá comprobación automatizada de igualdad de altura y se evitará un override redundante.

## MAN-REMOTE-ICON-COPY-001 — frase redundante
- La frase de referencia del control remoto se localiza en M3 línea 316 dentro de un único párrafo em bajo la imagen de controles.
- La cadena literal sin HTML no coincide por la inserción de las dos imágenes inline, pero el bloque completo corresponde exactamente al texto solicitado.
- M4 conserva referencias operativas independientes de bloqueo/apertura; M7 conserva los iconos junto a instrucciones propias. Esos elementos no deben tocarse.
- Cambio permitido: eliminar exclusivamente el párrafo redundante de M3; preservar la imagen de controles, las dos imágenes inline en otros contextos y el texto de M4/M7.

## MAN-IMG-PAIR-001 — imágenes 21 y 22
- M3 §3.1.8.1 contiene dos .img-container consecutivos, uno para m1_inspeccion_de_vehiculo_21.png y otro para m1_inspeccion_de_vehiculo_22.png, sin contenedor común.
- Dimensiones nativas: 1452 × 1044 y 1522 × 910. Ambas imágenes usan el tamaño editorial común de 260 px de alto en escritorio y móvil.
- .image-sequence existente permite dos columnas en escritorio, pero su media query de hasta 850 px fuerza los elementos a una columna; no cumple el requisito de conservar tamaño y mostrar horizontalmente en móvil.
- Diseño requerido: contenedor propio de una sola fila, overflow-x interno accesible, altura de imagen preservada en 260 px y sin ancho máximo que escale los recursos hacia abajo. En escritorio deben aparecer ambas imágenes lado a lado; en móvil se desplaza el contenedor, no la página.

## Respaldos exactos previos a implementación
- modulos/modulo3.html: blob e445333b34cfc45a1f748b9c9d60444e18684ef9.
- assets/css/style.css: blob a7076183714c802902c3f299ed63e776a26b400f.
- Script QA scripts/qa/visual-manual.cjs: blob 1e53bb4bc8d60ffcf894f3b54405f1351be21dd2.
- Assets: hashes y dimensiones registrados en las tablas anteriores.

## Conclusión de auditoría
Se identifican cuatro cambios de presentación seguros y un cambio editorial acotado. No se requieren cambios de archivos de imagen ni redimensionado raster. La altura de las tres imágenes del procedimiento de encendido ya es uniforme; se añadirá una prueba para proteger esa condición. No se editará hasta completar el checkpoint y el plan.