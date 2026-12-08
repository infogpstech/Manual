# Plan visual M11 — MAN-M11-VISUAL-001

1. Separar semánticamente las dos imágenes del equipo ST-907 de la captura del formulario.
2. Conservar los tres recursos, sus alt y pies.
3. Re-ejecutar QA general en los ocho anchos; verificar selector de dos figuras hardware, carga, tabla de pines, ausencia de PDF y texto R2/solo ubicación.
4. Cerrar si no hay imágenes rotas/alt ausentes/overflow ni errores.



## Resultado — PASS

- Artifact `16202350469`; cuatro viewports, tres imágenes cargadas, cero overflow/errores; dos figuras hardware diferenciadas del formulario.
- Tabla de cuatro filas, R2 y alcance de monitoreo «solo la ubicación» validados.
- Tarea cerrada.


## Cierre de cotejo de imágenes y pinout — 2026-12-08

- Word/PDF fuente: una vista del dispositivo y una imagen del arnés en la primera página; formulario de orden de trabajo en la última página útil. No hay una fotografía frontal/posterior adicional; el pendiente anterior queda cerrado como no aplicable.
- La web ahora representa los tres recursos fuente (dispositivo, arnés y formulario).
- Pinout actualizado para reflejar pin85 negro GND, pin86 rojo +12 V y pin30 verde no utilizado. La indicación del pin87a azul difiere entre PDF y Word; mantener la discrepancia visible hasta confirmación de la fuente aplicable.
- Pendiente independiente: privacidad del formulario rellenado; confirmar que los datos son ficticios o publicar una copia anonimizada y resolver el acceso al original público.


## MAN-M11-LAYOUT-004 — disposición lado a lado del dispositivo y arnés (2026-12-08)

- Fuente Word/PDF p.1: dos figuras independientes lado a lado, antes del texto explicativo.
- Se trasladan ambas figuras al inicio del contenido y se presentan en grid de dos columnas en escritorio; en móvil se apilan para conservar legibilidad y evitar scroll horizontal.
- Respaldo exacto pre-cambio: modulo11.html 338f212bd92b5e031b5f70875fcf37906c723f0e; style.css e36c07dd86da5860873a6a9b305d6328a3c9453b.
- QA visual posterior pendiente; verificar proporción, tamaño relativo, orden y alineación en 390 y 1366 px.
