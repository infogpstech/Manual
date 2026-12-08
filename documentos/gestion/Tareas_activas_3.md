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

- Estado: ABIERTO.
- Hallazgo: la imagen `dashcam_82ecc4246868fd65.webp` muestra una orden de trabajo con campos personales y de vehículo rellenados.
- Acción: confirmar que los datos son ficticios/de prueba o reemplazar la imagen por una copia anonimizada antes de publicar. El alt no reproduce esos datos.

## MAN-M7-VISUAL-001 — cotejo de fotografías Ford

- Estado: ABIERTO.
- Fuente p.45: se verificó visualmente la secuencia GV58LAU conjunto → lateral → inferior; coincide con la corrección implementada.
- Pendiente: comparar `ford-territory-2025-fusilera-fisica.png` (1068×1658) con `ford-territory-2025-fusilera-fisica.webp` (755×947). El WebP pudo inspeccionarse; el PNG excedió la respuesta directa del conector. Se intentó recuperación por rangos base64 hasta más de 80,000 líneas, pero no se reconstruyó una imagen verificable. No se modificó ninguno de los dos recursos.
- Continuación: usar una vía de extracción/inspección que conserve el PNG completo; no sustituirlo por el WebP sin comparar su contenido.

## MAN-M3-VIS-009 — probador de línea

- Estado: ABIERTO.
- Requiere decisión técnica sobre la contradicción detectada en el procedimiento. No modificar ni generalizar el uso del probador sin evidencia aprobada.

## MAN-IMPL-M1-M12-002 — estado tras esta continuación

- M1: cotejo fuente completo, sin cambio productivo.
- M2: pendiente OEM de ubicación de micrófono.
- M3: VIS-005 implementado; QA de recortes pendiente. VIS-009 pendiente.
- M4–M5: correcciones previas completadas.
- M6: composición implementada; QA renderizado pendiente.
- M7: orden GV58LAU corregido; comparación Ford pendiente.
- M8–M9: correcciones previas completadas.
- M10: glosario duplicado retirado; fabricantes pendientes de trazabilidad.
- M11: ST-907 pendiente de documento de origen aprobado.
- M12: alts completados; diagrama JC450, ubicación de figura de limpiaparabrisas, privacidad de formulario y fuente OEM JC371 pendientes.
