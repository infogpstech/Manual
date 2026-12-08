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
- Verificación estática 2026-12-08: los ocho recursos referenciados existen. `warning_icon.png` (amarillo) acompaña «Importante» y `warning_icon1.png` (rojo) acompaña «PRECAUCIÓN»; ambos usan `alt=""` de forma intencional porque el texto contiguo comunica el significado.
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


## MAN-M2-IMG-003 / MAN-M2-IMG-004 — ajuste visual de modelos GPS y pinout (2026-12-08)

- Fase: implementación visual M2.
- Estado: IMPLEMENTACIÓN APLICADA; revisión renderizada pendiente.
- Requisitos: mostrar m1_modelos_de_gps_y_sus_funciones_5.png y _6.png lado a lado sin scroll horizontal; conservar orden, proporción y posición antes de la lista de pines. Reducir ligeramente el tamaño del grupo de modelos _3.png/_4.png.
- Archivos: modulos/modulo2.html, assets/css/style.css.
- Implementación: nuevo contenedor .m2-pinout-pair de dos columnas; imágenes con ancho máximo de columna, altura automática y object-fit:contain. Segundo grupo .m2-models-overview--compact con altura máxima de 220 px.
- Backups exactos: HTML acad51b33026b1ca87dc638201157a8812ec5ed0; CSS 4cbe029fe3d43c2589e2fbdc526e89f807207246.
- QA estático posterior y comparación visual fuente/web pendientes; no se afirma PASS renderizado.
- main no se modifica.


## MAN-M2-SOURCE-VIS-001 — fidelidad de ubicación de imágenes (2026-12-08)
- Fase: auditoría visual comparativa e implementación correctiva.
- Fuente: `documentos/fuentes/manual/manual.html`, páginas renderizadas 9–11; DOCX Parte II pendiente de extracción de medios.
- Hallazgos y correcciones: página 10, grupo `_3/_4` apilado como fuente (GV300W/GV310LAU/GV58LAU arriba, GV75W debajo); página 11, pareja `_5/_6` reubicada junto a su explicación de pines y antes del bloque de etiquetas.
- Pendiente: página 9 presenta orden interno incorrecto por composición de `_1.png` (GV55, GV300, CalAmp) frente a GMT100 en `_2.png`; extraer los medios originales individuales de Parte II antes de cambiar/recrear la composición.
- Estado: correcciones de páginas 10–11 aplicadas; discrepancia de página 9 ABIERTA. No declarar M2 visualmente cerrado.


- QA focalizado de M2 (commit `97bde11`): falló en 768, 850 y 1440 px por distorsión de proporción de la figura vertical GV75W. Causa identificada y corrección CSS aplicada en commit siguiente; repetir QA antes de cerrar.
- Sigue abierta la comparación de orden y ubicación de todas las figuras con Word/PDF; no cerrar M2.


## MAN-M2-IMG-RESTART-001 — modelos GPS en una fila sin scroll horizontal
- Estado: IMPLEMENTADO; QA renderizado pendiente.
- Commit CSS: `14ab878b743cfad5bd4774b1c981f6c18ebfa1d6`.
- Se cambió `.m2-models-overview--compact` de una columna a dos columnas proporcionales (2fr/0.8fr), de modo que los modelos actuales GV300W/GV310LAU/GV58LAU y GV75W se muestran en una fila. Los modelos obsoletos _1/_2 también conservan su fila horizontal.
- En pantallas de hasta 600 px se mantienen dos columnas, con gap de 6 px y altura máxima de imagen de 150 px; en escritorio, 220 px. Se preserva la proporción y se limita cada imagen al ancho de su columna.
- No se agregó scroll horizontal, carrusel ni sustitución de imágenes. _5/_6 siguen lado a lado.
- Pendiente: Chromium responsive en 320/360/390/430/600/768/850/1024/1440 px; confirmar cero overflow y legibilidad. Ajustar si las mediciones lo requieren.
- M2 sigue abierto por el orden de página 9 y el cotejo visual completo de figuras con las fuentes.


## MAN-M2-IMG-RESTART-001 — verificación automatizada y trabajo restante
- Implementación CSS commit: `14ab878b743cfad5bd4774b1c981f6c18ebfa1d6`.
- QA Chromium focalizado M2: PASS en 320/360/390/430/768/850/1024/1440 px; 0 overflow horizontal, 18/18 imágenes periféricas cargadas, proporciones conservadas. Artifact `qa-m2-peripherals-496`, run `48186720087`.
- Capturas móviles 390 px inspeccionadas: grupos de modelos obsoletos y actuales quedan en filas horizontales; GV75W no se deforma.
- Auditoría actualizada en `f01c8f708bb2554052576f47a29dfb83edd923c9`; checkpoint QA en `a34b57b330be25514a510adf933d3823f052c236`.
- ABIERTO: diferencia de secuencia de la página 9 entre imagen compuesta web _1 + GMT100 _2 y Word Parte I image3 (GV55/GV100 → GV300 → GMT100 → CalAmp). Resolver con evidencia del recurso fuente; no duplicar/cortar la imagen sin verificar la composición exacta.
- ABIERTO: completar cotejo de todas las imágenes de M2 con PDF/Word/HTML y QA visual integral; M2 no está cerrado.


## MAN-M2-IMG-ORDER-001 — orden de modelos obsoletos según fuente
- Estado: IMPLEMENTACIÓN APLICADA; QA del cambio nuevo en ejecución/pendiente.
- Fuente inspeccionada: `documentos/fuentes/manual/manual009.png`. Orden requerido: GV55/GV100 → GV300/GV300N/GV300L → GMT100 → CalAmp.
- HTML commit: `ba0504098497c1ee40c0dec38cdad717aa5d2aa6`; CSS commit: `12a322402078d99cae6f0364fcafea30fa03d0ba`.
- Se conserva el recurso original _1 y _2; _1 se muestra mediante dos ventanas CSS no destructivas y GMT100 queda entre los segmentos. Cuatro grupos en una sola fila sin scroll horizontal.
- Checkpoint: `331a5689c09a304131e9f1ec3c04b7bf03e9f9ab`; auditoría fuente 9–13: `f5daacb69c301e2fa6bebcf3329452dd0f699628`.
- Pendiente: inspeccionar capturas Chromium del nuevo orden en ocho viewports; verificar que el recorte no corte etiquetas, modelos ni arneses. No cerrar M2 hasta completar el cotejo de las figuras restantes.


## MAN-M2-IMG-ORDER-002 — QA aprobado del orden de modelos
- PASS Chromium focalizado en 320/360/390/430/768/850/1024/1440 px; cero overflow, dos `img` por grupo, recursos _1–_4 sin duplicados DOM y proporción preservada.
- Capturas móvil 390 px y escritorio 1440 px inspeccionadas: secuencia obsoletos GV55/GV100 → GV300 → GMT100 → CalAmp completa; modelos actuales GV300W/GV310LAU/GV58LAU/GV75W en una fila.
- Workflow run `48188518103`, artifact `qa-m2-peripherals-500`; auditoría PASS registrada en `1775ac47d322c5c851e4cc8b7452b5dc40649bb1`.
- Pendiente final de M2: render del último cambio de posición de advertencias (commit `11c13746b45c564e02bd02b3ea5658b7d5cbd7a0`) y cotejo de imágenes complementarias de arnés con Word Parte II. No cerrar antes de esa validación.


## MAN-M2-SOURCE-VIS-003 — QA posterior a advertencias reubicadas
- PASS focalizado Chromium después del commit `11c13746b45c564e02bd02b3ea5658b7d5cbd7a0`: ocho viewports 320–1440 px, cero overflow, 18/18 imágenes cargadas, 7 galerías/18 figuras.
- Artifact `qa-m2-peripherals-502`, run `48188779072`; auditoría actualizada en `0785c8de8ab1f1ae3329f99fced9c20bafbcffdd`.
- Advertencias GV58LAU y GV75W quedan debajo de las figuras respectivas. Pendiente confirmar contra Word Parte II las dos imágenes adicionales de arnés GV58LAU y concluir revisión integral de M2.
- El workflow de extracción global terminó con fallo ajeno a M2 en el script de integración M3 por selector CSS ambiguo; las etapas de extracción/integración específicas de M2 fueron omitidas y no alteraron archivos.


### Corrección de fuente pendiente M2
- La fuente Word correcta para páginas 9–13 es `Manual Borrador_parte I.docx` (no Parte II). La imagen original de modelos obsoletos ya fue identificada como `word/media/image3.png`, párrafo 227. Cotejar las vistas complementarias del arnés GV58LAU con Parte I/PDF/HTML antes de cerrar.


## MAN-M2-SOURCE-VIS-004 — depuración de figuras no presentes en PDF/HTML
- Implementado en `c36df390910c19597d04a1cf4c27bedffd921fd0`: retiradas dos fotos suplementarias de arnés GV58LAU y su párrafo, ausentes de la página 12 de la fuente PDF/HTML. Se conserva _8 y la advertencia queda después de la figura.
- Repetir QA M2 en ocho viewports tras el cambio. No cerrar módulo hasta PASS.


## CIERRE MAN-M2 — COMPLETADO (2026-12-08)
- Auditoría visual fuente páginas 9–13 cerrada; orden de modelos obsoletos corregido, modelos actuales en fila horizontal, conectores/pinout y advertencias ubicados junto a su contenido.
- Retiradas dos imágenes suplementarias y texto asociados que no aparecen en la fuente; no se reemplazaron imágenes.
- QA Chromium focalizado PASS en 8 viewports, 34/34 imágenes cargadas, 0 overflow horizontal, 7 galerías/18 figuras. Run `48189679494`, artifact `qa-m2-peripherals-503`.
- Auditoría final: `d3064b17cde7d875392f231a2ed4ea34fe6fd219`.
- Siguiente: continuar M3 con los pendientes de composición de recepción, orden de figuras, imágenes de inspección y comparación con Word/PDF.
