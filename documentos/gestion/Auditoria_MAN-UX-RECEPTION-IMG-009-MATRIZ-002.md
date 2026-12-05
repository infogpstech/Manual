# Auditoría de medios — MAN-UX-RECEPTION-IMG-009 (Parte II)

- Fecha: 2026-12-04.
- Rama: `redesign/manual-ux-2026-11-30`; HEAD de auditoría: `d8eec85cc569cca07ae164ae1212b079be44ee7c`.
- Fuente: `fuentes-extraidas`, run 47254852055; `docx_image_context.tsv` y `inventario_medios_fuentes.tsv`.
- Inspección: 33 archivos de medios (28 raster/visuales principales, 2 vectoriales WMF/EMF y 3 WDP); se generó hoja de contacto y se convirtieron copias de trabajo de WMF/EMF/WDP a PNG.
- Restricción: no sustituir formularios oficiales, no publicar datos personales no verificados, no duplicar recursos, no asignar por nombre sin inspección visual.

## Matriz fuente → destino publicado

| Fuente Parte II | Contenido observado | Destino/decisión |
|---|---|---|
| image1.png | Tipos de puntas de desarmador | M5 `m1_herramientas_necesarias_2.png`; cobertura temática correcta |
| image2.png | Cúter retráctil | M5 `m1_herramientas_necesarias_4.png`; equivalente funcional, no se copia el stock original |
| image3.png | Pelacables Stanley | M5 `m5_pelacables.webp`; equivalente funcional distinto; no duplicar el original |
| image4.jpeg | Pinza crimpeadora | M5 `m1_herramientas_necesarias_5.png`; equivalente funcional |
| image5.png | Ratchet, llaves y palanca plástica | M5 `m1_herramientas_necesarias_3.png`; correspondencia temática |
| image6.png | Adhesivo instantáneo | M3 `m1_inspeccion_de_vehiculo_3.png`; correspondencia |
| image7.png | Terminales hembra, unión y anillo | M3 `m1_inspeccion_de_vehiculo_2.png`; correspondencia |
| image8.png | Relé Bosch de 5 pines | M7 `m2_configuracion_del_relee_1.png`; correspondencia visual directa |
| image9.png | Cinta aislante, bridas y cinta doble cara | M3 `m1_inspeccion_de_vehiculo_1.png`; correspondencia |
| image10.png + hdphoto2.wdp | Señal de advertencia | Icono de advertencia existente; no duplicar |
| image11.jpeg | Ejemplo rellenado de orden de instalación | M3 `m1_inspeccion_de_vehiculo_4.png`; ver observación de privacidad |
| image12.png / image13.png | Formulario Tracklink anotado | SHA-256 idéntico; una sola referencia publicada en M3 `m3_formato_orden_trabajo_recepcion.webp` |
| image14.png | Infografía de recepción y entrega de llaves | M3 `m3_procedimiento_recepcion_vehiculo.webp` |
| image15.png | Identificación de marca/modelo/VIN | M3 `m3_identificacion_vehiculo.webp` |
| image16.png | Aseguramiento del área de trabajo | M3 `m3_aseguramiento_area_trabajo.webp` |
| image17.png | Inspección visual interior | M3 `m3_protocolo_inspeccion_visual_interior.webp` |
| image18.wmf | Giro de llave y testigos del tablero | Conversión de inspección confirma correspondencia con M3 `m3_giro_llave_y_testigos.webp` |
| image19.png | Accionamiento del freno de estacionamiento | M3 `m3_freno_estacionamiento.webp` |
| image20.jpeg | Pie en pedal de freno/embrague | M3 `m3_pedal_freno_arranque.webp` |
| image21.emf | Selector de transmisión manual | Conversión de inspección confirma correspondencia con M3 `m3_cambio_manual_velocidades.webp` |
| image22.jpeg | Selector automático | M3 `m3_selector_cambios.webp` |
| image23.png | Posiciones del switch de encendido | M3 `m1_inspeccion_de_vehiculo_7.png` |
| image24.jpeg | Botón Start/Stop | M3 `m3_boton_start_stop.webp` |
| image25.png | Testigos del tablero | M3 `m3_testigos_tablero_compacto.webp` |
| image23.png | Posiciones del interruptor de encendido | M3 `m1_inspeccion_de_vehiculo_7.png`; correspondencia visual confirmada |
| image27.png / image29.png | Collage de funciones: luz interior, cámara, claxon, emergencia, limpiaparabrisas | SHA-256 idéntico; M3 `m1_inspeccion_de_vehiculo_14.png` |
| image28.png / image30.png | Collage de controles: llave, audio, ventanas, luces y clima | SHA-256 idéntico; M3 `m1_inspeccion_de_vehiculo_15.png` |
| hdphoto3.wdp | Formulario Tracklink anotado con campos y firmas | Correspondencia con image12/image13 y formulario M3; no requiere asset adicional |
| image25.png | Testigos del tablero | M3 `m1_inspeccion_de_vehiculo_11.png`; coincidencia visual/pixel-identical |
| image26.png | Diagrama de habitáculo y mandos | M3 `m1_inspeccion_de_vehiculo_12.png`; coincidencia visual/pixel-identical |
| image27.png / image29.png | Collage de comprobaciones de funciones | M3 `m1_inspeccion_de_vehiculo_14.png`; duplicados exactos |
| image28.png / image30.png | Collage de controles interiores | M3 `m1_inspeccion_de_vehiculo_15.png`; duplicados exactos |


## Duplicados y formatos
- Duplicados exactos confirmados por SHA-256: image12/image13 (`97e8f40d…`), image27/image29 (`f41d1f48…`) e image28/image30 (`10f1e7f6…`).
- hdphoto1.wdp representa el mismo relé Bosch que image8; hdphoto2.wdp es un icono de advertencia ya cubierto. No crear duplicados.
- hdphoto3.wdp es una versión anotada del formulario; el formulario equivalente ya está en M3.
- image18.wmf e image21.emf se convirtieron en copias PNG con LibreOffice para inspección; los originales y el repositorio no se modificaron.
- Los originales image2/image3/image4 contienen imágenes de herramientas de terceros o marcas. No copiarlos ni reemplazar assets existentes sin confirmar licencia y pertinencia.

## Observación de privacidad — pendiente de confirmación
- image11.jpeg y el asset publicado `m1_inspeccion_de_vehiculo_4.png` muestran un ejemplo rellenado con nombre, identificación, teléfonos, dirección y datos del vehículo.
- Los valores visibles parecen marcadores de ejemplo (por ejemplo, «Calle Falsa 1234», secuencias numéricas y «Pedro Picapiedra»), pero no existe confirmación documental del propietario de que sean ficticios.
- No se declara el contenido ficticio por inferencia. Antes de redistribuir el original o mantenerlo como ejemplo público, confirmar con el responsable del formulario o sustituirlo por una copia anonimizada autorizada.
- No se modificó el asset en esta auditoría.

## Resultado
- Correspondencia temática de los 33 archivos inspeccionada; medios esenciales de Parte II ya tienen cobertura en M3/M5/M7.
- No se identificó una imagen adicional que deba insertarse ahora. No se duplican imágenes.
- Estado: matriz visual completada; queda un bloqueo de privacidad para confirmar/anonimizar image11 antes de declarar la tarea completamente cerrada.


## Corrección de correspondencias tras cotejo con Auditoría.md y contexto DOCX
- image3 de Parte II es el pelacables Stanley; image4 corresponde a la herramienta del bloque de remachadora/crimpeado. M5 ya conserva herramientas separadas para pelacables y crimpeadora; no se añaden duplicados.
- image23/image25/image26 y collages image27–30 ya se habían cotejado con assets M3 _7/_11/_12/_14/_15; los duplicados image27/29 e image28/30 no requieren nuevos recursos.
- image18 WMF e image21 EMF ya están integrados en M3 como `m3_giro_llave_y_testigos.webp` y `m3_cambio_manual_velocidades.webp`; image14/15/16/17 y image19/20/22/24 también tienen implementaciones WebP previas. Este cross-check no crea assets nuevos.
- hdphoto1.wdp es un relé diferente al Bosch de image8 y al asset publicado en M7; no se considera duplicado ni se asigna a M7. Queda como recurso opcional no publicado, sujeto a pertinencia y derechos.
- hdphoto2.wdp corresponde al icono de advertencia existente; hdphoto3.wdp corresponde al formulario anotado image12/13 ya integrado en M3.
- image11 y `m1_inspeccion_de_vehiculo_4.png` muestran los mismos datos de ejemplo aparentemente ficticios; se mantiene pendiente confirmación de privacidad antes de redistribución. No se editó el asset.
