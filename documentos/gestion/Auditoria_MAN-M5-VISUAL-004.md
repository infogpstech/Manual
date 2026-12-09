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
