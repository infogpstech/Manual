# Plan UX100 — cierre semántico de distribución contextual de imágenes

Fecha: 2026-12-02  
Tarea: MAN-UX-IMG-FLOW-003  
Rama: redesign/manual-ux-2026-11-30

## Objetivo
Evitar que una figura con leyenda adyacente se separe visualmente de ella por la aplicación automática de float, preservando la distribución ya implementada para figuras sin leyenda.

## Evidencia
- Auditoría estática de 97 figuras .img-container en M1–M10.
- 14 figuras son hijas directas de .text-block; seis están anidadas dentro de descendientes de .text-block; 77 están fuera de .text-block.
- Solo una figura cumple actualmente el patrón estricto de float por hermanos P/P: m5_multimetro_digital.svg, cuyo siguiente párrafo contiene una leyenda en cursiva.
- Las figuras que no son hijas directas de .text-block no son procesadas por el script y permanecen en flujo de bloque.

## Fase A — Auditoría y respaldo
1. Confirmar la figura y su párrafo de leyenda en M5.
2. Crear un blob de respaldo exacto de assets/js/image-layout.js y registrar su SHA.
3. No versionar copias temporales.

## Fase B — Cambio mínimo
1. Detectar si el hermano P inmediato anterior o posterior contiene un elemento EM.
2. Si existe leyenda adyacente, no aplicar float; asignar figure-block-context.
3. No mover nodos ni modificar contenido, CSS, rutas, imágenes, orden DOM o breakpoints.

## Fase C — Verificación
- node --check PASS.
- Harness DOM determinista 6/6 PASS: leyenda, float normal, horizontal, dimensiones desconocidas, listas/encabezados y secuencias.
- Comparación con el blob de respaldo: cuatro líneas añadidas y una condición ampliada; sin otros cambios funcionales.
- Code Review estático sin bloqueantes.
- Mockup WeasyPrint escritorio/móvil PASS dentro del alcance; no sustituye navegador real.
- QA visual real desktop/tablet/móvil permanece pendiente.

## Criterios de aceptación
1. La leyenda permanece visualmente asociada a la figura.
2. Los floats existentes sin leyenda no cambian.
3. No se modifica contenido ni orden DOM.
4. Pruebas estáticas y Code Review favorables.
5. No declarar aceptación visual sin navegador real.


## Resultado Chromium real — aceptación de figura y leyenda M5 (2026-12-03)
- Run `47006495244` SUCCESS; suite responsive extendida: **43/43 PASS** (40 mockups M1–M10 y 3 viewports del M5 productivo).
- M5 productivo probado a 360, 768 y 1366 px: SVG cargado; clase `figure-block-horizontal`; leyenda en cursiva es el párrafo hermano inmediato, permanece debajo de la figura; float computado `none`; sin overflow ni excepciones JS.
- La clasificación `figure-block-horizontal` es correcta por la relación de aspecto apaisada y cumple el requisito de mantener la figura en bloque. No se requirió cambio a `image-layout.js` ni al HTML/CSS productivo.
- Capturas `production-m5-360/768/1366.png`; artefacto `qa-visual-manual-9`, ID `15671372944`. La captura 360 px fue inspeccionada y muestra la ilustración y la leyenda consecutivas.
- **MAN-UX-IMG-FLOW-003: cerrada** para la asociación responsive de figura/leyenda probada. El resto de UX101 mantiene sus pendientes manuales de accesibilidad.
