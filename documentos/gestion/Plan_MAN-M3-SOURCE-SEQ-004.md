# Plan de trabajo — MAN-M3-SOURCE-SEQ-004

- Rama: `redesign/manual-ux-2026-11-30`.
- Fuente: `documentos/fuentes/manual/manual.html`, páginas 23–37.
- Destino principal: `modulos/modulo3.html`.

## Alcance y método
1. Cotejar la secuencia de la sección V y VI con encabezados y contenido del M3.
2. Corregir omisiones textuales verificables y jerarquía de apartados.
3. Verificar los destinos de contenidos que fueron distribuidos a otros módulos (cables en M5 y limpieza en M6).
4. Comprobar referencias de imagen, IDs y ubicación estructural.
5. Registrar discrepancias de fuente sin resolverlas por suposición.

## Cambios aplicados
- Restaurar la solicitud de documentos del vehículo.
- Reordenar y numerar el bloque de registro de la orden sin eliminarlo.
- Hacer explícitos los apartados 6, 7 y 8 de la fuente.
- Restaurar los detalles de inspección interior de página 30.
- Alinear numeración de los apartados siguientes y la jerarquía de preinstalación.

## Criterios de aceptación
- Secuencia de temas V/VI respetada.
- Omisiones textuales verificadas incorporadas.
- Contenido ubicado en otros módulos no duplicado.
- Ninguna referencia de imagen rota ni ID duplicado.
- Diff limitado al M3 y sus registros de gestión.

## Pendientes
- Comparación visual directa de las páginas rasterizadas 24–26 y de la secuencia completa de imágenes fuente/web.
- QA renderizado escritorio/móvil.
- Confirmación de la instrucción Smart Key por la contradicción interna de la página 27.


## Fase visual — MAN-M3-VISUAL-003 (2026-12-08)

1. Cotejar las páginas rasterizadas 23–37 en orden y asociar cada composición con sus recursos web.
2. Auditar las reglas globales `.img-container img`, `image-layout.js` y los estilos específicos de M3 para localizar conflictos de dimensiones.
3. Corregir la presentación responsive sin alterar botones, acordeones, panel lateral, contenido textual ni recursos fuente.
4. Aplicar escalas y distribuciones por contexto: imágenes de paso, infografías, láminas de funciones, galería interior/exterior, comunicación, diagramas de batería y referencias de voltaje.
5. Mantener los temas de p.35–37 en sus módulos de destino (M5/M6) y no duplicarlos en M3.
6. Registrar respaldo blob, commit, diferencias y resultados de QA.

### Implementación aplicada
- `assets/css/style.css`: reglas específicas al final del archivo para alternancia de medios del procedimiento de encendido, galería interior diagonal, límites de inspección exterior, comunicación, diagramas de batería, composición de voltaje, funciones y relé.
- `modulos/modulo3.html`: atributos `data-image-layout="static"` para evitar que el motor global sobrescriba las dimensiones específicas; clases de presentación para la foto de comunicación y la imagen del relé.
- Commits: CSS `aee4880eec2871802446066c9c4a33c2472c0aba`; HTML `eddac2c7f5f601e9024aadb61351a3bb626313b2`.
- Auditoría visual documentada en `Auditoria_MAN-M3-SOURCE-SEQ-004.md`, commit `ac56ae3ee0d26bf5eccc0356220f655f061f9b47`.

### Verificación pendiente
- Revisión de renderizado en 390 px y escritorio (aprox. 1440 px), incluyendo carga de imágenes, overflow, proporciones y orden de lectura.
- Comparar capturas reales del módulo con las páginas fuente. No declarar aprobación visual a partir únicamente de la inspección CSS.
- Mantener abierta la consulta Smart Key de p.27.


### Ajustes derivados de QA
- La composición diagonal de p.30 mantiene dos columnas en móvil y tablet, con filas explícitas para impedir que CSS Grid coloque dos figuras en la misma fila.
- Los diagramas de batería conservan dos columnas en todos los anchos, usando una relación proporcional 1.74:1 para evitar que el diagrama estrecho se amplíe como si tuviera el mismo ancho que el primero.
- Los pasos impares de encendido se apilan únicamente hasta 700 px; desde tablet mantienen dos columnas alternadas.
- QA inicial de baterías falló en tres viewports; los ajustes correctivos están en commits `46acbda12d3d5bd27e9b84a8daa46df21db88ecd`, `62b82858a1a09668491fc0866ea9ca6aa5ec33d1` y `6fb8081b265f4e73b9d9d7885d0766197858999c`.
- Retest sobre el último commit y revisión de capturas: pendiente.


### Resultado de validación visual — 2026-12-08
- QA focalizado de imágenes M3: PASS, 7 viewports, 0 incidencias (run `48211545664`, job `147988749063`).
- QA de orden/composición de baterías, inspección, exterior y voltaje: PASS en 390/768/1366 px, 0 incidencias (run `48211545664`, job `147988750499`).
- 40 imágenes cargadas, 0 rutas rotas, 0 alt ausentes, 0 overflow horizontal y 0 errores JS/consola.
- CSS parser, HTML5 conformance y axe-core WCAG: PASS.
- Capturas renderizadas de escritorio y móvil revisadas.
- Implementación y QA focalizado M3: completados. La suite global responsive permanece en ejecución al registrar este estado.


### Revalidación de extracción — 2026-12-08
- Se consolidaron las capas CSS de las infografías para cumplir el límite de tres ocurrencias de selector exigido por `integrar_infografia_m3.py`; los límites de 780 px se trasladaron a las reglas base existentes.
- El parser CSS pasó en run `48212190295`.
- Se ajustó el nombre accesible de la pareja de fotografías exteriores y se generó un nuevo commit HTML para volver a activar extracción y QA M3.
- Commits: CSS `d09cf2a90c052a99249710964aa27ce90183c962`; HTML `19ac0d41957163871f179d2d8389c111e8457f41`.
- Pendiente: extracción PASS y QA visual M3 repetido sobre el estado consolidado.


### Resultado definitivo de revalidación M3 — 2026-12-08
- Integración de infografías y recursos M3: validaciones PASS en los scripts de extracción/integración de M3.
- QA focalizado de imágenes M3: PASS en 7 viewports (`48212333108`, job `147991426294`).
- QA de composición y orden de imágenes: PASS en 390/768/1366 px (`48212333108`, job `147991426147`).
- CSS parser y HTML5 conformance: PASS.
- Se confirmó en capturas que las distribuciones escalonadas y los tamaños por contexto coinciden con la composición fuente; no hay recursos rotos ni desbordamiento horizontal.
- La extracción global falló en una fase posterior ajena a M3 (script M11 ST-907); queda registrada como incidencia separada.
- Estado de M3: IMPLEMENTACIÓN Y QA FOCALIZADO COMPLETADOS. No se avanza a otro módulo en esta intervención.


### MAN-M3-PAPER-FORMS-001 — ejecución de órdenes en formato hoja
1. Separar los contenedores HTML de orden de instalación y orden de trabajo mediante clases específicas.
2. Aplicar marco de papel blanco centrado, ancho máximo 780 px y ancho disponible completo en móvil.
3. Escalar la imagen al marco con altura automática, sin recorte, deformación ni límite vertical.
4. Habilitar ampliación individual para ambos recursos.
5. Comparar el diff contra los blobs de respaldo y verificar que solo se modificaron los dos bloques y las reglas CSS asociadas.
6. Revisar el resultado en escritorio y móvil antes de declarar completada la tarea.
- Implementación: HTML `ec214d4c375b3b1a38d003d200efbb0760fad41b`; CSS `40c6efc915ba8d93597e21b440fca943dbf2f07e`.


### Cierre de implementación MAN-M3-PAPER-FORMS-001 — 2026-12-09
- HTML: clases semánticas para orden de instalación y orden de trabajo y ampliación directa en ambas.
- CSS: hoja blanca centrada hasta 780 px, ancho útil completo en móvil, altura natural y sin límite vertical; proporción original preservada.
- Revisión de diff: cambios acotados a los dos bloques de formulario, estilos dedicados y registros de gestión; sin cambios en botones, acordeones o panel lateral.
- Capturas revisadas manualmente en 1440 px y 390 px desde `qa-m3-image-layout-570`.
- QA focalizado M3 PASS en 7 viewports (run `48214406158`, job `147998436274`); 0 fallos, 0 recursos rotos, 0 overflow horizontal y 0 errores JS/consola. CSS y HTML5 conformance PASS.
- Estado de esta tarea: COMPLETADA. La consulta Smart Key de p.27 permanece como pendiente independiente del Módulo 3.


### MAN-M3-IGNITION-CLARIFICATION-001 — resolución Smart Key (2026-12-09)
- Se amplía el paso de encendido para reflejar los tres comportamientos confirmados por el responsable: dos pulsaciones, una pulsación o modo de ignición disponible únicamente con el motor en marcha.
- El texto instruye consultar el procedimiento del fabricante para la variante exacta y comprobar el estado en el tablero; para el tercer caso, los testigos se revisan con el motor en marcha.
- Se modifica únicamente el párrafo explicativo de «Encendido del vehículo». Se conservan estructura, figuras, botones, acordeones, panel lateral y CSS.
- Respaldo HTML: blob `aac6e22c683e518904590b4479176799750d4f4f`. La discrepancia editorial queda resuelta con la aclaración del responsable; no se presenta como una secuencia universal.
- Estado: implementación aplicada; revisión del diff y comprobación focalizada de HTML/contenido pendientes.


#### Verificación posterior — 2026-12-09
- Commit de implementación: `113b1365a755ebd4cff615dae95c073ce6601229`.
- Revisión estática del párrafo publicado: PASS. Se verificó presencia única de los tres escenarios (dos pulsaciones, una pulsación y activación solo con motor en marcha), referencia al procedimiento del fabricante para la variante exacta y comprobación de testigos.
- Integridad del módulo: PASS. Se conservaron los tres acordeones existentes, el panel lateral y la figura Smart Key; no se modificaron CSS, imágenes ni estructura de controles.
- No se ejecutó una nueva captura visual ni una suite de navegador: el cambio es exclusivamente textual y no altera la presentación. El QA visual M3 anterior sigue siendo válido para los elementos visuales sin cambios.
- Estado: DISCREPANCIA SMART KEY CERRADA. MAN-M3-IGNITION-CLARIFICATION-001 COMPLETADA.


## MAN-M3-IGNITION-FLOW-001 — plan de implementación

1. Convertir la lista existente en una secuencia vertical uniforme, con numeración visual y conectores entre etapas; mantener `ol/li` para conservar semántica y orden de lectura.
2. Presentar el texto de cada etapa antes de sus medios para que el lector comprenda la acción y vea inmediatamente la evidencia visual asociada.
3. Distribuir el par de transmisión automática/manual en dos columnas equilibradas, con imágenes a altura natural.
4. Dar a `m3_giro_llave_y_testigos.webp` una fila de ancho amplio y altura natural; ubicar `m3_boton_start_stop.webp` en una figura independiente centrada. Mantener el diagrama y tabla de posiciones después del flujo.
5. Añadir reglas CSS específicas al bloque de encendido, anulando la alternancia histórica solo dentro de esta sección; no alterar otros procedimientos M3.
6. Verificar estructura, recursos, cascada, media queries y diff contra respaldos. Revisar captura real si existe mecanismo de navegador disponible; de lo contrario, documentar el límite sin declarar QA visual PASS.


### Ejecución MAN-M3-IGNITION-FLOW-001
- HTML actualizado en `modulos/modulo3.html`; CSS específico añadido al final de `assets/css/style.css` y acotado a `.m3-ignition-flow`.
- Se mantiene semántica `ol/li`, cuatro etapas y secuencia de lectura; no se alteran otros procedimientos ni controles globales.
- La composición doble se amplía de forma independiente de la imagen Smart Key.


### Ajuste y QA final MAN-M3-IGNITION-FLOW-001
- En anchos de 520 px o menos, las imágenes de transmisión pasan a una columna para conservar tamaño legible. La composición doble de llave/testigos mantiene ancho completo y altura natural; Smart Key permanece en figura separada.
- Verificaciones estáticas PASS: cuatro pasos, referencias gráficas, estructura de figuras/lista, CSS balanceado, controles y panel lateral preservados.
- La inspección renderizada queda pendiente por falta de un navegador verificable en esta sesión; no se declara PASS visual.


## MAN-M3-IGNITION-EDITORIAL-003 — plan de corrección editorial
1. Dividir el texto actual del paso 4 en dos párrafos breves: posición de ignición y comprobación de testigos; retirar la frase genérica sobre «sistema autorizado».
2. Mantener `m3_giro_llave_y_testigos.webp` como único medio del paso 4.
3. Crear un paso 5 «Arranque del motor» con la instrucción concreta de girar la llave hasta Start o presionar el botón de encendido.
4. Extraer la explicación y la imagen Smart Key a un apartado hermano e independiente del listado de pasos.
5. Mantener el diagrama C1 y la tabla de posiciones después de la secuencia; no alterar controles ni CSS global.
6. Verificar orden, textos exactos, unicidad de imágenes, balance HTML, numeración y diff; no declarar QA visual sin captura real.


### Ejecución y verificación MAN-M3-IGNITION-EDITORIAL-003 — 2026-12-09
- Paso 4: «Coloque la llave en posición de ignición.» y «Antes de arrancar el motor, compruebe que los testigos del tablero se enciendan.»; imagen compuesta asociada a esta etapa.
- Paso 5: «Arranque el motor del vehículo girando la llave hasta la posición Start o presionando el botón de encendido.»
- Smart Key/Push to Start: apartado separado con explicación concisa y fotografía propia.
- Se conserva el diagrama C1 y la tabla. Se retira la introducción metatextual y se limpia la nota confusa posterior al arranque.
- QA estático PASS: frases objetivo, orden de cinco pasos, figura compuesta dentro del paso 4 y figura Smart Key fuera del paso 5; HTML y figuras balanceados.
- QA visual de navegador pendiente; no se declara PASS visual.


## MAN-M3-IGNITION-IMAGES-004 — plan de implementación (2026-12-09)
1. Respaldar `modulos/modulo3.html` y `assets/css/style.css` antes de editarlos.
2. En el paso 4, crear dos bloques de texto/figura: instrucción de llave + imagen 1; comprobación de testigos + imagen 2.
3. Aplicar reglas CSS locales para figuras centradas de 180 px de alto, ancho automático y `object-fit:contain`, con límites adaptables al ancho disponible.
4. Retirar referencia a la composición antigua del paso 4 sin borrar el recurso original del repositorio.
5. Verificar orden, rutas, frases, dimensiones CSS, proporción, responsive y que el paso 5 y Smart Key sigan intactos.


### Ejecución MAN-M3-IGNITION-IMAGES-004 — 2026-12-09
- Se respaldaron los dos archivos antes de editarlos.
- Se sustituyó la figura compuesta por dos figuras independientes dentro del contenido del paso 4, cada una inmediatamente después de su texto relacionado.
- CSS local: ambas imágenes a 180 px de alto, ancho automático, máximo 100%, `object-fit:contain`; figuras con máximo 340 px.
- Verificación estática PASS: nombres y orden correctos, figura compuesta retirada del paso 4, paso 5 y Smart Key conservados. QA visual responsive pendiente.
