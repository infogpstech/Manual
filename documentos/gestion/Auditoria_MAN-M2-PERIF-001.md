# Auditoría M2 — servicio y ubicación del micrófono

Fecha: 2026-12-08
Rama: `redesign/manual-ux-2026-11-30`
Tarea: `MAN-M2-PERIF-QA-001`

## Fuentes cotejadas

- `Manual Borrador_parte VI.docx`, sección «Servicio de Micrófono».
- `Manual Borrador_parte VII.docx`, sección «Ubicación del micrófono» y «Consideraciones del Servicio».
- Medios originales extraídos de Part VII: `image1.png` y `image2.png`.

## Coincidencia de contenido

- Part VI limita la compatibilidad a equipos con terminales dedicadas para micrófono/audio, como GV300W y GV310LAU.
- Part VI indica dos conductores esmaltados: rojo al pin 1 (MICP) y dorado al pin 2 (AGND), correspondiente al cable gris con línea negra del arnés.
- Part VII recomienda dos zonas: esquina superior izquierda del parabrisas y panel central de la luz de cabina.
- Part VII exige discreción, protección, fijación firme, captación adecuada y selección según el vehículo.
- Part VII establece que el servicio se instala a solicitud del cliente y requiere confidencialidad, comunicación privada con el titular y no divulgar detalles a terceros.

## Comparación visual

- `m2_microfono_ubicacion_parabrisas.png` coincide con `image1.png` de Part VII.
- `m2_microfono_ubicacion_luz_cabina.png` coincide con `image2.png` de Part VII.
- Las imágenes están en el orden correcto y sus descripciones alternativas identifican las ubicaciones.
- Se conservó la advertencia de seguridad para validar el punto y el recorrido del cable frente a airbags, cubiertas y componentes del vehículo. Esta advertencia complementa la fuente y evita aplicar las ubicaciones como regla universal.

## Resultado

Estado: COMPLETADO.

No se requieren cambios de contenido ni de posición de las imágenes en M2. La redacción web recoge compatibilidad, cableado, ubicaciones, fijación y confidencialidad. No se detectaron imágenes faltantes ni inversión de secuencia en las siete galerías/18 figuras.


## MAN-M2-PERIF-QA-002 — validación renderizada y cierre visual (2026-12-08)

- El artifact anterior 16213867732 mostraba cajas aparentemente blancas en la captura fullPage. El problema estaba en la evidencia: el script esperaba las imágenes de las galerías, pero no forzaba decodificación global antes de capturar; no se concluyó que faltaran recursos.
- Se respaldó `scripts/qa/m2-peripherals.cjs` (blob exacto `929e142d1f96e5c5f0ae62fd444b85251db944cb`) y se corrigió para cargar/decodificar todas las imágenes, registrar sus dimensiones/visibilidad y devolver el scroll al inicio antes del fullPage screenshot.
- Run 48162302164, job 147817766629 SUCCESS; artifact `qa-m2-peripherals-476` ID 16219375298. PASS en 320/360/390/430/768/850/1024/1440 px.
- Resultados: 37 imágenes de documento cargadas con dimensiones renderizadas; 18 figuras en 7 galerías; cinco imágenes asociadas al micrófono cargadas y visibles (micrófono, conductores MICP/AGND, pinout, ubicación en parabrisas y luz de cabina); cero overflow, cero errores JS/consola. Todas las galerías conservan sus alt.
- Inspección visual directa de fullPage en 390 y 1440 px: las figuras del micrófono y sus dos ubicaciones aparecen completas y en el orden correcto. La evidencia anterior con cajas blancas se descarta como captura incompleta.
- El cotejo con Word Part VI/VII mantiene compatibilidad limitada a GV300W/GV310LAU, rojo MICP pin 1, dorado AGND pin 2 y las dos ubicaciones como referencias sujetas a evaluación del vehículo. La advertencia de airbag, cubiertas y recorrido del cable permanece.
- Resultado: MAN-M2-PERIF-QA-001 y QA-002 CERRADOS para contenido fuente y presentación visual. No se modificó HTML, CSS ni imágenes productivas de M2.


## MAN-M2-EDIT-001 — metatexto sobre procedencia documental (2026-12-08)

- Ubicación: `modulos/modulo2.html`, sección `2.3.3. Servicio de micrófono`, párrafo introductorio.
- Evidencia: captura Chromium `m2-microphone-intro-390.png`, artifact `qa-m2-peripherals-477` (ID `16218815661`), viewport 390 px; el párrafo contiene «La Parte VI menciona como compatibles los modelos GV300W y GV310LAU».
- Clasificación: metatexto / referencia innecesaria al documento fuente.
- Impacto: la explicación describe la procedencia editorial en lugar de presentar directamente la condición de compatibilidad.
- Recomendación para fase de corrección: conservar la limitación a GV300W y GV310LAU y su validación con ficha técnica/revisión exacta, pero expresar el dato directamente, sin mencionar la Parte VI. No modificar durante esta auditoría.
- Estado: ABIERTO para fase de corrección autorizada.

## MAN-M2-PERIF-QA-002 — revalidación Chromium (2026-12-08)

- Run `48162724041`, artifact `qa-m2-peripherals-477`, ID `16218815661`: PASS en 320/360/390/430/768/850/1024/1440 px.
- 37 imágenes del documento cargadas, 18 figuras en 7 galerías, cinco imágenes de micrófono visibles y decodificadas; cero roturas, overflow o errores JS/consola. Capturas enfocadas de servicio y ubicación en 390/1440 px inspeccionadas.
- El hallazgo MAN-M2-EDIT-001 es editorial y no afecta el resultado geométrico del QA.


## MAN-M2-IMG-003 / MAN-M2-IMG-004 — disposición de modelos y pinout (2026-12-08)

- Estado: IMPLEMENTACIÓN APLICADA; comprobación renderizada comparativa pendiente.
- Alcance: modulos/modulo2.html y assets/css/style.css.
- Hallazgo: las figuras m1_modelos_de_gps_y_sus_funciones_5.png y _6.png estaban en contenedores independientes, apiladas en el flujo antes de la lista de pines.
- Cambio: se agruparon en .m2-pinout-pair, una cuadrícula de dos columnas iguales, con imágenes completas, proporción natural y sin overflow horizontal; se conserva el orden _5 → _6 y su posición antes de la explicación de pines.
- Cambio complementario: el grupo de modelos actualmente en uso (_3/_4) recibe una clase compacta con altura máxima de 220 px en lugar de 240 px; no se modifica el primer grupo (_1/_2).
- Respaldo exacto previo de HTML: blob acad51b33026b1ca87dc638201157a8812ec5ed0.
- Respaldo exacto previo de CSS: blob 4cbe029fe3d43c2589e2fbdc526e89f807207246.
- Criterio responsive: dos columnas persistentes con minmax(0,1fr); cada imagen limita su ancho al de la columna y mantiene height:auto. No se introduce carrusel ni scroll horizontal.
- Pendiente: inspección visual comparativa contra la página fuente renderizada en escritorio y móvil; no se declara paridad visual hasta revisar esa evidencia.


## MAN-M2-SOURCE-VIS-001 — cotejo de posición de figuras con páginas fuente 9–11 (2026-12-08)

- Fuente visual cotejada: `documentos/fuentes/manual/manual.html` y sus páginas renderizadas `manual009.png`, `manual010.png` y `manual011.png` (PDF de 115 páginas representado en HTML).
- Página 9: la fuente presenta cuatro unidades en orden GV55/GV100 → GV300/GV300N/GV300L → GMT100 → CalAmp, en una misma línea. En la web, `_1.png` contiene GV55, GV300 y CalAmp dentro de una sola imagen compuesta, mientras `_2.png` contiene GMT100. Aunque cada recurso aparece una vez, la secuencia interna no coincide con la fuente. Hallazgo ABIERTO: localizar/extractar los medios individuales originales de `Manual Borrador_parte II.docx` antes de reorganizar o recortar; no invertir las dos imágenes ni recrear recursos por suposición.
- Página 10: la fuente presenta el grupo GV300W/GV310LAU/GV58LAU en la parte superior y GV75W debajo. La web tenía `_3.png` y `_4.png` en dos columnas, alterando esa relación vertical. CORREGIDO: segundo grupo en una columna, imagen compuesta principal arriba y GV75W debajo, a menor ancho, conservando proporción y sin scroll horizontal.
- Página 11: las imágenes 1 y 2 del conector (recursos web `_5.png` y `_6.png`) aparecen juntas, en dos columnas, después del texto «DESCRIPCIONES DE LOS PINES (SERIE GV300)» y antes de la guía/tablas. La web las tenía después de las fotografías ampliadas de etiquetas, separadas de su explicación. CORREGIDO: pareja trasladada inmediatamente después del párrafo que explica el conector y su infografía, antes de la advertencia complementaria y del bloque «Identificación de etiquetas».
- Word Parte II: el archivo fuente está presente en el repositorio, pero la extracción de sus medios originales no se completó en esta revisión. La página HTML/PDF permite confirmar la disposición, no resolver el orden de los elementos dentro de la imagen compuesta de página 9.
- No se modificaron ni eliminaron imágenes originales. La página 9 permanece abierta hasta recuperar los medios individuales y cotejarlos con el Word.


### Hallazgo adicional — QA geométrico de la imagen GV75W (2026-12-08)
- El artefacto Chromium del commit `97bde11` detectó pérdida de proporción en la imagen vertical `m1_modelos_de_gps_y_sus_funciones_4.png` a 768, 850 y 1440 px. La causa era limitar simultáneamente el ancho porcentual y la altura máxima: el navegador reducía la altura sin ajustar proporcionalmente el ancho.
- Corrección CSS: ancho automático, altura automática, límites máximos de ancho/alto y `object-fit:contain`. Se conserva la proporción intrínseca.
- Esta corrección geométrica no resuelve la discrepancia de orden identificada en la página 9 ni sustituye el cotejo de la posición de todas las figuras de M2 con el Word/PDF.


## MAN-M2-IMG-RESTART-001 — implementación de filas horizontales (2026-12-08)
- Estado: IMPLEMENTADO; QA renderizado pendiente.
- Archivo productivo: `assets/css/style.css`; commit `14ab878b743cfad5bd4774b1c981f6c18ebfa1d6`.
- Los grupos `_1/_2` (modelos obsoletos) y `_3/_4` (modelos actuales) usan una cuadrícula horizontal proporcional 2fr/0.8fr. Esto permite que la imagen compuesta principal conserve espacio y que GMT100/GV75W permanezcan en la misma fila, sin carrusel ni scroll horizontal.
- Altura máxima de imágenes: 220 px; en pantallas de hasta 600 px: 150 px y separación de 6 px. Las imágenes conservan `width:auto`, `height:auto`, `max-width:100%` y `object-fit:contain`.
- La pareja `_5/_6` conserva dos columnas sin desplazamiento horizontal y su ubicación junto al texto de pines.
- No se sustituyeron ni eliminaron imágenes. La distribución horizontal actual responde al requisito de presentación del usuario; queda separada de la disposición vertical del original en página 10.
- Verificación estática del CSS y estructura HTML: completada. Pendiente prueba renderizada en móvil/escritorio, medición de overflow y revisión de legibilidad.
- Página 9 permanece abierta para corregir la secuencia interna GMT100 antes de CalAmp cuando se disponga de los medios originales separados de Word Parte II; no recortar ni reconstruir recursos por conjetura.


## MAN-M2-IMG-RESTART-001 — resultado de Chromium responsive (2026-12-08)
- Estado: PASS geométrico y carga de recursos en los ocho anchos probados.
- Workflow: QA visual responsive del manual, run `48186720087`, job `Chromium · QA focalizado de periféricos M2`; artifact `qa-m2-peripherals-496`.
- Viewports: 320, 360, 390, 430, 768, 850, 1024 y 1440 px. Resultado reportado: `PASS`, 8 ejecuciones, 0 fallos.
- En los ocho anchos: `documentWidth === viewportWidth`, sin overflow horizontal; 18/18 imágenes del conjunto de periféricos cargadas, 7 galerías y 18 figuras.
- Los dos grupos de modelos conservan dos columnas; el ancho de scroll de cada grupo coincide con su ancho visible. Las seis imágenes _1–_6 cargan y conservan proporción (error de aspecto máximo observado inferior a 0.0003).
- Capturas de inspección: `m2-model-overview-1-390.png` confirma los modelos obsoletos en una fila; `m2-model-overview-2-390.png` confirma los modelos actuales en una fila. A 390 px las cuatro unidades actuales son distinguibles; GV75W conserva su forma vertical.
- Este PASS cubre geometría, carga y overflow, no resuelve el orden semántico de la composición de la página 9 ni equivale al cotejo completo de todas las páginas fuente. M2 permanece abierto hasta resolver esa diferencia y finalizar la comparación integral.


## MAN-M2-SOURCE-VIS-002 — cotejo visual páginas fuente 9–13 (2026-12-08)
- Página 9 (manual009.png): fuente muestra GV55/GV100 → GV300/GV300N/GV300L → GMT100 → CalAmp, en una sola fila. CORREGIDO en HTML/CSS commits `ba0504098497c1ee40c0dec38cdad717aa5d2aa6` y `12a322402078d99cae6f0364fcafea30fa03d0ba`: el recurso existente _1 se recorta visualmente en dos segmentos no destructivos; el recurso _2 (GMT100) queda entre los segmentos. Se preservan los archivos originales y el orden visual de la fuente. Pendiente validar el render de los recortes en Chromium.
- Página 10 (manual010.png): fuente presenta GV300W, GV310LAU y GV58LAU arriba, con GV75W debajo. Por requisito explícito del usuario, la web presenta actualmente los cuatro modelos en una sola fila; se trata de una adaptación de presentación deliberada, no de una afirmación de paridad literal con la fuente. QA anterior al nuevo recorte había confirmado cero overflow y proporción preservada; repetir tras los commits actuales.
- Página 11 (manual011.png): fuente presenta imágenes 1 y 2 del conector juntas en la zona superior, seguidas de la cuadrícula/tabla de pines. La web conserva _5/_6 juntos en dos columnas y ubicados inmediatamente después del texto que explica el conector y antes de la lista de pines. Revisar en render si la escala de las dos figuras mantiene legibilidad frente a la fuente.
- Página 12 (manual012.png): fuente presenta la tabla de asignación y, en la zona inferior, etiqueta/infografía B1 y unidad GV58LAU. Web usa la composición existente `m1_modelos_de_gps_y_sus_funciones_8.png` para etiqueta y unidad; además incorpora dos vistas complementarias de arnés GV58LAU. Estas vistas extra deben cotejarse con Word Parte II antes de eliminarlas o mantenerlas como ampliación documental.
- Página 13 (manual013.png): fuente presenta tabla y, debajo, etiqueta de GV75W junto a la unidad. Web usa la composición existente `m1_modelos_de_gps_y_sus_funciones_11.png`, que conserva ambos elementos juntos. La posición respecto al texto y advertencia requiere validación del render.
- La inspección directa de `manual009.png`–`manual013.png` ya se realizó; la revisión HTML confirma que M2 ocupa páginas fuente 9–13 y que el módulo siguiente inicia en página 14.
- Estado: M2 ABIERTO. Pendiente QA Chromium de la corrección nueva, comparar posición exacta de figuras _5–_6, _8, _11 y arneses adicionales con Word Parte II/PDF y revisar todo el módulo a escala de escritorio y móvil.


## MAN-M2-IMG-ORDER-002 — corrección de conteo DOM y posición de advertencias (2026-12-08)
- QA del primer intento de recorte: FAIL en 8/8 anchos por 16 aserciones de conteo DOM; el reporte confirmó cero overflow y proporciones correctas, pero el recurso _1 estaba referenciado dos veces como `img`. Se cambió el segmento CalAmp a pseudo-elemento CSS con `background-image`, manteniendo una sola etiqueta `img` por recurso _1/_2 y etiqueta accesible para el recorte.
- Commit HTML/CSS: `e94bd26a7515992f1f1291607534e99d8d5c1996` / `9c41c20ee9c26aaeda0f71e7dd8decf8321f2fb7`. QA de esta revisión aún en curso al momento del registro.
- Cotejo de fuente páginas 12–13: las advertencias amarillas se muestran debajo de las imágenes de GV58LAU y GV75W. CORREGIDO en HTML commit `11c13746b45c564e02bd02b3ea5658b7d5cbd7a0`: warning GV58 debajo de la composición _8 y vistas de arnés; warning GV75 debajo de la composición _11.
- No se sustituyeron imágenes. M2 permanece abierto hasta completar QA posterior y validar visualmente los recortes y la posición de advertencias.


## MAN-M2-IMG-ORDER-002 — QA Chromium aprobado tras eliminar duplicación DOM (2026-12-08)
- Estado: PASS en los ocho viewports probados por el workflow run `48188518103`, job `Chromium · QA focalizado de periféricos M2`, artifact `qa-m2-peripherals-500`.
- Resultado: 8/8 anchos (320, 360, 390, 430, 768, 850, 1024, 1440 px), 0 fallos, cero overflow horizontal. Cada grupo mantiene exactamente dos etiquetas `img`; los recursos _1, _2, _3 y _4 aparecen una sola vez en DOM. Imágenes cargadas y con proporción correcta.
- Capturas revisadas: `m2-model-overview-1-390.png` y `m2-model-overview-1-1440.png` muestran GV55/GV100 → GV300/GV300N/GV300L → GMT100 → CalAmp en una fila; se observan completos los cuatro grupos, sin recortes de etiquetas ni modelos. `m2-model-overview-2-390.png` confirma los cuatro modelos actuales en una fila, incluido GV75W.
- El PASS valida la composición de modelos en los commits `e94bd26a7515992f1f1291607534e99d8d5c1996` y `9c41c20ee9c26aaeda0f71e7dd8decf8321f2fb7`. La reubicación posterior de advertencias en `11c13746b45c564e02bd02b3ea5658b7d5cbd7a0` requiere su propio render/validación final.


## MAN-M2-SOURCE-VIS-003 — QA posterior a la reubicación de advertencias (2026-12-08)
- Estado: PASS focalizado M2 después del commit `11c13746b45c564e02bd02b3ea5658b7d5cbd7a0`.
- Workflow run `48188779072`, job `Chromium · QA focalizado de periféricos M2`, artifact `qa-m2-peripherals-502`.
- Ocho viewports: 320/360/390/430/768/850/1024/1440 px; 8 ejecuciones, 0 fallos, cero overflow horizontal; 18/18 imágenes periféricas cargadas, 7 galerías y 18 figuras.
- El QA focalizado confirma integridad geométrica y carga tras reubicar advertencias. La secuencia de modelos y los recortes se habían inspeccionado en el artifact `qa-m2-peripherals-500` (390 y 1440 px); ambos reportes PASS.
- La inspección de fuente confirmó que las advertencias GV58LAU/GV75W quedan después de las figuras correspondientes, siguiendo páginas 12–13. No se reemplazaron recursos.
- M2 sigue abierto hasta completar la comparación Word Parte II de los dos recursos complementarios de arnés GV58LAU y terminar el cotejo visual de todas las figuras del módulo. El fallo de extracción global de fuentes fue ajeno a M2: el workflow se detuvo en `scripts/integrar_infografia_m3.py` por el selector CSS `.img-container.img-area-aseguramiento img` con tres reglas; las etapas específicas M2 de extracción/integración fueron omitidas.


### Corrección de trazabilidad de fuente — M2
- La fuente Word correspondiente al contenido de las páginas 9–13 (M2) es `Manual Borrador_parte I.docx`, no Parte II. La evidencia ya inspeccionada de la composición original es `word/media/image3.png` del documento Parte I (párrafo 227), con el orden GV55/GV100 → GV300/GV300N/GV300L → GMT100 → CalAmp.
- La comparación pendiente de los recursos complementarios del arnés GV58LAU debe hacerse contra Word Parte I y PDF/HTML de páginas 12–13. Se corrige la referencia errónea a Parte II en los registros anteriores; no cambia la implementación visual ya aplicada.


## MAN-M2-SOURCE-VIS-004 — figuras suplementarias fuera de la fuente (2026-12-08)
- En la página fuente 12 (`manual012.png`), el bloque GV58LAU muestra tabla, composición B1 _8 y advertencia; no aparecen dos fotografías independientes del arnés ni el párrafo adicional que se había insertado en la web.
- CORREGIDO: commit `c36df390910c19597d04a1cf4c27bedffd921fd0`. Se retiraron las figuras `m2_arnes_gv58lau_conector_fuente.jpeg` y `m2_arnes_gv58lau_fusible_fuente.png` y el párrafo complementario asociado. Se conservó la composición _8 original y la advertencia queda debajo, como en la fuente.
- Página 13: advertencia GV75W permanece después de la composición _11.
- QA focalizado previo a este retiro: PASS; repetir tras la modificación.


## CIERRE MAN-M2-SOURCE-VIS — M2 aprobado (2026-12-08)
- Se cotejaron visualmente las páginas fuente 9–13 (`manual009.png` a `manual013.png`) con la estructura de `modulos/modulo2.html`.
- Página 9: orden de los cuatro grupos obsoletos corregido a GV55/GV100 → GV300/GV300N/GV300L → GMT100 → CalAmp; recortes CSS del recurso existente sin duplicar referencias DOM.
- Página 10: grupos de modelos actuales adaptados a una sola fila por instrucción expresa del usuario; GV75W conserva proporción.
- Página 11: pareja de imágenes del conector y pinout colocada junto a su explicación; etiquetas GV300 se conservan bajo su propio encabezado de identificación.
- Página 12: imagen B1 _8 conservada y advertencia colocada después; se retiraron dos vistas de arnés y texto adicional que no aparecen en la estructura de la fuente.
- Página 13: composición GV75W _11 y advertencia en orden correcto.
- QA focalizado final después de todos los cambios: workflow run `48189679494`, artifact `qa-m2-peripherals-503`; PASS en 320/360/390/430/768/850/1024/1440 px, 0 fallos, cero overflow horizontal, 34/34 imágenes cargadas, 7 galerías y 18 figuras.
- Capturas de modelos revisadas en móvil 390 px y escritorio 1440 px; ambos grupos caben en una sola fila y conservan proporción.
- Estado: **M2 CERRADO**. No se reemplazaron recursos gráficos; se reubicaron y se retiraron únicamente elementos suplementarios que no pertenecían a la secuencia fuente.
- Siguiente módulo: M3, continuar con auditoría visual por páginas fuente y corrección productiva de los hallazgos pendientes.


## MAN-M2-PERIF-002 — hallazgo e implementación (2026-12-08)
- Fuente cotejada: `documentos/fuentes/manual/manual.html`, apartado 6.10 «Periféricos Adicionales», páginas 8–13 del capítulo de instalación (páginas renderizadas 84–90). La secuencia de ese apartado comienza con antena GPS externa, continúa con servicio de micrófono, servicio de parlante y buzzer/zumbador.
- Hallazgo: el módulo web colocaba botón de pánico antes de la antena, alterando el orden de presentación de los periféricos respecto a la fuente. Además, la explicación del micrófono incluía una referencia editorial a «Parte VI», y varias figuras/textos exponían etiquetas internas como «referencia de la fuente».
- Corrección aplicada: 2.3 renombrado a «Periféricos adicionales»; orden de los cuatro periféricos principales restablecido a antena → micrófono → parlante → buzzer. El botón de pánico y los sensores existentes se conservan después, sin borrar contenido. Se limpiaron las referencias editoriales del texto visible.
- Cambios HTML: `42d89d67faea423e2bd958328dfce43a49803fa8`, `cb842835c6b05c1061c9064dd2bc05a224747824`.
- Validación estática: los seis encabezados 2.3.1–2.3.6 aparecen en orden y se conservan las referencias a imágenes de los periféricos. Pendiente QA visual Chromium en móvil/escritorio y cotejo completo de figuras con fuente.

- QA inicial tras el primer reordenamiento: run `48194875533` detectó dos incidencias de test debidas a que el script seguía buscando el micrófono como 2.3.3 después de renumerarlo a 2.3.2; no era una falla de carga ni de geometría reportada. Se actualizó el selector, se agregó aserción del orden completo y se alinearon etiquetas accesibles. Commits de QA `c576c1762ca4d702a4ed66744996c99cf8801ee0`, `079981be8a17d71c44da0cac158d789da1cd1213`, `73a43827911eebf787447fea9b8cf7296cbe7c0f`; HTML `6cf3cc752e729278d76917a0b7a531f081cae28e`. Nueva ejecución `48195173669` pendiente.

- **Corrección de criterio de orden (2026-12-09):** la primera comparación se limitó al apartado 6.10 y no consideró la aparición previa del botón de pánico en el capítulo 5. El índice fuente ubica «Botón de Pánico» antes de «6.10 Periféricos Adicionales»; la lectura del contenido de páginas 56–57 confirma su bloque de explicación y ubicación. Por tanto, el orden final debe ser botón de pánico → antena GPS externa → micrófono → parlante → buzzer → sensores. Se reordenó de nuevo para respetar la progresión global; no se elimina ni traslada fuera del bloque la explicación de ubicaciones del botón. HTML `645805d744b8bd194e12c1c24c796bfdbffc2fc0`; QA `e4378dc6251eb74d04fc097f29ef16c81ef1f245`.

## MAN-M2-PERIF-002 — corrección del contenido del botón de pánico
- Cotejo de páginas fuente 55–57: el texto web estaba truncado al final de la explicación del pulso negativo, no incluía el procedimiento de conexión y la lista de ubicaciones omitía el punto 1 (debajo del volante). También contenía un bloque «Configuración de instalación estándar» que no aparece en la fuente y no correspondía a la explicación del botón.
- Implementado: explicación completa del pulso momentáneo y polaridad; conexión de una terminal a la entrada negativa de pánico y la otra a negativo constante; referencia de colores; criterio de botón oculto pero accesible; cuatro ubicaciones en el orden fuente. Se retiró el bloque ajeno y se conservaron las cuatro imágenes existentes.
- Se eliminaron referencias editoriales «referencia de la fuente», «documentación de origen» y «material fuente» en las explicaciones de micrófono/parlante.
- HTML `bb30bd2042a770bf37151cf735f9ab09cdb52a05`, `74410e800a29e08aba8ad4f53fd425bc8f68f6fc`, `cfb8abcf884951a0bed67ff7e8d46c954a18146f`; QA ampliado `ce63592376dcd733190d79cdba02ca7c13862196`.

- Punto pendiente de trazabilidad: el apartado 2.3.6 incluye sensor de temperatura y sensor de nivel de combustible. El HTML/PDF fuente consultado contiene explicación del sensor de temperatura, pero no se encontró mención al sensor de nivel de combustible en la búsqueda textual. Se conserva el contenido existente y no se elimina ni reubica hasta cotejar los Word fuente correspondientes.

- Validación HTML5: PASS en workflow run `48195867266` (commit `74410e800a29e08aba8ad4f53fd425bc8f68f6fc`). QA visual responsive focalizado de M2 permanece en cola (`48195944196`, commit `cfb8abcf884951a0bed67ff7e8d46c954a18146f`); no cerrar hasta obtener resultado y revisar capturas.


## Addendum correctivo — secuencia fuente de los apartados 2.3, 5.5 y 6.10

- El cotejo del PDF representado por `documentos/fuentes/manual/manual.html` confirma: página 41, `2.3. Extensión de arnés`; páginas 55–57, `5.5. Botón de pánico`; página 83, inicio de `6.10. Periféricos Adicionales`.
- Se corrige la clasificación anterior que había colocado los procedimientos completos de botón y periféricos dentro de M2 §2.3.
- M2 §2.3 recupera la explicación de extensión del arnés y los cuatro puntos de referencia de las páginas 41–42. La figura `m4_puntos_conexion_arnes.jpg` se trasladó a este bloque para conservar su contexto y evitar duplicarla en M4.
- M4 §4.3 incorpora el procedimiento ampliado del botón de pánico, con sus cuatro imágenes y ubicaciones; M4 §4.4 concentra las explicaciones ampliadas de antena, micrófono, parlante, buzzer y sensores. M4 §4.5 conserva los controles de calidad y entrega después de los periféricos.
- Se preservaron las explicaciones web más extensas, los detalles de compatibilidad, cableado, ubicación, aislamiento y las imágenes asociadas. No se redujo el contenido para igualarlo literalmente al PDF.
- M6 conserva la referencia funcional distinta que utiliza el botón de pánico para localizar el GPS durante la desinstalación.
- Estado: implementación estructural aplicada; QA responsive actualizado, pendiente de ejecución y revisión de capturas en 320–1440 px.


### Respaldos exactos previos (blob SHA)
- `modulos/modulo2.html`: `9e6cf3c2f5198edd7cc83099c77c9e6ed4570cd6`
- `modulos/modulo4.html`: `37f4d05f29d8118191ebf0690a4ba5974ed4f520`
- `scripts/qa/m2-peripherals.cjs`: `e814df16c02f02a269f654f1a7c9c3b1fd31a7e9`
- `scripts/qa/m4-visual-layout.cjs`: `7fc55745806ff1ba109911c921ce96a8e3caf957`
- `documentos/gestion/Auditoria_MAN-M2-PERIF-001.md`: `5d4349dcc47755224ab436b8fcaa72f5191ab1bf`
- `documentos/gestion/Plan_MAN-M2-PERIF-002.md`: `dff758b64c6b7de0c67b188d550fec74f2585a7f`
- `documentos/gestion/Tareas_activas.md`: `cade0d35efd0b82aad209f2a82ea2612d72310fd`
- `documentos/gestion/checkpoint.md`: `3842d9573bbab4bc6bca900ee4e56d44fc18472f`
- `documentos/gestion/CHANGESLOGS.md`: `14428128732885730d23f4927b626237fcd0fd80`


## QA posterior a la corrección estructural — 2026-12-09

- M4 Chromium: PASS en 7 viewports (320, 360, 390, 430, 768, 1024 y 1440 px), 0 incidencias. La validación confirma 46 imágenes cargadas, recursos requeridos presentes una sola vez, periféricos en secuencia, botón de pánico completo y previo al apartado 6.10, controles de calidad después de los periféricos, figura de extensión del arnés ausente en M4 (se conserva en M2) y sin overflow.
- M2 Chromium: el primer recorrido de 8 viewports detectó únicamente un falso positivo del test: tres iconos decorativos `warning_icon1.png` tienen `alt=""`, uso válido cuando la imagen no aporta información adicional al texto. Los recursos cargaron y sus dimensiones renderizadas fueron positivas; no hubo overflow ni fallos en el contenido de extensión del arnés.
- Ajuste limitado al test: verificar presencia del atributo `alt` en vez de exigir texto no vacío. Pendiente repetir QA y revisar capturas de M2.


## Corrección de ubicación tras cotejo del orden global — 2026-12-09

- La ubicación previa en M4 4.4 era prematura: aunque el tema es instalación de periféricos, la fuente sitúa §6.10 en la página 83, después del capítulo de identificación de cables y señales. M7 («Señales y relés») representa esa secuencia en el Manual Web.
- Se conserva §5.5 botón de pánico en M4 después de terminales remachables (fuente p.55–57). El procedimiento no se mueve junto con los periféricos.
- Se traslada el bloque §6.10 completo de M4 a M7 7.6, después de 7.1–7.5. Se conservan sus 16 etiquetas de imagen, texto técnico ampliado y subtemas; no se duplica el procedimiento en M4.
- M4 calidad/entrega se renumera de 4.5 a 4.4. M6 mantiene la referencia de localización durante desmontaje.
- Evidencia QA previa: M4 PASS 7 viewports para la estructura anterior; no valida la nueva ubicación. El QA actualizado debe comprobar M4 sin periféricos completos y M7 con orden/figuras/texto correctos en ocho viewports.


## QA de la ubicación final — primer ciclo (2026-12-09)

- M2 PASS: 8 viewports, sin overflow ni imágenes incompletas.
- M4 PASS: 7 viewports, 30 imágenes cargadas, botón de pánico preservado y sin procedimientos completos de periféricos.
- M7: capturas en 8 viewports completadas; sin errores de página ni overflow en el job visual existente. El test focalizado nuevo no llegó a sus aserciones de contenido por un error del propio script (`expected is not defined`). Corregir y repetir; no clasificarlo como defecto del contenido.


## QA M7 — diagnóstico de consola externa (2026-12-09)

- Los ocho anchos completaron la inspección de estructura, encabezados, 16 imágenes en orden, carga, proporción y overflow sin defectos de contenido.
- Se registró un único mensaje de consola `compute-pressure`, emitido por el reproductor YouTube. Se documenta como externo y el test lo clasificará así únicamente cuando la URL de origen sea un dominio YouTube; no se omiten otros errores de consola.


## Estado final de la reorganización — 2026-12-09

- M2 §2.3 ahora conserva la redacción completa de los cuatro puntos fuente, incluida la ubicación de la fusilera en el lado del conductor y el cableado de la bomba de combustible en el estribo izquierdo.
- M4 §4.1 ya no repite la explicación de extensión del arnés. La nota de distribución se movió antes del bloque de tendido y se acompaña del icono amarillo de Importante.
- M4 §4.3 agrupa las cinco imágenes del botón de pánico con su procedimiento; la imagen 5 ya no aparece dentro del ensamble del arnés.
- M4 §4.4 mantiene calidad/entrega. M7 §7.6 conserva los periféricos después de 7.1–7.5.
- Commit de contenido: `8f5c87243118ae0b8e6b1872f2ebd313796881ea`. QA responsive del commit en ejecución; revisar resultado antes de cerrar.


### Respaldos exactos previos al cierre de gestión
- `documentos/gestion/Auditoria_MAN-M2-PERIF-001.md`: `9c4697bab5b822848f6c34735374be0644b0a4f7`
- `documentos/gestion/Plan_MAN-M2-PERIF-002.md`: `e6ed3aee2c81578f1b51c0db4fd251709ee6c34d`
- `documentos/gestion/Tareas_activas.md`: `877ca2a423283627600b2ce5c0b1166003c7bd12`
- `documentos/gestion/checkpoint.md`: `42ea29e5d622dc7f824cfd806e954f5641310896`
- `documentos/gestion/CHANGESLOGS.md`: `ef4af61b21eac1091c9e2da40f7894afc952b002`
- `documentos/gestion/Registro_maestro_tareas_planes.md`: `bc7b65a94b2bd6dc11ea585c38f5d93972db6ece`


## Navegación del nuevo apartado M7 7.6 — 2026-12-09
- El job de navegación verificó seis acordeones M7, seis IDs únicos y relaciones ARIA sin incidencias; el único fallo fue la expectativa obsoleta de cinco.
- Se actualiza el test a seis y se repetirá la suite para confirmar navegación, enlaces profundos y teclado con el nuevo apartado.


### Cierre de implementación y QA visual (2026-12-09)

- Correspondencia final: M2 §2.3 extensión del arnés; M4 §4.3 botón de pánico; M7 §7.6 periféricos después de la identificación de cables/señales; M4 §4.4 calidad y entrega.
- Se conservaron las explicaciones ampliadas de antena, micrófono, parlante, buzzer y sensores, además de las 16 imágenes del bloque de periféricos. Los procedimientos completos de botón y periféricos no se duplican en M2.
- Composición visual: las galerías muestran una columna en móvil y dos columnas en escritorio; figuras impares quedan centradas. Se limpiaron pies de imagen y textos que mencionaban la fuente editorialmente.
- Revisión visual de capturas completada en M2, M4 y M7 para 390 px y 1440 px. Se comprobó orden de lectura, ubicación de figuras, proporciones, alineación y presentación responsive.
- QA focalizado: M2 PASS, 8 viewports, 0 incidencias (run 48202370441, job 147957667000); M4 PASS, 7 viewports, 0 incidencias (job 147957666903); M7 PASS, 8 viewports, 0 incidencias (job 147957666843).
- Conformidad: CSS PASS (run 48202370403); HTML5 PASS (run 48202370477).
- La suite global responsive run 48202370441 seguía en ejecución al registrar este cierre; no se utiliza como sustituto de los QA focalizados ya aprobados.
- Estado: COMPLETADA en el alcance MAN-SEQ-M2-M4-001.


### Respaldos previos al cierre final
- `documentos/gestion/Auditoria_MAN-M2-PERIF-001.md`: `cd9ffd598fa650eaab997c1f7ad40938b28de35c`
- `documentos/gestion/Plan_MAN-M2-PERIF-002.md`: `6d64e1cdf8e855d8ac68a3cdfad30e874811e156`
- `documentos/gestion/Tareas_activas_5.md`: `facc9b92a842434391bcc34bd5651eb419848374`
- `documentos/gestion/checkpoint.md`: `83f741bd2631cf1d24f09dfae9585576b0b6e6a2`
- `documentos/gestion/CHANGESLOGS.md`: `21260ca1cb94ade0fb24a32b63e67cfc94f4c86b`
- `documentos/gestion/Registro_maestro_tareas_planes.md`: `338592eaf5d58577708c11bcd9f25d87ded62dbc`


## Ajuste tipográfico final M4 — 2026-12-09
- Se corrigió la separación entre «Importante:» y el texto de la nota de distribución. La indicación mantiene su sentido y el icono amarillo; no modifica el procedimiento.

## MAN-M2-GPS-PIN-003 — cobertura de la guía de conexión rápida GV300

- Alcance de esta revisión: módulo 2 únicamente. M4 y M7 se consultaron solo para verificar el destino de los procedimientos ya migrados; no se modificaron.
- Cotejo de fuente: `documentos/fuentes/manual/manual.html`, páginas 9–13 (§2 Modelos de GPS y sus funciones), páginas 41–42 (§2.3 Extensión de arnés), páginas 55–57 (§5.5 Botón de pánico) y desde página 83 (§6.10 Periféricos adicionales).
- Confirmado como contenido propio de M2: clasificación general de funciones GPS; descripción del botón SOS como función; asignación de entrada de pánico del pin 13; conexiones de audio y funciones de los pines GV300; modelos y capacidades de las unidades; extensión del arnés y sus cuatro puntos de referencia.
- Confirmado como contenido que no debe desarrollarse como procedimiento en M2: instalación/ubicaciones del pulsador (fuente §5.5, páginas 55–57), ubicada en M4 §4.3; desarrollo de antena, micrófono, parlante, buzzer y sensores (fuente §6.10, desde página 83), ubicado en M7 §7.6. La consulta de M4/M7 confirmó los encabezados y los contenidos en sus destinos; no se movió ni editó nada en esos módulos.
- Hallazgo: faltaba en M2 la guía de conexión rápida de la página 11: uso condicionado de las funciones nativas, entradas/salidas programables, aislamiento de conductores no utilizados y configuración adicional desde plataforma o comandos del fabricante.
- Implementación: se añadió el encabezado «Guía de conexión rápida» y los tres párrafos correspondientes dentro de M2 §2.2, junto a la explicación de la serie GV300 y antes de las figuras de pinout. No se modificó ni movió ninguna imagen.
- Respaldo exacto previo de `modulos/modulo2.html`: blob SHA `51e02ef1007dff263b30f9ac271c0d7e467f406d`. Implementación: commit `96baddfcbedc271cd5059104d00c4608f8cbfc87`, nuevo blob `b1700753737acd6194be587d07ee287169ef9aaa`.
- Evidencia visual previa al cambio: artefacto `qa-m2-peripherals-542`, 8 capturas (320, 360, 390, 430, 768, 850, 1024 y 1440 px); se inspeccionaron las capturas 390 y 1440 px. El informe registró PASS, 0 fallos, 16 imágenes cargadas por viewport, 0 errores de página/consola y 0 overflow. Esa evidencia es de la versión anterior al texto añadido.
- QA posterior al cambio: workflow run `48204610295` en ejecución al registrar este hallazgo; no declarar cierre hasta revisar el job focalizado M2 y las capturas nuevas.
- Imágenes ajenas a los temas de botón/periféricos: preservadas sin cambios. M2 no contiene referencias a las cinco imágenes del procedimiento del botón ni a las imágenes específicas de antena, micrófono, parlante o buzzer.
- Estado: contenido omitido incorporado; QA del commit nuevo pendiente.

### QA final MAN-M2-GPS-PIN-003 — 2026-12-09
- HTML5 conformance: PASS, run `48204610189`.
- QA Chromium focalizado M2: PASS, job `147965213456`, workflow `48204610295`; ocho anchos (320, 360, 390, 430, 768, 850, 1024 y 1440 px), cero fallos, 16/16 imágenes cargadas en cada viewport, cero errores de página/consola y cero overflow.
- El informe confirma que el bloque de extensión del arnés no contiene procedimiento de botón de pánico (`panicTextCount=0`). La comprobación estática adicional confirma que la guía de conexión rápida aparece una sola vez en §2.2.
- Se revisaron capturas nuevas de 390 px y 1440 px. La guía se lee en una columna en móvil y dentro del flujo de GV300 en escritorio; no desplaza ni duplica las figuras y no genera desbordamiento.
- Comparación contra el respaldo: el diff del commit `96baddfcbedc271cd5059104d00c4608f8cbfc87` contiene únicamente un encabezado y tres párrafos insertados en M2 §2.2. Las 16 referencias de imagen son idénticas antes/después.
- Estado: MAN-M2-GPS-PIN-003 COMPLETADA. El alcance de revisión del módulo 2 queda cerrado; no se realizaron cambios en otros módulos.

 
## Corrección de duplicaciones entre M2, M4 y M7 — 2026-12-09

- Criterio aclarado por el usuario: el orden y la ubicación del contenido deben reflejar la secuencia del PDF/HTML fuente. Se permite una mención funcional breve en M2, pero la explicación y el procedimiento completos se desarrollan una sola vez en el módulo fuente correspondiente.
- M2 conserva la clasificación general de funciones, la mención breve del botón SOS y el pinout del GPS que corresponde a §2 de la fuente. No desarrolla el procedimiento del botón ni las instrucciones de instalación de periféricos.
- M4 conserva el procedimiento completo del botón de pánico. Se retiró del resumen general del arnés la línea repetida «Pin 13 (Naranja): Conexión al botón de pánico»; el procedimiento explica la conexión en su apartado propio. La identificación de pin permanece en el pinout técnico de M2.
- M7 conserva las explicaciones y procedimientos de periféricos. En las secciones de micrófono y parlante se retiró la repetición de los números de pin y colores del arnés GPS; ahora se remite al pinout GV300 de M2. Se mantienen los datos propios del accesorio, sus conductores, preparación, ubicación, fijación y comprobaciones.
- No se eliminaron los procedimientos completos ni imágenes de botón/periféricos. No se cambiaron imágenes. Los cambios productivos afectan únicamente el texto redundante.
- Archivos modificados: `modulos/modulo4.html` (commit `34e34da1a9354cd9e57a770b2c3f2eedefbe95ad`) y `modulos/modulo7.html` (commit `ebc8c99b19ccf6b92ca460652594bea6a8b6401a`).
- Estado: corrección editorial aplicada; pendiente QA focalizado de M4/M7 y comprobación final de referencias cruzadas.


## MAN-M2-SOURCE-ORDER-003 — retirar contenido de otra sección fuente (2026-12-09)

- Criterio vigente del usuario: M2 debe conservar el contenido de su sección fuente, en el mismo orden y con la misma distribución de imágenes. Las explicaciones ampliadas solo se mantienen cuando desarrollan un tema que pertenece a esa sección; no se incorporan temas de etapas posteriores.
- La inspección del índice fuente y del HTML paginado ubica «Extensión de arnés» en la página 41, separada de la sección «Modelos de GPS y sus funciones» que corresponde a M2 (páginas 9–13; el capítulo siguiente inicia en la página 14). Por tanto, el acordeón «2.3. Extensión del arnés» no pertenece a M2.
- IMPLEMENTADO: retirado de `modulos/modulo2.html` el acordeón completo de extensión del arnés (2.997 caracteres), incluida su figura `m4_puntos_conexion_arnes.jpg`; no se elimina el contenido fuente del repositorio ni se modifica su destino en otro módulo en este cambio.
- Respaldo temporal exacto previo: `documentos/gestion/.tmp-backup-modulo2-source-fidelity.html`, creado desde blob `b1700753737acd6194be587d07ee287169ef9aaa`. Commit de respaldo: `9c478e677cf745921c950d24a2eab8d48d955d9e`.
- Implementación: commit `9e398e8b487c8f3354448db1d595863a84acfedd`; nuevo blob HTML `3f0dc114bcca70edb03c0d0abe7a51d66312cb5e`.
- Pendiente: identificar el módulo de destino correcto de la extensión del arnés; cotejar el resto de M2, incluidos párrafos, tablas, imágenes y su posición, contra páginas 9–13 y Word Parte I; validar render móvil/escritorio. M2 permanece ABIERTO.
- Limitación de esta pasada: el PDF binario está disponible en el repositorio y su SHA fue verificado, pero no se logró abrir/renderizar el binario directamente en esta sesión; se utilizó el HTML paginado derivado del PDF y los registros de inspección visual previos. No se declara una nueva comparación visual del PDF.


## Implementación complementaria — reubicación de extensión del arnés en M4 (2026-12-09)
- Se identificó que el destino temático del apartado fuente «Extensión de arnés» (p.41) es M4 «Arnés y conexiones», no M2 «Modelos de GPS y sus funciones».
- IMPLEMENTADO en `modulos/modulo4.html`: se integró el contenido completo de extensión del arnés dentro de 4.1 Ensamble del arnés, antes de «Selección de cables y terminales». Se conservaron los cuatro puntos de conexión, los dos párrafos de planificación y la figura original `m4_puntos_conexion_arnes.jpg` con su texto alternativo y pie.
- El bloque se presenta como subsección «Extensión del arnés», sin conservar la numeración 2.3 de la fuente, que no corresponde a la jerarquía del módulo web.
- Respaldo temporal exacto previo M4: `documentos/gestion/.tmp-backup-modulo4-extension.html`, blob `65405916faf80b1d12ad9fe7282eddf96c2c4a55`; commit de respaldo `a059ce50f132c8154e71eb3cd77a666b34f530a0`.
- Commit de implementación M4: `0d4725259978ce0273cbc91742a4274869ee01f6`; nuevo blob `646cc2b86bdc7e4d092c6e0e72bceca7c4c06e55`.
- Pendiente: revisar visualmente la figura en el nuevo contexto, verificar que no exista otra copia del contenido/imagen en M1–M7 y ejecutar QA focalizado de M4. M2 permanece abierto por el cotejo restante de páginas 9–13.


## MAN-M2-SOURCE-ORDER-003 — inicio del módulo alineado con la sección fuente (2026-12-09)
- La sección fuente M2 comienza con «Modelos de GPS y sus funciones» y su subsección «1. Clasificación y capacidades»; no comienza con una introducción técnica general independiente.
- IMPLEMENTADO en `modulos/modulo2.html`: se retiró el acordeón genérico «2.1. Introducción Técnica» (1.298 caracteres) y se renombró el acordeón principal restante como «2.1. Modelos de GPS y sus funciones». La explicación de arquitectura general ya está cubierta en M1; no se eliminó contenido propio de la sección de modelos GPS.
- Commit: `809bbd092518cd2e43eb2f1ced74d2244dfa4343`; blob HTML `fa87a1177d7743bdee03cd63ebba2a59045488f8`.
- Pendiente: QA Chromium de M2 y continuar cotejo completo de texto/figuras páginas 9–13. M2 permanece abierto.


## Incidencia operativa de rama — respaldo temporal (2026-12-09)
- Durante la preparación de un respaldo temporal del test M4 se omitió el parámetro de rama en la operación de creación; GitHub aplicó esa creación al branch predeterminado. El archivo temporal fue eliminado inmediatamente y el commit de eliminación es `ee0c0e020d1e3a4ab9f646ef52d5cfb24b076b6c`.
- No se modificaron archivos productivos de M4/M2 en esa operación; el contenido temporal fue una copia del script QA. Sin embargo, la creación y eliminación generaron commits en el branch predeterminado, por lo que no se afirma que `main` haya permanecido sin cambios en su historial. No se intentará reescribir ni forzar la rama protegida.
- Prevención: todas las operaciones posteriores deben incluir explícitamente `branch: redesign/manual-ux-2026-11-30`, incluidas copias temporales y documentación.


## Ajuste de pruebas M2/M4 tras reubicar extensión del arnés (2026-12-09)
- `scripts/qa/m2-peripherals.cjs`: actualizados conteo esperado de imágenes/acordeones y aserciones para confirmar que M2 no contiene extensión del arnés; ahora comprueba inicio con «2.1. Modelos de GPS y sus funciones».
- `scripts/qa/m4-visual-layout.cjs`: actualizado conteo esperado de imágenes y se valida que la figura `m4_puntos_conexion_arnes.jpg` aparezca una sola vez en M4 junto al bloque de extensión.
- Las primeras ejecuciones posteriores al cambio fallaron porque los scripts todavía exigían el bloque en M2 y su ausencia en M4. Los tests fueron actualizados; nueva ejecución run `48206987637` (QA visual responsive, run 552) en cola al registrar esta nota.
- No se relajaron los controles de carga, proporción, overflow, accesibilidad ni errores de consola.


## MAN-M2-SOURCE-ORDER-003 — numeración de subsecciones (2026-12-09)
- Se alineó la jerarquía visible con el índice fuente: «1.1. Protocolo ante unidades obsoletas», «2.2. Guía de conexión rápida» y «2.3. Pines que se utilizan comúnmente».
- La subsección 2.3 se añadió antes de la lista de asignaciones de pines GV300; no se modificaron los datos de conexión ni las imágenes.
- Commit: `b54f9e82272a1bb519518fe640661c7ece7506e3`.
- Pendiente: revisar secuencia exacta y capturas tras el cambio; M2 sigue abierto.


## MAN-M2-SOURCE-ORDER-003 — distribución vertical de modelos actuales (2026-12-09)
- La revisión de la página fuente 10 confirma que GV300W/GV310LAU/GV58LAU se presentan arriba y GV75W debajo. La distribución horizontal aplicada anteriormente no coincide con esa composición y queda reemplazada por el criterio más reciente del usuario: conservar la distribución fuente.
- IMPLEMENTADO en `assets/css/style.css`: `.m2-models-overview--compact` pasa a una sola columna en escritorio y móvil; la figura GV75W queda debajo de la composición de los tres modelos, sin cambiar archivos de imagen ni proporciones.
- Commit: `27754d132ba88437f26f49761aee68712a755d52`.
- Pendiente: revisar capturas renderizadas 390/1440 px y verificar que la figura vertical no produzca overflow ni pérdida de proporción.


## QA focalizado M2/M4 — resultado intermedio (2026-12-09)
- M2: run `48206987637`, job `Chromium · QA focalizado de periféricos M2`: PASS en 8 viewports, 0 incidencias, con M2 ya sin extensión de arnés y con el inicio de sección alineado.
- M4: run `48206938767`, job `Chromium · auditoría visual M4`: PASS en 7 viewports, 0 incidencias; incluye el bloque de extensión y la figura única en M4.
- Estos resultados anteceden al ajuste final de distribución vertical de los modelos en M2 (página fuente 10). La nueva ejecución run `48207359726` (555) debe confirmar ese cambio y la aserción geométrica añadida; no se cierra M2 antes de su resultado y revisión visual.
