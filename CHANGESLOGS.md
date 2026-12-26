## 2026-12-26 — MAN-PDF-WEB-MIGRATION-002 (ajuste de verificación)
- M7 §7.7: checklist final ampliado con la comprobación del encendido e indicadores de estado del GPS según la ficha técnica del modelo.
- Commit: `af9dddc3b3534e0b53edf368330c1d2f49646a09`.
## 2026-12-26 — MAN-PDF-WEB-MIGRATION-002 (implementación inicial)
- `modulos/modulo7.html`: añadido 7.7 «Verificación, pruebas y cierre de la instalación» con requisitos en norma, pruebas manuales, puesta en marcha, Orden de Trabajo, evidencias diferenciadas Tracklink/ControlCar, coordinación con Central de Monitoreo, protección del arnés y checklist de aceptación.
- Se enlaza la reinstalación a M6 §6.6 para evitar duplicar el procedimiento. La prueba de inmovilización se limita al vehículo detenido; la ubicación física se compara con el reporte de plataforma.
- Sin cambios en CSS, JavaScript, M1–M5 ni recursos de imagen. Las páginas 91–103 del HTML fuente solo contienen imágenes de página completa, no figuras individuales para insertar.
- QA estático: siete acordeones, IDs únicos, HTML balanceado y enlace interno presente. QA visual en navegador pendiente.
- PDF recuperado por GitHub en base64; el contenido no pudo transferirse al entorno local de extracción de imágenes en esta sesión. Limitación documentada en el plan y auditoría.
## 2026-12-26 — MAN-PDF-WEB-MIGRATION-002
- Añadidos plan persistente de migración PDF→web y auditoría inicial para continuar desde M6 sin modificar M1–M5.
- Mapa de páginas: M7 requiere cotejo e integración del bloque de requisitos y cierre (PDF 91–103); M8 y M9 ya contienen diagnóstico (109–115) y desinstalación/reactivación (104–108), pendientes de cotejo de omisiones.
- Registrados criterios de imágenes, diferencias escritorio/móvil, validación y protocolo para limitaciones técnicas y continuidad entre sesiones.
- La siguiente implementación es el cierre del proceso de instalación en M7. Sin cambios en M1–M5 ni en `main`.
## 2026-12-26 — MAN-M6-DESMONTAJE-001
- `modulos/modulo6.html`: reorganizado en preparación del área, herramientas, identificación de puntos de acceso/fijación, desmontaje, precauciones, reinstalación y limpieza.
- Cotejadas las páginas 38–39 de `documentos/fuentes/Manual Borrador.pdf`. Las secuencias compuestas se sustituyeron en el HTML por seis recortes SVG individuales obtenidos de los objetos de imagen originales del PDF. Los compuestos permanecen en el repositorio, sin referencias desde M6.
- El contenido de desinstalación/reactivación se consolidó en las secciones 9.4 y 9.5 existentes de `modulos/modulo9.html`; se integraron los detalles operativos que faltaban.
- `assets/css/style.css`: añadido diseño responsivo para las fotografías individuales. Sin cambios de JavaScript.
- Auditoría: `documentos/gestion/Auditoria_MAN-M6-DESMONTAJE-001.md`. Respaldos exactos generados antes del cambio.
- Validación estática y comparación de alcance realizadas; QA visual real en navegador pendiente. Rama `main` sin modificaciones.

## 2026-12-16 — MAN-M5-TERMINALES-REDONDAS-GALERIA-028
- `modulos/modulo5.html`: añadidas `m5_terminales_redondas3.jpg` y `m5_terminales_redondas4.jpg` después del último párrafo del apartado 5.5 «Uso de Terminales Remachables», en una galería horizontal de dos columnas.
- `assets/css/style.css`: agregado bloque específico y responsivo para mantener las dos imágenes lado a lado en escritorio y móvil, con ancho adaptativo.
- Texto existente preservado. Sin cambios de JavaScript ni de otros apartados.
- Auditoría: `documentos/gestion/Auditoria_MAN-M5-TERMINALES-REDONDAS-GALERIA-028.md`. Respaldos temporales comparados y eliminados.
- Validación estática y Code Review: PASS — orden, referencias, estructura HTML y CSS verificados. QA visual en navegador pendiente. Rama `main` intacta.

## 2026-12-16 — MAN-M5-ENCINTADO-LAYOUT-025
- `modulos/modulo5.html`: reorganizada la sección 5.4 «Encintado» con las cuatro imágenes individuales alojadas en `assets/images`.
- La lista de recomendaciones comparte una composición horizontal con `m5_encintado1.png` a la derecha (40 %). Se conserva la lista ordenada y su contenido.
- En 5.4.1, `m5_encintado_tecnica_1.png` se coloca a la izquierda del bloque «Fijación inicial de la cinta»; `m5_encintado_tecnica_2.png` queda debajo del párrafo «Corte preciso de la cinta» y `m5_encintado_tecnica_3.png` debajo del párrafo «Encintado de empalmes», ambas a ancho completo.
- Se retiraron del HTML web las composiciones `manual050.png` y `manual051.png`, incluidos sus pies. Los archivos de fuente permanecen intactos.
- `assets/css/style.css`: añadidas reglas específicas y responsivas para las composiciones de §5.4. Sin cambios de JavaScript.
- Auditoría: `documentos/gestion/Auditoria_MAN-M5-ENCINTADO-LAYOUT-025.md`. Respaldos previos: `documentos/gestion/respaldos/MAN-M5-ENCINTADO-LAYOUT-025/`.
- QA de navegador pendiente; no se afirma validación visual renderizada. Rama `main` intacta.

## 2026-12-15 — MAN-M5-MIGRACION-EMPALMES-PANICO-016
- `modulos/modulo5.html`: añadidos los acordeones 5.3 «Empalmes» y 5.4 «Encintado» con el contenido fuente de Wester Short, derivaciones tipo T y técnicas de encintado. Los párrafos de derivación tipo T se trasladaron desde el bloque de terminales para evitar duplicación.
- La secuencia se reorganizó como 5.5 «Uso de Terminales Remachables», 5.6 «Botón de pánico», 5.7 «Evaluación de viabilidad del bloqueo remoto» y 5.8 «Selección de la fuente de alimentación». Se preservaron los contenidos existentes de evaluación y alimentación.
- Terminales: añadido el contenido de terminales compatibles, conexiones de cable blanco/café a pines 85/30 y la imagen correspondiente.
- Botón de pánico: completados funcionamiento temporal, longitud de conductores, polaridad, conexión a entrada negativa, negativo constante y ubicaciones. Se conservaron figuras y aclaraciones existentes.
- Imágenes: reutilizada la secuencia original Wester Short y las composiciones de página fuente 49–51 y 57 para conservar la disposición de sus imágenes; se mantuvieron las imágenes existentes de terminales y pulsadores. No se recrearon recursos.
- `assets/css/style.css`: agregado un bloque CSS específico de M5 para figuras y páginas fuente; sin cambios de JavaScript ni estilos en línea.
- Auditoría: `documentos/gestion/Auditoria_MAN-M5-MIGRACION-EMPALMES-PANICO-016.md`.
- Validación estática y Code Review: PASS. Respaldos comparados y retirados. QA visual en navegador: pendiente. Se registra que la fotografía aislada de Wester Short de la página 47 no está localizada como recurso independiente; el resultado de la unión sí aparece en la secuencia gráfica Wester Short.

## 2026-12-15 — MAN-M5-TERMINALES-HEMBRA-015
- `modulos/modulo5.html`: se conserva literalmente el título «Terminales hembra»; los tres conceptos descriptivos pasan a una lista no ordenada con cada nombre en negrita y su explicación conservada.
- La imagen `m2_uso_de_terminales_remachables_1.png` se coloca a la izquierda de la lista en una composición horizontal. «Técnicas para remachar» pasa a ser un subtítulo y sus dos párrafos se conservan íntegros.
- `assets/css/style.css`: se añaden reglas específicas `.m5-terminal-female-*` con Grid responsivo, proporción de imagen conservada y ajuste de columnas para móvil. Sin estilos en línea ni JavaScript.
- Auditoría: `documentos/gestion/Auditoria_MAN-M5-TERMINALES-HEMBRA-015.md`. Respaldo íntegro previo creado para comparación.
- Validación estática, comparación con respaldo y Code Review: PASS; sin incidencias bloqueantes ni no bloqueantes detectadas. El respaldo temporal se retiró tras la comparación. QA visual real en navegador: pendiente.
 
## 2026-12-11 — MAN-M5-REMOVE-MOTO-IMAGE-014
- Archivo: `modulos/modulo5.html`, bloque de la figura de motocicleta (antes líneas 304–307).
- Se retiró del manual web la figura que mostraba `m2_empalmes_2.png`, a solicitud expresa del usuario.
- Se conserva el archivo original `assets/images/m2_empalmes_2.png` en el repositorio; no se borró la fuente. Se mantiene `m2_empalmes_1.png` y el resto de la sección.
- La retirada queda documentada como excepción solicitada por el usuario a la norma de conservación de imágenes.
- QA estático y revisión del diff: pendiente de completar. QA visual en navegador pendiente.

## 2026-12-11 — MAN-M5-RELAY-CONTAINER-ALIGN-013
- Se igualó la altura de los contenedores de las cuatro figuras ProLink/GV58LAU, además de mantener una altura de imagen compartida por breakpoint.
- Se utiliza una variable CSS común y se reservan 4rem para los pies de foto. Se conserva la reducción del 10 %, la proporción original y el comportamiento responsive.
- Auditoría complementaria: documentos/gestion/Auditoria_MAN-M5-RELAY-IMAGE-RESIZE-012.md. QA visual en navegador pendiente. La rama main permanece intacta.

## 2026-12-11 — MAN-M5-RELAY-IMAGE-RESIZE-012
- `assets/css/style.css`: las imágenes `m7_reles_prolink_12v_24v.png`, `m7_rele_gv58lau_conjunto_fuente.png`, `m7_rele_gv58lau_vista_lateral_fuente.png` y `m7_rele_gv58lau_vista_inferior_fuente.png` reducen su altura un 10 % en los breakpoints de escritorio, tablet y móvil. Alturas comunes: `clamp(64.8px,20.7vw,225px)`, `clamp(64.8px,13.5vw,144px)` y `clamp(64.8px,20.7vw,144px)`, respectivamente.
- Se ajustó el ancho a `auto` con `max-width:100%` y `object-fit:contain` para mantener la proporción y la altura CSS común.
- `modulos/modulo5.html` no se modificó; las cuatro imágenes y captions conservan su estructura y orden.
- `m2_empalmes_2.png` permanece temporalmente en el manual: la imagen corresponde a la fotografía incluida en la página 47 de la fuente original. Según las normas de conservación, su retirada requiere justificar que es duplicada u obsoleta o autorizar una excepción expresa.
- Auditoría: `documentos/gestion/Auditoria_MAN-M5-RELAY-IMAGE-RESIZE-012.md`. Respaldos íntegros creados antes de editar.
- Validación estática y Code Review: PASS. QA visual en navegador pendiente.
- `main` sin modificaciones.

## 2026-12-11 — MAN-M5-RELAY-ALIGN-FIX-011
- `assets/css/style.css`: corregida la altura de las imágenes ProLink, conjunto GV58LAU, vista lateral y vista inferior. Se sustituye el límite `40vh` por una altura responsiva común `clamp(72px,23vw,250px)`, con ancho de figura completo y `object-fit:contain`.
- En tablet (hasta 1100 px), la figura principal GV58LAU pasa a una fila de ancho completo y las vistas lateral e inferior se apilan; la altura común es `clamp(72px,15vw,160px)` y la columna ProLink se amplía al 40 %. En móvil, la altura común es `clamp(72px,23vw,160px)` y la columna ProLink queda al 34 %.
- `modulos/modulo5.html` permanece sin cambios: orden, referencias y captions conservados. El título «Configuración especial» mantiene su ubicación sobre las imágenes.
- Auditoría: `documentos/gestion/Auditoria_MAN-M5-RELAY-ALIGN-FIX-011.md`. Respaldos íntegros creados antes de la modificación y usados para comparación.
- Validación estática y Code Review: PASS. QA visual real en navegador pendiente.
- Rama protegida `main` sin modificaciones.


## 2026-12-11 — MAN-M5-RELAY-ALIGN-010
- `modulos/modulo5.html`: movido únicamente el encabezado «Configuración especial» al inicio del contenedor de imágenes, por encima de las dos figuras. El subtítulo «Mitsubishi L200 GL» permanece en el bloque de texto.
- Se conserva el orden de las imágenes `m2_configuracion_del_relee_5.png` y `m2_configuracion_del_relee_4.png`, sin modificar sus atributos, clases, tamaño, alineación ni contenedor.
- `assets/css/style.css`: las imágenes `m7_reles_prolink_12v_24v.png`, `m7_rele_gv58lau_conjunto_fuente.png`, `m7_rele_gv58lau_vista_inferior_fuente.png` y `m7_rele_gv58lau_vista_lateral_fuente.png` comparten caja de altura `40vh`, con proporción conservada.
- Auditoría: `documentos/gestion/Auditoria_MAN-M5-RELAY-ALIGN-010.md`.
- Comparación exacta frente a respaldos: PASS. Validación estática HTML/CSS y Code Review: PASS. QA visual en navegador pendiente.
- Respaldos temporales creados antes de editar, comparados y eliminados tras la revisión. Rama protegida `main` sin cambios.


## 2026-12-11 — MAN-M5-CUT-REORG-009
- `modulos/modulo5.html`: se retiró «Estrategias de Inmovilización» y su lista para trasladarlos al módulo 7, sin cambiar el texto de los tres métodos.
- `modulos/modulo7.html`: se incorporó el resumen de estrategias antes de «Corte a la bomba de combustible», junto a los apartados de tipos de corte.
- M5: se añadió el subtítulo «Algunos modelos de moto». El párrafo de relé para motocicletas comparte fila con `moto_kill_switch_referencia.webp` a la izquierda; se conserva el pie de foto original.
- M5: el párrafo «Funcionamiento» comparte fila con `m2_empalmes_1.png` a la derecha, con caption. Se conserva `m2_empalmes_2.png` como figura independiente con su caption.
- Se retiró de M5 la referencia duplicada a `moto_rele_pulso_negativo.webp`, que ya aparece en M7. El recurso de imagen no se eliminó del repositorio.
- `assets/css/style.css`: reglas responsive nuevas limitadas a `.m5-module`; las composiciones se apilan en pantallas de hasta 700 px.
- Auditoría: `documentos/gestion/Auditoria_MAN-M5-CUT-REORG-009.md`.
- Validación estática y Code Review: PASS. M5/M7 balanceados, CSS balanceado, lista trasladada una sola vez y referencias de imágenes verificadas. QA visual en navegador pendiente.
- Respaldos previos creados, comparados y eliminados después de Code Review. `main` permanece sin cambios.

## 2026-12-10 — MAN-M4-ORDEN-001
- `modulos/modulo4.html`: reorganización del contenido en tres secciones progresivas: seguridad y prevención; orden e higiene; verificación y entrega.
- Se integró la identificación de cables especiales y circuitos sensibles dentro de seguridad, y se consolidaron las listas repetidas de verificación en un checklist único.
- Se preservaron las 22 referencias de imágenes originales; 18 figuras informativas quedaron asociadas a bloques de texto mediante composición responsiva local al módulo.
- Se conservaron los procedimientos de Monitoreo, evidencias fotográficas y criterios de aceptación. No se modificaron M5, CSS compartido, navegación ni la rama protegida `main`.
- Validación estática PASS: estructura de contenedores balanceada, IDs únicos, tres acordeones, 22 referencias de imágenes sin diferencias frente al respaldo y recursos existentes en el árbol de la rama.
- QA de navegador pendiente: el script M4 existente conserva expectativas de una estructura anterior y requiere actualización antes de ser utilizado como prueba válida.

## 2026-12-09 — MAN-M2-CONTEXT-001 / ajuste final de jerarquía y ancho
- Se establece el encabezado 1.1 como subapartado de «1. Clasificación y capacidades» y se amplía la galería inicial al 100 % del ancho disponible del panel, manteniendo límites responsivos.
- Se corrige un delimitador de formato en la referencia al archivo del checkpoint. Sin cambios adicionales de contenido o recursos.

## 2026-12-09 — MAN-M2-CONTEXT-001 / implementación
- `modulos/modulo2.html`: se integró la introducción y clasificación de capacidades con el desarrollo existente de localización, telemetría, sensores, control, seguridad y comunicación.
- Se corrigió la jerarquía: 1. Clasificación y capacidades; 1.1. Unidades descontinuadas y reemplazo técnico; 1.2. Protocolo ante unidades obsoletas; 2. Unidades actualmente en uso.
- `assets/css/style.css`: la imagen compuesta de modelos anteriores ocupa el ancho disponible del contenedor con proporción natural, sin recortes ni desbordamiento horizontal.
- Se retiró de HTML y del repositorio `assets/images/m1_modelos_de_gps_y_sus_funciones_2.png`, duplicada porque el GMT100 ya aparece en la imagen compuesta 1.
- Se preservaron las demás imágenes, conexiones, tablas, advertencias y procedimientos del módulo. Validación estática y revisión del diff; revisión visual en navegador pendiente.

## 2026-12-09 — MAN-M2-CONTEXT-001 / auditoría y norma CONTEXT-001
- Se crea `documentos/gestion/Norma_contextual_contenido.md`, que establece la obligación de corregir la ubicación de contenido fuera de su tema, integrarlo con la explicación existente y ajustar su numeración.
- Auditoría del módulo 2 contra `documentos/fuentes/manual/manual.html`, páginas 9–10: se registran omisiones de introducción y síntesis de capacidades, jerarquía incorrecta de unidades descontinuadas y duplicación del GMT100 entre las imágenes 1 y 2.
- Se documenta antes de la implementación la justificación para retirar `m1_modelos_de_gps_y_sus_funciones_2.png`, pues la imagen compuesta 1 ya contiene el GMT100.
- Implementación pendiente; no se modifica todavía el contenido productivo ni los recursos.

## 2026-12-09 — MAN-M1-STRUCT-001
- `modulos/modulo1.html`: se trasladó «Redes de comunicación vehicular: CAN Bus» desde §1.1 Presaberes a §1.2 Fundamentos de Electrónica Vehicular, entre los apartados 1.2.7 y 1.2.9.
- El apartado CAN queda numerado como 1.2.8; «Ubicación orientativa de los componentes eléctricos» pasa de 1.2.8 a 1.2.9.
- Se conserva sin reescritura el contenido CAN, la explicación del BCM y la advertencia de seguridad. Se agrega el identificador único `m1-can-bus`.
- Verificación estática de ubicación, secuencia, unicidad del bloque y alcance del diff. Revisión visual en navegador pendiente.

# CHANGESLOGS — Manual

## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002
- Archivos documentales actualizados: `documentos/gestion/Auditoria_QA_Visual_Funcional_2026-12-07.md`, `Tareas_activas_38.md`, `Pruebas_Beta_Manual.md`, `checkpoint.md` y `checkpoint_historico.md`.
- Se incorporan los criterios editoriales sobre portada, introducción, navegación lateral y glosario.
- Inspección estática inicial de `index.html`, `modulos/modulo1.html`, `assets/js/navigation.js` y `assets/css/style.css`.
- Hallazgo QA-VIS-001: el estado activo de navegación no se sincroniza con el scroll manual; registrado para corrección posterior.
- Se crea el plan formal `documentos/gestion/Plan_MAN-QA-VISUAL-FUNCIONAL-002.md`.
- No se modifican HTML, CSS, JavaScript ni recursos productivos. Prueba realizada: inspección estática focalizada. Pruebas de navegador y cotejo visual completo pendientes.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / complemento de medios M3
- Se confirma que la fotografía fuente de baterías reales (Parte III, imagen 14) no aparece en M3; se registra QA-VIS-013.
- Se amplía QA-VIS-012 con la omisión de las imágenes fuente 18 y 19 del probador de línea.
- Se actualizan auditoría, tareas, plan, Beta y checkpoint. Sin cambios productivos.


## 2026-12-07 — Corrección de identificadores QA
- Se resuelve la colisión del ID QA-VIS-013: se conserva para la fotografía de baterías omitida en M3; los hallazgos de micrófono y empalmes de M4 pasan a QA-VIS-014, QA-VIS-015 y QA-VIS-016.
- Se sincronizan auditoría, tareas, plan y checkpoint. Sin cambios productivos.


## 2026-12-08 — MAN-IMPL-M1-M12-005A
- M7-IMG-011: se retiraron el párrafo Honda duplicado y la figura Ford WEBP mal asignada; se conservaron la imagen Honda correcta, el PNG Ford y el texto técnico sobre relé frente a fusible.
- Verificación estática de referencias y conservación de contenido. QA de navegador posterior pendiente.


## 2026-12-08 — MAN-IMPL-M1-M12-005B
- M3: se inspeccionó manual023.png y se confirmó el orden de dos fotografías independientes; se registró posible numeración duplicada 3.1.3 y quedó pendiente QA renderizado de SVG.
- M12: se registró riesgo de privacidad por campos rellenados en la orden de trabajo; autenticidad no confirmada, sin modificar el recurso.
- BLK-017 actualizado con el intento de recuperación base64 del PNG Ford y la limitación de renderizado SVG M3.


## 2026-12-08 — MAN-QA-EXPECTATIONS-001
- Se sincronizaron expectativas de QA con la estructura actual de M6, M7, M10 y M12: inventarios de imágenes/secuencias, figura duplicada retirada, acordeones actuales y alt vacío de icono decorativo.
- La prueba M12 permite alt vacío solo para warning-icon dentro de .warning-box con texto; no relaja alt de imágenes informativas.
- Re-ejecución pendiente; los resultados previos no se declaran PASS.


## 2026-12-08 — MAN-IMPL-M11-IMG-002
- Se restituyó la figura original del arnés ST-907 después de la tabla de pines, con alt y pie que identifican el pin 87a en azul.
- Se conserva la advertencia: la fuente no especifica la función de los pines 30/87a. La fotografía frontal/posterior adicional del equipo sigue pendiente.
- QA posterior pendiente.


## 2026-12-08 — MAN-QA-EXPECTATIONS-002
- Se corrigió el conteo de acordeones en navigation-manual.cjs para distinguir M6=7, M7=5 y M10=3. Sin cambios en HTML ni ARIA.
- Re-ejecución pendiente.


## 2026-12-08 — MAN-QA-EXPECTATIONS-002
- El workflow qa-visual-manual.yml ahora incluye scripts/qa/** en sus rutas de activación, para ejecutar las pruebas cuando se modifiquen scripts de QA.
- Se mantiene el conteo ARIA por módulo M6=7, M7=5 y M10=3.


## 2026-12-08 — MAN-IMPL-M11-SOURCE-003
- Se cotejaron las páginas fuente Word/PDF de ST-907: una vista del dispositivo, una imagen del arnés y un formulario. Se cerró como no aplicable el falso pendiente de una fotografía frontal/posterior adicional.
- Se corrigió el pinout: 85 negro GND, 86 rojo +12 V, 30 verde no se utiliza; discrepancia PDF/Word para pin87a azul documentada.
- QA render M11 PASS en cuatro viewports. La privacidad del formulario rellenado permanece pendiente por exposición del recurso original público.


## 2026-12-08 — MAN-IMPL-M11-SOURCE-003 QA
- M11: render visual aprobado en 4 viewports, 4 imágenes cargadas, cero rotas/overflow/errores; sticky-offset aprobado con el pinout corregido.
- La fuente no contiene foto frontal/posterior adicional. La privacidad del formulario rellenado permanece abierta.


## 2026-12-08 — MAN-QA-ACCESSIBILITY-003
- Se eliminó de la prueba de contraste M10 una expectativa obsoleta de diez celdas; el módulo no contiene tablas.
- axe-core registró cero violaciones; incomplete color-contrast/frame-tested permanece para revisión manual.


## 2026-12-08 — MAN-M10-TRACE-002
- Se amplió el extractor de fuentes con un índice JSON/Markdown de documentos, páginas PDF/OCR, párrafos/tablas DOCX, medios y hashes.
- Se confirmó que las páginas 66–73 son M7 y 94–98 M3; no utilizarlas para M10.
- La extracción [parity-only] queda pendiente para ubicar las fuentes exactas de VAG, Toyota/Lexus y BMW/Mini.


## 2026-12-08 — MAN-M11-LAYOUT-004
- Se alineó la disposición de las figuras ST-907 con la fuente: dispositivo y arnés lado a lado en escritorio, apilados en móvil, sin carrusel ni scroll horizontal.
- Inspección visual post-cambio pendiente.


## 2026-12-08 — MAN-M11-LAYOUT-004-AUDIT
- Se inspeccionaron renders PDF/Word p.1 y capturas web M11 del run 48158146488 (artifact 16213143111).
- Se corrigió el criterio de la auditoría: la fuente no presenta dispositivo y arnés lado a lado; el dispositivo acompaña al texto introductorio y el arnés aparece debajo. La composición web actual no conserva ese orden ni escala relativa.
- Se registró MAN-M11-LAYOUT-005 para restaurar el flujo fuente. Sin cambios productivos en este commit.
- QA técnico PASS en carga/overflow/errores; fidelidad visual NO PASS. Privacidad del formulario sigue abierta.


## 2026-12-08 — MAN-M11-LAYOUT-005
- `modulos/modulo11.html`: se eliminó el contenedor paralelo de figuras; la vista del dispositivo acompaña el texto introductorio y el diagrama del arnés se ubica después del bloque 11.1.
- `assets/css/style.css`: se añadieron reglas específicas M11 para flotado proporcional del dispositivo en escritorio y apilado móvil; el arnés se centra debajo del bloque. Sin cambios en reglas compartidas ni otros módulos.
- Se conservaron los recursos originales, alt, pies, texto técnico y pinout. QA render comparativo y Code Review pendientes.


## 2026-12-08 — MAN-M10-TRACE-002 / ajuste de páginas de QA
- `scripts/qa/visual-m10.cjs`: SOURCE_PAGES ajustado de 66–73/94–98 a 66 y 75, las dos páginas con menciones contextuales de fabricantes localizadas en la extracción completa.
- El reporte JSON/TXT ahora identifica explícitamente que p.66 pertenece al contexto VAG de M7 y p.75 al contexto de alta gama de M9; no se presentan como fuente exclusiva de M10.
- No se modificó `modulos/modulo10.html`, imágenes ni estilos. Render actualizado pendiente.


## 2026-12-08 — MAN-M11-LAYOUT-005 / cierre visual
- M11: cotejo PDF/Word p.1 con web en 360/390/768/1366 px; dispositivo junto al texto y arnés debajo del bloque 11.1.
- QA render run 48159504758 artifact 16213064155 PASS: cuatro imágenes cargadas, cero rotas/overflow/errores. HTML5/CSS conformance PASS y Code Review PASS.
- Composición M11 cerrada. Privacidad del formulario rellenado permanece abierta.

## 2026-12-08 — MAN-M10-TRACE-002 / trazabilidad de fabricantes
- Extracción completa de PDF/Word ejecutada con éxito (run 48157394134, artifact 16214746499).
- Se confirmó contexto VAG en Parte V p.82/PDF p.66 y contexto BMW/Mercedes/Porsche en Parte VI p.34/PDF p.75. Toyota/Lexus/Mini/Seat no localizados en texto fuente.
- El contenido M10 permanece sin cambios; se ajustó el script QA para renderizar las páginas contextuales 66 y 75 y evitar asignar páginas de M3/M7 como fuente directa.
- QA M10 actualizado pendiente de resultado.


## 2026-12-08 — MAN-M10-TRACE-002 / render corregido
- QA M10 run 48160079099 artifact 16214258110 SUCCESS. Se renderizaron las páginas contextuales 66 y 75, identificadas como referencias cruzadas de M7/M9, y la web en cuatro viewports.
- Tres acordeones, cero imágenes/tablas, cero overflow, cero errores JS/consola y cero solapamiento del encabezado.
- Inspección visual móvil/escritorio PASS. No se identifican figuras omitidas propias de M10; no duplicar recursos de M3/M7.
- La trazabilidad editorial de Toyota/Lexus/Mini/Seat sigue pendiente de decisión; no se modificó el contenido productivo.


## 2026-12-08 — MAN-M12-VISUAL-003
- Se cotejaron 27 recursos WebP de M12 con los medios OEM extraídos de Word/PDF; las figuras principales y su orden están presentes.
- El formulario OEM se conserva en SVG accesible con máscaras; el logotipo y los diagramas se muestran en su secuencia.
- QA run 48159504574 artifact 16214002891 PASS en 390/768/1366; cero imágenes rotas, alt ausentes, overflow o errores.
- Se cierra MAN-M12-VISUAL-001 para paridad gráfica. El riesgo de privacidad por el WebP original de la orden de trabajo accesible por URL directa permanece abierto.


## 2026-12-08 — MAN-M2-PERIF-QA-002
- `scripts/qa/m2-peripherals.cjs`: la carga/decodificación ahora abarca todas las imágenes del documento, no solo las 18 figuras de galería.
- Se agregaron comprobaciones de visibilidad y dimensiones de las figuras de micrófono, y capturas enfocadas de servicio/ubicación a 390 y 1440 px.
- La captura fullPage vuelve al inicio después de la prueba sticky. Sin cambios productivos M2; ejecución pendiente.


## 2026-12-08 — MAN-M3-SOURCE-CROPS-001
- `scripts/qa/m3-image-layout.cjs`: añadido render de páginas fuente 23/34, métricas de recortes SVG y capturas enfocadas de recepción/probador en 390/1440 px.
- Se comprueba el orden, los viewBox, la referencia a la página fuente, la visibilidad y el comportamiento responsive de la pareja del probador.
- Sin cambios productivos M3; QA pendiente.


## 2026-12-08 — MAN-M2-PERIF-QA-002 / cierre
- QA M2 run 48162302164 artifact 16219375298 PASS en ocho anchos.
- Se corrigió la evidencia automatizada para decodificar todas las imágenes y registrar las 37 imágenes de documento; las cinco figuras de micrófono quedaron visibles en las capturas completas.
- Cotejo Partes VI/VII confirmado. No hubo cambios productivos en HTML/CSS/medios.
- Se cierra el alcance de contenido y presentación visual de M2; el pinout queda limitado a los modelos/revisiones documentados.


## 2026-12-08 — MAN-M3-SOURCE-CROPS-001 / QA comparativo
- `scripts/qa/m3-image-layout.cjs` ejecutado en run `48162724041`, artifact `16217406698`: PASS en siete viewports.
- Se renderizaron páginas fuente HTML 23/34 y se inspeccionaron capturas web a 390/1440 px. Fotografías de recepción y probador conservan identidad, orden, recorte proporcional y flujo responsive.
- Se cierra el QA visual de los recortes M3. La numeración duplicada queda abierta para cotejo exacto con Word Parte III.

## 2026-12-08 — MAN-M2-EDIT-001
- Se registra la mención metatextual «La Parte VI menciona…» en M2 §2.3.3. Se conserva como requisito la compatibilidad limitada a GV300W/GV310LAU y la verificación de ficha técnica; corrección reservada para fase autorizada.

## 2026-12-08 — revalidación QA run 48162724041
- M2 periféricos PASS en ocho viewports; 37 imágenes, cinco imágenes de micrófono visibles y cero overflow/errores.
- M4, M6, M8, M9, M12, M3 baterías, M7 focalizado, navegación/teclado y sticky offset: jobs PASS.
- QA global responsive aún en ejecución al registrar esta entrada; no se declara resultado global.


## 2026-12-08 — MAN-AUDIT-M1-M12-RESTART-001
- Se reinicia la auditoría visual comparativa desde M1 y en orden hasta M12; los registros previos permanecen como antecedentes.
- Se crea `documentos/gestion/Auditoria_visual_integral_MAN-M1-M12_RESTART-001.md` con alcance, criterios, hallazgos preliminares de M1 y requisitos de revisión de imágenes fuera de contexto y scroll horizontal.
- Se registra la futura reubicación del glosario al final del manual web y la incorporación de ACC, accesorios, ignición, START y SHOCK.
- Sin cambios en contenido ni código productivo; fase actual de auditoría y registro.


## 2026-12-08 — MAN-M5-SRC-001 / cotejo de páginas 35–36
- Se inspeccionaron los renders fuente `manual035.png` y `manual036.png`. Se corrigió la trazabilidad del diagrama coaxial/fibra óptica a p.35; las imágenes de conectores amarillos y cables entrelazados de p.36 corresponden a los recursos `_9` y `_10` de M5.
- Se registró la figura del relé ProLink de p.35 como contenido relacionado con M7 y el metatexto «Aunque este tema se detallará más adelante» en M5.
- Captura web M5 pendiente; sin cambios productivos.


## 2026-12-08 — MAN-M6-VISUAL-002 / cierre de cotejo
- Se compararon las páginas fuente 38–39 con las capturas web M6 de 390/1440 px.
- Se confirma orden, composición y correspondencia de figuras de desmontaje; nota amarilla en el bloque de daños accidentales y triángulo rojo reservado para riesgo eléctrico.
- QA run 48162724041, artifact 16219190560 PASS en siete viewports; 8 imágenes, cero rotas/alt ausentes/overflow/errores.
- Se cierra MAN-M6-VISUAL-002 para el alcance visual; sin cambios productivos durante la auditoría.


## 2026-12-08 — MAN-M1-GLOSSARY-END-001
- `modulos/modulo1.html`: retirado el acordeón del glosario operativo.
- `modulos/modulo12.html`: añadido el glosario después de «Consideraciones finales», conservando el contenido existente y agregando ACC, Accesorios, Ignición (IGN), SHOCK (ahogador) y START (arranque).
- `Auditoria_visual_integral_MAN-M1-M12_RESTART-001.md`, `Tareas_activas_4.md` y `checkpoint.md`: el ciclo se aclara como auditoría focalizada seguida de implementación inmediata; se registra el resultado M1.
- Navegación: reutiliza la enumeración existente de acordeones; no se modifica JavaScript.
- Comparación estructural estática completada; inspección visual responsive pendiente.


## 2026-12-08 — MAN-M5-IMG-002/003 / cotejo de páginas 20, 35 y 36
- Se corrigió la trazabilidad del diagrama coaxial/fibra óptica a página 35.
- Se registró el orden inverso entre diagrama y fotografía del arnés, cinco grupos de imágenes con scroll horizontal y diferencia de color del triángulo de la nota p.36.
- Capturas M5 390/1440: 29 imágenes cargadas, cero rotas/alt ausentes/overflow de página; los grupos internos sí presentan scroll horizontal.
- Sin cambios productivos.

## 2026-12-08 — MAN-QA-EXPECTATIONS-002
- QA global run 48162724041: FAIL, 149 ejecuciones, 57 incidencias. M3 24, M6 8, M7 24, M10 1; error externo de consola YouTube `compute-pressure`.
- Se registran los grupos de fallos para investigación diferenciada; no se reducen umbrales ni se declaran como obsoletos sin cotejo.
- Reporte JSON extraído de forma selectiva del artifact 16218987177 con `unzip -p`; sin cambios productivos.


## 2026-12-08 — MAN-M7-IMG-002
- Se comparó la secuencia GV58LAU de M7 con `manual045.png`. El orden conjunto→lateral→inferior está corregido, pero la web coloca las tres figuras en una sola fila desplazable en escritorio; la fuente muestra una figura ancha arriba y dos detalles debajo.
- Se registra la diferencia de composición y scroll horizontal: 2241 px de contenido frente a 575 px (1024) y 988 px (1440) disponibles. Sin cambios productivos.

## 2026-12-08 — diagnóstico MAN-QA-EXPECTATIONS-002
- Run global 48162724041: 57 incidencias. Se separan expectativas probablemente obsoletas (M3/M6 y dos aserciones M7), un defecto real de composición M7 y un indicador pendiente M10.
- Error `compute-pressure` de YouTube registrado como externo. No se redujeron umbrales ni se modificó el manual.


## 2026-12-08 — MAN-QA-EXPECTATIONS-002 / M10
- Se verificó la incidencia global M10/390: la prueba exigía un indicador horizontal sin existir tablas ni contenedores desplazables.
- Captura y reporte confirman tres acordeones, cero tablas/imágenes y cero overflow. Se registra como expectativa obsoleta; sin cambios productivos.


## 2026-12-08 — MAN-M11-IMG-002 / fotografías ST-907
- Se inspeccionaron medios extraídos de Word/PDF. Word image2 (500×500) combina dispositivo y arnés; PDF p.1 contiene foto de dispositivo (330×196) y foto de arnés (462×225).
- La web utiliza una vista distinta del dispositivo y un diagrama de pines; no referencia las fotografías fuente. Se registra omisión/sustitución y se corrige la conclusión previa de paridad visual completa.
- Recursos candidatos presentes en assets (`st907_dispositivo_interno.jpeg`, `st907_referencia_arnes.webp`) quedan pendientes de cotejo/ubicación. Sin cambios productivos.


## 2026-12-08 — MAN-M1-IMG-001 / cotejo de iconos
- Se inspeccionaron páginas fuente HTML 5–8 (marcadores en blanco) y Word Parte I; no se identificaron figuras técnicas dentro del contenido M1.
- Los tres iconos web mantienen semántica y proporción natural (34×37 px); el glosario ya no está en M1. Se cierra la revisión de iconografía, no el cotejo textual integral.

## 2026-12-08 — MAN-QA-EXPECTATIONS-003 / glosario M12
- El traslado del glosario añadió un acordeón, elevando el conteo de 19 a 20. El test dedicado falló solo por esa expectativa; las capturas 360/390/768/1366 y el job de estructura/figuras pasaron.
- Sin cambios productivos adicionales; privacidad del formulario M12 sigue pendiente.


## 2026-12-08 — MAN-M3-EDIT-001 / MAN-M3-EDIT-002
- Se amplía el registro de numeración duplicada M3 a los encabezados 3.1.2 y 3.1.3. La fuente Word Parte III usa secciones 9–12; la jerarquía web debe resolverse por correspondencia temática.
- Se registra metatexto web-only en §3.1.8 («Para evitar duplicar esa lista… indicados en la fuente»). Mantener el contenido técnico y retirar la referencia editorial en fase autorizada.
- Sin cambios productivos.


## 2026-12-08 — MAN-M8-EDIT-002 / MAN-M9-EDIT-002
- Se detectan cuatro referencias metatextuales residuales en M8 y una en M9 que no aparecen en los Word de fuente. Se mantienen los datos técnicos y advertencias; la corrección deberá eliminar las referencias a «este manual»/«la fuente» sin inventar información.
- Sin cambios productivos.


## 2026-12-08 — MAN-IMG-LAYOUT-004: distribución responsive de imágenes
- Se modificó `assets/js/image-layout.js` para medir el ancho útil del contenedor de contenido y clasificar imágenes según umbrales del 50% y 65%; se centra al 80% la figura que supera 65%, se limita al 50% la que supera 50%, y se mantiene escala natural para figuras menores.
- Se modificó `assets/css/style.css` para permitir filas flexibles y eliminar el scroll horizontal de `.image-sequence` y `.inspection-image-pair`; los recursos conservan su orden.
- Infografías y formularios/órdenes identificados admiten altura máxima de 90vh.
- Estado QA: pendiente inspección visual Chromium; este registro no declara PASS.

- Ajuste de revisión MAN-IMG-LAYOUT-004A: se corrigió el ancho de contenedor de figuras >65% y se limitó al 95% el ancho de las secuencias de figuras pequeñas/medianas. QA render pendiente.

- MAN-IMG-LAYOUT-004B: revisión sintáctica PASS; corregido el ancho del contenedor de figuras grandes y el recálculo del ancho de secuencias al redimensionar. QA visual pendiente.


## 2026-12-08 — MAN-IMG-LAYOUT-004C / QA M7
- Se corrigió la aserción de `qa-visual-manual.yml`: el grupo GV58LAU debe mostrar la imagen general arriba y dos detalles debajo, no forzar todas las figuras a una sola fila.
- La nueva prueba valida orden, wrapping y `scrollWidth <= clientWidth`. Se conserva la verificación de grupos 4/3/2/4, imágenes, alt e iconos.
- Sin cambios en el manual productivo.


## 2026-12-08 — MAN-IMG-LAYOUT-004D / QA de navegación
- La prueba de navegación esperaba scroll horizontal en un grupo de imágenes, contrario a la norma responsive vigente. Se actualizó para exigir scroll en tablas y ausencia de scroll en secuencias.
- Sin cambios productivos.


## 2026-12-08 — MAN-M5-SRC-002 / orden de figuras implementado
- Se corrigió el orden de herramientas, foto de arnés/diagrama coaxial y cables trenzados/conectores conforme a Word Parte II/III.
- Se corrigió la atribución errónea de `manual020.png`, que pertenece a M3. El texto técnico permanece íntegro; comparación de tokens normalizados sin diferencias.
- QA visual pendiente; sin cambios de iconografía.


## 2026-12-08 — MAN-M11-IMG-002 / recuperación de fotografía fuente
- Se añadió la fotografía combinada del dispositivo ST-907 y su arnés (`st907_referencia_arnes.webp`) después de la introducción.
- Se mantiene el diagrama de pines y la vista interna como recursos distintos; no se duplicó la misma foto repetida en Word. QA visual pendiente.


## 2026-12-08 — MAN-IMG-LAYOUT-004E / ancho natural Volvo M7
- Se limita `m7_volvo_distribucion_fusibles_reles.png` a su ancho natural máximo de 432 px, evitando ampliación a 442 px en 1024 px tras el nuevo layout.
- Backup CSS blob `fd34d795ea9e28689d4bab1c2f783a1ea52e9a4e`; QA M7 pendiente.


## 2026-12-08 — MAN-IMG-LAYOUT-004F / M4-M7
- M4: prueba actualizada para validar grupo estático accesible sin scroll, en lugar de exigir una región desplazable con tab stop.
- M7: se limita el contenedor y la imagen Volvo a 432 px, respetando el ancho natural.
- Backups de script y CSS registrados en checkpoint; re-test pendiente.


## 2026-12-08 — M7-IMG-007 / cierre de foto de fusilera
- Word Parte V image8.jpeg y web `m7_bomba_fusible_parte_posterior.jpeg` coinciden visualmente y en tamaño natural 1626×3629. El HTML la referencia una vez; QA 484 confirma carga en ocho viewports.
- Se corrige el nombre del recurso consignado en el registro anterior. M7-IMG-007 cerrado; pendiente re-test del ancho natural de la figura Volvo.


## 2026-12-08 — MAN-IMG-LAYOUT-004G / overflow móvil M7
- La imagen Volvo conserva el límite natural de 432 px en escritorio, pero se ajusta a `max-width:100%` en móvil para evitar overflow a 320–430 px.
- Backup CSS blob `893ae7c4ea177ad60414ef7dfc28576bc9dff408`; re-test pendiente.


## 2026-12-08 — MAN-AUDIT-M1-M12-RESTART-001 · evidencia visual focalizada M1
- Archivo: \`.github/workflows/qa-source-visual-m1.yml\`.
- Se añadió el disparador documental de la auditoría M1 y un job Chromium que captura el módulo en escritorio (1366 px) y móvil (390 px).
- El manifiesto comprueba tres iconos de aviso, carga, pertenencia a sus bloques, proporción intrínseca, paneles expandidos, ausencia de overflow de página y errores de consola.
- No se modificó contenido productivo ni las fuentes. Inspección manual de capturas pendiente.


## 2026-12-08 — MAN-AUDIT-M1-M12-RESTART-001 · corrección de sintaxis del render M1
- Archivo: \`.github/workflows/qa-source-visual-m1.yml\`.
- Run 48171075775: job render-m1-web falló antes de Chromium por un backtick escapado en la ruta de captura.
- Se sustituye la plantilla escapada por concatenación de cadenas. No se cambian las aserciones ni los archivos productivos.
- Backup exacto: blob \`d6e2630b99059d40fd0fb08329b706b4f25f01bc\`. Reejecución pendiente.


## 2026-12-08 — MAN-M11-IMG-002 / reversión por alcance de fuente
- Se retiró del HTML la imagen complementaria `st907_referencia_arnes.webp` porque no pertenece al conjunto de fuentes Manual Borrador solicitado.
- El HTML se restauró byte a byte a la versión previa a la inserción. No se eliminó el asset del repositorio. QA posterior pendiente.


## 2026-12-08 — MAN-AUDIT-M1-M12-RESTART-001 · depuración del render M1
- Se retiró del workflow M1 el job que renderizaba PDF p.32–33 y Word Partes III/VI/VII, fuera del alcance de este módulo.
- Se añadieron capturas móviles individuales para los tres bloques de advertencia y coordenadas de imagen/bloque en el manifiesto.
- Evidencia base: run 48171276953; PDF/Word p.5–8 y web 1366/390. No se detectaron figuras fuente omitidas ni overflow de página.
- No se modificó contenido productivo; inspección final de las capturas individuales pendiente.


## 2026-12-08 — MAN-AUDIT-M1-M12-RESTART-001 · cierre M1
- Comparación visual PDF p.5–8, Word Parte I p.6–9 y M1 web completada.
- No hay figuras técnicas fuente omitidas en M1; tres iconos web visibles, con proporción correcta y dentro de sus advertencias.
- Chromium 1366/390: cero overflow de página y cero errores de consola; scroll interno de tabla móvil validado.
- Glosario al final de M12 verificado con 36 términos.
- No se modificó código productivo de M1 por ausencia de discrepancias visuales.
- Evidencia: run 48172180752; artefactos 16221484027 y 16220694440.
- Siguiente etapa: M2, revisión de modelos GPS y sus imágenes.


## 2026-12-08 — MAN-AUDIT-M1-M12-RESTART-001 · corrección visual M2
- Se elimina la referencia duplicada a \`m1_modelos_de_gps_y_sus_funciones_1.png\` y el recorte front/rear.
- El grupo inicial usa los dos recursos completos \`_1.png\` y \`_2.png\`, una vez cada uno, en cuadrícula estática 2:1 sin scroll.
- Se elimina el CSS específico de recorte y se añade QA para conteo, proporción, scroll interno y capturas 390/1440.
- No se modifican las galerías de periféricos ni los documentos fuente.
- Backups: módulo2 \`01eef5bea88d250213e8d1b5615d0d9f9b4cf60f\`; CSS \`8440ad63507985c427530fa2b7a7da8f6b7d07e8\`; script QA \`55a7abe047f2dbdc002b2c6646af208f3154b967\`.
- QA posterior pendiente.


## 2026-12-08 — MAN-AUDIT-M1-M12-RESTART-001 · segundo grupo de unidades M2
- Se detectó que las imágenes \`_3.png\` y \`_4.png\` también formaban una secuencia horizontal y requerían desplazamiento.
- Se reorganizan como segundo grupo estático 2:1, sin recorte, junto con la primera corrección de los modelos iniciales.
- QA ahora valida dos grupos y cuatro recursos, una sola referencia por archivo, proporción, cero scroll interno y capturas a 390/1440 px.
- El run 48174198394 es previo a esta ampliación y no cierra M2.


## 2026-12-08 — MAN-AUDIT-M1-M12-RESTART-001 · ajuste de proporción M2
- Primer QA de dos grupos: sin overflow global/interno y cuatro imágenes cargadas en ocho anchos.
- Se detectó estiramiento del GV75W en 768/850/1440 por ancho forzado y altura máxima.
- CSS ajustado a \`width:auto\` y \`max-width:100%\` para preservar proporción, con altura automática y máximo de 240 px.
- Evidencia del fallo: run 48174686692, artefacto 16224805532. Reejecución pendiente.


## 2026-12-08 — MAN-AUDIT-M1-M12-RESTART-001 · cierre M2
- Corregidos ambos grupos de unidades GPS: se retiraron referencias duplicadas y secuencias horizontales; dos imágenes completas por grupo en cuadrícula estática.
- Ajuste final CSS conserva proporción de imágenes verticales en todos los anchos.
- QA M2 PASS: 8 viewports, cero overflow global/interno, 36 imágenes, 7 galerías, 18 figuras, cero errores; capturas 390/1440 revisadas.
- HTML5 y CSS conformance PASS.
- Evidencia: run 48175178327, artifact 16223878738.
- M2 cerrado; siguiente etapa M3.


## 2026-12-08 — MAN-AUDIT-M1-M12-RESTART-001 · preparación de auditoría M3
- Se confirma el alcance M3 en páginas fuente 23–35; páginas14–20 se reservan para M5.
- Se detectan cuatro SVG inline que recortan páginas completas (dos de recepción p.23 y dos de probador p.34).
- Se localizan los originales del probador en Word Parte III (image19 bajo, image18 alto).
- Se añade al workflow de extracción la publicación verificable de todos los medios de Word Parte II para localizar las fotos originales de recepción.
- Sin cambios todavía en el módulo web M3; auditoría en curso.


## 2026-12-08 — MAN-AUDIT-M1-M12-RESTART-001 · M3 diagnóstico visual
- Se corrige la extracción de medios Parte II para usar las rutas verificadas del inventario, tras fallo por asumir un directorio no existente.
- Se documentan diferencias confirmadas: grupo 3.1.8 con cuatro imágenes en secuencia, foto compuesta de baterías duplicada, orden incorrecto del bloque p.34 y cuatro SVG recortados de páginas fuente.
- El par exterior p.31 se mantiene vertical por coincidencia con la fuente; se corregirá la expectativa errónea del QA global.
- QA responsive global 48175178327 falló con 181 incidencias en varios módulos; QA focalizado M2 sigue PASS.


## 2026-12-08 — MAN-AUDIT-M1-M12-RESTART-001 · detalle M3 p.23–35
- Se identifica que la versión Word Parte II usa un infográfico de cuatro pasos en p.23, distinto de las dos fotos PDF/HTML; se prioriza PDF/HTML y se extraen medios embebidos PDF.
- Hallazgos confirmados: secuencia horizontal incompleta p.30; imagen compuesta de baterías repetida p.33; orden incorrecto p.34; recortes SVG de p.23/p.34; par exterior p.31 vertical conforme a fuente.
- Se añade publicación selectiva de medios PDF M3 p.23–35.


## 2026-12-09 — Continuidad de auditoría MAN-M5-VISUAL-004
- Archivo: `documentos/gestion/Auditoria_MAN-M5-VISUAL-004.md`. Se registró el inventario vigente de M5 (17 imágenes, 16 rutas), la estructura de tres acordeones/paneles y la correspondencia de orden de figuras de páginas fuente 35–36.
- Archivos: `documentos/gestion/Tareas_activas_10.md`, `documentos/gestion/checkpoint.md` y `documentos/gestion/Plan_MAN-M5-VISUAL-004.md`. Se actualizó el estado de auditoría y se corrigió el conteo histórico de cuatro a tres acordeones/paneles tras la migración de herramientas.
- Hallazgos registrados: oración de 5.3 interrumpida por tres imágenes; metadato `<title>` desactualizado; cotejo Word pendiente para 5.1/5.2; confirmación pendiente de selección de relé p.35 en M7; posible solapamiento de avisos de batería.
- Sin cambios en HTML, CSS, JavaScript, imágenes ni otros recursos. La inspección renderizada M5 continúa pendiente.


## 2026-12-09 — MAN-M5-CLOSE-001 · inicio de cierre del módulo 5
- Auditoría adicional confirmó la oración de 5.3 interrumpida por tres imágenes, galería p.36 sin wrapper efectivo, dos advertencias de batería separadas y metadato M5 desactualizado.
- Se confirmó que M7 presenta imágenes de relés de 12 V/24 V pero carece del criterio textual de selección según voltaje de la fuente p.35.
- Se detectó H1 M3 desactualizado tras la reubicación del catálogo de herramientas; esto provoca un falso fallo en el integrador heredado.
- Se registraron respaldos exactos por SHA en la auditoría y checkpoint. No se modificó contenido productivo en esta fase.


## 2026-12-09 — MAN-M5-CLOSE-001 · precisión del inventario QA
- El test focalizado se ajusta a 16 etiquetas img vigentes: al consolidar la advertencia global de batería en 5.2 se elimina su segundo icono duplicado, no una figura de contenido. Se conservan 14 imágenes de contenido y dos iconos de aviso.


## 2026-12-09 — MAN-M5-SRC-003 · brecha de seguridad detectada
- Se comprobó que M5 5.3 no conserva los criterios de suspensión previamente aprobados en MAN-SRC-097. Se registró la restauración de esos criterios en el módulo 5, con backup exacto de HTML y QA en auditoría/checkpoint. Sin cambio productivo en esta fase.


## 2026-12-09 — MAN-M5-SRC-003 · recuperación de criterios de suspensión
- Se restauró en M5 §5.3 la advertencia roja de seguridad previamente aprobada: suspender ante señal desconocida, falta de diagrama/documentación, método no autorizado o posible afectación de sistemas críticos; no probar CAN/LIN, airbags ni salidas de módulos; no intervenir alta tensión en híbridos/eléctricos y derivar a personal autorizado.
- Se amplió el QA focalizado para comprobar el bloque, tres avisos y 17 imágenes.


## 2026-12-09 — MAN-M5-CLOSE-001 · robustez de validación de advertencia
- El integrador ahora valida en minúsculas el encabezado «CRITERIOS PARA SUSPENDER LA INTERVENCIÓN», evitando un falso negativo por versales. Se mantienen las comprobaciones de contenido técnico.


## 2026-12-09 — MAN-M5-ORDER-002 · fragmento residual detectado
- Se detectó un fragmento duplicado de la oración sobre cortes accidentales después de las imágenes 1–3 de 5.3. Se registró su eliminación puntual y la verificación automatizada para conservar el flujo de lectura.


## 2026-12-09 — MAN-M5-ORDER-002 · corrección del flujo de lectura
- Retirado el fragmento duplicado de la oración de prevención de cortes que quedaba después de las imágenes 1–3. Se conserva la oración completa antes de las imágenes y el contenido de técnicas; integrador y QA verifican que el fragmento no reaparezca.


## 2026-12-09 — MAN-M5-SOURCE-004 · ampliar cotejo Word
- El extractor focalizado ahora incluye Partes I, II y III para verificar cobertura de 5.1/5.2 y registra contexto de las referencias de medios de Parte III asociadas a páginas 35–36. La decisión de orden visual se basará en la página renderizada del PDF y quedará documentada frente al orden de referencias Word.


## 2026-12-09 — robustez idempotente del integrador ST-907
- `scripts/integrar_st907_sin_pdf.py` reconoce las figuras de dispositivo y formulario ya integradas en M11, aunque utilicen las clases actuales, y evita duplicarlas o fallar por una clase histórica. Backup exacto: `6e7e03be54cda7905e00d9bf5d9159bc335ae8d8`.


- Corrección del detector idempotente ST-907: regex de extensión y etiqueta figure con escapes literales correctos; backup previo `6e7e03be54cda7905e00d9bf5d9159bc335ae8d8`.


- Corrección de escapes regex del detector idempotente ST-907 (extensiones .png/.jpeg/.webp y límite de palabra figure); backup previo `6e7e03be54cda7905e00d9bf5d9159bc335ae8d8`.


## 2026-12-09 — MAN-M5-CLOSE-002 · evitar duplicación entre M1 y M5
- La verificación de M1 §1.4 confirma que multímetro y probador de línea, sus limitaciones y precauciones ya están en el destino solicitado. M5 conservará solo el resumen de criterios de suspensión, no una copia del procedimiento de herramientas.
- Se actualizará la matriz de trazabilidad: Parte III, herramientas a M1 §1.4; selección del relé por tensión a M7.


## 2026-12-09 — MAN-M5-CLOSE-002 · consolidar trazabilidad entre módulos
- Se compactó la advertencia roja de M5 §5.3 para mantener criterios de suspensión y evitar duplicar el detalle de instrumentos que ya está en M1 §1.4.
- La matriz se actualizó: Parte III herramientas a M1 §1.4; VI.3 selección del relé según 12/24 V a M7. M7 distingue vehículos ligeros (12 V habituales) y pesados (24 V habituales), sujeto a confirmar la tensión nominal del relé específico.


## 2026-12-09 — restaurar registro de auditoría ST-907
- Se creó `documentos/gestion/Auditoria_MAN-SOURCE-MIGRATION-NO-PDF-003.md`, requerido por el integrador/workflow de extracción. Registra que M11 conserva las tres figuras estáticas y no tiene visor PDF; no declara cerrada la revisión visual/Beta de M11.


## 2026-12-09 — MAN-M5-IMG-003 · composición responsive de grupos restantes
- Se registró la normalización de tres grupos de imágenes que aún estaban apilados o no tenían contenedor de cuadrícula: seguridad personal (3), prevención de cortocircuito (3) y técnica de destornillador (2). Se conservarán proporciones y orden, con cuadrícula adaptable a escritorio/tablet/móvil.


## 2026-12-09 — MAN-M5-IMG-003 · cuadrículas y orden editorial
- Se implementaron cuadrículas responsive para los grupos de seguridad personal (3 imágenes), prevención de cortocircuito (3), técnica de destornillador (2) y cables/conectores p.36 (2). Reglas: 3/2/1 columnas para grupos de tres según escritorio/tablet/móvil y 2/1 para pares.
- M5 §5.1 ahora tiene subtítulos claros y figuras agrupadas; §5.3 utiliza encabezados, párrafos y listas semánticas. En móvil el texto se alinea a la izquierda.
- QA focalizado ampliado para medir columnas, grupos, overflow y alineación en siete viewports.


## 2026-12-09 — MAN-M5-IMG-003 · actualizar aserción de texto
- La primera revisión renderizada confirmó las cuadrículas en móvil/escritorio y la ausencia de desbordamiento. Se actualizó el test y el integrador para verificar la redacción final de la oración de prevención de cortes; el fallo anterior provenía de una expectativa textual desactualizada.


## 2026-12-09 — QA navegación tras traslado de herramientas
- La prueba de navegación ya no busca el antiguo acordeón de herramientas en M3. Verifica el panel `m1-herramientas-equipamiento` en M1 y luego abre M3 para comprobar recepción y ampliación de formularios. Backup: `d35b567e31e207736d18285f11ee6bb34eaecca9`.


## 2026-12-09 — corrección del selector de ampliación M3 en QA
- El test de navegación seleccionaba el primer `a.image-zoom-link` y encontraba «Ver orden ampliada», no el enlace del formulario. Ahora filtra por el href específico `m3_formato_orden_trabajo_recepcion.webp`. Backup: `2ba6515fe4f32b7f33ca858006c73d7cfa471340`.


## 2026-12-09 — MAN-M1-IMG-FLOW-001
- `modulos/modulo1.html`: se agruparon la imagen original del multímetro y su título/descripción en una composición horizontal; imagen a la izquierda y texto a la derecha. Se conserva la ruta y el texto alternativo del recurso.
- `assets/css/style.css`: se añadieron reglas acotadas a `.m1-tool-intro`, con columna de imagen proporcional, altura máxima de 190 px y adaptación sin apilar en móvil.
- `documentos/gestion/Auditoria_visual_integral_MAN-M1-M12_RESTART-001.md`: se registran hallazgo, alcance, respaldo y pruebas pendientes.
- `documentos/gestion/Checkpoint.md`: actualizado con el estado y el siguiente paso.
- Sin cambios en JavaScript, advertencias ni contenido posterior del módulo. Render visual y Code Review pendientes.


## 2026-12-09 — VIS-REF-001 / regla visual para imágenes de referencia
- Se creó `documentos/gestion/Regla_visual_imagenes_referencia.md` para establecer como criterio permanente que las imágenes de referencia explicativas se agrupen junto al título y descripción, preferentemente imagen a la izquierda y texto a la derecha.
- Se documentan proporciones, adaptación móvil, conservación de recursos, límites para infografías/formularios y reutilización del patrón CSS existente.
- La regla incluye el criterio de aprobación solicitado: sintaxis y revisión de alcance/diff, sin pruebas locales o visuales cuando el usuario así lo indique.

## 2026-12-09 — MAN-M1-IMG-FLOW-002 / probador de línea
- `modulos/modulo1.html`: se movió `m1_herramientas_necesarias_1.png` junto al título y la descripción introductoria del probador de línea, con imagen a la izquierda y texto a la derecha.
- Se conservaron el texto técnico, el orden de usos, tipos, limitaciones, precauciones y criterios de suspensión, además de la ruta y el texto alternativo de la imagen.
- Se reutiliza el CSS existente de `.m1-tool-intro`; no se modifican hojas de estilo ni JavaScript.
- Revisión prevista: sintaxis y alcance del diff únicamente, sin pruebas locales/visuales.


### Cierre de revisión — MAN-M1-IMG-FLOW-002
- Sintaxis del fragmento HTML: PASS (etiquetas anidadas balanceadas y etiqueta de imagen cerrada).
- Integridad: PASS (una referencia a la imagen; texto técnico y criterios de seguridad conservados).
- Alcance del diff: PASS (traslado de la figura y actualización de documentación contextual/seguimiento).
- Pruebas locales y visuales: omitidas por instrucción expresa del usuario.
- Commit: `f5a5b7b237d87606c8379a4795d24c2bc22fdd76`.


## 2026-12-09 — MAN-M1-IMG-FLOW-003 / cuatro imágenes de herramientas
- Se aplicó VIS-REF-001 exclusivamente a `m1_herramientas_necesarias_2.png`, `m1_herramientas_necesarias_4.png`, `m1_herramientas_necesarias_5.png` y `m1_herramientas_necesarias_6.png`.
- Las imágenes se colocaron junto al título y la descripción introductoria de sus apartados, a la izquierda del texto.
- Se conservaron las rutas, nombres, textos alternativos y contenido técnico de las secciones.
- No se modificaron otras imágenes, CSS ni JavaScript.
- Revisión de aprobación: sintaxis y diff/alcance; pruebas locales y visuales omitidas por instrucción expresa.


### Cierre de revisión — MAN-M1-IMG-FLOW-003
- Sintaxis: PASS; los cuatro bloques tienen etiquetas `div` y `p` balanceadas y las etiquetas `img` están cerradas.
- Integridad: PASS; cada una de las cuatro imágenes solicitadas aparece exactamente una vez. La comparación de referencias `src` antes/después confirma que no se agregó, eliminó ni sustituyó ningún otro recurso de imagen.
- Alcance: PASS; el patch de HTML limita los cambios a las cuatro figuras solicitadas. No se modificaron textos técnicos, CSS ni JavaScript.
- Pruebas locales y visuales: omitidas por instrucción expresa del usuario.
- Commit: `48492b3ed7a20cdcfe98aeeafce2623601483973`.


## 2026-12-09 — MAN-M2-PIN-TABLE-001 / auditoría
- Se cotejó M2 §2.3 con `documentos/fuentes/manual/manual.html`, página 12. La fuente presenta diez pines comunes en una tabla de cuatro columnas (Pin, Color, Función y Descripción Técnica); la web los mostraba en listas.
- Se registró la preservación separada de los seis pines adicionales (4, 5, 7, 12, 15 y 16), que no forman parte de la tabla fuente.
- Alcance de implementación: tabla semántica adaptable en `modulos/modulo2.html` y estilo CSS exclusivo de M2; sin alterar otros contenidos ni recursos.
- Respaldo previo: HTML `a3ee3196bf8d41dd8f0c4c15afcc954b2286f3a4`; CSS `0421d7d339e9bcdf0c36d8cd64902380c2efd8b6`.


## 2026-12-09 — MAN-M2-PIN-TABLE-001 / implementación
- `modulos/modulo2.html`: la lista de pines comunes se convirtió en tabla semántica de cuatro columnas, con diez filas en el mismo orden de la página 12 de la fuente.
- Los seis pines adicionales (4, 5, 7, 12, 15 y 16) se conservaron en una sección complementaria independiente.
- `assets/css/style.css`: se añadieron estilos exclusivos `.m2-pin-table`, con columnas de ancho definido, ajuste de texto y tipografía/espaciado adaptables en móvil; no se fuerza scroll horizontal.
- Se preservaron las asignaciones y descripciones complementarias; no se modificaron imágenes, advertencias ni otros módulos.
- Respaldo previo: HTML `a3ee3196bf8d41dd8f0c4c15afcc954b2286f3a4`; CSS `0421d7d339e9bcdf0c36d8cd64902380c2efd8b6`.
- Validación estática focalizada: PASS. Revisión visual en navegador pendiente.


## 2026-12-09 — MAN-M2-PIN-TABLE-001-R1 / hallazgo de Code Review
- La revisión del diff detectó que la conversión de la lista a tabla omitió accidentalmente el icono de masa `m1_modelos_de_gps_y_sus_funciones_7.png` del pin 6.
- Se registró la restauración del mismo recurso, ruta y texto alternativo dentro de la fila del pin 6. No se autoriza eliminar ni sustituir este recurso.
- Respaldo previo a la corrección: `modulos/modulo2.html` blob `87b196a1b31f304567d2c3166d595527a33631f1`.


## 2026-12-09 — MAN-M2-PIN-TABLE-001-R1 / corrección de revisión
- Se restauró en la fila del pin 6 el icono de masa original `m1_modelos_de_gps_y_sus_funciones_7.png`, con su texto alternativo.
- La comparación de referencias de imagen del módulo frente al respaldo previo a la conversión confirma igualdad de rutas y cantidades.
- Alcance limitado a la celda del pin 6. No se modificaron otras imágenes, filas ni estilos.
- Code Review estático: PASS. Render visual en navegador pendiente.


## 2026-12-09 — MAN-M2-PIN-TABLE-001 / cierre técnico
- Code Review aprobado tras restaurar el icono de masa original asociado al pin 6.
- Verificación estática final: diez filas, cuatro encabezados, seis asignaciones complementarias preservadas, 14 referencias de imagen idénticas al respaldo y CSS con llaves balanceadas.
- Commits: auditoría `0d982f8f7298ed9a8815ba62f1542aa51c7337ed`; implementación `d7a8e364bfab87343458590646ba3d5ddea9b522`; hallazgo `ef1ba726d93851b4a9ec5a146e28ef373719c610`; corrección `f4e99ac378c2ba71bb3711cc9e2278c72aeb12e1`.
- Flujos CI de QA responsive, conformidad HTML5, QA visual M1 y extracción de fuentes quedaron queued/pending al consultar; no se reportan como aprobados.
- Revisión visual manual del navegador pendiente.


## 2026-12-09 — MAN-M2-OTHER-PINS-TABLE-001 / auditoría
- Se auditó «Otros pines del conector» en `modulos/modulo2.html` contra la página 12 de `documentos/fuentes/manual/manual.html`.
- Se identificaron once viñetas; se preservarán sus textos, orden y agrupación de los pines 9–10. Las referencias repetidas a pines ya descritos se mantienen porque incluyen observaciones adicionales.
- Se respaldaron antes de la implementación los blobs de `modulos/modulo2.html` (`213a1c5847610e3b2fdf53bc99e80d2bb874a9de`) y `assets/css/style.css` (`0a2963c6bf0b7d118f267a07f2608e2d695b0d3a`).
- Implementación pendiente: tabla compacta y responsive con estilos exclusivos del apartado.


## 2026-12-09 — MAN-M2-OTHER-PINS-TABLE-001 / implementación
- `modulos/modulo2.html`: se reemplazaron once viñetas de «Otros pines del conector» por una tabla semántica de cuatro columnas (Pin, Color, Señal y Función/observación), manteniendo orden, once descripciones y agrupación de pines 9–10.
- Se conservaron las menciones de pines 8, 9–10, 11, 13 y 14 porque incluyen observaciones complementarias; no se descartó información.
- `assets/css/style.css`: se añadió `.m2-other-pins-table`, con encabezado oscuro, badges numéricos, filas alternas, padding compacto y reglas móviles. No se fuerza ancho mínimo ni desplazamiento horizontal.
- Se verificó la integridad de las referencias de imágenes del módulo contra el respaldo previo.
- Validación estática: PASS. Revisión visual en navegador pendiente.


## 2026-12-09 — MAN-M2-OTHER-PINS-TABLE-001 / Code Review y cierre
- Code Review estático: PASS; sin blocking issues. El diff productivo se limita al apartado «Otros pines del conector» y sus estilos específicos.
- Pruebas estáticas: 11 filas, 4 encabezados, 11 descripciones completas, agrupación 9–10 y 14 referencias de imagen sin cambios; CSS balanceado.
- GitHub Actions: QA responsive, conformidad HTML5 y QA visual M11 queued; extracción de fuentes pending al momento de la consulta.
- Render real en navegador pendiente; no se declara aprobación visual.
- Commit de implementación: `b7adc7799f232ded1de1e46d826bb89c245b029d`.


## 2026-12-09 — MAN-M2-CAPTION-001
- `modulos/modulo2.html`: se simplificó el pie de `m2_arnes_gv300_conexiones_fuente.png` a «Arnés de las unidades serie GV300 y sus variantes».
- Se retiró la afirmación general sobre igualdad de funciones y colores; el caption ahora identifica la figura sin añadir declaraciones que puedan cuestionar la autoridad del manual.
- Imagen, ruta, texto alternativo, ubicación y estructura se conservaron. Cambio puntual registrado; `main` no se modifica.


## 2026-12-09 — CAPTION-001 / norma editorial de pies de imagen
- Se crea `documentos/gestion/Norma_editorial_pies_imagen.md` como norma permanente para todos los módulos del manual web.
- Los captions deben identificar la imagen de forma breve, directa y neutral; no deben incluir metacomentarios, dudas editoriales, afirmaciones generales innecesarias ni explicaciones técnicas que correspondan al cuerpo del contenido.
- Se establece preservar imagen, ruta, texto alternativo, ubicación y estructura al corregir únicamente un caption.
- La norma complementa CONTEXT-001 y VIS-REF-001. `NORMAS_DESARROLLO.md` permanece sin modificaciones por su restricción expresa.


## 2026-12-09 — MAN-M2-TABLE-CONSISTENCY-001
- `modulos/modulo2.html`: la tabla «Pines que se utilizan comúnmente» (2.3) ahora comparte la clase visual `.m2-other-pins-table` y los distintivos numéricos de «Otros pines del conector».
- `assets/css/style.css`: se definieron proporciones de columnas exclusivas para la tabla 2.3 en escritorio y móvil; la tabla complementaria conserva sus reglas originales.
- Se conservaron diez filas, cuatro encabezados, descripciones, orden e icono de masa del pin 6. La comparación de contenido normalizado y las 14 referencias de imagen antes/después resultaron idénticas.
- Validación estática y Code Review: PASS. Render visual real en navegador pendiente.

## 2026-12-09 — MAN-M2-GV58LAU-COLOR-TABLE-001
- modulos/modulo2.html: la lista «Código de Colores GV58LAU» se convirtió en una tabla semántica de dos columnas (Color y Función), compartiendo el estilo .m2-other-pins-table con las tablas anteriores del módulo.
- assets/css/style.css: se añadieron proporciones específicas de dos columnas (30/70 en escritorio y 34/66 en móvil), sin alterar los estilos de las otras tablas.
- Se conservaron las seis asignaciones y la aclaración de alimentación 8–32 V con confirmación en la etiqueta y ficha técnica de la revisión exacta. Imagen, advertencia posterior y demás contenido permanecen intactos.
- Validación estática y Code Review: PASS. Las 14 referencias de imágenes son idénticas al respaldo previo. Inspección visual real en navegador pendiente.


## 2026-12-09 — MAN-M2-POWER-RANGE-001
- `modulos/modulo2.html`: se eliminaron de las tres tablas del Módulo 2 las referencias a consultar etiquetas o fichas técnicas para confirmar el rango de alimentación.
- Las filas de alimentación de GV300 y GV58LAU ahora indican el rango general de **12–36 V DC**, sin advertencias ni condiciones adicionales de verificación documental.
- Se conservaron las demás descripciones funcionales de las filas. No se modificaron imágenes, estilos ni estructura de las tablas.
- Validación estática: PASS — tres tablas inspeccionadas; cero referencias obsoletas a 8–32 V o a confirmaciones en etiqueta/ficha técnica dentro de ellas.

## 2026-12-09 — MAN-M2-GV75W-CABLE-TABLE-001
- `modulos/modulo2.html`: el listado «Configuración de Cables GV75W» se convirtió en una tabla semántica de dos columnas (Color y Función), reutilizando el estilo compartido de las tablas del módulo.
- `assets/css/style.css`: se añadieron proporciones específicas 30/70 en escritorio y 34/66 en móvil, limitadas a la tabla GV75W.
- Se conservaron las cuatro asignaciones: Rojo/Positivo (+), Negro/Negativo (-), Blanco/Ignición y Azul/Bloqueo de Motor. La imagen, su texto alternativo, ubicación y advertencia posterior permanecen intactos.
- Validación estática: dos encabezados, cuatro filas, 14 referencias de imagen sin cambios, HTML fuera del bloque objetivo idéntico al respaldo y CSS balanceado.
- Code Review estático: PASS. Inspección visual real en navegador pendiente.
- Commits de implementación: HTML `c5541c57810b7d134684c487ef1d065710f08c5e`; CSS `9e03c4a5ae8bc0356a90c837e0c8e58349716bbe`.


## 2026-12-09 — MAN-M2-GV75W-NEGATIVE-CONNECTOR-001
- `modulos/modulo2.html`: se actualizó exclusivamente el párrafo de la advertencia final del modelo GV75W.
- La nota identifica el defecto en el contacto del pin negativo e indica realizar derivaciones o puentes para sortearlo, sin retirar ni eliminar el conector.
- Se conservaron el icono, la estructura, la ubicación, la imagen y el resto del contenido del módulo.
- Comparación contra el respaldo exacto: PASS; la única diferencia corresponde al párrafo solicitado. Revisión visual real en navegador pendiente.
- Commit HTML: `af82be6a4df4f0c75b61e466ad4c09a9ca4f6ce7`.


## 2026-12-10 — MAN-M1-ACCORDION-DIVS-001
- `modulos/modulo1.html`: se reubicó el cierre de `div` que terminaba prematuramente el acordeón 1.4 «Herramientas y equipamiento técnico». Las instrucciones restantes del multímetro, los demás bloques de herramientas y la preparación de materiales quedan dentro del panel.
- Se conservaron los seis bloques de composición horizontal: imagen a la izquierda y título/primer párrafo a la derecha. No se modificaron textos, imágenes, atributos, CSS, JavaScript ni otros módulos.
- Validación estática: PASS — etiquetas balanceadas; seis composiciones y doce imágenes dentro del panel; títulos y preparación logística dentro del acordeón.
- Code Review estático: PASS. Prueba visual en navegador pendiente; no se declara aprobación visual.
- Respaldo previo: blob `a72907ece987fddb554c5a9631ed34d9885ae9d8`. Commits: auditoría `92c14a558f0472ccf9202c00fd799e5c2101cc9c`; implementación/corrección `2fb80aaa13d7dee0ff1c8f4a71721d8aa24a2b4a`, `17c7186ab259492b83ef9e461dd854b371a3e7b1`.


## 2026-12-10 — MAN-M3-BATTERY-ACCORDION-001
- `modulos/modulo3.html`: «Verificación del sistema de baterías» ahora cuenta con botón acordeón independiente y panel propio, con la explicación, los diagramas de conexión, la fotografía y los subapartados asociados dentro del panel.
- El tema queda disponible en el índice lateral mediante el identificador `m3-verificacion-sistema-baterias`.
- Se eliminó el número duplicado del encabezado «Identificación del voltaje de operación» y se ajustó la numeración de los dos subapartados de baterías a 3.2.1.1 y 3.2.1.2.
- Respaldo previo: blob HTML `3360ce95034bbea3e1d38e01f46518a16dbbf16b`. Revisión visual real en navegador pendiente; `main` permanece sin modificaciones.

- `assets/js/navigation.js`: el índice lateral agrupa «Verificación del sistema de baterías» como subtema de «3.2. Consideraciones de preinstalación», conservando su enlace directo al panel.


## 2026-12-10 — MAN-M3-PREINSTALL-LAYOUT-002
- `modulos/modulo3.html`: se corrigió la numeración de «Selección del relé adecuado» de 3.2.3 a 3.2.2.
- Las imágenes de tablero, toma de corriente/adaptador y probador de línea se colocaron debajo de sus respectivos elementos de la lista de verificación; adaptador/toma y probador se muestran en pares horizontales.
- Se añadió al texto de toma de corriente la indicación explícita de medir la tensión disponible con multímetro.
- La imagen `m1_inspeccion_de_vehiculo_10.png` se integró a la derecha del texto de selección del relé mediante una composición responsiva.
- `assets/css/style.css`: se añadieron reglas específicas para estas composiciones; no se modificó la lógica de navegación ni acordeones.
- Respaldo previo: HTML `45f72d84652ff79e8249a980b49100341c09e779`; CSS `b82f4562335d1e271c23b4b05b604606290d0a9f`.
- Revisión estática posterior; validación visual en navegador pendiente.


## 2026-12-10 — MAN-M3-SECTION-HIERARCHY-003
- `modulos/modulo3.html`: §3.1.14 «Registro de la Orden de Trabajo» quedó como sección normal, sin botón acordeón.
- §3.2 «Consideraciones de preinstalación» ahora es el acordeón principal y contiene todo el contenido de preinstalación hasta §3.2.2.
- §3.2.1 «Verificación del sistema de baterías» quedó como encabezado normal. Se retiraron los encabezados 3.2.1.1 y 3.2.1.2 y se integraron sus explicaciones dentro de la misma sección, conservando listas e imágenes.
- `assets/js/navigation.js`: el índice lateral ahora muestra el acordeón §3.2 y sus subtemas identificados, incluida §3.2.1 y §3.2.2.
- Validación estática: PASS — etiquetas div/button balanceadas; un botón y un panel asociados para §3.2; sin acordeones en §3.1.14 ni §3.2.1; sin encabezados 3.2.1.1/3.2.1.2.
- Code Review estático: PASS. Validación visual en navegador pendiente.
- Respaldos previos: HTML `da69c959adbcc855efa77ac06be26ed874bd1b20`; JS `9dc7f3a9c77db521d045e379ba589cf83c2c9fcb`.
- Commits: auditoría inicial `c25f39d519f0173264d4cd7005537f2bb3cfc90b`; HTML `f0efdcf214e31c34933fea811d09532427ba3181`; navegación `cd9e83b750381dd6a40870f0913f89a0bf121e01`; limpieza de navegación `c533b12a515d9a5fc055d95991f5d558b8ea796b`; cierre de auditoría `6b0c934058c5f31fa0cc0d860a01f3e418a549d9`.


## 2026-12-10 — MAN-M3-MAIN-SECTIONS-004
- `modulos/modulo3.html`: se establecieron cinco secciones principales con acordeón: 3.1 Formularios de recepción; 3.2 Recepción del vehículo; 3.3 Protocolo de inspección vehicular; 3.4 Inicio del procedimiento de instalación; y 3.5 Consideraciones de preinstalación.
- Se reorganizaron los subtemas con numeración jerárquica secuencial: 3.2.1–3.2.3; 3.3.1–3.3.8 (incluidos 3.3.7.1 y 3.3.8.1); 3.4.1; 3.5.1–3.5.2.
- Se conservaron los identificadores de ancla y el contenido técnico, imágenes, listas y advertencias. Se actualizó la referencia interna de §3.1.6 a §3.3.1.
- `assets/js/navigation.js`: el índice ahora presenta todos los acordeones principales del módulo 3 y los encabezados de cada panel como subtemas.
- Validación estática: balance de etiquetas, asociación de botones y paneles, estructura de cinco acordeones principales, numeración y referencias internas. Prueba visual en navegador pendiente.
- Respaldo previo: HTML `facd90de2e9d6e57a6b9c99375bf8140dc71478c`; JS `1879d7869682af8d989505a90178047359733a2e`.
- Auditoría inicial `d19e4e38282daecfeebbd26b5a1b5a3fb230c3e8`; commits HTML y navegación registrados en la auditoría del cambio.


## 2026-12-10 — MAN-M3-OT-POSITION-005
- modulos/modulo3.html: se trasladó «Registro de la Orden de Trabajo» desde §3.4.1 al protocolo de inspección vehicular, como §3.3.8, inmediatamente después de la inspección exterior y antes de la comunicación con el cliente.
- «Comunicación de resultados al cliente» pasó a §3.3.9 y su subapartado de informe a §3.3.9.1.
- Se verificó que la comunicación ya incluía la solicitud de teléfono y firma; se precisó la redacción para indicar expresamente que el técnico debe solicitar el número de contacto y la firma del cliente.
- Se conservó el identificador m3-registro-orden-trabajo y el contenido de registro de información de instalación. No se modificó la navegación ni otros módulos.
- Respaldo previo HTML: facd90de2e9d6e57a6b9c99375bf8140dc71478c. Auditoría registrada en Auditoria_visual_integral_MAN-M1-M12_RESTART-001.md.
- Validación estática focalizada; revisión visual en navegador pendiente. main permanece sin modificaciones.


## 2026-12-10 — MAN-M4-M5-ORDER-SECURITY-001 / auditoría inicial
- Se auditó la estructura actual de `modulos/modulo4.html`, `modulos/modulo5.html` y la generación del índice lateral en `assets/js/navigation.js`.
- Se identificó el traslado de las medidas de seguridad personal, prevención de accidentes, prevención de cortocircuitos y manejo de herramientas al primer acordeón del módulo 4; el bloque de identificación de cables especiales quedará después de higiene y seguridad.
- Se identificó el traslado íntegro de «Arnés y conexiones» al módulo 5, con sus cuatro secciones principales y contenido subordinado.
- Se confirmó la presencia de las cuatro imágenes `m4_higiene_orden1.png` a `m4_higiene_orden4.png`. La asociación visual individual y el cotejo íntegro de los Word fuente IV/V quedan pendientes; no se presume el contenido de las imágenes.
- Se crearon respaldos exactos previos de módulo 4, módulo 5 y `navigation.js` bajo `documentos/gestion/respaldos/MAN-M4-M5-2026-12-10/`.
- `main` permanece intacta. La implementación no ha comenzado.


## 2026-12-10 — MAN-M4-M5-REORG-001
- `modulos/modulo4.html`: primer acordeón reorganizado para medidas de orden, seguridad, precaución e higiene; identificación de cables especiales trasladada al apartado 4.2; protocolo de calidad y entrega renumerado como 4.3.
- `modulos/modulo5.html`: trasladados ensamble del arnés, empalmes/encintado y terminales remachables, renumerados como 5.1–5.3.
- Se eliminaron del contenido publicado las entradas de identificación del voltaje y selección del relé.
- Se incorporaron las cuatro imágenes de higiene existentes. La asignación visual exacta queda pendiente de inspección gráfica.
- Respaldo: `documentos/gestion/respaldos/MAN-M4-M5-2026-12-10/`.
- Ajuste de jerarquía: subtemas numerados bajo 4.1–4.3 y 5.1–5.3; navegación lateral conserva los acordeones principales.

- Validación estática posterior: 43 referencias de imágenes anteriores preservadas y cuatro recursos de higiene añadidos; M4 y M5 tienen tres acordeones principales cada uno. El cotejo de higiene contra la sección 4.4 de la fuente se completó. Inspección visual de imágenes, pruebas de navegador y Code Review quedan pendientes.


## 2026-12-11 — MAN-M4-IMAGE-PLACEMENT-001
- `modulos/modulo4.html`: la imagen `m2_tecnicas_de_prevencion_de_accidentes_1.png` se colocó en la columna derecha del primer párrafo de §4.1.3, sobre pantalones de mezclilla y objetos en los bolsillos.
- El párrafo sobre guantes, gabacha u overol se separó en una composición propia y conserva a la derecha la imagen de guantes `m2_i_medidas_de_seguridad_2.png`.
- Se conservaron todos los textos, rutas, atributos y referencias de imágenes del módulo. No se modificaron CSS compartido ni otros módulos.
- Validación estática y Code Review: PASS. Render visual en navegador pendiente.
- Respaldo previo: `documentos/gestion/respaldos/MAN-M4-IMAGE-PLACEMENT-001/modulo4.html.bak`.
- Commit: `d9a8106396dbea19774d1310b10b346d9fd163a6`. `main` permanece sin cambios.


## 2026-12-11 — MAN-M4-IMAGE-PLACEMENT-002
- `modulos/modulo4.html`: los párrafos tercero y cuarto de §4.1.3 se agruparon frente a `m2_i_medidas_de_seguridad_3.png`.
- §4.1.4: `m2_prevencion_bateria_1.webp` quedó junto al primer párrafo; `m2_prevencion_de_testigos_1_.webp` quedó a la derecha del bloque con la lista no ordenada.
- §4.1.5: `m2_prevencion_de_corto_circuito_4.png` y `m2_prevencion_de_corto_circuito_6.png` comparten contenedor horizontal debajo del párrafo de protección de superficies. Las demás imágenes del apartado no se modificaron.
- Se corrigió la secuencia de encabezados 4.1.1 a 4.1.6.
- Comparación estática: 22 referencias de imagen previas y 24 finales; ninguna referencia eliminada; dos recursos añadidos y verificados en el repositorio. Etiquetas `div` y `figure` balanceadas.
- Code Review estático: PASS. Revisión visual en navegador pendiente.
- Respaldo previo: `documentos/gestion/respaldos/MAN-M4-IMAGE-PLACEMENT-002/modulo4.html.bak`.
- Commits de implementación: `ebf42c4fedc350214ef50d568ca7c2a6bbdc8ba7` y `147bbb03eead159ea1bb9a986daecf037d5580e3`.


## 2026-12-11 — MAN-M4-CABLE-COMPARISON-001
- `modulos/modulo4.html`: se normalizó a 220 px la altura de las imágenes `m2_prevencion_de_corto_circuito_4.png` y `m2_prevencion_de_corto_circuito_6.png`, manteniendo su proporción.
- §4.1.6: se reemplazó el texto comparativo por una tabla de cuatro tipos de cable: eléctricos comunes, par trenzado CAN Bus, coaxial y fibra óptica. Se comparan estructura/identificación, uso y precauciones.
- Las cuatro imágenes ilustrativas de §4.1.6 mantienen sus rutas, atributos, cantidades y orden. Los iconos de advertencia permanecen; el icono de PRECAUCIÓN se desplazó junto con su nota al final de la sección.
- La nota IMPORTANTE de conectores amarillos SRS/airbags se mantiene antes de la advertencia final. La nota PRECAUCIÓN — CRITERIOS PARA SUSPENDER LA INTERVENCIÓN cierra §4.1.6.
- Validación estática: PASS — cuatro filas de datos, referencias preservadas, imágenes ilustrativas en orden, altura común de imágenes y etiquetas balanceadas. Code Review estático PASS. Inspección visual en navegador pendiente.
- Respaldo previo: `documentos/gestion/respaldos/MAN-M4-CABLE-COMPARISON-001/modulo4.html.bak`.
- Commits de implementación: `640f58a5ea1d88319c243dd4f5bdcd3ef379bcd4` y `a952f7936c3db0e22d627a0bb4e486693b0d5af3`.


## 2026-12-11 — MAN-M4-REGRESSION-FIX-001
- `modulos/modulo4.html`: se reparó el marcado HTML truncado de `m2_prevencion_de_corto_circuito_6.png`; la imagen se movió desde §4.1.5 para acompañar la introducción de §4.1.6. La imagen 4 permanece en §4.1.5.
- Se restauró el bloque completo de texto e imagen `m2_prevencion_de_corto_circuito_10.png` y se eliminó un fragmento residual duplicado que provocaba desajustes en el marcado.
- Se conservaron las rutas y cantidades de imágenes del respaldo previo, la tabla comparativa, las advertencias y las secciones 4.2 y 4.3.
- Validación estática y Code Review: PASS — cero desajustes en la estructura de etiquetas; imagen 6 única y en la introducción 4.1.6; imagen 10 completa; tabla de cuatro filas de datos; secciones y encabezados posteriores presentes. Inspección visual en navegador pendiente.
- Respaldo: `documentos/gestion/respaldos/MAN-M4-REGRESSION-FIX-001/modulo4.html.bak`.
- Auditoría: `documentos/gestion/Auditoria_MAN-M4-REGRESSION-FIX-001.md`.
- Commits HTML: `57af63704e49503722adcfaca0b30586ef0ac9d7`, `2e18d1dcfa99eaa14b9dd3d76a88d53030f2ddd9`, `711673dd6f706630fced39d482c8618c9e7ca4fd`, `b8075196993881479da937621c333a5dabeb5329`.
- `main` permanece sin cambios.


## 2026-12-11 — MAN-M4-IMAGE-RESTORE-002
- `modulos/modulo4.html`: se restituyó el contenedor horizontal `.m4-image-row` en §4.1.5 con las imágenes `m2_prevencion_de_corto_circuito_4.png` y `m2_prevencion_de_corto_circuito_6.png`.
- §4.1.6 conserva su párrafo introductorio en un bloque de texto independiente; la imagen 6 ya no aparece junto a ese texto.
- Se conserva la tabla comparativa, las advertencias y el contenido posterior.
- Esta entrada corrige la interpretación registrada en MAN-M4-REGRESSION-FIX-001: la imagen 6 no debía moverse; debía separarse de ella únicamente el texto introductorio de §4.1.6.
- Respaldo: `documentos/gestion/respaldos/MAN-M4-IMAGE-RESTORE-002/modulo4.html.bak`.
- Auditoría: `documentos/gestion/Auditoria_MAN-M4-IMAGE-RESTORE-002.md`.
- Commit HTML: `8a88fb9196f3fcbfb8cbe342a51fd00662bff220`.
- Validación estática y Code Review: PASS — imágenes 4 y 6 únicas, en orden y en la fila de §4.1.5; introducción independiente en §4.1.6; estructura HTML balanceada; tabla y secciones posteriores presentes. Inspección visual en navegador pendiente.
- `main` permanece sin cambios.


## 2026-12-11 — MAN-M4-TABLE-IMAGES-001
- `modulos/modulo4.html`: se colocó la imagen 6 a la izquierda y la imagen 4 a la derecha dentro de la misma fila de §4.1.5; el diseño conserva las dos columnas también en móvil.
- Tabla §4.1.6: se insertaron las imágenes de circuito común, CAN Bus, coaxial y fibra óptica en la primera columna de sus respectivas filas, debajo del nombre del cable.
- Se limitaron las dimensiones de las imágenes de la tabla para mantener la proporción y evitar que desborden la columna.
- Validación estática y Code Review: PASS — referencias únicas y en posiciones correctas, cinco filas de tabla, secciones posteriores presentes y etiquetas HTML balanceadas. Inspección visual en navegador pendiente.
- Respaldo: `documentos/gestion/respaldos/MAN-M4-TABLE-IMAGES-001/modulo4.html.bak`.
- Auditoría: `documentos/gestion/Auditoria_MAN-M4-TABLE-IMAGES-001.md`.
- Commit HTML: `abb3c3d2ac639bc83aac14e69dda9530f26fa11f`.
- `main` permanece sin cambios.

## 2026-12-11 — MAN-M4-CHECKLIST-POSTINSTALL-001
- `modulos/modulo4.html`, §4.3.1: se eliminaron referencias circulares y condicionales imprecisos; se estandarizaron «Central de Monitoreo», «Orden de Trabajo» y «catálogo de cortes de GPSpedia».
- Se mantuvo la verificación GNSS y se precisaron las pruebas de alimentación, IGN, comunicación, bloqueo, apertura de seguros, botón de pánico y periféricos.
- Se consolidaron los puntos redundantes de ajuste de paneles, ruidos/vibraciones y reconexión/operatividad. La limpieza final ahora describe directamente el resultado esperado, sin remitir a §4.2.
- Se conservaron los cinco grupos del checklist y el contenido de las demás secciones del módulo. No se modificaron estilos, scripts, otros módulos ni `main`.
- Auditoría: `documentos/gestion/Auditoria_MAN-M4-CHECKLIST-POSTINSTALL-001.md`.
- Respaldo previo: `documentos/gestion/respaldos/MAN-M4-CHECKLIST-POSTINSTALL-001/modulo4.html.bak`.
- Commits HTML: `b2ee1c148936fc0ef54249c590e938fd8864922f`, `15ea19ec56e341ba321b0013cba08253128a76dc`.
- Validación estática: PASS — respaldo íntegro disponible; únicamente cambió el bloque `#m4-checklist-postinstalacion`; 28 ítems en cinco grupos; etiquetas HTML balanceadas; expresiones circulares y condicionales vagas solicitadas ausentes; comprobación GNSS y criterios de la fuente original conservados; secciones 4.3.2–4.3.5 intactas.
- Code Review estático: PASS — sin cambios fuera del alcance, sin alteraciones de estilos/scripts ni de otros módulos. Inspección visual en navegador pendiente.

## 2026-12-11 — MAN-M4-PRUEBAS-MONITOREO-002
- `modulos/modulo4.html`, líneas 379–400, §4.3.2: se estandarizó el nombre «Central de Monitoreo» y se reordenó el procedimiento en registro, envío de solicitud/evidencias, confirmación, coordinación, ubicación, comprobación de funciones y periféricos, y cierre de pruebas.
- La Orden de Trabajo ahora exige registrar tipo de trabajo y servicio, IMEI/SIM cuando correspondan, y detallar en observaciones el modelo de unidad, funciones instaladas y lugar de instalación.
- Se identificaron los medios de contacto corporativos de WhatsApp, Telegram y teléfono, manteniendo la protección de evidencias, identificadores y datos del cliente.
- Se detallaron las pruebas de botón de pánico, apertura de seguros y bloqueo/apagado remoto; las pruebas de inmovilización requieren vehículo detenido y asegurado, con freno de estacionamiento aplicado, y nunca se realizan en movimiento.
- Los periféricos se verifican solo si están físicamente instalados y activos en la configuración del equipo. Se añadió confirmación del resultado y registro de incidencias en la Orden de Trabajo.
- Se cotejó el contenido con el apartado 8.4 del manual fuente, páginas impresas 22–23. No se eliminaron pasos fuente; se reorganizaron y precisaron.
- Auditoría: `documentos/gestion/Auditoria_MAN-M4-PRUEBAS-MONITOREO-002.md`.
- Respaldo íntegro previo: `documentos/gestion/respaldos/MAN-M4-PRUEBAS-MONITOREO-002/modulo4.html.bak`.
- Commits de implementación HTML: `30371d618e9f13df4ebb8a067d748d02c1002878`, `29a2c4ed971b36e25ca17eb607c36e7ce7d42360`, `44a3b9e4e22bead1dc24087bf1b9c17933efd3aa`.
- Validación estática y comparación de alcance: PASS. Code Review estático: sin hallazgos bloqueantes ni no bloqueantes. Inspección visual en navegador pendiente.


## 2026-12-11 — MAN-M4-CRITERIOS-REDACCION-003
- `modulos/modulo4.html`: se revisaron los textos de §§4.3.2–4.3.5 y la advertencia final para eliminar expresiones circulares y condiciones imprecisas, unificar terminología y ordenar las instrucciones.
- §4.3.2: se concretó el registro de IMEI/SIM según el dispositivo y se uniformaron Central de Monitoreo, Orden de Trabajo, Orden de Instalación y lugar de instalación.
- §4.3.3: se ajustó el modelo de mensaje con los datos de las órdenes, funciones instaladas y lugar de instalación; se identificaron WhatsApp, Telegram y llamada telefónica por medios corporativos.
- §4.3.4: se relacionó el registro fotográfico con el servicio indicado en la Orden de Instalación; se conservaron los requisitos de Tracklink y ControlCar, se precisaron las conexiones realmente realizadas y se distinguió corte de motor de corte de encendido.
- §4.3.5: se concretaron los criterios de aceptación según checklist, funciones instaladas y documentación del servicio; se precisó el registro de fallas y pruebas pendientes.
- La advertencia final ahora exige comprobar que la información de conexión corresponda al modelo exacto antes de conectar.
- Respaldo íntegro previo: `documentos/gestion/respaldos/MAN-M4-CRITERIOS-REDACCION-003/modulo4.html.bak`.
- Auditoría: `documentos/gestion/Auditoria_MAN-M4-CRITERIOS-REDACCION-003.md`.
- Validación estática: PASS — únicamente cambió el bloque desde §4.3.2 hasta la advertencia final; HTML balanceado; expresiones vagas auditadas ausentes. Code Review estático sin hallazgos bloqueantes. Inspección visual en navegador pendiente.
- Commits de implementación: `cf3ff926b1c1eebc3c88213d02205b9e1b38d409`, `516014af7b703e813fe40e5e1856c79e26449f7a`.

## 2026-12-11 — MAN-M5-ARNES-IMAGES-001
- `modulos/modulo5.html`, §5.1.1: se sustituyeron las dos figuras antiguas GV58LAU por `m5_arnes_conexiones_gv3xx_1.png` y `m5_arnes_conexiones_gv58lau_1.png`, dentro de un mismo contenedor de dos columnas, inmediatamente después de la lista ordenada y antes de §5.1.2.
- Se retiraron del HTML las referencias a `m2_arnes_gv58lau_conector_fuente.jpeg` y `m2_arnes_gv58lau_fusible_fuente.png`. Los archivos originales se conservaron en `assets/images`.
- Las figuras `m4_puntos_conexion_arnes.jpg` (§5.1.3) y `m4_ruta_cableado_puerta_estribo.jpg` (§5.1.4) permanecen en sus posiciones. No se modificó `assets/css/style.css`: las reglas existentes de `.m5-wide-figure` ya establecen 80 % de ancho, altura automática y `object-fit: contain`, sin restricción adicional del contenedor principal; en móvil conservan ancho adaptable.
- Respaldo íntegro previo: `documentos/gestion/respaldos/MAN-M5-ARNES-IMAGES-001/modulo5.html.bak`.
- Auditoría: `documentos/gestion/Auditoria_MAN-M5-ARNES-IMAGES-001.md`.
- Validación estática: PASS — respaldo idéntico al HTML previo; dos imágenes nuevas presentes; referencias antiguas ausentes; pareja después de la lista y antes de §5.1.2; 36 referencias de imagen antes y después; figuras balanceadas; posiciones de §§5.1.3–5.1.4 conservadas.
- Hallazgo preexistente no modificado: el HTML ya presentaba una diferencia de un `<div>` abierto respecto de `</div>` antes de esta tarea (45/44); después del cambio mantiene la misma diferencia (44/43). No se alteró marcado ajeno al alcance.
- Code Review estático del diff: sin cambios fuera de §5.1.1 ni problemas nuevos detectados. Inspección visual en navegador pendiente.
- Commit de implementación: `ccbe3a76d953821a5856d3b5d3b393d72a118217`. `main` permanece sin modificaciones.

## 2026-12-11 — MAN-M5-IMAGE-SIZE-002
- Corrección posterior a revisión visual: las figuras `m4_puntos_conexion_arnes.jpg` (§5.1.3) y `m4_ruta_cableado_puerta_estribo.jpg` (§5.1.4) ahora incluyen `data-image-layout="static"`, igual que `m4_calibres_cableado_referencia.png`.
- Causa raíz: `assets/js/image-layout.js` procesaba las dos figuras por no estar marcadas como estáticas, agregaba clases `figure-layout-large/medium/small` y aplicaba límites dinámicos de ancho/altura (incluido 260 px para medium/small), anulando el tamaño CSS previsto. El script excluye explícitamente figuras con `data-image-layout="static"`.
- Se conserva la regla existente `.m5-module .m5-wide-figure` de ancho 80 %, imagen al 100 % del contenedor, altura automática y `object-fit:contain`. No se modificaron CSS ni JavaScript globales.
- Se mantienen las posiciones originales en §§5.1.3 y 5.1.4.
- Respaldo: `documentos/gestion/respaldos/MAN-M5-IMAGE-SIZE-002/modulo5.html.bak`.
- Validación estática: PASS — ambas figuras tienen el mismo atributo estático que la imagen de referencia; CSS 80 % confirmado; JavaScript excluye elementos estáticos; respaldo previo creado; posiciones conservadas.
- Commit de corrección: `7505952bbcaaa4069063f2ce7d6ea34801e3e6f3`. Inspección visual de navegador posterior al cambio aún pendiente.


## 2026-12-11 — MAN-M5-RELAY-ACCORDION-003
- `modulos/modulo5.html`: la sección «5.1.7. Configuración y conexión de relés» se reorganizó como acordeón independiente «5.2. Configuración del relé», con panel propio `#m5-relay-config`.
- El nuevo acordeón se mantiene dentro del panel principal 5.1 y termina antes del acordeón 5.3 «Uso de Terminales Remachables».
- Se preservaron el contenido técnico y las 16 referencias de imágenes del bloque. El índice lateral lo incorpora mediante el generador existente de `assets/js/navigation.js`; no se modificó JavaScript ni CSS.
- Auditoría: `documentos/gestion/Auditoria_MAN-M5-RELAY-ACCORDION-003.md`. Respaldo previo creado y utilizado para comparar el bloque.
- Validación estática de estructura, secuencia, referencias de imágenes y compatibilidad con los scripts de acordeones. QA visual en navegador pendiente.

## 2026-12-11 — MAN-M5-ACCORDION-HIERARCHY-004
- Corrección de jerarquía en `modulos/modulo5.html`: los acordeones principales 5.1, 5.2 y 5.3 quedan al mismo nivel, como secciones independientes del módulo 5.
- Se cerró el panel de 5.1 antes del botón de 5.2 y se eliminó el cierre sobrante que anidaba 5.2 dentro de 5.1.
- Los subtítulos internos 5.1.1 a 5.1.6 y los apartados interiores de las demás secciones permanecen como encabezados normales, sin acordeones adicionales.
- Se mantiene la integración automática con el panel lateral mediante los botones `.accordion` existentes. No se modificaron JavaScript ni CSS.
- Respaldo previo: `documentos/gestion/respaldos/MAN-M5-ACCORDION-HIERARCHY-004/modulo5.html.bak`.
- Validación estática: se detectan tres botones principales (5.1, 5.2, 5.3), los paneles 5.1 y 5.2 cierran antes de la siguiente sección, y los scripts existentes siguen incluyendo los botones en la navegación lateral.
- QA visual en navegador pendiente.

## 2026-12-11 — MAN-M5-RELAY-PANEL-REPAIR-005
- `modulos/modulo5.html`: se corrigieron los límites de los acordeones principales. El panel 5.1 cierra antes del botón 5.2; el panel `#m5-relay-config` contiene la descripción de pines, funcionamiento, imágenes, configuraciones y diagnósticos del relé, y cierra antes del botón 5.3.
- Se convirtió la descripción de los pines 30, 87, 87a, 85 y 86 en una lista HTML semántica. No existen tablas HTML en este archivo; la presentación irregular se debía a contenido suelto y a contenedores mal cerrados.
- Se corrigieron cierres y anidamiento de párrafos en la sección 5.3, conservando el contenido e imágenes.
- Respaldo previo: `documentos/gestion/respaldos/MAN-M5-RELAY-PANEL-REPAIR-005/modulo5.html.bak`.
- Auditoría: `documentos/gestion/Auditoria_MAN-M5-RELAY-PANEL-REPAIR-005.md`.
- Comparación: 36 imágenes antes y después, con las mismas rutas y orden. No se modificaron CSS, JavaScript ni otros módulos.
- Validación estática y Code Review: PASS — 286 etiquetas de apertura y 286 de cierre, sin errores de anidamiento; tres acordeones y paneles independientes. QA visual en navegador pendiente.
- Commits HTML: `405113060f954985008fa141689a304f3598e5fe`, `bcbb6616145069302aa4b1cc0d7ae9cf257f3b1b`. La rama protegida main permanece sin modificaciones.


## 2026-12-11 — MAN-M5-RELAY-LAYOUT-006
- `modulos/modulo5.html`: la imagen `m2_configuracion_del_relee_1.png` se alineó a la derecha del párrafo introductorio de 5.2. Se retiró el tema independiente «Descripción de los Pines» y se presentó el contenido de funcionamiento en una tabla con filas para 85, 86, 30, 87a y 87; `m2_configuracion_del_relee_2.png` quedó a la izquierda de la tabla.
- Se retiró del manual la figura `m7_rele_carcasa_sellada.png` (se conserva el archivo fuente en `assets/images/`). La imagen `m2_configuracion_del_relee_3.png` se alineó a la derecha de la lista ordenada de configuración básica.
- Se corrigió el cierre del cuadro «Advertencia técnica» para que no contenga encabezados ni contenido posterior.
- `assets/css/style.css`: se agregaron reglas responsive específicas para los tres bloques horizontales, la tabla de pines y el cuadro de advertencia.
- Validación estática: HTML balanceado, sin etiquetas huérfanas o anidamiento incorrecto; tres acordeones independientes; tabla con cinco pines; CSS con llaves balanceadas. Las imágenes del manual pasan de 36 a 35 por la retirada de la figura solicitada.
- Code Review estático: PASS. QA visual en navegador pendiente.
- Auditoría: `documentos/gestion/Auditoria_MAN-M5-RELAY-LAYOUT-006.md`. Respaldos previos creados y retirados después de comparación y revisión, según la norma de limpieza.


## 2026-12-11 — MAN-M5-RELAY-DIAGNOSTICS-007
- `modulos/modulo5.html`: se retiró la nota sobre la disposición y polaridad de la bobina. La imagen `m7_reles_prolink_12v_24v.png` se ubicó a la derecha del párrafo del tema «Selección del relé según el voltaje», compartiendo el espacio horizontal.
- Se retiraron de M5 los apartados «Diagnóstico de zumbido o vibración del relé» y «Diagnóstico cuando el vehículo no enciende después del bloqueo». Los detalles se integraron en los apartados equivalentes ya existentes en §8.3 de `modulos/modulo8.html`, sin crear duplicados.
- M8: se incorporó la explicación de la posible oscilación repetitiva de la bobina y la comprobación conforme al diagrama exacto. En el diagnóstico de no-arranque se añadió la referencia a señales visuales de daño en fusibles, manteniendo la confirmación por tipo, amperaje y procedimiento de medición.
- `assets/css/style.css`: la imagen `m2_configuracion_del_relee_3.png` aumenta un 10 % relativo en escritorio (columna 32 % a 35.2 %) y móvil (30 % a 33 %); el límite de altura aumenta de 300 px a 330 px. Se conserva `height:auto` y `object-fit:contain`.
- Respaldo previo de M5, M8 y CSS creado y comparado; archivos temporales retirados después de Code Review, conforme a la limpieza del repositorio.
- Auditoría: `documentos/gestion/Auditoria_MAN-M5-RELAY-DIAGNOSTICS-007.md`.
- Validación estática: PASS — M5 283/283 etiquetas, M8 287/287, CSS balanceado; temas diagnósticos fuera de M5 e integrados en M8; imagen ProLink en su sección y esquema de corte con referencias únicas. Inspección visual en navegador pendiente.
- La fuente original específica de M5/M8 no se localizó en la biblioteca accesible; se conservaron e integraron los detalles ya existentes en el manual web, sin declarar cotejo externo.
- `main` permanece sin modificaciones.

## 2026-12-11 — MAN-M5-RELAY-FIGURES-008
- `modulos/modulo5.html`: las imágenes `m2_configuracion_del_relee_5.png` y `m2_configuracion_del_relee_4.png` se agruparon verticalmente en una columna izquierda junto al texto de «Configuración especial».
- Se cambió el encabezado a «Configuración especial» y se agregó el subtítulo «Mitsubishi L200 GL». Se conservaron los dos párrafos explicativos, la indicación «Importante» y el texto de seguridad.
- La introducción «Conjunto de relé y arnés GV58LAU» y la imagen general ahora comparten una fila horizontal. Se conserva el caption de la imagen y su tamaño natural disponible; las vistas lateral e inferior se muestran juntas en una fila inferior, con sus captions.
- Se retiró de M5 la referencia a `m7_probador_linea_brillo_alto.png` sin borrar el archivo. El HTML actual de M3 no contiene esa referencia exacta; M3 conserva sus dos recursos propios `m3_probador_luz_tenue_fuente.png` y `m3_probador_luz_intensa_fuente.png`, por lo que no se modificó.
- `assets/css/style.css`: nuevas reglas responsive acotadas a `.m5-module`; no se alteraron estilos globales de secuencias.
- Recursos comprobados en `assets/images/`: dos imágenes Mitsubishi, tres imágenes GV58LAU y la imagen M7 del probador.
- Validación estática PASS: HTML M5/M3 balanceado, CSS balanceado, imágenes y contenedores con referencias únicas, orden correcto y captions conservados. Code Review estático sin bloqueos.
- QA visual en navegador pendiente; no se declara comprobación visual.
- Auditoría: `documentos/gestion/Auditoria_MAN-M5-RELAY-FIGURES-008.md`. `main` permanece sin cambios.


## 2026-12-12 — MAN-M5-RELAY-HEADING-009
- `modulos/modulo5.html`, §5.2: el caption «Función y funcionamiento de los terminales del relé de cinco pines» se sustituyó por el encabezado «Funcionamiento», ubicado inmediatamente encima de la composición de `m2_configuracion_del_relee_2.png` y la tabla.
- `assets/css/style.css`: se añadió alineación izquierda y margen superior para el encabezado, sin alterar la cuadrícula de imagen y tabla.
- Validación estática y Code Review: PASS — cinco terminales conservados, imagen y tabla presentes, encabezado en posición correcta, HTML y CSS balanceados. Inspección visual en navegador pendiente.
- Auditoría: `documentos/gestion/Auditoria_MAN-M5-RELAY-HEADING-009.md`. Respaldos comparados y retirados tras revisión.
- Commits: HTML `4befcbd73ea534dce466e2e638796d8459aeae39`; CSS `6d9aa9d0a3a3b3c2edb1e06e572af6dc73814506`.
- `main` permanece sin modificaciones.


## 2026-12-12 — MAN-M5-SPECIAL-HEADING-010
- `modulos/modulo5.html`: «Configuración especial» se ubicó antes del bloque que contiene las imágenes `m2_configuracion_del_relee_5.png`, `m2_configuracion_del_relee_4.png` y el texto explicativo de Mitsubishi L200 GL.
- `assets/css/style.css`: se actualizaron los selectores de margen y tamaño móvil para la nueva ubicación del encabezado, conservando los valores de estilo.
- Validación estática y Code Review: PASS — encabezado antes de imágenes y párrafos; imágenes en orden; contenido textual conservado; HTML y CSS balanceados. QA visual en navegador pendiente.
- Auditoría: `documentos/gestion/Auditoria_MAN-M5-SPECIAL-HEADING-010.md`.
- Commits: HTML `fbaf945b28dc76b5889bb5bae2fa228d9abd7782`; CSS `d174582fd48955abfd0dc6324dfdf1d08ea58569`.
- `main` permanece sin modificaciones.


## 2026-12-15 — MAN-M5-REVISION-REDACCION-017
- `modulos/modulo5.html`: revisión editorial de §§5.1–5.8. Se simplificaron introducciones y oraciones extensas; se corrigieron concordancia, puntuación y repeticiones.
- Terminología unificada: «relé», «interruptor de encendido», «panel de instrumentos», «caja de fusibles del habitáculo», «interruptor de paro», «corte de encendido» y «corte remoto de motor».
- Se precisaron los criterios de conexión mediante Orden de Trabajo, diagrama del modelo, asignación de conductores, tipo de señal y función instalada. Se distinguió el contacto sin polaridad propia del pulsador de la señal negativa requerida por la entrada de pánico en la configuración descrita.
- Se conservaron los valores de pines, asignaciones de cables, pasos técnicos, advertencias, ocho acordeones, IDs y 38 referencias de imágenes. No se modificaron CSS, JavaScript, recursos ni otros módulos.
- Respaldo previo: `documentos/gestion/respaldos/MAN-M5-REVISION-REDACCION-017/modulo5.html.bak`; comparado y eliminado después de la revisión.
- Auditoría: `documentos/gestion/Auditoria_MAN-M5-REVISION-REDACCION-017.md`.
- Validación estática y Code Review: PASS — etiquetas y secuencia estructural sin cambios; IDs y referencias de imágenes idénticos; expresiones vagas y términos inconsistentes auditados ausentes.
- QA visual en navegador: pendiente; no se declara ejecutado.
- Commits HTML: `5c952470c85cad65580ec35e4477c2d307c0df3d`, `02fadb8a6d8c306c24c7038b17dbecb2048849cd`, `ba6f1a951ae23c605faeabde69a9d177da4df6b1`.
- `main` permanece sin modificaciones.


## 2026-12-15 — MAN-M5-M7-REORG-018
- `modulos/modulo5.html`: retirados los apartados 5.7 «Evaluación de viabilidad del corte remoto de motor» y 5.8 «Selección de la fuente de alimentación». «Botón de pánico» (5.6) queda como último tema del módulo.
- `modulos/modulo7.html`: integrados los criterios de selección de la fuente de alimentación en 7.2.1 «Alimentación positiva constante» y la evaluación de viabilidad del corte remoto en 7.5 «Métodos de Apagado Remoto: Criterios y Restricciones».
- `modulos/modulo7.html`: actualizado el título del documento y el encabezado principal a «7. Proceso de Instalación».
- Se conservaron los textos técnicos, condiciones, advertencias, seis acordeones por módulo y todas las imágenes y sus rutas. CSS, JavaScript, índice y otros módulos sin cambios.
- Respaldos exactos de M5 y M7 creados, comparados y eliminados tras Code Review.
- Validación estática y Code Review: PASS — HTML balanceado, IDs únicos, contenido trasladado una sola vez, botón de pánico conservado idéntico al respaldo, 38 referencias de imágenes M5 y 58 de M7 sin cambios.
- QA visual en navegador, escritorio y móvil: pendiente.
- Auditoría: `documentos/gestion/Auditoria_MAN-M5-M7-REORG-018.md`.
- Commits HTML: M5 `5380f0b45bf847ced97cfe8b5221e92c1db93ec7`; M7 `0a1278c4b6f31c6991907da2e27ed4475d788a99`.
- `main` permanece sin modificaciones.


## 2026-12-15 — MAN-M5-REMACHADO-019
- `modulos/modulo5.html`: completada la explicación de «Técnicas para remachar» con la preparación de dos conductores mediante entrelazado y peinado uniforme de sus hebras antes de introducirlas en el orificio del terminal.
- Incorporada la composición visual original de la página 53, que muestra las tenazas, el punto de prensado y las secuencias para remachar uno y dos conductores.
- La imagen utiliza la clase responsiva existente `.m5-source-page-figure`; sin cambios en CSS ni JavaScript.
- Las 38 referencias de imágenes previas se conservan y se añade una nueva (39 en M5). HTML balanceado, IDs únicos y seis acordeones conservados.
- Auditoría: `documentos/gestion/Auditoria_MAN-M5-REMACHADO-019.md`.
- Commit M5: `0e0612cde8e4d8ff3abf76375f21d14003e2fe03`.
- QA visual en navegador pendiente. `main` sin modificaciones.


## 2026-12-16 — MAN-M5-WESTERN-SHORT-LAYOUT-020
- `modulos/modulo5.html`: §5.3.1 conserva el título alineado a la izquierda encima de la composición; los dos párrafos quedan en la columna izquierda y `m2_empalmes_3.png` en la derecha.
- `assets/css/style.css`: reglas específicas para distribuir texto e imagen en dos columnas iguales y ampliar la figura al ancho completo de su columna, sin modificar los estilos globales de empalmes.
- Se conservaron íntegramente los dos párrafos, la ruta de imagen, atributos alternativos y de carga, y el caption.
- Respaldo: `documentos/gestion/respaldos/MAN-M5-WESTERN-SHORT-LAYOUT-020/modulo5.html.bak`; auditoría: `documentos/gestion/Auditoria_MAN-M5-WESTERN-SHORT-LAYOUT-020.md`.
- Validación estática y Code Review: PASS — HTML balanceado, contenido y recurso preservados, cambio HTML limitado al apartado, CSS añadido de forma aislada y columnas 50/50.
- QA visual en navegador: pendiente. `main` permanece sin modificaciones.
- Commits: auditoría inicial `738634369e138eae74fcad7a30e13bb9c58246a4`; respaldo `d67a1f917315204e3dfd406da29561ff4267f119`; HTML `c5978ac8a8bf9b619a0e33b313cf967e49701a27`; CSS `9292faf366a26bc2581ae12537c13f8e5e6a6cdc`.


## 2026-12-16 — MAN-M5-WESTERN-SHORT-DETAIL-021
- Se agregó `assets/images/m5_empalme_wester_short1.jpg` debajo de los párrafos de §5.3.1, dentro de la columna izquierda.
- `m2_empalmes_3.png` permanece intacta en la columna derecha.
- CSS específico para la imagen complementaria, sin cambios a reglas compartidas.
- Respaldo y validación registrados en `documentos/gestion/Auditoria_MAN-M5-WESTERN-SHORT-LAYOUT-020.md`.
- Validación estática y Code Review: PASS. QA visual de navegador: pendiente.
- Commits: respaldo `345397088bd7be8802ee479f329bad7f094c517f`; HTML `2aaf2c3133a7d858d288e1a25bea89e588dbaf00`; CSS `e3a608c4f5dd699d4d4aad7edbaa044c6f281ac4`.


## 2026-12-16 — MAN-M5-TIPO-T-IMAGE-LAYOUT-022
- `modulos/modulo5.html`, §5.3.2: sustituida la figura compuesta `manual049.png` por `m5_empalme_tipoT_1.png`; imagen a la izquierda y los cuatro párrafos conservados a la derecha, en columnas 50/50. El título queda alineado a la izquierda encima de la composición.
- `assets/css/style.css`: añadidas reglas específicas `.m5-type-t-*`; no se modifican estilos globales ni otras secciones.
- Eliminado del árbol actual `documentos/fuentes/manual/manual049.png` por solicitud expresa. No se reescribe el historial Git.
- Respaldos previos de HTML y CSS en `documentos/gestion/respaldos/MAN-M5-TIPO-T-IMAGE-LAYOUT-022/`; auditoría en `documentos/gestion/Auditoria_MAN-M5-TIPO-T-IMAGE-LAYOUT-022.md`.
- QA visual real en navegador: pendiente.


## 2026-12-16 — MAN-M5-TIPO-T-PARAGRAPH-ORDER-023
- `modulos/modulo5.html`, §5.3.2: se mantienen en su posición la primera imagen y los dos primeros párrafos; `m5_empalme_tipoT_2.png` se agrega al final del segundo párrafo en la columna derecha.
- El tercer párrafo queda a la izquierda de `m5_empalme_tipoT_derivacion.png`; el cuarto párrafo queda a la izquierda de `m5_empalme_tipoT_derivacion_panico.png`. Ambas composiciones son 50/50.
- Los cuatro párrafos se conservan literalmente; se agregan únicamente las tres figuras y contenedores de maquetación requeridos.
- `assets/css/style.css`: reglas específicas añadidas al final para las figuras complementarias y filas de continuación; CSS anterior intacto.
- Respaldos HTML/CSS y auditoría en `documentos/gestion/respaldos/MAN-M5-TIPO-T-PARAGRAPH-ORDER-023/` y `documentos/gestion/Auditoria_MAN-M5-TIPO-T-PARAGRAPH-ORDER-023.md`.
- QA visual real en navegador: pendiente.


## 2026-12-16 — MAN-M5-REMACHES-LAYOUT-026
- `modulos/modulo5.html`, §5.5: se redujo la figura `m2_uso_de_terminales_remachables_1.png` y se añadió `m5_remaches_config1.png` debajo dentro de la columna de terminales hembra.
- «Técnicas para remachar»: `m5_remaches_crimpadora_diente1.png` después del primer párrafo; `m5_remaches_terminales.png` a la derecha del segundo párrafo; `m5_remaches_tecnica_remachado1.png` a ancho completo debajo; `m5_remaches_tecnica_remachado2.png` a ancho completo después del párrafo de compatibilidad.
- Se retiraron del manual web la figura `manual053.png` y la figura `m2_uso_de_terminales_remachables_2.png`; el archivo fuente `manual053.png` se conserva en `documentos/fuentes/manual`.
- `assets/css/style.css`: reglas específicas responsivas añadidas al final; sin cambios en reglas compartidas ni JavaScript.
- Auditoría y respaldos: `documentos/gestion/Auditoria_MAN-M5-REMACHES-LAYOUT-026.md` y `documentos/gestion/respaldos/MAN-M5-REMACHES-LAYOUT-026/`.
- Code Review estático: PASS; cuatro párrafos conservados literalmente, referencias y orden verificados, CSS previo intacto y sin issues bloqueantes. QA visual en navegador (escritorio/móvil) pendiente; no se declara ejecutado. Respaldos comparados y eliminados. `main` permanece sin modificaciones.



## 2026-12-16 — MAN-M5-REMACHES-REDONDAS-027
- `modulos/modulo5.html`: la imagen `m5_remaches_tecnica_remachado3.png` se ubica a la derecha del último párrafo antes de «Importancia de las terminales en conexiones especiales»; se retira la figura `m2_uso_de_terminales_remachables_3.png`.
- Bajo el título, `m5_terminales_redondas1.png` queda a la izquierda del primer párrafo y `m5_terminales_redondas2.png` a la derecha del segundo párrafo. El título conserva su posición y el texto se mantiene sin cambios.
- `assets/css/style.css`: bloque responsivo aislado; las columnas de imagen se limitan al 38 % en escritorio y móvil.
- Auditoría: `documentos/gestion/Auditoria_MAN-M5-REMACHES-REDONDAS-027.md`. Respaldos creados, comparados y eliminados tras revisión estática.
- Validación estática y Code Review: PASS — orden, referencias únicas, párrafos preservados, HTML balanceado y CSS anterior intacto. QA visual de navegador pendiente.


## 2026-12-26 — MAN-PDF-WEB-MIGRATION-002 · Criterio visual responsivo
- Se revisaron patrones de composición de imágenes de M1–M5 para mantener continuidad visual en los módulos siguientes.
- El plan ahora distingue figuras a ancho completo, figuras junto al texto, parejas/secuencias y comportamiento móvil adaptable. Las figuras pueden ocupar el ancho completo en móvil cuando la legibilidad lo requiera.
- Se registró el cotejo preliminar de PDF págs. 56–93: pág. 56 corresponde al botón de pánico de M5; el contenido restante se distribuye entre M7 §§7.1–7.7 sin duplicar el cierre ya integrado.
- No se modificaron M1–M5 ni se agregaron imágenes. QA visual real de escritorio/móvil continúa pendiente.
- Documentación: Plan_MIGRACION_PDF_WEB_002.md, Auditoria_MAN-PDF-WEB-MIGRATION-002.md y Checkpoint.md.


## 2026-12-26 — MAN-PDF-WEB-MIGRATION-002 · Cotejo M7/M8 y composición §7.2.3
- Se cotejó M7 §§7.1–7.6 con PDF págs. 56–93. Las páginas 56 y 77 corresponden a botón de pánico y terminales de unión/remachado ya tratados en M5; no se duplican. El cierre de págs. 91–93 ya está en M7 §7.7.
- En M7 §7.2.3 se compuso el listado de señales del interruptor junto a su fotografía: columnas en escritorio y apilado con imagen a ancho completo del contenido en móvil.
- Se añadió CSS responsivo específico al final de assets/css/style.css; no se modificó JavaScript ni los módulos 1–5.
- Se cotejó M8 con PDF págs. 109–115. Los temas de diagnóstico están cubiertos; el análisis de batería/consumo es material complementario y se conserva.
- Validación estática M7: etiquetas balanceadas, IDs únicos y 58 referencias de imagen. QA visual real en navegador pendiente.
- Commits: M7 HTML fc973e0f268940bea65840181a7c0c03e04b34de; CSS abd8e4f0d491655890163d5017f58d9d3deed74c.


## 2026-12-26 — MAN-PDF-WEB-MIGRATION-002 · Cotejo M9
- M9 §9.4 cotejado con PDF págs. 104–107; se confirma cobertura de desinstalación, localización, restauración de circuitos, pruebas, registro, evidencia, notificación y cierre.
- M9 §9.5 cotejado con PDF pág. 108; se confirma cobertura de reactivación, evaluación de unidad, reprogramación/reemplazo y verificación.
- Se conservan los controles de seguridad y privacidad incorporados en la versión web. No se identificaron imágenes individuales faltantes; no se agregaron figuras.
- QA visual real en navegador escritorio/móvil pendiente. Siguiente fase: QA integral M6–M9 y revisión de enlaces/recursos.


## 2026-12-26 — MAN-PDF-WEB-MIGRATION-002 · Cotejo detallado final M7 §§7.1–7.6
- Se completó el cotejo de PDF págs. 56–93 con M7 §§7.1–7.6 y la estructura temática de M5/M9.
- Pág. 56 (botón de pánico) y pág. 77 (terminales de unión/remachado) corresponden a M5; págs. 75–76 (modelos con restricción de bloqueo) se mantienen en M9 §9.3; págs. 91–93 están integradas en M7 §7.7.
- El resto de las páginas del tramo tiene cobertura en M7: identificación de señales, métodos de apagado, motocicletas y periféricos. No se detectaron omisiones sustantivas que requieran cambios de código.
- Se registran como diferencias deliberadas: medición no invasiva en lugar de cortes exploratorios con motor en marcha; procedimiento OEM en lugar de forzar pestillos/desconectar sensores; selección de tiempos y fusibles según especificación, no valores universales.
- QA estático M7: 58 referencias de imagen (53 únicas), todas existentes; IDs únicos; etiquetas balanceadas; anclas y enlaces a M5/M6 verificados.
- No se modificó M7 ni M1–M5; no se agregaron imágenes sustitutas ni capturas de página completa. Extracción de objetos incrustados del PDF no materializada localmente; QA visual de navegador pendiente.
- Siguiente tarea: QA estático integral M6–M9 y QA visual real cuando haya navegador verificable.


## QA estático integral M6–M9 — 2026-12-26
- Rama verificada en HEAD `880fe191c1fdc80524cebc3ae7f12f9add060701`; rama de trabajo no protegida. `main` no modificada.
- Archivos comprobados: M6 `b5b26bb8f67502b70504c70cd171b9383808d2f2`; M7 `8cedee97bd975af3033c454f04ae9ee4992a4f15`; M8 `d5fe433915ab3f87a21f2aa948a0988ea512ad90`; M9 `c64b063888a7d65d25036e7d330b4d8add205f95`.
- Recursos: M6 10, M7 58, M8 3 y M9 3 referencias de imagen; no se detectaron rutas locales de imagen inexistentes. Las rutas locales de CSS, JavaScript, enlaces y archivos referenciados también resuelven en el árbol del repositorio.
- Estructura: IDs únicos en los cuatro módulos; etiquetas comprobadas balanceadas; no se detectaron anclas internas ni destinos entre M6–M9 rotos.
- CSS: `assets/css/style.css` (`66500faadcebfd6fb2fdbcd63c5f538a610a29fd`) con llaves balanceadas y reglas responsivas de `.m7-side-layout`; escritorio en columnas con figura en columna del 40 %, móvil en una columna con imagen al ancho del contenido.
- Interacción de imágenes: `assets/js/image-layout.js` (`8da2a5cb2f5a4664ca2bec7c25de2947d61c4bc4`) procesa figuras directas de `.text-block/.panel`; la figura de M7 §7.2.3 está dentro de un contenedor propio y no entra en el procesamiento automático, por lo que no se detecta colisión con su CSS de composición.
- Resultado: QA estático sin errores bloqueantes detectados. No equivale a validación visual ni prueba funcional en navegador.
- QA visual real escritorio/móvil sigue pendiente; no se dispone de navegador verificable en esta ejecución.
- Siguiente paso: cuando haya navegador, revisar render y legibilidad de M6–M9 en escritorio y móvil; después cerrar la fase visual. No repetir el cotejo textual M7/M8/M9 ya documentado salvo que aparezca un hallazgo concreto.


## Implementación de detalles faltantes — M7 (2026-12-26)
- `modulos/modulo7.html` se actualizó para cerrar tres detalles operativos detectados durante el cotejo:
  1. En §7.2.1 se añadió el método de comprobación de alimentación positiva constante con multímetro digital en V DC, referencia a masa verificada y repetición de la medición tras el tiempo de reposo especificado por el fabricante.
  2. En §7.2.1 se añadió referencia a M5 §5.3 (Empalmes) para realizar la derivación tipo T sin duplicar el procedimiento.
  3. En §7.2.3 se añadió la indicación de acceso al conector del interruptor de encendido con enlaces a M6 §6.4 (desmontaje) y §6.5 (precauciones), sin duplicar instrucciones de desmontaje.
- SHA del archivo actualizado: `b51a6123c696a684d4ee1f79f57cf4dee7ca44f2`.
- Respaldo temporal exclusivo de `modulo7.html`: commit `0afe6a2f3bf7a71ad8d2528e94c80412a1a8fd58`; comparación posterior confirmó que el respaldo coincidía exactamente con el archivo anterior y que el diff contenía solo los tres cambios previstos. Respaldo eliminado después de la comparación; commit de limpieza `017cc33740050709c4ffeb546626d8a398ab6031`.
- QA estático posterior: M6–M9 sin rutas locales faltantes, imágenes inexistentes, IDs duplicados, etiquetas desbalanceadas ni anclas internas rotas. Los tres destinos nuevos (M5 §5.3, M6 §§6.4–6.5) están presentes. CSS balanceado; el contenedor específico de M7 no entra en el selector automático de `image-layout.js`.
- M1–M5 no se modificaron; solo se añadieron enlaces desde M7. No se modificó `main`.
- QA visual real en navegador sigue pendiente.


## Regla editorial: iconos y autoridad del texto (2026-12-26)
- Los iconos son imágenes pequeñas reutilizadas en el manual, no figuras independientes. Respetar su uso histórico y su ubicación en el texto; no añadir pies, explicaciones de su función ni comentarios visibles al lector.
- Triángulo amarillo: nota importante. Triángulo rojo: advertencia. Mantenerlos junto al texto correspondiente.
- Check Engine y EPC representan visualmente los testigos mencionados; Lock y Unlock, los botones de cierre y apertura de seguros. Insertarlos en línea, sin superar la altura de la fila de texto.
- Conservar el texto del borrador como autoridad editorial. Corregir únicamente errores, contradicciones o fallas de lógica; no añadir autorreferencias al PDF, frases genéricas sobre normas externas, diagramas o recomendaciones del fabricante. Las referencias internas se reservan para normas o apartados ya desarrollados en el manual. No añadir explicaciones a los iconos.
