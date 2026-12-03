# MAN-UX109 — plan de implementación de búsqueda lateral

- Rama exclusiva: redesign/manual-ux-2026-11-30. main permanece fuera de alcance.
- Objetivo: incorporar una barra de búsqueda en la parte superior del panel lateral compartido por portada y módulos M1–M10.

## Fase 1 — investigación y requisitos
1. Comparar patrones de búsqueda de manuales/documentación estática y búsqueda cliente sin backend.
2. Definir indexación, alcance (títulos/temas o texto completo), ranking, presentación y navegación a resultados.
3. Documentar fuentes, fecha y distinguir evidencia de hipótesis.

## Fase 2 — auditoría
1. Revisar los diez sidebars, index.html, navigation.js, style.css, carga dinámica del TOC y pruebas de navegación.
2. Identificar rutas relativas, acordeones, subtemas, ARIA, foco, Escape y límites de rendimiento.
3. Registrar archivo/líneas, dependencia, riesgo e impacto en Auditoría.md.

## Fase 3 — diseño y respaldo
1. Diseñar el control sobre #manual-toc, al inicio de #manual-sidebar.
2. Definir estados vacío, resultados, sin resultados, limpieza y navegación por teclado.
3. Respaldar blobs exactos de cada archivo de código a modificar y registrar checkpoint de inicio.

## Fase 4 — implementación controlada
1. Integrar búsqueda sin sustituir el TOC ni alterar el drawer.
2. Mantener CSS centralizado y estilos responsive.
3. Evitar duplicar contenido o IDs; cancelar/limitar trabajo asíncrono cuando la consulta cambie.

## Fase 5 — verificación
1. Pruebas unitarias/DOM para coincidencias, limpieza, ausencia de resultados y destinos.
2. Chromium en 360/390/768/1366 px; navegación por teclado, ARIA, foco, Escape, hash y acordeón.
3. Regresión de los 10 módulos, consola/red, overflow y rendimiento razonable.
4. Comparación inversa con respaldos y Code Review; corregir y repetir hasta aprobación.

## Criterio de cierre
No cerrar hasta cumplir los criterios de aceptación registrados en Tareas_activas_11.md, documentar limitaciones y actualizar changelog/checkpoint. Cada commit debe conservar un checkpoint equivalente.
