# MAN-M3-SOURCE-SEQ-004 — cotejo y corrección integral del Módulo 3

- Fecha: 2026-12-09.
- Rama: `redesign/manual-ux-2026-11-30`.
- Fase: implementación y verificación estática.

## Requisitos
1. Comparar `modulos/modulo3.html` con la fuente HTML `documentos/fuentes/manual/manual.html`, secciones V (páginas 23–32) y VI (páginas 32–37).
2. Corregir las omisiones confirmadas, el orden de los temas y la numeración; no limitarse a registrar hallazgos.
3. Comprobar que las imágenes se mantengan en la secuencia temática de la fuente y que no existan rutas rotas.
4. Comprobar si el contenido fuente que no aparece en M3 fue migrado al módulo que le corresponde antes de considerarlo omitido.
5. No modificar `main`; trabajar únicamente en `redesign/manual-ux-2026-11-30`.

## Implementación realizada
- Añadida la solicitud de documentos del vehículo en la aproximación inicial, junto a la solicitud de llaves/control.
- Reubicado «Registro de la Orden de Trabajo» después del inicio del procedimiento de instalación; conservado su contenido y numerado como 3.1.15.
- Añadidos encabezados para verificación de testigos (3.1.8), verificación de funciones eléctricas (3.1.9) y aspectos/funcionalidades (3.1.10).
- Restaurados los detalles fuente faltantes de inspección física interior: plásticos/paneles, parabrisas/polarizado, tapizados/alfombras y ajustes de asientos.
- Alineada la numeración de inspección interior, exterior, comunicación de resultados e inicio de instalación; corregida la numeración de sus subsecciones.
- Numerada la jerarquía de baterías, conexiones, verificación de voltaje en cabina y selección de relé.
- Confirmado que tipos de cables (páginas 35–36) están en M5 y limpieza/higiene (página 37) está en M6; no duplicar esos bloques en M3.

## Verificación
- 40 referencias de imagen; 39 recursos únicos; cero rutas inexistentes.
- Cero IDs HTML duplicados.
- La imagen de comunicación al cliente aparece una sola vez dentro de la sección correspondiente.
- Comparación de diff/HTML estática completada.
- No se ejecutó navegador ni QA visual responsive; no declarar PASS visual.
- Fuente página 27: discrepancia Smart Key entre texto (una pulsación) y secuencia ilustrada (dos); pendiente confirmación.
- Páginas 24–26: extracción textual insuficiente por contenido rasterizado; pendiente cotejo visual directo.

## Estado
Implementación textual y estructural aplicada. Pendiente QA visual fuente/web y resolución de la discrepancia Smart Key.


## MAN-M3-VISUAL-003 — fidelidad visual de imágenes (2026-12-08)

- Fase: implementación visual y QA.
- Alcance: exclusivamente M3, con cotejo de páginas fuente 23–37.
- Requisitos derivados:
  1. Respetar el orden y contexto de cada figura.
  2. Ajustar tamaño y proporción de cada imagen a su composición fuente, no a una regla general única.
  3. Conservar alineación y separación de las figuras individuales y agrupadas.
  4. Evitar que `image-layout.js` sobrescriba las dimensiones editoriales de infografías/formularios/testigos.
  5. Adaptar las composiciones para móvil sin recortes, deformación ni desbordamiento.
  6. Mantener botones, acordeones y panel lateral intactos.
  7. No duplicar en M3 los contenidos de p.35–37 que corresponden a M5/M6.
- Implementación aplicada: CSS específico para p.27–35 y atributos estáticos/clases semánticas en M3. Detalle y respaldo en `Auditoria_MAN-M3-SOURCE-SEQ-004.md`.
- Commits de implementación: `aee4880eec2871802446066c9c4a33c2472c0aba` (CSS), `eddac2c7f5f601e9024aadb61351a3bb626313b2` (HTML).
- Pendiente obligatorio: QA visual real en navegador móvil/escritorio y revisión de capturas. No marcar completada hasta comprobar la salida renderizada.
- Consulta técnica pendiente sin resolver: Smart Key en p.27.
- Estado: IMPLEMENTACIÓN APLICADA; QA VISUAL PENDIENTE.


### Seguimiento QA responsive — 2026-12-08
- El primer job de baterías `147985415676` del run `48210569119` falló en los tres viewports por expectativas de dos columnas para galería interior y diagramas; se adaptó el CSS a dos columnas proporcionales en móvil.
- Se limitó el apilado de pasos impares a 700 px para conservar el diseño de dos columnas en tablet.
- Commits correctivos: `62b82858a1a09668491fc0866ea9ca6aa5ec33d1` y `6fb8081b265f4e73b9d9d7885d0766197858999c`.
- Estado: retest en cola/ejecución; no cerrar hasta confirmar PASS en el último commit y revisar capturas.


### Resultado de QA focalizado M3 — 2026-12-08
- QA de imágenes M3: run `48211545664`, job `147988749063`: PASS en 7 viewports, 0 incidencias.
- QA de secuencia y composición: run `48211545664`, job `147988750499`: PASS en 390, 768 y 1366 px, 0 incidencias.
- Confirmado: 40 imágenes cargadas, 0 rotas, 0 alt ausentes, 0 overflow horizontal, 0 errores JS/consola.
- CSS parser PASS (`48211244047`), HTML5 PASS (`48211545705`), axe-core PASS (`48211545664`, job `147988749756`).
- Capturas de escritorio y móvil revisadas.
- Estado de la tarea: IMPLEMENTACIÓN Y QA FOCALIZADO M3 COMPLETADOS. La suite global `chromium-responsive` continúa pendiente; no afecta a los PASS específicos ya obtenidos.


### Revalidación tras consolidación CSS — 2026-12-08
- El QA focalizado M3 había pasado en 7 viewports y la secuencia en 3 viewports; posteriormente se consolidaron selectores CSS para cumplir el límite de tres capas previsto por el script de extracción.
- Se corrigió también el nombre accesible del grupo de fotografías exteriores.
- CSS commit: `d09cf2a90c052a99249710964aa27ce90183c962`; HTML commit: `19ac0d41957163871f179d2d8389c111e8457f41`.
- Estado actual: revalidación de extracción, CSS/HTML y QA visual focalizado pendiente sobre el CSS consolidado. Los PASS anteriores corresponden al estado anterior de CSS.


### Resultado de revalidación sobre CSS consolidado — 2026-12-08
- Extracción/integración M3: PASS para infografía image16/image17, imágenes de recepción 14/15, imágenes de seguridad y figuras vectoriales. No se generaron recursos duplicados.
- QA imágenes M3: run `48212333108`, job `147991426294`: PASS en 7 viewports.
- QA secuencia/composición: run `48212333108`, job `147991426147`: PASS en 390/768/1366 px.
- CSS parser PASS (`48212190295`); HTML5 PASS (`48212333211`).
- 40 imágenes cargadas; 0 rotas; 0 alt ausentes; 0 overflow horizontal; 0 errores JS/consola.
- El workflow de extracción global terminó FAIL posteriormente en el paso M11 ST-907; el script informa que no encontró figura para reemplazo y conserva la figura ya validada. No afecta las validaciones M3 que finalizaron PASS.
- Estado: IMPLEMENTACIÓN M3 Y QA FOCALIZADO COMPLETADOS. Suite global responsive/axe-core pendiente de finalización.


### MAN-M3-PAPER-FORMS-001 — órdenes como hojas grandes (2026-12-08)
- Alcance: orden de instalación y orden de trabajo del Módulo 3.
- Requisito: cada infografía debe simular una hoja de papel blanca, grande y centrada; conservar proporción natural, sin recorte ni deformación; ocupar el ancho útil en móvil y permitir ampliación.
- Implementación: clases semánticas diferenciadas y CSS de hoja hasta 780 px; enlace de ampliación en ambas. Commits HTML `ec214d4c375b3b1a38d003d200efbb0760fad41b`, CSS `40c6efc915ba8d93597e21b440fca943dbf2f07e`.
- Respaldo y hallazgo en `Auditoria_MAN-M3-SOURCE-SEQ-004.md`.
- Estado: implementación aplicada; comparación de diff y QA renderizado en escritorio/móvil pendientes antes de cierre.


### Cierre MAN-M3-PAPER-FORMS-001 — 2026-12-09
- Implementación HTML/CSS completada para orden de instalación y orden de trabajo; ambas se presentan como hojas blancas grandes, centradas, sin recorte/deformación, con ampliación directa.
- QA visual Chromium M3 PASS: run `48214406158`, job `147998436274`; 7 viewports (320–1440 px), 0 fallos, 0 imágenes rotas, 0 alt ausentes, 0 overflow y 0 errores JS/consola.
- Capturas revisadas manualmente: escritorio 1440 px y móvil 390 px, artefacto `qa-m3-image-layout-570`.
- CSS conformance y HTML5 conformance PASS. QA de orden de baterías M3 PASS.
- Estado: COMPLETADA. No se modificaron botones, acordeones, panel lateral ni recursos originales.
- Pendiente general del Módulo 3 que permanece separado: consulta Smart Key de p.27; no se cierra por suposición. Suites globales responsive y axe-core estaban aún en ejecución al registrar este cierre.


### MAN-M3-IGNITION-CLARIFICATION-001 — aclaración Smart Key (2026-12-09)
- Se incorpora al paso «Encendido del vehículo» la variación real del modo de ignición en sistemas Push to Start: dos pulsaciones en muchos modelos, una pulsación en otros y activación únicamente al arrancar el motor en ciertos vehículos.
- Se elimina la lectura ambigua de «no aplicar un número universal» como única orientación y se explica qué hacer: seguir el procedimiento del fabricante para la variante exacta y verificar el estado en el tablero; si solo aparece con el motor en marcha, revisar entonces los testigos.
- Cambio limitado al texto del paso de encendido. Sin cambios en imágenes, orden, CSS, botones, acordeones o panel lateral.
- Respaldo HTML previo: blob `aac6e22c683e518904590b4479176799750d4f4f`. Implementación y diff acotado registrados en auditoría.
- Estado: ACLARACIÓN INCORPORADA; discrepancia editorial Smart Key cerrada. QA focalizado de contenido y estructura pendiente de confirmación posterior al commit.


#### Verificación posterior — 2026-12-09
- Commit de implementación: `113b1365a755ebd4cff615dae95c073ce6601229`.
- Revisión estática del párrafo publicado: PASS. Se verificó presencia única de los tres escenarios (dos pulsaciones, una pulsación y activación solo con motor en marcha), referencia al procedimiento del fabricante para la variante exacta y comprobación de testigos.
- Integridad del módulo: PASS. Se conservaron los tres acordeones existentes, el panel lateral y la figura Smart Key; no se modificaron CSS, imágenes ni estructura de controles.
- No se ejecutó una nueva captura visual ni una suite de navegador: el cambio es exclusivamente textual y no altera la presentación. El QA visual M3 anterior sigue siendo válido para los elementos visuales sin cambios.
- Estado: DISCREPANCIA SMART KEY CERRADA. MAN-M3-IGNITION-CLARIFICATION-001 COMPLETADA.
