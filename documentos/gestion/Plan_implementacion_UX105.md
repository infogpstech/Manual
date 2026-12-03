# MAN-UX105 — QA de navegación, enlaces profundos y teclado

- Rama: `redesign/manual-ux-2026-11-30`; `main` no se modifica.
- Se automatiza con Playwright/Chromium la comprobación de `index.html`, TOC dinámico de diez módulos, avisos de carga, estado ARIA del menú, foco inicial, cierre Escape, restauración de foco y envoltura Tab/Shift+Tab.
- Se prueban enlaces profundos hacia M1 y M3, apertura del acordeón, hash, enlace activo y retorno al índice.
- Viewports: 360×900, 1366×900 y acceso profundo M3 a 390×844.
- Informe JSON/Markdown y capturas se publican como artefacto de GitHub Actions.
- No se altera `navigation.js`, `main.js`, HTML productivo ni CSS: esta fase instrumenta y mide comportamiento existente.
- La prueba automatizada no sustituye revisión manual con lector de pantalla ni auditoría WCAG.


## Resultado Chromium (2026-12-03)
- Run `47005493436`, job `Chromium · navegación y teclado`: SUCCESS.
- **21/21 comprobaciones PASS** en Chromium: HTTP portada, TOC 10 módulos y 60 enlaces, ausencia de avisos de carga, menú móvil/ARIA, foco inicial, Tab y Shift+Tab cíclicos, Escape y restauración de foco, deep link M1 con expansión y aria-current, retorno al índice, acceso directo M3 y expansión de su sección; sin excepciones JS en 360/1366 px.
- Viewports: portada 360×900 y 1366×900; acceso profundo M3 390×844.
- Artefacto `qa-navigation-manual-5`, ID `15671821388`, contiene tres capturas y reportes JSON/Markdown.
- Limitación: no sustituye pruebas con lector de pantalla ni auditoría WCAG; se verificó teclado del menú y navegación automatizada.


## Ampliación de cobertura M1–M10 (2026-12-03)
- Se amplía el smoke test para abrir directamente el primer acordeón de cada módulo M1–M10, comprobar HTTP 200, hash, `aria-expanded` y panel visible.
- En M1 se prueba también activación nativa del acordeón con Enter y Space, además del retorno real al índice.
- Se generan capturas de los diez enlaces profundos a 390 px. Reejecución pendiente.


## Resultado ampliado Chromium M1–M10 (2026-12-03)
- Run `47007025735` SUCCESS; **45/45 comprobaciones PASS**.
- TOC: 10 módulos, 60 enlaces, 0 avisos de carga; viewport 360 y 1366 px.
- Menú móvil: ARIA, foco inicial, Tab/Shift+Tab cíclicos, Escape y restauración de foco.
- M1: enlace profundo, hash, acordeón expandido y ubicación activa; Enter abre y Space cierra un segundo acordeón; click de retorno a index.html.
- M1–M10: 10/10 rutas profundas responden HTTP 200, conservan hash, expanden el primer acordeón y muestran panel; 0 excepciones JS.
- Artefacto `qa-navigation-manual-10`, ID `15671498014`, con informes y capturas de los diez módulos.
- Estado: pruebas automatizadas de navegación/teclado cubiertas; lector de pantalla y evaluación WCAG siguen pendientes de revisión manual.
