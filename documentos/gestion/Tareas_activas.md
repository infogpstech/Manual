# Tareas activas — Manual

## MAN-M3-VISUAL-001 — Auditoría visual y corrección de M3
- Fase: implementación posterior a auditoría registrada.
- Estado: VIS-005 y VIS-009 implementados; QA renderizado responsive pendiente. VIS-005 recupera las dos fotos fuente de p.23; VIS-009 recupera las dos fotos de p.34 y alinea el texto con el criterio de brillo aproximado descrito en el PDF y Word Parte III.
- Rama: `redesign/manual-ux-2026-11-30`; `main` protegida e intacta.
- Requisitos iniciales: comparar el módulo con `documentos/fuentes/manual/manual.html` y sus páginas PNG; mantener correspondencia de contenido, figuras, textos dentro de imágenes, tamaño, proporción, alineación, orden y contexto; convertir QR a reproductores YouTube en el módulo donde existan; conservar el glosario al final.
- Requisitos derivados: flujo conceptual con Inicio y Fin; integrar figuras de encendido de la página 27; ordenar consideraciones de preinstalación después del inicio de instalación; corregir numeración interna; no resolver sin decisión la discrepancia de probador de línea.
- Auditoría: `Auditoria_MAN-M3-VISUAL-001.md`.
- Plan: `Plan_MAN-M3-VISUAL-001.md`.
- Implementado: MAN-M3-VIS-001 a 005 y MAN-M3-VIS-009. El QA anterior corresponde a la versión previa; queda pendiente repetir render y revisar los cuatro recortes SVG nuevos en 390/768/1366. No declarar PASS hasta esa revisión.

## MAN-M3-VOLTAGE-CONFLICT-001 — discrepancia de probador de línea
- Fase: implementación.
- Estado: COMPLETADO — la fuente PDF p.34 y Word Parte III confirman que el brillo del probador es una referencia aproximada; se retiró la prohibición absoluta, se añadió el matiz de medición/verificación y se recuperaron las dos fotografías fuente.
- La contradicción identificada era entre la redacción web anterior y la fuente p.34; el módulo M5 no contiene una indicación de brillo que requiera modificación.
- Commits: M3 HTML `896eef681d7eb57bce037af85e8b7c3d8c945c2a`; CSS `c175b59325192a674cf1c9d27d1147dd5caaa003`.

## MAN-M3-QA-PROVENANCE-001 — reconciliar capturas Chromium
- Fase: QA.
- Estado: cerrado para la revisión actual.
- Evidencia anterior: artifact `16193502192` no se acepta como prueba del DOM actual.
- Evidencia vigente: artifact `16197344574`, run `48126781714`, commit `80c19f7f4b839467ca447f1eb878eb733225b00f`; PASS, 39 imágenes, siete figuras de encendido únicas/cargadas, cero rotas, alt ausentes, overflow o errores JS/consola.
- Criterio de cierre: las capturas y el reporte corresponden al checkout exacto del commit probado.

## MAN-NAV-REG-001 — regresión del índice lateral
- Fase: diagnóstico visual/funcional.
- Estado: cerrado. Chromium PASS 233/233 en siete resoluciones y escenarios; artifact `qa-navigation-manual-428`, ID `16199090413`, run `48128022647`. La prueba actualizada deriva el conteo del sub-TOC desde el HTML y espera el foco tras requestAnimationFrame; no se modificó navigation.js.

## Siguiente módulo
- M7: iniciar auditoría visual después de cerrar las correcciones visuales de M4, M5 y M6. Mantener abiertos por separado los asuntos de decisión técnica de M3.

## MAN-M2-M3-IMG-001 — corrección responsive de imágenes M2/M3
- Fase: auditoría registrada; implementación visual M3.
- Estado: corrección responsive de imágenes M3 completada y verificada con Chromium (PASS); QA focalizado M2 también PASS. No quedan pendientes dentro de MAN-M2-M3-IMG-001. La auditoría visual general de M3 continúa por MAN-M3-VISUAL-001.
- Rama: `redesign/manual-ux-2026-11-30`; `main` protegida e intacta.
- Requisitos iniciales: continuar revisión visual módulo por módulo; eliminar desbordamiento horizontal y mantener imágenes en la posición y proporción correctas.
- Requisitos derivados: M3 imágenes `m1_inspeccion_de_vehiculo_1.png`, `_2.png`, `_3.png` apiladas, altura compacta y ancho automático; `EPC_CHECK.png` inline en el texto, sin contenedor y no más alta que la línea; imágenes `_14.png` y `_15.png` en filas separadas a ancho completo. Revisar que el CSS específico no altere M2.
- Auditoría: `Auditoria_MAN-M2-M3-IMG-001.md`.
- Plan: `Plan_MAN-M2-M3-IMG-001.md`.
- Respaldos Git: módulo3 blob `987c66e9287149325077c7cd6f786e280efae248`; CSS blob `46a2b85a2c9b89d8ef5bb80ce91a067ef99f959f`.
- Estado de M2: inventario previo de 36 imágenes/33 rutas y siete galerías/18 figuras conservado; sin nueva causa de overflow confirmada en esta inspección.
- Implementado: clases específicas para imágenes 1–3 y 14–15; EPC inline en su párrafo; reglas CSS acotadas a M3. QA Chromium detectó que image-layout.js convertía automáticamente los cinco contenedores en una galería horizontal. Se agregó data-image-layout="static" para excluirlos del agrupamiento. Re-test PASS en siete anchos; sin overflow, imágenes rotas ni alt ausentes. M2 PASS en ocho anchos, con siete galerías y 18 figuras.
## MAN-M4-VISUAL-001 — completar correspondencia visual de M4
- Estado: completado. QA Chromium PASS en siete viewports (320–1440 px), artifact `qa-m4-visual-429`, ID `16198098516`. 27 imágenes cargadas, cero rotas/alt ausentes/overflow; secuencia de fotos y diagrama en el orden fuente; iconos con proporción natural. Capturas móvil/escritorio revisadas.
## MAN-M6-VISUAL-001 — recuperar figura de localización del botón de pánico
- Estado: alcance de recuperación de figura y QA responsive cerrado; auditoría visual integral de M6 continúa abierta.
- Fuente: `manual104.png`; recurso `m2_boton_de_panico_5.png`, verificado visualmente y presente una sola vez después del párrafo contextual en 6.6.
- QA Chromium PASS en siete viewports (320–1440 px), run `48131318690`, artifact `qa-m6-visual-430` ID `16199247726`: 7 imágenes, 0 rotas, 0 alt ausentes, 0 overflow y 0 errores JS/consola; triángulo 34 × 37.1 px sin deformación.
- Capturas móvil 390 px y escritorio 1440 px revisadas.
- Auditoría: `Auditoria_imagenes_M6_MAN-IMG-M6-001.md`; plan: `Plan_MAN-UX-CONT-089_M6.md`.

## MAN-M6-VISUAL-001 — figura del botón de pánico
- Estado: completado. QA Chromium PASS en siete viewports; artifact `qa-m6-visual-430`, ID `16199247726`.
- Siete imágenes cargadas; cero rotas/alt ausentes/overflow; figura fuente de página 104 ubicada en el bloque correcto; warning icon proporcional.
- Capturas 390 px y 1440 px revisadas.

## MAN-M7-VISUAL-001 — auditoría renderizada y secuencias de figuras
- Estado: QA geométrico de secuencias PASS y orden GV58LAU cotejado con p.45. Auditoría visual integral y comparación de los recursos Ford PNG/WEBP siguen abiertos; se recuperó el PNG completo en base64 (5.48 MB), pero el visor rechaza el data URI por límite RPC y no existe materialización local; el cotejo visual sigue pendiente.
- Captura actual: run `48131318690`, artifact `qa-rendered-m7-430`, ID `16200122627`; ocho viewports, 59 imágenes, cero rotas/alt ausentes/overflow; EPC inline, figuras Volvo/Z125 y warning icon con proporción correcta.
- Tres grupos de imágenes (4/2/4) verificados con Chromium: columna hasta 850 px, fila desde 1024 px, orden conservado e hints ocultos; PASS en ocho viewports, artifact `qa-rendered-m7-432` ID `16198883476`.
- Pendiente: comparar ambos archivos de fotografía física Ford (PNG 1068×1658 / WEBP 755×947) y completar cotejo de todas las páginas fuente.
- Auditoría: `Auditoria_imagenes_M7_MAN-IMG-M7-001.md`.

## MAN-M11-VISUAL-001 — completar figuras estáticas del ST-907
- Estado: PARCIAL — fuente ST-907 localizada y pinout corregido; cotejo visual de recursos pendiente.
- La web conserva la foto del interior del equipo y la orden de trabajo. El Word fuente también contiene una fotografía frontal/posterior del dispositivo que no se ha integrado todavía; no se usará un sustituto aproximado.
- El diagrama web que asignaba «no se utiliza» a los pines 30 y 87a se retiró del HTML (el archivo se conserva en assets). La fuente marca únicamente el pin 85 como no utilizado.
- Siguiente paso: incorporar la fotografía frontal/posterior original cuando exista una vía de escritura binaria al repositorio y verificar el inventario final.

## MAN-M7-VISUAL-001 — auditoría visual de relés, fusibles y Kill Switch
- Estado: revisión responsive completada.
- Evidencia: `qa-rendered-m7-429`, artifact `16198999085`; 59 imágenes, cero rotas/alt ausentes/overflow; M7 sin incidencias en QA visual general.
- Cuatro secuencias accesibles; apilado móvil y horizontal en escritorio. No se elimina variante PNG/WebP Ford sin prueba de equivalencia.
- Próximo paso: M8, conservando la observación Ford como no bloqueante.
## MAN-M8-VISUAL-001 — auditoría visual y responsive de advertencias
- Estado: completado. Artifact `qa-m8-visual-436` (`16201048154`); PASS en siete viewports, cuatro acordeones expandidos, tres iconos visibles de proporción natural y cero overflow.
## MAN-M9-VISUAL-001 — auditoría visual y responsive de casos especiales
- Estado: completado. Artifact `qa-m9-visual-436` (`16199049382`); PASS en siete viewports, cinco acordeones expandidos, tres iconos visibles de proporción natural y cero overflow.
## MAN-M10-VISUAL-001 — cotejo de páginas fuente y M10 web
- Estado: auditoría iniciada; mapa de figuras pendiente.
- M10 web vigente tiene tres acordeones (VAG, Toyota/Lexus y BMW/Mini), cero imágenes y cero tablas. Las páginas 66–73 y 94–98 se descartaron como fuentes exclusivas de M10; pertenecen a M7/M3.
- La pertenencia de esas figuras a M10 no está confirmada; varias pueden corresponder a M6/M7. No insertar ni duplicar hasta verificar el contexto.
- Auditoría: `Auditoria_MAN-M10-VISUAL-001.md`; plan: `Plan_MAN-M10-VISUAL-001.md`.
- Cotejo visual cerrado sin omisiones gráficas demostrables. La aserción global de scroll-hint en M10/390 es obsoleta porque no hay tabla ni contenedor desplazable; el screenshot confirma tres acordeones completos y cero overflow.
## MAN-M11-VISUAL-001 — clasificar figuras ST-907
- Estado: PARCIAL. El QA anterior corresponde a una versión previa y queda invalidado por la corrección del pinout y el retiro del diagrama web. Repetir revisión visual del HTML actualizado. La fotografía frontal/posterior presente en el Word fuente todavía no está integrada.

## MAN-M4-EDIT-001 — auditoría de metatexto en M4
- Fase: auditoría visual/editorial; corrección reservada para fase posterior autorizada.
- Estado: COMPLETADO — corrección editorial aplicada en M4; metatexto retirado y condiciones técnicas conservadas. Se detectaron referencias editoriales al documento/fuente en `modulos/modulo4.html` líneas 81, 138, 495, 542, 548 y 591.
- Alcance: presentar directamente las condiciones técnicas sin frases sobre procedencia o contenido del manual; conservar las instrucciones operativas, advertencias, restricciones de seguridad y compatibilidad.
- Auditoría: `Auditoria_imagenes_M4_MAN-IMG-M4-001.md`, sección MAN-M4-EDIT-001.
- Dependencias: no requiere modificar ni reemplazar imágenes. Evaluar por separado la utilidad de la referencia cruzada a M2 §2.3.3.
- Restricción: no modificar HTML/CSS/JS/assets durante la etapa actual de observación y registro.
- Próximo paso: mantener el hallazgo en la consolidación de correcciones autorizadas; continuar el cotejo del siguiente módulo sin cerrar los pendientes independientes de M2/M3.

- Estado actualizado MAN-M10-VISUAL-001: renderizado técnico PASS (run `48134253218`, artifact `16200753919`); cinco acordeones, cero overflow/errores. La correspondencia de las páginas fuente listadas con M10 sigue pendiente; no insertar imágenes de M4/M6/M7 por duplicado.

## MAN-M5-CONT-001 — coherencia del procedimiento de desmontaje entre M5 y M6
- Estado: COMPLETADO — bloque duplicado retirado de M5 y procedimiento conservado en M6.
- Hallazgo: M5 mantiene el bloque textual «Técnicas para desarmar plásticos» y apartados 1.1–1.6 de las páginas 38–39, pero cuatro figuras del procedimiento ya fueron reubicadas en M6. El texto equivalente no se encontró en el HTML de M6.
- Evidencia: `Auditoria_imagenes_M5_MAN-IMG-M5-001.md`, sección MAN-M5-CONT-001.
- Acción propuesta para la fase autorizada: trasladar el bloque textual 1.1–1.6 a M6 junto con las figuras, o documentar una separación editorial deliberada. Evitar duplicación.
- Restricción actual: no modificar HTML/CSS/JS/assets durante la etapa de auditoría visual.
- QA: el workflow general `48130173808` falló en `chromium-responsive` (149 ejecuciones, 84 incidencias); se requiere diagnóstico y ejecución focalizada posterior para M5/M6.

## MAN-M6-VISUAL-002 — composición de figuras e icono amarillo
- Estado: CERRADO — composición de las figuras e icono amarillo cotejados con páginas fuente 38–39 y capturas web 390/1440 px.
- Resultado: la disposición actual reproduce el orden y la relación espacial de las figuras fuente; el triángulo amarillo está junto a la nota de daños accidentales y el rojo permanece en la advertencia eléctrica.
- Evidencia: `Auditoria_imagenes_M6_MAN-IMG-M6-001.md`, sección MAN-M6-VISUAL-002.
- Evidencia: run `48162724041`, artifact `qa-m6-visual-477` ID `16219190560`; PASS en siete viewports. Capturas 390/1440 px inspeccionadas.
- Se cierra el alcance visual de MAN-M6-VISUAL-002. No se modificó HTML/CSS/JS durante el cotejo.

## Aclaración MAN-M5-CONT-001
- M6 sí contiene la versión reorganizada del contenido conceptual de desmontaje en 6.1 y 6.2. El hallazgo es la duplicación porque M5 conserva el bloque original 1.1–1.6.
- Acción propuesta: mantener la versión organizada de M6 y retirar la repetición de M5 en fase autorizada.
- Se añadió metatexto en M5 línea 266 («Este manual no recomienda…») para reformulación directa, conservando la advertencia técnica.

## MAN-M7-VISUAL-011 — orden de vistas del relé GV58LAU
- Estado: COMPLETADO — orden conjunto → lateral → inferior implementado en M7.
- Hallazgo: orden web actual inferior → lateral → conjunto; la fuente p.45 presenta conjunto → lateral → inferior. Las tres figuras no están agrupadas como secuencia común.
- Acción propuesta: reordenar y agrupar las tres imágenes en una secuencia accesible/responsive.
- Evidencia: `Auditoria_imagenes_M7_MAN-IMG-M7-001.md`, sección MAN-M7-VISUAL-011.

## MAN-M7-EDIT-001 — metatexto en captions de M7
- Estado: COMPLETADO — captions y alt descriptivos implementados en M7.
- Hallazgo: referencias editoriales a la fuente y captions «referencia visual» en varias figuras de M7.
- Acción propuesta: redactar captions directos que describan lo mostrado; conservar advertencias técnicas y limitaciones de compatibilidad.
- Evidencia: `Auditoria_imagenes_M7_MAN-IMG-M7-001.md`, sección MAN-M7-EDIT-001.

## MAN-M8-EDIT-001 — metatexto editorial en diagnóstico
- Estado: COMPLETADO — metatexto retirado y lectura puntual conservada como ejemplo en M8.
- Hallazgo: M8 contiene «En la configuración descrita en este manual» y «La fuente documenta una lectura puntual…».
- Acción propuesta: reformular directamente las condiciones técnicas, conservar la limitación de que 0,58 mA es un ejemplo puntual y no una especificación universal.
- Evidencia: `Auditoria_MAN-M8-VISUAL-001.md`, sección MAN-M8-EDIT-001.
- Nota QA: MAN-M8-VISUAL-001 completada con Chromium PASS en siete viewports; la tarea editorial no bloquea el cierre visual.

## MAN-M9-EDIT-001 — metatexto editorial en casos especiales
- Estado: COMPLETADO — referencias editoriales retiradas y criterios técnicos conservados en M9.
- Hallazgo: referencias a «la fuente disponible», «La fuente establece» y «normas del manual» en M9.
- Acción propuesta: mantener solo criterios técnicos validados y expresarlos directamente; referir el procedimiento operativo aplicable cuando corresponda.
- Evidencia: `Auditoria_MAN-M9-VISUAL-001.md`, sección MAN-M9-EDIT-001.
- QA visual MAN-M9-VISUAL-001: PASS; la tarea editorial no bloquea el cierre visual.

## MAN-M10-SOURCE-001 — conciliar contenido de M10 con la fuente
- Estado: PARCIAL — glosario duplicado retirado de M10 y centralizado en M1; sigue abierta la trazabilidad de los apartados de fabricantes.
- Hallazgo: el glosario web de 19 entradas duplicaba el glosario de M1; los 14 términos originales, incluida «Pruebas de Plataforma», están en M1. El bloque duplicado 10.4 ya se retiró de M10. La trazabilidad de los apartados de fabricantes continúa abierta. Los apartados de fabricantes no se localizaron con esos títulos en el HTML fuente consultado.
- Acción propuesta: conciliar el glosario y documentar qué apartados de fabricantes son ampliaciones aprobadas de la versión web.
- Evidencia: `Auditoria_MAN-M10-VISUAL-001.md`, sección MAN-M10-SOURCE-001.

## MAN-M10-EDIT-001 — control documental dentro del manual de consulta
- Estado: COMPLETADO — historial trasladado a gestión y sección 10.5 retirada de M10.
- Hallazgo: sección 10.5 y tabla de versiones describen el historial editorial del PDF y del sitio web.
- Acción propuesta: trasladar el historial al registro de gestión/versionado o retirarlo del contenido formativo web.
- Evidencia: `Auditoria_MAN-M10-VISUAL-001.md`, sección MAN-M10-EDIT-001.
- QA responsive M10 aprobado; estos pendientes son de contenido/editorial.

## MAN-M11-SOURCE-001 — trazabilidad documental ST-907
- Estado: COMPLETADO — fuente ST-907 recuperada y cotejada.
- Fuentes: `GPS Tracker ST.pdf/.docx`, recuperadas del paquete de trazabilidad.
- Se confirmaron el uso en vehículos financiados por CrediQ, compatibilidad GV58LAU/GV310LAU, alimentación +12 V/GND, ubicación oculta y separada, prefijo R2 para IMEI/SIM y prueba de Monitoreo limitada a ubicación.
- El pinout se corrigió: pin 85 no se utiliza; pin 30 y 87a no tienen función especificada en el texto fuente. El diagrama web con asignación incorrecta se retiró del HTML.
- Pendiente visual independiente: fotografía frontal/posterior original no integrada (MAN-M11-VISUAL-001).
## MAN-M11-EDIT-001 — metatexto ST-907
- Estado: COMPLETADO — alcance operativo expresado directamente en M11.
- Hallazgo: «Este módulo reúne únicamente…» y «la nota de la fuente indica…».
- Acción propuesta: expresar directamente las condiciones operativas y eliminar referencias a la estructura del manual o procedencia documental.
- Evidencia: `Auditoria_MAN-M11-VISUAL-001.md`, sección MAN-M11-EDIT-001.
- QA visual M11 anterior invalidado tras corregir el pinout y retirar el diagrama incorrecto; repetir en la versión actual. La foto frontal/posterior del Word fuente sigue pendiente.

## MAN-M12-SOURCE-001 — trazabilidad de la guía OEM JC371
- Estado: COMPLETADO — guía OEM JC371 localizada y cotejada mediante el paquete de extracción de fuentes.
- Se verificaron las secciones 2.1, 4.1–4.7, 5 y 6.1 contra `Dashcam_JC371_Manual_v2.pdf/.docx`. La web contiene los escenarios de SIM/IMEI y el prefijo `Dash`; también conserva las advertencias de vehículos gasolina, OBD2, cámaras opcionales y accesorios no instalables.
- La figura de limpiaparabrisas es parte de la fuente OEM (imagen 20) y está colocada junto al paso de selección de ubicación; su alt ya describe el contenido real.
- El diagrama de 4.3 también aparece en la fuente OEM (imagen 8) y está rotulado JC450. Se conserva con advertencia de verificación del arnés/variante.
- La contradicción de ubicación (zona inferior central frente a zona superior detrás del retrovisor) existe en la propia fuente; la web la señala sin elegir por suposición.
- Mitigación parcial de privacidad: la vista web oculta datos personales, vehiculares y seriales mediante SVG, pero el original sigue accesible en assets. Para cerrar MAN-M12-PRIVACY-001 se requiere reemplazo/retirada binaria segura o confirmar que los datos son ficticios.
- Evidencia: `Auditoria_MAN-M12-VISUAL-001.md` y paquete `fuentes-texto-trazabilidad`/`fuentes-extraidas`.

## MAN-M12-IMG-001 — alt genéricos y no descriptivos
- Estado: COMPLETADO — 18 descripciones alternativas actualizadas tras inspeccionar los recursos originales; se eliminaron los alt genéricos.
- Hallazgo: 18 descripciones alternativas fueron corregidas tras inspeccionar los recursos: se sustituyeron alt genéricos, títulos de sección e instrucciones extensas por descripciones visuales.
- Acción propuesta: describir el contenido visual real de cada imagen.
- Evidencia: `Auditoria_MAN-M12-VISUAL-001.md`.

## MAN-M12-IMG-002 — alt duplicados y logotipo
- Estado: COMPLETADO — se individualizaron alt repetidos de los pasos 5 y 7 y se conservó el alt descriptivo del logotipo.
- Hallazgo: los alt repetidos de los pasos 5 y 7 se individualizaron; el logotipo Tracklink conserva una descripción breve y propia.
- Acción propuesta: individualizar los alt y describir el logotipo o marcarlo decorativo si corresponde.
- Evidencia: `Auditoria_MAN-M12-VISUAL-001.md`.


## Fase de implementación MAN-IMPL-M2-M12-001 — inicio 2026-12-08

- Plan: `documentos/gestion/Plan_IMPLEMENTACION_CORRECCIONES_M2-M12_001.md`.
- Orden obligatorio: M2, M3, M4, M5, M6, M7, M8, M9, M10, M11 y M12.
- Requisito transversal: orden de texto, pasos, imágenes y diagramas fiel al PDF/Word o `manual.html`; el responsive puede cambiar el apilado, nunca invertir la secuencia fuente.
- Verificación: revisión manual focalizada de código y recursos, comparación con respaldo exacto, diff y Code Review manual. Evitar suites largas y no depender de Actions para avanzar.

### M2 — MAN-M2-PERIF-QA-001 / ubicación del micrófono
- Estado: COMPLETADO — cotejo con Word Part VI y Part VII.
- Parte VI confirma compatibilidad y cableado; Parte VII especifica las dos ubicaciones recomendadas: esquina superior izquierda del parabrisas y panel central de la luz de cabina.
- Las dos imágenes web coinciden con las imágenes originales de Part VII y mantienen su orden. El texto web recoge los criterios de captación, ocultamiento, fijación, solicitud del cliente y confidencialidad.
- Se conserva la advertencia de que son ubicaciones de referencia: verificar la marca/modelo/año y las zonas de despliegue de airbags antes de instalar.
- No se requieren cambios adicionales en las siete galerías/18 figuras.
- Auditoría: `Auditoria_MAN-M2-PERIF-001.md`.
### M3 — MAN-M3-VIS-005 / recepción
- Estado: IMPLEMENTACIÓN APLICADA; QA renderizado pendiente.
- PDF p.23 y Word Parte III confirman dos fotografías independientes; se recuperaron mediante recortes SVG y se alineó el texto a los dos pasos fuente.
- MAN-M3-VIS-009 quedó resuelto con PDF p.34 y Word Parte III: el brillo del probador es una referencia aproximada; se recuperaron las dos fotos comparativas y se eliminó la prohibición absoluta.
- La auditoría visual estática no equivale a aprobación del render; repetir QA en escritorio y móvil para validar los cuatro recortes SVG y el flujo responsive.


## Implementación productiva MAN-IMPL-M2-M3-001 — 2026-12-08

- Estado: IMPLEMENTADO / verificación manual de código realizada.
- Registro: `documentos/gestion/Implementacion_MAN-IMPL-M2-M3-001.md`.
- M2: `modulos/modulo2.html`, §2.3.3. Se añadió advertencia de seguridad para no universalizar las ubicaciones de micrófono y exigir validación OEM de zona y recorrido frente a airbags. Se conservaron seis figuras de la galería y su orden. Commit `50e0cb5f33cc95a709a8c61f95ea39f1907babe8`.
- M3: `modulos/modulo3.html`, §3.1.7. Se explicitó la comprobación de testigos en posición de ignición antes de arrancar; Smart Key continúa condicionado al manual OEM de variante exacta y se conserva el registro posterior de testigos. Commit `e5589b846747cef739171e12287e8e6087763524`.
- Verificación manual: M2 nota antes de galería; dos imágenes de ubicación permanecen en orden; 18 figuras M2. M3 comprobación → arranque → registro posterior; diagramas de batería serie antes de paralelo. Sin suite larga; no se declara PASS automatizado nuevo.
- Pendientes abiertos: aprobación OEM de la ubicación concreta del micrófono; decisión técnica sobre probador de línea M3/M5; contraste Word Parte III para composición de recepción.
- Siguiente: continuar con revisión e implementación M4, sin omitir M2/M3 pendientes bloqueados.

## Implementación productiva M4–M6 — MAN-IMPL-M4-M6-001 — 2026-12-08

- Registro: `documentos/gestion/Implementacion_MAN-IMPL-M4-M6-001.md`.
- M4: implementada limpieza de metatexto y aclaración de ubicación protegida con acceso para mantenimiento. 27 imágenes preservadas. Commit `71905757058015822ca736404d8ed2ff4b0d2a73`.
- M5: retirado el bloque procedimental duplicado de desmontaje; las herramientas plásticas siguen identificadas y en orden. Se eliminó la duplicación de advertencia de batería y metatexto. 29 imágenes preservadas. Commit `f9006f5ce216500c87890d5e06c8efa640162d10`.
- M6: incorporado almacenamiento de piezas, registro fotográfico de orientación y nota de daños accidentales con icono amarillo; se conserva el icono rojo de riesgo eléctrico. Commit `fe4bbaf898eb88a83258ad29d249d9b6acbe6812`.
- Revisión manual: metatexto M4 intervenido ausente; M5 sin bloque de procedimiento duplicado; M6 imágenes 13→15→16 y nota amarilla después de la secuencia.
- No se ejecutaron suites largas ni se declara PASS automatizado nuevo.
- Siguiente: M7.

## Implementación productiva M7–M12 — MAN-IMPL-M7-M12-001 — 2026-12-08

- Registro: `documentos/gestion/Implementacion_MAN-IMPL-M7-M12-001.md`.
- M7: secuencia GV58LAU reordenada conjunto→lateral→inferior, agrupada y con captions descriptivos; 59 imágenes preservadas. Commit `20c3d95ef7651d9a2c0868ee0277187040d26b6f`.
- M8: lectura puntual 0,58 mA redactada como medición registrada, sin metatexto. Commit `0e8131e23dc947ebc54bcccb323e4a87427f019d`.
- M9: corregido cierre estructural de paneles y retirado metatexto de reactivación; estructura manual verificada 24/24 div. Commit `f464b2630bbd595e2eaf4b57cc10efb9410fdd9e`.
- M10: historial editorial trasladado a `documentos/gestion/Historial_versiones_manual.md`; retirado acordeón 10.5 del módulo técnico. Commit M10 `9fad5aca2d5ed5e15ec29ffed88ba2530cb26bad`.
- M11: alcance ST-907 redactado directamente; pruebas de Monitoreo limitadas a ubicación. Commit `a400b39a451a3c0868d189e1b40d6c3a6ddcf711`.
- M12: alt del logotipo corregido y metatexto final reformulado; 28 imágenes preservadas. Commit final `3dc231551c52e43ebcf60f9a709eaa3aba0d4fb2`.
- Verificación manual estática de orden, conteos, atributos y estructura. Sin suites largas ni PASS automatizado nuevo.
- Pendientes residuales: validación OEM de contenido JC371; cotejos integrales de figuras/orden que sigan abiertos en auditorías.


## MAN-M5-SRC-001 / MAN-M5-EDIT-002 — precisión de cotejo de imágenes y metatexto (2026-12-08)

- Fuente HTML `manual.html` renderizada: páginas 35 y 36. Se corrige la trazabilidad del diagrama coaxial/fibra óptica a p.35 (no p.36). La foto del arnés p.35 está en M5; la figura del relé ProLink se corresponde con M7.
- Página 36: conectores amarillos y cables entrelazados coinciden con `m2_prevencion_de_corto_circuito_9.png` y `_10.png` en M5.
- M5 §Identificación de Cables contiene «Aunque este tema se detallará más adelante» y «puedes observar»; se registra como revisión editorial, sin cambiar el contenido durante la auditoría.
- Estado: ABIERTO hasta completar comparación con captura web de M5 en escritorio/móvil y decidir el tratamiento editorial conforme a la fuente.


## MAN-M5-SRC-001 — avance de cotejo de fuentes M5 (2026-12-08)
- Páginas fuente 35–36 renderizadas e inspeccionadas. Se corrigió la referencia del diagrama coaxial/fibra a p.35; conectores amarillos y cables entrelazados de p.36 coinciden con recursos M5.
- Pendiente: captura web M5 de escritorio/móvil y cierre del cotejo visual; MAN-M5-EDIT-002 permanece abierto para revisión editorial.


## MAN-M5-IMG-002 / IMG-003 / ICON-001 — diferencias visuales confirmadas (2026-12-08)

- Estado: ABIERTO para fase de corrección autorizada.
- Fuente p.35: diagrama coaxial/fibra después de la foto del arnés; web M5 los presenta en orden inverso. La foto del relé se distribuye en M7.
- Fuente p.36: los conectores amarillos y cables entrelazados están presentes en M5; el icono fuente es amarillo y el bloque web usa rojo, pendiente de clasificación conforme a la norma iconográfica.
- M5 conserva cinco secuencias con scroll horizontal. En 390 px el ancho visible es 308 px y los grupos alcanzan 681–1992 px de contenido; cuatro grupos también exceden 988 px a 1440. 29 imágenes cargadas, cero rotas/alt ausentes y cero overflow global.
- Capturas web: artifact `qa-visual-manual-477`, ID `16218987177`, viewports 390/1440 px. Fuente renderizada: `manual020.png`, `manual035.png`, `manual036.png`.
- MAN-M5-EDIT-002: «Aunque este tema se detallará más adelante» y «puedes observar» en §Identificación de Cables; revisar en fase editorial sin retirar contenido fuente por suposición.

## MAN-QA-EXPECTATIONS-002 — discrepancias de suite global run 48162724041

- Estado: ABIERTO — investigación de expectativas y evidencia, sin cambios productivos.
- Run 48162724041 terminó FAIL con 149 ejecuciones y 57 incidencias. Los fallos se agrupan en M3 (24, tres expectativas de límites de formularios/infografías repetidas en ocho viewports), M6 (8, dos imágenes no alcanzan altura fija 260 px), M7 (24, expectativas antiguas de agrupación e inventario más secuencia GV58LAU con scrollWidth mayor al contenedor) y M10 (1, falta de indicación visible de scroll).
- Un error de consola adicional proviene del reproductor externo YouTube (`compute-pressure` no permitido); debe distinguirse de errores locales.
- Las pruebas focalizadas M2/M3/M4/M6/M7/M8/M9/M12 y navegación/teclado reportaron PASS, pero no sustituyen la investigación de las 57 incidencias. Comparar cada expectativa con la fuente y el DOM/captura antes de decidir si es test obsoleto o defecto real.


## MAN-M7-IMG-002 — composición de la secuencia GV58LAU (2026-12-08)

- Estado: ABIERTO para fase de corrección autorizada.
- La fuente p.45 muestra una foto ancha del conjunto arriba y dos detalles debajo. La web mantiene el orden correcto, pero a 1024/1440 px pone las tres figuras en una sola fila con scroll horizontal: 2241 px de contenido frente a 575/988 px disponibles. A 390 px se apilan correctamente.
- Evidencia: artifact `qa-visual-manual-477` ID `16218987177`, `production-module-m7-390.png` y `production-module-m7-1440.png`; fuente `manual045.png`.
- Mantener orden conjunto → lateral → inferior; adaptar la composición de escritorio para reproducir la relación espacial de la fuente sin scroll horizontal.

## MAN-QA-EXPECTATIONS-002 — diagnóstico de run global 48162724041

- M3 (24 incidencias): tres aserciones repetidas en ocho anchos consultan límites/selectores de formulario e infografías que devuelven `null`/vacío en la estructura actual. La captura muestra los formularios y figuras presentes; el QA focalizado M3 pasa. Clasificar como expectativa posiblemente obsoleta, confirmar selectores antes de ajustar script.
- M6 (8 incidencias): dos imágenes panorámicas fuente (`m2_prevencion_de_corto_circuito_13.png` 1218×298 y `_16.png` 757×194) se renderizan a 268×66 y 268×69 en 390 px; el test espera altura fija 260 px. La proporción natural coincide con su formato horizontal, por lo que la aserción genérica no es válida.
- M7 (24 incidencias): dos aserciones esperan inventario/grupos antiguos (3 grupos en vez de cuatro grupos 4/3/2/4 y la figura Ford WEBP ya retirada); la tercera detecta un defecto real de composición del grupo GV58LAU en escritorio, registrado como MAN-M7-IMG-002.
- M10 (1 incidencia): falta la indicación visible de desplazamiento horizontal; pendiente inspección visual del bloque y de su tabla a 390 px.
- Error externo YouTube `compute-pressure` documentado como diagnóstico externo, no como excepción de JavaScript local.
- No modificar el manual ni relajar umbrales; actualizar solo las expectativas comprobadas como obsoletas, con respaldo y revisión del script.


## MAN-QA-EXPECTATIONS-002 — M10/390 (2026-12-08)
- El único fallo global de M10 exige un indicador de desplazamiento horizontal, pero el HTML actual tiene tres acordeones, cero imágenes y cero tablas; el reporte confirma `tables=[]`, `tableScrollHints=[]`, `horizontalOverflow=false`.
- La captura `production-module-m10-390.png` muestra el contenido completo sin scroll horizontal. Clasificación: aserción obsoleta; no modificar M10 productivo.


## MAN-M11-IMG-002 — fotografía original de dispositivo/arnés no representada (2026-12-08)

- Estado: ABIERTO para fase de corrección autorizada; se corrige el cierre anterior de paridad visual completa.
- Word `GPS Tracker ST.docx`: imagen2 (500×500 px) muestra el dispositivo y el arnés en una composición combinada; está repetida en párrafos 6 y 14. PDF p.1: dos fotografías separadas, dispositivo 330×196 px y arnés 462×225 px.
- Web M11 usa `st907_dispositivo_interno.png` (189×320 natural) y `imagen st907_referencia_arnes2.png` (diagrama de pines 2155×1450), no las fotografías originales. `st907_dispositivo_interno.jpeg` y `st907_referencia_arnes.webp` existen en assets pero no están referenciados; verificar identidad y ubicación antes de implementar.
- Capturas `production-module-m11-390.png` y `production-module-m11-1440.png`, artifact 16218987177. Cuatro imágenes cargadas, cero rotas/alt ausentes/overflow; no certifica equivalencia visual.
- No sustituir la foto del arnés por el diagrama ni eliminar el diagrama: conservar la función técnica del diagrama y recuperar la fotografía fuente correspondiente. Confirmar si la repetición Word de imagen2 debe mantenerse una o dos veces.


## MAN-QA-EXPECTATIONS-003 — M12/accordion count (2026-12-08)
- El traslado del glosario añadió un acordeón: 20 reales frente a 19 esperados en `scripts/qa/visual-m12.cjs` (360/390/768/1366 px).
- Artifact `qa-visual-render-m12-dashcam-16` ID `16219257121`; cuatro capturas generadas. El job de estructura y figuras M12 pasó; la tabla del glosario aparece al final sin overflow.
- Ajuste de expectativa pendiente; no revertir el glosario ni cambiar HTML durante la auditoría.


## MAN-M3-EDIT-001 / MAN-M3-EDIT-002 — hallazgos adicionales (2026-12-08)

- Se confirman dos pares de encabezados duplicados: 3.1.2 (Formularios de recepción / Formulario de Orden de Trabajo) y 3.1.3 (Registro de la Orden de Trabajo / Aproximación inicial con el cliente). No renumerar hasta resolver jerarquía.
- La fuente Word Parte III usa secciones 9–12 y no una numeración 3.1.x; usar correspondencia temática/orden para definir la numeración web.
- M3 §3.1.8 contiene el metatexto «Para evitar duplicar esa lista… elementos específicos … indicados en la fuente», no localizado en Word Parte III. Debe reformularse en fase editorial sin perder los elementos técnicos.
- Estado: ABIERTO para corrección autorizada; sin cambios productivos durante la auditoría.


## MAN-M8-EDIT-002 / MAN-M9-EDIT-002 — metatexto residual (2026-12-08)

- M8 mantiene cuatro referencias editoriales: «En la configuración descrita en este manual», «documentación de los modelos de este manual», «lectura de referencia incluida en la fuente» y «La fuente menciona una nueva medición». Preservar los datos y las advertencias; reformular sin aludir a la estructura o procedencia del contenido.
- M9 conserva «la fuente disponible no define un formato completo de mensaje». Reemplazar por una instrucción directa al procedimiento interno vigente, sin inventar un formato.
- Estas frases no se localizaron en los Word de fuente Parte V–VII. Estado ABIERTO para corrección autorizada.


## MAN-M5-SRC-002 — implementación de orden de figuras (2026-12-08)
- Backup exacto de `modulos/modulo5.html`: blob `9492b14a28d55b09330251de45e49d065516e04f`.
- Reordenada la pinza de corte diagonal antes de la composición de herramientas (Word Parte II image4→image5); foto de arnés antes del diagrama coaxial/fibra, y diagrama después de estructura/conector/color; cables trenzados antes de conectores amarillos (Word Parte III image21→image22 e image24→image25).
- El texto se conserva: multiconjunto de tokens normalizados idéntico. QA visual pendiente.
- `manual020.png` se retira como evidencia M5: es el formulario de M3. Fuentes válidas: Word Parte II/III, artifacts `16214736516` y `16213456590`.


## MAN-M11-IMG-002 — fotografía fuente añadida (2026-12-08)
- Backup `modulos/modulo11.html`: blob `5d028464557f6e45ca16f10a2675da4a00f9760f`.
- Se añadió `st907_referencia_arnes.webp` (composición Word dispositivo+arnés) después de la introducción y antes de 11.1. La imagen fuente Word estaba repetida dos veces; se muestra una sola vez en web para evitar duplicación.
- Se conserva la vista interna adicional y el diagrama de pines; no se sustituyen entre sí. QA visual pendiente.
- La exposición pública del formulario de orden de trabajo sigue pendiente de anonimización/decisión.


## MAN-M11-IMG-002 — corrección de alcance (2026-12-08)
- Se retiró `st907_referencia_arnes.webp` del HTML porque procede del documento complementario `GPS Tracker ST`, no de las fuentes autorizadas para esta auditoría.
- El dispositivo y diagrama de conexiones ya están representados con recursos que corresponden al Manual Borrador. Se conserva el archivo de imagen en assets sin referencia productiva.
- HTML restaurado byte a byte al blob previo `5d028464557f6e45ca16f10a2675da4a00f9760f`; QA posterior pendiente.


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
