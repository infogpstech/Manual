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

## MAN-M11-SOURCE-001 — trazabilidad de la fuente ST-907 (2026-12-08)

- HTML actual: `modulos/modulo11.html`, blob `a943381459626f3150536a46a8bb5e532120508f`.
- Se buscó «ST-907», «ST907», «CrediQ», «R2», «Número de serie 1» y «unidad de respaldo» en `documentos/fuentes/manual/manual.html`; no se localizaron coincidencias.
- Por tanto, la fuente HTML consultada no permite validar directamente las dos imágenes de hardware/arnés ST-907, la captura del formulario ni las reglas específicas de R2 y «solo la ubicación». El contenido debe quedar como ampliación con trazabilidad pendiente hasta identificar el documento de origen aprobado.
- No se debe inferir que las imágenes o reglas sean incorrectas; simplemente no hay correspondencia verificable en esta fuente.
- Estado: ABIERTO para trazabilidad documental. QA visual del módulo aprobado.

## MAN-M11-EDIT-001 — metatexto estructural y referencia a la fuente (2026-12-08)

- Línea 24 aprox.: «Este módulo reúne únicamente las condiciones específicas documentadas para el ST-907». Describe la organización del sitio, no una condición de instalación.
- Línea 84 aprox.: «la nota de la fuente indica que…». La instrucción puede expresarse directamente: Monitoreo debe confirmar únicamente la ubicación reportada, si ese alcance está validado.
- La referencia a seguir los procedimientos generales de preparación, desmontaje y cierre puede mantenerse como referencia cruzada breve si ayuda al técnico, pero debe evitar el lenguaje autorreferencial «este módulo».
- Estado: ABIERTO para corrección autorizada. No se modificó contenido productivo.

## QA vigente
- MAN-M11-VISUAL-001 PASS: cuatro viewports (360/390/768/1366 px), tres imágenes cargadas, cero rotas/alt ausentes/overflow/errores JS, tres acordeones expandidos y tabla R2/«solo la ubicación» validada.

## Implementación M11 — alcance ST-907 — 2026-12-08

- Se eliminó el metatexto de introducción «Este módulo reúne…».
- La condición de prueba con Monitoreo se expresa directamente: para ST-907 se verifica solo la ubicación; no se presuponen bloqueo ni apertura.
- Se corrigió la tilde de «aquí».
- Inventario conservado: 3 imágenes y 3 acordeones.
- Commit: `a400b39a451a3c0868d189e1b40d6c3a6ddcf711`.



## Cotejo con fuente OEM ST-907 y corrección de pinout — 2026-12-08

- Se localizaron los textos `GPS Tracker ST.pdf.txt` y `GPS Tracker ST.docx.txt` en el paquete de trazabilidad de fuentes.
- La fuente confirma: instalación exclusiva en vehículos financiados por CrediQ; complemento de GV58LAU/GV310LAU; alimentación +12 V y GND desde puntos distintos; ubicación oculta y separada; prefijo R2 para IMEI y SIM; pruebas de Monitoreo limitadas a ubicación.
- Corrección crítica: la fuente identifica el pin 85 (negro, GND) como no utilizado. El pin 86 (rojo) es +12 V constante. Los pines 30 (verde) y 87a (azul) se identifican por color, pero el texto fuente no especifica sus funciones.
- La tabla M11 se corrigió; se retiró del HTML el diagrama web que atribuía «no se utiliza» a los pines 30 y 87a. El recurso gráfico se conserva en `assets/images`, pero ya no se muestra para evitar una asignación incorrecta.
- Commit de trazabilidad del pinout: `862825e693a95e9bb1eacc6d380212f6c3bb0d39`.
- La web conserva la fotografía interna del equipo y la orden de trabajo. El Word fuente contiene además una fotografía frontal/posterior del dispositivo que no está representada todavía; la tarea visual sigue parcial hasta integrar el recurso original. No usar sustitutos.
