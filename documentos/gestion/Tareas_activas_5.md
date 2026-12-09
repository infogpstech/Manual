# Tareas activas — continuación 5

## MAN-SEQ-M2-M4-001 — restablecer secuencia fuente de extensión, botón y periféricos

- Fase: implementación correctiva y QA visual.
- Estado: IMPLEMENTACIÓN APLICADA; QA Chromium responsive y revisión de capturas pendientes.
- Rama: `redesign/manual-ux-2026-11-30`; `main` protegida e intacta.
- Requisitos: reflejar el orden real del PDF/Word, conservar explicaciones web más extensas, ubicar cada procedimiento completo una sola vez y preservar las imágenes asociadas.
- Evidencia fuente: `manual.html`, PDF p.41–42 (§2.3 Extensión de arnés), p.55–57 (§5.5 Botón de pánico) y p.83 en adelante (§6.10 Periféricos adicionales).
- Implementación: M2 §2.3 recupera extensión del arnés con cuatro puntos y figura; M4 §4.3 incorpora el botón de pánico; M4 §4.4 reúne antena, micrófono, parlante, buzzer y sensores; M4 §4.5 contiene calidad y entrega.
- Duplicaciones corregidas: la figura/lista de puntos del arnés aparece una vez; los procedimientos completos de botón y periféricos se retiraron de M2 después de trasladarlos a M4. M6 conserva la referencia distinta para localizar el GPS durante desmontaje.
- QA actualizado: `scripts/qa/m2-peripherals.cjs` (8 viewports) y `scripts/qa/m4-visual-layout.cjs` (7 viewports). Ejecución Chromium pendiente.


### MAN-SEQ-M2-M4-001 — avance de QA (2026-12-09)
- M4: QA Chromium PASS en 7 anchos (320–1440 px), 0 incidencias. Se verificaron 46 imágenes, orden de secciones, integridad del procedimiento de botón de pánico y periféricos, ausencia de duplicación de la figura de puntos de conexión y overflow.
- M2: el primer QA Chromium recorrió 8 anchos y confirmó estructura, contenido de extensión del arnés, grupos de modelos y ausencia de overflow. Falló únicamente por una aserción que rechazaba `alt=""` en iconos decorativos; no corresponde a imágenes sin atributo ni a recursos rotos.
- Test corregido para aceptar texto alternativo vacío solo cuando el atributo está presente. Pendiente repetir QA M2 y revisar capturas; tarea permanece abierta.


### MAN-SEQ-M2-M4-001 — corrección de secuencia fuente y ubicación M7 (2026-12-09)
- La comparación de páginas fuente 55–57 y 83 confirma que §5.5 botón de pánico va después de terminales remachables, mientras §6.10 periféricos aparece después del capítulo de identificación de cables. Por correspondencia temática y secuencial, los periféricos se trasladan al cierre de M7 (7.6), no se dejan en M4.
- M4 conserva botón de pánico en 4.3 y calidad/entrega se renumera a 4.4.
- M7 recibe íntegro el bloque de periféricos: 16 imágenes y explicaciones ampliadas preservadas.
- QA M4 y nuevo QA M7 actualizados; pruebas Chromium y revisión de capturas pendientes. No cerrar hasta PASS y revisión visual.


### MAN-SEQ-M2-M4-001 — resultados del primer QA tras mover periféricos a M7 (2026-12-09)
- M2 Chromium PASS en 8 viewports.
- M4 Chromium PASS en 7 viewports, con botón de pánico presente y periféricos completos ausentes.
- M7 completó capturas en 8 anchos sin overflow ni errores JS de página; la validación del nuevo script falló por una variable esperada no declarada en el test. Se corrigió el harness; pendiente repetir QA M7.


### MAN-SEQ-M2-M4-001 — aviso externo en QA M7 (2026-12-09)
- En los 8 viewports se validaron encabezados, secuencia de 16 imágenes, texto ampliado, carga, proporciones y ausencia de overflow.
- El único FAIL fue un mensaje de política del iframe YouTube (`compute-pressure`). Se modificó el test para identificar y registrar ese aviso como externo solo cuando el origen sea YouTube; no se ignoran otros errores.
- Pendiente nueva ejecución y revisión final de capturas.

### MAN-SEQ-M2-M4-001 — estado actual de implementación (2026-12-09)

- Rama: `redesign/manual-ux-2026-11-30`; `main` no modificada.
- M2 §2.3: extensión del arnés con los cuatro puntos desarrollados según p.41–42 y la figura original.
- M4 §4.1: retirado el resumen duplicado de extensión; la nota de distribución se presenta como Importante con el icono amarillo.
- M4 §4.3: botón de pánico después de terminales, con sus cinco imágenes agrupadas junto al procedimiento.
- M4 §4.4: calidad y protocolo de entrega.
- M7 §7.6: periféricos completos después de la identificación de cables/señales (7.1–7.5); se conservan las explicaciones ampliadas y las 16 imágenes del bloque.
- QA M2 previo PASS en 8 viewports; M4/M7 deben repetir después del commit `8f5c87243118ae0b8e6b1872f2ebd313796881ea`. Workflow de QA responsive run `48201387232` en cola.
- Estado: implementación aplicada; no cerrar hasta PASS de M2/M4/M7 y revisión de capturas 390/1440 px.


### MAN-SEQ-M2-M4-001 — navegación del nuevo 7.6 (2026-12-09)
- El índice y el runtime detectaron correctamente 6 acordeones en M7, con IDs únicos y relaciones ARIA correctas; el único fallo era la expectativa anterior de 5.
- Se actualizó `scripts/qa/navigation-manual.cjs` para esperar 6. Pendiente repetir navegación y teclado.


### Cierre de implementación y QA visual (2026-12-09)

- Correspondencia final: M2 §2.3 extensión del arnés; M4 §4.3 botón de pánico; M7 §7.6 periféricos después de la identificación de cables/señales; M4 §4.4 calidad y entrega.
- Se conservaron las explicaciones ampliadas de antena, micrófono, parlante, buzzer y sensores, además de las 16 imágenes del bloque de periféricos. Los procedimientos completos de botón y periféricos no se duplican en M2.
- Composición visual: las galerías muestran una columna en móvil y dos columnas en escritorio; figuras impares quedan centradas. Se limpiaron pies de imagen y textos que mencionaban la fuente editorialmente.
- Revisión visual de capturas completada en M2, M4 y M7 para 390 px y 1440 px. Se comprobó orden de lectura, ubicación de figuras, proporciones, alineación y presentación responsive.
- QA focalizado: M2 PASS, 8 viewports, 0 incidencias (run 48202370441, job 147957667000); M4 PASS, 7 viewports, 0 incidencias (job 147957666903); M7 PASS, 8 viewports, 0 incidencias (job 147957666843).
- Conformidad: CSS PASS (run 48202370403); HTML5 PASS (run 48202370477).
- La suite global responsive run 48202370441 seguía en ejecución al registrar este cierre; no se utiliza como sustituto de los QA focalizados ya aprobados.
- Estado: COMPLETADA en el alcance MAN-SEQ-M2-M4-001.


### Ajuste editorial final M4 (2026-12-09)
- Se corrigió el espacio después del rótulo «Importante:» en la nota de distribución; sin cambios en el procedimiento.

## MAN-M2-GPS-PIN-003 — completar guía de conexión rápida GV300

- Fase: corrección documental focalizada y QA responsive.
- Estado: IMPLEMENTACIÓN APLICADA; QA posterior al cambio pendiente.
- Alcance: únicamente `modulos/modulo2.html`; no modificar M4, M7 ni imágenes no relacionadas.
- Requisitos: conservar en M2 la clasificación funcional y la identificación de señales/pines que pertenecen a los modelos GPS; mantener los procedimientos completos del botón en M4 §4.3 y los periféricos adicionales en M7 §7.6; incorporar la información omitida de la página 11 sobre entradas/salidas programables, aislamiento de conductores no utilizados y configuración desde plataforma/comandos del fabricante.
- Fuente: `documentos/fuentes/manual/manual.html`, página 11, dentro de §2 Modelos de GPS y sus funciones.
- Implementación: agregado «Guía de conexión rápida» dentro de M2 §2.2, antes de las figuras del pinout GV300. No se movieron ni alteraron imágenes.
- Respaldo de HTML: blob SHA `51e02ef1007dff263b30f9ac271c0d7e467f406d`.
- Commit de implementación: `96baddfcbedc271cd5059104d00c4608f8cbfc87`.
- QA previo: artefacto `qa-m2-peripherals-542`, PASS en ocho anchos; no sustituye el QA del texto recién incorporado.
- QA posterior: workflow `48204610295` en ejecución; revisar resultado M2, capturas 390/1440 px, orden de lectura y overflow.
- Criterio de cierre: texto de página 11 presente una sola vez, sin duplicar el procedimiento del botón ni el bloque de periféricos; imágenes M2 intactas; QA focalizado PASS.

### Resultado final MAN-M2-GPS-PIN-003
- HTML5 PASS (run `48204610189`).
- QA Chromium focalizado M2 PASS (run `48204610295`, job `147965213456`) en ocho viewports; 16/16 imágenes cargadas por viewport; cero overflow, errores de página o errores de consola.
- Capturas 390/1440 px revisadas; texto nuevo en secuencia y sin cambios en las imágenes.
- Diff comparado contra el respaldo: solo un encabezado y tres párrafos agregados en M2 §2.2.
- Estado: COMPLETADA.

 
### Corrección de contenido duplicado M2/M4/M7 — 2026-12-09

- [x] M2: conservar solo la mención funcional del botón SOS y el pinout del equipo correspondiente a la sección fuente; no trasladar a M2 el procedimiento de instalación.
- [x] M4: mantener el procedimiento completo del botón de pánico y retirar la línea repetida de Pin 13 del resumen general del arnés.
- [x] M7: mantener los procedimientos completos de periféricos y reemplazar la repetición de pines/colores del arnés GPS en micrófono y parlante por una referencia al pinout de M2.
- [x] Preservar imágenes y explicaciones específicas de los accesorios.
- [ ] Ejecutar QA focalizado de M4 y M7, revisar orden y comprobar que las referencias cruzadas funcionan.
- Estado: corrección de contenido aplicada; QA pendiente.


## MAN-M2-SOURCE-ORDER-003 — fidelidad de M2 a la sección fuente
- Fase: implementación correctiva y cotejo completo.
- Estado: EN CURSO; no cerrar M2.
- Requisito: mantener el contenido y el orden de la sección fuente de M2 (páginas 9–13), con las imágenes en su posición correspondiente. Conservar ampliaciones solo si pertenecen al mismo tema; retirar contenido de secciones posteriores.
- Implementado: retirado de M2 el acordeón «2.3. Extensión del arnés», ubicado en la fuente en la página 41 y fuera de la sección fuente de M2.
- Commit: `9e398e8b487c8f3354448db1d595863a84acfedd`; respaldo temporal previo blob `b1700753737acd6194be587d07ee287169ef9aaa`.
- Pendiente: ubicar el contenido de extensión del arnés en su módulo correcto; cotejar cada bloque de texto, tabla, figura y secuencia de imágenes de M2 con PDF/HTML y Word Parte I; corregir discrepancias y revisar render móvil/escritorio.


### MAN-M2-SOURCE-ORDER-003 — reubicación del bloque de extensión
- Implementado: el contenido de «Extensión del arnés» se trasladó desde M2 a M4 §4.1 «Ensamble del arnés», antes de «Selección de cables y terminales».
- Se conservaron íntegros los cuatro puntos de conexión, la explicación de longitud/recorrido y la figura `m4_puntos_conexion_arnes.jpg`.
- Commit M4: `0d4725259978ce0273cbc91742a4274869ee01f6`.
- QA visual M4 y búsqueda de duplicados entre módulos pendientes. M2 sigue abierto para cotejo integral de su sección fuente.


### MAN-M2-SOURCE-ORDER-003 — inicio y jerarquía del contenido
- Implementado: eliminado el acordeón introductorio genérico de M2 y renombrado el acordeón principal como «2.1. Modelos de GPS y sus funciones», en correspondencia con la sección fuente. La explicación general de arquitectura permanece en M1.
- Commit: `809bbd092518cd2e43eb2f1ced74d2244dfa4343`.
- Pendiente: cotejo del resto de los bloques e imágenes de páginas 9–13 y QA renderizado.


## Ajuste de pruebas M2/M4 tras reubicar extensión del arnés (2026-12-09)
- `scripts/qa/m2-peripherals.cjs`: actualizados conteo esperado de imágenes/acordeones y aserciones para confirmar que M2 no contiene extensión del arnés; ahora comprueba inicio con «2.1. Modelos de GPS y sus funciones».
- `scripts/qa/m4-visual-layout.cjs`: actualizado conteo esperado de imágenes y se valida que la figura `m4_puntos_conexion_arnes.jpg` aparezca una sola vez en M4 junto al bloque de extensión.
- Las primeras ejecuciones posteriores al cambio fallaron porque los scripts todavía exigían el bloque en M2 y su ausencia en M4. Los tests fueron actualizados; nueva ejecución run `48206987637` (QA visual responsive, run 552) en cola al registrar esta nota.
- No se relajaron los controles de carga, proporción, overflow, accesibilidad ni errores de consola.


### MAN-M2-SOURCE-ORDER-003 — numeración de la sección GPS
- Implementado: normalizadas las subsecciones 1.1, 2.2 y 2.3 conforme al índice fuente; «Pines que se utilizan comúnmente» antecede a la lista de pines GV300.
- Commit: `b54f9e82272a1bb519518fe640661c7ece7506e3`.
- QA y cotejo visual final pendientes.


### MAN-M2-SOURCE-ORDER-003 — orden de imágenes página fuente 10
- Corregido: grupo GV300W/GV310LAU/GV58LAU arriba y GV75W debajo, en una sola columna para escritorio y móvil, conforme a la distribución de la fuente.
- CSS commit: `27754d132ba88437f26f49761aee68712a755d52`.
- Pendiente inspección visual renderizada y QA posterior.


## QA focalizado M2/M4 — resultado intermedio (2026-12-09)
- M2: run `48206987637`, job `Chromium · QA focalizado de periféricos M2`: PASS en 8 viewports, 0 incidencias, con M2 ya sin extensión de arnés y con el inicio de sección alineado.
- M4: run `48206938767`, job `Chromium · auditoría visual M4`: PASS en 7 viewports, 0 incidencias; incluye el bloque de extensión y la figura única en M4.
- Estos resultados anteceden al ajuste final de distribución vertical de los modelos en M2 (página fuente 10). La nueva ejecución run `48207359726` (555) debe confirmar ese cambio y la aserción geométrica añadida; no se cierra M2 antes de su resultado y revisión visual.


## MAN-M4-VISUAL-002 — fidelidad visual de imágenes y secuencia (2026-12-09)
- Fase: auditoría comparativa e implementación correctiva.
- Estado: PARCIAL — correcciones de orden y título aplicadas; recurso de página 51 y QA renderizado pendientes.
- Alcance exclusivo: `modulos/modulo4.html`; fuente visual `documentos/fuentes/manual/manual.html` y páginas `manual037.png`, `manual040.png`–`manual052.png`.
- Requisitos: ordenar la advertencia de distribución antes de extensión; colocar la figura de tendido antes de calibres; ubicar empalmes escalonados junto a calibres; conservar la nota de calibre 22 con triángulo amarillo; reordenar figuras de empalmes tipo T y encintado según fuente; ajustar el título 4.4.5 a «Higiene y limpieza».
- Herramientas: M4 conserva higiene, organización y recogida de herramientas porque la fuente lo exige. La selección y uso de herramientas corresponde a M5 (5.1 y 5.4); no duplicar instrucciones de uso en M4.
- Hallazgo pendiente: secuencia de tres fotografías y foto final de encintado de la página 51 sin recurso inequívoco localizado. No sustituir ni recrear; buscar el medio original antes de cerrar.
- Respaldo exacto del HTML previo: blob `646cc2b86bdc7e4d092c6e0e72bceca7c4c06e55`; HEAD de inicio `98ddacc551f09a8e92b75ee6ad734085481332ee`.
- Auditoría: `Auditoria_imagenes_M4_MAN-IMG-M4-001.md`, sección MAN-M4-VISUAL-002. Plan: `Plan_MAN-M4-VISUAL-002.md`.

- Implementación HTML aplicada: advertencia de distribución antes de extensión; figura de tendido antes de calibres; empalmes escalonados junto al bloque de calibres; advertencia de calibre 22 con triángulo amarillo; secuencias de páginas 49–50 reordenadas; conexiones GV300 adelantadas; título 4.4.5 corregido.
- Respaldo exacto del HTML inmediatamente anterior a la implementación: blob `646cc2b86bdc7e4d092c6e0e72bceca7c4c06e55`.
- No se tocaron CSS, JS, controles, panel lateral ni otros módulos.


### QA Chromium M4 — ejecución 48311976262 (2026-12-09)

- HTTP 200 en los siete viewports; cero imágenes rotas, cero alt ausentes, sin errores JS/consola reportados.
- El único fallo del informe fue la aserción obsoleta EXPECTED_IMAGE_COUNT=32: la implementación añadió el triángulo amarillo de la advertencia de calibre, elevando el total a 33. No se detectaron otras incidencias en el informe.
- La captura de escritorio mostró que image-layout.js agrupaba en una fila las figuras de calibres/empalmes escalonados y las tres fotos de encintado. Se establece data-image-layout="static" en esas cinco figuras para conservar la distribución vertical/secuencial de la fuente.
- Se actualiza el test focalizado para esperar 33 imágenes y validar explícitamente orden de páginas 42–50, ubicación del bloque GV300/advertencia y disposición estática.
- Resultado de esta ejecución: FAIL por expectativa de conteo desactualizada. Re-test pendiente.
- Respaldo del HTML: blob deae01b8aa70acb92b86186d3003e64b535300f4; respaldo del test: blob 27963484f2764f66695edf0e6e222bbd21f1695b.


## MAN-M4-SOURCE-FIDELITY-003 — checklist de higiene y herramientas (2026-12-09)
- Corregir el encabezado del bloque 5 del checklist post-instalación a «Higiene y limpieza», coherente con el apartado 4.4 de la fuente.
- Mantener el punto de recogida de herramientas y materiales como verificación de limpieza; no trasladar el procedimiento de uso de herramientas desde M5.
- Conservar estructura y controles. QA estático y responsive pendiente.


## MAN-M4-CONTENT-ORDER-004 — ordenar contenido y herramientas por procedimiento (2026-12-09)
- Fase: auditoría e implementación correctiva.
- Estado: EN IMPLEMENTACIÓN.
- Alcance exclusivo: `modulos/modulo4.html`.
- Requisito: ordenar los bloques de identificación de voltaje/relé y tipos de cables/circuitos sensibles conforme a la secuencia fuente de las páginas 32–36, antes del ensamble de la página 40.
- Requisito: ubicar la referencia de uso del probador de línea dentro del procedimiento de identificación de voltaje, como referencia complementaria; mantener el multímetro para confirmar el voltaje y conservar la prohibición de usar el probador en coaxial/fibra.
- Requisito: separar la advertencia de batería de la advertencia sobre airbags/sensores y mantener cada una junto a su contexto.
- Requisito: conservar el orden de imágenes corregido en MAN-M4-VISUAL-002; no reemplazar ni recrear la secuencia de p. 51 sin localizar el recurso original.
- Restricciones: no modificar CSS, JavaScript, otros módulos, botones, acordeones ni panel lateral.
- Auditoría: `Auditoria_MAN-M4-CONTENT-ORDER-004.md`. Plan: `Plan_MAN-M4-CONTENT-ORDER-004.md`.
- Respaldo previo: blob `de65747b6334a4585d38b3d936344957140cc891`; HEAD de inicio `dd781c19df8c40d09aab257d8a27c42f1608d71a`.
- Próximo paso: implementar los movimientos, comparar el diff y verificar estructura/orden de contenido.


### Cierre MAN-M4-CONTENT-ORDER-004 — 2026-12-09
- Estado: COMPLETADA en el alcance de reorganización del contenido.
- Implementación: el procedimiento completo de higiene y limpieza se trasladó desde el bloque final de 4.4 a la secuencia inicial de 4.1, después de la identificación de cables especiales y antes del ensamble, conforme a la página 37 de la fuente.
- Secuencia verificada: voltaje/relé → cables especiales/circuitos sensibles → higiene y limpieza → ensamble → extensión → distribución/tendido → selección de cables y terminales.
- El checklist post-instalación conserva su bloque resumido de higiene y limpieza; no se duplicó el procedimiento.
- Se preservaron cuatro acordeones, botones, panel lateral, IDs, imágenes y estilos.
- Respaldo previo: blob `895e83199e2fcf39d85b81f97ff8a067dfa49e5c`; HEAD previo `4bb69513d0a95ade830f73e43e786e6d2b6bf8c7`.
- QA estático PASS; captura renderizada nueva no ejecutada. El recurso de página 51 sigue como pendiente independiente de MAN-M4-VISUAL-002.
