# Plan general de implementación del Manual web

- Repositorio: `infogpstech/Manual`.
- Rama de trabajo: `redesign/manual-ux-2026-11-30`.
- Rama protegida: `main` — no modificar.
- Documento rector de requisitos: `documentos/gestion/Registro_maestro_tareas_planes.md`.
- Alcance: migración documental, contenido, presentación, navegación y experiencia del Manual web, conforme al registro maestro.

## Objetivo y principio rector

Completar la migración del contenido documental fuente al Manual web y después atender, de forma continua y ordenada, las tareas del registro maestro. El Manual web debe conservar la información, el orden editorial y la correspondencia visual del PDF fuente. Puede incorporar navegación y recursos interactivos propios de la web, así como explicaciones técnicas adicionales, siempre que estas últimas amplíen y aclaren las fuentes sin contradecirlas.

La incorporación del contenido será gradual por capítulos o bloques temáticos, pero la cobertura final debe ser completa: no se considerará terminada una migración parcial de un capítulo o documento.

## Fase 1. Auditoría inicial e inventario de fuentes

Antes de implementar:

1. Leer el registro maestro completo y establecer dependencias, orden de trabajo y consultas de decisión.
2. Auditar la estructura actual del Manual web: páginas, módulos, secciones, imágenes, tablas, diagramas, componentes, navegación y contenido ya existente.
3. Inventariar recursivamente todos los archivos de `documentos/fuentes/`, incluidos subdirectorios y formatos.
4. Revisar de manera específica `documentos/fuentes/manual/`, incluyendo el PDF y el HTML que reproduce el mismo contenido.
5. Comparar PDF y HTML para identificar equivalencias, diferencias, omisiones, orden de lectura, imágenes, tablas, diagramas, notas y advertencias.
6. Identificar duplicados entre documentos, versiones y formatos; mantener trazabilidad de cada origen.
7. Registrar hallazgos con ruta, sección/página, tipo de contenido, destino propuesto y tarea relacionada.

**Resultado:** inventario verificable de fuentes y diagnóstico del estado del Manual web, con una matriz de correspondencia entre fuente, contenido y destino.

## Fase 2. Diseño de la migración documental

Con base en los hallazgos:

1. Definir la correspondencia de cada documento fuente con los capítulos y secciones del Manual web.
2. Establecer el orden de migración según la secuencia documental original.
3. Determinar qué versión o fuente contiene la formulación válida cuando existan duplicados compatibles.
4. Utilizar el HTML de `documentos/fuentes/manual/` como apoyo para extraer y localizar el contenido equivalente del PDF; contrastar siempre contra el PDF y los documentos fuente aplicables. El HTML equivalente no constituye por sí solo contenido adicional ni debe duplicarse.
5. Preparar una matriz de cobertura para texto, imágenes, tablas, diagramas, advertencias, notas, ejemplos, pies de imagen y demás elementos informativos.
6. Identificar contradicciones y trasladarlas al registro de consultas del registro maestro. No resolverlas por intuición, conveniencia o antigüedad.
7. Definir la estrategia para preservar orden, dimensiones, proporciones, alineación y relación entre imágenes y texto.

**Regla:** no se altera el significado técnico, no se omiten advertencias y no se presenta información no respaldada como si fuera un hecho confirmado.

## Fase 3. Migración completa y gradual del contenido fuente

Esta es la primera fase de implementación y tiene prioridad sobre los rediseños de presentación.

Trabajar por capítulos o bloques, respetando el orden de las fuentes:

1. Seleccionar el siguiente capítulo/bloque del inventario.
2. Revisar el PDF, el HTML equivalente y los documentos complementarios aplicables.
3. Extraer y contrastar el contenido, evitando duplicaciones.
4. Incorporar texto, imágenes, tablas, diagramas, notas, advertencias, pies y referencias.
5. Mantener la secuencia de aparición de los elementos y su relación con las explicaciones.
6. Comprobar que no falte contenido fuente y que no se haya alterado su sentido.
7. Registrar cobertura y referencias de origen.
8. Continuar con el siguiente bloque sin esperar una autorización entre bloques.

La migración solo cubre un bloque cuando se ha incorporado todo su contenido aplicable. Repetir hasta cubrir todos los documentos pertinentes de `documentos/fuentes/`, incluidos los de `documentos/fuentes/manual/`.

### Regla obligatoria para códigos QR y videos

Todo código QR que aparezca en los documentos fuente y que represente o dirija a un video debe tratarse como un acceso a contenido audiovisual de YouTube.

En el Manual web, ese QR no debe conservarse como una imagen/enlace externo que obligue al lector a salir del manual. Debe transformarse en un **video de YouTube insertado y reproducible dentro del propio Manual web**, mediante un reproductor integrado (embed) en la sección correspondiente.

Requisitos:
- Identificar el destino real de cada QR y verificar que corresponde al video previsto.
- Obtener y registrar el identificador/URL canónica del video de YouTube.
- Insertar el reproductor en el mismo contexto y orden en que aparece el QR en el documento fuente.
- Mantener una proporción de reproducción adecuada, adaptable a móvil y escritorio, sin deformar el video.
- Permitir reproducir el video dentro de la página, sin navegación externa como flujo principal.
- Mantener título o contexto descriptivo y accesibilidad del reproductor.
- Si el video no está disponible, es privado, fue eliminado o el QR no permite identificar un destino fiable, registrar el caso como incidencia/consulta. No sustituirlo por otro video ni inventar el destino.
- El QR puede conservarse como referencia documental secundaria solo si existe una razón de trazabilidad; no debe ser la interacción principal del Manual web cuando su finalidad sea reproducir un video.

## Fase 4. Implementación de tareas del registro maestro

Una vez que la migración documental esté encaminada y exista una base de contenido suficiente, ejecutar las fichas del registro maestro respetando dependencias y consultas.

Para cada tarea, sin excepción:

1. **Auditoría focalizada:** inspeccionar solo el área, contenido o componente relacionado con la tarea y sus dependencias directas.
2. **Registro de hallazgos:** anotar qué existe, qué falta, qué está incompleto y qué incumple los criterios.
3. **Diseño de implementación:** definir cambios concretos a partir de los hallazgos y de los requisitos de la ficha.
4. **Revisión de lo existente:** inspeccionar código, contenido y componentes antes de crear o modificar.
5. **Implementación:** corregir o incorporar únicamente lo que haga falta.
6. **Verificación proporcional:** revisar el código o realizar una prueba local cuando sea necesario.
7. **Cierre por cumplimiento:** si el código y el contenido ya presentan todos los requisitos verificables de la tarea, considerarla satisfecha, documentar la evidencia y pasar a la siguiente sin rehacer ni probar innecesariamente.
8. **Continuidad automática:** avanzar a la siguiente tarea sin detener el flujo para pedir autorización después de cada tarea.

Las tareas independientes pueden continuar aunque exista una consulta pendiente en otra área. Si una decisión pendiente afecta directamente una tarea, no se debe improvisar: registrar el bloqueo y continuar con la siguiente tarea que no dependa de esa decisión.

## Fase 5. Navegación, presentación y contenido extendido

Implementar las mejoras del registro maestro después de asegurar la cobertura documental correspondiente. El Manual web puede diferir estructuralmente del PDF únicamente en los elementos propios de la experiencia web:

- Panel lateral con tabla de contenidos.
- Glosario al final del manual.
- Navegación dinámica entre secciones.
- Acordeones dinámicos.
- Contenido extendido de información técnica.

Estas diferencias no se consideran pérdida de paridad. El contenido extendido puede explicar, contextualizar o ampliar procedimientos y conceptos, pero debe estar respaldado y nunca contradecir los manuales fuente. Cuando una ampliación no pueda verificarse o entre en conflicto con una fuente, registrarla como consulta antes de publicarla.

## Normas generales de ejecución

1. **Auditoría antes de implementar:** ninguna tarea comienza directamente con cambios; primero se realiza una auditoría focalizada.
2. **Hallazgos registrados:** documentar evidencia, ubicación, requisito relacionado y brecha detectada.
3. **Diseño basado en evidencia:** las soluciones deben derivarse de los hallazgos y criterios de aceptación, no de suposiciones.
4. **Inspección previa:** comprobar el código y contenido existentes antes de crear, reemplazar o modificar.
5. **No duplicar trabajo:** si ya se cumplen todos los requisitos de una tarea, registrar la evidencia y continuar.
6. **Ejecución continua:** avanzar automáticamente por tareas y bloques independientes; no solicitar confirmación entre tareas.
7. **Pruebas proporcionales:** evitar pruebas CLI, GitHub Actions o Node.js para cada cambio. Preferir revisión directa del código y una prueba local cuando sea necesaria.
8. **Sin pruebas redundantes:** si el código existente ya demuestra los requisitos y no se introdujo un cambio que requiera validación, no ejecutar pruebas adicionales.
9. **Prueba cuando el riesgo lo justifique:** realizar comprobación local cuando se afecte interacción, navegación, reproducción multimedia, diseño responsive, accesibilidad o comportamiento que no pueda confirmarse mediante inspección.
10. **Fuentes como autoridad:** no alterar el significado técnico, eliminar advertencias ni convertir hipótesis en hechos.
11. **Trazabilidad:** cada bloque migrado y cada tarea atendida debe conservar referencia a sus fuentes y hallazgos.
12. **Contradicciones explícitas:** no elegir arbitrariamente entre fuentes incompatibles; registrar la consulta con alternativas e impacto.
13. **Alcance controlado:** no introducir cambios ajenos al registro maestro ni modificar funcionalidades sin relación con las tareas.
14. **Integridad visual:** preservar el orden, relación, proporción, alineación y contexto de imágenes y elementos gráficos.
15. **Continuidad segura:** no permitir que una consulta pendiente detenga tareas que no dependan de ella.

## Fase 6. Auditoría visual final — última etapa obligatoria

Esta debe ser la última fase del plan, después de la migración y de las implementaciones. Comparar visualmente el Manual web con el PDF fuente, página y sección por página y sección.

Comprobar como mínimo:

- Orden de capítulos, apartados, títulos y explicaciones.
- Orden de aparición de imágenes y correspondencia con su contenido.
- Dimensiones, proporciones, alineación, ubicación y presentación de imágenes.
- Correspondencia y presentación de tablas, diagramas, esquemas y otros elementos gráficos.
- Jerarquía de títulos y subtítulos.
- Secuencia y proximidad entre texto, imágenes, notas, advertencias y pies.
- Reproducción integrada de los videos correspondientes a códigos QR, en su contexto y orden documental.
- Presentación en escritorio y dispositivos móviles, sin deformaciones ni pérdida de contenido.

No se exige que el Manual web replique la estructura de página del PDF. Se aceptan como diferencias deliberadas el panel lateral/tabla de contenidos, el glosario final, la navegación dinámica, los acordeones dinámicos y las ampliaciones técnicas compatibles con las fuentes.

Registrar cada diferencia visual detectada, corregir las que no estén justificadas por el formato web y repetir la inspección de las secciones afectadas.

**Criterio de cierre:** todo el contenido fuente aplicable está presente; su orden y correspondencia visual con el PDF se conservan; los videos QR se reproducen dentro del manual; las diferencias web están limitadas a las expresamente permitidas; y no existen contradicciones técnicas no resueltas publicadas como contenido confirmado.

## Secuencia general

1. Auditoría inicial e inventario de todas las fuentes.
2. Registro de hallazgos y diseño de la migración.
3. Migración completa y gradual del contenido fuente, incluidos PDF/HTML y medios.
4. Ejecución continua de tareas del registro maestro, con auditoría focalizada por tarea.
5. Implementación de navegación, presentación y ampliaciones web.
6. Auditoría visual final contra el PDF.

## Registro de ejecución

Mantener la evidencia de auditorías, hallazgos, cobertura de migración, decisiones y verificaciones en los documentos de gestión definidos para el proyecto. No convertir este plan en una lista de estados ni duplicar el registro maestro: este documento establece el método y la secuencia de implementación.


## Aclaración operativa de secuencia — 2026-12-08

La ejecución debe priorizar la **migración del contenido documental**. No se iniciará una auditoría visual general de imágenes como actividad previa que retrase la migración. Se utilizarán los inventarios, matrices y hallazgos históricos ya consolidados para incorporar el contenido fuente completo, en orden y en el módulo que corresponda.

Una vez concluida la migración del contenido, se realizará la **verificación de imágenes módulo por módulo**, contrastando cada imagen del módulo con las fuentes y su contexto. En cada módulo se identificarán también los códigos QR. Cuando un QR corresponda a un video de YouTube, se decodificará y validará su destino y se convertirá en un reproductor integrado y reproducible dentro del mismo módulo, en el lugar correspondiente; no se dejará como enlace externo principal. Los QR se resolverán durante la revisión del módulo que los contiene, no como una etapa separada que interrumpa la migración.

Secuencia de ejecución aplicable:
1. Migrar íntegramente el contenido de las fuentes a los módulos correspondientes, aprovechando el trabajo y la trazabilidad ya existentes.
2. Cerrar la cobertura de texto, tablas, notas, advertencias y demás contenido documental.
3. Verificar las imágenes módulo por módulo, registrando identidad, ubicación, proporción, dimensiones, alineación, contexto y correspondencia con la fuente.
4. En cada módulo, aplicar la regla QR a los códigos que aparezcan allí: verificar el destino y embeber el video de YouTube en el contexto correspondiente.
5. Continuar con las demás tareas del plan y efectuar la auditoría visual comparativa final como última fase.

Esta aclaración concreta la prioridad operativa del plan del 8 de diciembre y debe prevalecer al organizar la ejecución de las actividades.


## Aclaración operativa de fuente HTML — 2026-12-08

Se confirma la existencia de `documentos/fuentes/manual/manual.html`, que contiene la representación HTML del mismo manual PDF. Este archivo es la **referencia de trabajo prioritaria** para cotejar contenido, orden de lectura y distribución de figuras, siempre que incluya la información requerida. Para el módulo M7 se deben revisar sus páginas fuente 63–74 y contrastarlas con `modulos/modulo7.html`.

No es necesario generar ni utilizar un nuevo render de PDF o Word cuando la información y las figuras ya están disponibles en el HTML fuente. Se recurrirá a los originales PDF/Word únicamente si el HTML no contiene un dato, hay una contradicción o hace falta validar la procedencia de un elemento.

El HTML fuente sirve como referencia documental; **no impone su estructura al Manual web**. El Manual web mantiene su propia arquitectura, navegación, animaciones, funciones y presentación. El cotejo debe verificar que el contenido aplicable esté presente y que las imágenes conserven identidad, contexto, orden y relación con el texto, no que ambos documentos compartan la misma maquetación.

Esta aclaración concreta el método de las fases de inventario, migración y verificación de imágenes sin cambiar la secuencia ni las prioridades del plan rector.


## Orden específico autorizado para MAN-AUDIT-M1-M12-RESTART-001 — 2026-12-08

Por instrucción expresa del responsable del proyecto, esta tarea se ejecuta desde M1 y módulo por módulo: (1) comparar primero cada módulo con la fuente HTML prioritaria y contrastar PDF/Word cuando corresponda; (2) inventariar todas las figuras, iconos, posición, proporción, dimensiones, alineación y relación con el texto; (3) implementar inmediatamente después de la auditoría únicamente las diferencias demostradas; (4) ejecutar QA visual/responsive y cerrar el módulo antes de iniciar el siguiente.

Esta secuencia específica prevalece para la tarea de reinicio sobre la secuencia general de migración y auditoría final del plan, sin modificar las normas normativas del repositorio. Se conserva el glosario al final de M12 y los QR como reproductores de video integrados.
