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
