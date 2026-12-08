# Auditoría visual M11 — MAN-M11-VISUAL-001

## Alcance
Cotejo de las figuras de `modulos/modulo11.html` con las imágenes ST-907 y validación del inventario de contenido.

## Hallazgo y corrección
- El HTML contiene tres figuras en total: dos imágenes del equipo ST-907 y su arnés, más una captura del formulario de orden de trabajo.
- La prueba general esperaba exactamente dos `figure.source-image-figure`, pero el formulario también utilizaba esa clase; por ello contaba tres y generaba ocho fallos repetidos por viewport. No faltaban imágenes del equipo.
- Se cambió únicamente la clase del formulario a `.img-container.img-formulario-orden.m11-order-form-figure`. La captura del formulario se conserva y mantiene alt/pie; las dos imágenes de hardware continúan como `.source-image-figure`.
- Se preservan los tres recursos: `st907_dispositivo_interno.png`, `imagen st907_referencia_arnes2.png` y `st907_orden_trabajo.webp`.

## Criterios
- Dos figuras de hardware ST-907 contadas por el selector de prueba.
- Una figura independiente para el formulario.
- Todas las imágenes cargadas, alt presente, sin PDF embebido, tabla de pines con cuatro filas, instrucciones R2 y alcance de monitoreo «solo la ubicación».
- QA Chromium general pendiente de re-ejecución.


## Resultado QA M11 — PASS (2026-12-08)

- Run: `48134449423`; artifact `qa-visual-render-m11-st907-24`, ID `16202350469`.
- Cuatro viewports (360, 390, 768 y 1366 px); cero fallos, cero imágenes rotas/alt ausentes, cero overflow y cero errores JS/consola.
- Se mantienen tres imágenes totales: dos figuras de hardware ST-907 y una captura de formulario. La prueba cuenta correctamente solo las dos figuras `.source-image-figure`; el formulario conserva su clase `.img-formulario-orden.m11-order-form-figure`.
- Tres acordeones expandidos, tabla de pines y texto R2/«solo la ubicación» validados.
- MAN-M11-VISUAL-001 completada.

## MAN-M11-SOURCE-001 — trazabilidad de la fuente ST-907 (2026-12-08)

- HTML actual: `modulos/modulo11.html`, blob `a943381459626f3150536a46a8bb5e532120508f`.
- Se buscó «ST-907», «ST907», «CrediQ», «R2», «Número de serie 1» y «unidad de respaldo» en `documentos/fuentes/manual/manual.html`; no se localizaron coincidencias.
- Por tanto, la fuente HTML consultada no permite validar directamente las dos imágenes de hardware/arnés ST-907, la captura del formulario ni las reglas específicas de R2 y «solo la ubicación». El contenido debe quedar como ampliación con trazabilidad pendiente hasta identificar el documento de origen aprobado.
- No se debe inferir que las imágenes o reglas sean incorrectas; simplemente no hay correspondencia verificable en esta fuente.
- Estado: ABIERTO para trazabilidad documental. QA visual del módulo aprobado.

## MAN-M11-EDIT-001 — metatexto estructural y referencia a la fuente (2026-12-08)

- Línea 24 aprox.: «Este módulo reúne únicamente las condiciones específicas documentadas para el ST-907». Describe la organización del sitio, no una condición de instalación.
- Línea 84 aprox.: «la nota de la fuente indica que…». La instrucción puede expresarse directamente: Monitoreo debe confirmar únicamente la ubicación reportada, si ese alcance está validado.
- La referencia a seguir los procedimientos generales de preparación, desmontaje y cierre puede mantenerse como referencia cruzada breve si ayuda al técnico, pero debe evitar el lenguaje autorreferencial «este módulo».
- Estado: ABIERTO para corrección autorizada. No se modificó contenido productivo.

## QA vigente
- MAN-M11-VISUAL-001 PASS: cuatro viewports (360/390/768/1366 px), tres imágenes cargadas, cero rotas/alt ausentes/overflow/errores JS, tres acordeones expandidos y tabla R2/«solo la ubicación» validada.

## Implementación M11 — alcance ST-907 — 2026-12-08

- Se eliminó el metatexto de introducción «Este módulo reúne…».
- La condición de prueba con Monitoreo se expresa directamente: para ST-907 se verifica solo la ubicación; no se presuponen bloqueo ni apertura.
- Se corrigió la tilde de «aquí».
- Inventario conservado: 3 imágenes y 3 acordeones.
- Commit: `a400b39a451a3c0868d189e1b40d6c3a6ddcf711`.



## Cotejo con fuente OEM ST-907 y corrección de pinout — 2026-12-08

- Se localizaron los textos `GPS Tracker ST.pdf.txt` y `GPS Tracker ST.docx.txt` en el paquete de trazabilidad de fuentes.
- La fuente confirma: instalación exclusiva en vehículos financiados por CrediQ; complemento de GV58LAU/GV310LAU; alimentación +12 V y GND desde puntos distintos; ubicación oculta y separada; prefijo R2 para IMEI y SIM; pruebas de Monitoreo limitadas a ubicación.
- Corrección crítica: la fuente identifica el pin 85 (negro, GND) como no utilizado. El pin 86 (rojo) es +12 V constante. Los pines 30 (verde) y 87a (azul) se identifican por color, pero el texto fuente no especifica sus funciones.
- La tabla M11 se corrigió; se retiró del HTML el diagrama web que atribuía «no se utiliza» a los pines 30 y 87a. El recurso gráfico se conserva en `assets/images`, pero ya no se muestra para evitar una asignación incorrecta.
- Commit de trazabilidad del pinout: `862825e693a95e9bb1eacc6d380212f6c3bb0d39`.
- La web conserva la fotografía interna del equipo y la orden de trabajo. El Word fuente contiene además una fotografía frontal/posterior del dispositivo que no está representada todavía; la tarea visual sigue parcial hasta integrar el recurso original. No usar sustitutos.


## MAN-M11-IMG-002 — restituir referencia visual del arnés ST-907 (2026-12-08)

- Ubicación: acordeón 11.2, inmediatamente después de la tabla de asignación de pines y antes de la advertencia sobre conexiones.
- Recurso: assets/images/imagen st907_referencia_arnes2.png, existente en el repositorio y visualmente inspeccionado. La figura identifica los conductores por pin/color; el pin 87a aparece en azul, coincidente con la tabla vigente.
- Corrección implementada: se integró la figura con alt descriptivo y pie «Arnés ST-907: identificación visual de los conductores, incluido el pin 87a en azul».
- Se mantiene explícitamente que la función de los pines 30 y 87a no está especificada por la fuente; la figura no se usa para inferir funciones ni para autorizar conexiones.
- El recurso interno st907_dispositivo_interno.png y la orden st907_orden_trabajo.webp permanecen sin cambios. No se incorporó st907_dispositivo_interno.jpeg como sustituto porque no se confirmó que corresponda a la fotografía frontal/posterior faltante.
- Pendiente: la fotografía frontal/posterior adicional del equipo presente en Word fuente continúa sin representarse. No usar sustitutos.
- Respaldo del HTML previo: 0e46d95da44336d60bf895eec4092595822f8d45. QA visual M11 y sticky-offset posterior a este cambio: pendiente.
- Estado: figura del arnés IMPLEMENTADA; M11 sigue PARCIAL por fotografía frontal/posterior.


## MAN-M11-SOURCE-003 — cotejo definitivo Word/PDF y corrección de pinout (2026-12-08)

- Evidencia: artifact qa-visual-render-m11-st907-32. Word p.1 y PDF p.1 muestran una sola vista del dispositivo y el diagrama del arnés; Word p.2 está en blanco; Word p.3 y PDF p.2 muestran el formulario de orden de trabajo.
- Corrección del hallazgo anterior: la afirmación de que la fuente contenía una fotografía frontal/posterior adicional era incorrecta. No existe esa imagen adicional en las páginas fuente revisadas. Se cierra como NO APLICA; no incorporar st907_dispositivo_interno.jpeg como sustituto.
- Correspondencia visual actual: el HTML contiene la vista del dispositivo, el arnés (imagen st907_referencia_arnes2.png) y el formulario. Coincide con los recursos de Word/PDF.
- Pinout corregido: pin 85 negro = negativo GND; pin 86 rojo = +12 V constante; pin 30 verde = no se utiliza. El PDF presenta pin 87a azul junto a «No se utiliza», mientras que la página Word consultada no incluye esa línea. La discrepancia se conserva explícita y no se asigna otra función.
- Se corrigió la tabla y la advertencia del HTML para no marcar pin 85 como no utilizado y para identificar pin 30 como no utilizado. Pin 87a queda señalado como discrepancia PDF/Word.
- QA render M11 run 48154587113: PASS en cuatro viewports (360, 390, 768 y 1366 px), cuatro imágenes cargadas, cero rotas, cero overflow y cero errores de página/consola.
- Privacidad: st907_orden_trabajo.webp muestra un formulario rellenado con datos de vehículo e identificadores (motor/chasis/series, además de fecha/número de orden). No se reproducen valores. No se ha confirmado que sean ficticios y el recurso original está accesible en el repositorio público. Hallazgo abierto hasta confirmar datos de prueba o preparar una copia anonimizada y resolver el acceso al original.
- Estado: paridad visual de imágenes COMPLETA; pinout corregido con discrepancia documentada; privacidad PENDIENTE.


## QA M11 posterior a la corrección de pinout — 2026-12-08

- Workflow render M11 run 48155733462, artifact qa-visual-render-m11-st907-33: PASS en mobile 360, mobile 390, tablet 768 y desktop 1366 px.
- Cuatro imágenes presentes y cargadas; cero rotas, cero overflow horizontal y cero errores de página/consola. El arnés se renderiza a 278×187, 308×207, 670×451 y 760×511 px, respectivamente, sin deformación.
- Sticky offset run 48155733631, job 147794435433: PASS. Verifica caption del arnés, pin85 GND, pin30 no utilizado, pin87a azul y discrepancia PDF/Word, además de ausencia de saltos de línea literales.
- M11 queda con paridad visual de imágenes aprobada. Privacidad del formulario st907_orden_trabajo.webp permanece pendiente por identificadores de vehículo/dispositivo en recurso público.


## MAN-M11-LAYOUT-004 — corregir disposición de las dos figuras fuente (2026-12-08)

- Comparación directa de Word p.1/PDF p.1: la vista del ST-907 y el diagrama del arnés aparecen juntos, lado a lado, antes del contenido explicativo.
- En la versión web anterior, la foto del equipo estaba en el acordeón 11.1 y el arnés en 11.2, apilados incluso en escritorio. Aunque ambos recursos estaban presentes y cargaban, su disposición no reproducía la fuente.
- Implementación: mover ambas figuras a un contenedor común antes del texto introductorio/11.1, con dos columnas en escritorio (ancho máximo 760 px) y una columna en móvil (≤850 px). Las figuras siguen siendo independientes, con alt y pies propios; no se usa carrusel ni scroll horizontal.
- Respaldo exacto pre-cambio: modulos/modulo11.html blob 338f212bd92b5e031b5f70875fcf37906c723f0e; assets/css/style.css blob e36c07dd86da5860873a6a9b305d6328a3c9453b.
- Estado: implementación aplicada; cotejo visual post-cambio pendiente. No marcar fidelidad de disposición como aprobada hasta revisar escritorio y móvil.


## MAN-M11-LAYOUT-004 — cotejo visual posterior a implementación (2026-12-08)

- Evidencia: workflow «QA visual renderizado M11 ST-907», run 48158146488, artifact 16213143111, generado desde HEAD `b358f0354809364ba13e4d6968cb2b957048deec`. Se inspeccionaron las páginas renderizadas PDF p.1 y Word p.1, y las capturas web mobile 390 px, tablet 768 px y desktop 1366 px.
- Corrección de la premisa de la ficha anterior: la fuente **no** presenta dispositivo y arnés lado a lado. En PDF p.1 y Word p.1, el dispositivo aparece junto al texto introductorio/recomendaciones en la zona superior; el diagrama del arnés aparece después, debajo del texto, centrado y con sus llamadas laterales. La ficha anterior interpretó incorrectamente la composición fuente.
- Estado web observado: `.m11-source-image-pair` presenta ambas imágenes antes del texto, en dos columnas en escritorio y apiladas en móvil. En 1366 px el dispositivo ocupa un bloque visual desproporcionado frente al tamaño relativo de la fuente; el arnés queda reducido en la columna contigua. En 390 px la imagen del dispositivo precede inmediatamente al arnés y ambos desplazan el texto introductorio hacia abajo. En 768 px los contenedores de imagen conservan una caja alta y la composición no reproduce el flujo de la fuente.
- Medidas DOM reportadas (ancho×alto): dispositivo 372×630 px (desktop), 334×566 px (390), 710×768 px (768); arnés 372×250 px (desktop), 334×225 px (390), 710×478 px (768). Son cajas renderizadas, no dimensiones intrínsecas; no inferir deformación a partir de ellas sin inspeccionar object-fit. Los recursos cargan y no hay overflow.
- Clasificación: composición/posición/escala relativa y orden de lectura.
- Impacto: el lector ve primero dos figuras paralelas, mientras que la fuente integra el dispositivo con la explicación y reserva el diagrama del arnés para el bloque siguiente. La posición y jerarquía visual cambian en móvil y escritorio.
- Recomendación: restaurar una composición equivalente a la fuente: vista del dispositivo junto al texto introductorio/recomendaciones (ajuste de texto controlado en escritorio y apilado natural en móvil); diagrama del arnés centrado debajo de ese bloque, conservando sus etiquetas y proporción. Mantener ambas figuras originales, alt y pies útiles. No modificar la tabla ni inferir funciones de pines. La discrepancia PDF/Word del pin 87a permanece separada.
- QA técnico del artefacto: cuatro viewports (360/390/768/1366), cuatro imágenes cargadas, cero rotas, cero overflow, cero errores JS/consola; heading sin solapamiento. Estos resultados confirman estabilidad de carga, no fidelidad de composición.
- Privacidad pendiente independiente: `st907_orden_trabajo.webp` continúa exponiendo el formulario fuente con identificadores; no se declara resuelto.



## MAN-M11-LAYOUT-005 — QA visual posterior y Code Review (2026-12-08)

- Evidencia: run 48159504758, job 147807892986 SUCCESS, artifact 16213064155 (`qa-visual-render-m11-st907-35`), commit `3cab5b367a92985460f99b087b23beefb4b2b382`.
- Comparación directa: PDF p.1 y Word p.1 muestran el dispositivo junto al texto explicativo y el arnés debajo del bloque de recomendaciones. La captura web desktop 1366 px reproduce esa secuencia: dispositivo flotado a la izquierda del texto inicial; arnés centrado después del acordeón 11.1 y antes de 11.2. En móvil 390 px, dispositivo centrado antes del texto y arnés centrado después del bloque 11.1; el orden de lectura se conserva.
- Dimensiones DOM del dispositivo: 190×320 px (1366), 220×320 px (768), 194×320 px (390), 176×299 px (360). Arnés: 560×377 px (1366/768), 334×225 px (390), 304×205 px (360). Las imágenes conservan su proporción intrínseca y se cargan una vez.
- QA: cuatro viewports 360/390/768/1366; cuatro imágenes cargadas, cero rotas, cero overflow, cero errores JS/consola; encabezado sin solapamiento.
- HTML5 conformance run 48159504549 SUCCESS; CSS conformance run 48159504937 SUCCESS.
- Code Review: PASS. Diff limitado a `modulos/modulo11.html` y reglas nuevas específicas `.m11-device-figure` / `.m11-harness-figure` en `assets/css/style.css`; no se modificaron reglas compartidas, pinout, advertencias, fuentes ni otros módulos.
- Resultado: MAN-M11-LAYOUT-005 CERRADO para composición y presentación visual. La tarea previa MAN-M11-LAYOUT-004 se conserva como antecedente corregido; su interpretación de fuente no se reutiliza.
- Pendiente independiente: privacidad de `st907_orden_trabajo.webp`; el recurso público sigue mostrando un formulario completado y no se ha confirmado si los datos son ficticios.


## MAN-M11-IMG-002 — cotejo de fotografías originales ST-907 (2026-12-08)

- Evidencia fuente Word: artifact `device-docx-media` ID `16213391642`, archivo `GPS Tracker ST__image2.jpeg` (500×500 px); aparece en párrafos 6 y 14 del documento `GPS Tracker ST.docx` (misma imagen repetida). El índice `docx_image_context.tsv` la describe como foto de producto SinoTrack ST-907L.
- Evidencia fuente PDF: artifact `device-pdf-unique-media` ID `16214976077`; página 1 contiene `GPS Tracker ST__p001_img001_xref35.jpeg` (330×196 px, vista del dispositivo), `GPS Tracker ST__p001_img002_xref37.jpeg` (462×225 px, fotografía del arnés) y el logotipo. Las dos fotografías fueron inspeccionadas individualmente.
- Web actual (`modulos/modulo11.html`): utiliza `st907_dispositivo_interno.png` (natural 189×320 px; render 194×366 en 390 px y 190×366 en 1440 px) y `imagen st907_referencia_arnes2.png` (natural 2155×1450 px; render 334×271 en 390 px y 560×404 en 1440 px). La segunda es un diagrama con llamadas de pines, no la fotografía del arnés de la página 1 del PDF.
- Recursos originales o derivados ya presentes en assets pero sin referencia en el HTML: `st907_dispositivo_interno.jpeg` (vista horizontal del dispositivo) y `st907_referencia_arnes.webp` (composición del dispositivo y arnés correspondiente visualmente a la imagen2 de Word). El archivo `st907_referencia_arnes.webp` no debe confundirse con `imagen st907_referencia_arnes2.png`, que es el diagrama.
- Hallazgo: la web no muestra la fotografía original del arnés del PDF ni la composición de dispositivo+arnés de Word; el diagrama de pines se está utilizando como figura visual en esa posición. La vista del dispositivo web también difiere de la fotografía PDF disponible en assets. Esto contradice la afirmación anterior de que la paridad de imágenes de M11 estaba completa; se corrige el alcance de esa conclusión, sin borrar el registro histórico.
- Fuente Word repite la misma imagen2 en dos párrafos; se debe confirmar si corresponde a una repetición editorial o a dos posiciones didácticas antes de decidir cuántas apariciones conservar. No insertar duplicados por suposición.
- Capturas web actuales del run 48162724041: `production-module-m11-390.png` y `production-module-m11-1440.png`; cuatro imágenes cargadas, cero rotas, cero alt ausentes y cero overflow. El QA confirma carga, no equivalencia de las fotografías.
- Clasificación: omisión/sustitución de imagen fuente, composición y posición. Estado: ABIERTO para fase de corrección autorizada. No se modificó HTML/CSS/assets.


## MAN-M11-IMG-002 — recuperación de fotografía Word (implementación 2026-12-08)

- Backup exacto previo de `modulos/modulo11.html`: blob `5d028464557f6e45ca16f10a2675da4a00f9760f`.
- Se añadió una sola aparición de `assets/images/st907_referencia_arnes.webp` inmediatamente después de la introducción y antes de 11.1. El recurso coincide visualmente con la imagen2 del Word (500×500 px), que muestra el dispositivo y el arnés en una composición combinada.
- La imagen2 aparece dos veces en el Word; se conserva una sola aparición web para evitar duplicar la misma fotografía, mientras se mantiene el diagrama de pines `imagen st907_referencia_arnes2.png` como recurso técnico separado y la vista interna actual como vista complementaria.
- No se modificó ni reemplazó la fotografía interna actual, el diagrama de pines ni el formulario de orden. El PDF p.1 también contiene dos fotos separadas; la imagen Word compuesta se eligió como representación de esa fuente.
- QA visual y comprobación de carga pendientes. La privacidad del formulario de orden continúa abierta.


## Corrección MAN-M11-IMG-002 — retirar recurso fuera del alcance de fuentes (2026-12-08)

- La figura añadida `st907_referencia_arnes.webp` procede del documento complementario `GPS Tracker ST`, no de `Manual Borrador.pdf`, `Manual Borrador_parte I–VII.docx` ni `manual.html`, que son las únicas fuentes delimitadas para esta auditoría.
- La captura comparativa de la página 1 del PDF y Word del Manual Borrador muestra que el dispositivo y el diagrama de conexiones ya están presentes en la web mediante `st907_dispositivo_interno.png` y `imagen st907_referencia_arnes2.png`.
- Se retira la figura complementaria del HTML para no incorporar contenido de una fuente externa al alcance. El archivo de recurso no se elimina del repositorio; solo deja de mostrarse en M11.
- Backup exacto del HTML antes de retirar: blob `8deb99adf1eb64ae92874b633f19306c41a2e2e1`; versión previa verificada restaurada desde commit `bc6dd6fe043633e8a6adc422da877b04343b12bf`, blob `5d028464557f6e45ca16f10a2675da4a00f9760f`. Comparación byte a byte: el HTML restaurado coincide exactamente con la versión previa a la inserción.
- La QA M11 del commit anterior (`48170246849`, artifact `16222266345`) había pasado con la figura extra; la QA posterior a esta reversión queda pendiente. El hallazgo de foto faltante se cierra como NO APLICA al conjunto de fuentes definido.
