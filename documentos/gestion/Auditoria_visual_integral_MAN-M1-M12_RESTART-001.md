# Auditoría visual integral — reinicio M1–M12

## Registro de sesión — 2026-12-09
### MAN-M1-IMG-FLOW-001 — figura del multímetro junto al texto

- **Módulo:** 1 — Introducción, §1.4 Herramientas y equipamiento técnico.
- **Archivos inspeccionados:** `modulos/modulo1.html`, `assets/css/style.css`, `assets/js/image-layout.js` y el recurso `assets/images/m5_multimetro_digital.png`.
- **Recurso:** `m5_multimetro_digital.png`; la referencia existe en el repositorio y el HTML apunta a la ruta correcta.
- **Hallazgo:** la figura estaba después del párrafo, en un contenedor independiente marcado `data-image-layout="static"`. La regla editorial común fija una altura de 260 px y no establece una composición conjunta con el texto. El script de disposición omite expresamente las figuras marcadas como estáticas.
- **Composición solicitada:** figura a la izquierda y título/descripción a la derecha, compartiendo el mismo espacio horizontal.
- **Impacto:** la imagen quedaba separada de la explicación y podía ocupar una franja vertical completa en móvil.
- **Corrección definida:** envolver figura y texto introductorio en una cuadrícula CSS específica del módulo 1; reservar una columna proporcional para la imagen y otra flexible para el texto. Mantener ambas columnas en móvil, limitar la altura de la imagen y conservar `object-fit: contain`.
- **Alcance:** solo la introducción de la figura del multímetro y sus estilos específicos. No alterar advertencias, contenido posterior, infografías ni estilos globales.
- **Respaldo previo:** blobs originales conservados por Git antes del cambio: `modulos/modulo1.html` = `eaf4b56db0e97b7f62e925d200eb02f3f20ab8ae`; `assets/css/style.css` = `760a578dc6cf217291652df4cb5c2ff93a3fb23e`.
- **Comparación de fuente:** la instrucción de disposición lateral se toma del criterio explícito de esta sesión. No se ha declarado una verificación de página fuente específica porque aún no se ha identificado la página exacta del multímetro en el documento de origen.
- **Pruebas:** inspección estática del DOM/CSS y comprobación de referencias de imagen. Render real en navegador y comparación visual multi-viewport pendientes; no se declara PASS visual hasta ejecutar esas pruebas.

## Criterios de revisión por módulo
- Comparar texto, imágenes, orden, dimensiones, alineación y relación de cada figura con su párrafo.
- Distinguir fotografías/figuras contextuales de infografías y formularios que deben conservar formato de página.
- Revisar escritorio, tablet y móvil; detectar imágenes rotas, recortes, deformaciones y desbordamiento horizontal.
- No eliminar ni sustituir recursos fuente por recreaciones.


### MAN-M1-IMG-FLOW-002 — probador de línea junto a su descripción

- **Módulo:** 1 — Introducción, §1.4 Herramientas y equipamiento técnico.
- **Recurso:** `assets/images/m1_herramientas_necesarias_1.png`; se conserva el archivo, la ruta y el texto alternativo existentes.
- **Respaldo previo:** `modulos/modulo1.html` blob `dd01b799040052b99269322671f716a30d76dc4d`.
- **Hallazgo:** la imagen estaba al final de la sección, después de los tipos, limitaciones, usos y criterios de seguridad, separada del título y de la descripción inicial del probador.
- **Corrección:** se trasladó la figura a una composición horizontal con la imagen a la izquierda y el título/introducción a la derecha. El texto de usos, tipos, limitaciones, precauciones y suspensión permanece después, en el mismo orden y sin alterar su contenido.
- **Estilos:** se reutiliza `.m1-tool-intro` existente; no se modifica CSS ni JavaScript.
- **Regla contextual:** se creó `documentos/gestion/Regla_visual_imagenes_referencia.md` con la norma permanente VIS-REF-001.
- **Alcance:** HTML del bloque del probador y documentación contextual/de seguimiento. No se tocaron otras herramientas, avisos ni recursos.
- **Validación acordada:** únicamente revisión de sintaxis y diff/alcance; se omiten pruebas locales y visuales por instrucción expresa del usuario.


### MAN-M1-IMG-FLOW-003 — cuatro imágenes de herramientas junto a sus descripciones

- **Módulo:** 1 — Introducción, §1.4 Herramientas y equipamiento técnico.
- **Respaldo previo:** `modulos/modulo1.html` blob `eefd3d7601175f80422c78bc3451ed6bbf87bd4a`.
- **Regla aplicada:** VIS-REF-001, definida en `documentos/gestion/Regla_visual_imagenes_referencia.md`.
- **Alcance exclusivo:** se modificó la ubicación de estas cuatro imágenes y ninguna otra:
  1. `assets/images/m1_herramientas_necesarias_2.png` — sección «Destornilladores».
  2. `assets/images/m1_herramientas_necesarias_4.png` — sección «Navaja o cúter».
  3. `assets/images/m1_herramientas_necesarias_5.png` — sección «Pelacables».
  4. `assets/images/m1_herramientas_necesarias_6.png` — se conserva dentro del apartado «Remachadora», donde estaba ubicada.
- **Corrección:** cada imagen se integró a la composición horizontal `.m1-tool-intro`, con la imagen a la izquierda y el título/descripción inicial a la derecha. Se retiró únicamente su figura antigua del final de cada sección.
- **Integridad de recursos:** se conserva cada nombre, ruta y texto alternativo. Cada una de las cuatro referencias aparece exactamente una vez después del cambio.
- **Contenido preservado:** se mantienen sin reescritura los párrafos introductorios, procedimientos, listas de uso y precauciones. No se movieron ni modificaron otras imágenes, advertencias o secciones.
- **Estilos y scripts:** no se modifican CSS ni JavaScript; se reutiliza el patrón ya existente.
- **Validación acordada:** revisión de sintaxis HTML del bloque y comparación del diff para confirmar que solo se movieron las cuatro imágenes indicadas. Sin pruebas locales ni visuales por instrucción expresa del usuario.


### MAN-M1-STRUCT-001 — reubicación y numeración del apartado CAN Bus

- **Módulo:** 1 — §1.2 Fundamentos de Electrónica Vehicular.
- **Hallazgo:** «Redes de comunicación vehicular: CAN Bus» estaba ubicado dentro del panel §1.1 Presaberes, después del contenido sobre GPS Tracker. No formaba parte de la secuencia numerada de fundamentos electrónicos.
- **Ubicación solicitada:** después de §1.2.7 «Tipos de alimentación y señales habituales» y antes del apartado de ubicación de componentes.
- **Corrección:** se trasladó el bloque CAN completo al panel de §1.2, se numeró como **1.2.8** y se renumeró «Ubicación orientativa de los componentes eléctricos» de **1.2.8** a **1.2.9**.
- **Contenido preservado:** definición CAN, descripción del intercambio de mensajes, explicación contextual del BCM y advertencia de seguridad se mantienen sin reescritura. Se conserva la referencia original del icono y el texto alternativo.
- **Alcance:** únicamente `modulos/modulo1.html` y los registros de gestión. No se modificaron otros temas de §1.1, estilos, scripts, imágenes ni navegación global.
- **Respaldo previo:** `modulos/modulo1.html` blob `de2a3e22a0fef58f314f24506ff92617ae4f4121`.
- **Dependencias revisadas:** el nuevo título permanece como encabezado `h3` dentro del panel §1.2, con ID único `m1-can-bus`. No se encontraron referencias cruzadas al antiguo título CAN.
- **Límite de cotejo:** la rama contiene `NORMAS_DESARROLLO.md`, pero no contiene `Normas_repositorio.md` ni un registro de tareas/Beta con esos nombres. La modificación es estructural y conserva íntegro el bloque CAN existente; no se declara un cotejo de contenido con una fuente Word/PDF en esta tarea.
- **Verificación estática:** bloque CAN único; ubicación dentro de `#m1_fundamentos_electronica`; secuencia 1.2.7 → 1.2.8 → 1.2.9; advertencia y contenido conservados; diff restringido al traslado y numeración indicados. Revisión visual en navegador pendiente.


### MAN-M2-CONTEXT-001 — auditoría de coherencia textual e imágenes del tema de modelos GPS

- **Módulo:** 2 — «2.1. Modelos de GPS y sus funciones».
- **Fuentes cotejadas:** `documentos/fuentes/manual/manual.html`, páginas 9 y 10; contenido web actual de `modulos/modulo2.html); imágenes originales del repositorio.
- **Hallazgo textual:** la web contiene descripciones de localización, telemetría, control y comunicación, pero omite el párrafo introductorio del tema y la síntesis inicial que explica que la selección depende de la arquitectura eléctrica del vehículo y de los requerimientos del servicio. También faltan en esa introducción las cuatro capacidades resumidas: rutas/geocercas, alertas de velocidad y hábitos de conducción, voz/periféricos de seguridad y sensores de combustible/temperatura/puertas.
- **Hallazgo jerárquico:** el contenido web presenta «Unidades descontinuadas y reemplazo técnico» sin la numeración 1.1 y numera incorrectamente el protocolo como 1.1. La fuente estructura el tema como 1. Clasificación y capacidades; 1.1. Unidades descontinuadas y reemplazo técnico; 1.2. Protocolo ante unidades obsoletas; 2. Unidades actualmente en uso.
- **Hallazgo gráfico:** `m1_modelos_de_gps_y_sus_funciones_1.png` es una imagen compuesta panorámica que ya incluye GV55/GV100, GV300/GV300N/GV300L, GMT100 y CalAmp. El HTML/CSS la recorta en fragmentos para recomponer una galería, mientras utiliza `m1_modelos_de_gps_y_sus_funciones_2.png` para mostrar de nuevo el GMT100 por separado. La segunda imagen es redundante respecto de la primera.
- **Decisión de retiro:** la imagen 2 puede eliminarse del HTML y del repositorio porque el mismo modelo GMT100 aparece claramente en la imagen compuesta 1, que se conserva íntegra y sin recortes. Esta justificación de duplicación se registra antes de la eliminación, de acuerdo con la norma de conservación de recursos.
- **Corrección propuesta:** integrar el texto introductorio y la síntesis de capacidades con las explicaciones existentes; recuperar la jerarquía 1.1/1.2; presentar la imagen compuesta 1 en una sola figura de ancho completo adaptable, con proporción natural, sin recorte ni desbordamiento horizontal; retirar la figura y el archivo duplicados de imagen 2.
- **Alcance previsto:** `modulos/modulo2.html`, reglas CSS específicas de la galería inicial en `assets/css/style.css`, eliminación justificada de `assets/images/m1_modelos_de_gps_y_sus_funciones_2.png`, esta auditoría, norma contextual, changelog y checkpoint. No modificar el resto de imágenes, pinouts, procedimientos ni apartados del módulo.
- **Estado de auditoría:** hallazgos registrados; implementación autorizada y pendiente.


#### Resolución MAN-M2-CONTEXT-001

- **Implementación:** el texto introductorio y la clasificación resumida de capacidades se integraron con las explicaciones existentes de localización, telemetría, control, seguridad y comunicación. Se incorporaron las capacidades señaladas en la fuente sin duplicar secciones autónomas.
- **Estructura:** se estableció «1.1. Unidades descontinuadas y reemplazo técnico» y «1.2. Protocolo ante unidades obsoletas», antes de «2. Unidades actualmente en uso». Se ajustó la jerarquía de encabezados de los apartados inmediatos.
- **Imagen:** se eliminó la galería recortada y se conservó la imagen compuesta 1 como una sola figura de ancho adaptable. El CSS mantiene proporción natural, ancho máximo del contenedor, `min-width:0`, `max-width:100%` y `height:auto`; se evita el recorte y el desbordamiento horizontal.
- **Recurso retirado:** `assets/images/m1_modelos_de_gps_y_sus_funciones_2.png`. Se elimina porque representa únicamente el GMT100, que ya aparece en la imagen compuesta 1. La eliminación se justifica por duplicación visual y no por una preferencia editorial aislada.
- **Integridad:** se mantienen el resto de imágenes, diagramas, etiquetas, pinouts, instrucciones y advertencias del módulo. No se modificaron otros módulos ni la navegación global.
- **Respaldo previo:** `modulos/modulo2.html` blob `f116cd096ed3a88038644889e9a2a0575f162099`; `assets/css/style.css` blob `7bb0e5e433bfb3fc6867d4282649c020e577577d`.
- **Verificación estática:** encabezados y capacidades presentes; jerarquía 1 → 1.1 → 1.2 → 2 → 2.1 coherente; imagen compuesta 1 referenciada una vez; imagen 2 sin referencias en el módulo y eliminada del árbol; CSS de imagen con ancho fluido y sin reglas de recorte. Revisión visual en navegador pendiente.
- **Estado:** implementación aplicada; revisión estática y diff de alcance aprobados. No se declara aprobación visual.


### MAN-M2-PIN-TABLE-001 — auditoría de presentación de pines comunes

- **Módulo:** 2 — §2.3 «Pines que se utilizan comúnmente».
- **Fuente cotejada:** `documentos/fuentes/manual/manual.html`, página 12 (misma versión autorizada del manual fuente).
- **Archivo web:** `modulos/modulo2.html`.
- **Respaldo previo:** blob de `modulos/modulo2.html` `a3ee3196bf8d41dd8f0c4c15afcc954b2286f3a4`; blob de `assets/css/style.css` `0421d7d339e9bcdf0c36d8cd64902380c2efd8b6`. Ambos identifican exactamente el contenido previo a la implementación.
- **Hallazgo:** la fuente presenta los pines comunes en una tabla de cuatro columnas: Pin, Color, Función y Descripción Técnica, con diez filas (pines 1, 2, 3, 6, 8, 9, 10, 11, 13 y 14). La web los representa como listas separadas, lo que no conserva la estructura visual ni facilita comparar terminal, color, función y descripción.
- **Hallazgo complementario:** la web incluye seis asignaciones adicionales (pines 4, 5, 7, 12, 15 y 16) que no forman parte de las diez filas de la tabla de la página fuente 12. Se deben conservar como información complementaria, sin incorporarlas a la tabla fuente ni eliminarlas.
- **Corrección definida:** reemplazar únicamente la lista de diez pines comunes por una tabla semántica con las cuatro columnas y los diez registros cotejados. Separar las seis asignaciones adicionales bajo un subtítulo propio «Otros pines del conector», preservando sus textos y datos.
- **Presentación responsive:** tabla de ancho disponible, distribución fija de columnas, ajuste de texto y reducción proporcional de tipografía/espaciado en pantallas pequeñas. No forzar un ancho mínimo que genere scroll horizontal.
- **Alcance:** `modulos/modulo2.html`, estilos específicos de tabla en `assets/css/style.css` y actualización de esta auditoría, `CHANGESLOGS.md` y `documentos/gestion/Checkpoint.md`. No modificar otros apartados, pines adicionales, imágenes, advertencias ni archivos de la rama base `main`.
- **Dependencias:** estilos existentes `.control-table` y `.table-scroll` revisados; se añadirá una clase específica de M2 para evitar efectos sobre otras tablas.
- **Estado:** auditoría completada; implementación delimitada y autorizada.


#### Resolución MAN-M2-PIN-TABLE-001

- **Implementación:** se reemplazó la lista de diez pines comunes por una tabla semántica de cuatro columnas (Pin, Color, Función y Descripción técnica), respetando los diez terminales y el orden de la página fuente 12.
- **Conservación complementaria:** los pines 4, 5, 7, 12, 15 y 16 permanecen íntegros bajo el subtítulo «Otros pines del conector»; no se eliminaron sus descripciones.
- **Presentación:** se aplicó `.m2-pin-table` únicamente a esta tabla. Las columnas usan distribución fija 8/18/24/50 %, texto ajustable y tipografía/espaciado reducidos en móvil. No se impone ancho mínimo ni contenedor con desplazamiento horizontal.
- **Archivos modificados:** `modulos/modulo2.html`, `assets/css/style.css`, esta auditoría, `CHANGESLOGS.md` y `documentos/gestion/Checkpoint.md`.
- **Respaldo previo:** HTML `a3ee3196bf8d41dd8f0c4c15afcc954b2286f3a4`; CSS `0421d7d339e9bcdf0c36d8cd64902380c2efd8b6`.
- **Validación estática:** PASS — un encabezado §2.3; diez filas de datos; cuatro encabezados esperados; seis pines adicionales conservados; estilo específico de M2 y regla móvil presentes; lista común antigua retirada. La comparación de cambios y Code Review se completan tras crear el commit.
- **Limitación de prueba:** no se ejecutó navegador/renderizado local en esta sesión; por tanto, no se declara aprobación visual en viewport real.


### MAN-M2-PIN-TABLE-001-R1 — Code Review: conservar icono de masa

- **Hallazgo de revisión:** al trasladar la asignación del pin 6 a la tabla, el diff retiró accidentalmente el icono de masa `assets/images/m1_modelos_de_gps_y_sus_funciones_7.png`, que estaba asociado a esa misma asignación en la lista original.
- **Impacto:** pérdida de un apoyo visual contextual; no corresponde al alcance solicitado ni existe justificación para retirarlo.
- **Corrección requerida:** restaurar la misma imagen, ruta y texto alternativo dentro de la celda de función del pin 6, manteniendo el resto de la tabla y los seis pines adicionales sin cambios.
- **Respaldo del estado a corregir:** `modulos/modulo2.html` blob `87b196a1b31f304567d2c3166d595527a33631f1`.
- **Estado:** revisión detectó una regresión; se reinicia el ciclo de auditoría para esta corrección puntual antes de modificar el HTML.


#### Resolución MAN-M2-PIN-TABLE-001-R1

- **Corrección:** se restauró el icono original de masa dentro de la celda «Tierra (GND -)» del pin 6, con la misma ruta y el mismo texto alternativo.
- **Integridad de imágenes:** comparación de todas las referencias `img src` del módulo antes de la conversión y después de la corrección: PASS; los nombres, rutas y cantidades vuelven a coincidir exactamente.
- **Alcance:** únicamente se agregó el icono a la celda del pin 6; no se modificaron otras filas, pines adicionales, textos, estilos ni imágenes.
- **Respaldo:** blob previo a la corrección `87b196a1b31f304567d2c3166d595527a33631f1`.
- **Code Review:** regresión corregida; revisión estática de integridad de recursos aprobada. Render visual real sigue pendiente.


#### Cierre Code Review — MAN-M2-PIN-TABLE-001

- **Resultado:** PASS tras resolver MAN-M2-PIN-TABLE-001-R1.
- **Revisión de diff:** cambios de implementación limitados a la tabla de §2.3, la clase CSS específica de esa tabla y la restauración del icono original del pin 6; los otros cambios del diff corresponden a los registros de gestión solicitados.
- **Integridad de contenido:** diez pines comunes en el orden fuente; seis pines adicionales conservados; icono de masa restaurado; sin eliminación ni sustitución de imágenes.
- **Pruebas estáticas finales:** PASS — diez filas de datos, cuatro encabezados, un encabezado §2.3, seis pines extra presentes, 14 referencias de imagen antes y después, CSS con llaves balanceadas.
- **CI de GitHub al cierre del registro:** QA visual responsive, conformidad HTML5, QA visual M1 y extracción de fuentes estaban en cola/pendiente; no se consideran aprobados hasta que finalicen.
- **Prueba visual manual:** pendiente; no se declara verificación de render en navegador ni aprobación visual multi-viewport.
- **Commits:** auditoría `0d982f8f7298ed9a8815ba62f1542aa51c7337ed`; implementación inicial `d7a8e364bfab87343458590646ba3d5ddea9b522`; hallazgo de revisión `ef1ba726d93851b4a9ec5a146e28ef373719c610`; corrección `f4e99ac378c2ba71bb3711cc9e2278c72aeb12e1`.


### MAN-M2-OTHER-PINS-TABLE-001 — auditoría previa

- **Módulo/sección:** Módulo 2, serie GV300, apartado «Otros pines del conector».
- **Archivo y ubicación:** `modulos/modulo2.html`, bloque iniciado por el encabezado `<h4>Otros pines del conector</h4>` (bloque de lista inmediatamente anterior a la figura del arnés GV300).
- **Respaldo previo obligatorio:** `modulos/modulo2.html` blob `213a1c5847610e3b2fdf53bc99e80d2bb874a9de`; `assets/css/style.css` blob `0a2963c6bf0b7d118f267a07f2608e2d695b0d3a`. Estos blobs representan el estado íntegro anterior a la implementación.
- **Fuente cotejada:** `documentos/fuentes/manual/manual.html`, página 12. La página fuente muestra la tabla «Pines que se utilizan comúnmente»; no contiene un subtítulo independiente «Otros pines». Por ello, el contenido complementario existente en la web se conserva íntegro y no se atribuye como texto fuente.
- **Hallazgo de estructura:** el apartado web presenta once viñetas con identificaciones de pin, color, señal y explicación. Seis entradas describen terminales adicionales (4, 5, 7, 12, 15 y 16); otras entradas vuelven a mencionar funciones ya recogidas en la tabla anterior (8, 9–10, 11, 13 y 14). No se elimina esa información repetida porque aporta descripciones y observaciones adicionales que deben mantenerse.
- **Hallazgo visual:** la lista no permite comparar rápidamente número, color, señal y función entre conductores; su formato vertical ocupa más espacio y no sigue el tratamiento tabular de la sección precedente.
- **Tarea ejecutable:** convertir las once entradas existentes en una tabla semántica compacta de cuatro columnas (Pin, Color, Señal/función y Descripción/observación), sin omitir ni resumir las explicaciones. Agrupar los pines 9 y 10 en una misma fila como en la viñeta original. Mantener el orden actual.
- **Estilo propuesto:** clase exclusiva `.m2-other-pins-table`; encabezado contrastante, numeración de pin visualmente destacada, filas alternas, bordes discretos, espaciado reducido y ajuste de texto. Distribución fija adaptable a móviles sin ancho mínimo ni scroll horizontal.
- **Dependencias/impacto:** solo el bloque HTML de esta lista y reglas CSS específicas de M2. La figura GV300 posterior, el apartado GV58LAU, imágenes y demás contenido no deben cambiar.
- **Pruebas previstas:** conteo de las once entradas, verificación de textos y orden, integridad de referencias de imagen, llaves CSS balanceadas y diff contra los blobs de respaldo. No se declarará prueba visual de navegador si no se ejecuta.
- **Estado:** auditoría concluida; implementación pendiente.


#### Resolución MAN-M2-OTHER-PINS-TABLE-001

- **Implementación:** las once viñetas se convirtieron en una tabla semántica de cuatro columnas: Pin, Color, Señal y Función/observación. Se mantiene el orden original y la fila agrupada de pines 9–10.
- **Conservación:** se verificaron las once descripciones originales completas. Se mantienen las referencias repetidas a pines 8, 9–10, 11, 13 y 14, ya que contienen información complementaria y no se autorizó su eliminación.
- **Diseño:** clase exclusiva `.m2-other-pins-table`; encabezado oscuro contrastante, distintivos compactos para los números, filas alternas, bordes discretos y hover suave. La tabla usa distribución fija y ajuste de texto; en móvil reduce tipografía y padding, sin ancho mínimo ni scroll horizontal impuesto.
- **Integridad:** referencias de imágenes del módulo comparadas contra el respaldo previo: 14 antes y 14 después, idénticas.
- **Validación estática:** PASS — encabezado único, once filas, cuatro columnas, once descripciones conservadas, agrupación 9–10, lista retirada, estilo específico y regla móvil presentes, CSS balanceado.
- **Prueba visual:** no se ejecutó navegador real; la validación visual en móvil/escritorio queda pendiente.
- **Archivos productivos:** `modulos/modulo2.html` y `assets/css/style.css`. También se actualizan auditoría, checkpoint y changelog.


#### Cierre Code Review — MAN-M2-OTHER-PINS-TABLE-001

- **Commit de implementación:** `b7adc7799f232ded1de1e46d826bb89c245b029d`.
- **Resultado de revisión del diff:** PASS; el cambio productivo se limita al bloque «Otros pines del conector» y a su clase CSS específica. El resto de cambios son los registros de auditoría, checkpoint y changelog solicitados.
- **Contenido:** once filas y cuatro encabezados; se conservan las once descripciones, su orden y la agrupación 9–10. No se alteró el contenido del pie de figura del arnés ni el resto de la sección.
- **Integridad visual:** 14 referencias de imagen antes y después, sin cambios.
- **Responsive:** tabla de ancho disponible, distribución fija, ajuste de texto y reducción de padding/tipografía en móvil; no se establece ancho mínimo para la tabla ni scroll horizontal.
- **Clasificación:** Blocking issues: ninguno detectado en revisión estática. Non-blocking: falta validación visual real en navegador, especialmente en móvil estrecho. Nitpicks: ninguno que requiera cambio adicional.
- **Pruebas estáticas:** PASS — estructura, filas, encabezados, contenido, CSS balanceado e integridad de imágenes.
- **GitHub Actions:** QA visual responsive, conformidad HTML5 y QA visual M11 en cola; extracción de fuentes pendiente. No se marcan como aprobados.
- **Estado:** implementación y Code Review estático aprobados; verificación visual en navegador pendiente.


### MAN-M2-CAPTION-001 — ajuste del pie de figura del arnés GV300

- **Hallazgo:** el pie anterior afirmaba que las unidades compartían las mismas funciones y colores de cables de forma general. Esa formulación excedía lo que debe comunicar un caption y podía generar dudas innecesarias sobre la validez del contenido.
- **Corrección:** se sustituye por «Arnés de las unidades serie GV300 y sus variantes», una identificación breve y neutral del recurso visual.
- **Alcance:** únicamente el texto del `figcaption` asociado a `assets/images/m2_arnes_gv300_conexiones_fuente.png`; se conservan imagen, ruta, texto alternativo, ubicación y estructura.
- **Validación:** coincidencia exacta y única del texto anterior antes del cambio; comprobación posterior de la nueva frase y de la integridad del elemento `figure`. Sin cambios en `main`.


### MAN-M2-TABLE-CONSISTENCY-001 — auditoría previa

- **Módulo/secciones:** Módulo 2, apartado 2.3 «Pines que se utilizan comúnmente» y tabla complementaria «Otros pines del conector» (solicitada como 2.4).
- **Hallazgo:** ambas tablas presentan cuatro columnas y datos del mismo conector, pero utilizan tratamientos visuales distintos. La tabla de 2.3 conserva el estilo genérico gris de `.control-table` y reglas parciales de `.m2-pin-table`; la tabla «Otros pines del conector» utiliza el diseño específico `.m2-other-pins-table`: encabezado oscuro, contorno redondeado, filas alternas, bordes discretos, espaciado compacto y distintivos numéricos.
- **Respaldo previo:** `modulos/modulo2.html` blob `a03cb97bd2aaff3da328a32bf499e29160e1285b`; `assets/css/style.css` blob `4f8c30882521a36226cb09c88227d02822a530e8`. Estos identificadores conservan el estado íntegro anterior al cambio.
- **Tarea ejecutable:** unificar el aspecto de la tabla 2.3 con el de «Otros pines del conector», reutilizando la clase visual existente y sus distintivos para los números de pin. Mantener las cuatro columnas, encabezados, diez filas, textos, icono de masa del pin 6 y orden actuales.
- **Adaptación:** conservar proporciones de columnas adecuadas a los encabezados y descripciones de 2.3, con reglas específicas que no alteren la distribución de la tabla complementaria. Mantener ajuste de texto y comportamiento sin scroll horizontal forzado en móvil.
- **Límites:** no modificar datos, asignaciones, imágenes, advertencias, captions ni otras secciones del módulo. No cambiar la numeración de encabezados.
- **Dependencias/impacto:** bloque de tabla de `modulos/modulo2.html` y reglas específicas de tabla en `assets/css/style.css`; documentación de auditoría, changelog y checkpoint.
- **Verificaciones previstas:** diez filas y cuatro encabezados; conservación íntegra de textos e icono; comparación de referencias de imagen antes/después; comprobación de selectores CSS y llaves balanceadas; diff limitado a la tabla y su estilo. La inspección visual real en navegador solo se declarará si se ejecuta.
- **Estado:** auditoría concluida; implementación pendiente.


#### Resolución MAN-M2-TABLE-CONSISTENCY-001

- **Implementación:** la tabla 2.3 reutiliza `.m2-other-pins-table` junto con `.m2-pin-table`, por lo que comparte encabezado oscuro, contorno redondeado, filas alternas, bordes discretos, espaciado compacto y distintivos numéricos con «Otros pines del conector».
- **Adaptación de columnas:** se añadieron proporciones específicas para las cuatro columnas de 2.3 y un ajuste móvil independiente; la tabla complementaria conserva sus proporciones originales.
- **Conservación:** diez filas, cuatro encabezados, textos, orden, icono de masa del pin 6 y sus atributos se mantienen. La comparación normalizada del bloque HTML confirma igualdad de contenido antes/después.
- **Integridad de imágenes:** 14 referencias antes y 14 después; las rutas coinciden exactamente.
- **Validación estática:** PASS — diez filas, diez distintivos, clase compartida, tabla complementaria intacta y llaves CSS balanceadas.
- **Code Review estático:** PASS; no se detectaron problemas bloqueantes en el alcance revisado. La modificación productiva se limita a la clase/distintivos de la tabla 2.3 y a sus anchos CSS.
- **Prueba visual real en navegador:** pendiente; no se declara validación de render ni aprobación visual en dispositivos.
- **Commits:** auditoría `806524a34a0c659bb358f52c01dfcbd549cc615c`; HTML `ada1d8482bfbfd7227d6c5c7d07c0ee7cfe5249b`; CSS `525d8c88458c7b09d19dedc6b87971edb063ce59`.


### MAN-M2-GV58LAU-COLOR-TABLE-001 — auditoría

- **Módulo/sección:** Módulo 2, apartado «Modelo GV58LAU», subsección «Código de Colores GV58LAU».
- **Archivos inspeccionados:** `modulos/modulo2.html`, `assets/css/style.css`, `documentos/gestion/NORMAS_DESARROLLO.md`, `README.txt`, `documentos/gestion/Norma_editorial_pies_imagen.md` y `documentos/gestion/Regla_visual_imagenes_referencia.md`.
- **Respaldo de referencia (blobs íntegros):** HTML `84e86abf29625102f1a8a5bfe705bbc5d6d89020`; CSS `44e5bd5a15b02b75447a545a477135e22d2c7c12`.
- **Hallazgo:** la asignación de los seis conductores del GV58LAU se presenta como una lista de dos columnas dentro de un bloque gris con estilos en línea. Su tratamiento visual no coincide con las tablas técnicas ya normalizadas en el mismo módulo.
- **Datos que deben conservarse literalmente en su sentido:** Blanco — Ignición; Rojo — Positivo (+), con la aclaración de rango 8–32 V y confirmación en etiqueta/ficha técnica de la revisión exacta; Negro — Negativo (-); Naranja — Pánico; Amarillo — Apertura; Verde — Bloqueo.
- **Acción definida:** sustituir únicamente la lista y su contenedor visual por una tabla semántica de dos columnas («Color» y «Función»), reutilizando `.m2-other-pins-table` para compartir encabezado oscuro, filas alternas, bordes, radios, tipografía compacta y adaptación móvil.
- **Estilo complementario:** aplicar una clase específica para las proporciones de dos columnas; no reutilizar los anchos de cuatro columnas ni modificar la tabla de pines anterior. Mantener los nombres de color como texto para no añadir muestras cromáticas que puedan interpretarse como especificación física del aislamiento.
- **Límites:** no modificar el párrafo introductorio, la imagen del GV58LAU, la advertencia posterior, otras tablas ni asignaciones. No validar ni ampliar por cuenta propia la especificación eléctrica.
- **Verificaciones previstas:** seis filas y dos encabezados; conservación de las seis asignaciones y de la aclaración 8–32 V; referencia de imagen, texto alternativo y posición sin cambios; diff acotado; CSS balanceado.
- **Normativa del repositorio:** `NORMAS_DESARROLLO.md` está protegido y no se modifica. El archivo `Normas_repositorio.md` y el documento `Tareas_Activas.md` no aparecen en el árbol de esta rama; no se inventa su contenido ni se reemplazan por archivos homónimos.
- **Estado:** auditoría concluida; implementación pendiente.

#### Resolución MAN-M2-GV58LAU-COLOR-TABLE-001

- **Implementación:** se sustituyó la lista de dos columnas por una tabla semántica de dos columnas («Color» y «Función»), reutilizando .m2-other-pins-table y el diseño aplicado a las tablas anteriores del módulo. Se añadió .m2-gv58lau-table únicamente para controlar el ancho relativo de sus dos columnas.
- **Contenido:** seis filas conservadas: Blanco/Ignición, Rojo/Positivo (+), Negro/Negativo (-), Naranja/Pánico, Amarillo/Apertura y Verde/Bloqueo. Se mantuvo la indicación de rango 8–32 V y la confirmación obligatoria en etiqueta y ficha técnica de la revisión exacta.
- **Integridad:** la comparación contra los respaldos exactos confirma que el único cambio en HTML fue el bloque «Código de Colores GV58LAU». Las 14 referencias de imágenes del módulo permanecen idénticas; la imagen del GV58LAU, su texto alternativo y posición, y la advertencia posterior no cambiaron.
- **CSS:** se añadieron únicamente las proporciones de columnas 30/70 en escritorio y 34/66 en móvil. No se modificaron reglas globales ni las tablas anteriores.
- **Respaldos previos:** HTML 84e86abf29625102f1a8a5bfe705bbc5d6d89020; CSS 44e5bd5a15b02b75447a545a477135e22d2c7c12. Las copias temporales exactas se retiraron tras la comparación.
- **Validación estática:** PASS — dos encabezados, seis filas, seis asignaciones y aclaración eléctrica presentes; comparación del HTML confirma sustitución única; 14 referencias de imagen idénticas; CSS con llaves balanceadas.
- **Code Review estático:** PASS — no se detectaron problemas bloqueantes en el diff acotado. La tabla reutiliza las reglas compartidas sin alterar las tablas de cuatro columnas.
- **Prueba visual real en navegador:** pendiente; no se declara validación visual en dispositivos.
- **Commits:** auditoría 0e5c200f062ddca0e68a48dbe0749740f665ce73; HTML 92d779cf651105530eb7149a920d3df66b3ede8e; CSS fb81074e68534b24a40f28c07ae68012915b0dee.



### MAN-M2-POWER-RANGE-001 — simplificación del rango de alimentación en tablas

- **Solicitud:** eliminar de las tablas las frases que indican consultar la etiqueta o ficha técnica para confirmar el rango de alimentación, así como sus variantes. El rango debe presentarse como un dato general de 12–36 V.
- **Ámbito revisado:** las tres tablas del Módulo 2: «Pines que se utilizan comúnmente», «Otros pines del conector» y «Código de Colores GV58LAU».
- **Cambio aplicado:** las filas correspondientes indican ahora 12–36 V DC. Se retiraron las referencias a 8–32 V y las instrucciones de confirmación documental dentro de las tablas.
- **Conservación:** se mantuvieron las asignaciones, funciones y observaciones no relacionadas con la confirmación del rango; no se modificaron imágenes, estilos ni estructura de las tablas.
- **Validación estática:** PASS — tres tablas inspeccionadas; cero coincidencias de 8–32 V o de las frases de consulta de etiqueta/ficha técnica dentro de los bloques de tabla.
- **Commit HTML:** `a4c89d7c39c972204f8ba01852a4e1424a97e077`.
- **Nota de alcance:** el ajuste se limita a las tablas solicitadas; las advertencias y explicaciones fuera de ellas no forman parte de esta modificación.


### MAN-M2-GV75W-CABLE-TABLE-001 — conversión de configuración de cables a tabla

- **Ubicación:** `modulos/modulo2.html`, apartado «Configuración de Cables GV75W», dentro del bloque del modelo GV75W.
- **Hallazgo:** las cuatro asignaciones de color y función están presentadas como lista vertical, mientras que las demás configuraciones equivalentes del módulo utilizan tablas compactas.
- **Fuente cotejada:** `documentos/fuentes/manual/manual.html`, página 13 (apartado 2.5 GV75W), donde se identifican los encabezados Color/Función y las cuatro asignaciones: Rojo/Positivo, Negro/Negativo, Blanco/Señal ignición y Azul/Bloqueo.
- **Acción:** sustituir únicamente la lista por una tabla semántica de dos columnas, reutilizando el estilo compartido `.m2-other-pins-table` y agregando proporciones específicas para la tabla GV75W.
- **Límites:** conservar el título del apartado, el texto introductorio, la imagen posterior, su texto alternativo y posición, y la advertencia siguiente. No modificar las funciones eléctricas ni otros contenidos del módulo.
- **Respaldo previo:** blob exacto de `modulos/modulo2.html`: `8d8cb43a03778a11581367888038f707bc767f64`. CSS se respaldará antes de su modificación.
- **Estado de auditoría:** hallazgo registrado; implementación pendiente.

#### Resolución MAN-M2-GV75W-CABLE-TABLE-001

- **Implementación:** la lista «Configuración de Cables GV75W» se sustituyó por una tabla semántica de dos columnas («Color» y «Función»), con clase compartida `.m2-other-pins-table` y clase específica `.m2-gv75w-table`.
- **Asignaciones conservadas:** Rojo/Positivo (+), Negro/Negativo (-), Blanco/Ignición y Azul/Bloqueo de Motor.
- **CSS:** se añadieron proporciones de columnas 30/70 en escritorio y 34/66 en móvil, limitadas a esta tabla.
- **Fuente cotejada:** `documentos/fuentes/manual/manual.html`, página 13, apartado 2.5 GV75W. La fuente muestra la misma relación de cuatro colores y funciones; la redacción existente del manual web se conservó.
- **Integridad:** comparación con el respaldo previo confirma que fuera del bloque objetivo no hay cambios en `modulos/modulo2.html`. Las 14 referencias de imagen permanecen idénticas; la imagen GV75W, su texto alternativo y ubicación no se modificaron.
- **Validación estática:** PASS — dos encabezados, cuatro filas, cuatro asignaciones completas; CSS añadido al final del archivo y llaves balanceadas.
- **Code Review estático:** PASS — no se detectan cambios fuera del alcance ni alteraciones de contenido no solicitadas.
- **Prueba visual real en navegador:** pendiente; no se declara validación visual en dispositivos.
- **Respaldos exactos previos:** HTML `8d8cb43a03778a11581367888038f707bc767f64`; CSS `d4908392d4cafc3004427dd7513befd57bc696ec`.
- **Commits:** auditoría inicial `8819d325cc581101dd9081a5224293018ffcb70b`; HTML `c5541c57810b7d134684c487ef1d065710f08c5e`; CSS `9e03c4a5ae8bc0356a90c837e0c8e58349716bbe`.


### MAN-M2-GV75W-NEGATIVE-CONNECTOR-001 — corrección de advertencia

- **Ubicación:** `modulos/modulo2.html`, apartado «Modelo GV75W (Waterproof)», advertencia al final del bloque del modelo.
- **Hallazgo:** la advertencia existente trata el conector como una falla genérica y desaconseja los empalmes, pero no documenta el defecto específico informado para el pin negativo del arnés GV75W ni la corrección indicada.
- **Cambio solicitado:** aclarar que el defecto se encuentra en el contacto del pin negativo y que debe sortearse mediante derivaciones o puentes, manteniendo instalado el conector.
- **Alcance:** sustituir únicamente el texto del párrafo de advertencia. Conservar el icono, la estructura, la ubicación y el resto del contenido del módulo.
- **Respaldo previo:** blob exacto de `modulos/modulo2.html`: `4e5ec6d0b569caca423612064c028dadcb07447b`.
- **Estado:** hallazgo auditado; implementación en curso.

#### Resolución MAN-M2-GV75W-NEGATIVE-CONNECTOR-001

- **Implementación:** se reemplazó únicamente el párrafo de la advertencia final del GV75W. El texto ahora identifica el defecto en el contacto del pin negativo, indica realizar derivaciones o puentes para sortearlo y prohíbe retirar/eliminar el conector.
- **Conservación:** se mantuvieron el icono de advertencia, la estructura HTML, la ubicación, la imagen GV75W y el resto del contenido del módulo.
- **Comparación:** PASS — el archivo resultante coincide exactamente con el respaldo previo tras aplicar solo la sustitución del párrafo solicitado.
- **Prueba visual en navegador:** no realizada; no se declara validación visual.
- **Respaldo exacto previo:** `modulos/modulo2.html` blob `4e5ec6d0b569caca423612064c028dadcb07447b`.
- **Commit HTML:** `af82be6a4df4f0c75b61e466ad4c09a9ca4f6ce7`.


### MAN-M1-ACCORDION-DIVS-001 — auditoría de estructura del acordeón de herramientas

- **Ubicación:** `modulos/modulo1.html`, apartado 1.4 «Herramientas y equipamiento técnico», panel `#m1-herramientas-equipamiento` (aprox. líneas 181–453).
- **Hallazgo:** el cierre de un `div` después de la composición inicial del multímetro deja fuera del bloque de contenido las instrucciones restantes del multímetro; el siguiente cierre termina prematuramente el panel del acordeón. Como consecuencia, los bloques de probador de línea, destornilladores, cúter, pelacables, remachadora, otras herramientas y preparación de materiales quedan fuera del panel.
- **Causa estructural:** el cierre del `.text-block` aparece antes de los párrafos, listas y advertencias restantes del multímetro; el cierre del panel aparece inmediatamente después de esos elementos, en vez de al final de la sección 1.4.
- **Corrección delimitada:** reubicar exclusivamente cierres de `div` para mantener todas las herramientas y la preparación de materiales dentro de `#m1-herramientas-equipamiento`. El `.text-block` del multímetro debe abarcar también sus instrucciones y advertencias; el panel debe cerrarse después de las tres imágenes de materiales y antes de `</main>`.
- **Presentación de cada herramienta:** conservar la estructura `.m1-tool-intro` con imagen a la izquierda y `.m1-tool-copy` a la derecha; el título `h2` permanece encima del primer párrafo dentro de la columna derecha. La regla CSS existente `.m1-tool-intro` ya establece la composición horizontal adaptable; no requiere cambios.
- **Restricciones:** no modificar texto, imágenes, atributos de imagen, rutas, CSS, JavaScript ni otros módulos.
- **Respaldo previo:** blob exacto de `modulos/modulo1.html`: `a72907ece987fddb554c5a9631ed34d9885ae9d8`.
- **Estado:** auditoría completada; implementación pendiente.


#### Resolución MAN-M1-ACCORDION-DIVS-001

- **Implementación:** se reubicó un único cierre de `div` desde el final de la composición inicial del multímetro hasta el cierre natural del panel, después del bloque de materiales. El bloque de contenido del multímetro ahora incluye sus instrucciones, precauciones y medición de corriente; todos los bloques de herramientas y preparación logística permanecen dentro del acordeón.
- **Presentación:** se conservaron los seis bloques `.m1-tool-intro`, con imagen a la izquierda y título/primer párrafo en la columna derecha. Los seis títulos siguen dentro de `.m1-tool-copy` y preceden a su primer párrafo. No se modificaron CSS ni JavaScript.
- **Integridad:** no se modificaron textos, referencias de imágenes, atributos `alt`, rutas, cantidad de imágenes ni otros módulos.
- **Validación estructural:** PASS — etiquetas balanceadas; sin cierres huérfanos o anidación incorrecta; seis composiciones de herramienta y doce imágenes dentro de `#m1-herramientas-equipamiento`; los siete encabezados de herramientas y «Preparación logística y materiales» están dentro del panel; el panel cierra antes de `</main>`.
- **Code Review estático:** PASS — el cambio productivo se limita al orden de los cierres `div`; sin cambios de texto, imagen, CSS o JS.
- **Prueba visual en navegador:** no ejecutada; no se declara aprobación visual.
- **Respaldo exacto previo:** blob `a72907ece987fddb554c5a9631ed34d9885ae9d8`.
- **Commits:** auditoría `92c14a558f0472ccf9202c00fd799e5c2101cc9c`; implementación/corrección `2fb80aaa13d7dee0ff1c8f4a71721d8aa24a2b4a`, `17c7186ab259492b83ef9e461dd854b371a3e7b1`.


### MAN-M3-LAYOUT-001 — reubicación de testigos, advertencias e inspección interior

- **Módulo:** 3 — recepción e inspección del vehículo; apartados §3.1.2 y §3.1.7–§3.1.10.
- **Respaldo previo:** `modulos/modulo3.html` blob `9b4ba8334c43db3227c4d6ef84908f3086538668`; `assets/css/style.css` blob `cd02d964869e4720e408be49ee9a74e150219db5`.
- **Acordeones:** el archivo contiene dos botones acordeón, cada uno con su panel hermano y cierres antes del siguiente botón. No se detectaron botones acordeón anidados. Los encabezados dentro de los paneles actuales no repiten literalmente el texto de sus botones; no se retirarán títulos que cumplen una función distinta.
- **§3.1.7:** la imagen `m3_testigos_tablero_compacto.png` y el texto del indicador EPC están fuera del apartado, después de §3.1.8. Deben integrarse al cierre de §3.1.7.
- **§3.1.8:** el aviso actual está integrado en un párrafo. Debe convertirse en una nota de precaución independiente con el texto solicitado por el usuario.
- **§3.1.10:** las cuatro imágenes 16–19 están agrupadas al final en una galería sin asociación directa con cada elemento. Deben integrarse en filas junto a los elementos correspondientes; la imagen 19 debe compartir fila con la lista de herramientas y llanta, debajo de su título. La nota IMPORTANTE debe cerrar la sección después de las imágenes.
- **§3.1.2 — limitación de recursos:** se solicitaron `m3_procedimiento_recepcion_vehiculo1.png` y `m3_procedimiento_recepcion_vehiculo2.png`, pero no existen en el árbol de la rama. El recurso `manual023.png` sí existe y actualmente se utiliza mediante dos recortes SVG (viewBox distintos); también existe `m3_procedimiento_recepcion_vehiculo.webp`. No se sustituirán los recursos faltantes por imágenes diferentes ni se mantendrá una referencia oculta a `manual023.png` como si fueran los PNG solicitados. La sustitución queda pendiente de disponer de los dos PNG separados.
- **Alcance de implementación permitido:** HTML de §3.1.7, §3.1.8 y §3.1.10; CSS específico para las nuevas filas de §3.1.10. §3.1.2 queda pendiente de los recursos requeridos. No cambiar contenido ajeno, lógica JavaScript ni estilos globales.
- **Verificación acordada:** inspección del código modificado y comparación del diff/alcance. No ejecutar pruebas locales ni workflows, por instrucción expresa del usuario.


### MAN-M3-BATTERY-ACCORDION-001 — acordeón y navegación lateral

- **Ubicación:** `modulos/modulo3.html`, §3.2 «Consideraciones de preinstalación».
- **Hallazgo:** «Verificación del sistema de baterías» se presenta como encabezado y contenido continuo, sin control de expansión propio; por ello no se identifica como un tema independiente en la navegación lateral.
- **Acción:** convertir §3.2.1 «Verificación del sistema de baterías» en un botón acordeón con panel hermano. Mantener dentro del panel la explicación, los diagramas de conexión, la fotografía y los subapartados relacionados.
- **Jerarquía:** retirar el número duplicado del encabezado anterior «Identificación del voltaje de operación» y ajustar los dos subapartados de baterías a §3.2.1.1 y §3.2.1.2.
- **Navegación:** el índice lateral obtiene automáticamente los botones `.accordion` del módulo y los presenta como temas seleccionables; el nuevo botón utiliza un identificador estable `m3-verificacion-sistema-baterias`. El índice agrupa este botón debajo del enlace padre «3.2. Consideraciones de preinstalación».
- **Respaldo previo:** `modulos/modulo3.html` blob `3360ce95034bbea3e1d38e01f46518a16dbbf16b`.
- **Alcance:** solo estructura y numeración vinculadas a §3.2.1. No se modifican imágenes, texto técnico ni estilos compartidos.
- **Estado:** implementación registrada; revisión estática posterior a la escritura.


### MAN-M3-PREINSTALL-LAYOUT-002 — numeración y asociación de imágenes en §3.2

- **Módulo:** 3, «Recepción y preparación para la instalación», §3.2 «Consideraciones de preinstalación».
- **Archivos:** `modulos/modulo3.html` y `assets/css/style.css`.
- **Respaldo previo:** HTML blob `45f72d84652ff79e8249a980b49100341c09e779`; CSS blob `b82f4562335d1e271c23b4b05b604606290d0a9f`.
- **Hallazgos:** el apartado de selección del relé estaba numerado 3.2.3 pese a seguir al 3.2.1; las cinco imágenes de verificación de voltaje estaban agrupadas después de la lista y no debajo del elemento correspondiente; la fotografía del relé estaba separada del texto que introduce su selección.
- **Correcciones:** renumerar la selección del relé como 3.2.2; colocar la imagen del tablero bajo el primer elemento; reunir adaptador y toma de corriente bajo el segundo elemento en dos columnas y explicitar en el texto la medición de tensión disponible; colocar las dos imágenes del probador bajo el tercer elemento en dos columnas; ubicar la fotografía del relé a la derecha de su texto.
- **Dependencias:** estilos específicos del módulo 3; no se modifica la navegación ni el comportamiento de acordeones.
- **Alcance:** solo los bloques de §3.2.1.2 y §3.2.2, más sus reglas CSS específicas.
- **Verificación:** revisión estática de estructura, orden, referencias únicas y alcance del diff. No se declara aprobación visual sin render de navegador.



### MAN-M3-SECTION-HIERARCHY-003 — jerarquía de secciones 3.1.14 y 3.2

- **Módulo:** 3, «Recepción y preparación para la instalación».
- **Hallazgos:** §3.1.14 estaba envuelta en un acordeón innecesario; §3.2 no tenía acordeón principal; §3.2.1 estaba dentro de un acordeón propio y sus contenidos se dividían mediante los encabezados 3.2.1.1 y 3.2.1.2.
- **Implementación:** §3.1.14 ahora es un encabezado normal y conserva su contenido. §3.2 ahora es el botón acordeón principal con un panel que contiene la identificación del voltaje, §3.2.1 y §3.2.2. §3.2.1 ahora es un encabezado normal. Se retiraron los encabezados 3.2.1.1 y 3.2.1.2 y se conservaron sus párrafos, lista, imágenes y explicaciones dentro de §3.2.1.
- **Navegación:** se actualizó la condición del índice lateral del módulo 3 para incluir el acordeón §3.2 y enumerar como subtemas los encabezados identificados de su panel, incluida §3.2.1 y §3.2.2. Se conserva el identificador de ancla `m3-verificacion-sistema-baterias`.
- **Archivos modificados:** `modulos/modulo3.html` y `assets/js/navigation.js`. No se modificaron CSS, imágenes ni contenido técnico.
- **Respaldos exactos previos:** HTML blob `da69c959adbcc855efa77ac06be26ed874bd1b20`; JavaScript blob `9dc7f3a9c77db521d045e379ba589cf83c2c9fcb`.
- **Validación estática:** PASS — etiquetas `div` y `button` balanceadas; el botón y panel de §3.2 tienen una asociación única; §3.1.14 y §3.2.1 no tienen botones acordeón; no quedan encabezados numerados 3.2.1.1 ni 3.2.1.2; el índice reconoce §3.2 y sus subtemas; se retiró también la agrupación heredada del antiguo botón §3.2.1.
- **Code Review estático:** PASS — los cambios se limitan a la jerarquía HTML y a la regla del índice lateral relacionada con el nuevo acordeón.
- **Prueba visual en navegador:** no ejecutada; no se declara aprobación visual.
- **Commits:** auditoría inicial `c25f39d519f0173264d4cd7005537f2bb3cfc90b`; HTML `f0efdcf214e31c34933fea811d09532427ba3181`; navegación `cd9e83b750381dd6a40870f0913f89a0bf121e01`; limpieza de navegación `c533b12a515d9a5fc055d95991f5d558b8ea796b`.




### MAN-M3-MAIN-SECTIONS-004 — reorganización secuencial de secciones principales

- **Alcance:** módulo 3, desde la documentación de recepción hasta las consideraciones de preinstalación.
- **Hallazgo:** los apartados 3.1.2 a 3.1.13 estaban numerados como subtemas de 3.1 aunque representan bloques principales; algunos contenidos carecían de acordeón principal y la navegación filtraba los acordeones internos mediante reglas especiales.
- **Estructura implementada:** 3.1 Formularios de recepción; 3.2 Recepción del vehículo (3.2.1 aproximación, 3.2.2 identificación y 3.2.3 área de trabajo); 3.3 Protocolo de inspección vehicular (3.3.1 inspección visual, 3.3.2 encendido, 3.3.3 testigos, 3.3.4 funciones eléctricas, 3.3.5 aspectos y funcionalidades, 3.3.6 inspección interior, 3.3.7 inspección exterior y 3.3.8 comunicación de resultados); 3.4 Inicio del procedimiento de instalación (3.4.1 registro de la Orden de Trabajo); 3.5 Consideraciones de preinstalación (3.5.1 baterías y 3.5.2 selección del relé).
- **Regla aplicada:** solo los encabezados principales 3.1 a 3.5 son botones acordeón. Los subtemas son encabezados normales con numeración jerárquica secuencial.
- **Navegación:** el índice lateral reconoce todos los acordeones principales del módulo 3 y muestra únicamente los encabezados de cada panel como subtemas. Se eliminó el filtro que ocultaba los nuevos acordeones y se retiró una variable que dejó de ser necesaria.
- **Referencias internas:** se actualizó la referencia de §3.1.6 a §3.3.1.
- **Archivos modificados:** `modulos/modulo3.html` y `assets/js/navigation.js`. Se conservaron los identificadores de ancla preexistentes y el contenido técnico, imágenes, listas y advertencias.
- **Respaldos exactos previos:** HTML blob `facd90de2e9d6e57a6b9c99375bf8140dc71478c`; JS blob `1879d7869682af8d989505a90178047359733a2e`.
- **Validación estática:** balance de etiquetas, paneles y botones; asociación única de cada botón con su panel; numeración principal y secundaria; ausencia de numeración antigua en títulos y referencias; revisión de la lógica del índice lateral.
- **Prueba visual en navegador:** pendiente; no se declara aprobación visual.
- **Commits de implementación:** auditoría inicial `d19e4e38282daecfeebbd26b5a1b5a3fb230c3e8`; HTML `2a9a1bed75f902314887340b5972a5b7147411c7`; navegación `a5d566fa2a7027f8d8b920454ae4e6d9447ac09b`; corrección de contenedores `9cc5471497639883de6e00c2cdabb8eb9ef48adf`; balance y numeración secundaria `23641a0f8097c46d3a0ca5887893f78ad6780b36`; referencia cruzada `9651c77fd4555128c039d21b85f82e0854c463ab`; limpieza de navegación `2e56a6accfa0b88d291dbaafc5d2583e23b9e19e`.



### MAN-M3-OT-POSITION-005 — reubicación del registro de la Orden de Trabajo

- Hallazgo: §3.4.1 «Registro de la Orden de Trabajo» estaba ubicado dentro de «Inicio del procedimiento de instalación», aunque su función corresponde al protocolo de inspección y recepción, junto a la comunicación con el cliente.
- Ubicación: después de §3.3.7 «Inspección física del exterior del vehículo» y antes de «Comunicación de resultados al cliente».
- Revisión: la comunicación ya contenía la solicitud de un número telefónico y la firma del cliente. Se precisó la redacción para indicar expresamente que el técnico debe solicitarlos.
- Alcance: trasladar el contenido existente a §3.3.8 y renumerar la comunicación como §3.3.9. Se conserva el identificador m3-registro-orden-trabajo.
- Respaldo previo: modulos/modulo3.html, blob facd90de2e9d6e57a6b9c99375bf8140dc71478c. No se modifica main.
- Validación: numeración, ubicación, unicidad del identificador y balance de etiquetas; inspección visual en navegador pendiente.


### MAN-M4-M5-ORDER-SECURITY-001 — auditoría inicial de reorganización de seguridad y arnés (2026-12-10)

- **Rama y punto de partida:** `redesign/manual-ux-2026-11-30`, HEAD observado `01c8146d353bff4e96edb3ed0b704d13ecb5774f`. La rama protegida `main` no se modifica.
- **Alcance solicitado:** concentrar en el módulo 4 las medidas de orden, higiene, protección, seguridad y precaución que hoy están repartidas entre los módulos 4 y 5; trasladar el bloque completo «Arnés y conexiones» al módulo 5; reubicar «Identificación de cables especiales y circuitos sensibles» después del contenido de higiene y seguridad; eliminar el bloque «Identificación del voltaje y selección del relé» del módulo 4.
- **Estado observado en `modulos/modulo4.html`:** cuatro acordeones principales (4.1 Ensamble del arnés, 4.2 Técnicas de empalme y encintado, 4.3 Uso de terminales remachables y 4.4 Estándares de calidad y protocolo de entrega). Dentro del primer panel aparece un único bloque «Identificación del voltaje y selección del relé», seguido por «Identificación de cables especiales y circuitos sensibles» y «Higiene y limpieza durante y después de la instalación». El orden actual de los dos últimos apartados no corresponde a la secuencia solicitada.
- **Estado observado en `modulos/modulo5.html`:** tres acordeones: 5.1 Medidas de Seguridad Personal y Vehicular (espacio de trabajo, información del vehículo, guantes/gabacha y vestimenta); 5.2 Prevención de Accidentes (estado de herramientas y precauciones con batería, módulos y circuitos SRS); 5.3 Prevención de Cortocircuito y Manejo de Herramientas (aislamiento de herramientas, técnicas de uso, protección de superficies, criterios para suspender la intervención e identificación de coaxial/fibra óptica/cables comunes). Estos contenidos pertenecen al nuevo primer bloque del módulo 4.
- **Dependencia de navegación:** `assets/js/navigation.js` genera automáticamente los enlaces de los acordeones, pero actualmente solo construye listas de subtemas anidados para el módulo 3. Para cumplir la solicitud, deberá reconocer encabezados identificados dentro de los paneles de los módulos 4 y 5, sin convertirlos en acordeones.
- **Recursos gráficos:** existen `assets/images/m4_higiene_orden1.png`, `m4_higiene_orden2.png`, `m4_higiene_orden3.png` y `m4_higiene_orden4.png`. Su asignación individual al texto queda pendiente de inspección visual; no se debe inferir el contenido de cada imagen por el nombre del archivo.
- **Fuente consultada:** `documentos/fuentes/manual/manual.html`, apartado 4.4 de la página 37, confirma las normas de manos limpias, guantes, protectores para asientos/alfombras/paneles, organización de herramientas, cuidado de piezas y limpieza final. Los documentos Word `Manual Borrador_parte IV.docx` y `Manual Borrador_parte V.docx` existen en el repositorio, pero el conector GitHub no pudo decodificarlos como texto UTF-8; queda pendiente cotejar su contenido completo antes de cerrar la migración.
- **Normativa consultada:** `NORMAS_DESARROLLO.md`, `Norma_contextual_contenido.md`, `Regla_visual_imagenes_referencia.md`, `Norma_editorial_pies_imagen.md` y `README.txt`. Se intentó localizar `documentos/gestion/Normas_repositorio.md` en la rama de trabajo y en `main`, sin encontrarlo.
- **Respaldos exactos creados antes de implementar:** `documentos/gestion/respaldos/MAN-M4-M5-2026-12-10/modulo4.html.bak` (original blob `e78be8458b41546e161f0084e4161e48cfc994aa`); `modulo5.html.bak` (original blob `0e0eb5ecce0d9e8d88d4e6c0f21a0726e5192dc4`); `navigation.js.bak` (original blob `4402fb4039f3fb11c6865c51e1435df44440004f`).
- **Plan delimitado:** (1) consolidar las medidas de seguridad y orden en el acordeón principal 4.1; (2) situar higiene/limpieza antes de la identificación de cables especiales; (3) mover el contenido de arnés, empalmes, terminales y calidad/entrega del módulo 4 al módulo 5, conservando imágenes, advertencias, listas, formularios y referencias; (4) renumerar jerárquicamente los encabezados principales y secundarios; (5) ampliar el índice lateral para enumerar los subtemas 4.x y 5.x; (6) cotejar la fuente, verificar el diff y registrar el cierre.
- **Estado:** auditoría inicial registrada. No se ha iniciado la migración de contenido. La asociación visual de las cuatro imágenes y el cotejo íntegro de los Word fuente siguen pendientes.
