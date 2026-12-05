# Plan UX053 — matriz de imágenes de Parte I y colocación en M2

**Tarea:** MAN-UX-IMG-MATRIX-004  
**Checkpoint:** MAN-CP-UX-IMG-MATRIX-004-START  
**Rama:** redesign/manual-ux-2026-11-30  
**Commit base:** 73dfeda57f90655b05855ed3af181715b583e41e

## Auditoría de medios recuperados
- image1.jpeg: collage de vehículos; ya está representado en la portada mediante intro_manual_borrador_i_2.png. No duplicar.
- image2.jpeg: logotipo; ya está representado por logo_tracklink.png. No duplicar.
- image3–image5, image8, image11 e image12: sus funciones/modelos/conectores/colores ya están cubiertos por imágenes existentes en M2. No duplicar.
- hdphoto1.wdp, image9 e image10: símbolos de advertencia repetidos; se conserva el icono existente. No duplicar.
- image6.png: etiqueta de GV300LAU; la etiqueta visible dice GV300LAU (no GV310LAU) y muestra 8–32 V. Se añade como imagen de identificación, con nota de verificación técnica.
- image7.png: etiqueta de GV300W; se añade con difuminado del IMEI/código de barras para no exponer un identificador único. La etiqueta también muestra 8–32 V.
- image13.png: multímetro con marca de agua Depositphotos; no publicar sin licencia o reemplazo autorizado.
- image14.jpeg: probador incandescente; ya existe un recurso equivalente en M5 (m1_herramientas_necesarias_1.png). No duplicar.
- Parte II image16.png: infografía de cinco verificaciones del área de trabajo; recuperada, pero no está publicada en M3. Pendiente de transferencia del recurso binario.
- Parte II image17.png: M3 ya referencia m1_inspeccion_de_vehiculo_17.png con alt equivalente; identidad binaria con la fuente no verificada.

## Cambio previsto
Añadir a M2 las etiquetas GV300LAU y GV300W, mantener oculta la identificación única del GV300W y advertir que las etiquetas muestran 8–32 V mientras la fuente textual indica 8–36 V. Sustituir los rangos generales de alimentación por una instrucción de verificación de la ficha OEM por versión. No añadir imágenes duplicadas ni medios con marca de agua.

## Respaldo
modulos/modulo2.html → documentos/gestion/respaldo/2026-12-01_MAN-UX-IMG-MATRIX-004/modulos__modulo2.html (blob d46662d7653314206ffe8616b925fbe9052736b8).

## Pruebas
Comparación inversa, presencia de ambas imágenes y captions, nota de discrepancia de tensión, ausencia de IMEI, no duplicar image1/image14, IDs únicos, HTML balanceado y Code Review estático. QA visual del sitio completo y publicación de infografía M3 permanecen pendientes.


## Resultado de implementación
M2 incorpora las etiquetas GV300LAU y GV300W en WebP; el IMEI/código de barras de GV300W se difuminó. Se retiró la afirmación universal 8–36 V y se añadió la advertencia de discrepancia con las etiquetas 8–32 V, exigiendo ficha OEM por versión. Comparación inversa PASS; 8 IDs únicos; HTML balanceado. Se excluyeron imágenes duplicadas y la imagen de multímetro con marca de agua.

Quedan pendientes: publicar Parte II image16 en M3; confirmar identidad binaria de image17; conseguir multímetro sin marca de agua/licencia; QA visual del sitio completo.
