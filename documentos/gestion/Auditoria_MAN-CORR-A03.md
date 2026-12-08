# Auditoría focalizada — MAN-CORR-A03: tabla eléctrica M1 y avisos de desplazamiento

- **Fecha:** 2026-12-07.
- **Rama:** redesign/manual-ux-2026-11-30.
- **Checkpoint:** MAN-CP-MAN-CORR-A03-INICIO-119.
- **Hallazgos base:** QA-VIS-033 y QA-VIS-054.

## Inspección

| Archivo | Ubicación | Hallazgo | Impacto |
|---|---|---|---|
| modulos/modulo1.html | líneas 288–302 | Tabla eléctrica de tres columnas dentro de .table-scroll sin .table-scroll--wide; hint inmediatamente después. | No recibe min-width; columnas se comprimen a 320/390 px y el aviso no corresponde a scroll real. |
| modulos/modulo1.html | líneas 339–369 | Glosario de dos columnas dentro de .table-scroll con hint idéntico. | En el mockup preliminar el glosario se ajusta al ancho, pero el aviso aparece aunque no haya overflow. |
| assets/css/style.css | líneas 157–159 | .table-scroll ya implementa overflow-x auto; .table-scroll--wide .control-table aplica min-width 520 px. | Se puede reutilizar el modificador existente, sin duplicar estilos. |
| assets/css/style.css | líneas 324–325 | .table-scroll-hint se muestra en todos los viewports ≤700 px. | Falso positivo para tablas que no desbordan y omisión de casos que desbordan fuera de ese breakpoint. |
| assets/js/main.js | archivo completo | No contiene medición de overflow; se carga en los doce módulos y ya administra apertura de acordeones/hash. | Punto común para detectar el overflow real y actualizar hints cuando paneles ocultos se abren. |

## Evidencia de previsualización preliminar

Mockup con dimensiones de layout equivalentes a .manual-layout y .container:
- 320 px: wrapper 264 px; tabla eléctrica wide 520 px (overflow); glosario 264 px (sin overflow); ambos hints aparecen con CSS actual.
- 390 px: wrapper 334 px; tabla eléctrica wide 520 px (overflow); glosario 334 px (sin overflow); ambos hints aparecen con CSS actual.
- 575 px: wrapper 519 px; tabla eléctrica wide 520 px (overflow).
- 576 px: wrapper 520 px; tabla eléctrica wide 520 px (sin overflow).
- 700 px: wrapper 644 px; ambas tablas se ajustan; CSS actual aún muestra hints.
- 768/1366 px: hints ocultos por breakpoint, aunque una tabla wide puede todavía desbordar en ciertas anchuras del layout de escritorio.

## Diseño de corrección

1. Agregar .table-scroll--wide solo al wrapper de la tabla eléctrica §1.2.10; se reutiliza el min-width 520 px existente.
2. Cambiar CSS para que el hint esté oculto por defecto y solo se muestre con .is-visible.
3. En main.js, localizar cada hint y su hermano anterior .table-scroll; alternar .is-visible si scrollWidth > clientWidth + 1.
4. Actualizar medición al cargar, redimensionar y cuando se abran/cambien paneles; usar ResizeObserver cuando exista.
5. No cambiar el contenido de las tablas ni introducir ancho mínimo en el glosario.

## Dependencias y alcance transversal

Los hints existentes en M8 (tabla ancha), M10 (tabla ancha) y M11 (pinout) también se condicionarán al overflow real. Los doce módulos cargan main.js, por lo que el helper común cubre los paneles sin agregar scripts por módulo. Esta consecuencia es intencional y se verificará en el mockup.

## Estado
Auditoría terminada; implementación autorizada. Ningún archivo productivo se modificó en esta fase.
