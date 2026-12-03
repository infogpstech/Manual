# MAN-UX105 — QA de navegación, enlaces profundos y teclado

- Rama: `redesign/manual-ux-2026-11-30`; `main` no se modifica.
- Se automatiza con Playwright/Chromium la comprobación de `index.html`, TOC dinámico de diez módulos, avisos de carga, estado ARIA del menú, foco inicial, cierre Escape, restauración de foco y envoltura Tab/Shift+Tab.
- Se prueban enlaces profundos hacia M1 y M3, apertura del acordeón, hash, enlace activo y retorno al índice.
- Viewports: 360×900, 1366×900 y acceso profundo M3 a 390×844.
- Informe JSON/Markdown y capturas se publican como artefacto de GitHub Actions.
- No se altera `navigation.js`, `main.js`, HTML productivo ni CSS: esta fase instrumenta y mide comportamiento existente.
- La prueba automatizada no sustituye revisión manual con lector de pantalla ni auditoría WCAG.
