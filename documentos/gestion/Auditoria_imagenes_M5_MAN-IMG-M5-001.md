# Verificación de imágenes — M5

- Fecha: 2026-12-08.
- Módulo: M5 — herramientas, materiales y prevención.
- Fuentes cotejadas: manual.html páginas 20, 36–39; inventario de fuentes DOCX/PDF.
- Estado: **REVISIÓN COMPLETADA** para los recursos que permanecen asignados a M5.

## Inventario

- Antes de reubicar las figuras de desmontaje: 33 elementos img / 30 rutas únicas.
- Tras la corrección: 29 elementos img / 26 rutas únicas.
- Todas las rutas restantes existen.
- Los iconos de advertencia con `alt=""` son decorativos y están acompañados por texto.
- No se identificaron QR/YouTube ni reproductores en M5.

## Correspondencia visual

- Las herramientas principales de página 20 (puntas de desarmador, probador de línea, cutter, pelacables, crimpeadora, ratchet, llaves y pinza de corte) están representadas por los recursos de M5.
- La ilustración `m5_cable_coaxial_fibra_optica.webp` corresponde a la figura de página 36 y está ubicada en «Otros materiales utilizados».
- Las imágenes de guantes, ropa de trabajo, protección de superficies, uso de probadores y prevención de cortocircuitos permanecen en el bloque de herramientas/materiales.
- `m5_multimetro_digital.svg` es una ilustración vectorial propia del sitio; se utiliza como apoyo explicativo, no como sustituto de una figura fuente identificada.

## Corrección de ubicación M5 → M6

Las figuras de página 38–39 que muestran el detalle de una moldura, el retiro de una cubierta, el panel de fusibles/conectores y el desmontaje del tablero estaban ubicadas en M5 bajo «Otros materiales utilizados». Por contexto y secuencia fuente corresponden al procedimiento de desmontaje de M6.

Se reubicaron en M6:
- `m2_prevencion_de_corto_circuito_12.png`: detalle del borde y pestaña de moldura.
- `m2_prevencion_de_corto_circuito_13.png`: secuencia de retiro de cubierta.
- `m2_prevencion_de_corto_circuito_15.png`: panel de fusibles y conectores.
- `m2_prevencion_de_corto_circuito_16.png`: secuencia de desmontaje del tablero.

Se mantuvieron en M5 las imágenes de herramientas (incluida la palanca plástica `_14`) y materiales de protección. La imagen de herramientas plásticas `_11` se conserva en M5 y M6 porque sirve tanto para identificar el material como para mostrar la herramienta al iniciar el procedimiento.

## Resultado

- M5 conserva herramientas, materiales, prevención y la figura coaxial/fibra óptica.
- Las cuatro imágenes de procedimiento ya no aparecen bajo «Otros materiales utilizados»; se muestran en el módulo de desmontaje.
- No se modificaron los archivos fuente de imagen ni se alteraron sus proporciones.
- Continuar con QA responsive de M5/M6 y la verificación de imágenes M6.


## Suplemento de QA responsive — run 48062029944 (2026-12-08)

- Fuente de evidencia: artefacto `qa-visual-manual-336`, ID `16167643432`; commit probado `ebfd9a78cb49a4f0b63fe5e9fb55884a977de057`.
- Se revisaron capturas reales de Chromium en 320, 360, 390, 430, 768, 850, 1024 y 1440 px.
- En los ocho anchos: HTTP 200, 29 imágenes cargadas, 0 imágenes rotas, 0 alt ausentes y sin desbordamiento horizontal.
- La prueba específica de M5 verificó el SVG del multímetro, su contenedor en bloque, la leyenda inmediatamente debajo, ausencia de float y ausencia de overflow en los ocho anchos: PASS.
- No se identificaron códigos QR ni iframes de YouTube en M5.

### Hallazgo dimensional pendiente

Cinco iconos de aviso de M5 (líneas 65, 192, 264, 346 y 398 de `modulos/modulo5.html`) se renderizan a 34 × 34 px. Los recursos `warning_icon.png` y `warning_icon1.png` tienen dimensiones naturales 1798 × 1963 px (proporción 0.916:1). El tamaño cuadrado no conserva esa proporción y deforma ligeramente los triángulos. El verificador lo detectó en los ocho anchos. Se registra como corrección pendiente para la fase de implementación posterior; no se modificó HTML/CSS durante esta auditoría.


## Corrección dimensional — MAN-IMG-M5/M6-QA-002 (2026-12-08)

- Se añadieron clases específicas `.warning-icon--m5m6` a los cinco triángulos de M5.
- La regla CSS `height:auto` conserva la proporción original del recurso (1798×1963) manteniendo el ancho de 34 px definido por la regla base. No se modifica la regla global ni la presentación de otros módulos.
- QA responsive posterior pendiente.


## Actualización de proporción de advertencias — 2026-12-08

- La regla global `.warning-icon` se corrigió en el commit `bbec1dd14b71df3ab49025508f8add45483c4ebd` a ancho 34 px y alto automático.
- Las cinco advertencias de M5 ya tenían la clase `.warning-icon--m5m6`; el cambio global conserva la proporción de 1798×1963 y no altera su ancho.
- QA posterior de M5 dentro de Chromium responsive en curso.


## Verificación responsive posterior — 2026-12-08

- La regla `.warning-icon--m5m6` mantiene `height:auto` y la proporción original; la corrección global de `.warning-icon` no altera este override.
- El cotejo de imágenes fuente y el QA responsive general de M5 siguen en ejecución en el workflow `48130173808`; no se declara cierre final de M5 hasta recibir su resultado.
