# Tareas activas — continuación 19

Repositorio: `infogpstech/Manual`
Rama de trabajo: `redesign/manual-ux-2026-11-30`
Rama base protegida: `main` (NO MODIFICAR).

## MAN-UX114/117-TABLE-SCROLL-HINT — señal visual de tablas desplazables
- Estado: IMPLEMENTACIÓN EN CURSO; QA Chromium pendiente.
- Hallazgo: las tablas M8/M10 se desplazan correctamente, pero en móvil no indican visualmente que se puede deslizar para consultar las columnas ocultas.
- Añadir el texto «Desliza horizontalmente para ver todas las columnas.» debajo de las tablas, solo en móvil.
- Replicar la indicación en mockups M8/M10.
- QA: visibilidad en 390 px y ocultamiento en 1366 px; sin overflow ni regresiones.
- No cambiar ancho mínimo, contenido, colores, contraste, scroll ni foco por teclado.
- Respaldos: M8 `518916cbf7e0ee4b8055567840078125fd144e08`; M10 `345b86c17f943a246e343353aeeb63ba993d48ef`; CSS `1fe6bfe51447f74a161fc38da9efc627e6fd5167`; mockups `3a90a0c2bc580c8eb4ddbc8700e68853005e9623` y `565a2dcfab9461707e58200db3c712ce3e49d6db`; QA `00bf4b7eea40aa27871f4027d097c1cd4b8cddb0`.
- Beta posterior al despliegue no bloquea.


### Cierre MAN-UX114/117-TABLE-SCROLL-HINT — 2026-12-03
- Estado: COMPLETADA.
- Commit: 00ccd61b8a5c967931a6246a62ae12994a96fb6a.
- Chromium run 47111390734 SUCCESS: 67 ejecuciones/0 incidencias; navegación 105/105; axe SUCCESS; Pages 47111388237 SUCCESS.
- M8/M10 y mockups: hint visible en 360/390, oculto en 768/1366; sin overflow.
- Capturas móviles inspeccionadas. El texto se presenta debajo de las tablas sin tapar contenido.
- No se alteró el contenido, ancho, contraste, scroll ni teclado.
