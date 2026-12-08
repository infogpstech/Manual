# Verificación de imágenes — M5

- Fecha: 2026-12-08.
- Módulo: M5 — herramientas, materiales y prevención.
- Fuentes cotejadas: manual.html páginas 20, 36–39; inventario de fuentes DOCX/PDF.
- Estado: **REVISIÓN COMPLETADA** para los recursos que permanecen asignados a M5.

## Inventario

- Antes de reubicar las figuras de desmontaje: 33 elementos img / 30 rutas únicas.
- Tras la corrección: 29 elementos img / 26 rutas únicas.
- Todas las rutas restantes existen.
- Los iconos de advertencia con `alt=""` son decorativos y están acompañados por texto.
- No se identificaron QR/YouTube ni reproductores en M5.

## Correspondencia visual

- Las herramientas principales de página 20 (puntas de desarmador, probador de línea, cutter, pelacables, crimpeadora, ratchet, llaves y pinza de corte) están representadas por los recursos de M5.
- La ilustración `m5_cable_coaxial_fibra_optica.webp` corresponde a la figura de página 36 y está ubicada en «Otros materiales utilizados».
- Las imágenes de guantes, ropa de trabajo, protección de superficies, uso de probadores y prevención de cortocircuitos permanecen en el bloque de herramientas/materiales.
- `m5_multimetro_digital.svg` es una ilustración vectorial propia del sitio; se utiliza como apoyo explicativo, no como sustituto de una figura fuente identificada.

## Corrección de ubicación M5 → M6

Las figuras de página 38–39 que muestran el detalle de una moldura, el retiro de una cubierta, el panel de fusibles/conectores y el desmontaje del tablero estaban ubicadas en M5 bajo «Otros materiales utilizados». Por contexto y secuencia fuente corresponden al procedimiento de desmontaje de M6.

Se reubicaron en M6:
- `m2_prevencion_de_corto_circuito_12.png`: detalle del borde y pestaña de moldura.
- `m2_prevencion_de_corto_circuito_13.png`: secuencia de retiro de cubierta.
- `m2_prevencion_de_corto_circuito_15.png`: panel de fusibles y conectores.
- `m2_prevencion_de_corto_circuito_16.png`: secuencia de desmontaje del tablero.

Se mantuvieron en M5 las imágenes de herramientas (incluida la palanca plástica `_14`) y materiales de protección. La imagen de herramientas plásticas `_11` se conserva en M5 y M6 porque sirve tanto para identificar el material como para mostrar la herramienta al iniciar el procedimiento.

## Resultado

- M5 conserva herramientas, materiales, prevención y la figura coaxial/fibra óptica.
- Las cuatro imágenes de procedimiento ya no aparecen bajo «Otros materiales utilizados»; se muestran en el módulo de desmontaje.
- No se modificaron los archivos fuente de imagen ni se alteraron sus proporciones.
- Continuar con QA responsive de M5/M6 y la verificación de imágenes M6.


## Suplemento de QA responsive — run 48062029944 (2026-12-08)

- Fuente de evidencia: artefacto `qa-visual-manual-336`, ID `16167643432`; commit probado `ebfd9a78cb49a4f0b63fe5e9fb55884a977de057`.
- Se revisaron capturas reales de Chromium en 320, 360, 390, 430, 768, 850, 1024 y 1440 px.
- En los ocho anchos: HTTP 200, 29 imágenes cargadas, 0 imágenes rotas, 0 alt ausentes y sin desbordamiento horizontal.
- La prueba específica de M5 verificó el SVG del multímetro, su contenedor en bloque, la leyenda inmediatamente debajo, ausencia de float y ausencia de overflow en los ocho anchos: PASS.
- No se identificaron códigos QR ni iframes de YouTube en M5.

### Hallazgo dimensional pendiente

Cinco iconos de aviso de M5 (líneas 65, 192, 264, 346 y 398 de `modulos/modulo5.html`) se renderizan a 34 × 34 px. Los recursos `warning_icon.png` y `warning_icon1.png` tienen dimensiones naturales 1798 × 1963 px (proporción 0.916:1). El tamaño cuadrado no conserva esa proporción y deforma ligeramente los triángulos. El verificador lo detectó en los ocho anchos. Se registra como corrección pendiente para la fase de implementación posterior; no se modificó HTML/CSS durante esta auditoría.


## Corrección dimensional — MAN-IMG-M5/M6-QA-002 (2026-12-08)

- Se añadieron clases específicas `.warning-icon--m5m6` a los cinco triángulos de M5.
- La regla CSS `height:auto` conserva la proporción original del recurso (1798×1963) manteniendo el ancho de 34 px definido por la regla base. No se modifica la regla global ni la presentación de otros módulos.
- QA responsive posterior pendiente.


## Actualización de proporción de advertencias — 2026-12-08

- La regla global `.warning-icon` se corrigió en el commit `bbec1dd14b71df3ab49025508f8add45483c4ebd` a ancho 34 px y alto automático.
- Las cinco advertencias de M5 ya tenían la clase `.warning-icon--m5m6`; el cambio global conserva la proporción de 1798×1963 y no altera su ancho.
- QA posterior de M5 dentro de Chromium responsive en curso.


## Verificación responsive posterior — 2026-12-08

- La regla `.warning-icon--m5m6` mantiene `height:auto` y la proporción original; la corrección global de `.warning-icon` no altera este override.
- El cotejo de imágenes fuente y el QA responsive general de M5 siguen en ejecución en el workflow `48130173808`; no se declara cierre final de M5 hasta recibir su resultado.

## MAN-M5-CONT-001 — contenido de desmontaje de páginas 38–39 en M5 (2026-12-08)

- Fuente: `documentos/fuentes/manual/manual.html`, páginas 20 y 36–39; página 20 reúne herramientas/materiales, páginas 36–37 continúan identificación de cables e higiene, y páginas 38–39 inician el apartado VII «Instalación» con técnicas de desmontaje.
- Archivo web: `modulos/modulo5.html`, blob `e855d16e7d3e914750d7df07a177a91448904d7e`; `modulos/modulo6.html`, blob `cd28c5746b98da122abd88bb42c9f2d18aed1d3f`.
- Hallazgo confirmado: M5 todavía contiene el bloque textual «Técnicas para desarmar plásticos» y sus apartados 1.1–1.6 (líneas 359–405 aprox.), que corresponden al contenido de páginas 38–39. El bloque incluye uso de herramientas plásticas, identificación de clips/tornillos ocultos, fuerza uniforme, desconexión de conectores y almacenamiento de piezas.
- La auditoría previa trasladó cuatro imágenes de procedimiento de M5 a M6, pero el texto de ese procedimiento continúa en M5. En M6 no se encontraron los encabezados equivalentes ni las frases de los seis apartados al revisar su contenido actual.
- Impacto: división inconsistente entre texto e imágenes; M5 conserva contenido del procedimiento de desmontaje mientras que sus figuras asociadas fueron trasladadas a M6. Además, M6 no presenta todavía el texto fuente correspondiente en el bloque revisado.
- Clasificación: discrepancia de contenido/ubicación entre módulos y fuente; requiere decisión editorial antes de implementación.
- Recomendación: trasladar el bloque textual 1.1–1.6 a M6 junto con las figuras correspondientes, o documentar una justificación explícita si la estructura del sitio pretende separar identificación de herramientas y procedimiento. Evitar duplicarlo en ambos módulos.
- Estado: ABIERTO. No se modificó HTML, CSS, JavaScript ni recursos durante esta auditoría.
- Observación de QA: las cinco advertencias de M5 ya utilizan `.warning-icon--m5m6`; CSS global `.warning-icon` fija ancho 34 px y `height:auto`, por lo que la proporción natural 1798×1963 se conserva. El workflow general `48130173808` tiene el job `chromium-responsive` fallido (149 ejecuciones/84 incidencias), así que no se declara aprobado el QA responsive actual de M5 basándose en ese run.
- Inventario M5: 29 elementos img / 26 rutas únicas; el informe previo indica que todas las rutas existen, 0 alt ausentes y no se identificaron QR ni iframes. La auditoría de inventario y correspondencia de herramientas/cable coaxial-fibra está completada; el cierre global queda condicionado al hallazgo textual y QA posterior.

## Aclaración de MAN-M5-CONT-001 — equivalencia textual en M6 (2026-12-08)

- Se precisa el hallazgo para evitar una conclusión incompleta: aunque M6 no reproduce literalmente los encabezados y frases 1.1–1.6 de la fuente, sí contiene una versión reorganizada de los mismos conceptos en 6.1 «Herramientas de Desmontaje» y 6.2 «Procedimiento General de Desmonte» (inspección de tornillos/clips, uso de herramientas plásticas, fuerza uniforme, desconexión segura y fotografías para el reensamble).
- Por tanto, no se considera que M6 carezca del contenido conceptual. El problema confirmado es que M5 conserva además el bloque original 1.1–1.6, mientras M6 ya presenta una adaptación equivalente y tiene las figuras de procedimiento. Esto puede generar duplicación y una frontera editorial inconsistente entre módulos.
- Acción propuesta: decidir si se elimina de M5 el bloque redundante de páginas 38–39, conservando la versión adaptada en M6; no trasladarlo nuevamente ni duplicarlo.
- Hallazgo editorial adicional: M5 línea 266 comienza «Este manual no recomienda…». La instrucción de seguridad debe conservarse, pero la referencia al propio manual es metatexto; reformular en modo directo en la futura fase de corrección.
- Estado: abierto para fase de corrección autorizada. Sin cambios en contenido productivo.

## Actualización de QA global — run 48134449441 (2026-12-08)

- El run posterior `48134449441` terminó con el job general `chromium-responsive` en success, así como los jobs focalizados de M2, M3, M4, M6, M7, M8, M9, M11 y M12.
- Esto reemplaza el estado de fallo global registrado para el run `48130173808`. La comprobación responsive general más reciente del sitio está aprobada.
- No se ejecutó un job de geometría de imágenes específico para M5 en el run nuevo. Por tanto, M5 queda con QA responsive global PASS, pero el cotejo visual específico de las 29 imágenes y sus posiciones sigue abierto.
- Se conserva MAN-M5-CONT-001 y MAN-M5-EDIT-001 como pendientes de contenido/editorial.

## Implementación MAN-M5-CONT-001 / MAN-M5-EDIT-001 — 2026-12-08

- Estado: IMPLEMENTADO EN M5; el desarrollo procedimental queda concentrado en M6.
- Se retiró de M5 el bloque duplicado «Técnicas para desarmar plásticos» de páginas 38–39, dado que M6 ya contiene la adaptación del procedimiento y las figuras correspondientes.
- M5 conserva las imágenes de herramientas plásticas `m2_prevencion_de_corto_circuito_11.png` y `m2_prevencion_de_corto_circuito_14.png`, en el orden previo, con texto descriptivo limitado a identificación/función de herramientas.
- Se eliminó el párrafo duplicado sobre desconexión general de batería; permanece una sola advertencia directa, sin «Este manual no recomienda».
- Se retiró el microtexto editorial «El lector debe prestar especial atención…».
- Verificación manual: 29 imágenes antes/después; rutas de herramientas conservadas en el orden original; no queda el bloque de procedimiento ni la autorreferencia indicada.
- Commit M5: `f9006f5ce216500c87890d5e06c8efa640162d10`.
- Registro global: `documentos/gestion/Implementacion_MAN-IMPL-M4-M6-001.md`.


## MAN-M5-SRC-001 — ubicación precisa de figuras en páginas 35–36 y metatexto (2026-12-08)

- Fuentes renderizadas directamente desde `documentos/fuentes/manual/manual.html`: `manual035.png` (blob `b3ccbe372afbf45bf192cb8de4d2e9d008d3294b`) y `manual036.png` (blob `d5feacaa8f92d8feb3805b5ff0ba822d53027756`). Se verificó también el contenido posicionado de `#page35-div`.
- Corrección de trazabilidad: el diagrama «CABLE COAXIAL vs FIBRA ÓPTICA» aparece en la página 35, no en la 36 como se indicó en la descripción inicial de esta auditoría. La página 35 contiene la foto del arnés (`m2_prevencion_de_corto_circuito_7.png`) y el diagrama; el contenido del relé ProLink de la misma página se desarrolla en M7, donde está `m7_reles_prolink_12v_24v.png`.
- Página 36: las dos imágenes de conectores amarillos y cables entrelazados corresponden a `m2_prevencion_de_corto_circuito_9.png` y `m2_prevencion_de_corto_circuito_10.png`; ambas están referenciadas en M5, junto con el triángulo de advertencia. La identidad de los recursos coincide con las figuras fuente.
- Páginas 38–39: la fuente muestra herramientas plásticas y secuencias de desmontaje; las figuras de procedimiento permanecen en M6. M5 conserva los recursos de identificación de herramientas `_11` y `_14` en su bloque de herramientas.
- Hallazgo editorial `MAN-M5-EDIT-002`: en `modulos/modulo5.html`, sección «Identificación de Cables», aparece «Aunque este tema se detallará más adelante», una referencia a la secuencia interna del documento; además se usa «puedes observar». Registrar para revisión editorial, preservando la advertencia técnica y sin asumir que la frase puede retirarse hasta resolver su relación con la fuente.
- La figura `m5_cable_coaxial_fibra_optica.webp` sí corresponde a la ilustración fuente de la página 35; la auditoría corrige la página citada, no la referencia productiva ni el recurso.
- QA render web actual de M5: pendiente de inspección de captura específica en esta sesión. No se declara paridad visual integral solo con la inspección de fuente y DOM.
