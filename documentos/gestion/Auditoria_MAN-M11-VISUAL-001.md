# Auditoría visual M11 — MAN-M11-VISUAL-001

## Alcance
Cotejo de las figuras de `modulos/modulo11.html` con las imágenes ST-907 y validación del inventario de contenido.

## Hallazgo y corrección
- El HTML contiene tres figuras en total: dos imágenes del equipo ST-907 y su arnés, más una captura del formulario de orden de trabajo.
- La prueba general esperaba exactamente dos `figure.source-image-figure`, pero el formulario también utilizaba esa clase; por ello contaba tres y generaba ocho fallos repetidos por viewport. No faltaban imágenes del equipo.
- Se cambió únicamente la clase del formulario a `.img-container.img-formulario-orden.m11-order-form-figure`. La captura del formulario se conserva y mantiene alt/pie; las dos imágenes de hardware continúan como `.source-image-figure`.
- Se preservan los tres recursos: `st907_dispositivo_interno.png`, `imagen st907_referencia_arnes2.png` y `st907_orden_trabajo.webp`.

## Criterios
- Dos figuras de hardware ST-907 contadas por el selector de prueba.
- Una figura independiente para el formulario.
- Todas las imágenes cargadas, alt presente, sin PDF embebido, tabla de pines con cuatro filas, instrucciones R2 y alcance de monitoreo «solo la ubicación».
- QA Chromium general pendiente de re-ejecución.


## Resultado QA M11 — PASS (2026-12-08)

- Run: `48134449423`; artifact `qa-visual-render-m11-st907-24`, ID `16202350469`.
- Cuatro viewports (360, 390, 768 y 1366 px); cero fallos, cero imágenes rotas/alt ausentes, cero overflow y cero errores JS/consola.
- Se mantienen tres imágenes totales: dos figuras de hardware ST-907 y una captura de formulario. La prueba cuenta correctamente solo las dos figuras `.source-image-figure`; el formulario conserva su clase `.img-formulario-orden.m11-order-form-figure`.
- Tres acordeones expandidos, tabla de pines y texto R2/«solo la ubicación» validados.
- MAN-M11-VISUAL-001 completada.
