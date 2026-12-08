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


## MAN-M10-TRACE-002 — localizar páginas fuente correctas (2026-12-08)

- El render run 48156605800 confirmó que las páginas 66–73 corresponden a contenido de M7 (combustible, ignición, relés y motocicletas) y las páginas 94–98 a pruebas/documentación de M3; no son fuentes de M10.
- M10 web es texto-only, con tres acordeones; el render pasó en 360/390/768/1366 px, sin overflow, imágenes rotas ni errores.
- Se amplía scripts/extraer_texto_fuentes.py para generar source_index.json y source_index.md con páginas PDF, métodos OCR, párrafos/tablas DOCX, medios, hashes y archivos de texto.
- Se ejecutará la extracción con marcador [parity-only] para evitar integradores de imágenes y obtener el índice de las fuentes completas. No añadir imágenes ni pinouts a M10 hasta confirmar página y correspondencia semántica.
