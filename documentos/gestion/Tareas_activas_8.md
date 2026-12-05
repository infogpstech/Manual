# MAN-UX-IMG-FLOW-003 — fase semántica de figuras y leyendas

- Fase: UX100.
- Estado: corrección semántica implementada y pruebas estáticas aprobadas; QA visual real pendiente.
- Requisito derivado: las leyendas de figuras deben permanecer visualmente asociadas a su imagen; un párrafo adyacente que contiene EM impide aplicar float.
- Auditoría: 97 figuras .img-container en M1–M10: M1 0, M2 15, M3 30, M4 15, M5 27, M6 1, M7 9, M8–M10 0. De ellas, 14 son hijas directas de .text-block, seis están anidadas en descendientes de .text-block y 77 están fuera. Se detectó un caso en M5: m5_multimetro_digital.svg, seguida por la leyenda «Ilustración referencial; el diseño y las funciones pueden variar según el modelo».
- Cambio: image-layout.js detecta un EM en el párrafo hermano inmediato anterior o posterior y mantiene la figura en bloque mediante figure-block-context. No cambia HTML, CSS, texto, assets, rutas ni orden DOM.
- Respaldo exacto: blob SHA d645db8af11fbcfd521971dc37901199414f2400.
- Pruebas: node --check PASS; harness DOM 6/6 PASS; Code Review estático 0 blocking / 0 non-blocking.
- Mockup WeasyPrint escritorio/móvil PASS dentro de su alcance; Chromium headless no terminó por timeout/errores zygote/DBus. No se declara QA visual real.
- Pendiente: prueba de navegador autorizado desktop/tablet/móvil y revisión real de figura/leyenda. No cerrar la tarea hasta ejecutar esa validación.


## MAN-UX-NAV-INDEX-001 — revisión estática complementaria (2026-12-02)
- index.html conserva un toggle con aria-controls="manual-sidebar", aside con ID correspondiente y carga diferida de navigation.js.
- Escritorio (min-width:851px): portal-layout de dos columnas, sidebar visible/sticky y toggle oculto.
- Móvil/tablet (max-width:850px): sidebar drawer fijo oculto por defecto; apertura mediante .is-open, overlay, bloqueo de scroll y sincronización de aria-hidden/aria-expanded; Escape y ciclo de foco implementados.
- M3 tiene un único acordeón/panel y 11 encabezados data-toc-label; el sub-TOC de M3 no se duplica entre acordeones.
- Sin cambios funcionales. QA real de navegador, teclado y responsive pendiente.


### MAN-UX-NAV-INDEX-001 — regresión estática independiente (2026-12-02)
- 195 referencias locales href/src en index y M1–M10; 0 destinos de archivo rotos y 0 fragmentos cruzados sin destino.
- IDs duplicados 0. Acordeones 38/38 con type=button, panel adyacente con ID único y ARIA dinámico gestionado por main.js.
- main.js presente en 10/10 módulos; toggles de navegación 10/10 más index con aria-controls/aria-expanded.
- Sin cambios de código. QA real de teclado, lector de pantalla, consola y responsive pendiente por navegador autorizado. Evidencia: Auditoria_Navegacion_Estatica_2026-12-02.md.


## MAN-UX-IMG-FLOW-003 — ampliación de QA real de figura/leyenda M5 (2026-12-03)
- Tras disponer de Chromium se amplía la suite para visitar también `modulos/modulo5.html` en 360, 768 y 1366 px.
- Criterios: `image-layout.js` asigna `figure-block-context` al SVG del multímetro; la leyenda en cursiva permanece en el párrafo hermano inmediato posterior; el párrafo queda debajo de la figura; float computado none; imagen cargada y página sin overflow/errores JS.
- Capturas específicas `production-m5-360/768/1366.png` se adjuntan al artefacto QA visual.
- Sin cambios al módulo productivo ni al algoritmo de distribución. La prueba de navegador se ejecuta antes de cerrar UX100.


### MAN-UX-IMG-FLOW-003 — refinamiento de prueba Chromium
- Run `47005956821`: 40/40 mockups PASS; las tres comprobaciones M5 productivo fallaron solo por un criterio de test demasiado estricto: el SVG apaisado recibe correctamente `figure-block-horizontal`, no `figure-block-context`.
- En los tres viewports, leyenda adyacente y debajo, float none, SVG cargado y sin overflow. Se ajusta el test para aceptar ambos estados de bloque.
- No es defecto del producto; pendiente repetir test con criterio correcto.


### Cierre MAN-UX-IMG-FLOW-003 — figura y leyenda contextual M5 (2026-12-03)
- Estado: **PASS / cerrada** en el alcance de asociación responsive de figura y leyenda.
- Run `47006495244` SUCCESS; QA extendida 43/43 PASS: 40 mockups M1–M10 y M5 productivo a 360/768/1366 px.
- M5: `m5_multimetro_digital.svg` cargado; `figure-block-horizontal` (bloque, no float); leyenda en cursiva permanece en el párrafo hermano inmediato debajo; sin overflow ni errores JS.
- Captura 360 px inspeccionada; artefacto `15671372944` contiene las tres capturas productivas y reportes.
- No fue necesario modificar el algoritmo `image-layout.js`, HTML productivo, CSS ni contenido.


### MAN-UX-NAV-INDEX-001 — QA Chromium de navegación (2026-12-03)
- Run `47007025735` y repetición `47009179316`: 45/45 comprobaciones PASS. TOC 10 módulos/60 enlaces, menú móvil ARIA/foco/Tab/Shift+Tab/Escape, deep links M1–M10, Enter/Space de acordeón y retorno al índice.
- Artefacto `15671498014`. La validación automatizada de navegación queda aprobada; revisión manual de sidebar/scroll visual en desktop y lector de pantalla permanece abierta.
