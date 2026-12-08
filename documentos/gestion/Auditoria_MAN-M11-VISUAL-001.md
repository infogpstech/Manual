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
