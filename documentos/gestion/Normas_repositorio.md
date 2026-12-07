# Normas de desarrollo del repositorio

## Ciclo obligatorio
1. Registrar la tarea en `documentacion/Tareas_activas.md` (crear archivo si falta), conservando requisitos y detalle.
2. Investigar soluciones similares, herramientas, plataformas, funciones, requisitos técnicos, opiniones, incidencias y sugerencias. Documentar fuente y fecha; distinguir evidencia de hipótesis. Si la consulta externa no está disponible, registrar la limitación y no inventar fuentes.
3. Traducir hallazgos a requisitos técnicos verificables.
4. Actualizar la tarea con requisitos iniciales y derivados.
5. Auditar los archivos antes de editar; comprobar cumplimiento, ausencia, implementación parcial, dependencias y riesgos.
6. Registrar auditoría y hallazgos.
7. Diseñar y documentar un plan por fase en `documentacion/Plan_implementacion_Px.md`.
8. Respaldar archivos de trabajo antes de cambios; no versionar copias temporales.
9. Registrar checkpoint de inicio (sesión, checkpoint, fase y tarea) y commit documental equivalente.
10. Implementar cambios controlados.
11. Comparar contra respaldos para detectar regresiones y cambios fuera del alcance.
12. CodeReview: sintaxis, lógica, dependencias, código duplicado, funciones huérfanas, errores y condiciones de carrera. Corregir y repetir hasta aprobar.
13. Pruebas locales con GitHub Actions, CLI, Node u otros medios adecuados. Los bloqueos deben resolverse cambiando método, no debilitando calidad.
14. Registrar cambios y resultados en `CHANGESLOGS.md`.
15. Eliminar respaldos temporales.
16. Checkpoint final con IDs, fase, tarea, estado, pendientes y próxima tarea; commit equivalente.
17. Continuar con la siguiente tarea/fase automáticamente, cuando el alcance y el acceso permitan hacerlo sin comprometer calidad.

## Beta y bloqueos
- Las verificaciones que requieren desplegar servicios de Apps Script se realizarán en beta y no mantendrán por sí solas una tarea abierta.
- Bloqueos de pruebas locales o GitHub Actions no detienen el ciclo: diagnosticar, usar alternativa, corregir y probar de nuevo.
- Resolver bloqueos de escritura/comunicación con GitHub mediante estrategias compatibles con permisos; no simular acciones exitosas.

## CSS, UX y visual
- CSS en archivos dedicados y centralizados; no duplicar bloques o reglas de un mismo elemento.
- Botones compactos, consistentes, con nombres cortos y claros; evitar labels descriptivos extensos.
- Sombras, si se usan, únicamente grises discretos. Paleta sobria, contraste suficiente y animaciones coherentes/no intrusivas.
- Evitar espacios innecesarios en tarjetas, divs, botones, imágenes y textos. Texto del manual justificado.
- Imágenes fieles a su fuente, tamaño y ubicación; responsive y sin bloquear la lectura en móvil.
- Navegación diferenciada para escritorio y móvil, enlaces internos funcionales y títulos que identifiquen el tema.
- Logo Tracklink de tamaño consistente, encabezado compacto y pie de página discreto con autoocultación solo si no perjudica accesibilidad.

## Reglas de gestión documental
- **checkpoint.md:** mantener normas y hasta 30 registros recientes; trasladar registros antiguos a histórico sin borrar normas.
- **Tareas_activas.md:** tareas con ID, fase, requisitos iniciales y requisitos derivados de investigación, auditoría, plan, estado y pendientes. No eliminar registros. Si supera 10,000 caracteres, continuar en `Tareas_activas_2.md` y sucesivos.
- **Planes:** un documento por fase en `documentacion/`.
- **Changelog:** registros incrementales; no borrar entradas previas.
- Marcar tareas como completadas solo tras la implementación y pruebas correspondientes; declarar limitaciones beta explícitamente.


## Normas editoriales y de interpretación del contenido técnico
- No agregar términos, obligaciones, advertencias ni interpretaciones legales que no estén expresamente establecidos en el manual o solicitados por el responsable del proyecto. No convertir una instrucción técnica en una explicación o requisito legal por iniciativa propia.
- Las ampliaciones permitidas son de carácter técnico: pueden aclarar procedimientos, conceptos, dependencias, riesgos técnicos y criterios de verificación, siempre que respeten el alcance, los términos y el sentido indicados por el manual. No sustituir términos del manual por conceptos distintos ni inferir reglas que no estén documentadas.
- Si un tema no está suficientemente definido, conservar el criterio escrito y señalar la ambigüedad para consulta; no completarla con suposiciones legales ni con interpretaciones personales.
- Micrófono: respetar la instrucción operativa del manual. El técnico coordina y trata el servicio únicamente con el titular del vehículo/contrato o la persona contratante indicada; no debe comunicar la existencia o el servicio del micrófono a conductores, usuarios u otras personas ajenas al contrato. No añadir explicaciones legales ni requisitos individuales de autorización que no figuren en el manual.

- **Prevalencia de los procesos del manual:** ninguna explicación, aclaración, recomendación o interpretación técnica puede contradecir, sustituir ni alterar un proceso establecido en el manual. Las explicaciones pueden ampliar o aclarar conceptos, pero los pasos, restricciones y decisiones operativas deben conservarse tal como están definidos. Si una explicación parece entrar en conflicto con un proceso, prevalece el proceso documentado; se debe señalar la discrepancia y consultar antes de proponer cambios.
- **Desconexión de batería:** respetar la recomendación del manual de no desconectar la batería. La razón técnica indicada es que, en determinados modelos, desconectarla y volverla a conectar puede encender testigos del tablero. En algunos vehículos Honda, esos testigos solo se apagan después de conducir el vehículo; el técnico no tiene permitido conducirlo. Este ejemplo debe considerarse al explicar o revisar el procedimiento: no recomendar la desconexión como alternativa ni resolver la aparición de testigos indicando que el técnico conduzca el vehículo. No convertir el ejemplo en una regla universal para todos los modelos; conservar el alcance indicado por el manual.


## Flujo de implementación visual-first y QA proporcional

La prioridad del ciclo es implementar mejoras y contenido útil. Las verificaciones deben aportar evidencia proporcional al riesgo y no convertirse en una fase repetitiva que desplace la implementación.

- Antes de modificar, inspeccionar directamente el código, estructura, contenido, estilos, recursos y dependencias relacionados con el alcance.
- Para cambios visuales, crear o actualizar un mockup/página de previsualización que reutilice los estilos y componentes reales siempre que sea viable. Revisar visualmente escritorio y móvil, incluyendo dimensiones y proporciones de imágenes, alineación, ubicación, márgenes, espaciado, iconos, desbordamientos y jerarquía del contenido.
- Verificar en el código y en la previsualización que el contenido solicitado realmente se haya incorporado y que no se haya perdido ni duplicado contenido existente.
- Corregir los defectos encontrados durante la inspección y volver a revisar únicamente el área afectada.
- Ejecutar validaciones automatizadas selectivas según el tipo, alcance y riesgo del cambio. Preferir comprobaciones locales, rápidas y focalizadas; reservar suites completas para cambios transversales, regresiones relevantes o cierres que realmente las requieran.
- No repetir suites completas cuando el código y el alcance no hayan cambiado de forma relevante. Aprovechar resultados recientes y evidencia vigente.
- Esta norma no autoriza a omitir controles necesarios, reducir cobertura/umbrales, silenciar errores ni declarar aprobaciones sin evidencia. Registrar qué se inspeccionó, qué pruebas se ejecutaron y cuáles quedaron pendientes.

## Gestión eficiente de memoria y artefactos

Para reducir el consumo de RAM durante el desarrollo y las sesiones de revisión, aplicar estas medidas sin reducir la cobertura ni la calidad:

- Consultar únicamente los archivos, rutas y rangos necesarios; evitar listar o descargar directorios completos cuando baste una consulta dirigida.
- Leer los archivos grandes individualmente y por rangos cuando sea posible. No mantener varios documentos extensos ni varios artefactos abiertos/procesados simultáneamente.
- Preferir metadatos, resúmenes, resultados de jobs y fragmentos de logs antes de descargar artefactos completos. Descargar solo el artefacto estrictamente necesario para una inspección que no pueda resolverse de otra manera.
- Evitar descargar ZIP, capturas o reportes voluminosos si su contenido puede verificarse mediante los logs, conteos, informes resumidos o una selección pequeña de archivos. No descargar artefactos de cientos de MB de forma rutinaria.
- Filtrar y resumir los resultados en el momento de la consulta; no imprimir ni conservar en el contexto el contenido completo de archivos extensos cuando solo se necesitan secciones concretas.
- Limitar la concurrencia cuando las respuestas sean grandes. Las consultas paralelas se reservan para metadatos o archivos pequeños; procesar de forma secuencial los documentos y artefactos voluminosos.
- Evitar volver a descargar archivos cuyo SHA/blob no haya cambiado. Usar los SHA de Git para comprobar identidad y detectar cambios.
- No generar copias, capturas, exportaciones ni archivos intermedios innecesarios. Eliminar los temporales creados para análisis al finalizar, según el ciclo de limpieza.
- En QA, conservar evidencia suficiente y trazable. Reducir memoria mediante selección de logs y artefactos, no desactivando suites, reduciendo casos, relajando umbrales ni declarando pruebas no ejecutadas como aprobadas.
- No cambiar compresión, tamaño, cantidad o retención de artefactos de GitHub Actions sin una auditoría y tarea específica que demuestre que no se pierde evidencia necesaria.


## Prioridad de implementación y pruebas sin dependencia de GitHub Actions

La prioridad del trabajo es completar e integrar el contenido pendiente de los documentos fuente Word y PDF en los módulos correspondientes. Las auditorías deben servir para localizar omisiones concretas y pasar directamente a su implementación; no deben convertirse en ciclos prolongados de validación que retrasen el avance del manual.

- Priorizar el cotejo de contenido fuente→módulo, la incorporación de información faltante y la corrección de omisiones o duplicaciones confirmadas.
- No considerar una migración general anterior como prueba de que todas las secciones de Word/PDF ya están incorporadas. Mantener la trazabilidad por parte, sección, bloque y módulo, y continuar con la siguiente brecha real.
- Las pruebas locales quedan limitadas a la generación y revisión visual de mockups/previsualizaciones y a la inspección manual focalizada del resultado. Revisar jerarquía, alineación, ubicación, dimensiones y proporciones de imágenes, legibilidad y presentación móvil/escritorio cuando el cambio lo requiera.
- No ejecutar baterías automatizadas locales, suites repetitivas ni ciclos de validación que desplacen la implementación. No depender de GitHub Actions, de sus resultados ni de despliegues para continuar, aceptar el avance de trabajo o decidir el siguiente paso.
- La revisión del código y del diff, la comparación con el respaldo y la inspección manual del contenido siguen siendo obligatorias y proporcionales al cambio. Registrar con transparencia cualquier comprobación no realizada; nunca afirmar que una prueba se ejecutó si no fue así.
- Las restricciones de seguridad, compatibilidad OEM, procedencia/licencia de medios y prevalencia de los procedimientos vigentes siguen siendo obligatorias. No completar vacíos de las fuentes mediante suposiciones.
- Después de implementar un bloque, actualizar su trazabilidad y continuar con el siguiente bloque pendiente no bloqueado, sin detener el trabajo para esperar GitHub Actions.

### Fidelidad dimensional, alineación y disposición de imágenes fuente

- Cada imagen migrada debe conservar la presentación que tiene en su ubicación original en Word o PDF: dimensiones de referencia, proporción, orientación, alineación, orden y posición relativa respecto del texto, tablas y demás imágenes. No basta con conservar el archivo o mostrarlo en cualquier lugar del módulo.
- No agrupar imágenes independientes en una galería, carrusel, mosaico, fila o contenedor común si en el documento original aparecen separadas o intercaladas con texto. Deben mantenerse como figuras independientes y en el mismo orden y contexto visual del original.
- No alterar arbitrariamente el tamaño, recortar, estirar, comprimir, reencuadrar, girar ni cambiar la alineación de una imagen. Solo se permite el ajuste técnico indispensable para adaptarla al ancho disponible, conservando la proporción y la composición completa; cualquier diferencia inevitable debe quedar documentada.
- La presentación responsive debe evitar el desbordamiento y el desplazamiento horizontal de la página o del grupo de imágenes. En móvil, las imágenes deben reducirse proporcionalmente y disponerse según el flujo original, normalmente una debajo de otra cuando así aparecen en la fuente; nunca forzar una fila horizontal desplazable para mostrar varias figuras.
- La revisión de fidelidad debe comparar directamente la página/fragmento original con la previsualización del módulo en escritorio y móvil. Comprobar tamaño relativo, alineación, separación, orden, ubicación junto a su explicación y ausencia de recortes o scroll horizontal.
- Si el diseño web no puede reproducir exactamente una dimensión física de página, conservar la relación de tamaño y la jerarquía visual relativas del original, sin inventar una composición nueva. Registrar la limitación en auditoría y no marcar la migración visual como completa hasta verificarla.


## Norma específica — auditoría visual comparativa del manual (2026-12-07)

La auditoría visual comparativa del manual web frente a los documentos fuente PDF y Word es una fase de observación, cotejo y registro. **No es una fase de corrección, implementación ni desarrollo.**

- Comparar el manual web renderizado, apartado por apartado, con la sección correspondiente de los PDF y documentos Word fuente.
- Revisar presencia y ausencia de contenido, orden, ubicación, alineación, dimensiones y proporciones relativas, legibilidad y correspondencia de textos, imágenes, iconos, tablas, diagramas, advertencias y demás elementos visuales.
- Distinguir fotografías, capturas, diagramas e imágenes didácticas de iconos funcionales o decorativos. No clasificar un icono como imagen fuente ni exigir que se reproduzca como fotografía.
- Registrar cada diferencia, omisión, alteración, duplicación o ampliación en el archivo único de auditoría, indicando ubicación en el manual web, referencia precisa al documento fuente y descripción objetiva del hallazgo.
- No modificar HTML, CSS, JavaScript, imágenes, recursos, estructura, estilos ni contenido del manual durante esta fase. No aplicar correcciones, no implementar ampliaciones y no crear cambios productivos derivados de los hallazgos.
- La inspección de código, DOM o estructura no sustituye la comparación visual del contenido renderizado. Si no se puede acceder a la vista real del manual, registrar la comprobación visual como pendiente; no declararla aprobada ni inferir su resultado.
- No alterar ni corregir los documentos PDF o Word fuente.
- Continuar sistemáticamente con el siguiente apartado una vez registrado el actual. Al terminar el recorrido, consolidar los hallazgos para una fase posterior de corrección, que requiere autorización expresa del responsable.
- Los hallazgos pueden describir una corrección recomendada para orientar la fase posterior, pero esa recomendación no autoriza a ejecutarla durante la auditoría.



### Requisitos técnicos ampliados — auditoría visual, gráfica, editorial y de navegación (2026-12-07)

Además del cotejo textual, la auditoría debe revisar y registrar de forma explícita los siguientes aspectos en cada módulo y apartado:

**1. Imágenes y figuras**
- Identificar cada recurso por nombre exacto de archivo y por su función/contenido (fotografía, captura, diagrama, esquema, ilustración o figura técnica). No confundir imágenes con iconos funcionales.
- Comparar la imagen web con la figura correspondiente del PDF/Word: presencia, ausencia, sustitución, duplicación, orden, ubicación respecto del párrafo que explica, título/pie y referencias cruzadas.
- Registrar dimensiones originales en píxeles cuando estén disponibles, dimensiones de presentación en la fuente (ancho/alto físico o relativo a página/columna/texto), dimensiones renderizadas en web y relación de aspecto (ancho:alto). Si no es posible medir un dato, anotarlo como no disponible; no estimarlo.
- Registrar posición y alineación: izquierda, centro, derecha; junto al párrafo o separada; posición antes/después del texto; distancia/márgenes; relación con títulos, tablas y otras figuras.
- Registrar el ajuste de texto de la fuente: en línea con el texto, cuadrado, estrecho/contorno, arriba y abajo, detrás/delante del texto, salto de línea u otra disposición identificable. Comparar el comportamiento equivalente en web y documentar cualquier cambio de flujo.
- Registrar recorte, deformación, estiramiento, compresión, resolución insuficiente, pérdida de legibilidad, escala relativa incorrecta y desplazamiento. Indicar dónde debe ubicarse la figura y qué relación de tamaño debe conservar con el texto, tomando como referencia la fuente y sin inventar valores.
- En móvil y escritorio, verificar que la adaptación conserve proporción, orientación, composición completa y contexto; registrar medidas de los viewports usados.

**2. Iconos funcionales dentro del texto**
- Inventariar y cotejar iconos integrados en líneas, párrafos, listas, tablas y leyendas, incluidos, entre otros, Lock, Unlock, Check Engine, EPC y cualquier testigo/indicador de tablero.
- Registrar nombre del archivo o identificador del recurso, significado contextual, ubicación exacta dentro de la frase, orden, tamaño renderizado, proporción, alineación con la línea base, separación respecto de letras/palabras y legibilidad.
- Comprobar que cada icono corresponda al testigo o función correcta y no se sustituya por una fotografía, emoji, glifo genérico o icono de significado distinto. Diferenciar los iconos de los elementos gráficos didácticos.
- Registrar si el icono desplaza, corta, rompe o desbalancea la línea, si queda demasiado alto/bajo, si cambia el interlineado o si se separa indebidamente del texto al adaptarse a móvil.

**3. Títulos y economía del lenguaje**
- Revisar que los títulos describan con precisión el tema, sean breves y mantengan una jerarquía coherente con la fuente y con el contenido real.
- Registrar títulos demasiado largos, excesivamente específicos, redundantes, repetitivos, vagos o que anticipen una explicación innecesaria. Favorecer economía del lenguaje sin alterar el concepto técnico.
- Verificar numeración, nivel jerárquico, orden, consistencia de estilo y correspondencia entre título, índice/navegación y sección.

**4. Navegación y estructura informativa**
- Comparar índice, enlaces internos, navegación entre módulos, anclas, migas de pan y controles de retorno cuando existan en la fuente o sean parte de la interfaz web.
- Verificar que el nombre y destino de cada enlace correspondan al módulo/sección correcta, que no existan enlaces rotos, destinos duplicados, etiquetas ambiguas ni discrepancias entre índice y encabezados.
- Registrar orden, visibilidad, agrupación, ubicación, jerarquía, legibilidad y comportamiento responsive de la navegación, diferenciando contenido fuente de elementos propios de la interfaz web.

**5. Pureza del contenido y eliminación de metatexto**
- Detectar menciones innecesarias a los documentos fuente, archivos PDF/Word, capítulos de origen, material de referencia o instrucciones de consulta que describan el proceso de elaboración en lugar de enseñar el contenido técnico.
- Detectar texto que hable de la estructura, diseño o decisiones de construcción del manual web, por ejemplo explicaciones de por qué se añadió una tabla, cómo se organizó la página o cómo debe usarse el propio manual, cuando no sea información técnica necesaria para el lector.
- Registrar aclaraciones redundantes, obvias o innecesarias que no aporten una condición, riesgo o precisión técnica real.
- Todas las imágenes del manual se consideran material de referencia visual por su propia naturaleza: expresiones como «imagen para referencia visual», «imagen de referencia» o equivalentes son redundantes, salvo que exista una distinción técnica concreta que el lector necesite conocer. Registrar y señalar cada aparición sin retirarla durante la auditoría.
- Diferenciar instrucciones útiles para el trabajo técnico de metatexto editorial. No eliminar advertencias de seguridad, restricciones OEM ni aclaraciones necesarias para evitar errores operativos.

**6. Registro obligatorio por hallazgo gráfico/editorial**
Cada hallazgo debe identificar: ID único; módulo y apartado; ubicación exacta en web; fuente PDF (página/figura) y Word (parte, página/párrafo/figura) cuando aplique; nombre de archivo del recurso; tipo (imagen/icono/diagrama/texto/título/navegación); dimensiones fuente y web; relación de aspecto; posición/alineación; ajuste de texto; viewport; descripción objetiva; impacto; clasificación (omisión, alteración, desplazamiento, escala, iconografía, navegación, metatexto, redundancia u otro); estado y recomendación para fase posterior. Si un dato no existe en la fuente o no puede medirse, registrar «no disponible» y explicar por qué.

La auditoría sigue siendo exclusivamente de observación, cotejo y registro. Estos requisitos no autorizan a editar el contenido, las imágenes, los iconos, la navegación, los estilos ni el código del manual. Las correcciones se reservan para la fase posterior con autorización expresa.


### Norma editorial e iconográfica adicional — referencias visuales, triángulos y Lock/Unlock (2026-12-07)

**Referencias visuales**
- Todas las imágenes incorporadas en el repositorio del manual tienen la función de referencia visual. Por ello, no deben utilizarse títulos, subtítulos, encabezados o rótulos genéricos para anunciar esa función.
- Expresiones como «Imágenes para referencia visual», «Imagen para referencia visual», «Imágenes de referencia» y equivalentes se consideran innecesarias y deben retirarse del manual web en la fase de corrección autorizada. No se trata solo de una redundancia estilística: esos rótulos genéricos no deben formar parte del contenido publicado.
- Esta regla se aplica al título o subtítulo que presenta un conjunto de imágenes. No ordena retirar pies de figura ni descripciones que identifiquen el objeto, componente, procedimiento, modelo o detalle técnico mostrado; esas descripciones se conservan cuando aportan contexto útil.

**Iconografía de notas y advertencias**
- Utilizar el triángulo amarillo para una nota importante que requiere la atención del técnico o usuario, pero cuya omisión no representa por sí misma el riesgo de daño al sistema eléctrico del vehículo.
- Utilizar el triángulo rojo para una advertencia de seguridad cuyo incumplimiento u omisión puede causar daños en el sistema eléctrico del vehículo.
- No intercambiar los significados ni aplicar el color por decoración. La clasificación depende del contexto y de la consecuencia técnica descrita.
- En el inventario actual, `assets/images/warning_icon.png` corresponde al triángulo amarillo (verificado visualmente). `assets/images/warning_icon1.png` es el segundo recurso de triángulo; se registra para la categoría roja conforme al criterio indicado por el responsable. Al revisar el uso, confirmar que el contexto del bloque coincide con la categoría.
- Durante esta auditoría solo se registran usos incorrectos o pendientes de clasificación; no sustituir recursos ni editar HTML/CSS.

**Iconos Lock y Unlock**
- Lock y Unlock son dos iconos independientes y deben representarse con sus respectivos archivos, no con una misma imagen reutilizada ni con un icono genérico.
- Recursos identificados en `assets/images`: `m7_sleep_mode_locks.png` para Lock y `m7_sleep_mode_unlocks.png` para Unlock.
- En cada aparición, comprobar correspondencia semántica, ubicación dentro del texto, tamaño, proporción, alineación y legibilidad en móvil/escritorio. No confundir estos iconos con fotografías o figuras didácticas.
- Estas reglas son normativas para las próximas auditorías y para la futura fase de corrección. La fase actual sigue siendo exclusivamente de observación, cotejo y registro; no autoriza cambios productivos.

 
## Norma general prioritaria — comparación visual directa con documentos fuente (2026-12-07)

La comparación visual renderizada del manual web contra el PDF y los documentos Word originales es la prioridad principal y obligatoria de la auditoría de cada módulo. El objetivo es validar fidelidad de contenido y presentación: texto íntegro, secuencia, títulos, tablas, imágenes, iconos, ubicación, tamaño, proporción, recorte, alineación, pies, referencias cruzadas, saltos, márgenes y comportamiento visual.

- **No basta** con revisar HTML/CSS, texto extraído, inventarios de archivos, metadatos o capturas del sitio por separado. Estos recursos sirven para localizar elementos, pero no sustituyen el cotejo visual lado a lado de páginas renderizadas de la fuente y capturas del manual web.
- Para cada sección, localizar las páginas exactas del PDF y las páginas/fragmentos de Word correspondientes; renderizar ambas fuentes cuando existan y capturar el manual web en tamaños relevantes. Registrar qué fuente se utilizó y su ubicación exacta.
- Comparar el contenido textual y gráfico en el orden en que aparece, así como la correspondencia entre cada imagen fuente y la imagen web. Comprobar presencia/ausencia, sustituciones, duplicados, secuencia, posición respecto del texto, tamaño relativo, proporción, orientación, recorte, nitidez, legibilidad, alineación y pies.
- Las observaciones deben apoyarse en evidencia visual identificable: archivo, página, viewport, captura/render y descripción concreta. No declarar equivalencia visual cuando falte el render de la fuente.
- **Resolución obligatoria de impedimentos:** si no se puede obtener o renderizar un documento, no detener la auditoría ni trasladar la solución a la siguiente interacción. Investigar y probar alternativas técnicas dentro de la misma sesión: GitHub Actions, artefactos, extracción de blobs, renderizadores PDF/DOCX, conversión Word a PDF, herramientas de línea de comandos y otros medios disponibles. Elegir el método viable y completar la comparación siempre que sea técnicamente posible.
- Si se resuelve un impedimento, documentar en la auditoría única y en el checkpoint: causa, solución exacta, herramientas/paquetes, comandos o flujo reproducible, rutas de entrada/salida, limitaciones y resultado. La siguiente sesión debe comenzar reutilizando ese procedimiento y no repetir la investigación desde cero.
- Si tras probar alternativas reales persiste una limitación, registrar pruebas realizadas y causa concreta, mantener el módulo abierto y continuar con las secciones que sí puedan cotejarse. Nunca sustituir la comparación visual por una suposición.
- Esta prioridad no autoriza cambios al contenido productivo durante la fase de auditoría. Solo se pueden añadir o ajustar herramientas auxiliares de QA en la rama de trabajo cuando sean necesarias para obtener evidencia; nunca modificar `main`.

**Secuencia de evidencia mínima por sección:** (1) fuente PDF renderizada; (2) fuente Word renderizada cuando contenga la sección; (3) captura web de la sección a viewport de escritorio y móvil; (4) comparación lado a lado; (5) registro de hallazgos y referencias exactas. Si una fuente no contiene esa sección, registrar «sin equivalente en la fuente» con la comprobación realizada.


## Norma obligatoria — continuidad ante fallas y registro de bloqueos (2026-12-07)

El agente no debe detener el desarrollo o la auditoría por la primera falla de conexión, comunicación, servicio, API, herramienta, entorno, renderizador, descarga o permiso. Debe buscar activamente una manera alternativa de completar la operación o continuar el trabajo independiente, sin esperar una nueva instrucción del responsable.

- Diagnosticar la falla concreta y distinguir causas transitorias, configuración, incompatibilidad, límites, indisponibilidad y permisos.
- Realizar reintentos controlados y cambiar de método/herramienta cuando el método inicial no funcione. Considerar APIs/acciones alternativas, conectores disponibles, GitHub REST, GitHub Actions, CLI, herramientas locales, extracción directa de archivos/blobs, conversión de formatos y procesamiento por partes, según capacidades y permisos reales.
- Dividir el trabajo y continuar inmediatamente las tareas independientes. Una limitación persistente puede dejar una operación pendiente, pero no debe paralizar el resto del proyecto.
- Registrar en documentos/gestion/Registro_bloqueos_y_metodos_resolucion.md la causa, síntomas, herramientas/versiones, comandos/pasos, alternativas probadas, método que funcionó, rutas/artefactos, evidencia, limitaciones y estado RESUELTO/PARCIAL/NO RESUELTO.
- Reutilizar procedimientos registrados. Actualizar también la tarea, CHANGESLOGS.md y checkpoint.md; incluir checkpoint en cada commit.
- Si ninguna alternativa permite resolver el bloqueo, dejarlo explícito, sin inventar resultados ni rebajar controles, y continuar la siguiente actividad ejecutable. No declarar éxito ficticio ni trasladar al usuario trabajo que pueda realizarse con medios disponibles.
- Esta regla no autoriza eludir permisos, modificar ramas protegidas, alterar fuentes, reducir calidad, omitir pruebas ni incumplir el alcance de una fase.

El registro es acumulativo: no eliminar ni sobrescribir incidentes. Las actualizaciones se agregan con fecha y referencia al ID original. Procedimiento e incidentes iniciales: documentos/gestion/Registro_bloqueos_y_metodos_resolucion.md.
