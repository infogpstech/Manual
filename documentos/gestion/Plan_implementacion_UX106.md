# MAN-UX106 — auditoría automatizada de accesibilidad con axe-core

- Rama: `redesign/manual-ux-2026-11-30`; `main` no se modifica.
- Escanear `index.html` y módulos productivos M1–M10 con Chromium + axe-core en 390 y 1366 px (22 escaneos).
- En los módulos se expanden los acordeones para incluir su contenido en el análisis.
- Reglas: WCAG 2.0/2.1 A/AA y best-practice. Registrar violaciones por impacto, nodos, selectores y elementos `incomplete`.
- Críticas/serias bloquean la ejecución; moderadas/menores quedan documentadas para triage. El informe nunca equivale a certificación WCAG.
- Artefacto JSON/Markdown y capturas de 14 días. No cambiar código productivo hasta revisar hallazgos y respaldar los archivos implicados.
- Revisión manual con lector de pantalla sigue siendo obligatoria.


## Primeros resultados axe-core y corrección M6 (2026-12-03)
- Run `47008111448` (commit `04e3f36a7106fc4fe3d0cb99e51e42a0a2e20275`): 22 escaneos index + M1–M10 en 390/1366 px. Sin violaciones críticas/serias; 1 moderada `heading-order` en M6 fue corregida en el commit siguiente.
- Run `47008019213` (commit `6f622f0e5e75e068f25db9ded3f48f5698f3bd35`) repitió 22 escaneos: la violación de M6 desapareció. 0 violaciones axe confirmadas en todas las páginas/anchos.
- `color-contrast` quedó incomplete en M5/M7/M9/M10 móvil porque axe no pudo determinar el fondo debido a elementos superpuestos; `frame-tested` quedó incomplete en cuatro iframes YouTube de M7 por contenido cross-origin. No son violaciones confirmadas ni PASS.
- Se amplía la prueba para volver al inicio antes del análisis, capturar número de iframes y comprobar que todos tengan `title`, además de guardar nodos incomplete. Nueva ejecución pendiente.
- Estado: la jerarquía M6 queda corregida; auditoría de accesibilidad global continúa en REVIEW hasta resolver/triagear incomplete y realizar comprobaciones manuales.


## Resultado axe-core tras corrección M6 (2026-12-03)
- Run `47008489517` SUCCESS; 22 escaneos: index + M1–M10 en 390 y 1366 px.
- **0 violaciones axe confirmadas** (0 critical, 0 serious, 0 moderate, 0 minor). La violación moderada `heading-order` M6 del primer barrido desapareció tras corregir las primeras subsecciones 6.6 y 6.7 a h2; se conservó su tamaño visual con `.m6-subheading`.
- Tras desplazar la página al inicio antes del análisis, los incomplete `color-contrast` de M5/M7/M9 desaparecieron.
- Permanecen: `frame-tested` incomplete para 4 iframes YouTube en M7; los 4 tienen `title` no vacío. El contenido cross-origin no se puede auditar con axe desde la página padre y requiere revisión manual del reproductor.
- M10 móvil: `color-contrast` incomplete en cuatro celdas por superposición/scroll container. Valores declarados CSS: texto `#25282b` sobre blanco `#ffffff` ≈14.82:1; encabezados `#202326` sobre `#eceeef` ≈13.57:1. Ambos superan WCAG AA, pero axe no pudo confirmar automáticamente el fondo renderizado.
- Artefacto `qa-accessibility-manual-15`, ID `15673022955`, contiene 22 capturas, reportes y nodos incomplete. Estado de tarea: **REVIEW**, no certificación WCAG; falta prueba manual de lector de pantalla y revisión del contenido de los iframes.
