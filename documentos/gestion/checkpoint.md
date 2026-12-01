### MAN-CP-UX-AUD-069 — cotejo de preinstalación, cableado sensible y limpieza
- Fecha: 2026-12-01. Cotejadas diapositivas 4–12 de `Modulo1_Presentacion_3_Pre_Instalacion.pptx` y extractos de `Modulo 1.pdf` con M3, M5 y M7.
- **Voltaje/relé:** M3 contiene inspección de baterías serie/paralelo, verificación en cabina y selección de relé (aprox. líneas 184–207); no es una omisión. El probador de línea aparece como referencia visual de intensidad luminosa, pero M3 lo expresa como indicio de voltaje mayor/menor. No equivale a medición cuantitativa; requiere revisión técnica antes de mantener esa inferencia.
- **Batería:** M5 presenta una regla matizada: no desconectar automáticamente y decidir según procedimiento del fabricante/circuito; también advierte no trabajar energizado cuando el procedimiento exija aislamiento. La diapositiva 4 de PPTX usa un encabezado más absoluto («NO DESCONECTAR… COMO PROCEDIMIENTO GENERAL») y atribuye la necesidad de mantener energía a ciertas identificaciones. Registrar como diferencia editorial/técnica a armonizar, no como ausencia. No sustituir el procedimiento OEM.
- **Cables:** M5 cubre coaxial, fibra óptica, cables comunes y advertencias de conectores amarillos/cables trenzados (aprox. líneas 215–237). M7 vuelve a desarrollar identificación de señales/cables y mediciones, por lo que existe solapamiento entre módulos. La repetición puede ser intencional (prevención vs. procedimiento), pero debe delimitarse para evitar contradicciones.
- **Riesgo M7:** se localiza una instrucción de cortar el cable sospechoso e intentar encender el vehículo como prueba de confirmación de ignición. Se mantiene bloqueada para validación técnica; no se recomienda ejecutarla ni convertirla en instrucción general. Revisar además afirmaciones de señales Push Start y valores eléctricos por modelo.
- **Higiene:** M5 sí describe organización y almacenamiento de piezas durante desmontaje, pero no cubre la lista completa de higiene ni la limpieza final de la fuente. La instrucción de colocar piezas retiradas en asiento trasero debe distinguirse de la prohibición de dejar tornillos/clips/conectores sueltos sobre asientos/tablero. El procedimiento completo de limpieza y entrega sigue sin localizarse.
- **Estado:** auditoría de contenido; sin cambios HTML ni técnicos. Fuentes PPTX consultadas mediante extractos indexados, no inspección visual integral. Validación experta/OEM pendiente para instrucciones eléctricas.
- **Siguiente:** completar el cotejo visual de figuras y secuencias de diapositivas 4–12, revisar duplicaciones M5/M7 y preparar tareas editoriales separadas de los puntos bloqueados por seguridad. Continuar UX013 con validadores estáticos reproducibles sin declarar pruebas de navegador no ejecutadas.


### MAN-CP-UX-AUD-070 — validación estática UX013-A/B
- Fecha: 2026-12-01. Se ejecutaron comprobaciones estáticas sobre index.html, M1–M10, los tres scripts JS compartidos y style.css.
- **HTML/semántica:** 89 imágenes en M1–M10; 8 informativas sin alt (M3:2, M4:5, M7:1). 30 botones accordion sin type explícito. No se detectaron IDs duplicados. Se confirmaron 16 hashes locales sin destino en M2/M3/M4/M5/M7/M8/M9.
- **Encabezados:** saltos de nivel detectados en M2, M3, M4, M5, M7 y M8. No se modificó HTML.
- **JavaScript:** los tres archivos compartidos compilaron sin error mediante comprobación sintáctica `new Function`; esto no ejecuta ni valida el comportamiento en navegador.
- **CSS:** llaves balanceadas (balance 0, profundidad mínima 0); comprobación léxica simple, no validador CSS completo.
- **Límites:** no hay validador HTML/CSS, suite ni navegador automatizado configurado en el repo. No se declara conformidad HTML5/WCAG ni prueba responsive, teclado, foco o consola real.
- **Estado:** UX013-A parcialmente ejecutada; UX013-B sintaxis JS estática completada y CSS solo comprobación básica. Sin cambios funcionales.
- **Siguiente:** revisar reglas responsive/overflow y recursos, localizar validador HTML/CSS disponible y continuar el cotejo visual de figuras; mantener los 16 hashes, alt y type como tareas atómicas pendientes.


### MAN-CP-UX-AUD-071 — responsive CSS y comportamiento de foco
- Fecha: 2026-12-01. Revisión estática de `assets/css/style.css` y `assets/js/navigation.js`.
- CSS incluye breakpoints a 700, 760, 850 y 851–1100 px; el layout cambia de dos columnas a una columna en <=850 px y el menú lateral pasa a panel fijo. Imágenes usan max-width 100%; tablas tienen width 100%, pero no se localizó regla explícita de overflow horizontal para tablas.
- Existe media query `prefers-reduced-motion: reduce` para `scroll-behavior:auto` y transiciones; sin embargo, navigation.js solicita `scrollIntoView({behavior:"smooth"})` explícitamente. No se garantiza que la preferencia del sistema suprima ese desplazamiento JS.
- El cierre por Escape y por toggle restaura foco al control; cierre por clic exterior y selección de enlace llaman `closeMenu()` sin restaurar foco. El control manual de Tab solo actúa cuando el foco está exactamente en el primer/último elemento; no constituye una prueba de diálogo modal ni garantiza contención completa del foco.
- **Límites:** inspección estática; no se ejecutaron viewports 320/375/768/851/1280 px, lector de pantalla, teclado real ni pruebas de overflow. No se declara responsive validado.
- Sin cambios CSS/JS. Siguiente: preparar correcciones atómicas de reduced-motion y restauración de foco; revisar tablas a 320/375 px y verificar menú con navegador real. Continuar auditoría de figuras.


### MAN-CP-UX-AUD-072 — inspección visual de figuras de preinstalación
- Fecha: 2026-12-01. Se convirtieron y revisaron visualmente las diapositivas 4–12 de `Modulo1_Presentacion_3_Pre_Instalacion.pptx` y las páginas impresas 35–37 de `Modulo 1.pdf` (páginas PDF 15–17).
- **Voltaje/baterías:** diapositiva 5 muestra conexiones serie/paralelo; M3 incluye `m1_inspeccion_de_vehiculo_8.png`, concordante con ese tema. Diapositiva 6 muestra tablero, toma de encendedor y probador de línea; M3 contiene el texto de esos métodos, pero no se localizó una figura específica equivalente en la secuencia (la referencia `m1_inspeccion_de_vehiculo_9.png` no existe en el árbol). Diapositiva 7 muestra selección de relé; M3 incluye `m1_inspeccion_de_vehiculo_10.png` con relés.
- **Cableado:** PDF p.35 incluye fotografía de coaxial y esquema comparativo coaxial/fibra óptica. M5 explica ambos tipos, pero sus imágenes 7/9/10 cubren arnés, conectores amarillos y conductores trenzados; no se localizó en `assets/images` un recurso con nombre/tema identificable como diagrama coaxial-fibra ni una figura web equivalente inequívoca. La explicación textual está presente; la correspondencia visual queda parcial.
- **Señales sensibles:** PDF p.36 muestra conector amarillo y cables entrelazados; M5 incluye `m2_prevencion_de_corto_circuito_9.png` y `_10.png`, cuyos alt describen esos dos motivos. Correspondencia temática confirmada por la referencia/alt, no inspección directa del PNG web.
- **Higiene/entrega:** diapositivas 11–12 y PDF p.37 contienen secuencia completa de protección, orden, retiro de residuos, limpieza y revisión final. No se localizó sección ni figuras de higiene/limpieza equivalente en M1–M10; sigue como brecha confirmada por cotejo de texto e inspección visual de fuente.
- **Estado:** inspección visual de fuente completada para estas páginas/diapositivas; no se inspeccionaron visualmente los PNG web porque no se materializaron. Sin cambios de imágenes ni HTML.
- **Siguiente:** inventariar recursos web sin uso y verificar candidatos visuales de diagramas; decidir si se recupera la figura original de coaxial/fibra y si higiene/limpieza se integra editorialmente. Mantener validación técnica de batería/cables por separado.


### MAN-CP-UX-AUD-073 — inventario de activos visuales y alt faltantes
- Fecha: 2026-12-01. Se compararon 84 activos de imagen en `assets/images/` con referencias src/href de index.html y M1–M10.
- 82 activos únicos están referenciados; 2 no se encontraron referenciados: `intro_manual_borrador_i_1.png` y `tracklink_logo.png`. No se propone eliminarlos sin verificar dependencias CSS/JS/documentación y su función histórica.
- Se detallaron las 8 imágenes informativas sin atributo alt: M3 líneas 281 (`m1_inspeccion_de_vehiculo_21.png`) y 284 (`m1_inspeccion_de_vehiculo_22.png`); M4 líneas 126 (`m2_empalmes_3.png`), 152 (`m2_empalmes_6.png`), 204 (`m2_uso_de_terminales_remachables_2.png`), 219 (`m2_uso_de_terminales_remachables_4.png`) y 228 (`m2_uso_de_terminales_remachables_7.png`); M7 línea 157 (`m2_configuracion_del_relee_4.png`).
- No se inspeccionaron visualmente los ocho PNG en esta pasada; no se redactan alt por inferencia del nombre de archivo.
- **Estado:** inventario estático; sin eliminación ni cambios de alt. Siguiente: inspeccionar individualmente los ocho PNG, redactar alt descriptivo basado en contenido visual y verificar los dos activos no referenciados antes de cualquier limpieza.


### MAN-CP-UX-AUD-074 — cotejo visual recepción e inspección
- Fecha: 2026-12-01. Inspeccionadas visualmente diapositivas 5–13 de `Modulo1_Presentacion_2_Recepcion_e_Inspeccion.pptx` y cotejadas con M2/M3.
- **Área de trabajo:** diapositiva 5 presenta vehículo estacionado, apertura de puertas, ausencia de tránsito/personas, inactividad y capacidad de encendido. M2 contiene indicaciones de espacio alrededor del vehículo y apertura de puertas; la correspondencia es parcial, ya que no se localizaron todos los cinco criterios como lista equivalente.
- **Interior/pertenencias:** diapositiva 6 enumera tablero, paneles/cubiertas, empaques de puertas, asientos/alfombrado, consola, techo, palanca y parabrisas. M3 imágenes 16–19 ilustran habitáculo, tablero/asientos y elementos de herramientas; el texto no explicita empaques, techo ni palanca. Diapositiva 7 añade pertenencias, daños/faltantes y evidencia; M3 tiene el paso genérico «Registro Fotográfico y Firma de Conformidad» y registro de anomalías, pero no desarrolla inventario de pertenencias ni evidencia fotográfica como procedimiento.
- **Encendido:** diapositiva 8 exige transmisión en neutral o P según tipo. M3 solo explicita neutral para mecánicos; CP-067 permanece vigente. La fuente PDF mantiene discrepancia Smart Key (una/dos pulsaciones); no se resuelve por la presentación visual.
- **Testigos/funciones:** diapositivas 9–10 se corresponden temáticamente con M3 imágenes 11, 14 y 15 y su texto de registro; no se clasifican como ausentes.
- **Interior/exterior:** diapositiva 11 se corresponde parcialmente con M3 imágenes 16–19 y texto; diapositiva 12 con imágenes 21–22 y texto de carrocería/luces/componentes externos. Las dos imágenes exteriores siguen sin alt (MAN-UX-IMG-073).
- **Comunicación:** diapositiva 13 se corresponde con M3: informar observaciones, solicitar contacto, firma y autorización de inicio.
- **Estado:** revisión visual de fuente completada; no se modificó M2/M3 ni imágenes. PNG web no se inspeccionaron individualmente.
- **Siguiente:** revisar en M2 los criterios restantes de seguridad del área y definir si el paso de pertenencias/evidencia requiere ampliar M3; mantener pendiente validación de transmisión y Smart Key por fuente OEM.


### MAN-CP-UX-AUD-075 — navegación global, rutas y ciclo de hash
- Fecha: 2026-12-01. Revisión estática completa de `assets/js/navigation.js`, index.html y M1–M10.
- **Rutas:** en index el script construye enlaces `modulos/moduloN.html`; dentro de un módulo usa `moduloN.html` relativo a `/modulos/`. Los diez destinos existen en el árbol. El fetch maneja respuesta no OK/excepción y presenta aviso `role=status` con módulos no cargados.
- **Hash/historial:** genera IDs deterministas para acordeones, procesa hash inicial, `hashchange` y `popstate`; usa `pushState` y llama manualmente a navegación para hash de la página actual. Revisión de código, no prueba real de recarga/atrás/adelante.
- **Hallazgo de foco:** al seleccionar un enlace del TOC, el manejador llama `closeMenu()` sin restaurar foco. Si el destino es un acordeón de la misma página, el sidebar móvil se oculta y el foco puede permanecer en el enlace oculto; la función desplaza la vista pero no enfoca el destino. Clic exterior también cierra sin restaurar foco si el elemento pulsado no recibe foco.
- **Estado:** las rutas están presentes y los manejadores de hash/historial están implementados; interacción/fetch real sigue sin validar. Sin cambios JS.
- **Siguiente:** diseñar cierre accesible con foco trasladado al destino en navegación interna (o al toggle si corresponde), comprobar hash directo, recarga, atrás/adelante y fetch fallido con navegador real. No modificar la rama base.


### MAN-CP-UX-AUD-076 — contraste de colores de texto principales
- Fecha: 2026-12-01. Se calcularon relaciones de contraste de muestras de colores declarados en `assets/css/style.css` mediante fórmula WCAG sRGB.
- Texto principal #25282b sobre fondo #f3f4f5: 13.46:1; texto sobre superficie blanca: 14.82:1; texto muted #646a70 sobre blanco: 5.47:1; heading #3f454b sobre blanco: 9.70:1; enlace #333b42 sobre blanco: 11.38:1; texto blanco sobre botón #454b50: 8.84:1; texto de advertencia #51452f sobre #faf7ef: 8.75:1.
- Muestras calculadas superan 4.5:1 para texto normal. No se verificaron todos los estados hover/focus/disabled, colores dinámicos, imágenes, ni cada combinación de componentes.
- **Estado:** muestreo estático favorable; no equivale a auditoría WCAG completa ni reemplaza inspección visual/lector de pantalla. Sin cambios CSS.
- **Siguiente:** completar verificación de contraste de estados interactivos y componentes secundarios; después pruebas de teclado/lector de pantalla cuando haya navegador real.


### MAN-CP-UX-AUD-077 — detalle de jerarquía de encabezados
- Fecha: 2026-12-01. Se registraron ubicaciones y niveles de los saltos h1–h6 detectados en seis módulos.
- M2: h1 línea 25 → h3 línea 62.
- M3: h1 línea 25 → h3 línea 36; además, h4 de líneas 101, 141, 237, 275 y 295 contienen en algunos casos varios títulos/subtítulos o texto explicativo en el mismo elemento.
- M4: h1 línea 25 → h3 línea 38.
- M5: h1 línea 25 → h4 línea 38; herramientas/materiales se presentan como h4 sin niveles h2/h3 intermedios.
- M7: h1 línea 25 → h3 línea 43.
- M8: h1 línea 25 → h4 línea 35.
- El h2 «Contenido del manual» del sidebar aparece antes del h1 principal en cada módulo; revisar orden de lectura/landmarks con lector de pantalla, no solo cambiar niveles de forma mecánica.
- **Estado:** diagnóstico estático detallado; sin cambios HTML. Siguiente: proponer mapa semántico por módulo y separar encabezados de texto explicativo antes de editar; validar con lector de pantalla.


### MAN-CP-UX-AUD-078 — destino de enlaces «Volver al Índice»
- Fecha: 2026-12-01. Se rastrearon las 19 referencias `href="#intro_manual_borrador_i"` en M1–M10 y el destino del portal index.
- M1 contiene el ID `intro_manual_borrador_i` y sus 3 enlaces resuelven localmente. M2 (3), M3 (1), M4 (4), M5 (4), M7 (1), M8 (1) y M9 (2) suman 16 enlaces sin destino en su propio documento.
- El portal `index.html` no contiene ID `contenido-manual` ni `intro_manual_borrador_i`; el selector CSS `#contenido-manual` existe pero no tiene elemento correspondiente. Por tanto, no debe proponerse `../index.html#contenido-manual` sin crear/verificar ese destino.
- **Decisión pendiente:** determinar si «Volver al Índice» debe abrir el portal principal `../index.html`, dirigir a la introducción del módulo o usar un ancla estable nueva. La etiqueta actual sugiere índice principal, pero no se cambia sin definir destino único.
- **Estado:** hallazgo de navegación confirmado; sin cambios HTML/CSS. Siguiente: definir destino canónico, actualizar enlaces de forma atómica y validar navegación/historial.


### MAN-CP-UX-AUD-079 — secuencia de recepción y orden de trabajo
- Fecha: 2026-12-01. Cotejadas visualmente las seis diapositivas de `Modulo1_Presentacion_1_Protocolo_y_Orden.pptx` y las diapositivas 2–8 de presentación 2 con M3.
- **Orden/formulario:** presentación 1 detalla datos de cliente, vehículo, instalación y técnico; M3 contiene explicación e imágenes de formulario. Correspondencia general localizada.
- **Identidad:** fuente 1 y presentación 2 enumeran marca, modelo, color, año, placa y VIN. M3 línea aprox. 157 instruye comparar marca, modelo, placa y color; año y VIN no aparecen explícitos en esa lista, aunque puedan figurar en el formulario. Cobertura textual parcial.
- **Flujo:** presentación 2 establece 11 pasos específicos de recepción/inspección. M3 tiene un flujo de seis pasos bajo «Protocolo de Inspección y Recepción», pero incluye «Identificación de Señales y Puntos de Tierra» e «Instalación Eléctrica y Soldadura», que pertenecen a etapas posteriores. Además, el texto subsecuente enumera 1,2,3,4,6,7,8,9,10, sin apartado 5 explícito. Puede ser un flujo general reubicado o un esquema heredado; requiere decisión editorial, no renumerar por inferencia.
- **Caso de discrepancia:** presentación 1 incluye actividad donde placa de orden y vehículo no coinciden y pregunta si debe iniciar instalación; M3 ordena comparar y verificar, pero no desarrolla explícitamente el criterio de detener/escalar ante discrepancia en el bloque revisado.
- **Estado:** diferencias editoriales registradas; no se modificó M3. Siguiente: aclarar alcance del flujo, completar identidad (año/VIN) y criterio ante discrepancia con responsable editorial/técnico.


### MAN-CP-UX-AUD-080 — contenedores de texto vacíos
- Fecha: 2026-12-01. Búsqueda estática de contenedores `.text-block` sin contenido en M1–M10.
- M2: un bloque vacío en línea 300, inmediatamente después de la imagen `m1_modelos_de_gps_y_sus_funciones_11.png`.
- M5: dos bloques vacíos, líneas 166 y 289; uno sigue a la imagen de prevención de accidentes y otro a la secuencia de imágenes de desmontaje.
- No se localizaron encabezados, enlaces o botones vacíos ni imágenes sin src en esta comprobación.
- **Impacto:** marcado/espaciado innecesario y ruido estructural; posible residuo de edición. No se elimina hasta verificar que no funciona como separador intencional.
- **Estado:** análisis estático; sin cambios HTML. Siguiente: revisar efecto visual y retirar únicamente si no cumple función de espaciado.


### MAN-CP-UX-AUD-081 — verificación de rutas locales HTML
- Fecha: 2026-12-01. Se comprobaron 144 referencias locales href/src en index.html y M1–M10 contra el árbol actual de la rama.
- Resultado: 144 destinos existentes; 0 rutas de archivo locales rotas.
- Los fragmentos `#...` se evaluaron por separado; permanecen los 16 enlaces «Volver al Índice» sin destino local registrados en CP-078.
- **Límite:** comprobación estática del árbol; no valida carga HTTP, mayúsculas/minúsculas del servidor, permisos, MIME ni comportamiento del navegador.
- **Estado:** revisión estática de rutas completada; sin cambios. Siguiente: conservar este resultado como línea base y validar en navegador durante UX013-C.


### MAN-CP-UX-AUD-082 — asociación estructural de acordeones
- Fecha: 2026-12-01. Se verificó en M1–M10 la estructura de cada botón `.accordion` y su elemento hermano inmediato.
- Resultado: 30 botones accordion; los 30 están seguidos inmediatamente por un elemento `.panel`. No se detectaron asociaciones botón/panel incorrectas en esta pasada.
- Se mantienen 9 paneles sin ID (M6:3, M7:3, M10:3), por lo que la estructura existe pero `main.js` no puede asignar `aria-controls` a esos nueve casos.
- **Estado:** comprobación estática favorable para asociación estructural; sin cambios HTML/JS. Siguiente: asignar IDs únicos y comprobar relación ARIA después de corrección en navegador.


### MAN-CP-UX-AUD-083 — inicialización de navegación bloqueada por fetch
- Fecha: 2026-12-01. Revisión de orden de ejecución en `assets/js/navigation.js`.
- El callback `DOMContentLoaded` es async y ejecuta `await Promise.all` para obtener los nueve módulos restantes antes de registrar los listeners del botón toggle, TOC, clic exterior, teclado, resize, hashchange y popstate.
- Aunque cada fetch tiene catch y el script muestra un aviso si falla, los controles de navegación no reciben listeners hasta que todas las solicitudes resuelven o rechazan. Una solicitud lenta o pendiente puede retrasar la apertura/cierre del menú y el manejo de teclado/hash.
- **Impacto:** posible demora de interacción inicial, especialmente con conexión lenta o recursos de módulos pesados. No se midió en runtime; hallazgo de secuencia de código.
- **Estado:** análisis estático; sin cambios JS. Siguiente: separar la inicialización inmediata de controles del fetch del índice y renderizar el TOC progresivamente o con timeout controlado; medir con red lenta en navegador.


### MAN-CP-UX-AUD-084 — Pages deployment y límite de pruebas de navegador
- Fecha: 2026-12-01. GitHub Actions run `46705837660` para commit `3787fc127be8aa5cc514ee7b650638af9302dc0d` terminó con conclusión `success` (build/deploy de GitHub Pages).
- El workflow ejecutado se denomina «pages build and deployment»; su éxito acredita publicación, no pruebas UX, HTML, accesibilidad ni JavaScript.
- Se descargó el artifact `github-pages` del run exitoso anterior `46705273337` (commit `eed0e2e61b6fb091159de49f8fb2669ac4940604`) y se extrajo para intentar validar el sitio localmente. La versión contiene el mismo código HTML/CSS/JS; los commits posteriores de este tramo solo actualizan documentación.
- Chromium bloqueó el origen local `127.0.0.1` con el mensaje «Your organization doesn’t allow you to view this site»; el intento con archivo local no permitió completar la carga/automatización. No se sortearon las restricciones del entorno.
- **Resultado:** prueba de navegador no ejecutada; no se reportan mediciones de viewport, navegación, foco, teclado ni consola. UX013-C/D permanecen pendientes de un entorno de navegador autorizado.
- **Estado:** deployment de Pages exitoso; validación UX sin ejecutar. Sin cambios funcionales.


### MAN-CP-UX-AUD-085 — landmarks y metadatos básicos
- Fecha: 2026-12-01. Revisión estática de index.html y M1–M10.
- Las once páginas declaran `lang="es"`, meta viewport, title único, un `main`, un `header`, un `footer` y un `aside` con etiqueta accesible; el nav global declara `aria-label="Temas por módulo"`.
- **Resultado:** estructura base de página y metadatos consistentes en 11/11 archivos.
- **Límite:** no confirma orden real de lectura, anuncio por lector de pantalla, visibilidad/foco ni conformidad WCAG. Sin cambios.
- **Siguiente:** validar landmarks y nombres accesibles en lector de pantalla tras resolver issues de foco/encabezados.


### MAN-CP-UX-AUD-086 — consolidación del estado del plan UX013
- Fecha: 2026-12-01. Se actualizó `Plan_implementacion_UX013.md` con estado real de lotes A–F.
- A/B parcialmente ejecutados con análisis estático; C/D/E revisados estáticamente pero sin runtime; F pendiente hasta correcciones y entorno de prueba.
- Se documenta bloqueo de Chromium local por política organizacional y se distingue Pages build/deploy de pruebas UX.
- No se declara aceptación HTML5, WCAG, responsive ni navegador. Sin cambios funcionales.
- Siguiente: continuar auditoría estática restante y preparar backlog de correcciones; luego conseguir entorno autorizado para UX013-C–F.


### MAN-CP-UX-AUD-087 — parser HTML/CSS y syntax check JS
- Fecha: 2026-12-01. Se procesó el artifact Pages del commit `eed0e2e61b6fb091159de49f8fb2669ac4940604`; compare contra rama actual confirma que solo variaron archivos de gestión, no los archivos del sitio.
- `lxml/libxml2 HTMLParser(recover=False)`: 0 errores de parseo en index.html y M1–M10. Límite: no es parser/validador HTML5 de conformidad.
- `tinycss2`: 0 errores de parseo en `assets/css/style.css`.
- `node --check`: 3 scripts JS pasan sintaxis (`main.js`, `navigation.js`, `image-layout.js`).
- **Estado:** validación estática A/B ampliada; no se ejecutó runtime por bloqueo de Chromium local. Sin cambios funcionales.
- Siguiente: conservar validador HTML5 y pruebas de runtime como pendientes; completar revisión semántica/visual y mantener C–F bloqueadas hasta entorno autorizado.


### MAN-CP-UX-AUD-088 — consolidación de backlog MAN-069–087
- Fecha: 2026-12-01. Se actualizó `Consolidacion_prioridades_UX.md` con el estado de fuentes, validación estática y bloqueo de navegador, y se priorizaron hallazgos recientes.
- Se separaron P0 técnicos/OEM, P1 de cobertura editorial y UX funcional, P2 semántica/recursos y P3 regresión/pulido.
- No se implementaron correcciones funcionales. La fase de auditoría sigue abierta por fuentes II–VII y falta de pruebas de navegador autorizadas.
- Siguiente: continuar la auditoría de módulos/recursos y convertir el backlog P1 en tareas atómicas; no iniciar cambios P0 sin aprobación técnica.


### MAN-CP-UX-AUD-089 — densidad y apoyo visual por módulo
- Fecha: 2026-12-01. Se compararon métricas estructurales de M1–M10 (tamaño HTML, acordeones, paneles, imágenes, bloques de texto, tablas, avisos y listas).
- M6: 3 acordeones, 3 paneles, 0 imágenes, 3.3 KB. M8: 1 acordeón, 1 panel, 0 imágenes, 1 tabla de 2 fallas, 2.1 KB. M9: 2 acordeones, 2 paneles, 1 imagen (icono de advertencia), 2.3 KB. M10: 3 acordeones, 3 paneles, 0 imágenes, 2.4 KB.
- M2–M5 son más extensos y visuales (15–27 imágenes por módulo), M7 contiene 7 imágenes; la diferencia de densidad es marcada.
- **Interpretación:** posible desbalance de cobertura/soporte visual en M6/M8/M9/M10, pero no se clasifica como defecto confirmado sin las fuentes completas II–VII. No añadir imágenes ni texto por inferencia.
- **Estado:** diagnóstico estructural; sin cambios. Siguiente: cotejar esos módulos con fuentes originales cuando se recuperen y determinar si su brevedad es intencional o si falta contenido/figuras.


### MAN-CP-UX-AUD-090 — disponibilidad de extracción de fuentes II–VII
- Fecha: 2026-12-01. Se revisó `.github/workflows/extraccion-fuentes.yml`.
- El workflow extrae DOCX/PDF de `documentos/fuentes/`, texto y medios, y publica artifact `fuentes-extraidas`; está configurado con `workflow_dispatch` y push solo cuando cambia el propio archivo del workflow en la rama de trabajo.
- Las herramientas GitHub disponibles en esta sesión permiten lectura y cambios de repositorio, pero no exponen acción de dispatch de workflow. No se modificó el workflow ni se hizo un commit artificial para dispararlo.
- **Impacto:** no se puede ejecutar la extracción de fuentes II–VII desde esta sesión; continúa la limitación documentada en A.
- **Siguiente:** solicitar/usar un canal autorizado para ejecutar manualmente el workflow y descargar `fuentes-extraidas`; luego cotejar los DOCX/PDF con M2–M10 y medios visuales.


### MAN-CP-UX-AUD-091 — inventario real de fuentes del repositorio
- Fecha: 2026-12-01. Se consultó el árbol Git completo de la rama de trabajo.
- Se confirma que los originales II–VII existen en `documentos/fuentes/`: DOCX II (23,084,740 B), III (19,950,742 B), IV (22,324,821 B), V (23,977,682 B), VI (22,243,863 B), VII (12,177,399 B), además de `Manual Borrador.pdf` (13,957,866 B).
- **Corrección de estado:** las fuentes II–VII no están ausentes; el problema es que el conector no permite extraer/leer estos binarios de forma útil. La vía definida es `extraccion-fuentes.yml`, pero falta ejecutar el dispatch.
- Se añadió el inventario y la aclaración a `Consolidacion_prioridades_UX.md`.
- **Siguiente:** ejecutar workflow de extracción por UI/API autorizada, descargar artifact y comparar texto/medios con M2–M10.


### MAN-CP-UX-AUD-092 — profundidad del índice lateral en M3
- Fecha: 2026-12-01. Se cotejó la lógica de TOC (`navigation.js` consulta solo `.accordion`) con la estructura de M1–M10.
- M3 contiene un único acordeón para todo el bloque «7. Protocolo de Inspección y Recepción del Vehículo», con subsecciones internas, 11 bloques de texto y 22 imágenes. El TOC lateral solo ofrece ese único enlace y no permite saltar a los subtemas internos.
- M8 también tiene un solo acordeón, pero su contenido es breve (una tabla); no se clasifica igual de prioritario.
- **Impacto:** navegación profunda limitada y desplazamiento largo dentro de M3, especialmente en móvil.
- **Estado:** hallazgo UX confirmado por estructura/código; sin cambios. Siguiente: definir si se divide M3 en acordeones por etapas o si el TOC incorpora encabezados internos con IDs estables, cuidando no duplicar contenido ni alterar el orden fuente.


### MAN-CP-UX-AUD-093 — reduced-motion también en openSection
- Fecha: 2026-12-01. Se amplió la revisión de movimiento a `assets/js/main.js`.
- La función global `openSection(id)` también llama `panel.scrollIntoView({behavior:"smooth", block:"start"})` sin consultar `prefers-reduced-motion`. Por tanto, el hallazgo de CP-071 no se limita a `navigation.js`.
- La inicialización de acordeones en `main.js` asigna `aria-expanded` y solo establece `aria-controls` si el panel tiene ID; los nueve paneles sin ID continúan sin relación ARIA.
- **Estado:** revisión estática; sin cambios JS. Siguiente: centralizar desplazamiento accesible para navigation.js y main.js y respetar preferencia del sistema en ambos caminos.


### MAN-CP-UX-AUD-094 — verificación de uso de openSection
- Fecha: 2026-12-01. Se buscó `openSection(` en index.html, M1–M10 y los tres scripts compartidos.
- Resultado: solo aparece la definición en `main.js`; no hay invocaciones desde el HTML/JS actual.
- **Corrección de alcance:** el scroll suave de `openSection` no se activa en el flujo actual. Se conserva como deuda preventiva/dead code, no como defecto de runtime reproducido. El uso activo de scroll suave sin reduced-motion está en `navigation.js:navigateToHash`.
- **Siguiente:** decidir en revisión de código si se conserva y adapta `openSection` o se elimina como función sin uso; no priorizarlo sobre el camino activo de navegación.


### MAN-CP-UX-AUD-095 — smoke test HTTP del sitio compilado
- Fecha: 2026-12-01. Se levantó servidor HTTP local sobre el artifact Pages del commit `eed0e2e61b6fb091159de49f8fb2669ac4940604`; compare con la rama actual confirma que solo cambiaron documentos de gestión.
- Index + M1–M10: 11/11 HTTP 200.
- Referencias locales `href/src`: 144/144 HTTP 200; cero fallos.
- **Límite:** smoke test de archivos en artifact local; no prueba el dominio público, ejecución JS, interacción, responsive, foco, consola ni accesibilidad. Chromium sigue bloqueado por política.
- **Estado:** smoke test de rutas/recursos completado; sin cambios de código.


### MAN-CP-UX-AUD-096 — inicio de implementación reduced-motion
- **Fecha:** 2026-12-01. **Rama:** `redesign/manual-ux-2026-11-30`. **Commit base:** `8e9757921bb288a97d7444b8af550adc9e8b00c9`.
- Estado GitHub verificado: rama con 716 commits ahead y 1 behind respecto a main; no se modifica ni sincroniza main.
- Auditoría de `main.js` y `navigation.js` completada. Se confirma que navigation.js es el camino activo de hash/TOC; openSection no tiene llamadas internas localizadas.
- **Decisión:** conservar openSection como función global de compatibilidad y adaptar su scroll junto con navigateToHash.
- **Respaldos exactos:** main.js blob `6841e7e1c419323160f7952dd81b9f97ebf0c160`; navigation.js blob `f53bd7f9faaba5a1ca964a657293b986f7b61295`.
- **Plan:** `Plan_implementacion_UX014.md`.
- **Estado:** checkpoint de inicio; no se modifica código en este commit.
- **Siguiente:** implementar el cambio mínimo en ambos scripts y ejecutar pruebas de sintaxis y comportamiento simulado.

### MAN-CP-UX-AUD-097 — implementación reduced-motion
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: ac7a755df1f53ac301836ad59f7d0bca53e8f4e9.
- Se actualizaron únicamente assets/js/main.js y assets/js/navigation.js: ambos consultan prefers-reduced-motion antes de desplazarse.
- Con reduce se utiliza behavior auto; sin reduce se conserva behavior smooth.
- openSection(id) permanece como función global de compatibilidad.
- Comparación: una sustitución exacta en cada archivo; no cambian los demás flujos.
- Pruebas: compilación sintáctica V8 2/2 PASS; simulación reduce/no-preference PASS.
- Limitación: no se ejecutó navegador real ni prueba de interacción; sigue pendiente de entorno autorizado.
- Siguiente: Code Review del diff y continuar con la tarea de navegación profunda de M3 (MAN-UX-NAV-092).
### MAN-CP-UX-AUD-098 — inicio de navegación profunda M3
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 468432a84bf1540060c3e5984fbdccc2dce7fd85.
- Se verificó que el último commit es MAN-UX-A11Y-097; la rama continúa separada de main y main no se modifica.
- Auditoría de M3, navigation.js y style.css: un acordeón contiene dos h3 y siete h4; el TOC solo indexa acordeones; los headings internos no tienen IDs estables.
- Se define añadir nueve destinos internos, etiquetas data-toc-label y sublista TOC para M3; navigateToHash abrirá el panel ancestro antes del scroll.
- Respaldos: modulo3.html 697f3098379e6728f5a164221a7ae829cb035a29; navigation.js 3503d5013eceb4d0f99fcbaf6fed5a7adb7aaec0; style.css 46a4a3aec90c8ac0a37b2c40ec51ba138dafec7c.
- Plan: Plan_implementacion_UX015.md.
- Estado: checkpoint de inicio; no se modifica código en este commit.
- Siguiente: implementar el TOC secundario y apertura del panel contenedor, probar IDs, destinos y sintaxis.