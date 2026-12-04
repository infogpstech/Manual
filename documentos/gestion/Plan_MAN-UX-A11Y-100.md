# Plan MAN-UX-A11Y-100 — contraste explícito en casos axe incomplete

## Fase 1 — Auditoría
- Revisar incomplete de color-contrast en M2/M8/M10/M12.
- Recuperar resultados de contraste computado ya emitidos para M8/M10/M12.
- Definir umbral WCAG 4.5:1 para texto normal.

## Fase 2 — Ampliación del harness
- Añadir medición de las dos leyendas M2.
- Aplicar criterio bloqueante a celdas de tablas M8, M10 y M12.
- Registrar fondo opaco, color de texto, ratio y detección de cobertura del centro.
- No tocar HTML/CSS productivo.

## Fase 3 — Ejecución
- Ejecutar workflow Chromium con axe y navegación.
- Revisar cada contraste bajo, fondo indeterminado o centro cubierto.
- Mantener los incomplete cross-origin de M7 para revisión manual de reproductores.

## Fase 4 — Cierre
- Actualizar matriz UX013, tareas y checkpoint.
- No cerrar accesibilidad global hasta lector de pantalla y revisión manual Beta.
