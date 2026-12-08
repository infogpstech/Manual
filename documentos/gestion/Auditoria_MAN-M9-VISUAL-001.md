# Auditoría visual M9 — MAN-M9-VISUAL-001

## Alcance
Cotejo de las páginas fuente 075–076 (`manual075.png`, `manual076.png`) con `modulos/modulo9.html`, centrado en figuras, iconos y presentación responsive.

## Hallazgos
- Las dos páginas fuente renderizadas no muestran diagramas, fotografías ni figuras técnicas; ambas aparecen en blanco.
- M9 contiene tres bloques de advertencia y tres iconos `warning_icon1.png`. Las advertencias se refieren a límites de bloqueo, restauración segura y reprogramación autorizada.
- Los tres iconos rojos se mantienen por el criterio del proyecto: advertencia roja cuando ignorarla puede provocar daño al sistema eléctrico o al equipo.
- No se añade material visual inexistente en las fuentes.

## QA
- Chromium focalizado en siete viewports (320, 360, 390, 430, 768, 1024 y 1440 px).
- Criterios: tres bloques/iconos, cinco acordeones expandidos, iconos cargados y con proporción natural, cero alt ausentes, cero overflow y errores JS/consola.
- Resultado pendiente de workflow.


## Resultado QA — PASS (2026-12-08)

- Artifact: `qa-m9-visual-436`, ID `16199049382`, run `48134449441`.
- Chromium PASS en siete viewports, cinco acordeones expandidos.
- Tres iconos rojos visibles de 34×37.11 px, proporción natural preservada; cero imágenes rotas/alt ausentes, cero overflow y cero errores JS/consola.
- MAN-M9-VISUAL-001 completada.
