# Plan MAN-M2-PERIF-002 — secuencia y explicación de periféricos

## Objetivo
Alinear el apartado 2.3 de `modulos/modulo2.html` con la progresión del manual fuente, conservando íntegramente el contenido existente y colocando cada explicación junto al periférico correspondiente.

## Evidencia de referencia
- `documentos/fuentes/manual/manual.html`, apartado 6.10 «Periféricos Adicionales».
- Secuencia explícita: antena GPS externa → servicio de micrófono → parlante → buzzer o zumbador.
- El botón de pánico y los sensores ya existentes se mantienen después como contenido adicional; no se eliminan ni se reasignan a otro módulo sin evidencia documental.

## Implementación
1. Renombrar el encabezado 2.3 a «Periféricos adicionales».
2. Reordenar los cuatro periféricos de la sección 6.10 según la fuente.
3. Conservar botón de pánico y sensores después de esa secuencia.
4. Mantener imágenes y explicaciones vinculadas al periférico correcto.
5. Eliminar del contenido publicado referencias editoriales a partes o archivos fuente.

## Verificación
- Comparar los encabezados y el contenido de cada periférico contra la fuente.
- Confirmar que ninguna figura se perdió, duplicó o quedó bajo un periférico incorrecto.
- Revisar en móvil y escritorio: proporciones, alineación, secuencia, lectura y overflow.
- Ejecutar QA Chromium focalizado; corregir cualquier fallo antes de cerrar.

## Estado
Implementación inicial aplicada. QA visual y cotejo completo de figuras pendientes.

## Corrección de orden global
La fuente ubica el botón de pánico antes del apartado 6.10. El orden web final es: botón de pánico → antena GPS externa → micrófono → parlante → buzzer → sensores. El bloque de ubicaciones se conserva dentro de la explicación del botón de pánico. Cambios: HTML `645805d744b8bd194e12c1c24c796bfdbffc2fc0`; test `e4378dc6251eb74d04fc097f29ef16c81ef1f245`. QA responsive pendiente.

## Fase de contenido del botón de pánico
- Comparación páginas 55–57: se completó la explicación de funcionamiento y conexión, se incorporó el punto 1 de ubicación (debajo del volante) y se conservaron las cuatro ubicaciones. Se retiró el bloque «Configuración de instalación estándar» al no aparecer en la sección fuente y no corresponder al botón.
- Se limpiaron etiquetas editoriales en explicaciones de micrófono/parlante.
- QA M2 ahora comprueba el orden global de los periféricos y la presencia de las instrucciones/ubicaciones del botón de pánico. Commit del test `ce63592376dcd733190d79cdba02ca7c13862196`.
- HTML `bb30bd2042a770bf37151cf735f9ab09cdb52a05`, `74410e800a29e08aba8ad4f53fd425bc8f68f6fc`, `cfb8abcf884951a0bed67ff7e8d46c954a18146f`.
- Pendiente: resultado de QA Chromium en ocho anchos y revisión de capturas antes de cierre.


## Addendum correctivo de ubicación y secuencia (2026-12-09)

La interpretación anterior queda corregida tras revisar las páginas fuente:
1. M2 §2.3 corresponde a «Extensión del arnés» (PDF p.41–42), no a «Periféricos adicionales».
2. El botón de pánico se ubica después de «Uso de terminales remachables», en la secuencia equivalente a la fuente §5.5 (p.55–57).
3. Los periféricos adicionales corresponden a la secuencia §6.10 (desde p.83); se presentan en M4 antes de los controles de calidad/entrega.
4. Las ampliaciones web se conservan íntegramente, pero cada procedimiento completo queda en su ubicación temática única.
5. La figura de puntos de conexión del arnés se conserva una sola vez en M2 §2.3; M4 §4.1 mantiene la explicación de preparación y tendido sin repetir la lista ilustrada.
6. El QA M2 valida extensión del arnés; el QA M4 valida botón/periféricos, orden, imágenes y responsive.

No cerrar la tarea hasta ejecutar los QA focalizados y revisar capturas de M2/M4 en móvil y escritorio.


## Resultado de QA y ajuste puntual (2026-12-09)
- QA M4: PASS en 7 viewports, 0 incidencias; 46 imágenes verificadas y orden de botón/periféricos/calidad correcto.
- QA M2: primer recorrido en 8 viewports; estructura, grupos de imágenes, contenido y overflow correctos. El único fallo fue un falso positivo por exigir `alt` no vacío en iconos decorativos con `alt=""`.
- Se actualizó el test para comprobar presencia del atributo `alt`, admitiendo vacío en imágenes decorativas. Reejecutar M2 y revisar capturas antes del cierre.


## Ajuste de ubicación conforme al orden global (2026-12-09)

- La §5.5 de botón de pánico (p.55–57) permanece en M4 después de terminales remachables.
- La §6.10 de periféricos (p.83 en adelante) se mueve al final de M7, que reúne la secuencia web correspondiente a identificación de cables, señales y relés. El criterio no es solo afinidad temática con instalación: prevalece el orden del manual fuente.
- Se mantienen las 16 imágenes y todo el contenido ampliado de antena, micrófono, parlante, buzzer y sensores. M4 calidad/entrega pasa a 4.4.
- QA M4 y QA M7 focalizado deben confirmar ubicación única, orden, texto, imágenes y responsive antes del cierre.


## QA de la reubicación en M7 — primer ciclo (2026-12-09)
- M2: PASS en 8 viewports.
- M4: PASS en 7 viewports después de mover periféricos a M7.
- M7: capturas existentes completadas sin overflow ni errores de página; el test nuevo tuvo un error de variable en su harness. Se corrigió y debe repetirse antes de cerrar.


## Ajuste final de QA M7 (2026-12-09)
- La prueba verificó el contenido y la presentación en ocho viewports. El único mensaje de consola corresponde al reproductor externo YouTube (`compute-pressure`).
- El script registra ese mensaje como externo solo si la URL de origen es YouTube; los demás errores de consola siguen siendo bloqueantes. Repetir la prueba y revisar capturas antes de cerrar.


## Estado final de reorganización (2026-12-09)

- M2 §2.3: texto completo de extensión de arnés conforme a páginas 41–42.
- M4 §4.1: retirada la explicación redundante de extensión; nota de distribución presentada con el icono amarillo.
- M4 §4.3: procedimiento del botón con cinco imágenes en contexto.
- M4 §4.4: calidad y entrega.
- M7 §7.6: periféricos después de identificación de cables y señales.
- QA responsive final pendiente para el commit `8f5c87243118ae0b8e6b1872f2ebd313796881ea`.


## Ajuste de navegación tras añadir M7 7.6 (2026-12-09)
- La validación de navegación encontró que M7 tiene seis acordeones y el test aún esperaba cinco. No se detectaron IDs duplicados ni fallos ARIA.
- Se actualiza la expectativa a seis y se repetirá la suite de navegación/teclado.


### Cierre de implementación y QA visual (2026-12-09)

- Correspondencia final: M2 §2.3 extensión del arnés; M4 §4.3 botón de pánico; M7 §7.6 periféricos después de la identificación de cables/señales; M4 §4.4 calidad y entrega.
- Se conservaron las explicaciones ampliadas de antena, micrófono, parlante, buzzer y sensores, además de las 16 imágenes del bloque de periféricos. Los procedimientos completos de botón y periféricos no se duplican en M2.
- Composición visual: las galerías muestran una columna en móvil y dos columnas en escritorio; figuras impares quedan centradas. Se limpiaron pies de imagen y textos que mencionaban la fuente editorialmente.
- Revisión visual de capturas completada en M2, M4 y M7 para 390 px y 1440 px. Se comprobó orden de lectura, ubicación de figuras, proporciones, alineación y presentación responsive.
- QA focalizado: M2 PASS, 8 viewports, 0 incidencias (run 48202370441, job 147957667000); M4 PASS, 7 viewports, 0 incidencias (job 147957666903); M7 PASS, 8 viewports, 0 incidencias (job 147957666843).
- Conformidad: CSS PASS (run 48202370403); HTML5 PASS (run 48202370477).
- La suite global responsive run 48202370441 seguía en ejecución al registrar este cierre; no se utiliza como sustituto de los QA focalizados ya aprobados.
- Estado: COMPLETADA en el alcance MAN-SEQ-M2-M4-001.


## Ajuste tipográfico final M4 — 2026-12-09
- Se corrigió la separación entre «Importante:» y el texto de la nota de distribución. La indicación mantiene su sentido y el icono amarillo; no modifica el procedimiento.
