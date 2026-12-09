

### Resultado MAN-UX-RECEPTION-IMG-009C — image14/image15
- **Estado:** integración estática completada; QA visual desplegado pendiente.
- **image14:** procedimiento de recepción del vehículo; insertada después del texto de M3 §4.
- **image15:** identificación de vehículo (marca, modelo, color, año, placa y VIN); insertada bajo «I. Confirmación de Identidad» en M3 §6.
- **Assets nuevos:** m3_procedimiento_recepcion_vehiculo.webp y m3_identificacion_vehiculo.webp, optimizados a WebP.
- **Restricción:** los assets existentes _14/_15 son collages de controles interiores y se conservan; no se reemplazan por similitud de número.
- **Pruebas:** hashes fuente, formato/tamaño, comparación inversa HTML/CSS, IDs únicos, alt text, referencias únicas y recursos previos preservados.
- **Pendiente:** QA responsive real, teclado/navegador y continuar con los medios restantes de Parte II.
# Tareas activas — continuación 3

Fecha de actualización: 2026-12-08.
Rama: `redesign/manual-ux-2026-11-30`.
Checkpoint: `MAN-IMPL-M1-M12-002`.

Esta continuación contiene los registros posteriores a MAN-M1-SOURCE-001 y MAN-M6-VISUAL-002. Se conserva el historial anterior en `Tareas_activas.md` y `Tareas_activas_2.md`.

## MAN-M3-VIS-005 — recuperar fotografías independientes de recepción

- Estado: IMPLEMENTADO; revisión visual renderizada pendiente.
- Fuente: `documentos/fuentes/manual/manual.html`, página renderizada 23 y `manual023.png`.
- Hallazgo: la fuente presenta dos fotografías separadas, una para el saludo y otra para la entrega de llaves. La web las había sustituido por una infografía de cuatro pasos que incorporaba pasos adicionales no presentes en la página fuente.
- Solución: se retiró la referencia a la infografía del módulo, sin borrar el archivo de recursos; se recuperaron las dos fotografías originales mediante dos recortes SVG independientes con viewBox sobre `manual023.png`. Solo se muestran las regiones de las fotografías, no la página completa.
- Texto: se dejó el protocolo en dos pasos fuente: saludo y presentación; solicitud de llaves. Se retiraron «Explicación del Proceso», «Solicitud de Acompañamiento» y la solicitud documental duplicada, ya cubierta en la sección siguiente.
- Responsive: figuras flotantes a la izquierda en escritorio; apiladas hasta 850 px en móvil.
- Commits: HTML `93201e0b078f20527d7f69f38d84ac078b19ef91`; CSS `c4cd2a860d40a3814eef9276d5ba5083796aa22e`.
- Respaldos: HTML `3897cdd3ff115da11b9343a89ae71e08dbb43532`; CSS `34ca1bb9eef1cad741b944e7fbd5fe8fe7aae164`.
- Revisión estática: dos SVG, dos referencias a la página fuente, 54 li balanceados y 64 div balanceados.
- Pendiente: confirmar visualmente los límites de recorte y el flujo en el render web; el probador de línea (VIS-009) sigue abierto por decisión técnica.

## MAN-M10-GLOSSARY-001 — retirar glosario duplicado de M10

- Estado: COMPLETADO.
- Hallazgo: M10 repetía 19 términos de glosario, mientras que el glosario fuente está en M1. Los 14 términos originales, incluida «Pruebas de Plataforma», están presentes en M1.
- Solución: se retiró el acordeón 10.4 completo de M10; se conservaron los tres apartados de fabricantes. No se eliminaron términos del glosario de M1.
- Commit: `7fa73d98fc333d155f296b3704acb4fa1fe92aae`.
- Respaldo: `2bc6680574dc878af4beffc4f1864d78f3f9c341`.
- Verificación: 3 acordeones, 3 paneles y 9 div abiertos/cerrados. La trazabilidad de los apartados de fabricantes permanece abierta en MAN-M10-SOURCE-001.

## MAN-M12-IMG-001 / MAN-M12-IMG-002 — alts descriptivos

- Estado: COMPLETADO.
- Se inspeccionaron 18 recursos gráficos y se actualizaron sus descripciones alternativas para describir lo que muestran, no el título del apartado ni el procedimiento completo.
- Se individualizaron los alt repetidos de los pasos 5 y 7. El logotipo conserva alt breve y propio.
- Commit: `8b9a0288e5332da11c6daa9f2929ba06dbf64a62`.
- Respaldo: `f8cf0886b59e3bf969e145576e80bf36fbb1421e`.
- Verificación: 29 etiquetas img (28 originales más el icono de advertencia), 29 alt; cero alt genéricos de los patrones revisados, cero duplicados no vacíos, 57 div abiertos/cerrados.

## MAN-M12-DIAGRAM-001 — diagrama rotulado JC450 dentro de guía JC371

- Estado: CERRADO CON FUENTE OEM.
- La guía JC371 incluye la imagen 8 rotulada «Referencia de iconos para JC450». La web conserva el diagrama y la advertencia de verificar arnés/variante; no conectar únicamente por color.

## MAN-M12-VISUAL-002 — figura de limpiaparabrisas junto a ubicación de cámara

- Estado: COMPLETADO.
- La guía OEM confirma que `dashcam_9c5d15ec16c5277e.webp` corresponde a la imagen 20 y que acompaña la indicación sobre parabrisas/limpiaparabrisas de vehículos grandes. El alt describe el contenido real y la ubicación web coincide con la fuente.

## MAN-M12-PRIVACY-001 — datos visibles en formulario de orden de trabajo

- Estado: PARCIAL — vista web enmascarada; archivo original aún accesible en assets.
- El SVG oculta identidad, teléfonos, dirección, ciudad, datos del vehículo, seriales y SIM/IMEI; conserva etiquetas y campos. El original `dashcam_82ecc4246868fd65.webp` permanece intacto por preservación, por lo que la ruta directa sigue exponiendo los valores.
- Cierre requerido: reemplazar/retirar el recurso público mediante una vía binaria segura o confirmar documentalmente que los datos son ficticios. Bloqueo: BLK-018.

## MAN-M7-VISUAL-001 — cotejo de fotografías Ford

- Estado: ABIERTO.
- Fuente p.45: se verificó visualmente la secuencia GV58LAU conjunto → lateral → inferior; coincide con la corrección implementada.
- Pendiente: comparar PNG (1068×1658) y WebP (755×947). Se recuperó el PNG completo como base64 (5.48 MB), pero el visor rechaza el data URI por límite RPC y no hay materialización local; no se pudo inspeccionar. No modificar ni sustituir.
- Continuación: usar una vía de extracción/inspección que conserve el PNG completo; no sustituirlo por el WebP sin comparar su contenido.

## MAN-M3-VIS-009 — probador de línea

- Estado: COMPLETADO.
- PDF p.34 y Word Parte III confirman que una luz más tenue podría indicar menor voltaje y una más intensa mayor voltaje. Se corrigió la prohibición absoluta, se conservó el multímetro como verificación y se recuperaron las dos fotos fuente mediante SVG recortados de `manual034.png`.
- Commits: HTML `896eef681d7eb57bce037af85e8b7c3d8c945c2a`; CSS `c175b59325192a674cf1c9d27d1147dd5caaa003`.

## MAN-IMPL-M1-M12-002 — estado tras esta continuación

- M1: cotejo fuente completo, sin cambio productivo.
- M2: Partes VI/VII verificadas; ubicaciones e imágenes coinciden con fuente, advertencia de airbags conservada. Tarea cerrada.
- M3: VIS-005 y VIS-009 implementados; QA renderizado de recortes y responsive pendiente.
- M4–M5: correcciones previas completadas.
- M6: composición implementada; QA renderizado pendiente.
- M7: orden GV58LAU corregido; comparación Ford pendiente.
- M8–M9: correcciones previas completadas.
- M10: glosario duplicado retirado; fabricantes pendientes de trazabilidad.
- M11: fuente ST-907 encontrada y pinout corregido; foto frontal/posterior fuente pendiente de incorporar.
- M12: fuente OEM JC371 cotejada; alts completados; advertencia JC450 conservada; figura de limpiaparabrisas confirmada; vista web del formulario enmascarada, archivo original aún expuesto.


## MAN-M11-SOURCE-001 — fuente OEM ST-907

- Estado: COMPLETADO.
- Fuentes consultadas: `GPS Tracker ST.pdf.txt` y `GPS Tracker ST.docx.txt`, recuperadas del paquete de trazabilidad de fuentes.
- Coincidencias web/fuente: uso exclusivo en vehículos financiados por CrediQ; complemento de GV58LAU/GV310LAU; alimentación +12 V y GND desde puntos distintos; ubicación oculta y separada; prefijo R2 para IMEI y SIM; prueba con Monitoreo limitada a ubicación.
- Discrepancia corregida en M11: el pin 85 (negro, GND) es el único indicado como no utilizado. Los pines 30 (verde) y 87a (azul) se identifican por color, pero la fuente no especifica su función. Se corrigió la tabla y se retiró del HTML el diagrama web que asignaba incorrectamente «no se utiliza» a 30/87a. El archivo gráfico se conserva en assets.
- Commit de trazabilidad de código: `862825e693a95e9bb1eacc6d380212f6c3bb0d39`.

## MAN-M11-PINOUT-001 — corrección de asignación ST-907

- Estado: COMPLETADO.
- Tabla corregida según la fuente OEM: 86 rojo +12 V constante; 85 negro GND no utilizado; 30 verde y 87a azul sin función descrita en la fuente.
- Se añadió advertencia roja para evitar conexiones por suposición. No se atribuyen funciones no documentadas.

## MAN-M11-VISUAL-001 — fotografía frontal/posterior ST-907

- Estado: PARCIAL.
- La web conserva la imagen del interior del dispositivo y la orden de trabajo. El Word fuente contiene además una fotografía frontal/posterior del equipo que no está representada en el módulo.
- La imagen original se extrajo para cotejo, pero la vía actual de escritura GitHub disponible solo admite UTF-8 para archivos nuevos; no se pudo incorporar el JPEG binario sin una vía de árbol/blob segura. No se usó sustituto.

## MAN-M12-SOURCE-001 — cotejo OEM JC371

- Estado: COMPLETADO.
- Fuentes consultadas: `Dashcam_JC371_Manual_v2.pdf.txt`, `Dashcam_JC371_Manual_v2.docx.txt` y medios extraídos de la guía OEM.
- Se verificaron accesorios, alimentación, preparación, OBD2, ubicación, diagrama, cámaras opcionales, accesorios no instalables, pruebas, funciones y registro de SIM/IMEI.
- La figura de limpiaparabrisas es la imagen 20 de la fuente y corresponde al paso de selección de ubicación; MAN-M12-VISUAL-002 queda cerrado.
- La figura 4.3 es la imagen 8 de la fuente OEM y está rotulada JC450; se conserva con advertencia de verificación del arnés/variante.
- La contradicción de ubicación (zona inferior central frente a zona superior detrás del retrovisor) existe en la propia fuente; la web la señala sin escoger una por suposición.
- La orden de trabajo de la fuente contiene datos rellenados; la vista web quedó anonimizada mediante SVG y el recurso original se conserva.


## MAN-M3-VIS-010 — implementación de composición fuente (2026-12-08)
- **Estado:** IMPLEMENTADO; QA responsive posterior pendiente.
- PDF/HTML fuente páginas 30, 31, 33 y 34 inspeccionadas.
- p.30: cuatro recursos interiores _16–_19 organizados en cuadrícula 2×2.
- p.31: vistas exteriores _21/_22 apiladas verticalmente como en fuente; eliminado hint de scroll.
- p.33: diagramas serie/paralelo juntos; fotografía compuesta _8 se utiliza una sola vez, sin duplicación.
- p.34: secuencia corregida tablero → adaptador → toma → probador bajo/intenso; relay sigue bajo su encabezado.
- HTML/CSS: `0d851abdcddc71ebb08cbee1dd1a6c14b3aee9c2`, `556a2391b9d6652488d362dd29d193aed8c45874`.
- Extractor: commit `512203920cf30989f407cbc295bfc3b500a42d7e` permite las tres capas CSS previstas; workflow extracción run `48190565031` en curso.
- Pendiente: QA Chromium ocho viewports, inspección capturas y recuperación de medios originales para reemplazar recortes SVG de p.23/p.34 si la extracción los proporciona.


### Refinamiento MAN-M3-VIS-010 y extractor
- Se añadió carga diferida/decodificación asíncrona a las seis figuras interiores/exteriores (_16–_19, _21/_22) en HTML commit `cb917bb8e89a647b91d9a451e2bd77d882866dbd`.
- Extractor corregido para permitir tres capas CSS y para validar el alt descriptivo que ya existe en image17: commits `512203920cf30989f407cbc295bfc3b500a42d7e` y `2260f82018fbce2219a2ac61facd39e2859b4400`.
- Workflow de extracción nuevo: run `48190983497`; QA responsive nuevo: run `48190983531`. Pendientes resultados.


## MAN-M3-VIS-011 — corrección de expectativas QA y relé
- QA imágenes M3 PASS en run `48190983531`; QA baterías FAIL por expectativas obsoletas que exigían diagramas en una columna y duplicación de la foto _8. No se aceptó el fallo como defecto de código.
- Test actualizado en `08bae8a9f5649037e8b2d9a4a4b725374ac988a0` para verificar la composición real de la fuente: diagramas juntos, foto compuesta una vez, interior 2×2, exterior vertical y orden de voltaje.
- Se etiquetó accesiblemente la foto compuesta (HTML `8f82e7d129a699e98399cb4e97ef592c2ff436b9`) y se corrigió el alt del relé para no asignar 24 V a ambos componentes (HTML `5a4c958809926e00476c360d0ad75d3c04771be7`).
- Extractor M3: validación semántica de alt en vez de igualdad literal, commit `a116844a166a14973a5fad72e90e921b6a5f4e78`. Nuevos workflows pendientes.


### MAN-M3-VIS-012 — disposición horizontal de pares en móvil
- Se mantuvieron dos columnas también en móvil para diagramas de baterías, adaptador/toma y probadores, sin scroll; gap compacto en pantallas pequeñas.
- CSS `5525587bd8dc6d1caf256a46012e44fd4a6f35cf`, QA `a6d5580077aaf2117c4f4da16a2c9e1d22f2c773`, HTML aria-label `afdc38c16526434859a9e29e3ade3b9b87ee66f7`.
- Pendiente: nuevo QA Chromium en ocho anchos y revisión de legibilidad a 320/390 px.


### MAN-M3-VIS-013 — extractor idempotente
- Run `48191917665` detectó que el script duplicaba image17 porque comparaba la etiqueta completa y no reconocía `loading=lazy`/decoding. Corregido para detectar la ruta `src` y rechazar solo duplicados reales.
- Script commit `5a9070e7933e57700e714b47d046ca07f442e8db`; HTML aria-label commit `47b539609cc717948aaad59426d01cc7141a5ffa`.
- Pendiente nuevo run de extracción y QA.

- QA de imágenes M3 actualizado para exigir dos columnas horizontales del probador también en móvil (`9403388e7e98dcd01c5554ebcc4c39080e25f73f`); HTML añade etiqueta accesible al par (`38317466bdf1db3191e305ea18b39ef86bc3b721`). Nuevo QA pendiente.


### MAN-M3-VIS-014 — integración de recepción e identidad
- Workflow `48192544881` integró image16/17 y falló al ubicar image14 por ancla HTML obsoleta. Se actualizó `integrar_imagenes_recepcion_m3.py` para usar el DOM vigente, insertar image14 después de recepción y reconocer image15 ya existente por src, evitando duplicación. Commit `9f9f51cf60f0e6704546343d7c1f9d3cb789f9a6`.
- HTML añade aria-label al contenedor de identidad, commit `f585cfe28a2848dd8da02814c66deba50a33994a`.
- Repetir extracción y QA; pendientes resultados.


## MAN-M3-ORIGINAL-TESTER-001 — integración de fotos originales
- Fuente: Word Parte III media image19 (luz tenue) e image18 (luz intensa), validadas por SHA-256 y dimensiones en artifact `parte-iii-media-selective`.
- Script `integrar_probador_original_m3.py` creado (`a1b2b0c9525645bfb99d8bbf4a988de983eacb7c`); sustituye recortes SVG p.34 por los dos PNG originales, orden tenue → intensa.
- QA `m3-image-layout.cjs` actualizado para comprobar archivos originales (`8710043396435d925cc5ae397d9eb100b43970bd`).
- Workflow con marcador exclusivo M3, evitando tocar M4/M7 (`599e8a37b848d16cc339a256736d51243fe79cb0`); activado en commit `9e901124293d55f81774e1bb4db2155da167865f`.
- Pendiente: resultado de integración y QA responsive.


## MAN-M2-PERIF-002 — secuencia y explicación de periféricos
- Requisito: mantener el contenido de periféricos en el punto correspondiente de la progresión del manual y respetar el orden de la sección 6.10 de la fuente.
- Implementado en `modulos/modulo2.html`: 2.3 pasa a llamarse «Periféricos adicionales» y el orden queda antena GPS externa → servicio de micrófono → servicio de parlante → buzzer o zumbador → botón de pánico → sensores de temperatura y nivel de combustible. Los cuatro primeros siguen la secuencia documentada en 6.10; los dos últimos se conservan como contenido adicional ya existente, sin eliminar información.
- Se corrigió la explicación del micrófono para no mencionar «Parte VI» dentro del manual publicado y se eliminaron etiquetas editoriales «Referencia de la fuente/material fuente» en el contenido visible.
- HTML: commit `42d89d67faea423e2bd958328dfce43a49803fa8` (reordenamiento) y `cb842835c6b05c1061c9064dd2bc05a224747824` (redacción).
- Pendiente: comparar visualmente la sección completa con las páginas originales 83–90 y ejecutar QA Chromium responsive; no cerrar hasta confirmar orden, imágenes, anclajes y ausencia de regresiones.

- QA complementario: `scripts/qa/m2-peripherals.cjs` ahora valida la secuencia 2.3.1–2.3.6 y captura el micrófono bajo el nuevo encabezado 2.3.2; commits `c576c1762ca4d702a4ed66744996c99cf8801ee0`, `079981be8a17d71c44da0cac158d789da1cd1213`, `73a43827911eebf787447fea9b8cf7296cbe7c0f`. Se limpian también los aria-labels editoriales del HTML, commit `6cf3cc752e729278d76917a0b7a531f081cae28e`. Primera ejecución anterior detectó dos fallos por selector de micrófono desactualizado; corregidos en QA. Nueva ejecución run `48195173669` pendiente.


### MAN-M3-ORIGINAL-TESTER-002 — integración aplicada, QA pendiente
- Workflow `48195018781` completó la validación y la integración original: image19 (tenue) e image18 (intensa) ahora se muestran como PNG de Word Parte III en HTML, sin recortes SVG.
- Assets en rama: `m3_probador_luz_tenue_fuente.png` y `m3_probador_luz_intensa_fuente.png`; blobs `718db5d2b7ee8c56851086a07c0836124656233d` / `31b736f81c47c7cf89495bba79455f5c1972cd07`.
- QA visual responsive aún pendiente. Workflow falló después en el script de recepción por paths de gestión antiguos; corregidos en `4ff4e51f777c9d0a7d07765cf629ad166668a042`; reintento `888878fee71d7d47ba1e01e9c227937e765641aa`.

- Corrección de secuencia tras ampliar el cotejo de la fuente: el botón de pánico aparece antes del capítulo 6.10 (páginas 56–57), mientras que antena, micrófono, parlante y buzzer aparecen en 6.10 (páginas 84–90). Por tanto, la secuencia web correcta es botón de pánico → antena GPS → micrófono → parlante → buzzer → sensores. Se corrigió el reordenamiento previo, que había colocado la antena antes del botón. HTML `645805d744b8bd194e12c1c24c796bfdbffc2fc0`; QA `e4378dc6251eb74d04fc097f29ef16c81ef1f245`. Nueva ejecución pendiente.

- Se completó la explicación del botón de pánico cotejándola con páginas 55–57: funcionamiento del pulso momentáneo, conexión a la entrada negativa de pánico, conexión de la otra terminal a negativo constante, referencia de colores cuando existe y criterio de ubicación oculta pero accesible. Se incorporó la primera ubicación (debajo del volante) y se completó la lista de cuatro ubicaciones. Se retiró el bloque «Configuración de instalación estándar», que no aparece en la sección fuente y estaba mezclado con la explicación. Se limpiaron referencias editoriales de micrófono/parlante. HTML `bb30bd2042a770bf37151cf735f9ab09cdb52a05`, `74410e800a29e08aba8ad4f53fd425bc8f68f6fc`, `cfb8abcf884951a0bed67ff7e8d46c954a18146f`; QA con aserciones ampliadas `ce63592376dcd733190d79cdba02ca7c13862196`.

- Punto pendiente de trazabilidad: el apartado 2.3.6 incluye sensor de temperatura y sensor de nivel de combustible. El HTML/PDF fuente consultado contiene explicación del sensor de temperatura, pero no se encontró mención al sensor de nivel de combustible en la búsqueda textual. Se conserva el contenido existente y no se elimina ni reubica hasta cotejar los Word fuente correspondientes.
