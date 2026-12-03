# MAN-UX106 — auditoría automatizada de accesibilidad con axe-core

- Rama: `redesign/manual-ux-2026-11-30`; `main` no se modifica.
- Escanear `index.html` y módulos productivos M1–M10 con Chromium + axe-core en 390 y 1366 px (22 escaneos).
- En los módulos se expanden los acordeones para incluir su contenido en el análisis.
- Reglas: WCAG 2.0/2.1 A/AA y best-practice. Registrar violaciones por impacto, nodos, selectores y elementos `incomplete`.
- Críticas/serias bloquean la ejecución; moderadas/menores quedan documentadas para triage. El informe nunca equivale a certificación WCAG.
- Artefacto JSON/Markdown y capturas de 14 días. No cambiar código productivo hasta revisar hallazgos y respaldar los archivos implicados.
- Revisión manual con lector de pantalla sigue siendo obligatoria.
