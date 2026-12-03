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