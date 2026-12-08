# Auditoría visual comparativa — MAN-M3-VISUAL-001

- Fecha: 2026-12-08.
- Repositorio: `infogpstech/Manual`.
- Rama: `redesign/manual-ux-2026-11-30`.
- HEAD auditado: `66e819c8e68b8b9f6cb3708359120e4475781fae`.
- Fuente principal: `documentos/fuentes/manual/manual.html`, páginas fuente 23–35 y sus imágenes `manual023.png`–`manual035.png`.
- Fuente complementaria: PDF consolidado equivalente; Word Parte III queda como contraste complementario donde sea necesario.
- Archivos web auditados: `modulos/modulo3.html`, `assets/css/style.css`, recursos de `assets/images/` y prueba focalizada `scripts/qa/m3-battery-sequence.cjs`.
- Estado: auditoría visual de contenido y figuras realizada en el alcance accesible; responsive de la producción pendiente de evidencia Chromium válida. No se modificó contenido productivo durante esta fase.

## Método y evidencia visual

1. Se inspeccionó la capa HTML de `manual.html` y se visualizaron las páginas PNG originales 23–35. Método reproducible: recuperar cada `documentos/fuentes/manual/manualNNN.png` con `fetch_file` en `encoding: base64`, quitar saltos de línea del base64 y renderizar el resultado como `data:image/png;base64,...`.
2. Se cotejaron las figuras fuente con los recursos reales del repositorio, sus nombres, dimensiones en píxeles, proporciones y posición semántica en el HTML M3.
3. Se revisó el artefacto focalizado `qa-m3-battery-sequence-420`, run `48117230975`, commit probado `9de8a69d0312c757aded1e3c62ae1d3c23e0fc9d`, artifact `16193502192`. Su `report.json` registra PASS en 390/768/1366 px, 32 imágenes, cero imágenes rotas, cero alt ausentes, cero overflow y cero errores JS/consola para las aserciones de batería. Sin embargo, las capturas contienen figuras de encendido que no están referenciadas en el HTML productivo `modulos/modulo3.html` (blob `6bd913ba32d93682a21bb48dabbdf6c82c846f4d`). Por esta discrepancia, el artefacto sirve para validar las aserciones específicas de batería, pero no se acepta como evidencia visual íntegra de la página productiva en el HEAD auditado. La causa de esta discrepancia queda pendiente de reproducir.
4. La fuente HTML presenta páginas como imágenes de página con texto HTML posicionado. Por ello, las dimensiones individuales de cada objeto gráfico dentro de la página fuente no siempre están disponibles como metadato independiente; cuando no pueden separarse, se registra la dimensión de la página renderizada y se indica «no disponible» para la figura individual.

## Hallazgos

### MAN-M3-VIS-001 — mapa conceptual sin progresión visual
- Ubicación web: `modulos/modulo3.html`, líneas 36–43; estilos `assets/css/style.css`, bloque `.m3-concept-map` desde línea 491.
- Fuente: resumen del proceso previo a la secuencia de recepción, PDF/HTML fuente, págs. 23–35.
- Estado actual: seis tarjetas independientes (Recepción, Documentación, Preparación, Instalación, Verificación y Cierre); no existe nodo de inicio, nodo final diferenciado ni conectores que expresen dirección y continuidad.
- Clasificación: diagrama incompleto / secuencia visual.
- Impacto: el lector ve categorías paralelas, no un proceso de ejecución ordenado.
- Recomendación: sustituir por un flujo semántico ordenado con Inicio, etapas numeradas, conectores y Cierre/Fin; escritorio y móvil deben mantener la misma secuencia.

### MAN-M3-VIS-002 — figuras del procedimiento de encendido ausentes
- Ubicación web: `modulos/modulo3.html`, sección `#m3-encendido-verificacion-inicial`, desde línea 184.
- Fuente: página 27 (`manual027.png`), cuatro etapas visuales y referencia inferior de posiciones de llave.
- Recursos existentes sin referencia en el HTML productivo: `m3_freno_estacionamiento.webp` (600×400), `m3_cambio_manual_velocidades.webp` (628×437), `m3_selector_cambios.webp` (1200×675), `m3_pedal_freno_arranque.webp` (768×576), `m3_giro_llave_y_testigos.webp` (1226×356), `m3_boton_start_stop.webp` (626×417) y `m1_inspeccion_de_vehiculo_7.png` (diagrama C1 y tabla de posiciones; dimensiones por confirmar en el registro de implementación).
- Estado actual: el texto menciona freno, transmisión, pedal, ignición y Smart Key, pero la página productiva no incorpora esas siete figuras. Los estilos `.procedure-steps` y `.procedure-step__media` ya existen, pero no se aplican a esta sección.
- Clasificación: omisión de figuras / pérdida de apoyo visual.
- Impacto: el procedimiento no conserva la composición didáctica de la página fuente.
- Recomendación: integrar las figuras en el orden de los cuatro pasos y conservar el diagrama C1/tabla Lock–Accesorios–Ignición–Start. No recrear ni sustituir los recursos existentes.

### MAN-M3-VIS-003 — bloque de preinstalación desplazado
- Ubicación web: comienza en `modulos/modulo3.html`, línea 190, con «III. Identificación del voltaje de operación» y continúa con baterías, voltaje en cabina y selección del relé; termina antes de la verificación de testigos.
- Fuente: páginas 32–35. La página 32 cierra comunicación e inicio del procedimiento; la sección de consideraciones de preinstalación y el bloque de voltaje/baterías continúan después.
- Estado actual: el bloque de voltaje y baterías aparece inmediatamente después del encendido y antes de testigos, inspección interior/exterior, comunicación y comienzo de instalación.
- Clasificación: desplazamiento / orden pedagógico.
- Impacto: interrumpe la secuencia de recepción y adelanta las consideraciones de preinstalación.
- Recomendación: ubicar el bloque después de «3.1.11. Inicio de la instalación», bajo un encabezado de consideraciones de preinstalación; mantener testigos y funciones en la secuencia de recepción de las págs. 28–29.

### MAN-M3-VIS-004 — numeración interna inconsistente
- Ubicación web: `modulos/modulo3.html`, línea 326, subtítulo «3.1.8.1. Revisión de la Carrocería»; línea 348, «3.1.9.1. Informe de Observaciones».
- Fuente: págs. 30–32 y jerarquía actual del módulo.
- Estado actual: ambos subtítulos usan el número del apartado anterior.
- Clasificación: numeración / jerarquía editorial.
- Impacto: referencias internas confusas.
- Recomendación: alinear con sus apartados contenedores: 3.1.9.1 para carrocería y 3.1.10.1 para informe de observaciones.

### MAN-M3-VIS-005 — composición de la recepción distinta a la página fuente
- Ubicación web: recurso `m3_procedimiento_recepcion_vehiculo.webp` (842×1264), asociado a la aproximación con el cliente.
- Fuente: página 23, que muestra dos fotografías independientes (acercamiento/saludo y entrega de llaves).
- Estado actual: la web utiliza una infografía vertical de cuatro paneles con textos y fotografías. Incluye imágenes relacionadas con la fuente, pero su composición y número de pasos visuales difieren.
- Clasificación: composición / ampliación visual.
- Impacto: posible divergencia entre dos pasos de la fuente y cuatro acciones visuales en la infografía web.
- Recomendación: contrastar con Word Parte III antes de alterar el recurso. No retirar textos ni paneles sin comprobar que no aporten contenido fuente válido.

### MAN-M3-VIS-006 — figuras de testigos y habitáculo
- Ubicación web: sección de verificación de testigos y funciones, antes de `#m3-inspeccion-interior-vehiculo`.
- Fuente: págs. 28–29.
- Estado actual: se encuentran `m3_testigos_tablero_compacto.webp`, el indicador EPC, el diagrama del habitáculo y las imágenes de funciones/controles. El EPC es un complemento adicional; no aparece en el conjunto de siete testigos de la página 28.
- Clasificación: correspondencia gráfica / ampliación.
- Impacto: no se observa omisión de los siete testigos principales; el EPC debe mantenerse claramente diferenciado del Check Engine.
- Recomendación: conservar la distinción semántica EPC/Check Engine y revisar alineación/tamaño en captura de producción.

### MAN-M3-VIS-007 — inspección interior, exterior y comunicación
- Ubicación web: `#m3-inspeccion-interior-vehiculo`, `#m3-inspeccion-exterior-vehiculo`, `#m3-comunicacion-resultados-cliente` y `#m3-inicio-procedimiento-instalacion`.
- Fuente: págs. 30–32.
- Estado actual: las figuras de interior (imágenes 16–19), el par exterior (21–22) y la fotografía de comunicación (23) están referenciadas. La imagen de comunicación coincide visualmente con la fotografía de la página 32. La figura 19 agrupa los dos diagramas de asiento/herramientas en un solo recurso compuesto.
- Clasificación: cotejo gráfico.
- Resultado: correspondencia visual observada en las fuentes revisadas; dimensiones individuales de los objetos en el PNG de página: no disponibles.

### MAN-M3-VIS-008 — baterías serie/paralelo
- Ubicación web: bloque de baterías, figuras `m3_baterias_serie_fuente.jpeg`, `m3_baterias_paralelo_fuente.jpeg` y dos recortes de `m1_inspeccion_de_vehiculo_8.png`.
- Fuente: página 33.
- Estado actual: los diagramas serie y paralelo están en el orden correcto y la fotografía compuesta se divide en dos figuras con recortes específicos y pies individuales.
- Clasificación: cotejo gráfico.
- Resultado: correspondencia observada con los dos diagramas y las dos fotografías de la fuente. QA focalizado reporta una columna en 390/768/1366 px, cero imágenes rotas, cero alt ausentes y cero overflow; las capturas requieren reconciliación de procedencia antes de usarse como prueba visual global.

### MAN-M3-VIS-009 — diferencia de criterio y figuras de probador de línea
- Ubicación web: bloque «Verificación del voltaje en la cabina», línea de texto que prohíbe determinar voltaje por el brillo del probador.
- Fuente: página 34, que muestra dos fotografías comparativas de brillo del probador.
- Estado actual: las dos fotografías comparativas no están presentes en M3; la web advierte que no se determine el voltaje por el brillo del probador.
- Clasificación: omisión visual / discrepancia técnica.
- Impacto: existe una contradicción documentada en `Registro_maestro_tareas_planes.md` entre la interpretación de M3 y el uso del brillo como referencia aproximada en M5.
- Recomendación: mantener el hallazgo abierto y solicitar decisión técnica. No incorporar las figuras ni cambiar el texto por suposición; conservar la advertencia vigente hasta resolver la contradicción.

### MAN-M3-VIS-010 — relé y contenido de coaxial/fibra óptica
- Ubicación web: imagen de relés en M3; texto breve sobre coaxial/fibra en M4; figura `m5_cable_coaxial_fibra_optica.webp` en M5.
- Fuente: página 35.
- Estado actual: el relé está presente en M3; las definiciones breves aparecen en M4 y la figura comparativa con explicación ampliada aparece en M5.
- Clasificación: distribución entre módulos.
- Impacto: el contenido no está perdido, pero la figura no está junto a la mención breve de M4. La explicación ampliada de M5 aporta contexto propio.
- Recomendación: conservar trazabilidad y revisar la continuidad M4→M5; no duplicar la figura sin una decisión editorial.

### MAN-M3-VIS-011 — QR y video
- Fuente: páginas 23–35.
- Estado actual: no se identifica QR ni instrucción de escanear un código para abrir video en estas páginas; M3 tampoco contiene QR ni reproductor YouTube.
- Resultado: no aplica conversión de QR a reproductor en M3. La regla se verificará en el módulo donde aparezca cada QR.

## Estado por secciones fuente

| Fuente | Resultado del cotejo |
|---|---|
| p.23 | Infografía web de recepción; composición distinta, requiere contraste Word |
| p.24 | Infografía de identidad presente |
| p.25 | Infografía de aseguramiento presente |
| p.26 | Infografía de inspección visual presente |
| p.27 | Omisión confirmada de siete figuras del procedimiento de encendido |
| p.28 | Testigos, diagrama del habitáculo y advertencia presentes; EPC es adicional |
| p.29 | Imágenes de funciones y controles presentes |
| p.30 | Imágenes de inspección interior presentes |
| p.31 | Dos figuras de inspección exterior presentes |
| p.32 | Comunicación e inicio de instalación presentes |
| p.33 | Diagramas y fotografías de baterías presentes |
| p.34 | Figuras comparativas del probador omitidas; discrepancia técnica abierta |
| p.35 | Relé en M3; texto y figura de cables distribuidos en M4/M5 |

## Pendientes y límites

- Capturar el HTML productivo del HEAD auditado a 390/768/1366 px y reconciliarlo con los artefactos existentes; no usar capturas que no correspondan al DOM de la revisión.
- Confirmar en Word Parte III la composición de recepción de la página 23 y la procedencia de los recursos de encendido.
- Registrar dimensiones renderizadas de figuras web en navegador; no inferirlas desde el tamaño original del archivo.
- Resolver la discrepancia de probador de línea mediante decisión técnica.
- La revisión M3 no implica aprobación global del módulo ni cierre de navegación lateral.


## MAN-M3-VISUAL-001 — implementación aplicada / 2026-12-08

- Commit de implementación: `fcbf55c4c6272ad73926016117761ba212788bf1`; commit base documental: `a76de9f0e816265877f5300a9ae600ce64d29ac9`.
- Respaldos Git exactos previos: HTML `6bd913ba32d93682a21bb48dabbdf6c82c846f4d`; CSS `14553585905b1c50563589c2eba33ce1feb9607f`; QA `bba9709744d01a396e68bc78877b2e58b6bc6b08`.
- Implementado: mapa de ocho nodos INICIO→01–06→FIN; conectores horizontales en escritorio y secuencia vertical en tablet/móvil.
- Implementado: siete figuras del procedimiento de encendido p.27, con diagrama C1 y tabla de posiciones en HTML accesible.
- Implementado: bloque de voltaje/baterías/relé trasladado detrás del inicio de instalación, bajo 3.2 Consideraciones de preinstalación.
- Implementado: numeración 3.1.9.1 y 3.1.10.1.
- QA focalizado ampliado para verificar flujo, figuras, tabla, orden de secciones y comprobaciones existentes de baterías en 390/768/1366 px. Ejecución pendiente.
- Pendiente: revisar captura del HTML productivo, corregir defectos visuales si aparecen y completar Code Review.
- No se modificó la discrepancia técnica del probador de línea ni los módulos 1/2, las fuentes o la rama main.


## QA visual Chromium — run 48122172036 / 2026-12-08

- Artefacto: `qa-m3-battery-sequence-422` (`16193859289`), commit probado `fcbf55c4c6272ad73926016117761ba212788bf1`.
- Resultado automatizado: PASS en 390, 768 y 1366 px; 39 imágenes, 0 rotas, 0 alt ausentes, 0 overflow, 0 errores JS/consola.
- Comprobaciones nuevas: 8 nodos en orden INICIO→01–06→FIN; 7 figuras de encendido cargadas una vez con alt; tabla de cuatro posiciones; preinstalación después del inicio de instalación; baterías serie antes de paralelo.
- Inspección de capturas: el flujo se ve conectado y ordenado. Se detectaron dos defectos visuales que el primer test no comprobaba: el badge «INICIO» se partía en dos líneas y los pasos de encendido conservaban dos columnas en móvil por una regla CSS posterior que sobrescribía la nueva regla responsive.
- Acción: corregidos ambos puntos en CSS y ampliada la prueba para verificar que el badge no se desborde y que los pasos se apilen en 390 px. El re-test está pendiente.


## Refinamiento visual posterior a QA — 2026-12-08

- La captura Chromium confirmó el flujo de ocho nodos y la presencia de las siete figuras; el badge INICIO se partía en dos líneas y los pasos de encendido permanecían en dos columnas en 390 px por una regla CSS posterior.
- Ambos defectos se corrigieron en el CSS: badge de 44 px y pasos en una columna móvil. La prueba ahora incluye aserciones explícitas para ambos aspectos; pendiente re-ejecución.


## QA productivo reconciliado y Code Review — 2026-12-08

- Re-test de flujo y baterías: PASS en 390, 768 y 1366 px; artifact `qa-m3-battery-sequence-427`, ID `16197344574`, commit probado `80c19f7f4b839467ca447f1eb878eb733225b00f`.
- Reporte: 39 imágenes en la página, cero imágenes rotas, cero alt ausentes, cero overflow y cero errores JS/consola. Las siete figuras de encendido aparecen una vez, cargan y conservan alt descriptivo; el flujo contiene INICIO→01–06→FIN; los pasos se apilan a una columna en móvil; preinstalación sigue después del inicio de instalación.
- Las capturas del artefacto se generan desde el checkout del commit indicado y muestran los recursos que el HTML productivo referencia. La discrepancia de procedencia del artefacto antiguo `16193502192` queda reconciliada para la revisión actual; no se reutiliza como evidencia del HEAD presente.
- Revisión de código: cambios productivos limitados a M3, CSS específico y opt-out acotado de `image-layout.js`; M2 HTML no cambió. El cambio de agrupamiento se verificó con M2 Chromium PASS en ocho anchos y siete galerías/18 figuras.
- HTML5 conformance PASS y GitHub Pages build/deploy PASS.
- Hallazgos residuales: MAN-M3-VIS-005 requiere contraste de la composición de recepción con Word Parte III; MAN-M3-VIS-009 conserva la discrepancia técnica del probador de línea y no se modifica sin decisión técnica. La auditoría general no se declara cerrada.


## Alineación de QA general con la estructura vigente — 2026-12-08

- El reporte general `qa-visual-manual-429` registró 84 incidencias: 68 repetidas en M3 por expectativas obsoletas (seis pasos cuando el HTML tiene cuatro, selector EPC anterior, diagrama de referencia contado como paso, alturas rígidas de 100/120/260 px y búsqueda de «manual OEM» solo en el encabezado); una comprobación de tabla tomaba ancho 0 cuando no existía wrapper, aunque la tabla cabía en su padre.
- Se actualizó `scripts/qa/visual-manual.cjs` para reflejar los cuatro pasos y seis imágenes reales, el EPC inline actual, el diagrama separado, las figuras con altura/proporción propias y el texto de la sección completa. La tabla usa el ancho real de su padre cuando no requiere scroll.
- Los párrafos de cuerpo se validan como hijos directos del bloque y con longitud suficiente, excluyendo etiquetas y microtextos de componentes que deliberadamente usan alineación distinta.
- Las tres figuras añadidas a M4 y las figuras de M3/M4 con reglas de tamaño específicas quedan registradas como excepciones explícitas y siguen cubiertas por sus pruebas focalizadas.
- Incidencias restantes del reporte: ocho repeticiones M11 por ausencia de dos imágenes estáticas ST-907; se registran como tarea separada para la auditoría de M11, no se ocultan.



## Implementación MAN-M3-VIS-005 — cotejo con PDF p.23 y recuperación de fotografías — 2026-12-08

- Se utilizó `documentos/fuentes/manual/manual.html` y su página renderizada `manual023.png`, fuente equivalente al Word según la instrucción de continuidad.
- La página 23 presenta dos fotografías independientes: saludo/presentación y entrega de llaves. La versión web anterior usaba una sola infografía de cuatro pasos, con pasos adicionales no presentes en esa página.
- Se sustituyó la referencia a esa infografía por dos recortes SVG separados del recurso original `manual023.png`; cada SVG usa un `viewBox` específico para mostrar únicamente la fotografía correspondiente. El archivo de página fuente no se muestra completo ni se elimina.
- Los recortes quedan asociados a los dos pasos fuente y usan flujo flotante en escritorio y apilado móvil hasta 850 px.
- Se retiraron del apartado «Explicación del Proceso», «Solicitud de Acompañamiento» y la solicitud documental duplicada; la confirmación documental permanece en 3.1.4.
- Commits: HTML `93201e0b078f20527d7f69f38d84ac078b19ef91`; CSS `c4cd2a860d40a3814eef9276d5ba5083796aa22e`.
- Verificación estática: dos SVG, dos referencias al PNG fuente, 54 elementos li y 64 div balanceados.
- QA visual renderizado pendiente: revisar los límites exactos de recorte y el flujo en 390 px/escritorio. No se declara PASS visual.
- El pendiente técnico del probador de línea continúa separado (MAN-M3-VIS-009).



## Resolución MAN-M3-VIS-009 — brillo del probador de línea y fotografías fuente — 2026-12-08

- Se cotejó PDF p.34 y Word `Manual Borrador_parte III.docx`: el texto fuente indica que una luz más tenue podría señalar menor voltaje y una más intensa mayor voltaje, como referencia para seleccionar el relé.
- La redacción web anterior prohibía de forma absoluta usar el brillo como referencia; esa frase contradecía la fuente. Se cambió por una descripción aproximada y se mantiene la medición/verificación con multímetro como control complementario.
- Se recuperaron las dos fotografías comparativas de p.34 mediante SVG inline con viewBox separados sobre `manual034.png`; solo se muestran las fotos, no la página completa. En escritorio se muestran en dos columnas y en móvil se apilan.
- Commits: HTML `896eef681d7eb57bce037af85e8b7c3d8c945c2a`; CSS `c175b59325192a674cf1c9d27d1147dd5caaa003`.
- Resultado: discrepancia de contenido y omisión visual resueltas. QA renderizado de recortes pendiente; no se declara PASS visual.
- Se corrige la atribución anterior: el conflicto era entre la redacción web y la fuente p.34; M5 no contiene una indicación de brillo que requiera cambio.


## Continuidad visual M3 — página 23 y revisión de numeración (2026-12-08)

- Se inspeccionó visualmente documentos/fuentes/manual/manual023.png. La página contiene dos fotografías independientes y en orden vertical: saludo/presentación del técnico y entrega de llaves.
- El HTML vigente conserva dos figuras separadas, cada una dentro del paso correspondiente: m3-source-photo--greeting con viewBox «34 349 430 258» y m3-source-photo--keys con viewBox «38 675 430 220», ambas sobre el PNG fuente completo. La secuencia semántica coincide con la página observada; los límites finales del recorte y el tamaño renderizado aún requieren captura de navegador.
- La página fuente 24 (manual024.png) presenta la identificación del vehículo; se mantiene la correspondencia de la sección siguiente sin afirmar una equivalencia de numeración que no se ha podido leer en el Word.

### MAN-M3-EDIT-001 — numeración duplicada en encabezados
- Ubicación web: modulos/modulo3.html; aparecen dos encabezados de nivel principal con numeración 3.1.3: «Registro de la Orden de Trabajo» y «Aproximación inicial con el cliente».
- Clasificación: posible duplicación de numeración / jerarquía editorial.
- Impacto: índice, referencias y secuencia de lectura pueden resultar ambiguos.
- Estado: ABIERTO. Las imágenes de las páginas 22–24 confirman el orden de formulario, aproximación y confirmación de identidad, pero no muestran por sí solas el texto de numeración del Word. No renumerar ni mover secciones hasta cotejar el encabezado exacto de la Parte III.

- QA visual de los dos SVG: PENDIENTE. No se obtuvo una captura web del HTML actual en escritorio/móvil; por tanto, no se declara aprobado el recorte ni el flujo responsive.


## QA comparativo de recortes fuente — MAN-M3-SOURCE-CROPS-001 (2026-12-08)

- Commit probado: `edcf3951bff45f40ec96d4a5d48ae068ccb40bd1`; run `48162724041` (workflow 477); artifact `qa-m3-image-layout-477`, ID `16217406698`.
- La fuente `documentos/fuentes/manual/manual.html` se renderizó en Chromium: páginas 23 y 34 (`fuentes/manual-023.png`, `fuentes/manual-034.png`). El mismo job capturó las secciones web en 390 y 1440 px.
- Página 23: las dos fotografías fuente (saludo/presentación y entrega de llaves) se corresponden con dos SVG separados, en el mismo orden y contexto. Los `viewBox` son `34 349 430 258` y `38 675 430 220`; en 1440 px se muestran a 430 px de ancho y en 390 px se adaptan a 260 px sin deformación ni overflow.
- Página 34: las dos fotografías del probador se corresponden con los recortes SVG basados en `manual034.png`, conservan el orden y se muestran en dos columnas en 1440 px y apiladas en 390 px.
- Chromium PASS en 320/360/390/430/768/1024/1440 px: cuatro recortes, referencias a los PNG fuente, dimensiones positivas, disposición responsive esperada, cero imágenes rotas, cero alt ausentes, cero overflow y cero errores JS/consola.
- Capturas inspeccionadas: `m3-reception-390.png`, `m3-reception-1440.png`, `m3-tester-pair-390.png`, `m3-tester-pair-1440.png`; identidad y composición de las fotografías confirmadas.
- Estado: QA visual de recortes M3 CERRADO. MAN-M3-EDIT-001 continúa ABIERTO: confirmar la numeración de los encabezados duplicados contra Word Parte III antes de cambiarla. No se modificó HTML/CSS productivo durante esta revisión.


## MAN-M3-EDIT-001 ampliado — numeración y metatexto (2026-12-08)

- La inspección del HTML vigente identifica dos pares de encabezados con numeración duplicada: `3.1.2. Formularios de recepción` (línea 71 aprox.) y `3.1.2. Formulario de Orden de Trabajo` (línea 74); `3.1.3. Registro de la Orden de Trabajo` (línea 109) y `3.1.3. Aproximación inicial con el cliente` (línea 130).
- El texto fuente `Manual Borrador_parte III.docx` estructura el contenido como secciones 9, 10, 11 y 12, no usa la numeración interna 3.1.x; por ello, la correspondencia de jerarquía debe verificarse por tema/orden, no copiar números fuente de forma literal. No renumerar por suposición.
- La sección 3.1.8 contiene una frase que vuelve a numerar un párrafo como «3.1.6.»; no es encabezado, pero debe revisarse si la referencia apunta a la sección correcta.

## MAN-M3-EDIT-002 — metatexto sobre duplicación y fuente (2026-12-08)

- Ubicación: `modulos/modulo3.html`, §3.1.8 «Revisión complementaria del interior», párrafo que comienza «Para evitar duplicar esa lista…» (línea 282 aprox.).
- Texto web: «Para evitar duplicar esa lista, esta sección complementa la revisión con los elementos específicos de preparación indicados en la fuente».
- No se identifica en el texto extraído de Word Parte III; describe una decisión editorial de organización y menciona la fuente, no el procedimiento del técnico.
- Clasificación: metatexto / referencia al documento fuente. Estado ABIERTO para fase de corrección autorizada. Mantener los elementos técnicos de la revisión complementaria; reformular sin aludir a duplicación ni a fuente.


## Reauditoría desde el inicio del M3 — MAN-AUDIT-M1-M12-RESTART-001 (2026-12-08)

### Alcance correcto de fuentes
- Las páginas 14–20 de \`manual.html\` pertenecen a la sección «III - Herramientas y equipamiento técnico», que corresponde al módulo web M5 («Seguridad y herramientas»), no al M3. La correspondencia se confirmó al revisar \`modulo5.html\` y \`scripts/integrar_herramientas_m5.py\`; no se deben mover esas imágenes a M3. Se reservan para la auditoría de M5.
- El alcance visual del M3 comienza en la página fuente 23 («Recepción del vehículo») y continúa hasta la 35. Se revisaron las páginas 23–35 y la captura web completa \`m3-images-1440.png\`.

### Hallazgos de imágenes y método
- La web actual conserva las posiciones de las dos fotos de recepción de la página 23, pero las implementa como dos SVG inline que usan \`manual023.png\` con viewBox \`34 349 430 258\` y \`38 675 430 220\`. Son recortes de la página completa, no archivos originales independientes.
- La web conserva las dos fotos de probador de línea de la página 34, pero las implementa como dos SVG inline que usan \`manual034.png\` con viewBox \`50 908 410 218\` y \`454 908 434 218\`. También son recortes.
- El reporte web previo \`qa-m3-image-layout\`, run \`48162724041\`, artefacto \`16217406698\`: 7 viewports (320, 360, 390, 430, 768, 1024, 1440), sin overflow global, sin imágenes rotas, sin alt vacíos y sin errores de página/consola. Detectó explícitamente los cuatro recortes en \`sourceFigures\` y \`testerFigures\`.
- En la extracción verificada de Word Parte III, \`image19.png\` es la foto de brillo tenue (izquierda en fuente p.34) y \`image18.png\` la de brillo intenso (derecha). Son los originales, no recortes; deben reemplazar los SVG inline conservando el mismo orden y ubicación.
- Las fotos originales de recepción de la página 23 aún deben localizarse en los medios de Word Parte II. Para evitar reutilizar recortes, se añade a \`extraccion-fuentes.yml\` un paso condicionado \`[m3-part-ii-media-full]\` que publica todos los medios originales verificados de Parte II con \`indice.tsv\` y \`contexto_parrafos.tsv\`.
- El resto de imágenes de las páginas 24–33 y 35 está presente en la web y en la posición temática correspondiente; no se detectaron imágenes rotas ni alt ausentes. La auditoría visual detallada de los grupos de encendido, tablero, batería, relé y cableado se continuará antes de cerrar M3.
- No se implementa aún el reemplazo de imágenes: primero se inspecciona el artefacto completo de Parte II y se registra la correspondencia exacta de las fotos de recepción.


## Revisión de QA global y extracción de medios (2026-12-08)

- El workflow \`extraccion-fuentes.yml\` run \`48177912539\` falló en el paso de medios Parte II porque se asumió una carpeta física \`extraccion/Manual_Borrador_parte_II.docx_media\` que no existe en esta ejecución. El artefacto previo de Parte III sí se publicó correctamente. Se corrige el método: tomar las rutas reales desde \`inventario_medios_fuentes.tsv\` y verificar bytes/SHA-256; no depender de un nombre de carpeta supuesto.
- QA responsive global run \`48175178327\`, artifact \`16226320694\`: falló con 181 incidencias repartidas entre módulos; el QA focalizado M2 y los conformance HTML5/CSS permanecen PASS. Las incidencias M3 se usan como diagnóstico, no como verdad automática: se contrastan con la fuente.
- Hallazgos M3 confirmados al comparar páginas 23–35:
  - El grupo 3.1.8 contiene cuatro imágenes en secuencia horizontal; en la captura se muestran solo dos a la vez, mientras la fuente p.30 presenta tres fotos y un bloque de diagramas. Requiere disposición estática que muestre las cuatro.
  - El bloque de baterías repite dos veces \`m1_inspeccion_de_vehiculo_8.png\`, que ya es un compuesto de dos fotos (serie/paralelo). Debe aparecer una sola vez; los diagramas de serie y paralelo deben conservar la disposición conjunta de la fuente.
  - El bloque de p.34 coloca primero las fotos del probador y después tablero/toma/adaptador; la fuente presenta tablero, toma/adaptador y luego probador. Además, las dos fotos del probador son SVG recortados.
  - El par exterior \`_21/_22\` se mantiene vertical porque así aparece en la fuente p.31; la expectativa global de fila horizontal/scroll es incorrecta y debe ajustarse en QA, no en el contenido.
  - Las fotos de recepción p.23 también son SVG recortados de la página completa; falta localizar los originales de Word Parte II.


## M3 — correspondencia visual detallada p.23–35 (2026-12-08)

### Fuente p.23
- El HTML/PDF presenta dos fotografías independientes de recepción. La versión Word Parte II contiene un infográfico de cuatro pasos (\`image14.png\`), no las mismas dos fotografías; por eso no se usará como sustituto.
- Las dos figuras web actuales son recortes SVG de \`manual023.png\`. Se requiere inspeccionar los medios embebidos del PDF para localizar originales independientes. Se añade artefacto \`main-pdf-m3-media\` para páginas 23–35.

### Fuente p.30
- La fuente muestra tres fotografías de inspección interior y un bloque de dos diagramas. La web contiene cuatro recursos, pero los cuatro se agrupan como secuencia horizontal y no quedan visibles simultáneamente.
- Deben pasar a una disposición estática que muestre los cuatro recursos, sin carrusel, scroll ni hint; mantener orden y contexto de la fuente.

### Fuente p.31
- La fuente muestra dos vistas exteriores en columna: frontal y trasera. La disposición vertical de la web es correcta. Retirar la semántica/hint de scroll horizontal y corregir la expectativa del test global que exige una fila.

### Fuente p.33
- La fuente muestra dos diagramas de conexión (serie/paralelo) en una misma fila y, debajo, una imagen compuesta con dos fotografías.
- La web muestra los diagramas en una sola columna y repite dos veces \`m1_inspeccion_de_vehiculo_8.png\`, que ya contiene ambas fotografías. Corregir a dos diagramas en grid de dos columnas y una sola referencia al compuesto fotográfico, sin recortar.

### Fuente p.34–35
- Orden fuente p.34: tablero/indicador, accesorio adaptador, toma, probador de brillo tenue y probador de brillo intenso.
- La web presenta primero los recortes del probador y después tablero/toma/adaptador; reordenar y reemplazar los recortes por los originales Word Parte III \`image19.png\` (tenue/izquierda) y \`image18.png\` (intenso/derecha).
- La fotografía de relé se mantiene bajo «Selección del relé adecuado» en p.35; separar del bloque de medición de voltaje de p.34.
- Los diagramas de cable coaxial/fibra óptica corresponden al módulo M5, donde se encuentra el recurso \`m5_cable_coaxial_fibra_optica.webp\`; no duplicarlos en M3.

### Evidencia de extracción
- Word Parte II completo: run \`48178903017\`, artifact \`16225628971\`. Contiene \`image14.png\` (infográfico de cuatro pasos) y \`image15.png\` (identificación del vehículo); no contiene las dos fotografías independientes del PDF p.23.
- El workflow terminó en failure después de publicar artefactos, por un guard de integración previo: \`integrar_infografia_m3.py\` detectó tres reglas para \`.img-container.img-area-aseguramiento img\` donde esperaba una. No afectó la publicación de \`parte-ii-media-full\`.
