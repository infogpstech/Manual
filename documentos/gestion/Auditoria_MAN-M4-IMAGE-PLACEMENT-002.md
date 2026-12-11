# Auditoría — MAN-M4-IMAGE-PLACEMENT-002

- Fecha: 2026-12-11.
- Repositorio: infogpstech/Manual.
- Rama de trabajo: redesign/manual-ux-2026-11-30.
- Rama protegida: main — NO MODIFICAR.
- Archivo en alcance: modulos/modulo4.html.
- Blob previo: e300fb2349d744e04cfb9ab56c163b27e8f3321d.
- Respaldo exacto previo: documentos/gestion/respaldos/MAN-M4-IMAGE-PLACEMENT-002/modulo4.html.bak (commit b37aee006abda9e19862f5591a32a477a03cfacd).

## Hallazgos

1. En §4.1.3, el tercer párrafo («La ropa de trabajo…») y el cuarto («No coloque herramientas…») están separados en dos composiciones. La imagen m2_i_medidas_de_seguridad_3.png solo comparte espacio con el tercero.
2. En §4.1.4, la imagen m2_prevencion_de_corto_circuito_4.png está asociada al bloque de precauciones sobre batería/testigos. La solicitud requiere usar m2_prevencion_de_testigos_1_.webp junto a la lista no ordenada y reservar la imagen 4 para una galería con la imagen 6 en §4.1.5.
3. En §4.1.4, el primer párrafo sobre mantener conectada la batería no tiene la imagen m2_prevencion_bateria_1.webp a su lado.
4. En §4.1.5, m2_prevencion_de_corto_circuito_6.png comparte actualmente composición horizontal con el párrafo sobre proteger el tablero; la imagen 4 debe incorporarse en un contenedor horizontal conjunto debajo de ese texto.
5. La secuencia de encabezados pasa de 4.1.1 a 4.1.3 porque el bloque «Información del vehículo y planificación» carece del número 4.1.2.

## Plan acotado

- Unir los párrafos tercero y cuarto de §4.1.3 en el mismo bloque de texto frente a m2_i_medidas_de_seguridad_3.png.
- Separar el primer párrafo de §4.1.4 y asociarlo a m2_prevencion_bateria_1.webp.
- Mantener la lista de efectos de desconectar batería en su bloque, con m2_prevencion_de_testigos_1_.webp a la derecha.
- En §4.1.5, mantener intactos los demás recursos y su orden; debajo del párrafo de protección de superficies, colocar m2_prevencion_de_corto_circuito_4.png y m2_prevencion_de_corto_circuito_6.png lado a lado.
- Numerar «Información del vehículo y planificación» como 4.1.2 y corregir el espacio/puntuación del título 4.1.4 si se requiere para uniformidad.
- No modificar ninguna otra imagen de §4.1.5 ni otros módulos.

## Verificación requerida

- Comparar todas las referencias de imágenes del módulo antes/después; solo deben cambiar las posiciones de las cuatro imágenes indicadas, sin perder ni duplicar recursos.
- Verificar asociaciones DOM, orden de las imágenes de §4.1.5, balance de etiquetas y numeración 4.1.1–4.1.6.
- Code Review estático focalizado; no declarar inspección visual de navegador si no se ejecuta render real.
