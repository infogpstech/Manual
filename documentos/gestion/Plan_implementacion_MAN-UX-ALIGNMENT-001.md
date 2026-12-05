# Plan de implementación — alineación de imágenes y formulario M3

Fecha: 2026-12-03  
Rama: redesign/manual-ux-2026-11-30  
Tareas: MAN-IMG-SIZE-ALIGN-001, MAN-IMG-FORM-REPLACE-001, MAN-IMG-HEIGHT-001, MAN-REMOTE-ICON-COPY-001 y MAN-IMG-PAIR-001.

## Objetivo
Normalizar la presentación de cuatro infografías M3, consolidar el formulario de orden de trabajo en una única fuente visual canónica, proteger la altura uniforme de imágenes de encendido, retirar una frase redundante exacta y presentar las dos imágenes de inspección exterior en horizontal sin reducir su tamaño.

## Fase 1 — cuatro infografías
1. Mantener intactos los archivos originales y sus dimensiones nativas.
2. Aplicar a las cuatro clases de infografía los mismos límites CSS que usa el formulario de referencia: width:auto, height:auto, max-width:min(100%,680px), max-height:min(82vh,900px), object-fit:contain.
3. En móvil, max-width:100% y max-height:none, igual que el formulario de referencia.
4. No recortar, estirar, recomprimir ni convertir recursos.

## Fase 2 — formulario canónico
1. En M3 §3.1.2, sustituir la referencia al PNG m1_inspeccion_de_vehiculo_5.png por m3_formato_orden_trabajo_recepcion.webp.
2. Conservar el contexto «Formulario de Tracklink», alt descriptivo y límites visuales actuales; incorporar el enlace visible «Ver formulario ampliado» con target=_blank y rel=noopener noreferrer.
3. Retirar el segundo bloque de presentación del mismo formulario en §3.1.4, evitando duplicar la imagen y su enlace.
4. Mantener m1_inspeccion_de_vehiculo_4.png porque es otro ejemplo y no forma parte de esta duplicidad.
5. No borrar el PNG histórico hasta completar una búsqueda amplia de consumidores en documentación, mockups y scripts.

## Fase 3 — alturas de imágenes de encendido
1. Mantener la regla común .procedure-step__media img de 120 px escritorio y 100 px móvil.
2. Añadir aserción Playwright para que m3_giro_llave_y_testigos.webp, m1_inspeccion_de_vehiculo_7.png y m3_pedal_freno_arranque.webp compartan la altura calculada en cada viewport.
3. No agregar CSS si la regla común continúa cubriendo los tres recursos.

## Fase 4 — frase redundante
1. Eliminar únicamente el párrafo que contiene «Referencia del control remoto: …» con las dos imágenes inline en M3.
2. No retirar iconos ni texto de M4/M7, ni la imagen de controles.

## Fase 5 — pareja horizontal
1. Envolver los dos bloques .img-container de M3 §3.1.8.1 en un contenedor dedicado .inspection-image-pair.
2. Disponerlos en una sola fila con flex-wrap:nowrap, altura de imagen 260 px y width:auto; no aplicar max-width que reduzca las imágenes.
3. En móvil, habilitar overflow-x:auto dentro del contenedor, overscroll-behavior-x:contain, -webkit-overflow-scrolling:touch y foco de teclado visible mediante tabindex=0 y nombre accesible de región.
4. Evitar overflow horizontal del documento.

## QA y Code Review
- Diff inverso exacto frente a blobs de respaldo; solo M3, CSS y script QA dentro del alcance.
- HTML: IDs únicos, estructura equilibrada, una referencia canónica del formulario y cero alt ausentes.
- Chromium 390 px y 1366 px: límites iguales de las cuatro infografías; formulario único con enlace ampliado funcional; alturas 120/100 px iguales; pareja en una fila y scroll interno móvil; scrollWidth del documento igual al viewport.
- Navegación, teclado, axe-core y Pages.
- Capturas móvil/escritorio para inspección visual.
- Registrar resultados y checkpoint en cada commit.

## Riesgos y exclusiones
- No modificar la fuente raster ni borrar el PNG antiguo en esta fase.
- No alterar el contenido técnico ni las instrucciones del procedimiento.
- No reutilizar .image-sequence sin override, porque actualmente apila elementos en móvil.
- No cerrar MAN-IMG-HEIGHT-001 si la prueba calculada no confirma igualdad en ambos viewports.

## Implementación MAN-IMG-SIZE-ALIGN-001 — 2026-12-03
- CSS: se reemplazan cuatro reglas individuales por un bloque compartido con width/height auto, max-width 680px, max-height 82vh/900px y object-fit contain.
- En móvil, las cuatro clases pasan a max-width 100% y max-height none.
- Se retiran el bloque específico duplicado de recepción y el override redundante MAN-UX110; no cambia ningún archivo raster ni HTML.
- QA: scripts/qa/visual-manual.cjs ahora compara límites calculados de las cuatro infografías con el formulario de referencia y valida que las tres imágenes del procedimiento de encendido midan 120px en escritorio/100px en móvil.
- Backups: CSS a7076183714c802902c3f299ed63e776a26b400f; QA script 1e53bb4bc8d60ffcf894f3b54405f1351be21dd2.
- Nuevos blobs: CSS 0cd0b0234e753299c4b30c4996bf9842fde4487c; QA script 3ff566ba35a06e8062d097662fc6da14b9c1732f.
- QA Chromium pendiente; el cierre depende de Actions y revisión visual 390/1366.


## Implementación MAN-IMG-FORM-REPLACE-001 — 2026-12-03
- M3 §3.1.2 sustituye el PNG antiguo por m3_formato_orden_trabajo_recepcion.webp, conserva el contexto «Formulario de Tracklink» y su alt descriptivo.
- El enlace «Ver formulario ampliado» se mueve al único contenedor canónico, con target=_blank y rel=noopener noreferrer.
- Se elimina el bloque de presentación repetido de §3.1.4; la imagen distinta m1_inspeccion_de_vehiculo_4.png permanece.
- El PNG antiguo se conserva como archivo sin referencia en M1–M10; no se elimina por falta de búsqueda exhaustiva de consumidores en documentación/mockups/scripts.
- scripts/qa/visual-manual.cjs verifica exactamente un formulario, fuente WebP canónica, carga, href, texto visible y apertura segura.
- Backups: M3 e445333b34cfc45a1f748b9c9d60444e18684ef9; QA 3ff566ba35a06e8062d097662fc6da14b9c1732f.
- Nuevos blobs: M3 3625f223092bdc9211638132e4445e0601ca365a; QA 78a6d85be735b5b67832c5186a0a7584de2a7a2f.
- QA Chromium y revisión visual pendientes.


## Implementación MAN-IMG-PAIR-001 — 2026-12-03
- M3 §3.1.8.1 envuelve las dos figuras existentes en .inspection-image-pair con role=region, aria-label descriptivo y tabindex=0.
- CSS dedicado mantiene una sola fila (flex-wrap:nowrap), no reduce el tamaño (altura editorial 260px, ancho auto, max-width:none) y habilita overflow-x:auto interno, overscroll-behavior-x:contain y desplazamiento táctil.
- No se modifica el contenido de las imágenes ni sus textos alternativos.
- QA añade medición de las dos imágenes, alineación vertical, altura exacta 260px, región enfocables y scroll interno en móvil; el control global sigue exigiendo que el documento no desborde horizontalmente.
- Backups: M3 3625f223092bdc9211638132e4445e0601ca365a; CSS 0cd0b0234e753299c4b30c4996bf9842fde4487c; QA 78a6d85be735b5b67832c5186a0a7584de2a7a2f.
- Nuevos blobs: M3 b9bf3c675b9d3d40b552ac479a4bc1f43d8b3d35; CSS 5172b4f0e377c4dd7f9dcdfc189add51d5444111; QA 5df3cf8725e84a81de0b453cf9735673baff1820.
- QA Chromium responsive y revisión visual pendientes.


## Implementación MAN-REMOTE-ICON-COPY-001 — 2026-12-03
- Se elimina únicamente el párrafo em que comienza «Referencia del control remoto:» bajo la imagen de controles en M3.
- No se modifica la imagen de controles, el texto adyacente ni los iconos operativos de M4/M7; se verificó que los recursos lock/unlock siguen presentes en esos módulos.
- scripts/qa/visual-manual.cjs comprueba que el párrafo redundante no reaparezca en M3.
- Backups: M3 b9bf3c675b9d3d40b552ac479a4bc1f43d8b3d35; QA 5df3cf8725e84a81de0b453cf9735673baff1820.
- Nuevos blobs: M3 382f94d2f58d7b66da6ef01460c7ffb4f41078fa; QA 9ad8b6752275227046cd6316b39ffa08d16d45db.
- QA Chromium y verificación de diff pendientes.


## Ajuste de aserción QA — MAN-IMG-FORM-REPLACE-001 — 2026-12-03
- El primer test contó m1_inspeccion_de_vehiculo_4.png como segunda instancia por usar la clase compartida img-formulario-orden. Ese archivo es un ejemplo distinto y se conserva.
- Se filtra la prueba por el nombre exacto m3_formato_orden_trabajo_recepcion.webp; se conserva el fallback para una clase histórica img-formato-orden-trabajo.
- No cambia M3 ni CSS en esta corrección. Backup script 9ad8b6752275227046cd6316b39ffa08d16d45db; nuevo blob 0365a00272e827116b0f13a7238a481db8e6098b.


## Resultados QA del bloque M3 — 2026-12-03
- Run 47138604866: PASS, 67/67 ejecuciones; navegación/teclado PASS; axe-core PASS; Pages run 47138598679 SUCCESS.
- Cuatro infografías: cargan y comparten límites calculados con el formulario de referencia en 390 y 1366 px.
- Formulario: una instancia WebP canónica con enlace ampliado seguro; test exacto PASS.
- Encendido: 3 imágenes con altura 100px móvil y 120px escritorio.
- Pareja 21/22: ambas cargadas, 260px de alto, misma fila, region/aria-label/tabindex y scroll interno en móvil (scrollWidth 812px / clientWidth 308px). Documento sin overflow horizontal.
- Frase redundante: 0 apariciones en M3. No se modifican iconos operativos M4/M7.
- Capturas M3 390/1366 inspeccionadas: pareja side-by-side en escritorio y scroll horizontal interno en móvil.

## Mejora de descubribilidad del scroll móvil — 2026-12-03
- Se añade el texto «Desliza horizontalmente para ver la segunda imagen.» solo en móvil y se enlaza con aria-describedby a la región.
- QA añade comprobación de texto, descripción accesible y visibilidad solo hasta 700px. Nuevo run pendiente.


## Cierre final del bloque MAN-IMG-ALIGNMENT — 2026-12-03
- Commit de hint móvil: d020603c54f3309f8825a64fba1b91a9e0777a51.
- Run 47139830559: 67/67 PASS; navegación/teclado SUCCESS; axe-core SUCCESS; Pages 47139825964 SUCCESS.
- Hint «Desliza horizontalmente para ver la segunda imagen.» visible solo en móvil, vinculado mediante aria-describedby. Región con role=region, aria-label, tabindex=0 y overflow-x:auto.
- Móvil 390px: scrollWidth 812px, clientWidth 308px; imágenes 362×260 y 435×260, ambas cargadas y alineadas en la misma fila. Escritorio 1366px: ambas visibles en una fila; hint oculto. Documento sin overflow horizontal.
- Todas las tareas MAN-IMG-SIZE-ALIGN-001, MAN-IMG-FORM-REPLACE-001, MAN-IMG-HEIGHT-001, MAN-REMOTE-ICON-COPY-001 y MAN-IMG-PAIR-001 COMPLETADAS.
