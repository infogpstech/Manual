# Plan UX104 — QA real con Chromium para mockups M1–M10

- Fecha: 2026-12-02.
- Rama: `redesign/manual-ux-2026-11-30`; `main` fuera de alcance.
- Objetivo: ejecutar Playwright + Chromium en GitHub Actions para sustituir la limitación de QA navegador local.
- Alcance: diez mockups editoriales M1–M10; viewports 360×800, 390×844, 768×1024 y 1366×900.
- Auditoría: los diez mockups existen; ya hay Actions en la rama, pero no suite Playwright ni package.json raíz. Los HTML usan recursos locales y pueden incluir embeds remotos.
- Diseño: instalar Playwright temporalmente sin package ni lockfile; instalar Chromium; servir checkout por HTTP local; ejecutar 40 combinaciones; capturar PNG y reportar JSON/Markdown; publicar artefacto de 14 días incluso si falla.
- Bloqueantes: HTTP no 200, overflow, imagen rota, alt ausente/vacío, excepción JS y fallo de recurso local. Errores de consola se registran para revisión sin bloquear automáticamente por embeds externos.
- Límites: presencia de elementos enfocables no equivale a prueba manual de teclado/lector de pantalla ni WCAG. No se modifica HTML/CSS productivo ni mockups.
- Cierre solo tras inspeccionar ejecución real, logs y artefactos; corregir y repetir.
