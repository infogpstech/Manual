# Auditoría — MAN-M5-ARNES-IMAGES-001

- Fecha: 2026-12-11.
- Repositorio: infogpstech/Manual.
- Rama de trabajo: redesign/manual-ux-2026-11-30.
- Rama protegida: main (sin modificaciones).
- Alcance exclusivo: módulo 5; §5.1.1, §5.1.3 y §5.1.4.

## Estado auditado

- Archivo productivo: `modulos/modulo5.html`.
- Estilos consultados: `assets/css/style.css`, reglas globales de `.container`, `.img-container` y reglas específicas `.m5-wide-figure`.
- Las imágenes `m5_arnes_conexiones_gv3xx_1.png` y `m5_arnes_conexiones_gv58lau_1.png` existen en `assets/images`.
- Las imágenes `m2_arnes_gv58lau_conector_fuente.jpeg` y `m2_arnes_gv58lau_fusible_fuente.png` están referenciadas individualmente en §5.1.1 como figuras separadas.
- La estructura actual de §5.1.1 contiene un párrafo introductorio, una lista ordenada de cuatro pasos y, a continuación, las dos figuras antiguas. No existe un párrafo adicional después de la lista; la nueva pareja se insertará inmediatamente después de la lista y antes de §5.1.2.
- Las figuras `m4_puntos_conexion_arnes.jpg` y `m4_ruta_cableado_puerta_estribo.jpg` ya se encuentran en §5.1.3 y §5.1.4, respectivamente.

## Hallazgos

| ID | Ubicación | Hallazgo | Dependencia / impacto |
|---|---|---|---|
| M5-IMG-01 | `modulos/modulo5.html`, §5.1.1 | Dos figuras antiguas GV58LAU aparecen en contenedores separados y deben sustituirse por las dos figuras nuevas en una sola composición horizontal. | Afecta únicamente la presentación de §5.1.1. |
| M5-IMG-02 | `modulos/modulo5.html`, §5.1.1 | Las referencias antiguas deben retirarse del manual porque fueron reemplazadas por los nuevos diagramas solicitados. | Retirar las etiquetas de imagen del HTML; conservar los archivos fuente en el repositorio. |
| M5-IMG-03 | `modulos/modulo5.html`, §§5.1.3–5.1.4; `assets/css/style.css` | Ambas figuras ya usan `.m5-wide-figure`. La regla específica establece ancho del 80 %, imagen al 100 % del contenedor, altura automática y `object-fit: contain`. El contenedor principal de la página tiene ancho completo dentro de la columna del manual y no impone un límite menor. | La regla actual ya cumple el ancho solicitado; no se requiere cambiar CSS ni estilos compartidos. |

## Plan ejecutable

1. Crear respaldo íntegro de `modulos/modulo5.html` antes de modificarlo.
2. Sustituir las dos figuras antiguas por un contenedor compartido de dos columnas con las imágenes GV3XX y GV58LAU, después de la lista ordenada de §5.1.1.
3. Retirar únicamente las dos referencias HTML antiguas; no borrar los archivos de imagen del repositorio.
4. Mantener las dos figuras de §5.1.3 y §5.1.4 en sus posiciones actuales. Conservar sus reglas existentes al 80 %, proporción natural y adaptación móvil; no modificar CSS compartido.
5. Comparar el HTML final con el respaldo, comprobar estructura, orden, rutas, referencias y alcance del diff.
6. Registrar el resultado en `CHANGESLOGS.md` y completar revisión estática. No declarar pruebas visuales de navegador si no se ejecutan.

## Restricciones

- No modificar otros módulos, navegación, JavaScript ni la rama protegida `main`.
- La retirada se limita a las referencias del manual; los recursos antiguos permanecen en `assets/images`.

## Validación posterior y revisión de alcance

- Respaldo comparado con el archivo previo: contenido idéntico.
- El diff productivo se limita al bloque de dos imágenes de §5.1.1. Se sustituyeron dos contenedores `div` por un contenedor de pareja y dos figuras; el total de referencias `img` permanece en 36.
- La estructura de `figure` queda balanceada (20 aperturas y 20 cierres). La diferencia de un `div` ya existía en el respaldo previo (45 aperturas y 44 cierres) y permanece sin variación neta tras el cambio (44 aperturas y 43 cierres); no se corrigió porque es ajena al alcance autorizado.
- Las reglas de `.m5-wide-figure` ya fijan 80 % del ancho disponible y mantienen proporción natural con `height:auto` y `object-fit:contain`. El contenedor de página no restringe más ese ancho. Las reglas de la pareja `.m5-figure-grid--two` permiten dos columnas en escritorio y una columna en móvil.
- Revisión estática del diff: sin cambios en CSS, JavaScript, navegación ni otros módulos. No se detectan nuevas incidencias dentro del alcance.
- Pendiente: inspección visual real en navegador móvil y escritorio; no se declara ejecutada.

## Incidencia posterior y corrección — MAN-M5-IMAGE-SIZE-002

### Causa raíz confirmada
Las dos figuras tenían la clase `.m5-wide-figure`, pero no el atributo `data-image-layout="static"` de la figura de referencia `m4_calibres_cableado_referencia.png`. Por ello `assets/js/image-layout.js` las incluía en el ajuste automático: evaluaba sus dimensiones naturales, agregaba clases de tamaño y fijaba estilos inline de ancho y altura, pudiendo reducirlas al 50 %/260 px. El CSS de 80 % quedaba parcialmente sobreescrito.

### Corrección
- Se añadió `data-image-layout="static"` a las figuras de `m4_puntos_conexion_arnes.jpg` y `m4_ruta_cableado_puerta_estribo.jpg`, replicando el mecanismo de la imagen de referencia.
- Se mantuvieron las clases `.m5-wide-figure`, las ubicaciones, las leyendas y las rutas de imagen.
- No se modificaron CSS ni JavaScript compartidos; la regla existente ya da 80 % de ancho y conserva la relación de aspecto.

### Validación
- Ambas figuras objetivo y la referencia usan `data-image-layout="static"`.
- La regla CSS del 80 % y el ancho de imagen del 100 % del contenedor con `height:auto` siguen vigentes.
- `image-layout.js` excluye las figuras estáticas.
- Respaldo previo guardado en la ruta indicada.
- No se ejecutó una inspección real de navegador; la validación confirmada es estática.
