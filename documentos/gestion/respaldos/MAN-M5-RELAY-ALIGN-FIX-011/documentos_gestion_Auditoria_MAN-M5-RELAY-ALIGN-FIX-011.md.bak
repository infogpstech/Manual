# Auditoría correctiva — MAN-M5-RELAY-ALIGN-FIX-011

## Estado inicial
- Rama: `redesign/manual-ux-2026-11-30`; rama protegida `main` sin modificar.
- HEAD inicial: `6a780fdbac519f857b5a356e188083e1562d1585`.
- Se leyó íntegramente `documentos/gestion/NORMAS_DESARROLLO.md` y se revisaron el checkpoint, CSS, HTML y registro de cambios.

## Hallazgo
La regla anterior en `assets/css/style.css` (bloque final MAN-M5-RELAY-ALIGN-010) asignaba `height:40vh`, pero los anchos disponibles de las figuras son distintos. En particular, la figura ProLink ocupa una columna del 31–32 %, la figura principal GV58LAU está restringida por su composición y las dos vistas de detalle comparten dos columnas. `width:auto; max-width:100%` reduce la altura efectiva de las imágenes de proporción horizontal cuando el ancho del contenedor no permite alcanzar la altura CSS solicitada. Por ello, las cuatro imágenes no se mostraban con la misma altura real.

## Alcance y solución
- Solo modificar reglas CSS específicas de las cuatro figuras indicadas en M5.
- Establecer una altura responsiva común, con `width:100%`, `height` explícita y `object-fit:contain`, de modo que cada imagen disponga de una caja de igual altura y no se deforme.
- En móvil, ampliar el espacio disponible para las figuras: ProLink pasa a ocupar una columna del 34 %; la introducción GV58LAU se apila y su imagen ocupa el ancho completo; las vistas lateral e inferior se apilan para evitar que la anchura de media columna limite su altura.
- Mantener intactos los archivos de imagen, captions, textos, orden de las figuras y el movimiento anterior del título «Configuración especial».

## Respaldo previo
Se crean copias íntegras de `assets/css/style.css`, `modulos/modulo5.html` y `documentos/gestion/Checkpoint.md` antes de cualquier cambio productivo, dentro de `documentos/gestion/respaldos/MAN-M5-RELAY-ALIGN-FIX-011/`.

## Validación prevista
Comparar el CSS contra su respaldo, comprobar selectores y media queries, verificar las cuatro referencias y el orden HTML, comprobar balance de llaves y etiquetas, y revisar el diff. QA visual en navegador se declarará únicamente si puede ejecutarse realmente.
