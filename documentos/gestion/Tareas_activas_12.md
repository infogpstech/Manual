# MAN-UX110–MAN-UX117 — revisión editorial, imágenes y navegación

**Rama:** `redesign/manual-ux-2026-11-30`  
**Fecha de registro:** 2026-12-03  
**Estado global:** REGISTRADAS; auditoría inicial en curso. No se declara ninguna implementación ni cierre.

## MAN-UX110 — proporción y ubicación de imágenes
- **Fase:** UX / fidelidad editorial y medios.
- **Prioridad:** P0.
- **Requisito inicial:** revisar las imágenes de todos los módulos porque varias aparecen desproporcionadas, demasiado grandes o pequeñas, fuera de contexto o alejadas del párrafo que explican.
- **Requisitos derivados:** inventariar cada imagen con módulo, sección, párrafo/paso asociado, dimensiones intrínsecas, dimensiones renderizadas, proporción, función (icono/foto/diagrama/infografía/formulario) y decisión editorial; inspeccionar visualmente infografías; ajustar tamaño sin deformar ni recortar información; evitar que la regla global de altura de 260 px se aplique a recursos que requieren dimensiones propias; mantener responsive.
- **Referencia obligatoria:** `m3_procedimiento_recepcion_vehiculo.webp` define la dimensión visual de referencia para la imagen de orden de instalación y el formulario de trabajo. Confirmar su tamaño renderizado real antes de fijar el valor común.
- **Criterios de aceptación:** cada medio informativo es legible, mantiene proporción y queda asociado al texto correcto; no hay imágenes decorativas sobredimensionadas ni infografías ilegibles; 360/390/768/1366 px sin overflow ni medios rotos; capturas visuales por módulo.
- **Archivos candidatos:** `modulos/modulo1.html`–`modulo10.html`, `assets/css/style.css`, `assets/js/image-layout.js` y recursos referenciados en `assets/images/`.

## MAN-UX111 — imágenes dentro de procedimientos paso a paso
- **Fase:** UX / secuencias de procedimiento.
- **Prioridad:** P0.
- **Requisito inicial:** insertar cada imagen junto al paso que ilustra, siguiendo el orden narrativo; prioridad inicial al procedimiento de preparación/encendido de M3.
- **Requisitos derivados:** las imágenes de freno de estacionamiento, selector, transmisión manual, llave/posiciones START, pedal y botón Start/Stop deben acompañar al paso exacto; mantener una escala visual uniforme entre pasos relacionados; revisar otros procedimientos de M1–M10; identificar infografías compuestas y evaluar recortes independientes solo cuando los paneles puedan separarse sin pérdida de contexto, etiquetas o advertencias. Si no es seguro dividir, conservar el flujo completo junto al texto que lo explica.
- **Criterios de aceptación:** orden imagen→paso inequívoco; escala consistente dentro de cada secuencia; el lector puede asociar cada medio con la acción correspondiente; versión móvil legible; no alterar instrucciones de seguridad ni procedimientos técnicos.

## MAN-UX112 — iconos PNG transparentes Lock/Unlock
- **Fase:** UX / tratamiento de recursos transparentes.
- **Prioridad:** P1.
- **Requisito inicial:** eliminar el fondo oscuro aplicado por CSS a los PNG transparentes `m7_sleep_mode_locks.png` y `m7_sleep_mode_unlocks.png`, ya que impide distinguir correctamente el pictograma.
- **Auditoría inicial:** `.remote-control-icon` y `.img-container img.remote-control-icon` definen `background:#3f454b`, padding y radio de borde.
- **Criterios de aceptación:** transparencia real conservada; sin fondo, relleno ni marco añadidos; pictograma negro claramente visible sobre la superficie del manual; tamaño compacto uniforme y contraste comprobado en M3/M7 y en todas sus referencias; no alterar los archivos PNG.

## MAN-UX113 — navegación anterior/siguiente
- **Fase:** UX / navegación entre módulos.
- **Prioridad:** P1.
- **Requisito inicial:** incorporar controles al final del contenido de cada módulo para pasar al anterior o siguiente sin regresar al índice.
- **Requisitos derivados:** navegación secuencial M1↔M10, enlaces correctos y accesibles; controles dentro del contenido del módulo, próximos al pie; estilo coherente con el manual; etiquetas cortas «Anterior» y «Siguiente»; el enlace existente debe decir únicamente «Volver al inicio». No incluir «módulo» ni explicar la estructura interna de la página en los labels.
- **Decisión pendiente de diseño:** definir el comportamiento de los extremos M1/M10 (ocultar el control no aplicable o dirigirlo al índice) sin enlaces circulares inesperados.
- **Criterios de aceptación:** diez rutas verificadas; orden correcto; teclado/lector de pantalla; responsive; no interfiere con acordeones ni anclas; textos visibles breves.

## MAN-UX114 — economía del lenguaje en títulos
- **Fase:** UX / edición y jerarquía.
- **Prioridad:** P1.
- **Requisito inicial:** acortar títulos redundantes o excesivamente técnicos, sin reducir el contenido explicativo.
- **Ejemplos:** «Flujo de Trabajo Profesional» → evaluar «Flujo de trabajo»; «Volver al inicio del módulo» → «Volver al inicio». «Ciclo de trabajo» puede utilizarse cuando describa realmente un ciclo.
- **Requisitos derivados:** revisar H1–H4, títulos de tablas, tarjetas y etiquetas TOC; conservar términos técnicos necesarios dentro del contenido y no eliminar numeración normativa si es requerida para trazabilidad.
- **Criterios de aceptación:** títulos breves, claros y consistentes; texto explicativo íntegro; enlaces/IDs/TOC conservados o actualizados sin romper deep links.

## MAN-UX115 — paridad de contenido Word → manual digital
- **Fase:** contenido / trazabilidad documental.
- **Prioridad:** P0.
- **Requisito inicial:** verificar que el contenido pertinente que permanece en los siete documentos Word fuente haya sido trasladado al manual digital.
- **Fuentes:** `documentos/fuentes/Manual Borrador_parte I.docx` a `Manual Borrador_parte VII.docx`; cotejar con M1–M10 y con el PDF compilado cuando corresponda.
- **Requisitos derivados:** comparación sección por sección; detectar párrafos, listas, tablas, notas, advertencias, títulos y figuras omitidos; distinguir contenido vigente de duplicado, obsoleto, inseguro, específico de modelo o no autorizado; registrar equivalencia fuente→módulo/sección y decisión; no copiar en bloque ni reintroducir instrucciones OEM no validadas.
- **Criterios de aceptación:** matriz de trazabilidad completa; todo contenido fuente con decisión explícita (trasladado, ya cubierto, duplicado, obsoleto, bloqueado por seguridad/derechos o pendiente); las omisiones justificadas quedan documentadas. No modificar los DOCX originales.

## MAN-UX116 — testigo EPC y referencia BMW
- **Fase:** contenido técnico / fidelidad de testigos.
- **Prioridad:** P1.
- **Requisito inicial:** reducir el EPC que actualmente aparece sobredimensionado en M3 y revisar su explicación; evaluar la mención de testigos en vehículos BMW junto al Check Engine.
- **Auditoría inicial:** `EPC_CHECK.png` se muestra en un contenedor genérico y hereda la altura global de imagen editorial; el recurso es una lámina horizontal de 1280×520, no un icono de tablero con proporción cuadrada.
- **Requisito técnico de validación:** no atribuir EPC a BMW ni presentarlo como equivalente al testigo de avería del motor sin comprobar manuales OEM/modelos concretos. Verificar si la referencia correcta para BMW es EML u otro aviso específico y distinguirlo de EPC/Check Engine. Registrar fuentes y alcance por modelo/año antes de editar el contenido.
- **Criterios de aceptación:** EPC de tamaño visual comparable con los demás testigos; contexto y pie explicativo correctos; cualquier nota BMW respaldada por fuente OEM y terminología exacta.

## MAN-UX117 — composición editorial de texto e imágenes
- **Fase:** UX / legibilidad editorial.
- **Prioridad:** P1.
- **Requisito inicial:** mejorar la relación espacial entre párrafos e imágenes. Las imágenes contextuales deben poder ubicarse a izquierda o derecha con el texto rodeándolas; en móvil se adaptarán a su propio espacio cuando el ancho lo requiera. Las imágenes cuadradas no tienen que ocupar siempre una fila completa.
- **Requisitos derivados:** mantener títulos alineados a la izquierda y párrafos justificados; evitar ríos de espacio en líneas justificadas mediante una estrategia tipográfica responsive en español; usar floats/figuras solo cuando el párrafo sea suficiente y el contexto inmediato sea inequívoco; limpiar el flujo alrededor de figuras; no separar imágenes de advertencias o pasos.
- **Criterios de aceptación:** lectura fluida en móvil/tablet/escritorio; proporciones correctas; sin texto comprimido ni huecos excesivos; captions asociadas; sin superposiciones ni overflow.

## Dependencias y orden de ejecución
1. MAN-UX110 + MAN-UX111 + MAN-UX117: inventario visual, clasificación por contexto y corrección por lotes.
2. MAN-UX112: tratamiento CSS de PNG transparentes, independiente y de alcance reducido.
3. MAN-UX116: validación técnica de EPC/BMW antes de cualquier afirmación.
4. MAN-UX113 + MAN-UX114: navegación y microcopy, con regresión de rutas/TOC.
5. MAN-UX115: comparación completa de las siete fuentes Word con el contenido digital; integrar solo diferencias aprobadas.
6. Ejecutar QA visual/funcional, comparación con respaldos, Code Review y checkpoint tras cada commit.

## Restricciones
- Solo rama `redesign/manual-ux-2026-11-30`; no modificar `main`.
- No alterar las normas ni los DOCX fuente.
- Cada modificación requiere auditoría, respaldo exacto, comparación, Code Review y pruebas.
- La búsqueda externa no está disponible mediante las herramientas de esta sesión; cualquier afirmación que requiera fuente OEM se mantiene como pendiente y no se inventa evidencia.


### MAN-UX110/111 — primera implementación M3 (2026-12-03)
- Estado: EN CURSO; alcance inicial limitado a preparación del vehículo y procedimiento de encendido de M3.
- Las imágenes se integran dentro del `li` que describe cada acción; se establece secuencia: freno de estacionamiento → posición de transmisión (automática/manual) → llave/START y posiciones → pedal/botón Smart Key → registro de testigos.
- Se sustituyen las figuras sueltas por una composición de paso con texto y medios relacionados; CSS responsive mantiene el texto junto a imágenes compactas también en móvil.
- Orden de trabajo y procedimiento de recepción comparten max-width 680px y max-height 900px.
- EPC recibe clase específica y escala máxima 112×46px. No se añade referencia BMW hasta validar nomenclatura con documentación OEM.
- QA Chromium se amplía para comprobar número/orden de pasos, imágenes cargadas, límites de tamaño EPC y max-width común de las dos infografías.
- Pendiente: ejecución del workflow, inspección de capturas 390/1366, Code Review y aplicar la estrategia a otros procedimientos M1–M10.


### MAN-UX112 — implementación CSS (2026-12-03)
- Estado: IMPLEMENTACIÓN REALIZADA; QA Chromium pendiente.
- Se elimina el fondo oscuro, padding y radio de borde de las reglas base y override de `.remote-control-icon`; se conserva tamaño máximo de 24 px y alineación inline.
- Se amplía el harness visual para comprobar dimensiones, fondo transparente, padding cero y ausencia de marco en todas las referencias M1–M10.
- Los PNG fuente no se modifican. Pendiente confirmar contraste y lectura visual en capturas reales de M3/M7.


### MAN-UX110/111 — ajuste de límites y QA (2026-12-03)
- Se corrige la segunda regla de `.img-formato-orden-trabajo` para que ambos medios de recepción usen límites iguales: max-width 680px y max-height 900px.
- El harness compara ahora ambos valores calculados, no solo max-width.
- Pendiente QA Chromium del commit actualizado.


### MAN-UX113 — implementación de navegación (2026-12-03)
- Estado: IMPLEMENTACIÓN REALIZADA; QA Chromium pendiente.
- `navigation.js` inserta al final de `main` una barra común con «Anterior», «Volver al inicio» y «Siguiente». Se eliminan los controles de retorno antiguos para evitar duplicados y ubicaciones dentro de acordeones.
- M1 no muestra «Anterior» y M10 no muestra «Siguiente»; no se crean rutas circulares en los extremos.
- Se añade estilo compacto y responsive en CSS centralizado.
- El harness verifica ubicación, labels, hrefs, extremos M1/M10 y navegación real M5→M6→M5.


### MAN-UX110/111 — corrección tras QA visual (2026-12-03)
- Run 47021246910: 63 ejecuciones; 3 fallos, todos localizados en M3.
- Causa 1: EPC, por su tamaño especial, no estaba excluido de la regla general de 260px del harness; se añade la excepción explícita.
- Causa 2: la media query móvil dejaba el procedimiento con max-width 100% y el formulario con 680px; se crea una regla final compartida que aplica los mismos límites a ambos, incluyendo el estado móvil.
- Las capturas mostraron las imágenes de paso correctamente integradas junto a su texto; queda pendiente repetir la matriz para confirmar.


### MAN-UX112 — CIERRE (2026-12-03)
- Run 47021804830: QA visual 63/63 PASS; 0 imágenes rotas, 0 overflow y 0 discrepancias de tamaño; estilos de Lock/Unlock validados transparentes, padding 0 y radio 0.
- M3/M7 quedan visualmente sin fondo oscuro CSS añadido. PNG originales conservados.
- Estado: COMPLETADA.

### MAN-UX113 — CIERRE (2026-12-03)
- Run 47021804830: navegación y teclado 105/105 PASS; M1–M10 con labels/hrefs correctos; M5→M6→M5 verificado; 0 excepciones JS.
- QA visual 63/63 PASS; axe-core 22 escaneos, 0 violaciones confirmadas; Pages build/deploy SUCCESS.
- Estado: COMPLETADA. En M1 no se muestra Anterior y en M10 no se muestra Siguiente.

### MAN-UX114/117 — primera mejora tipográfica (2026-12-03)
- M3: «Flujo de Trabajo Profesional» pasa a «Flujo de trabajo»; se acortan títulos redundantes de inspección sin modificar IDs ni el contenido.
- Se fuerza alineación izquierda en H1–H4 de los módulos; los párrafos conservan justificación e incorporan guionado automático/interword para reducir espacios excesivos.
- Las imágenes de los pasos aumentan a 120–130px de ancho disponible en móvil y 100px de alto, manteniendo el texto junto a ellas.
- QA se amplía para validar alineación de títulos, justificación y guionado en M1–M10.
- Estado: EN CURSO; pendiente workflow y revisión visual de las nuevas capturas.


### MAN-UX112 — CIERRE (2026-12-03)
- Run 47021804830: QA visual 63/63 PASS; estilos Lock/Unlock transparentes, padding 0 y radio 0; 0 imágenes rotas/overflow/discrepancias.
- PNG originales conservados. Estado: COMPLETADA.

### MAN-UX113 — CIERRE (2026-12-03)
- Run 47021804830: navegación/teclado 105/105 PASS; M1–M10 con labels/hrefs correctos; M5→M6→M5 PASS; 0 excepciones JS.
- axe-core: 22 escaneos, 0 violaciones confirmadas; Pages build/deploy SUCCESS.
- Estado: COMPLETADA.

### MAN-UX114/117 — segunda ronda editorial (2026-12-03)
- Se acortan títulos redundantes de M4/M7/M8/M9 manteniendo IDs, numeración y contenido técnico.
- Texto de tarjetas de pasos/flujo en M3/M8/M9 se alinea a la izquierda para evitar huecos excesivos; párrafos extensos continúan justificados con guionado automático.
- M3 títulos ya simplificados; se mantiene la explicación completa en el cuerpo.
- Estado: EN CURSO; pendiente QA del commit 23d1ce4 y revisión visual de todas las secciones.


### MAN-UX114/117 — avance verificado (2026-12-03)
- Commit de producto `23d1ce44c1f85d150c787a923952b2a81f7bc419`.
- Run 47023437636 SUCCESS: responsive 63/63 PASS; navegación/teclado 105/105 PASS; axe-core 22 escaneos, 0 violaciones confirmadas.
- Pages build/deploy SUCCESS en run 47023560829 (commit descendiente 1c653366, incluye el código 23d1ce4).
- Captura M9/390 inspeccionada: título «Evaluación previa» y tarjetas de pasos con texto alineado a la izquierda; se conserva la justificación en párrafos largos. M3/390 inspeccionada con imágenes integradas por paso.
- Estado: EN CURSO; falta revisión global de imágenes y títulos restantes.

### MAN-UX115 — herramienta de auditoría Word→HTML
- Se añade `scripts/auditar_paridad_word_html.py`, que compara los bloques extraídos de las siete fuentes DOCX con M1–M10 y genera TSV/Markdown con coincidencias candidatas.
- El algoritmo no declara omisiones automáticamente; los candidatos deben revisarse manualmente y no autoriza importar contenido técnico inseguro, obsoleto, específico de modelo o sin derechos.
- Primera ejecución run 47023860214 falló antes del nuevo paso por un guard existente en `integrar_infografia_m3.py` («diff CSS fuera de la regla image17»), ajeno al comparador.
- Se añade modo `[parity-only]` al workflow para omitir integradores de imágenes y ejecutar solo extracción/auditoría. Run 47024196537 en curso.


### MAN-UX115 — corrección de ejecución parity-only (2026-12-03)
- El comparador generó el TSV, pero la creación del resumen falló al concatenar el índice entero del bloque con texto. Se convierte explícitamente a cadena.
- Se refuerza la condición parity-only mediante el marcador en el mensaje del commit para omitir integradores visuales ajenos a la auditoría documental.
- Run 47030790947 confirmó extracción completa (549 filas, 0 errores) y falló antes de la auditoría por ejecutar un integrador M3 no relacionado.
- Run 47031072302 está en ejecución con el marcador parity-only; pendiente confirmar generación TSV/Markdown y artefacto.
- No se importa texto automáticamente. Los candidatos requieren cotejo humano y validación técnica/editorial.


### MAN-UX115 — auditoría de paridad generada (2026-12-03)
- Run 47031072302 SUCCESS. Extracción, mapeo de 260 referencias, inventario de medios, comparador y carga de artefacto completados.
- Se compararon 1,649 bloques de las siete fuentes DOCX con M1–M10. Artefacto 15683977547 (fuentes-extraidas); informes word_html_parity.tsv y word_html_parity.md.
- Resultados: Parte I 11 exactos / 67 probables / 56 paráfrasis / 73 posibles omisiones; II 4/50/48/28; III 20/36/40/57; IV 20/19/32/26; V 0/13/31/81; VI 0/15/37/69; VII 24/127/220/445.
- Los estados son heurísticos, no veredictos: incluyen índices, encabezados, duplicados, dedicatorias y contenido no aplicable. No importar en bloque.
- Próxima revisión manual prioritaria: identificar contenido técnico y operativo realmente ausente, separar material obsoleto/específico de modelo/inseguro y revisar el contexto de imágenes de cada bloque antes de aprobar su incorporación.
- Estado MAN-UX115: AUDITORÍA AUTOMÁTICA COMPLETADA; REVISIÓN HUMANA PENDIENTE.


### MAN-UX115 — revisión humana de paridad documental (2026-12-02)
- Estado: EN CURSO. La auditoría automática terminó en run 47031072302 (artefacto 15683977547); el total correcto es 79 exactos, 327 probables, 464 paráfrasis por revisar y 779 posibles omisiones heurísticas.
- Se descargó y examinó el artefacto con los 1,649 bloques y los textos extraídos. Revisión contextual inicial de Partes III (153 bloques), VI (121) y VII (816), contrastadas con M2/M3/M4/M7/M10.
- Hallazgos iniciales: M3 ya contiene inspección, preparación y voltaje; requiere revisar el uso del brillo del probador para inferir voltaje, la recomendación general de no desconectar batería y la terminología serie/paralelo. M7 ya contiene relé de cinco pines y advertencia de no intervenir sistemas críticos; no importar listas de modelos ni métodos de corte sin evidencia OEM. M2 ya contiene descripción prudente del micrófono y terminales; bloquear instrucciones de ocultamiento y secreto del micrófono por riesgo de captación encubierta y falta de aviso/consentimiento verificable.
- Totales de candidatos por revisar en estas tres partes: Parte III 97; Parte VI 106; Parte VII 665 (868 en total). La etiqueta automática no equivale a omisión real.
- Evidencia: `documentos/gestion/Auditoria_MAN-UX115_Revision_Humana_2026-12-02.md`; plan: `documentos/gestion/Plan_revision_MAN-UX115.md`.
- Limitación: no se dispuso de fuentes OEM/web externas verificables en esta sesión; pinouts, compatibilidad, valores y procedimientos quedan pendientes de ficha oficial/modelo/revisión exactos. No se modificó código productivo.
- Próximo paso: completar la clasificación manual de Parte III, registrar los bloques/decisiones y solo después preparar cambios seguros y respaldados.


### MAN-UX115 — Parte III: corrección de precisión eléctrica (2026-12-02)
- Archivo: `modulos/modulo3.html`. Respaldo exacto previo: blob SHA `19502593825e9f8c19fb80f87420b222a3d66760`.
- Se corrigen tres párrafos del bloque de identificación de voltaje: relación tensión/capacidad en baterías serie/paralelo; descripción del indicador de voltaje del tablero y toma de encendedor; eliminación del uso del brillo del probador de línea como estimador de tensión.
- Criterio: medición con multímetro correctamente configurado y consulta de especificaciones del vehículo. No se modifican pinouts, cableado, relés ni procedimientos de corte.
- Diff previsto: 3 reemplazos textuales acotados en el bloque de voltaje; sin cambios de estructura, IDs, enlaces, CSS, JS ni imágenes.
- Code Review estático y QA de Chromium pendientes de ejecutar tras el commit.


### MAN-UX115 — cierre del triage contextual de Parte III y QA (2026-12-02)
- Se mapearon los 97 candidatos de Parte III por rangos contra M3/M4/M6/M7. Los bloques sobre inspección interior/exterior, higiene, desmontaje, cableado y relés ya tienen cobertura temática suficiente; no se importan por duplicado.
- No se importan recomendaciones de lubricar clips, usar destornilladores metálicos para hacer palanca, mantener siempre conectada la batería, calibres/ubicaciones de corte no validados ni el esquema L200 2025.
- La Parte VI se continuará con la incorporación de un criterio general que separe aptitud para ubicación GPS de aptitud para bloqueo remoto, sin listas de modelos ni instrucciones de corte.
- QA del commit aaa5f078: run 47033029606 SUCCESS; navegación 105/105; responsive 63/63 ejecuciones sin incidencias; axe-core 0 violaciones y 0 críticas, pero informe REVIEW por iframes M7 y contraste incompleto M10.
- No se localizó una lista Beta independiente en el árbol del repositorio; se registra la carencia.
- Próximo: incorporar el criterio general seguro en M7, respaldar el HTML y ejecutar de nuevo el workflow completo. Después continuar con la revisión de Parte VI y Parte VII, manteniendo bloqueados los contenidos no verificados o que promuevan captación encubierta.


### MAN-UX115 — Parte VI: criterio seguro de bloqueo remoto (2026-12-02)
- Archivo: `modulos/modulo7.html`. Respaldo exacto previo: blob SHA `869f4245a8d39b591108abcb9d1eeb5286cc3142`.
- Se amplía la advertencia técnica existente con dos criterios: la aptitud para instalar ubicación GPS es independiente de la aptitud para bloqueo remoto; no se improvisa un corte sin método documentado y validado para marca/modelo/año/configuración exactos. Además, no se debe activar una orden que interrumpa el motor con el vehículo en movimiento; la inmovilización queda limitada a condiciones seguras validadas y con vehículo detenido.
- No se incorpora la lista de modelos de la fuente, ni métodos de corte de CDI/bobina de alta, pinouts nuevos o esquemas de cableado.
- Code Review y QA Chromium del commit pendientes.


### MAN-UX115 — M7: corrección del procedimiento Sleep Mode (2026-12-02)
- Archivo: `modulos/modulo7.html`. Respaldo exacto previo: blob SHA `9e6491d303dc98e2e80ad0079f0327fe2fd66a90`.
- Se elimina la retirada/desconexión genérica de sensores de puerta y la manipulación del pestillo con destornillador para simular cierre. Se exige procedimiento de servicio OEM si una puerta debe permanecer abierta.
- El cierre remoto solo se usa si lo exige el procedimiento del fabricante, tras confirmar que no hay personas dentro y que el técnico conserva salida segura.
- Se sustituye el intervalo fijo de 3–5 minutos por el tiempo de reposo indicado por el fabricante y se elimina la afirmación universal sobre qué módulos permanecen activos.
- Code Review y QA Chromium pendientes.


### MAN-UX115 — Parte VII: requisito de privacidad para micrófono (2026-12-02)
- Archivo: `modulos/modulo2.html`. Respaldo exacto previo: blob SHA `e7a45ecd639fc13c6a1eb9ee2d6b1ded6a0f95aa`.
- Se añade un requisito explícito de autorización, información y consentimiento/base legal según normativa y procedimiento interno; se aclara que la solicitud del cliente no sustituye los requisitos aplicables a las personas captadas; se prohíbe la instalación/configuración para captación encubierta y se limita el acceso a usuarios autorizados.
- No se añaden instrucciones de ocultamiento, ubicación secreta, grabación ni nuevos pinouts/compatibilidades.
- Code Review y QA Chromium pendientes.


### MAN-UX115 — apartado de parlante y continuidad de tareas (2026-12-02)
- Se añade el apartado 2.3.4 «Servicio de parlante» en M2, sin asignaciones de pines/colores; requiere ficha oficial de modelo/revisión, arnés correcto, protección y prueba autorizada.
- Respaldo exacto previo: blob SHA `14cfb9d59ec27d2fe8bbc65faa2a7b275f9ce3a9`.
- Se crea `Tareas_activas_13.md` para continuar el registro, ya que `Tareas_activas_12.md` supera 10,000 caracteres.
