# Auditoría MAN-M5-VISUAL-004 — fidelidad visual y orden de contenido

- Fecha: 2026-12-09.
- Rama: `redesign/manual-ux-2026-11-30`.
- Alcance exclusivo: `modulos/modulo5.html` y CSS aislado de M5 en `assets/css/style.css`.
- Fuente principal: `documentos/fuentes/manual/manual.html`; páginas renderizadas e inspeccionadas: 20, 35, 36, 38 y 39.
- No se modifica `main` ni otros módulos.

## Evidencia y hallazgos

### MAN-M5-IMG-002 — secuencia de figuras p.35–36
- P.35 muestra la foto del arnés antes del diagrama «Cable coaxial vs fibra óptica». El orden DOM de M5 ya conserva esa secuencia y se verificó como PASS; se mantiene.
- P.36 muestra primero el conector amarillo y después los cables entrelazados. El HTML M5 los presentaba en orden inverso. Corrección aplicada: conector amarillo → cables entrelazados.
- Las figuras se mantienen asociadas al texto descriptivo correspondiente.

### MAN-M5-IMG-003 — grupos de imágenes con scroll horizontal
- La auditoría previa registró cinco secuencias con scroll horizontal: contenido de 681–1992 px frente a 308 px disponibles en móvil (390 px), y cuatro grupos por encima de 988 px en escritorio (1440 px).
- Corrección aplicada: cuadrícula responsive scoped a `.m5-module`, con columnas adaptables, imágenes contenidas y apilado en móvil. No se modifica el motor global `image-layout.js`.

### MAN-M5-ICON-001 — clasificación de nota de seguridad p.36
- La fuente presenta el triángulo amarillo junto a la nota sobre conectores amarillos, cables de airbags y conductores trenzados. El HTML usaba el recurso rojo.
- Corrección aplicada: `warning_icon.png` (amarillo) y rótulo «IMPORTANTE». Los avisos de peligro eléctrico mantienen el triángulo rojo.

### MAN-M5-EDIT-002 — metatexto
- Se detectaron «Aunque este tema se detallará más adelante» y «puedes observar» en la identificación de cables.
- Se reformula como instrucción técnica directa y neutral, conservando los riesgos y criterios de identificación.

### MAN-M5-CONT-001 — contenido duplicado entre M5 y M6
- M5 conservaba dos bloques sobre herramientas plásticas/palancas de desmontaje y referencias a las figuras de herramientas de p.38–39.
- M6 §6.1 ya presenta el procedimiento de herramientas plásticas y la figura correspondiente. Las páginas fuente 38–39 pertenecen al procedimiento de instalación/desmontaje, no a la sección de herramientas M5.
- Corrección aplicada: se retira la repetición del contenido M5 y se mantiene íntegro M6. No se modifica `modulos/modulo6.html`.

## Implementación
- `modulos/modulo5.html`: orden p.36, icono amarillo, redacción sin metatexto, retirada de contenido duplicado y clase de alcance `m5-module`.
- `assets/css/style.css`: cuadrícula adaptable limitada a M5 para eliminar scroll horizontal en secuencias de imágenes.
- No se modifican botones, cuatro acordeones, cuatro paneles, navegación lateral ni lógica JavaScript.

## Verificación
- QA estático PASS: orden de imágenes p.36; orden p.35 conservado; icono y rótulo; frases editoriales ausentes; duplicación M5 eliminada; estructura de contenedores balanceada; cuatro acordeones y cuatro paneles presentes.
- QA visual automatizado Chromium y revisión de capturas a 390/1440 px: pendiente de ejecución/inspección posterior al commit. No declarar equivalencia visual final hasta completar esa evidencia.

## Respaldos
- HTML previo: blob `6d8a6f8d083d4171bc65685772ecbe54a2843cd6`.
- CSS previo: blob `530a9d0d1c1d82ded59f5a35687fa7ec1cb764e4`.


## Seguimiento MAN-M3-TOOLS-MIGRATION-001 — 2026-12-09

- El antiguo §5.1 «Herramientas y Equipo de Medición» se trasladó a M3 §3.1 conforme a la sección III de la fuente (páginas 14–20).
- M5 conserva los procedimientos de seguridad y prevención; sus tres acordeones quedan numerados 5.1–5.3. El catálogo general y la lista duplicada de materiales ya no aparecen en M5.
- El registro previo de cuatro acordeones/paneles corresponde al estado anterior a esta migración; el conteo vigente esperado es tres acordeones y tres paneles.
- La inspección visual responsive de M5 sigue pendiente según MAN-M5-VISUAL-004. Esta migración no declara ese QA como aprobado.
- Detalle y correspondencia de imágenes: `Auditoria_MAN-M3-TOOLS-MIGRATION-001.md`.

- Commit que retira el catálogo de herramientas y deja M5 con seguridad únicamente: `c4cb0180e5380a36ac4b0a2759d6d79e9a164c80`.


## Continuidad de verificación M5 — 2026-12-09

- **HEAD auditado:** `d6ccddf55d7672f2676a49d5f3aba5fc41a1551b`. Rama `redesign/manual-ux-2026-11-30`; `main` permanece en `ee0c0e020d1e3a4ab9f646ef52d5cfb24b076b6c`.
- **Alcance:** revisión estática focalizada de `modulos/modulo5.html`, estilos M5 en `assets/css/style.css`, referencias de recursos y cotejo del HTML fuente en páginas 35–36. No se modificó HTML, CSS, JavaScript ni imágenes.

### Comprobaciones que pasan

1. La estructura vigente tiene **tres acordeones y tres paneles** (5.1–5.3). El registro anterior de cuatro acordeones/paneles quedó obsoleto tras retirar el catálogo de herramientas; las herramientas se trasladaron fuera de M5.
2. Se inventariaron 17 elementos `img` y 16 rutas únicas. Las 16 rutas existen en `assets/images/`; las imágenes de contenido tienen texto alternativo y los tres iconos decorativos mantienen `alt=""` con texto explicativo adyacente.
3. La secuencia fuente de p.35 se conserva en el bloque de identificación: fotografía del arnés `m2_prevencion_de_corto_circuito_7.png` antes del diagrama `m5_cable_coaxial_fibra_optica.webp`.
4. En p.36 se conserva el orden de las figuras de conectores amarillos `_9.png` y conductores trenzados `_10.png`; la nota «IMPORTANTE» usa el triángulo amarillo, mientras las advertencias de riesgo utilizan el triángulo rojo.
5. La cuadrícula responsive de `.m5-module .image-sequence` está limitada a M5; cambia a una columna en anchos de hasta 520 px y evita el scroll horizontal del grupo por CSS. Esta es una comprobación de código, no una aprobación visual renderizada.
6. Los iconos actuales usan `.warning-icon--m5m6` con `height:auto`; la regla base fija 34 px de ancho y conserva la proporción natural 1798×1963. La incidencia histórica de cinco iconos cuadrados 34×34 no describe el CSS vigente. Tras la migración de herramientas, M5 contiene tres iconos de advertencia, no cinco.

### Hallazgos abiertos

- **M5-ORDER-001 — continuidad de lectura en 5.3:** el párrafo termina antes de tres imágenes con «De esta manera, evitamos cortar accidentalmente un cable que no era nuestra» y continúa después del grupo con «intención cortar al realizar un remache o un corte». Las figuras `m2_prevencion_de_corto_circuito_1.png`, `_2.png` y `_3.png` interrumpen una misma oración. Registrar como ruptura del flujo texto–figuras; revisar la ubicación de las imágenes para que no dividan la frase.
- **M5-META-001 — título del documento:** el elemento `<title>` todavía dice «Manual Técnico GPS - Seguridad y herramientas», mientras el encabezado visible dice «5. Seguridad y prevención de riesgos» y el catálogo de herramientas ya no está en M5. Metadato desactualizado.
- **M5-SOURCE-001 — cobertura de 5.1 y 5.2:** las frases distintivas de medidas de seguridad personal/vehicular y prevención de accidentes no aparecen en el HTML compilado del PDF. No se declara omisión: falta cotejarlas con los DOCX fuente aplicables (Partes II/III) y registrar la correspondencia exacta.
- **M5-SOURCE-002 — límite entre módulos:** la p.35 fuente inicia con «3. Selección del Relé Adecuado» antes de «4. Tipos de Cables». M5 conserva el bloque de tipos de cables; M7 contiene contenido de relés, pero queda pendiente confirmar que también cubra la explicación de selección por voltaje y su secuencia documental. No trasladar contenido durante esta auditoría.
- **M5-CONT-002 — advertencias de batería:** 5.2 y el aviso global final reiteran mantener la batería conectada/no desconectarla como práctica general. Los avisos aportan detalles diferentes; registrar como posible solapamiento y cotejar su procedencia en Word antes de decidir si se consolidan.

### Estado de evidencia visual y QA

- No se obtuvo una nueva captura renderizada focalizada de M5 en el HEAD auditado. Por tanto, no se declara aprobada la proporción, alineación, separación, posición ni legibilidad visual de las 17 imágenes en escritorio/móvil.
- El workflow general `48336413942` terminó en fallo, pero sus jobs fallidos fueron la auditoría M7, el QA responsive global y navegación/teclado; no ejecutó un job focalizado M5. No se utiliza ese resultado para declarar M5 aprobado ni fallido.
- La cuadrícula M5 introducida por MAN-M5-VISUAL-004 requiere una captura focalizada en móvil y escritorio. Viewports objetivo: 390 px y 1440 px; añadir 320 px para comprobar el ancho mínimo.

**Estado:** auditoría M5 parcialmente verificada; no cerrar. Pendiente cotejo DOCX de 5.1/5.2, confirmar cobertura de selección de relé en M7 y revisar capturas renderizadas. La fase continúa como auditoría/registro; no se aplicaron correcciones productivas.


## MAN-M5-CLOSE-001 — cierre de pendientes y corrección de flujo — inicio 2026-12-09

- Rama: `redesign/manual-ux-2026-11-30`; HEAD de inicio `f6bef423348db4f7de17ca2033cebb34b165d02f`. Base protegida `main`: no modificar.
- Fuente visual revisada: `documentos/fuentes/manual/manual.html`, páginas 35–36; PDF de apoyo `Modulo 1.pdf`, páginas de archivo 15–16 (páginas impresas 35–36). La página 36 presenta los conectores amarillos y los cables entrelazados como un par visual contiguo, en ese orden.
- La auditoría encontró que el CSS de cuadrícula M5 apuntaba a `.image-sequence`, pero el HTML actual no contenía ese wrapper. Por tanto, la afirmación anterior de que la galería de conectores ya usaba esa cuadrícula no estaba respaldada por el DOM vigente.
- M5 5.3 tiene una oración partida por las imágenes `m2_prevencion_de_corto_circuito_1.png`, `_2.png` y `_3.png`; debe completarse antes del grupo visual.
- M5 tiene una advertencia de batería dentro de 5.2 y otra al final de la página, fuera de los tres paneles. Ambas repiten la instrucción de mantener conectada la batería, aunque la segunda aporta consecuencias adicionales. Se consolidarán en una sola advertencia dentro de 5.2, preservando las consecuencias y la regla de no desconectar como práctica general.
- El `<title>` de M5 aún dice «Seguridad y herramientas», en contradicción con su H1 vigente y la migración de herramientas.
- La fuente p.35 contiene la selección del relé según voltaje (12 V/24 V). M7 contiene imágenes y configuración de relés, pero no presenta directamente ese criterio textual. Se completará en M7, donde corresponde por tema; M5 conservará identificación y prevención de cables.
- El H1 de M3 aún dice «3. Herramientas y equipamiento técnico» aunque el contenido ya es recepción/preparación. El integrador heredado falla por ese título y además usa una comprobación textual demasiado amplia. Se corregirá el título y se endurecerá la validación por IDs/encabezado.

### Respaldos previos a implementación

Los blobs siguientes son copias inmutables exactas del contenido previo a la implementación (no se añaden como archivos visibles):
- M5 HTML: `e9f79d106d664a7a7232f41ae04163b039d90ab4`.
- M7 HTML: `d389d52c87faba67c525a59fa073ee2c212e8dfc`.
- M3 HTML: `0271c8d1e0c935d90c1af0df9af4deb4e254dbc0`.
- CSS: `8d42d4af2896706ef0758d0a25352dc750089d6d`.
- Integrador: `9c65b95d612583ae730e39466379431809401441`.
- Workflow extracción: `09fcb76be3941b76eee2f3cd6f21b37473abda1f`.
- Workflow QA visual: `1fc7f451f2afc80ef33864b8ef69d0d63286b9dd`.

### Alcance de implementación

1. Completar el texto de 5.3 antes de las imágenes; agrupar las dos figuras de p.36 en una cuadrícula responsive con orden fuente.
2. Consolidar las advertencias de batería en 5.2, sin eliminar consecuencias técnicas ni contradecir la norma de no desconectar la batería; incluir el caso Honda documentado en las normas del repositorio.
3. Actualizar el metadato de M5.
4. Incorporar en M7 el criterio de selección del relé por tensión nominal 12 V/24 V, fiel al texto fuente.
5. Corregir H1 y título de M3 para recepción/preparación; ajustar el integrador para validar panel/recursos y no confundir una mención editorial con el catálogo.
6. Añadir QA focalizado M5 en Chromium para 320–1440 px, carga de imágenes, alt, proporciones, secuencia p.36, galería, warnings, acordeones, overflow y capturas 390/1440 px.
7. Hacer que el workflow de extracción registre fragmentos localizados de Partes II/III para cotejar 5.1/5.2, sin imprimir documentos completos ni exponer datos ajenos al alcance.

**Estado de inicio:** auditoría registrada; respaldos creados; implementación aún no iniciada.


## MAN-M5-SRC-003 — restaurar criterios de suspensión de intervención (2026-12-09)

- Revisión del HTML actual detectó que el bloque de criterios de suspensión previamente incorporado no está presente en M5. El texto actual prohíbe cortes/pruebas en conductores de función no confirmada y advierte sobre SRS/comunicaciones, pero no reúne la falta de diagrama, documentación insuficiente, método no autorizado, sistemas críticos/redes ni acceso a alta tensión.
- Evidencia de implementación previa: `modulos/modulo5.html` en commit `cf4bf829fb7897cba62b4a18409714aead2bccac`, dentro de «Uso y precauciones» / «Criterios para suspender la intervención». Ese bloque ya había sido aceptado en `MAN-SRC-097` y se perdió en la estructura vigente.
- Acción: recuperar el criterio de suspensión en 5.3 como advertencia roja, manteniendo los límites: no intervención en alta tensión/propulsión, no pruebas exploratorias en airbags/CAN/LIN/salidas de módulos, detener y derivar a personal autorizado cuando corresponda. No añadir pinouts, valores, puntos de prueba ni pasos de intervención OEM.
- Backup previo a restauración: M5 HTML `a734ad739172e21407234a12ffd0afaaeff0306d`; QA M5 `f88d0a806363e039ddab09fd9fcf71e6c904cb01`.
- El QA focalizado deberá esperar tres avisos (batería, criterios de suspensión y nota importante), 17 imágenes totales y cero avisos fuera de los paneles.
- Estado: hallazgo confirmado; restauración pendiente.


## MAN-M5-SRC-003 — restauración de criterios de suspensión (2026-12-09)

- Se recuperó en M5 §5.3 el bloque aprobado anteriormente en `cf4bf829fb7897cba62b4a18409714aead2bccac`: uso del probador solo en circuitos conocidos; confirmación con multímetro antes de cortes/empalmes; prohibición de lámpara incandescente en CAN/LIN, airbags y salidas electrónicas; detención ante señales desconocidas/multiplexadas; suspensión por falta de identificación/documentación o método autorizado; derivación a personal autorizado cuando exista acceso a alta tensión en híbridos/eléctricos.
- El bloque se presenta como advertencia roja dentro de 5.3. No incorpora valores, pinouts, puntos de prueba ni instrucciones de intervención en alta tensión.
- La advertencia de batería se mantiene única dentro de 5.2; la nota de cables delicados de p.36 conserva triángulo amarillo. M5 queda con tres avisos y 17 etiquetas img (14 figuras de contenido y tres iconos de advertencia).
- El QA focalizado verifica presencia de los criterios y el conteo de avisos/imágenes en siete anchos.


## MAN-M5-ORDER-002 — fragmento residual tras la secuencia de imágenes (2026-12-09)

- En la revisión posterior a la primera corrección se encontró un fragmento duplicado «intención cortar al realizar un remache o un corte.» que permanecía al inicio del bloque «Técnicas en la utilización de herramientas», después de las tres imágenes. La oración completa ya está correctamente antes de esas imágenes; el fragmento residual debe retirarse para evitar una repetición y una apertura gramatical incompleta.
- Backup previo: M5 `177cd2f4d272d86d13654e53dacb0489f2d70f26`; QA `19e6bd8e91a300307baad4ca7099ad9fe52264b8`.
- Acción: retirar únicamente el fragmento duplicado, conservar íntegro el bloque de técnicas y añadir una aserción QA para impedir su reaparición.


## MAN-M5-ORDER-002 — corrección aplicada (2026-12-09)

- Se retiró el fragmento residual duplicado «intención cortar al realizar un remache o un corte.» que aparecía después de las tres figuras de prevención. La oración completa se conserva antes de las figuras y el bloque «Técnicas en la utilización de herramientas» inicia ahora con su encabezado íntegro.
- El test Chromium y el integrador comprueban la ausencia del fragmento.


## MAN-M5-SOURCE-004 — ampliación del cotejo Word (2026-12-09)

- Se amplió la extracción focalizada para incluir Partes I, II y III del DOCX, no solo II/III, porque los apartados 5.1/5.2 pueden proceder de la Parte I.
- Para Parte III se imprimen también los contextos de las referencias de medios `image21`, `image22`, `image24` y `image25`, con el fin de documentar la discrepancia de orden Word/PDF sin asumir que el orden de relaciones OOXML equivale al orden visual de la página.
- El cotejo visual PDF p.36 mantiene la secuencia conectores amarillos → cables entrelazados; el orden de referencias Word queda sujeto a comprobación contextual.


## MAN-M5-CLOSE-002 — separar detalle de herramientas y resumen de seguridad (2026-12-09)

- La revisión de M1 §1.4 confirma que el detalle de multímetro y probador de línea, sus tipos, limitaciones y precauciones ya está ubicado en el destino solicitado, junto con los criterios técnicos de uso. Repetir en M5 la lista de uso del probador y el multímetro duplicaría el contenido que se trasladó a M1.
- Ajuste: M5 §5.3 conservará solo el resumen de suspensión de intervención: falta de diagrama/documentación, conductor o señal no identificados/multiplexados, método no autorizado, posible afectación de sistemas críticos/redes y acceso a alta tensión en híbridos/eléctricos. El detalle de uso de instrumentos permanece en M1 §1.4.
- El criterio de seguridad en M5 no se elimina; se compacta para evitar duplicación y mantenerlo en el módulo de prevención.
- Backup previo: M5 `c479d8902761342fa5dde36e5368ee050cd9c48f`; M7 `9be54a80a979ef06a62a88cb80c96ff1a3359f21`; QA `d34cc22da5487b1bbdf5ed9013bae003e0d520e6`; integrador `c9b05a4189fa6490c616b11c1a1e1bb9fbaf4017`; matriz `7d200a501b4e1a58919ca5cd247f74c184b06fe0`.


## MAN-M5-CLOSE-002 — compactación del aviso y trazabilidad (2026-12-09)

- El detalle de uso del multímetro y probador de línea queda en M1 §1.4; M5 §5.3 conserva únicamente los criterios de suspensión y derivación, para no duplicar instrucciones trasladadas.
- La matriz de trazabilidad se actualizó: Parte III herramientas → M1 §1.4; VI.3 selección del relé por 12/24 V → M7. La fuente Part III, párrafo 54, fundamenta la diferencia habitual entre vehículos ligeros (12 V) y pesados (24 V); el párrafo 56 respalda no desconectar batería como práctica general.
- La advertencia M5 sigue en rojo y mantiene los criterios de falta de diagrama/documentación, señal desconocida/multiplexada, método no autorizado, sistemas críticos/redes y alta tensión.


## MAN-M5-IMG-003 — completar composición de grupos de imágenes (2026-12-09)

- La auditoría histórica identificó cuatro grupos de imágenes con desplazamiento horizontal. La cuadrícula p.36 (_9/_10) ya está implementada; quedan por normalizar los grupos `m2_i_medidas_de_seguridad_1–3`, `m2_prevencion_de_corto_circuito_1–3` y `_4–5`.
- Se organizarán como cuadrículas explícitas: tres imágenes en 3 columnas en escritorio amplio, 2 en tablet y 1 en móvil; pares en 2 columnas en escritorio y 1 en móvil. Se conservarán el orden, proporción y alt.
- El apartado 5.1 se reorganizará con subtítulos claros; se mantendrán las imágenes en su grupo y se mejorará la lectura en móvil con alineación izquierda. El texto de 5.3 se estructurará con subtítulos/listas sin alterar su sentido.
- Backups exactos: M5 `f9f4926ab23e678288733350526e820d2d45ff9e`; CSS `412d66702b2e147d8f656f55945a5e0a98a24177`; QA `3d771f217eac3864acbca44f779f11fa3284f1b0`.


## MAN-M5-IMG-003 — implementación de cuadrículas y estructura editorial (2026-12-09)

- M5 §5.1 ahora presenta subtítulos claros (espacio de trabajo, información del modelo, guantes/gabacha y vestimenta) y conserva las tres figuras de seguridad en una cuadrícula 3/2/1 columnas según ancho.
- M5 §5.3 agrupa las figuras `_1–_3` en 3/2/1 columnas y `_4–_5` en 2/1; la galería `_9–_10` de p.36 permanece en 2/1. Se mantiene orden y alt.
- El texto de 5.3 se organiza con subtítulos, párrafos y listas semánticas para coaxial, fibra óptica y cables comunes. En móvil, los bloques de texto se alinean a la izquierda para evitar espacios excesivos de la justificación.
- El test focalizado y el integrador validan los tres grupos, la galería p.36, el flujo de texto y la alineación móvil.


## MAN-M5-IMG-003 — revisión renderizada inicial (2026-12-09)

- Las capturas del primer pase de cuadrículas (390 y 1440 px) muestran los grupos de seguridad personal y prevención de cortocircuitos en filas ordenadas en escritorio y en una columna en móvil; los pares de destornillador y cables también se adaptan sin scroll horizontal. La alineación izquierda en móvil mejora la lectura.
- Las métricas de columnas, carga de 17 imágenes, 3 avisos y overflow pasaron en los siete anchos. El único fallo del primer test fue una aserción de frase que aún esperaba la redacción anterior; el texto actual está completo con «cortar accidentalmente un conductor durante el remachado o el corte». Se actualizó la aserción para reflejar el texto final.
- Backups previos QA `ec79a281d169a77d7bfd458fe2fd5ba697b97f5b`; integrador `1e79d2e716a15ee32ccc531c1bd0d295d8c3268d`.


## CIERRE FINAL — MAN-M5-VISUAL-004 / MAN-M5-IMG-003 (2026-12-09)

<badge>COMPLETADO</badge>

### Estado final de M5

- Estructura final: **3 acordeones y 3 paneles** (5.1–5.3). El catálogo de herramientas no permanece en M5; su contenido está en M1 §1.4.
- Inventario: **17 elementos de imagen** (14 figuras de contenido y 3 iconos de advertencia), 16 rutas únicas. Las rutas cargan, las figuras tienen texto alternativo y los iconos decorativos mantienen alt vacío con texto adyacente.
- Grupos responsive: seguridad personal `m2_i_medidas_de_seguridad_1–3` y prevención de cortocircuitos `m2_prevencion_de_corto_circuito_1–3`: 3 columnas en escritorio amplio, 2 en tablet y 1 en móvil. Técnica de destornillador `_4–5` y cables/conectores `_9–10`: 2 columnas en escritorio y 1 en móvil. Sin scroll horizontal.
- M5 §5.1: subtítulos y párrafos claros para espacio de trabajo, información del modelo, guantes/gabacha y vestimenta; imágenes agrupadas.
- M5 §5.2: prevención de accidentes y una sola advertencia de batería, con consecuencias de desconexión y recomendación de seguir el procedimiento del fabricante.
- M5 §5.3: prevención de cortocircuitos, uso de herramientas, protección de superficies e identificación de cables ordenados con subtítulos, párrafos y listas. La oración sobre cortes accidentales está completa y no queda un fragmento duplicado después de las imágenes.
- El título de página refleja «Seguridad y prevención de riesgos». La nota IMPORTANTE utiliza triángulo amarillo; las advertencias de riesgo usan triángulo rojo con proporción conservada.
- En móvil, los bloques de texto se alinean a la izquierda para evitar espacios excesivos de la justificación.

### Cotejo de fuentes y ubicación entre módulos

- Parte I/II: el detalle de herramientas, multímetro y probador de línea se conserva en M1 §1.4. M5 mantiene solo el resumen de criterios para suspender una intervención; no duplica el procedimiento de instrumentos.
- M5 §5.1 es contenido complementario de seguridad del manual web: la búsqueda dirigida en Word Partes I–VII no encontró un apartado fuente equivalente directo. Se conserva como complemento y no se atribuye a una sección Word inexistente.
- M5 §5.2: la prevención de lesiones/daños por herramientas corresponde a los contenidos de Parte II, párrafos 65–70; la advertencia de batería se relaciona con Parte III, párrafo 56.
- M5 §5.3: prevención y uso seguro de herramientas se cotejó con Parte II, párrafos 65–70; los tipos de cable coaxial/fibra óptica con Parte III, párrafos 111–117. Los criterios de suspensión siguen MAN-SRC-097.
- Parte III, párrafo 54: selección de relé según tensión habitual de 12 V en vehículos ligeros y 24 V en pesados; la explicación se ubica en M7 y exige comprobar el marcado/diagrama del relé específico.
- Corrección de trazabilidad: las referencias Word Parte III `image24`, `image25` y `image28` aparecen en el párrafo 131 de higiene/limpieza, no son la pareja de cables/conectores. Los medios de cableado aparecen en párrafos 111–117 (image21/image23/image22); la higiene p.141–146 corresponde a M4 §4.4.5. Se retira la afirmación histórica que atribuía image24/25 al orden de cables.
- La página PDF p.36 muestra conectores amarillos antes de cables entrelazados; M5 conserva ese orden visual con `_9` antes de `_10`.

### Evidencia de verificación

- Chromium M5, run **48349571762**: **PASS**, 7 viewports (320, 360, 390, 430, 768, 1024 y 1440 px), 0 incidencias. Incluye verificación de grupos, columnas, carga/alt, advertencias, proporciones y overflow.
- Capturas renderizadas 390 y 1440 px inspeccionadas: grids ordenados en escritorio y una columna en móvil; sin scroll horizontal.
- HTML5 conformance run **48347387579**: PASS. CSS conformance run **48347387512**: PASS. Pages build run **48349569224**: PASS.
- Prueba de navegación/teclado run **48349571762**: PASS; ahora verifica herramientas en M1 §1.4 y recepción/formulario en M3.
- El integrador focalizado de herramientas confirmó M1 §1.4, M3 recepción/preinstalación y M5 seguridad en run **48348014993** antes de fallar en un paso independiente de Dashcam JC371.

### Límites fuera del cierre M5

- La suite general mantiene una comprobación de periféricos M7 fallida por falta de explicaciones adicionales sobre GV310LAU, pines MICP/AGND, pines 9/10 y velocidad máxima. No es un defecto de M5 ni se alteró ese contenido en este cierre.
- El workflow de extracción de fuentes run **48348014993** completó la extracción/cotejo y pasó el integrador M5, pero terminó fallando después en `scripts/integrar_dashcam_jc371.py` por falta de `documentos/gestion/Tareas_activas_36.md`. No afecta los archivos ni el QA de M5.
- La rama base `main` permanece sin cambios.

**Resultado:** M5 queda cerrado y listo en la rama de trabajo. Los fallos externos de M7/Dashcam quedan identificados por separado y no se presentan como aprobaciones.
