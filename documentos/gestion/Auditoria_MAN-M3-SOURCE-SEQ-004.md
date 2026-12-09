# Auditoría e implementación — MAN-M3-SOURCE-SEQ-004

- Fecha: 2026-12-09.
- Rama: `redesign/manual-ux-2026-11-30`.
- Alcance: cotejo del Módulo 3 contra `documentos/fuentes/manual/manual.html`, sección V «Recepción del vehículo» (páginas 23–32) y sección VI «Consideraciones pre-instalación» (páginas 32–37).
- Regla aplicada: corregir las omisiones y el orden confirmados; conservar la información adicional mientras no se demuestre que sea duplicada u obsoleta.

## Hallazgos y correcciones

1. **Solicitud de documentos del vehículo — corregido.** En la aproximación inicial faltaba solicitar los documentos con información del vehículo. Se añadió el paso junto a la solicitud de llaves/control, incluyendo revisión vehicular o permiso de tránsito, según la página 23.
2. **Secuencia y numeración — corregido.** «Registro de la Orden de Trabajo» aparecía antes de la aproximación al cliente, aunque su texto indica que se completa después de la instalación. Se trasladó al final de la secuencia de recepción, después de «Inicio del procedimiento de instalación», y quedó numerado como 3.1.15. Se conservaron sus datos y listas.
3. **Verificación de testigos y funciones eléctricas — corregido.** Los contenidos de los puntos fuente 6 y 7 estaban como párrafos sin encabezados propios. Se añadieron los encabezados 3.1.8 y 3.1.9 para hacer explícita la secuencia.
4. **Aspectos y funcionalidades — corregido.** Se incorporó el encabezado 3.1.10 antes de los textos e imágenes de funciones del vehículo, de acuerdo con el punto 8 fuente.
5. **Inspección física interior — corregido.** Faltaban los detalles de la página 30 sobre plásticos/tapas/paneles, estado del parabrisas y polarizado, tapizados, alfombras y ajustes de asientos. Se añadieron como «Condiciones generales del interior» sin retirar la revisión existente de herramientas y llanta de repuesto.
6. **Numeración posterior — corregido.** Se alinearon los apartados de inspección interior, exterior, comunicación de resultados e inicio de instalación con el orden de la fuente. La subsección de informe de observaciones se actualizó a 3.1.13.1 y la revisión de carrocería a 3.1.12.1.
7. **Jerarquía de preinstalación — corregido.** Se identificaron y numeraron la verificación del sistema de baterías, la conexión serie/paralelo, la verificación de voltaje en cabina y la selección del relé como 3.2.2, 3.2.2.1, 3.2.2.2 y 3.2.3.
8. **Contenido de páginas 35–37 — cotejado en módulos destino.** La información de tipos de cables de las páginas 35–36 está presente en M5; el contenido de higiene y limpieza de la página 37 está presente en M6. Se conserva en esos módulos y no se duplica en M3.
9. **Imágenes — verificación estática.** Se comprobaron 40 referencias de imagen en M3, 39 recursos únicos, cero rutas inexistentes y cero IDs HTML duplicados. La imagen `m1_inspeccion_de_vehiculo_23.png` permanece una sola vez después de «Confirmación y firma del cliente» y antes del inicio de instalación. La secuencia de grupos existentes se mantiene: materiales/formulario; recepción e identificación; área e inspección; encendido/testigos; funciones; interior; exterior; comunicación; baterías/voltaje/relé.

## Información conservada y consultas

- Los apartados iniciales de preparación de materiales y formularios, así como el registro de datos de instalación, son contenido adicional respecto de la secuencia V visible en la fuente. No se eliminaron: no se comprobó que fueran duplicados u obsoletos. El bloque de registro se reubicó al final de la secuencia principal por describir una acción posterior a la instalación.
- La fuente de la página 27 contiene instrucciones contradictorias para Smart Key: el texto indica una pulsación y la secuencia ilustrada indica dos. El texto web actual evita fijar un número universal y remite al procedimiento OEM del modelo. Se registra la discrepancia para confirmación editorial/técnica; no se inventa una resolución.
- Las páginas 24–26 del HTML fuente contienen texto principalmente como imagen de página y no ofrecen texto extraíble suficiente para un cotejo literal completo. Se conservaron los bloques e imágenes correspondientes del módulo, pero queda pendiente la comparación visual directa de esas páginas fuente.
- No se ejecutó renderizado en navegador ni inspección responsive durante esta operación. No se declara QA visual aprobado.

## Respaldos y commits

- Respaldo del HTML antes del primer ajuste de secuencia: blob `2c4eb83d75e6a5868de55e1e4e1fdaf427280851`.
- Respaldo antes de incorporar los detalles de inspección interior: blob `9d91617695afc9544d39e71fc1656d4506a86d1b`.
- Commits de implementación: `77dbbcad59d9a5ae8417fab9936347b1aec0b6c2`, `8df0fdc2d7b0e3b35a3473c167f52527eead740f`, `58dceeedb2667a280dd58dfcf397b84f8ea73a59`.

## Estado

- Omisiones textuales identificadas y viables: corregidas.
- Secuencia y jerarquía: corregidas.
- Recursos de imagen: referencias y rutas verificadas estáticamente; comparación visual fuente/web pendiente.
- Pendiente: inspección visual de páginas fuente 23–37 frente al módulo web en escritorio y móvil, y consulta sobre la contradicción Smart Key.


## Auditoría visual — MAN-M3-VISUAL-003 (2026-12-08)

La inspección se realizó sobre las páginas rasterizadas originales `manual023.png` a `manual037.png`, contrastadas con la estructura de `modulos/modulo3.html` y las reglas de `assets/css/style.css` y `assets/js/image-layout.js`. Se inspeccionaron directamente las páginas 23–37; los contenidos de páginas 35–37 que pertenecen a otros módulos se comprobaron como destinos y no se duplican en M3.

| Página fuente | Composición de referencia | Hallazgo en M3/CSS | Corrección aplicada |
|---|---|---|---|
| 23 | Dos fotografías independientes, alineadas a la izquierda y con proporciones panorámicas distintas | Los recortes SVG ya conservaban la zona de cada foto y el tamaño máximo de 430 px. No se detectó una discrepancia que justificara moverlas | Se conserva el orden, recorte y flujo de texto |
| 24 | Infografía vertical de identificación del vehículo, centrada y de gran formato | Reglas globales de imagen y el motor JS podían asignar tamaños dinámicos distintos a las reglas editoriales específicas | Se marca el contenedor como estático y se amplía el límite de presentación a 780 px |
| 25 | Infografía de cinco verificaciones, de gran formato y centrada | Mismo solapamiento de reglas generales/específicas | Se conserva escala proporcional y se evita el redimensionamiento dinámico |
| 26 | Lámina de inspección interior, centrada y de gran formato | Mismo conflicto de tamaño dinámico frente al tamaño editorial | Se marca estática y se aplica el mismo límite proporcional |
| 27 | Cuatro grupos de imágenes en distribución alternada: pasos 1 y 3 a la izquierda; pasos 2 y 4 a la derecha. Los grupos dobles deben conservar dos imágenes en paralelo | Los medios se alineaban siempre a la derecha y los grupos dobles quedaban limitados a 270 px | Se alterna la columna de medios según el paso y se amplía el ancho de los grupos dobles a 500 px; en móvil se apilan sin invertir la secuencia |
| 28 | Lámina compacta de siete testigos, centrada | El ancho máximo de 560 px quedaba por debajo del área ocupada por la lámina en la fuente | Se aumenta el máximo a 640 px y se mantiene la proporción |
| 29 | Composición de funciones del vehículo en láminas amplias | Los paneles podían ocupar todo el ancho disponible del contenedor, sin límite editorial específico | Se limita cada lámina a 760 px, centrada y sin deformación |
| 30 | Tres fotografías de inspección interior escalonadas en diagonal y una composición de diagramas al final | La galería uniforme de dos columnas convertía la distribución fuente en una cuadrícula regular | Se alternan las figuras entre columna derecha e izquierda; la última composición ocupa el ancho de su columna. En móvil se presenta una columna en orden de lectura |
| 31 | Dos fotografías exteriores, una debajo de la otra, con anchos aproximados de 406–430 px | El contenedor de 900 px permitía ampliar las fotografías muy por encima de su escala fuente | Se limita cada figura a 430 px y se conserva la disposición vertical |
| 32 | Fotografía de comunicación con el cliente, pequeña y alineada a la derecha | La figura genérica se centraba y podía adoptar el tamaño común | Se asigna ancho máximo de 360 px y alineación derecha; en móvil queda centrada |
| 33 | Diagramas serie/paralelo con anchos fuente diferentes (aprox. 265 px y 152 px), seguidos de fotografías reales en pareja | La cuadrícula de dos columnas iguales ampliaba el diagrama estrecho y uniformaba proporciones que en la fuente son distintas | Se fijan anchos máximos diferenciados, separación entre diagramas y ancho máximo de 760 px para la composición fotográfica; en móvil los diagramas se apilan manteniendo su escala |
| 34 | Indicador de tablero ancho; adaptador y toma en escala menor; dos fotografías del probador en paralelo | Los cuatro tipos de figura compartían una cuadrícula y un ancho máximo común | Se diferencian los límites: tablero 720 px, referencias pequeñas 300 px y pareja del probador 410 px por imagen |
| 35 | Fotografía de relés en la zona superior derecha; los bloques de cableado continúan en M5 | La imagen de relés en M3 carecía de una regla propia de alineación y tamaño | Se asigna ancho máximo de 260 px y alineación derecha. El contenido de cables permanece en M5 |
| 36–37 | Contenido de tipos de cables y de higiene/limpieza | Estos temas no corresponden al desarrollo de M3 | Se conserva su destino en M5 y M6, respectivamente; no se duplican |

### Conflicto transversal de presentación detectado
Las reglas comunes de `.img-container img` fijan una altura editorial general y `image-layout.js` puede añadir clases y estilos en línea calculados según el ancho del texto. En M3 esto se superponía con reglas específicas de infografías, formularios y testigos. Se añadió `data-image-layout="static"` a los contenedores de esos recursos para que mantengan sus dimensiones CSS específicas. Los grupos anidados de baterías, inspección y voltaje permanecen bajo sus propios contenedores de composición.

### Archivos y respaldos
- `modulos/modulo3.html`: respaldo blob `f1492f184fdc7ab57fc635c148e3cff74fd6c8b2`; blob actualizado `110d4ad921016864912e96f0e9116752432af842`.
- `assets/css/style.css`: respaldo blob `81470f1b1602f8550ff8e1d8522c35bf33ebe3f8`; blob actualizado `292dba2295d7dcfcf67d60c57c4e82f7e70bd9a6`.
- Commits de implementación: `aee4880eec2871802446066c9c4a33c2472c0aba` (CSS) y `eddac2c7f5f601e9024aadb61351a3bb626313b2` (HTML).

### Estado de verificación
- Inspección de las imágenes fuente 23–37: realizada.
- Orden de referencias en M3: se conserva; no se añadieron ni eliminaron recursos.
- Cambios de botones, acordeones y panel lateral: ninguno.
- Renderizado real de M3 en navegador de escritorio/móvil: pendiente de ejecutar; no se declara PASS visual hasta revisar capturas.
- Smart Key: la discrepancia fuente de una/dos pulsaciones permanece abierta y sin modificación.


### Revisión posterior del responsive y primer QA
- El primer QA focalizado de baterías (`48210569119`, job `147985415676`) terminó FAIL en 390, 768 y 1366 px. El script requiere dos columnas para la galería interior y el par de diagramas de batería; la primera versión de la corrección había apilado ambos grupos a un solo carril en móvil. Se ajustó el CSS para conservar dos columnas con anchos proporcionales en todos los viewports.
- La misma lectura del script detectó que el apilado de los pasos impares del procedimiento se había extendido hasta 850 px; se restringió a 700 px para mantener las dos columnas en tablet.
- Commits de refinamiento: `46acbda12d3d5bd27e9b84a8daa46df21db88ecd` (filas explícitas y anchos escalonados), `62b82858a1a09668491fc0866ea9ca6aa5ec33d1` (dos columnas en móvil) y `6fb8081b265f4e73b9d9d7885d0766197858999c` (tablet).
- Estado: la reejecución focalizada está pendiente; el FAIL inicial queda registrado y no se declara corregido hasta obtener PASS.


### Ajuste fino de dimensiones por contexto
- Se afinó la escala de las dos fotografías recortadas de p.23 a un máximo de 410 px; la imagen de comunicación de p.32 a 320 px; la imagen del relé de p.35 a 240 px.
- Se amplió al 48 % la columna de medios de los pasos dobles de encendido para aproximar el ancho de las parejas de imágenes de p.27. Las figuras individuales mantienen un límite de 270 px.
- Commit CSS: `ba85b4e7ad8088af2954512cd3bab93ef5e47626`.
- Estos ajustes requieren la misma revisión renderizada que el resto de la implementación; no constituyen por sí solos un PASS visual.


### QA renderizado y revisión de capturas — 2026-12-08

**PASS — QA focalizado de imágenes M3**
- Run `48211545664`, job `147988749063`: PASS en 7 viewports, 0 incidencias.
- Incluye verificación de imágenes de recepción/infografías, icono EPC y figuras 14–15.

**PASS — secuencia visual y responsive de M3**
- Run `48211545664`, job `147988750499`: PASS en 3 viewports (390, 768 y 1366 px), 0 incidencias.
- 40 imágenes presentes y cargadas; 0 rutas rotas; 0 textos alternativos ausentes; 0 overflow horizontal; 0 errores de JavaScript/consola.
- Se verificó orden de baterías serie → paralelo → fotografías; 2 columnas en diagramas, galería interior, referencias de voltaje y probador; vistas exteriores en columna; secuencia de voltaje en orden; pasos de encendido en 1 columna móvil y 2 columnas en tablet/escritorio.
- Capturas revisadas visualmente: escritorio 1366 px y móvil 390 px. La galería interior conserva la distribución escalonada, las imágenes exteriores mantienen su escala vertical, la fotografía de comunicación y el relé quedan alineados a la derecha en escritorio, y los diagramas de batería mantienen proporciones diferenciadas.

**PASS — conformidad técnica**
- CSS parser/grammar: run `48211244047`, PASS.
- HTML5 conformance: run `48211545705`, PASS.
- axe-core WCAG: run `48211545664`, job `147988749756`, PASS.

**Pendiente global no bloqueante para el alcance M3**
- La suite general `chromium-responsive` del run `48211545664` seguía en ejecución al registrar este checkpoint. El QA específico de M3 y las comprobaciones de accesibilidad ya finalizaron correctamente.


### Conformidad de reglas CSS específicas
- El workflow de extracción `48211545754` detectó una cuarta ocurrencia de los selectores de las infografías de aseguramiento y protocolo interior, por encima de las tres capas previstas por la norma del script.
- Se movió el límite de 780 px a las reglas CSS existentes y se retiró el bloque final redundante. Conteo posterior: tres ocurrencias por selector.
- CSS commit correctivo: `d09cf2a90c052a99249710964aa27ce90183c962`.
- CSS parser/grammar del nuevo CSS: run `48212190295`, PASS.
- La verificación de extracción debe repetirse con un commit HTML posterior para comprobar el estado consolidado; no se atribuye PASS al workflow anterior, que corresponde al CSS previo.


### Revalidación final sobre CSS consolidado
- El commit HTML `19ac0d41957163871f179d2d8389c111e8457f41` activó una nueva ejecución con CSS consolidado.
- `integrar_infografia_m3.py`: PASS; reportó que image16 e image17 ya están integradas con assets y selectores únicos, sin crear commit duplicado.
- `integrar_imagenes_recepcion_m3.py`: PASS; image14 e image15 integradas y validaciones estáticas PASS.
- `integrar_imagenes_seguridad_m3.py`: PASS para las cuatro figuras de pasos de encendido; referencias únicas y alt presente.
- `integrar_imagenes_vectoriales_m3.py`: PASS para las figuras vectoriales convertidas a WebP; referencias únicas y alt presente.
- QA de imágenes M3: run `48212333108`, job `147991426294`, PASS en 7 viewports, 0 incidencias.
- QA de secuencia/composición M3: run `48212333108`, job `147991426147`, PASS en 390/768/1366 px, 0 incidencias.
- CSS parser: run `48212190295`, PASS. HTML5: run `48212333211`, PASS.
- Informe de batería final: 40 imágenes cargadas; 0 rotas; 0 alt ausentes; 0 overflow horizontal; 0 errores JS/consola.
- La ejecución global de extracción terminó FAIL posteriormente en el script de M11 `integrar_st907_sin_pdf.py` («No se encontró figura ST-907 para reemplazo»); el propio script indica que conserva la figura ya validada de M11. No corresponde a M3 ni invalida los pasos M3 anteriores que finalizaron PASS.
- La suite global responsive y axe-core de este último run aún estaban en ejecución al registrar la nota; QA focalizado M3 completado.


### MAN-M3-PAPER-FORMS-001 — auditoría de órdenes tipo hoja (2026-12-08)
- Archivos auditados: `modulos/modulo3.html` (bloques de orden de instalación y orden de trabajo) y `assets/css/style.css` (reglas específicas de formularios y reglas generales de imágenes).
- Hallazgo: las dos hojas compartían un selector de imagen con `width:auto`; la orden de instalación usa un recurso PNG de 429 × 589 px, por lo que se mostraba en su ancho intrínseco y no como una hoja grande en escritorio. Los límites globales de altura también podían reducir la superficie visible de las infografías verticales.
- Respaldo previo: HTML `4166b260b3e983cd2f26af112a90e4bf28cc5a76`; CSS `7c6438543cb786f2797a7dec37686f7d2f675bdb`.
- Corrección HTML: clases separadas `img-orden-instalacion` y `img-orden-trabajo`; se añadió acceso de ampliación a la orden de instalación y se conservó el de la orden de trabajo. Commit HTML `ec214d4c375b3b1a38d003d200efbb0760fad41b`.
- Corrección CSS: hojas blancas centradas, borde y sombra discretos, ancho máximo 780 px y 100 % del ancho útil en móvil; imágenes a 100 % del marco, altura automática y sin límite vertical; enlaces de ampliación visibles. Commit CSS `40c6efc915ba8d93597e21b440fca943dbf2f07e`.
- Recursos originales sin modificación ni recreación. No se alteraron botones, acordeones ni panel lateral.
- Estado de auditoría: revisión estática completada; inspección renderizada de escritorio/móvil y comparación visual final pendientes.


### QA visual final — MAN-M3-PAPER-FORMS-001 (2026-12-09)
- Captura Chromium de escritorio: artefacto `qa-m3-image-layout-570`, viewport 1440 px; revisión directa del recorte de ambas órdenes. Las dos hojas quedan centradas, con fondo blanco, proporción vertical natural, escala grande y enlace de ampliación debajo.
- Captura Chromium móvil: mismo artefacto, viewport 390 px; revisión directa del recorte de formularios. Ambas hojas ocupan el ancho útil del contenido, conservan proporción y no producen scroll horizontal; el enlace de ampliación queda visible.
- La primera hoja (orden de instalación) se amplía desde su ancho intrínseco de 429 px hasta el ancho del marco; la segunda (orden de trabajo) conserva la proporción de su recurso WebP. No se recortan ni deforman.
- QA focalizado M3: workflow run `48214406158`, job `147998436274`, SUCCESS. Informe `report.json`: 7 viewports (320, 360, 390, 430, 768, 1024 y 1440 px), 0 fallos; 0 imágenes rotas, 0 alt ausentes, 0 overflow horizontal y 0 errores JS/consola.
- QA orden de figuras de baterías M3 del mismo run: job `147998436430`, SUCCESS.
- CSS conformance: workflow `48214406136`, SUCCESS. HTML5 conformance: workflow `48214406155`, SUCCESS.
- Evidencia visual: `m3-images-1440.png` y `m3-images-390.png`, dentro del artefacto `qa-m3-image-layout-570`; recortes revisados manualmente en la zona de formularios.
- Estado: implementación y QA visual focalizado de las dos hojas completados. Suite general `chromium-responsive` y axe-core seguían en ejecución al momento del registro; no se atribuye PASS a esas suites.


### MAN-M3-IGNITION-CLARIFICATION-001 — hallazgo resuelto (2026-12-09)
- Hallazgo previo: el paso «Encendido del vehículo» remitía al manual OEM pero no explicaba los tres comportamientos de sistemas Push to Start, por lo que la orientación quedaba incompleta.
- Criterio confirmado por el responsable del proyecto: muchos modelos alcanzan ignición con dos pulsaciones; otros con una; en ciertos modelos el estado solo se alcanza al arrancar el motor.
- Corrección aplicada en `modulos/modulo3.html`: se incorporan los tres escenarios, se mantiene la indicación de seguir el procedimiento del fabricante para la variante exacta y se aclara que, si el estado solo aparece con el motor en marcha, los testigos se comprueban en esa condición.
- Respaldo íntegro previo: blob `aac6e22c683e518904590b4479176799750d4f4f`. Diff previsto y aplicado: sustitución de una oración por una explicación de alcance equivalente; sin modificación de medios, secuencia visual, CSS ni controles.
- Resultado: discrepancia editorial Smart Key resuelta según la aclaración expresa del responsable. No se afirma que todos los modelos sigan el mismo patrón.
- QA posterior al cambio: revisión estática de HTML, unicidad de la frase nueva, preservación de las figuras y controles; inspección visual de navegador no ejecutada en esta operación.


#### Verificación posterior — 2026-12-09
- Commit de implementación: `113b1365a755ebd4cff615dae95c073ce6601229`.
- Revisión estática del párrafo publicado: PASS. Se verificó presencia única de los tres escenarios (dos pulsaciones, una pulsación y activación solo con motor en marcha), referencia al procedimiento del fabricante para la variante exacta y comprobación de testigos.
- Integridad del módulo: PASS. Se conservaron los tres acordeones existentes, el panel lateral y la figura Smart Key; no se modificaron CSS, imágenes ni estructura de controles.
- No se ejecutó una nueva captura visual ni una suite de navegador: el cambio es exclusivamente textual y no altera la presentación. El QA visual M3 anterior sigue siendo válido para los elementos visuales sin cambios.
- Estado: DISCREPANCIA SMART KEY CERRADA. MAN-M3-IGNITION-CLARIFICATION-001 COMPLETADA.


## MAN-M3-IGNITION-FLOW-001 — auditoría del apartado 3.1.7 (2026-12-09)

- Archivo HTML: `modulos/modulo3.html`, sección `#m3-encendido-verificacion-inicial`. La secuencia ya está en una lista ordenada de cuatro pasos y conserva sus recursos, pero la presentación actual alterna columnas de texto/medios y cambia de disposición por breakpoint; no se percibe como un flujo continuo.
- Archivo CSS: `assets/css/style.css`, reglas `.procedure-steps`, `.procedure-steps > li`, `.procedure-step__media` y reglas posteriores MAN-M3-VISUAL-003. Las reglas heredadas alternan las columnas de pasos pares/impares y limitan la altura de imágenes a 180 px. La distribución no enfatiza la progresión vertical ni garantiza escala suficiente para una imagen compuesta.
- Paso 2 contiene dos recursos independientes (selector automático y palanca manual); deben permanecer como alternativas comparables, con proporciones propias.
- Paso 4 contiene la composición `m3_giro_llave_y_testigos.webp` (giro de llave y tablero) y la imagen independiente `m3_boton_start_stop.webp`. La composición doble no debe recibir el mismo ancho reducido que la imagen individual; debe ocupar una fila amplia y la referencia Smart Key otra fila centrada.
- El diagrama `m1_inspeccion_de_vehiculo_7.png` y su tabla de posiciones deben permanecer después de los pasos como referencia complementaria.
- No se detectó necesidad de crear ni sustituir recursos gráficos: se puede resolver mediante estructura semántica existente y reglas CSS específicas.
- Dependencias: estilos globales de `.img-container`, media queries existentes y comportamiento de carga de imágenes. Riesgo principal: cascada CSS heredada que conserva la alternancia en tablet/escritorio.
- Fuera de alcance: modificar controles, acordeones, panel lateral, pasos técnicos, Smart Key o las imágenes originales.


### Resultado de implementación MAN-M3-IGNITION-FLOW-001
- Se reemplazó la alternancia lateral por tarjetas secuenciales verticales con número visible y conector entre etapas.
- La pareja de transmisión automática/manual se conserva en dos columnas equilibradas.
- La composición de llave/testigos ocupa un renglón de hasta 680 px con altura natural; la imagen Smart Key se presenta por separado, centrada y con límite propio de 340 px.
- Los recursos originales y la referencia de posiciones de llave se mantienen; no se sustituyeron imágenes.
- Pendiente: inspección renderizada en navegador. No se declara QA visual hasta contar con captura verificable.


### Verificación final MAN-M3-IGNITION-FLOW-001
- Conteo estático: 4 pasos; referencias a las 7 imágenes del flujo y referencia de llave presentes; no se perdió ni duplicó ninguna de las referencias objetivo.
- Integridad HTML focalizada: elementos `li` y `figure` balanceados; un único identificador de sección 3.1.7.
- Integridad CSS: llaves balanceadas; reglas de flujo limitadas al contenedor de 3.1.7. En móvil, el par automático/manual se apila para evitar miniaturas estrechas.
- Integridad funcional: 3 acordeones y panel lateral conservados; texto de Smart Key y tabla de posiciones intactos.
- Diff revisado: solo el bloque 3.1.7 en HTML y las reglas nuevas del flujo en CSS, además de esta documentación. No se modifican botones ni recursos.
- Límite de QA: no se dispone de navegador/captura renderizada en esta sesión; no se afirma una inspección visual real ni un PASS de navegador.


### MAN-M3-IGNITION-FLOW-002 — ajuste de altura uniforme
- Se cambia la regla de medios del flujo para que todas las imágenes tengan 180 px de altura y ancho automático con `object-fit:contain`. La regla se aplica también a `m3_giro_llave_y_testigos.webp`, evitando que su alto natural difiera del resto.
- El ancho del marco compuesto sigue siendo amplio; la imagen no se recorta ni se estira.


## MAN-M3-IGNITION-EDITORIAL-003 — auditoría del texto y separación de etapas (2026-12-09)

- Fuente visual cotejada: `documentos/fuentes/manual/manual027.png`, página 27 del manual fuente. La página presenta el paso 4 con la secuencia visual de giro de llave y tablero con testigos; el diagrama de posiciones de llave y la referencia Push to Start aparecen como recursos independientes en la zona inferior.
- Hallazgo HTML: el paso 4 concentra en un solo párrafo la posición de ignición, comprobación de testigos, arranque del motor y explicación Smart Key. Esto mezcla acciones distintas y hace que la imagen de llave/testigos no quede asociada únicamente a la comprobación del paso 4.
- Hallazgo editorial: «active el modo de ignición mediante el sistema autorizado para el vehículo» es una instrucción genérica y redundante en el contexto de la llave mecánica mostrada. «Después, arranque el motor siguiendo las indicaciones del fabricante» no describe la acción concreta solicitada para la secuencia con llave.
- Hallazgo estructural: la imagen Smart Key y su explicación comparten actualmente el contenedor de medios del paso 4; no existe un apartado independiente para esa variante.
- Criterio de corrección: paso 4 limitado a «Coloque la llave en posición de ignición» y a la comprobación de los testigos; paso 5 dedicado al arranque del motor con llave en posición Start o botón de encendido; Smart Key trasladado a un apartado independiente, con imagen y explicación propias.
- Dependencias: estilos acotados a `.m3-ignition-flow`, numeración automática de `.procedure-step`, referencia de posiciones de llave y contenido de 3.1.8. Riesgo: duplicar instrucciones de registro de testigos ya desarrolladas en 3.1.8; se conserva la sección existente y no se amplía su alcance.
- Fuera de alcance: imágenes originales, CSS global, otros pasos del módulo, acordeones, botones y panel lateral.


### Verificación MAN-M3-IGNITION-EDITORIAL-003 — 2026-12-09
- Paso 4 limitado a posición de ignición y comprobación de testigos; `m3_giro_llave_y_testigos.webp` queda asociado únicamente a ese paso.
- Se añade paso 5 «Arranque del motor» con la instrucción concreta de girar la llave hasta Start o presionar el botón de encendido.
- La explicación Smart Key/Push to Start y `m3_boton_start_stop.webp` pasan a un bloque independiente, hermano de la lista y separado del paso 5.
- Se elimina la introducción metatextual, se simplifica la instrucción del pedal y se corrige la nota posterior al arranque para retirar la indicación confusa de «apagar el testigo conduciendo».
- Se conserva el diagrama C1, la tabla de posiciones, los recursos originales y los controles del módulo.
- Respaldo íntegro previo del HTML: blob `c4480db6d7e539ebe9a786a5a721dc5cdfc84730`. Blob HTML actualizado: `9cba064a20b49cea2378472623020858be64d528`.
- QA estático PASS en frases objetivo, ausencia de frases retiradas, orden de cinco pasos, separación del bloque Smart Key y asociación de imágenes. QA visual de navegador no ejecutado; no se declara PASS visual.


## MAN-M3-IGNITION-IMAGES-004 — separación de llave y odómetro (2026-12-09)
- Hallazgo: la imagen compuesta `m3_giro_llave_y_testigos.webp` reúne dos vistas en un único archivo; aunque se le asigna altura de 180 px, cada vista ocupa solo una parte del área y se percibe pequeña.
- Recursos nuevos confirmados en la rama: `m3_giro_llave_y_testigos1.jpg` (llave, 621 × 356 px) y `m3_giro_llave_y_testigos2.jpg` (odómetro, 604 × 356 px).
- Requisito: eliminar la composición del paso 4 y colocar la imagen de la llave después de la instrucción de posición de ignición; colocar la imagen del odómetro después de la instrucción de comprobación de testigos.
- Presentación: figuras independientes, centradas, con altura CSS de 180 px, ancho automático, máximo 100% y `object-fit:contain`; mantener la proporción original y el estilo visual de las demás figuras del flujo.
- Alcance: únicamente el paso 4 de `modulos/modulo3.html` y reglas CSS acotadas a ese paso en `assets/css/style.css`; no alterar los otros pasos, el apartado Smart Key, los controles ni el panel lateral.
- Riesgo: el layout compartido puede hacer que imágenes insertadas dentro del contenido afecten el ancho; se encapsulan con clase propia y estilos locales para conservar el comportamiento responsive.


### Implementación MAN-M3-IGNITION-IMAGES-004 — 2026-12-09
- El paso 4 ahora tiene dos bloques de instrucción/figura: «Coloque la llave en posición de ignición» seguido de `m3_giro_llave_y_testigos1.jpg`; y la comprobación de testigos seguida de `m3_giro_llave_y_testigos2.jpg`.
- Se retiró la referencia HTML a la composición `m3_giro_llave_y_testigos.webp` sin borrar el recurso del repositorio.
- Ambas figuras tienen ancho máximo de 340 px, altura fija/máxima de 180 px, ancho automático y `object-fit:contain`, manteniendo la proporción. Estilos acotados a `.procedure-step--ignition`.
- Paso 5, apartado Smart Key, demás pasos y controles conservados.
- Respaldo HTML: blob `9cba064a20b49cea2378472623020858be64d528`; respaldo CSS: blob `dcde8b51a27e3e53e2c7894f6ad841cbfc246585`.
- QA estático: PASS en rutas, orden texto/imagen, ausencia de la imagen compuesta en el paso 4, dimensiones CSS y conservación de paso 5/Smart Key. QA visual responsive pendiente de resultados del workflow.

- Revisión posterior al commit: se verificó y normalizó la separación de línea entre los pasos 4 y 5 para mantener legible el marcado fuente.
