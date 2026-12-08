# Tareas activas — continuación 2

Fecha de actualización: 2026-12-08.
Rama: `redesign/manual-ux-2026-11-30`.
Rama protegida: `main` (sin modificaciones).
Checkpoint de sesión: `MAN-IMPL-M1-M12-002`.

Esta continuación se utiliza porque `Tareas_activas.md` supera el límite de 10,000 caracteres indicado en las normas. Los registros anteriores se conservan en el archivo original.

## MAN-M1-SOURCE-001 — cotejo de contenido M1 con fuente

- Fase: implementación / cotejo fuente.
- Estado: COMPLETADO — sin corrección productiva necesaria.
- Requisitos: verificar introducción, presaberes, competencias y glosario frente a la fuente aprobada; conservar ampliaciones técnicas sin eliminar contenido por inferencia.
- Auditoría realizada: páginas 5–8 de `documentos/fuentes/manual/manual.html` (PDF renderizado en HTML) comparadas con `modulos/modulo1.html`.
- Resultado: introducción conservada; los temas originales 1.1–1.4 aparecen reorganizados dentro de 1.1.1–1.1.5; las siete competencias de página 7 están presentes; los 14 términos originales de página 8 están incluidos en el glosario web. No se identificaron figuras fuente independientes omitidas en páginas 5–8.
- Iconografía: dos triángulos amarillos y uno rojo presentes, con texto asociado; se conserva su significado.
- Verificación adicional: la frase «Use siempre Add-a-Fuse» no aparece en M1 ni en los módulos M2–M12 actuales. El pendiente del checkpoint anterior no se reproduce en el código vigente.
- Decisión: no editar M1 ni eliminar ampliaciones; no hay una discrepancia fuente→web demostrada que justifique un cambio.
- Limitación: la comparación visual completa de la página web renderizada contra el PDF en escritorio/móvil no se declara aprobada; se realizó inspección de fuente renderizada, estructura y contenido.

## MAN-M6-VISUAL-002 — composición de figuras de desmontaje

- Fase: implementación.
- Estado: IMPLEMENTACIÓN APLICADA; QA visual renderizado pendiente.
- Fuente visual: `documentos/fuentes/manual/manual038.png` y `manual039.png`, verificadas como imágenes de página de la fuente `manual.html`.
- Archivos productivos: `modulos/modulo6.html` y `assets/css/style.css`.
- Respaldo módulo: blob `e9a976a3c1331ac5fe1627dcb175caff5ddb2ca7`.
- Respaldo CSS: blob `28e127eac429437d2aac311391b0f278874a5e47`.
- Implementación: figura de herramientas `m2_prevencion_de_corto_circuito_11.png` alineada a la derecha; detalle `_12.png` trasladado junto a Inspección Visual y alineado a la izquierda; secuencia `_13.png` ubicada después de Aplicación de Fuerza; figura `_15.png` junto a Desconexión de Periféricos; secuencia `_16.png` junto a Almacenamiento de piezas.
- Orden DOM de figuras conservado: 11 → 12 → 13 → 15 → 16. Los recursos no se sustituyeron ni eliminaron.
- Responsive: reglas específicas apilan las figuras flotantes y amplían las secuencias al ancho disponible hasta 850 px; las secuencias no usan carrusel ni scroll horizontal.
- Verificación estática: 8 imágenes antes/después; referencias de los cinco recursos intervenidos una vez cada una; 54 etiquetas `li` abiertas/cerradas; 25 `div` abiertos/cerrados.
- Commits: módulo `15d3ddaf359050a45ba05ab781d3b416eb61d022`; CSS `cbeae0058ccb6a57c0b8cf8010a696c0d51c2db6`.
- Pendiente: revisar previsualización renderizada del módulo a 390 px y escritorio; no declarar PASS visual hasta disponer de esas capturas.

## MAN-IMPL-M1-M12-002 — continuidad de implementación módulo por módulo

- M1: cotejo completado; sin cambio productivo necesario.
- M2: implementación previa conservada; la ubicación del micrófono sigue condicionada a validación OEM y criterio operativo aprobado.
- M3: implementación previa conservada; composición de recepción y discrepancia del probador de línea requieren resolver evidencia/decisión técnica antes de modificar esos criterios.
- M4–M5: correcciones previas implementadas; tareas editoriales y de duplicación actualizadas a completadas.
- M6: composición corregida en esta sesión; falta inspección del render responsive.
- M7–M11: correcciones previas registradas; tareas editoriales y de orden de figuras actualizadas a completadas.
- M10: conciliación de glosario/ampliaciones sigue abierta.
- M11: procedencia aprobada del contenido ST-907 sigue abierta.
- M12: validación OEM JC371 y revisión de alt genéricos/duplicados siguen abiertas.
- Pruebas: inspección manual de fuente, código, orden de recursos y estructura; no se ejecutaron suites automatizadas ni se afirma PASS nuevo.
- Próximo paso: resolver M2/M3 solo con evidencia suficiente; continuar con pendientes no bloqueados de M6–M12 y completar la inspección renderizada de M6.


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
