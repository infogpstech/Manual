# Plan visual M10 — MAN-M10-VISUAL-001

1. Ejecutar `visual-m10.cjs` para obtener las 13 páginas fuente y cuatro capturas de M10 web.
2. Revisar cada página fuente y mapear la figura a VAG, Toyota/Lexus, BMW/Mini, glosario u otro módulo.
3. Verificar si las figuras ya están correctamente ubicadas en M6/M7 antes de proponer reuso.
4. Corregir la lista `SOURCE_PAGES` si incluye páginas ajenas a M10; no mover ni duplicar imágenes por inferencia.
5. Añadir solo las figuras cuya relación con el contenido M10 esté confirmada.
6. Repetir renderizado y registrar capturas móvil/escritorio.

Criterios: mapa página→sección documentado; ninguna imagen insertada sin correspondencia semántica; cero overflow/roturas/errores JS.


## Resultado parcial — 2026-12-08

- Renderizado técnico PASS: 13 páginas fuente y cuatro viewports; cero errores, overflow o recursos rotos; cinco acordeones.
- Se comprobó que el conjunto 66–73/94–98 contiene material de M4/M6/M7, por lo que no debe asignarse automáticamente a M10.
- El HTML M10 es texto-only y responsive; falta determinar las páginas fuente exactas para VAG, Toyota/Lexus y BMW/Mini.
- No se añaden imágenes hasta tener una correspondencia inequívoca.
