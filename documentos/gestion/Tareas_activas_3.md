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

- Estado: ADVERTENCIA IMPLEMENTADA; validación OEM pendiente.
- Hallazgo: el diagrama de 4.3 contiene el texto «Referencia de iconos para JC450», aunque el módulo corresponde a JC371.
- Acción: el alt describe el cableado y explicita la referencia JC450; el título se cambió a «Diagrama de referencia» y se añadió advertencia roja para no usar asignaciones de cables/terminales en JC371 hasta confirmar compatibilidad OEM.
- No se reemplazó ni eliminó el recurso. No se presume compatibilidad entre modelos.

## MAN-M12-VISUAL-002 — figura de limpiaparabrisas junto a ubicación de cámara

- Estado: ABIERTO.
- Hallazgo: `dashcam_9c5d15ec16c5277e.webp` muestra un diagrama del parabrisas y del conjunto brazo/escobilla, con goma de recambio; no ilustra claramente el montaje de la cámara descrito en el paso cercano.
- Acción: alt actualizado para describir el contenido real. Confirmar con la guía OEM si la figura pertenece a esa posición o si debe reubicarse. No se mueve sin fuente.

## MAN-M12-PRIVACY-001 — datos visibles en formulario de orden de trabajo

- Estado: COMPLETADO.
- No se pudo confirmar que los datos rellenados fueran ficticios; por prevención, la vista web ahora usa un SVG que oculta identidad, teléfonos, dirección, datos del vehículo, seriales y números SIM/IMEI, y muestra valores Dash genéricos.
- El archivo original `dashcam_82ecc4246868fd65.webp` permanece intacto en assets; la figura conserva etiquetas, formato y recuadros de registro. El logotipo se trasladó a «Consideraciones finales» y se eliminó texto duplicado.

## MAN-M7-VISUAL-001 — cotejo de fotografías Ford

- Estado: ABIERTO.
- Fuente p.45: se verificó visualmente la secuencia GV58LAU conjunto → lateral → inferior; coincide con la corrección implementada.
- Pendiente: comparar PNG (1068×1658) y WebP (755×947). El WebP se inspeccionó; el PNG se leyó en bloques base64 de hasta 18,000 líneas, pero la concatenación completa excede el límite RPC. No se reconstruyó ni modificó el PNG; no sustituirlo por el WebP.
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
