# Verificación de imágenes — M6

- Fecha: 2026-12-08.
- Módulo: M6 — desmontaje y desinstalación.
- Fuentes cotejadas: manual.html páginas 38–39 y secciones de desmontaje.
- Estado: **REVISIÓN PARCIAL**, con reubicación de imágenes de fuente implementada.

## Inventario posterior a la reubicación

M6 contiene seis elementos img: conjunto de herramientas plásticas, detalle de moldura, secuencia de retiro de cubierta, panel de fusibles/conectores, secuencia de desmontaje del tablero e icono de advertencia. Todas las rutas existen.

## Correspondencia y ubicación

- Página 38: conjunto de herramientas plásticas y detalle de moldura; ubicados en 6.1 «Herramientas de desmontaje».
- Página 39: retiro de cubierta, panel de fusibles/conectores y desmontaje del tablero; ubicados en 6.2 «Procedimiento general de desmonte», junto a los pasos de inspección, aplicación de fuerza y desconexión de periféricos.
- La higiene y limpieza de página 37 se conserva como texto en 6.4; la página fuente no ofrece figura útil porque su PNG es un marcador vacío.

## Corrección aplicada

Se movieron cuatro imágenes desde M5 a M6, sin modificar los archivos ni su contenido. La herramienta plástica `_11` permanece en M5 como parte del inventario y en M6 como apoyo visual al procedimiento; esta repetición tiene propósito contextual.

## Pendiente

Ejecutar QA responsive del módulo tras el cambio y revisar el resto de las imágenes de M6. No hay QR identificados en esta primera inspección.


## Suplemento de QA responsive y cotejo — run 48062029944 (2026-12-08)

- Fuente de evidencia: `documentos/fuentes/manual/manual038.png` y `manual039.png`, más capturas Chromium del artefacto `qa-visual-manual-336` (ID `16167643432`), commit `ebfd9a78cb49a4f0b63fe5e9fb55884a977de057`.
- Se inspeccionaron las páginas fuente 38–39 y capturas web de M6 en móvil (390 px) y escritorio (1440 px).
- La secuencia corresponde visualmente: página 38 muestra herramientas plásticas y detalle de moldura; página 39 muestra retiro de cubierta, panel de fusibles/conectores, desmontaje del tablero y triángulo de advertencia. M6 conserva ese orden contextual.
- En los ocho anchos 320, 360, 390, 430, 768, 850, 1024 y 1440 px: HTTP 200, seis imágenes cargadas, 0 rotas, 0 alt ausentes y sin overflow horizontal.
- Las cinco figuras de procedimiento se presentan en contenedores de secuencia con `object-fit: contain`; las dimensiones naturales verificadas fueron 600×600, 716×684, 1218×298, 733×358 y 757×194 px. La escala se ajusta a la altura de 260 px manteniendo la composición completa.
- No se identificaron QR ni iframes de YouTube en M6.

### Hallazgo dimensional pendiente

El icono rojo `warning_icon1.png` de `modulos/modulo6.html` línea 196 se renderiza a 34 × 34 px pese a que el archivo original mide 1798 × 1963 px (proporción 0.916:1). La caja cuadrada deforma ligeramente el triángulo. El verificador lo detectó en los ocho anchos. Registrar para la fase posterior de corrección; no se modificó HTML/CSS durante esta auditoría.

### Límites

El cotejo de esta sesión utiliza las páginas visuales exportadas del HTML de referencia. No se declara una comparación visual independiente contra el render original DOCX/PDF de cada página. La equivalencia con esas fuentes requiere conservar esa evidencia adicional si no está ya disponible en las auditorías de origen.


## Corrección dimensional — MAN-IMG-M5/M6-QA-002 (2026-12-08)

- Se añadió la clase específica `.warning-icon--m5m6` al triángulo rojo de M6; CSS con altura automática para conservar la proporción original (1798×1963) sin alterar la anchura de 34 px.
- QA responsive posterior pendiente.


## MAN-M6-VISUAL-001 — figura de localización recuperada (2026-12-08)

- Cotejo directo de `manual104.png`: contiene una fotografía del botón de pánico instalado en una cavidad del tablero.
- La imagen `assets/images/m2_boton_de_panico_5.png` coincide con el detalle del botón y su indicador rojo; se reutiliza en M6, sin duplicar ni modificar el archivo fuente.
- Se insertó en `6.6 Desinstalación del dispositivo GPS`, inmediatamente después del párrafo que explica el uso del botón como referencia para localizar el arnés, con alt y pie descriptivos.
- Inventario esperado: 7 imágenes M6 (las seis previas más el detalle del botón).
- La regla global de `.warning-icon` ya conserva la proporción natural 1798×1963; no se requiere un override adicional.
- QA Chromium focalizado en siete anchos pendiente.

## MAN-M6-VISUAL-001 — validación Chromium y revisión de capturas (2026-12-08)

- Resultado: **PASS**. Run `48131318690`, job Chromium «auditoría visual M6», artifact `qa-m6-visual-430`, ID `16199247726`.
- Se probaron siete viewports: 320, 360, 390, 430, 768, 1024 y 1440 px.
- En cada viewport: siete imágenes en el inventario, seis recursos esperados presentes una vez, todas cargadas; cero imágenes rotas, cero alt ausentes, cero overflow horizontal y cero errores JS/consola.
- La imagen `m2_boton_de_panico_5.png` aparece una sola vez en 6.6, dentro del bloque correcto, después del párrafo contextual; carga y conserva alt descriptivo. Tamaño renderizado comprobado: 151 × 260 px.
- El triángulo rojo conserva proporción natural: 34 × 37.1 px, frente a 34 × 37.12 px esperados.
- Capturas revisadas: `m6-visual-390.png` y `m6-visual-1440.png`; composición sin desbordamiento y figura en posición contextual correcta.
- Se cierra MAN-M6-VISUAL-001 para el alcance de recuperación de la figura y su QA responsive. La auditoría visual completa de M6 continúa abierta para cotejar el resto del contenido contra todas las páginas fuente y resolver cualquier omisión adicional.


## Resultado QA MAN-M6-VISUAL-001 — PASS

- Commit probado: `fdb3e4fd1b2b866ffc0aebabe9b561d775b6ff16`.
- Artifact: `qa-m6-visual-430`, ID `16199247726`.
- Chromium PASS en 320, 360, 390, 430, 768, 1024 y 1440 px.
- Inventario: 7 imágenes; cero imágenes rotas, cero alt ausentes y cero overflow horizontal.
- La imagen `m2_boton_de_panico_5.png` aparece una vez en el bloque «Localización mediante el botón de pánico», después del párrafo contextual, con alt y pie descriptivos.
- Los iconos de advertencia conservan su proporción natural; cero errores JS/consola.
- Capturas móvil 390 px y escritorio 1440 px revisadas.
- Estado: MAN-M6-VISUAL-001 completada.

## MAN-M6-VISUAL-002 — distribución de figuras y triángulo amarillo ausente (2026-12-08)

- Fuentes visuales inspeccionadas directamente: `documentos/fuentes/manual/manual038.png` y `manual039.png`; texto extraído de `manual.html` páginas 38–39.
- HTML web: `modulos/modulo6.html`, blob `cd28c5746b98da122abd88bb42c9f2d18aed1d3f`.
- Inventario actual: 7 elementos img (herramientas plásticas, detalle de moldura, secuencia de cubierta, panel de fusibles/conectores, secuencia de tablero, botón de pánico, triángulo rojo de precaución). Las cinco figuras de desmontaje y la fotografía de botón están en las secciones contextuales esperadas.
- Hallazgo de composición: en la página fuente 38, el conjunto de herramientas aparece en la zona superior derecha y el detalle de moldura en la zona inferior izquierda. En la página web ambas figuras se muestran como bloques centrados, apilados verticalmente en 6.1. El orden se conserva, pero no la distribución ni alineación espacial de la fuente.
- Hallazgo de composición: en la página fuente 39, la secuencia de retiro de cubierta aparece como una fila de tres fotos; el panel de fusibles aparece debajo hacia la izquierda; la secuencia de desmontaje del tablero aparece después como otra fila de tres fotos; el triángulo amarillo está al final de la página. En M6, los tres recursos fotográficos están en bloques individuales consecutivos, centrados, cada uno con contenedor propio. La secuencia conceptual se conserva, pero la composición de página no coincide.
- Hallazgo de iconografía: la página fuente 39 termina con un triángulo amarillo de nota importante junto al aviso de informar al superior ante daños accidentales. El HTML M6 conserva ese texto en 6.5 (línea 178 aprox.) pero no muestra el icono amarillo en ese bloque. El único icono presente en M6 es `warning_icon1.png`, rojo, dentro de la precaución de 6.6 (línea 204), donde sí corresponde por el riesgo de intervenir circuitos eléctricos sin certeza. No debe confundirse el triángulo rojo de riesgo eléctrico con el amarillo de nota importante.
- Regla del proyecto: usar el triángulo amarillo para una nota importante y reservar el rojo para advertencias cuyo incumplimiento pueda dañar el sistema eléctrico del vehículo. El recurso amarillo existente es `assets/images/warning_icon.png`; el rojo es `assets/images/warning_icon1.png`.
- Resultado de QA técnico focalizado previo: MAN-M6-VISUAL-001 PASS en 320/360/390/430/768/1024/1440 px, 7 imágenes, cero rotas, cero alt ausentes, cero overflow, triángulo rojo a 34×37.1 px. Este PASS valida responsive/carga, no equivalencia de composición de página fuente.
- Estado: ABIERTO para revisión visual/editorial. No se modificó HTML/CSS/JS/assets.
- Recomendación: decidir si se conserva el rediseño centrado o se aproxima la disposición de la fuente; en cualquier caso, recuperar el icono amarillo junto a la nota de daños accidentales en 6.5, sin reemplazar el icono rojo de 6.6.

## Implementación MAN-M6-VISUAL-002 / transferencia de contenido M5 — 2026-12-08

- Estado: IMPLEMENTADO EN M6.
- Se completó §6.2 con registro fotográfico de orientación de piezas y almacenamiento ordenado de piezas, tornillos y clips.
- Se incorporó la nota de daños accidentales después de las figuras de desmontaje, con triángulo amarillo `warning_icon.png`.
- El triángulo rojo `warning_icon1.png` permanece en la precaución eléctrica de §6.6 y no fue reemplazado.
- Orden de figuras verificado: `m2_prevencion_de_corto_circuito_13.png` → `_15.png` → `_16.png`; la nota amarilla aparece después de la tercera figura y antes de reinstalación.
- Inventario actual: 8 imágenes, incluye el nuevo icono amarillo. No se modificaron ni sustituyeron las fotografías.
- Commit M6: `fe4bbaf898eb88a83258ad29d249d9b6acbe6812`.
- Registro global: `documentos/gestion/Implementacion_MAN-IMPL-M4-M6-001.md`.


## MAN-M6-VISUAL-002 — cotejo postimplementación y cierre de composición (2026-12-08)

- Fuente renderizada e inspeccionada: `manual038.png` y `manual039.png` (HTML fuente `manual.html`, páginas 38–39). Capturas web: artifact `qa-m6-visual-477`, ID `16219190560`, `m6-visual-390.png` y `m6-visual-1440.png`.
- Página 38: la herramienta plástica aparece en la zona superior derecha y la fotografía del borde/moldura debajo hacia la izquierda. La captura web de escritorio conserva esa relación y el orden; en móvil se apilan sin overflow.
- Página 39: se conserva el orden de las tres fotografías de retiro de cubierta, el panel de fusibles/conectores debajo y la secuencia de tres fotografías del tablero después. La nota con triángulo amarillo aparece tras la secuencia y antes de la reinstalación, como en la fuente. En móvil las figuras se adaptan al ancho disponible sin desbordamiento; la lectura mantiene el orden.
- El triángulo amarillo `warning_icon.png` está junto a la nota de daños accidentales; el rojo `warning_icon1.png` permanece en la advertencia eléctrica de §6.6. No se intercambian significados.
- QA Chromium run `48162724041`, job `147819261994`, artifact `qa-m6-visual-477`: PASS en 320/360/390/430/768/1024/1440 px; 8 imágenes, cero rotas, cero alt ausentes, cero overflow y cero errores JS/consola. Ambos triángulos se renderizan a 34×37.1 px, proporción natural del recurso 1798×1963.
- La prueba focalizada no registra dimensiones DOM individuales de todas las figuras; las medidas específicas no disponibles se dejan sin estimar. La inspección visual de capturas 390/1440 confirma proporción y composición.
- Estado: MAN-M6-VISUAL-002 CERRADO para composición, orden, iconografía y presentación responsive. No se modificó contenido productivo en esta revisión.
documentos/gestion/Auditoria_imagenes_M6_MAN-IMG-M6-001.md