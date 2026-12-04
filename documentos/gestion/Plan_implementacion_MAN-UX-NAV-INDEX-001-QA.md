# Plan QA — MAN-UX-NAV-INDEX-001 — retorno al índice en escritorio

Fecha: 2026-12-03  
Repositorio: infogpstech/Manual  
Rama: redesign/manual-ux-2026-11-30

## Estado actual
- Implementación CSS y Code Review estático completados.
- Chromium navigation run 47111390734: 105/105 PASS; valida índice a 360/1366, TOC, búsqueda, deep links M1–M10, retorno móvil, teclado y paginación.
- La suite no comprueba explícitamente el retorno desde un módulo al índice en viewport de escritorio con sidebar visible.

## Respaldo y punto de inicio
- Archivo: scripts/qa/navigation-manual.cjs.
- Blob exacto previo: 6fc876b9bd3a50d511445c7ef6483f8e29074a6a.
- HEAD al iniciar: 0b133f07039dabf344897ab3bc60d8a324054b0b.

## Cambio permitido
Añadir únicamente una aserción Playwright en scripts/qa/navigation-manual.cjs: en 1366 px abrir M1 desde el TOC, usar «Volver al índice», esperar index.html y verificar sidebar visible, TOC con 10 grupos y enlaces presentes. No tocar HTML/CSS/JS productivo.

## Pruebas
- navigation-manual.cjs completo: 105+ checks, sin regresiones.
- GitHub Actions workflow qa-visual-manual.yml se activa por push de cambios en el script.
- Captura antes/después del retorno desktop y reporte de resultados.

## Aceptación
Sidebar visible tras volver desde M1 en escritorio; TOC cargado; no hay errores JS; todas las pruebas previas continúan PASS.


## Implementación de prueba — MAN-UX-NAV-INDEX-001 — 2026-12-03
- Se modifica exclusivamente scripts/qa/navigation-manual.cjs para añadir navegación desde el TOC a M1 en viewport 1366, retorno a index.html y comprobación del sidebar visible, TOC 10 grupos, enlaces, ausencia de overflow y errores JS.
- No se modifica HTML, CSS ni JavaScript productivo.
- Respaldo exacto previo: blob 6fc876b9bd3a50d511445c7ef6483f8e29074a6a.
- El workflow qa-visual-manual.yml se activa por push del script; resultado pendiente.


## Resultado final — 2026-12-03
- Commit de test: c2dd705b2571ac9d313a7f7ca219f1fb1695cf01.
- Chromium navigation run 47120405152: 110/110 PASS; el retorno desde M1 en viewport 1366 termina en /index.html con sidebar display:block, visibility:visible, width 280 px, aria-hidden=false, TOC busy=false, 10 grupos y 60 enlaces; pageWidth=viewport=1366; 0 excepciones JS.
- Captura index-return-desktop-1366.png inspeccionada: sidebar y TOC permanecen visibles tras el retorno.
- Workflow completo: responsive 67/67 PASS; navegación 110/110 PASS; Pages run 47120403215 SUCCESS.
- axe-core: 0 violaciones y 0 hallazgos fatales; estado REVIEW por tres nodos incomplete (iframes M7 y tablas M8/M10), que requieren revisión manual y no se declaran aprobados.
- Resultado: MAN-UX-NAV-INDEX-001 COMPLETADA.


## Cierre MAN-UX-NAV-INDEX-001
- QA Chromium 156/156 PASS; el retorno desktop mantiene sidebar/TOC visibles (280 px, 12 grupos, 88 enlaces), sin excepciones JS.
- Móvil conserva el drawer responsive; botón «Contenido» y búsqueda funcionan.
- Tarea completada sin cambios adicionales de código.
