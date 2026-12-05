# Auditoría MAN-UX-EDITORIAL-MOCKUPS-001 — M1–M12

- Fecha: 2026-12-05.
- Rama: redesign/manual-ux-2026-11-30.
- Alcance: auditoría editorial/visual de los doce módulos y del sistema CSS compartido. No se modificó HTML de producción.

## Archivos revisados

- assets/css/style.css.
- modulos/modulo1.html a modulos/modulo12.html, consultados secuencialmente para reducir memoria.
- assets/js/main.js y assets/js/navigation.js, para respetar el comportamiento ya validado de acordeones, hash y menú.

## Inventario estructural

Los conteos son recuentos directos de etiquetas HTML, no una evaluación de calidad ni de cantidad de contenido técnico.

| Módulo | H1 | H2 | H3 | H4 | IMG | Tablas | Listas | Acordeones |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| M1 | 1 | 2 | 11 | 5 | 2 | 2 | 12 | 4 |
| M2 | 1 | 3 | 10 | 5 | 18 | 0 | 8 | 4 |
| M3 | 1 | 12 | 19 | 0 | 33 | 0 | 10 | 1 |
| M4 | 1 | 11 | 15 | 3 | 22 | 0 | 19 | 5 |
| M5 | 1 | 9 | 10 | 0 | 33 | 0 | 12 | 4 |
| M6 | 1 | 3 | 3 | 0 | 2 | 0 | 10 | 7 |
| M7 | 1 | 5 | 10 | 9 | 11 | 0 | 14 | 5 |
| M8 | 1 | 3 | 14 | 0 | 2 | 3 | 9 | 4 |
| M9 | 1 | 2 | 1 | 0 | 1 | 0 | 3 | 3 |
| M10 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 5 |
| M11 | 1 | 3 | 0 | 0 | 2 | 1 | 1 | 3 |
| M12 | 1 | 1 | 0 | 0 | 28 | 4 | 0 | 19 |
| **Total** | **12** | **55** | **93** | **22** | **154** | **11** | **99** | **64** |

Los 64 acordeones tienen su panel adyacente y no se detectaron acordeones anidados. Las cifras IMG incluyen todos los elementos img, por lo que pueden incluir iconos y no solo fotografías o diagramas.

## Sistema visual actual

El CSS ya define una identidad neutral consistente:

- Variables: primary #3f454b, bg #f3f4f5, text #25282b, muted #646a70, border #d8dadd, surface #fff y surface-soft #f7f8f8.
- Tipografía system-ui; line-height 1.65; H1 fluido con clamp; H2 1.4rem; H3 1.15rem.
- Contenedor de lectura hasta 1100px; layout lateral de 280px en escritorio; cambio a una columna en 850px.
- Acordeones/paneles con foco visible y ARIA; imágenes técnicas con object-fit: contain y altura editorial base 260px.
- Componentes compartidos: warning-box, control-table, img-container, image-sequence, inspection-image-pair, procedure-steps, source-image-figure, table-scroll y table-scroll-hint.
- Flujos especializados: diagnostic-flow y feasibility-flow; M3 usa pasos con medios asociados.

## Hallazgos editoriales

1. La base tipográfica, los colores, el contenedor y el acordeón ya son coherentes. El mockup debe reutilizarlos, no introducir una identidad paralela.
2. La jerarquía H2/H3/H4 varía entre módulos. No debe forzarse el mismo número de encabezados: debe respetarse la estructura semántica de cada tema.
3. Las imágenes se presentan con distintos patrones según el contenido. Se necesita un ejemplo compartido que cubra figura individual, secuencia horizontal y medio asociado a un paso, sin recortar diagramas.
4. Las tablas deben conservar encabezados semánticos y desplazamiento horizontal accesible cuando excedan el viewport.
5. Las cajas de advertencia deben conservar el tratamiento neutral existente y distinguirse por texto/estructura, no depender solo del color.
6. Hay clases especializadas por módulo y varias capas de ajustes CSS. No se recomienda una refactorización masiva antes de validar un patrón común.

## Decisión

Crear primero un prototipo editorial de referencia, fuera de la navegación de producción, que reutilice style.css y main.js y presente componentes representativos. Usar placeholders locales, sin imágenes externas ni diagramas técnicos inventados. No modificar todavía modulos/modulo1.html a modulo12.html.


## Prototipo implementado — 2026-12-05
- Archivo: documentos/gestion/mockups/Mockup_Editorial_M1-M12.html.
- Reutiliza style.css y main.js; no incorpora navigation.js ni se agrega al índice de producción.
- Componentes representados: portada, navegación de muestra, acordeones, warning-box, procedure-steps, control-table con table-scroll, source-image-figure, image-sequence y pies descriptivos.
- Los recursos visuales son placeholders locales con nombres accesibles; no se usan imágenes ni fuentes externas y no se alteran módulos M1–M12.
- QA preparado: HTML5 incluye el prototipo; axe incluye 390/1366; navegación visual incluye 390/768/1366, overflow, recursos locales, autoavance y teclado. Resultado pendiente.


## Primera ejecución QA y ajuste
- HTML5: SUCCESS, 0 errores; JS syntax PASS; CSS 0 errores.
- Navegación visual: timeout en autoavance del mockup. La prueba partía de un panel ya abierto por markup y dependía de un enlace hash para armar el estado activo. Se ajustó el escenario para cerrar y reabrir manualmente el primer acordeón antes de medir el avance, replicando la interacción real del usuario.
- No se cambió main.js ni el comportamiento de producción. Nueva ejecución pendiente para determinar el resultado con el escenario corregido.


## Cierre QA — 2026-12-05
- Commit de corrección de escenario: f629c8c9798a3fc1bd7dd3380b8fb2b54176e583.
- GitHub Actions run 47488536686: SUCCESS.
- Navegación y teclado: 230/230 PASS; responsive: 136 ejecuciones PASS, 0 incidencias; axe-core: 28 escaneos, 0 violaciones, 0 críticas/serias.
- Nu HTML Checker del commit anterior del prototipo (run 47488083869): SUCCESS, 0 errores; JS syntax PASS; CSS 0 errores.
- El escenario ahora activa el acordeón por cierre y reapertura manual antes de medir autoavance. No fue necesario modificar main.js ni ningún módulo de producción.
- Comparación de referencia M1/M3/M8/M12: los módulos ya implementan wrappers de tabla accesibles; M3 cuenta con pasos y medios asociados; M12 mantiene imágenes con alt descriptivo. El prototipo sirve como patrón de referencia, no como mandato para duplicar captions o uniformar jerarquías.
- Auditoría transversal M1–M12: 0 imágenes sin atributo alt; tablas en todos los módulos que las contienen dentro de regiones table-scroll con role, aria-label y tabindex. Se detectaron 32 figuras sin figcaption (4 en M3 y 28 en M12), pero los alt existentes describen las imágenes; no se añadieron pies redundantes automáticamente. Revisión editorial de captions queda como mejora futura si aporta información distinta.
- Estado: COMPLETADA para prototipo, auditoría editorial y QA automatizado. Sin cambios en HTML/CSS/JS productivo. Beta manual/lector de pantalla permanece pendiente global.
