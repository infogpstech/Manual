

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


### MAN-CP-UX-EDT-147-CLOSE — commit funcional registrado
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- Commit funcional MAN-UX-EDT-147: 9d092019a8a1c71effbcd73e6a1bdf51f00b4f12.
- M3 mantiene la secuencia de encabezados h2 1–8; cuatro data-toc-label coinciden con sus encabezados visibles. Comparación inversa, IDs, balance HTML y Code Review estático PASS.
- MAN-UX-EDT-147 completada en código y revisión estática. QA responsive/teclado real permanece en la etapa global final.
- Próxima tarea no bloqueada: continuar la auditoría editorial de M3/M4 y el cotejo de imágenes de Parte II; MAN-UX-RECEPTION-IMG-009 queda abierta hasta autorización de derechos y carga binaria verificable.


### MAN-CP-UX-AUD-037-START — inicio de corrección de ordinal interior M3
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 04c9520d7ba312eb175de540c21ed3f1f065070e.
- Se recupera MAN-UX-AUD-037 ya registrada en Tareas_activas_4.md; no se crea un ID duplicado.
- Fuente PDF p.30 confirma 9.1 Condiciones Generales del Interior y 9.2 Revisión de Herramientas; M3 usa I y III, por lo que el ordinal correcto es II.
- Respaldo exacto de M3 creado en documentos/gestion/respaldo/2026-12-01_MAN-UX-AUD-037/modulos__modulo3.html (blob original 872a952e33f6ddd63cdeb271bdc863b09f134190).
- Plan UX043 y auditoría detallada registrados. No se modifica código en este commit.
- Siguiente: cambiar solo el ordinal III→II, comparar contra respaldo y ejecutar revisión estática.


### MAN-CP-UX-AUD-037 — corrección y revisión estática M3
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit funcional: se registra con SHA en el checkpoint documental siguiente.
- Se corrige «III. Revisión de Herramientas» a «II. Revisión de Herramientas», de acuerdo con PDF p.30 §9.2.
- Comparación inversa PASS; 0 IDs duplicados; HTML balanceado; Code Review estático 0/0/0.
- MAN-UX-AUD-037 implementada y revisada. QA responsive/teclado real pendiente para la etapa global final.
- Siguiente: continuar con MAN-UX-AUD-036 (comunicación de fallas eléctricas) y MAN-UX-AUD-032/033 (inspección interior/exterior), sin duplicar registros existentes.


### MAN-CP-UX-AUD-037-CLOSE — commit funcional registrado
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- Commit funcional MAN-UX-AUD-037: 9b35ddf60b0ed8e7668c35fe9daf96b7cf61d463.
- M3 §7.2 «Revisión de Herramientas» ahora usa el ordinal II, consistente con la fuente PDF p.30 §9.2.
- Comparación inversa PASS; 15 IDs únicos, 0 duplicados; HTML balanceado; Code Review estático 0/0/0.
- MAN-UX-AUD-037 completada en código y revisión estática. QA responsive/teclado real se mantiene para la etapa global.
- Siguiente actividad: MAN-UX-AUD-036, recuperar la instrucción de comunicar al responsable las fallas eléctricas observadas, con base en PDF p.28.


### MAN-CP-UX-AUD-036-START — inicio de recuperación de comunicación de fallas M3
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 62e2bad94168a032c897bc56eade60be2ed6ab01.
- Se retoma MAN-UX-AUD-036, ya registrada; no se crea un ID duplicado.
- PDF p.28 confirma que las anomalías de los componentes eléctricos deben reportarse al cliente, superior o encargado y registrarse en la orden.
- M3 ya contiene la ilustración funcional y la frase «Importante»; el cambio se limitará a ampliar esa frase.
- Respaldo exacto creado en documentos/gestion/respaldo/2026-12-01_MAN-UX-AUD-036/modulos__modulo3.html (blob original 6e8fa68873509f8a1333f31bb1af975a125bf2bb). Plan UX044 y auditoría registrados. Sin cambio de código en este commit.
- Siguiente: actualizar la frase, comparar contra respaldo y revisar estáticamente.


### MAN-CP-UX-AUD-036 — implementación y revisión estática M3
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit funcional: se registra con SHA en checkpoint documental siguiente.
- Se amplía la frase «Importante» de Verificación de Funciones Eléctricas para recuperar el reporte de anomalías al cliente, superior o encargado y su registro en la orden de trabajo.
- Fuente: PDF p.28. Comparación inversa PASS; 15 IDs únicos, 0 duplicados; HTML balanceado; Code Review 0/0/0.
- MAN-UX-AUD-036 implementada y revisada. Navegador real/Beta pendientes de QA global.
- Siguiente: continuar MAN-UX-AUD-032 (inspección visual interior y evidencia fotográfica), ya registrada.


### MAN-CP-UX-AUD-036-CLOSE — commit funcional registrado
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- Commit funcional MAN-UX-AUD-036: a7c27eb4aca5be5fa9ee2c3921654737acce461a.
- Se recupera la instrucción fuente de comunicar las anomalías al cliente, superior o encargado y registrarlas en la orden de trabajo.
- Comparación inversa PASS; 15 IDs únicos, 0 duplicados; HTML balanceado; Code Review estático 0/0/0.
- MAN-UX-AUD-036 completada en código y revisión estática. QA responsive/teclado real queda para la etapa global.
- Siguiente: MAN-UX-AUD-032, completar inspección visual interior y evidencia fotográfica cotejando PDF p.26 y M3.


### MAN-CP-UX-AUD-032-START — recuperación de sección visual interior omitida
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: dd6ab4e13642dae368bac3c04609daee5bd2f8ad.
- Fuente PDF pp.24–32 revisada visualmente. PDF p.26 confirma la sección 4 «Protocolo de inspección visual interior», con ocho componentes, pertenencias visibles y registro fotográfico obligatorio.
- La sección falta en M3; se insertará como nueva sección principal 5 entre aproximación inicial y procedimiento estándar. Los encabezados existentes vuelven a 6–9; la numeración 1–8 aplicada por MAN-UX-EDT-147 se corrige por evidencia fuente nueva.
- MAN-UX-AUD-032 existente se amplía; no se crea ID duplicado. La infografía image17 queda pendiente por derechos y carga binaria.
- Respaldo exacto creado en documentos/gestion/respaldo/2026-12-01_MAN-UX-AUD-032/modulos__modulo3.html. Plan UX045 y auditoría registrados. Sin cambios de código en este commit.
- Siguiente: insertar la sección 5, restituir encabezados 6–9 y validar el contenido y la comparación inversa.


### MAN-CP-UX-AUD-032 — implementación textual y revisión estática M3
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit funcional: se registra con SHA en el checkpoint documental siguiente.
- Se inserta la sección principal 5 «Protocolo de Inspección Visual Interior del Vehículo» con los ocho componentes de PDF p.26, registro de pertenencias visibles y evidencia fotográfica de anomalías/daños/faltantes.
- Se restituyen los encabezados existentes a 6–9 y se alinean sus data-toc-label. Secuencia h2 1–9.
- Comparación inversa PASS; 16 IDs únicos, 0 duplicados; HTML balanceado; Code Review estático 0/0/0.
- La infografía image17 sigue pendiente por derechos y carga binaria. QA responsive/teclado real pendiente; no se ejecuta Beta.
- MAN-UX-AUD-032 implementada en texto; siguiente: continuar con MAN-UX-AUD-033 (inspección física exterior) usando PDF p.31.


### MAN-CP-UX-AUD-032-CLOSE — commit funcional registrado
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- Commit funcional MAN-UX-AUD-032: 2c09b2017ddecc950294b3242c3007425c124196.
- M3 incorpora la sección 5 de inspección visual interior con los ocho componentes fuente, pertenencias visibles y evidencia fotográfica obligatoria; los apartados siguientes quedan numerados 6–9.
- Comparación inversa PASS; 16 IDs únicos, 0 duplicados; HTML balanceado; Code Review estático 0/0/0.
- MAN-UX-AUD-032 completada en texto. La infografía image17 y QA responsive/teclado real permanecen pendientes; Beta no se ejecuta.
- Siguiente: MAN-UX-AUD-033, completar inspección física exterior con PDF p.31.


### MAN-CP-UX-AUD-033-START — inicio de ampliación de inspección exterior M3
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 685729376417e99d3c0480254b7151b67035be3b.
- Se coteja Manual Borrador.pdf p.31 §10.2 con M3 §8. Las vistas frontal/trasera ya están publicadas; la descripción actual omite varios componentes concretos de la fuente.
- Alcance: ampliar la lista existente con parabrisas delantero/trasero, VIN, faros antiniebla, defensas, guardafangos, copas, esquinas, paneles y luces de freno/reversa; conservar imágenes y registro en orden.
- MAN-UX-AUD-033 existente se actualiza; no se crea ID duplicado. Respaldo exacto creado en documentos/gestion/respaldo/2026-12-01_MAN-UX-AUD-033/modulos__modulo3.html.
- Plan UX046 y auditoría registrados. Sin cambios de código en este commit.
- Siguiente: completar la lista exterior y verificar contra la fuente y el respaldo.


### MAN-CP-UX-AUD-033 — implementación y revisión estática M3
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit funcional: se registra con SHA en el checkpoint documental siguiente.
- Se amplía M3 §8 con los criterios exteriores faltantes de PDF p.31: parabrisas delantero/trasero, VIN, faros antiniebla, defensas, guardafangos, copas, esquinas/paneles, luces de freno y reversa, manteniendo llanta de repuesto y registro en OT.
- Comparación inversa PASS; todos los criterios presentes; 16 IDs únicos, 0 duplicados; HTML balanceado; imágenes preservadas; Code Review 0/0/0.
- MAN-UX-AUD-033 implementada y revisada. QA responsive/teclado real pendiente; no se ejecuta Beta.
- Siguiente: revisar el registro de pertenencias/evidencia fotográfica y la secuencia de recepción restante; continuar con la próxima tarea pendiente del registro.


### MAN-CP-UX-AUD-033-CLOSE — commit funcional registrado
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30.
- Commit funcional MAN-UX-AUD-033: c391d8f7bdf57d2b62332be190c1ce5f7d603beb.
- M3 §8 ahora incluye los criterios de inspección exterior de PDF p.31, con revisión de parabrisas, VIN, faros antiniebla, defensas, guardafangos, copas, esquinas/paneles y luces de freno/reversa.
- Comparación inversa PASS; 16 IDs únicos, 0 duplicados; HTML balanceado; imágenes preservadas; Code Review 0/0/0.
- MAN-UX-AUD-033 completada en código y revisión estática. QA real de navegador y Beta pendientes.
- Siguiente: MAN-UX-AUD-034, recuperar protocolo de higiene y limpieza desde PDF p.37.
