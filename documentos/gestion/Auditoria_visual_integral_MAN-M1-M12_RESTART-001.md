# Ciclo focalizado de auditoría e implementación — MAN-AUDIT-M1-M12-RESTART-001

- Fecha: 2026-12-08.
- Rama: `redesign/manual-ux-2026-11-30`.
- HEAD de inicio del reinicio: `874cb002467a888bd4c657b230cde52a1930f0dc`; HEAD documental actualizado antes de este registro: `dde92ee4d01ae29d85fc6ab1c8ef68060324a8c1`.
- Alcance: recorrido completo y secuencial desde M1 hasta M12.
- Estado: M1 — glosario trasladado e implementado; revisión visual responsive focalizada pendiente.
- Flujo: auditoría visual focalizada por módulo, registro de hallazgos e implementación inmediata de las correcciones confirmadas. La prohibición de cambios aplica durante la comprobación focalizada; al cerrarla comienza la implementación del mismo módulo.
- Fuentes principales: `documentos/fuentes/Manual Borrador.pdf`, Word Partes I–VII y `documentos/fuentes/manual/manual.html` con sus páginas PNG.
- Prioridad: cotejo visual renderizado, no solo análisis de código. Revisar posición/contexto de cada imagen, proporción, dimensiones, alineación, orden, recorte, ajuste respecto del texto, iconos, tablas, navegación, títulos y desbordamiento en móvil/escritorio.

## Reglas de reinicio

1. Se reinicia la revisión desde M1 aunque existan auditorías previas. Los registros anteriores se conservan como antecedentes, no como aprobación vigente de este nuevo recorrido.
2. Avanzar módulo por módulo: auditoría focalizada, registro de hallazgos concretos, implementación inmediata, revisión del cambio y luego pasar al módulo siguiente.
3. Registrar por cada imagen: nombre/identificador, contenido, sección y párrafo asociado, ubicación real y ubicación esperada, orden, dimensiones fuente/web disponibles, relación de aspecto, alineación, márgenes, recorte, ajuste de texto, viewport y si provoca overflow.
4. Distinguir scroll horizontal interno expresamente diseñado de desbordamiento no deseado de la página. No aceptar filas horizontales de imágenes que sustituyan el flujo vertical de la fuente.
5. No declarar equivalencia visual sin comparar renders de la fuente y del sitio web a tamaños equivalentes.
6. No borrar ni reemplazar recursos fuente; toda discrepancia queda registrada para una fase de implementación posterior.

## M1 — primer recorrido

### Archivos y fuentes examinados

- Web: `modulos/modulo1.html`, 243 líneas, blob `25412ed5d6e3799b389b86010d7d0de4832dbdc4`.
- Estilos: `assets/css/style.css`; reglas globales de imágenes y contenedores requieren inspección visual efectiva en cada módulo.
- Navegación: `assets/js/navigation.js`; construye el índice y añade paginación para los doce módulos.
- Fuente HTML: `documentos/fuentes/manual/manual.html`; páginas 5–8 contienen introducción, presaberes y términos/conceptos clave.
- Páginas fuente identificadas en el HTML: página 5 `manual005.png`, página 6 `manual006.png`, página 7 `manual007.png`, página 8 `manual008.png`.
- Correspondencia inicial: la página 6 comienza el bloque «I - PRESABERES» y presenta 1.1 Sistema de Rastreo GPS, fundamentos y componentes; página 7 contiene conocimientos/habilidades básicas; página 8 inicia términos y conceptos clave.

### Inventario visual preliminar del M1 web

- Tres iconos de advertencia identificados:
  - `warning_icon.png`, línea 60: triángulo amarillo junto a la advertencia sobre intervención de red CAN.
  - `warning_icon.png`, línea 71: triángulo amarillo junto a la advertencia sobre secuencias de encendido.
  - `warning_icon1.png`, línea 149: triángulo rojo junto a advertencia sobre intervención del sistema eléctrico.
- El código coloca los tres iconos dentro de sus respectivos bloques de aviso. Esto confirma contexto estructural, pero no sustituye comprobar su posición, tamaño, alineación y proximidad en el render móvil/escritorio.
- No se confirma todavía el comportamiento visual real ni la ausencia de desbordamiento en M1. Requiere captura del navegador.
- La auditoría anterior describió páginas fuente 5–8 como marcadores de baja calidad en algunas páginas. Este reinicio exige revisar las imágenes originales `manual005.png`–`manual008.png` y los Word correspondientes antes de mantener esa conclusión.
- Hallazgo de contenido/estructura: el glosario operativo está actualmente dentro de M1, acordeón «1.4. Glosario de términos operativos», panel `m1-glosario-terminos`, líneas 178–220 y siguientes. Requisito nuevo: trasladar el glosario al final del manual web, después de M12. Implementado en M1.
- El índice lateral actual obtiene apartados de los módulos mediante `navigation.js`; la futura ubicación global del glosario debe conservar navegación, anclas y accesibilidad sin presentarlo como apartado del M1.

### Requisitos nuevos para el glosario final

Incluir y ordenar alfabéticamente, con definiciones técnicas breves y consistentes:
- **ACC:** posición/señal de accesorios del sistema de encendido; alimenta determinados circuitos de accesorios según el diseño del vehículo. No asumir que todos los vehículos la implementan igual.
- **Accesorios:** equipos o funciones auxiliares instalados o alimentados en el vehículo; el alcance depende del modelo y del servicio.
- **Ignición (IGN):** posición o señal eléctrica de encendido definida por el fabricante. No implica necesariamente que el motor esté funcionando.
- **START (arranque):** posición o comando que solicita accionar el motor de arranque. «STAR» se normaliza como «START» si se refiere a esta posición.
- **SHOCK:** término operativo solicitado para identificar el apagado mediante la acción de halar un cable designado. La definición debe limitarse a esa descripción y remitir al procedimiento autorizado; no generalizarlo como método aplicable a todos los vehículos ni inferir un mecanismo eléctrico no documentado.

### Resultado focalizado e implementación en M1

- Renderizar y comparar páginas fuente 5–8 con las secciones web equivalentes, tanto PDF como Word cuando existan.
- Inspeccionar visualmente las tres advertencias en 390 px y escritorio; medir dimensiones renderizadas y confirmar que los iconos no quedan separados del texto, no deforman el bloque y no producen overflow.
- Revisar todas las imágenes y tablas del M1, no solo los tres iconos ya localizados.
- Comparar íntegramente títulos, secuencia, contenido, tabla de glosario y navegación.
- Registrar discrepancias exactas con página/figura y captura. Estado M1: ABIERTO.

## Criterios de cierre por módulo

- Fuente y web comparadas visualmente por sección.
- Todas las imágenes identificadas y vinculadas al párrafo/tema correcto.
- Sin imágenes fuera de contexto, ausentes, duplicadas, deformadas o recortadas sin justificación.
- Sin scroll horizontal no deseado en la página; figuras responsivas y conservando proporción.
- Iconos, tablas, títulos, navegación y jerarquía revisados.
- Hallazgos, limitaciones, tareas de corrección y evidencia registrados.
- Módulo siguiente solo después de completar el registro del actual.


## Implementación M1 — MAN-M1-GLOSSARY-END-001 (2026-12-08)

- Auditoría focalizada del HTML M1: tres elementos `img`, todos iconos de advertencia insertados dentro de bloques `.warning-box`; no se identificaron fotografías o diagramas formativos en M1 fuera de su tema.
- Se conserva la ubicación contextual de los iconos amarillo/rojo. La comprobación estructural no sustituye la revisión visual responsive.
- Se retiró el acordeón «1.4. Glosario de términos operativos» de M1 y se trasladó la tabla completa al final de M12, después de «Consideraciones finales».
- Se conservaron 31 filas originales y se agregaron 5 términos: ACC (accesorios), Accesorios, Ignición (IGN), SHOCK (ahogador) y START (arranque).
- SHOCK se describe como el método de apagado por halar el cable del ahogador, principalmente en ciertas motocicletas; se conserva la precaución de no conectar directamente la salida del GPS a ese circuito.
- La navegación lateral enumera los acordeones de cada módulo mediante `navigation.js`; el nuevo acordeón queda incluido bajo M12 sin modificar JavaScript.
- Respaldo exacto previo: M1 blob `25412ed5d6e3799b389b86010d7d0de4832dbdc4`; M12 blob `ebbb5cd5798a9e1ccf783df7f296ce9501a58c85`.
- Comparación estática: glosario ausente en M1; un único glosario en M12; tabla anterior conservada y cinco filas nuevas detectadas. Inspección visual final a 390 px/escritorio pendiente.


## Estado M1 y M12 tras traslado del glosario — 2026-12-08

- M1: se inspeccionaron las páginas fuente HTML 5–8 (marcadores en blanco con SHA común) y el Word Parte I. No hay figuras técnicas en el contenido de M1; el web tiene tres iconos de seguridad adicionales, dos amarillos y uno rojo, con proporción correcta. El glosario ya no aparece en M1; permanece una tabla de ubicación de componentes. La revisión de iconos queda cerrada; el cotejo textual completo y «Use siempre Add-a-Fuse» quedan pendientes.
- M12: el glosario se añadió al final después de Consideraciones finales. Se conserva la tabla original de 31 términos y se añaden ACC, Accesorios, Ignición (IGN), SHOCK y START.
- La captura móvil M12 de artifact `qa-visual-render-m12-dashcam-16` ID `16219257121` muestra el glosario al final; el desktop 1366 px conserva la secuencia. La tabla no desborda el viewport.
- La prueba `visual-m12.cjs` reportó cuatro fallos, todos por conteo: esperaba 19 acordeones y encontró 20 en 360/390/768/1366 px. No se detectaron otros fallos en ese script; el job global «estructura y figuras M12» terminó success.
- Clasificación: expectativa QA obsoleta por el nuevo acordeón de glosario, no defecto visual. Actualizar la expectativa en la fase autorizada de ajuste de herramientas.


## M3 — ampliación de hallazgos editoriales (2026-12-08)

- Se amplía MAN-M3-EDIT-001: duplicación de numeración en 3.1.2 y 3.1.3. El Word Parte III usa secciones 9–12, por lo que la jerarquía web debe reconstruirse por correspondencia temática; no copiar números sin cotejo.
- Se registra MAN-M3-EDIT-002: el texto web «Para evitar duplicar esa lista… indicados en la fuente» es metatexto de edición y no se encontró en Word Parte III. Mantener el contenido técnico y retirar la referencia a la fuente en fase autorizada.


## Reinicio de auditoría M1 — cotejo de fuentes y evidencia visual (2026-12-08)

- Rama auditada: \`redesign/manual-ux-2026-11-30\`; HEAD de inicio \`c8d2d2af027a67b8946101ac6fe81efb067ccc39\`.
- Fuentes: \`documentos/fuentes/manual/manual.html\`, páginas 5–8; PDF consolidado y Word Parte I como referencias complementarias.
- El HTML fuente sitúa la introducción en p.5, presaberes en p.6, conocimientos/habilidades en p.7 y términos/glosario en p.8. El glosario se conserva al final del Manual web, después de M12, como adaptación estructural autorizada.
- Las imágenes de página \`manual005.png\`–\`manual008.png\` comparten SHA \`86198cf2377bcb49ce9d61f5cdf5984548e822bf\` (4,946 bytes cada una). La inspección directa de p.6 muestra un fondo prácticamente blanco con dos marcas azules; el texto de la página está posicionado como capas HTML. Estas imágenes no aportan figuras técnicas independientes para migrar.
- M1 web actual (\`modulos/modulo1.html\`, blob \`2c7d407de1311f8c44a5849c3a411febe73e3d14\`) contiene tres imágenes: dos \`warning_icon.png\` amarillas y una \`warning_icon1.png\` roja. Las tres están dentro de sus bloques \`.warning-box\`; no se identifican fotografías, diagramas ni capturas técnicas fuente omitidas en las páginas 5–8.
- Las tres señales son iconografía de advertencia añadida al diseño web, no sustitutos de figuras del documento fuente. CSS global: ancho 34 px, altura automática y \`object-fit:contain\`; el PNG intrínseco es 1798×1963 (proporción aproximada 0.916:1). La medición renderizada final queda sujeta al manifiesto y capturas Chromium.
- La tabla de ubicación de componentes está contenida en \`.table-scroll--wide\`; su desplazamiento interno es intencional para conservar lectura de columnas y no debe confundirse con overflow horizontal de la página.
- No se aplica una corrección productiva por ahora: el cotejo estático no demuestra una omisión de figuras fuente. Se amplió \`.github/workflows/qa-source-visual-m1.yml\` para renderizar PDF/Word y capturar M1 web a 1366 y 390 px, midiendo carga, ubicación de iconos, proporción, paneles y overflow.
- Estado M1: auditoría de inventario y contexto de figuras fuente completada; comparación renderizada PDF/Word/web pendiente de inspección manual de los artefactos. No declarar paridad visual ni avanzar a M2 hasta revisar esas capturas.
- Respaldo exacto del workflow previo: blob \`41061be74b71229d101439ae823673af5bc253db\`. No se modificó HTML/CSS/JS productivo ni los documentos fuente.


## Diagnóstico de primera ejecución del render web M1 (2026-12-08)

- Run: \`48171075775\`; job \`render-m1-web\` (\`147848898352\`) falló antes de ejecutar Chromium.
- Causa: el bloque Node recibió una plantilla literal escapada (\`\\\`\`) en la propiedad \`path\` de la captura; Node informó \`SyntaxError: Unterminated template\`.
- No se generaron capturas ni métricas y no se considera prueba visual ejecutada/aprobada.
- Corrección acotada: construir el nombre de archivo por concatenación (\`'m1-' + viewport.name + '.png'\`), sin cambiar las aserciones ni el contenido productivo.
- Backup exacto previo del workflow: blob \`d6e2630b99059d40fd0fb08329b706b4f25f01bc\`.


## Resultado de comparación renderizada M1 — run 48171276953 (2026-12-08)

- Run \`48171276953\`: los tres jobs terminaron \`success\`. Artefactos: fuentes M1 \`16220723927\` (1.81 MB) y web M1 \`16222341947\` (3.75 MB).
- PDF físico p.5–8 inspeccionado: p.5 introducción, p.6 presaberes, p.7 conocimientos/habilidades y p.8 términos/glosario. No aparecen fotografías, diagramas ni figuras técnicas en estas páginas.
- Word Parte I inspeccionado: páginas renderizadas 6–9 corresponden a introducción, presaberes, conocimientos/habilidades y términos/glosario. Tampoco contienen imágenes técnicas. La página 4 del PDF convertido aparece por coincidencias del mapeo de párrafos y no sustituye las páginas 6–9.
- Web M1: capturas escritorio 1366 px y móvil 390 px. Manifiesto: tres iconos cargados, cada uno dentro de \`.warning-box\`; dimensiones renderizadas 34×37.11 px frente a recurso 1798×1963, error de proporción 0.00029; cero overflow horizontal de página en ambos anchos y cero errores de consola.
- En móvil, la tabla de ubicación tiene scroll interno (520 px de contenido frente a 308 px visibles) y mantiene el ancho del documento en 390 px. El hint «Desliza horizontalmente» confirma el comportamiento previsto; no se clasifica como overflow de página ni como galería de imágenes.
- No se detectan imágenes fuente omitidas, duplicadas o fuera de contexto en M1. No se requiere modificación productiva por correspondencia de figuras.
- Hallazgo de herramienta: el job anterior \`render-electrical-source-pages\` no pertenece al alcance M1: PDF p.32–33 corresponde a consideraciones de preinstalación y el resto de fuentes son Partes III/VI/VII. Se retira de este workflow para evitar evidencia cruzada entre módulos.
- La captura fullPage móvil coloca el control sticky de navegación sobre una advertencia durante el mosaico de captura; se añaden capturas de viewport independientes de cada bloque para comprobar visibilidad real de los iconos sin confundir el artefacto de captura con el render normal.
- Estado M1: correspondencia de figuras fuente PASS; inspección focalizada final de los tres viewports de advertencia pendiente antes de cerrar el módulo.


## Cierre M1 — MAN-AUDIT-M1-M12-RESTART-001 (2026-12-08)

- Run final: \`48172180752\`, conclusión \`success\`.
- Artefactos revisados: PDF/Word \`16221484027\`; web \`16220694440\`.
- PDF p.5–8 y Word Parte I p.6–9: no contienen imágenes técnicas, diagramas ni fotografías. No hay figura fuente omitida en el módulo web.
- M1 web 1366/390 px: tres iconos cargados (2 amarillos y 1 rojo), dentro de sus advertencias; tamaño 34×37.11 px, proporción preservada (error 0.00029). Capturas individuales confirman que los tres se ven sin obstrucción.
- Overflow de página: ninguno. Errores de consola: ninguno. La tabla conserva desplazamiento interno en móvil (520 px de contenido / 308 px visibles), sin desbordar el documento.
- Glosario permanece como último acordeón de M12 y conserva 36 términos.
- Implementación inmediata: no se modificó código productivo porque la comparación no mostró discrepancias de imágenes que corregir. M1 queda cerrado.
- Siguiente módulo: M2, páginas fuente HTML 9–13 y Word Parte II/PDF correspondiente; atención especial a las figuras de modelos GPS y a cualquier repetición.


## Reauditoría M2 — MAN-AUDIT-M1-M12-RESTART-001 (2026-12-08)

### MAN-M2-IMG-RESTART-001 — grupo inicial de modelos GPS
- Fuente: HTML de referencia, página 9. Modelos mostrados: GV55/GV100, GV300, GMT100 y CalAmp.
- Estado anterior: tres elementos visuales en secuencia horizontal; \`m1_modelos_de_gps_y_sus_funciones_1.png\` se referenciaba dos veces con recortes front/rear y \`_2.png\` quedaba entre ambos.
- Evidencia de fallo: el recorte CalAmp se cortaba en escritorio (1440 px); en móvil (390 px) solo aparecía la primera parte con indicación de deslizar. La prueba anterior no detectaba overflow interno.
- Corrección: dos figuras completas, \`_1.png\` y \`_2.png\`, una referencia por archivo, cuadrícula estática 2:1, ancho máximo 900 px, \`height:auto\` y \`object-fit:contain\`. Sin recortes ni secuencia horizontal.
- QA ampliado en \`scripts/qa/m2-peripherals.cjs\`: 8 viewports, dos imágenes exactas, proporción, ausencia de scroll interno y capturas de grupo a 390/1440 px.
- Estado: implementación realizada; QA y revisión visual posteriores pendientes.


## MAN-AUDIT-M1-M12-RESTART-001 — ampliación de corrección M2 (2026-12-08)

- Se detecta el mismo patrón de scroll interno en el segundo grupo de unidades (página fuente 10): el compuesto \`_3.png\` y la unidad \`_4.png\` estaban en una secuencia horizontal.
- Se agrupan como segundo \`.m2-models-overview\` estático. QA se amplía para verificar ambos grupos y los cuatro recursos originales, cada uno una sola vez, en ocho anchos.


## MAN-AUDIT-M1-M12-RESTART-001 — M2, corrección de escala (2026-12-08)

- QA run \`48174686692\`: 8 viewports, sin overflow horizontal de página ni scroll interno de los dos grupos; los cuatro recursos cargan una sola vez.
- Tres fallos de proporción (768/850/1440) limitados a la imagen vertical GV75W por la combinación \`width:100%\` + \`max-height:240px\`.
- Se corrige CSS a \`width:auto; max-width:100%; height:auto; max-height:240px\`; debe mantener proporción natural en todas las columnas.
- No se altera HTML ni se recortan imágenes. QA completo pendiente.


## Cierre de M2 — MAN-AUDIT-M1-M12-RESTART-001 (2026-12-08)

- Fuente HTML páginas 9–13 revisada; imágenes y grupos de modelos cotejados con la web.
- Ambos grupos de unidades se reorganizaron en cuadrículas estáticas 2:1 con imágenes completas, sin recortes ni duplicados.
- QA focalizado run \`48175178327\`, job \`147863191320\`, artifact \`16223878738\`: PASS en 8 viewports (320–1440 px), cero overflow global/interno, 36 imágenes cargadas, 7 galerías, 18 figuras y cero errores.
- Los cuatro recursos de modelos aparecen una sola vez; proporción máxima de error 0.000284. Capturas enfocadas 390/1440 revisadas.
- HTML5 y CSS conformance: PASS.
- M2 queda cerrado en auditoría visual y responsive. El job responsive global permanece en ejecución como comprobación transversal.
- Próximo módulo: M3.


## Inicio de auditoría M3 — MAN-AUDIT-M1-M12-RESTART-001 (2026-12-08)

- M2 cerrado con QA focalizado PASS.
- M3 fuente: páginas 23–35. Páginas 14–20 corresponden a M5, no se trasladan a M3.
- Revisión web M3 confirma cuatro SVG inline que recortan páginas fuente: dos de recepción (p.23) y dos del probador (p.34).
- Word Parte III aporta los originales de probador image19 (bajo) e image18 (alto); pendiente reemplazo sin recorte.
- Fotos de recepción p.23 pendientes de localizar en medios Word Parte II; se añade publicación selectiva y verificada de medios completos para auditarlos.
- QA M3 previo PASS en 7 anchos y sin errores técnicos; auditoría visual nueva permanece abierta hasta reemplazar/validar originales.
