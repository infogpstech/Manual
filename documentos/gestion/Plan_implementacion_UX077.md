# Plan UX077 — cierre de matriz visual de Parte I

**Tarea:** MAN-UX-IMG-MATRIX-004F  
**Rama:** `redesign/manual-ux-2026-11-30`

## Objetivo
Cerrar el cotejo de los 14 medios raster y el recurso WDP de Parte I, verificando correspondencia, reutilización de recursos publicados y exclusiones.

## Auditoría complementaria
- `image1.jpeg` (920 × 495; SHA-256 `3ccd9f915d5449c2c99a7f256c86924663939d0d5e51ea748b86d9606ce8f481`): collage de cinco vehículos; corresponde visualmente a `assets/images/intro_manual_borrador_i_2.png`, ya usado como imagen de portada en `index.html`. Reutilizar, no duplicar.
- `image14.jpeg` (225 × 225; SHA-256 `31a3ba734c00b56d93871ccb1b338a37937a9eb5d83bc5d7feab20a02281bc8e`): probador de línea con punta metálica; coincide visualmente con `assets/images/m1_herramientas_necesarias_1.png`, ya insertado en M5 con alt descriptivo. Reutilizar.
- `hdphoto1.wdp` (612 × 612; SHA-256 `8bc29505ea87bb8c6b759b513c9e41aa89b4a45598773f846fa717b026e3cebf`): símbolo triangular amarillo con exclamación; coincide visualmente con el icono maestro `assets/images/warning_icon.png`. Mantener la única imagen maestra y no publicar otra copia.
- `image7.png`: resuelta en UX076 mediante `assets/images/m2_etiqueta_gv300w_redacted.webp`; el asset publicado oculta el código de barras y el IMEI.
- `image13.png`: fotografía de multímetro con marca de agua «pngtree»; excluida. M5 ya dispone de una ilustración SVG original genérica.

## Matriz previa ya validada
Se mantienen las correspondencias documentadas en MAN-UX-IMG-MATRIX-004A: familia GPS distribuida entre los assets _1/_2; GV300/GV310 y GV75W en assets _3/_4/_6; conectores en _5; GV58LAU y GV75W en _8/_11; logo en `logo_tracklink.png`; avisos en `warning_icon.png`. No se reemplazan ni duplican recursos.

## Resultado y restricciones
- Todos los medios de Parte I quedan asignados a un recurso existente, a una exclusión documentada o a una representación original sustitutiva.
- No se modifican HTML, CSS, JavaScript, assets publicados ni fuentes DOCX/PDF.
- No se publican originales que expongan identificadores únicos ni recursos con marca de agua.
- Inspección visual de los recursos pendientes y comparación con assets publicados: PASS.
- Estado: matriz MAN-UX-IMG-MATRIX-004 completada; no requiere despliegue Pages.
