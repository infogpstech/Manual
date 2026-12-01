

### MAN-CP-UX-AUD-151 — GitHub Pages y estado de M3/M4
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- GitHub Pages run 46740883106, commit de código 3a3ad3205a936cd668036052b94b1f65ab3fb787: build/deploy SUCCESS.
- El commit 226253dbfa938eb07dc04968a1b34ca26396d298 añade únicamente documentación; no cambia los módulos.
- MAN-UX-EDT-141 y MAN-UX-EDT-142: implementación y revisión estática completadas; Pages SUCCESS; prueba real de navegador responsive/teclado sigue pendiente.
- Sin prueba visual afirmada. main permanece intacta.


### MAN-CP-UX-AUD-152 — inicio de triage no invasivo M8
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 9ecffbf5aeca8517110bd67b542a407ed9f1cc97.
- Tarea MAN-UX-EDT-143 / UX038, subfase M8 de MAN-UX-CONT-089.
- M8 actual: tabla con dos síntomas; Parte VII añade flujo general y otros síntomas de instalación/servicio.
- Respaldo exacto M8: blob edd42d335e336298392c93bc72ee5c87fc104ff9.
- Exclusiones: sin pasos de corte, relay, fusibles, restauración de circuitos, corriente en serie, alimentación temporal por ignición o procedimientos de batería hasta revisión técnica. No usar ±0,60 mA como umbral universal.
- Sin cambios HTML. Siguiente: incorporar flujo de triage no invasivo y tabla por síntoma, luego comparar y revisar.


### MAN-CP-UX-AUD-153 — triage no invasivo M8
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit: 16fc2c17847c038eb76d9da43443361f0fa00438.
- M8 incorpora flujo inicial de seis pasos y tabla con ocho síntomas/primeras verificaciones seguras.
- Se excluyen procedimientos eléctricos detallados, fusibles, relés, cortes, restauración, corriente en serie, alimentación por ignición y pruebas de batería.
- Revisión estática: 5 IDs, 0 duplicados, 0 desbalances de etiquetas; 9 filas HTML (encabezado + 8 síntomas).
- GitHub Pages y navegador real pendientes; MAN-UX-EDT-143 permanece abierta hasta build y pruebas.


### MAN-CP-UX-AUD-154 — build Pages M8
- GitHub Pages run 46742053769: build/deploy SUCCESS para commit 16fc2c17847c038eb76d9da43443361f0fa00438.
- M8: flujo de triage y tabla de ocho síntomas desplegados correctamente.
- Prueba real de navegador responsive/teclado pendiente. MAN-UX-EDT-143 sigue abierta hasta completar QA visual autorizado.


### MAN-CP-UX-AUD-155 — inicio de evaluación de factibilidad M9
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 05b46cca11f3b0aeaf87363504b079e0aae31eff.
- Tarea MAN-UX-EDT-144 / UX039. Alcance: factibilidad previa para vehículos especiales y límites de intervención.
- Fuentes: Parte V §6.5.1–6.5.2; Parte VI §6.5.6; Parte VII §11.
- M9 actual: advertencia HV y caso de parabrisas térmico; falta evaluación general de factibilidad.
- Respaldo exacto M9: blob 67a5f7872ec32f4f658a6fb7ea8ab835b10a932a.
- Exclusiones: sin métodos de bloqueo, conexiones Push Start, corte de bomba, pinouts, voltajes, modelos restringidos ni intervención HV.
- Sin cambios HTML. Siguiente: añadir criterios generales de evaluación y suspensión, y comparar contra el respaldo.


### MAN-CP-UX-AUD-156 — inicio de normalización de M10
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 61ba35d91de85e16a7cd24e0879c18119f8aeafe.
- Tarea MAN-UX-EDT-145 / UX040. Se auditan afirmaciones VAG, Toyota/Lexus y BMW/Mini frente a Partes V–VII.
- No se localiza respaldo OEM para gestión de energía/sleep VAG, DC/DC/arranque auxiliar Toyota/Lexus ni tiempo de 15–20 min BMW/Mini.
- Parte V solo contiene referencia a bomba temporizada en algunos vehículos europeos; Parte VI §6.5.6 exige método comprobado para vehículos de alta gama; Parte VII §11 exige detener y consultar si falta información.
- Respaldo exacto M10: blob 1b85816a3525fa4df7f8284d0270ea34745cf688.
- Sin cambios HTML. Siguiente: sustituir afirmaciones no verificadas por criterios generales de validación OEM, sin agregar procedimientos.


### MAN-CP-UX-AUD-157 — M9 factibilidad y Pages
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit: 61ba35d91de85e16a7cd24e0879c18119f8aeafe.
- M9 incorpora evaluación de factibilidad y límites de suspensión/escalamiento; sin métodos de bloqueo ni procedimientos HV.
- Comparación inversa PASS; 6 IDs, 0 duplicados, 0 desbalances de etiquetas.
- GitHub Pages run 46742798746: SUCCESS. Navegador real pendiente.

### MAN-CP-UX-AUD-158 — normalización M10
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit: 5828ffa0c760f8d182377117331f84cae02bf0d3.
- Se sustituyen tres afirmaciones de fabricante sin respaldo OEM por criterios generales de consulta documental específica y no generalización.
- Comparación inversa PASS; 7 IDs, 0 duplicados, 0 desbalances de etiquetas. Sin nuevos procedimientos técnicos.
- GitHub Pages y navegador real pendientes.


### MAN-CP-UX-AUD-159 — build Pages M10
- GitHub Pages run 46743132684: build/deploy SUCCESS para commit 5828ffa0c760f8d182377117331f84cae02bf0d3.
- M10: afirmaciones sin respaldo sustituidas por cautelas generales OEM; despliegue exitoso.
- Prueba real responsive/teclado pendiente.


### MAN-CP-UX-AUD-160 — inicio de precisión de desmontaje M6
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: aa3c1c0a4d2d9bd5b599d1b285cb39f771ddb24b.
- Tarea MAN-UX-EDT-146 / UX041. M6 §6.2 requiere corregir «fuerza firme y constante» por presión suave, uniforme y gradual.
- Parte III §1.5 respalda apagar el vehículo antes de desconectar conectores periféricos y registrar su orientación; §1.6 respalda almacenamiento ordenado de piezas/tornillos/clips y reporte de daños.
- Respaldo exacto M6: blob ea5f17faaf0a8752d6092e9fdc2f385e300fa42e.
- Restricción: no recomendar desconexión de batería ni agregar procedimientos eléctricos.
- Sin cambios HTML. Siguiente: aplicar corrección acotada y revisar contra respaldo.


### MAN-CP-UX-AUD-161 — M6 desmontaje
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit: 61588526cfedc667cd3fcfbe404b8b47a175eb61.
- §6.2 corregido a presión suave/uniforme/gradual; conectores: vehículo apagado, revisar orientación/seguro, no tirar de cables, referencia fotográfica.
- Nuevo acordeón 6.5: almacenamiento ordenado y reporte inmediato de daños.
- Comparación inversa PASS; 9 IDs, 0 duplicados, 0 desbalances de etiquetas. Sin CSS/JS/medios/IDs existentes.
- No se añadió recomendación de desconectar batería ni procedimiento eléctrico. Pages y navegador real pendientes.


### MAN-CP-UX-AUD-162 — integridad de archivos de tareas
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Base: b059ea0bcc2106bfc318d85a73fd99bde8a0d518.
- Tareas_activas_4.md restaurado desde blob original 9a1c9e135ae2235c9ea2848aee6f2c21c946d00e (9,827 caracteres).
- Tareas_activas_3.md normalizado a 6,096 caracteres, con MAN-UX-EDT-141/142 una sola vez.
- Nuevos archivos: Tareas_activas_5.md (5,382 caracteres) y Tareas_activas_6.md (4,274 caracteres) para UX038–UX041.
- Duplicados eliminados; registros preservados. Sin cambios HTML.


### MAN-CP-UX-AUD-163 — build Pages M6
- GitHub Pages run 46744136947: build/deploy SUCCESS para commit 61588526cfedc667cd3fcfbe404b8b47a175eb61.
- M6: corrección de desmontaje y acordeón de almacenamiento desplegados correctamente.
- Prueba real responsive/teclado pendiente.


### MAN-CP-UX-AUD-164 — corrección de referencia Pages M6
- Run 46744136947 concluyó SUCCESS para el commit desplegado b059ea0bcc2106bfc318d85a73fd99bde8a0d518.
- Ese commit incluye como ancestro el cambio funcional M6 61588526cfedc667cd3fcfbe404b8b47a175eb61.
- El run asociado directamente al commit 615885... fue cancelado; el build SUCCESS es el run del commit b059...


### MAN-CP-UX-INTRO-IMG-001 — inicio de recuperación de introducción e imágenes
- Fecha: 2026-12-01. Rama: `redesign/manual-ux-2026-11-30`.
- Se verificó la brecha: portada contiene solo un resumen; M1 no incluía la introducción original del PDF p. 5 y comenzaba con «Control documental y presaberes».
- Se recuperó artifact `fuentes-extraidas`, ID 15430556642 (132 MB; ZIP local 127 MB), con texto del PDF maestro y medios DOCX I–VII.
- Se inspeccionó visualmente la hoja de contacto de medios de Parte I: vehículos (image1), logotipo (image2), familia de equipos (image3/image5), GV75W (image4), etiquetas de equipos/pines GV300 (image6/image7), conectores de 16 pines (image8/image9), GV58LAU y leyenda de cableado (image11), etiqueta de cableado (image12), multímetro (image13), probador de línea (image14) y advertencia (image10); image1–14 y hdphoto1 suman 15 referencias. La ubicación definitiva de cada figura se decidirá cotejando la estructura DOCX y el HTML de cada módulo.
- Respaldos exactos de index, M1, CSS, Auditoría, Tareas_activas y checkpoint guardados en `documentos/gestion/respaldo/2026-12-01_MAN-UX-INTRO-IMG/` antes de la edición funcional.
- Auditoría MAN-UX-INTRO-IMG-001 registrada en `Auditoría.md`.
- Commit funcional `f0154bb2cd4a4cae7ff2438feacfb36ac84ceec3`: cuatro párrafos íntegros de introducción PDF p. 5 incorporados como sección visible en M1, antes del primer acordeón. Verificación estática: sección presente, texto inicial/final presente, orden correcto, 0 IDs duplicados.
- **Pendiente:** recuperar jerarquía completa de presaberes M1; cotejar las 14 imágenes gráficas de Parte I con módulos 1–3 y confirmar qué recursos ya están publicados; completar la matriz para las siete partes DOCX y PDF; inspección de todas las 79 figuras; prueba real responsive/teclado y Code Review. Beta sigue reservada para cuando no queden tareas de implementación.


### MAN-CP-UX-PRESABERES-002 — cierre de implementación de presaberes M1
- Fecha: 2026-12-01. Rama: `redesign/manual-ux-2026-11-30`.
- Tarea MAN-UX-PRESABERES-002: se recuperan los apartados DOCX Parte I §1.1–1.4 (definición de rastreo GPS, fundamentos, componentes del sistema y diferenciación de usos) y se insertan antes del material suplementario actual en el acordeón de presaberes.
- Commit funcional: `27ad18edce2881f300659e97d0f72a7cf6a4367f`; M1 blob `6930f0d7d15e40e23e0407bec4931270306ec667`.
- Respaldo exacto M1: `documentos/gestion/respaldo/2026-12-01_MAN-UX-PRESABERES-002/modulos__modulo1.html`, blob original `d43cc6d5cd886573de047c7fa82b4ed67e538f44`. También respaldados Auditoría, Tareas_activas, checkpoint y CHANGESLOGS antes de sus respectivas actualizaciones.
- Comparación inversa: PASS; se conservan introducción, control de versiones, SMS, GPS vs. rastreador, glosario y contenido posterior.
- Verificación estática: cuatro apartados presentes/en orden, 0 IDs duplicados, etiquetas HTML balanceadas. Code Review estático favorable: 0 blocking, 0 non-blocking, 0 nitpicks.
- Registro actualizado en Auditoría, Tareas_activas y CHANGESLOGS. No se ejecutó Beta ni se afirma prueba real de navegador o build Pages.
- Pendiente global: QA visual responsive/teclado y continuar cotejo de imágenes y demás brechas fuente. Siguiente: continuar la matriz de figuras DOCX Parte I y ubicar los recursos del multímetro/probador de línea en el módulo correcto, sin duplicar activos ni asumir correspondencias por nombre.


### MAN-CP-UX-TOOLS-003 — inicio de recuperación visual de herramientas M5
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- Se inicia MAN-UX-TOOLS-003 tras cerrar MAN-UX-PRESABERES-002. Auditoría de M5 confirma que el panel «Herramientas y Equipo de Medición» incluye probador de línea y herramientas manuales, pero no el multímetro digital que aparece como primera herramienta en DOCX Parte I, capítulo III.
- Inventario real de assets: existen seis imágenes m1_herramientas_necesarias_1.png–_6.png; M5 las referencia. La primera ya representa un probador de línea; las restantes son desarmadores y herramientas manuales. No existe asset de multímetro publicado ni referencia a uno en los diez módulos.
- La imagen fuente image13.png (multímetro) está en el artifact extraído; image14.jpeg (probador) ya está cubierto temáticamente por el asset de M5. No se crea una ruta a un recurso ausente ni se duplica el probador.
- Respaldo exacto de M5 creado antes de cambios: blob e09da122aa34692ce3a8252077be9fc3196543c6 en documentos/gestion/respaldo/2026-12-01_MAN-UX-TOOLS-003/.
- Auditoría MAN-UX-TOOLS-003 y tarea activa registradas. No se modifica código en esta fase.
- Próximo paso: resolver la transferencia íntegra de la imagen fuente o continuar con otra correspondencia de figuras verificable sin modificar recursos binarios ausentes. No agregar procedimientos eléctricos potencialmente peligrosos del texto fuente sin revisión técnica.


### MAN-CP-UX-TOOLS-003A — descripción segura del multímetro M5
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- Tarea MAN-UX-TOOLS-003A: se añade en M5 una descripción general del multímetro digital, antes del probador de línea, y una advertencia explícita contra el uso de escalas de resistencia o corriente en circuitos energizados.
- Commit funcional: d62cdbdbea9ceb654b50e00e2b43c62de42fc8b3; blob M5 cdc34271f74f29273bce366b814ca4bfd3cdc565.
- Respaldo exacto M5: blob e09da122aa34692ce3a8252077be9fc3196543c6. Comparación inversa exacta: PASS; retirar el único bloque insertado restaura byte por byte el respaldo.
- Verificación estática: 0 IDs duplicados, etiquetas HTML balanceadas, seis imágenes de herramientas preservadas y ninguna ruta nueva a imagen inexistente. Code Review estático favorable: 0 blocking, 0 non-blocking, 0 nitpicks.
- Auditoría, tarea activa y CHANGESLOGS actualizados. No se ejecutó build Pages ni QA de navegador.
- MAN-UX-TOOLS-003B sigue abierta: figura original image13.png, pendiente de confirmar derechos y transferir el recurso binario. Próxima actividad: continuar con el cotejo de las figuras fuente de Parte I y demás módulos, sin detener las tareas no bloqueadas por este recurso.


### MAN-CP-UX-IMG-MATRIX-004 — inicio de matriz visual Parte I
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- Se inicia el cotejo visual individual de las figuras de DOCX Parte I frente a assets y secciones HTML. Se inspeccionaron las referencias de M1, M2, M3 y M5 y el inventario de assets/images.
- M2 utiliza figuras de modelos GPS, conectores, GV58LAU y GV75W; la correspondencia es parcial/aparente y no se asigna cada imagen por nombre. Se detecta ambigüedad en image8/image9 del conector de 16 pines: el HTML solo referencia un asset de conector, pero debe confirmarse si contiene ambas vistas.
- Se detectan dos variantes de logotipo y queda pendiente establecer cuál corresponde a la fuente. Image10 (advertencia) podría estar cubierta por warning_icon.png; se mantiene como equivalencia no confirmada.
- Image13 multímetro no está publicada; la subfase textual 003A está completada y 003B sigue abierta. Image14 probador de línea ya tiene cobertura temática en M5.
- MAN-UX-IMG-MATRIX-004 auditada y registrada como tarea activa. Respaldos de Auditoría, Tareas_activas, checkpoint y CHANGESLOGS guardados antes de actualización.
- No se movieron ni añadieron imágenes. Próximo: completar inspección visual y trazabilidad de M2/M3, resolver correspondencias ambiguas y continuar con las partes restantes sin inventar destinos.


### MAN-CP-UX-IMG-MATRIX-004A — verificación visual M2/Parte I
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- Se inspeccionaron visualmente los recursos fuente image2–image12 y sus equivalentes publicados en assets/images.
- Confirmaciones: image8.png coincide con la composición de ambas vistas del conector publicada en m1_modelos_de_gps_y_sus_funciones_5.png; image9 e image10 son advertencias equivalentes a warning_icon.png; image6 coincide con el asset _6; image4 con _4; image5 con _3; image11 con _8; image12 con _11; image2 con logo_tracklink.png (referenciado en index.html). Image3 se cubre por _1 y _2.
- Pendientes: image7 (vista detallada GV300W, cobertura parcial), image1 (flota), hdphoto1.wdp (formato no inspeccionado), image13 (multímetro) e image14 (fotografía exacta del probador). La tarea MAN-UX-IMG-MATRIX-004 continúa abierta.
- Corrección del registro inicial: image8 es el conector; image9/image10 son advertencias. Auditoría.md rectificada y complementada.
- Respaldos exactos de Auditoría, Tareas_activas, checkpoint y CHANGESLOGS previos a esta actualización en documentos/gestion/respaldo/2026-12-01_MAN-UX-IMG-MATRIX-004A/.
- No se cambió código ni se alteraron recursos binarios; no hay cambios de imagen para revisar. No se ejecutó QA navegador ni Beta.
- Siguiente paso: continuar con la revisión de las imágenes de las siguientes partes DOCX y de los módulos de recepción/preinstalación; resolver en paralelo el formato WDP y la transferencia de assets originales pendientes.


### MAN-CP-UX-CUT-METHODS-005 — inicio de recuperación de métodos de apagado Parte V
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- Se cotejó el DOCX Parte V contra los módulos publicados. La fuente contiene los apartados 6.5.1–6.5.5: señal directa al botón Push Start (única/doble/positiva), corte por bomba de combustible, corte de ignición, bloqueo de arranque y métodos para motocicletas.
- M7 actualmente cubre configuración de relés y parte de identificación de conductores, pero no contiene los apartados detallados 6.5.1–6.5.5. M9 contiene criterios generales de casos especiales, pero no los procedimientos de la fuente.
- Se registró MAN-UX-CUT-METHODS-005 en Auditoría.md y Tareas_activas.md. Respaldos exactos de M7, M9 y documentación en documentos/gestion/respaldo/2026-12-01_MAN-UX-CUT-METHODS-005/.
- Se inspeccionó contacto visual de los 31 medios de Parte V. Incluyen diagramas de relé, fusileras, cableado, motocicletas, QR y advertencias; no se ha realizado aún correspondencia individual con módulos/assets.
- No se modificó código ni se incorporaron imágenes. La integración queda sujeta a revisión de seguridad técnica porque la fuente describe intervenciones en circuitos de encendido, combustible, BCM, CDI y Push Start que no deben generalizarse.
- Próximo: revisar el texto de cada subapartado 6.5.1–6.5.5 con criterio de seguridad, decidir distribución M7/M9 y cotejar las imágenes de Parte V antes de implementación. No ejecutar Beta.


### MAN-CP-UX-PARTV-IMG-006 — inicio de cotejo de imágenes Parte V
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- Se creó e inspeccionó contacto visual de los 31 medios extraídos de Manual Borrador_parte V.docx.
- M7 referencia actualmente siete imágenes: cinco de configuración de relé y dos relacionadas con empalmes/motocicleta. La presencia de 31 medios fuente no implica que deban insertarse todos; hay QR, diagramas, advertencias, fotos de casos y posibles duplicados.
- Se observó que image4, image18 e image23 son diagramas de relay con diferencias de terminales/textos; no se consideran equivalentes sin validación técnica. Las imágenes de fusileras, cableado y motocicletas se dejan pendientes de correspondencia individual. Los QR no se publicarán sin validar destino y permisos.
- MAN-UX-PARTV-IMG-006 quedó registrada en Auditoría.md y Tareas_activas.md. Respaldos exactos de Auditoría, Tareas_activas, checkpoint y CHANGESLOGS previos en documentos/gestion/respaldo/2026-12-01_MAN-UX-PARTV-IMG-006/.
- No se modificaron módulos ni assets. No se ejecutó QA navegador ni Beta.
- Próximo: completar cotejo visual de imágenes por sección fuente 6.5.1–6.5.5, relacionarlas con los assets m2_* existentes y separar los recursos que pertenecen a otras partes del manual.


### MAN-CP-UX-PARTV-IMG-006A — destinos QR extraídos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- Se decodificaron los QR de image10.png, image11.png, image12.png e image29.png del DOCX Parte V. Los cuatro resuelven a enlaces de YouTube; los destinos exactos constan en Auditoría.md.
- No se insertaron en el manual porque falta verificar disponibilidad, contenido real de cada video y autorización de distribución interna.
- Respaldos exactos de Auditoría, Tareas_activas, checkpoint y CHANGESLOGS previos en documentos/gestion/respaldo/2026-12-01_MAN-UX-PARTV-IMG-006A/.
- MAN-UX-PARTV-IMG-006 continúa abierta; no se alteraron assets ni módulos.
- Siguiente: cotejar las imágenes fotográficas y diagramas de Parte V con los assets publicados y validar los cuatro videos antes de decidir si se conservan los QR.


### MAN-CP-UX-TOOLS-DETAIL-007 — uso correcto y precauciones de herramientas M5
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- Tarea MAN-UX-TOOLS-DETAIL-007: se añaden bloques de uso correcto y precauciones para desarmadores, cutter, pelacables y remachadora en M5, basados en DOCX Parte II.
- Commit funcional: d9602de1af204e228323fd00f19d7f8b9ce24728; corrección de pelacables: 47584f0f5c8674529c7a6b0d86ad8586a96a9b9d; blob final M5 b6117bed414812f3879e522b51dc37dec3d2d249.
- Respaldo exacto M5: cdc34271f74f29273bce366b814ca4bfd3cdc565 en documentos/gestion/respaldo/2026-12-01_MAN-UX-TOOLS-DETAIL-007/.
- Comparación inversa: PASS; retirar los cuatro bloques agregados restaura byte por byte el respaldo. Verificación estática: 0 IDs duplicados, etiquetas HTML balanceadas, seis imágenes existentes preservadas. Code Review estático favorable: 0 blocking, 0 non-blocking, 0 nitpicks.
- Auditoría, Tareas_activas y CHANGESLOGS actualizados. No se afirma QA de navegador ni build Pages.
- Próximo: continuar con la revisión editorial de los contenidos de recepción del vehículo en DOCX Parte II frente a M3 y su matriz de imágenes. Mantener QA/Beta para la fase final.


### MAN-CP-UX-RECEPTION-008 — cierre de recepción del vehículo M3
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- Tarea MAN-UX-RECEPTION-008: M3 solicita llaves/control y documentos de identificación del vehículo; incorpora el aseguramiento del área de trabajo; distingue el procedimiento de encendido con llave mecánica y Smart Key según DOCX Parte II.
- Commit funcional: 983a17eeae5af89225a95ffaa54a24f0de42e04b; blob M3 b8fbcc451c257f4f72717790eb32787bea5bc7bd.
- Respaldo exacto M3: effac4bb0a0086f22d79bf775b9fd8a3912ff59b en documentos/gestion/respaldo/2026-12-01_MAN-UX-RECEPTION-008/.
- Comparación inversa PASS; al retirar las tres modificaciones, M3 restaura byte por byte el respaldo. Verificación estática: 0 IDs duplicados, HTML balanceado, figuras de inspección y contenido existente preservados. Code Review estático favorable: 0 blocking, 0 non-blocking, 0 nitpicks.
- Auditoría, tareas y CHANGESLOGS actualizados. No se ejecutó QA de navegador ni Beta.
- Próximo: continuar cotejo editorial de DOCX Parte II e imágenes de recepción frente a M3; mantener pendientes de Parte V y seguridad de métodos de apagado.


### MAN-CP-UX-RECEPTION-IMG-009 — inicio de matriz visual Parte II
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- Se inventariaron 33 medios de Manual Borrador_parte II.docx; 28 se pudieron previsualizar en contacto visual. Cinco archivos WMF/EMF/WDP no se visualizaron en el entorno disponible.
- Se registraron correspondencias probables para herramientas (M5), adhesivo/terminales/materiales y formularios (M3), relé Bosch (M7), testigos del tablero (M3) y mapa del habitáculo (M3).
- Pendientes principales: infografías de recepción e identidad del vehículo sin equivalentes exactos localizados; formularios y collages deben cotejarse por campos y elementos; WMF/EMF/WDP requieren conversión/inspección compatible.
- MAN-UX-RECEPTION-IMG-009 registrada en Auditoría.md y Tareas_activas.md. Respaldos exactos de Auditoría, Tareas_activas, checkpoint y CHANGESLOGS previos en documentos/gestion/respaldo/2026-12-01_MAN-UX-RECEPTION-IMG-009/.
- No se modificaron assets ni imágenes. No se ejecutó QA navegador ni Beta.
- Próximo: completar inspección de los formularios y recursos gráficos de recepción; verificar las figuras fuente frente a M3 y M5 y separar recursos de uso operativo/administrativo.


### MAN-CP-UX-RECEPTION-IMG-009A — confirmación visual de formularios y testigos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- Correspondencias confirmadas: DOCX Parte II image11.jpeg → m1_inspeccion_de_vehiculo_4.png; image12.png/image13.png son duplicados y corresponden a m1_inspeccion_de_vehiculo_5.png; image25.png → _11 (testigos); image26.png → _12 (habitáculo).
- Se identifican como recursos sin equivalencia exacta image14 (infografía recepción), image15 (identidad), image19 (llave/control), image20 (pedal), image22 (selector) e image24 (botón Smart Key). image27–30 tienen cobertura parcial en assets _14/_15.
- image11.jpeg contiene un ejemplo de formulario con datos de muestra aparentemente ficticios; confirmar su naturaleza antes de redistribuir el archivo fuente.
- Respaldos exactos de Auditoría, Tareas_activas, checkpoint y CHANGESLOGS previos en documentos/gestion/respaldo/2026-12-01_MAN-UX-RECEPTION-IMG-009A/.
- No se modificaron assets ni módulos. MAN-UX-RECEPTION-IMG-009 continúa abierta.
- Próximo: revisar los medios restantes y decidir qué figuras faltantes se recuperan, sin inventar assets ni redistribuir datos personales.


### MAN-CP-UX-RECEPTION-IMG-009B — inspección de WMF/EMF/WDP
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- Se convirtieron copias de trabajo para inspeccionar image18.wmf, image21.emf y hdphoto1.wdp–hdphoto3.wdp; los originales se conservaron intactos.
- image18.wmf muestra llave/encendido y tablero; image21.emf muestra selector de cambios; hdphoto1.wdp es una foto de relé distinta del Bosch ya publicado; hdphoto2.wdp coincide con warning_icon.png; hdphoto3.wdp duplica el formulario de recepción ya publicado en m1_inspeccion_de_vehiculo_5.png.
- No se agregaron assets ni se modificaron módulos. Se mantienen pendientes las figuras originales sin equivalente exacto, sujetas a permisos y transferencia binaria.
- Respaldos exactos de documentación previa en documentos/gestion/respaldo/2026-12-01_MAN-UX-RECEPTION-IMG-009B/.
- MAN-UX-RECEPTION-IMG-009 continúa abierta; no se ejecutó QA navegador ni Beta.
- Siguiente: evaluar si las figuras fuente sin equivalente (infografías de recepción/identidad, llave/encendido, pedal, selector y relé) deben integrarse o si el texto/figuras actuales cubren el propósito; confirmar permisos y disponibilidad de carga binaria.


### MAN-CP-UX-RECEPTION-IMG-009C — decisión de integración visual Parte II
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 941b709e8de6dea7c092700cd6a35df546265c2f.
- Se recupera y revisa el artefacto fuentes-extraidas (artifact 15526130421); se inspeccionan las figuras raster de Parte II y se consolidan los resultados WMF/EMF/WDP.
- image14 (flujo de recepción), image15 (identidad del vehículo) e image17 (inspección visual interior) son figuras diferenciadas y pertinentes; image16 tiene cobertura parcial. image19, image20, image22 e image24 son apoyos contextuales opcionales.
- image18.wmf no se integra por redundancia con el diagrama de encendido; image21.emf no aporta suficiente valor frente al texto/mapa existente; hdphoto1.wdp corresponde a relé y debe evaluarse en M7/Parte V; hdphoto2/3 están cubiertos por recursos existentes.
- No se confirma licencia/autoría de las figuras fuente. Aunque el artefacto recupera los bytes, no hay una vía de carga binaria práctica y verificada mediante la escritura GitHub disponible en esta sesión. No se publican imágenes sin resolver permisos y transferencia.
- MAN-UX-RECEPTION-IMG-009 permanece abierta. Se continúa con trabajo editorial independiente.


### MAN-CP-UX-EDT-147-START — inicio de normalización de secciones M3
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 941b709e8de6dea7c092700cd6a35df546265c2f.
- Se audita modulos/modulo3.html (blob b8fbcc451c257f4f72717790eb32787bea5bc7bd); encabezados principales visibles: 1, 2, 3, 4, 6, 7, 8 y 9.
- Hallazgo: falta el ordinal 5 antes de «Procedimiento estándar de Inspección»; los tres encabezados siguientes continúan desplazados.
- Se crea respaldo exacto en documentos/gestion/respaldo/2026-12-01_MAN-UX-EDT-147/modulos__modulo3.html.
- Plan UX042 y tarea MAN-UX-EDT-147 registrados. En este commit no se modifica M3.
- Siguiente: corregir solo cuatro ordinales, comparar contra respaldo y ejecutar revisión estática.


### MAN-CP-UX-EDT-147 — implementación y revisión estática M3
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de implementación: se registra con SHA en el checkpoint documental siguiente.
- Se corrigen los ordinales principales 6→5, 7→6, 8→7 y 9→8 en modulos/modulo3.html; se alinean los cuatro data-toc-label para mantener sincronizada la navegación.
- IDs, estructura, imágenes, CSS, JS y contenido técnico permanecen intactos.
- Comparación inversa contra respaldo exacto: PASS. Secuencia h2 1–8; 15 IDs únicos, 0 duplicados; HTML balanceado; Code Review estático 0/0/0.
- No se ejecutó navegador real ni Beta. QA responsive/teclado se mantiene para la etapa global final.
- MAN-UX-EDT-147 implementada; MAN-UX-RECEPTION-IMG-009 sigue abierta por permisos y transferencia binaria de imágenes.
