# Implementación MAN-IMPL-M4-M6-001

- Fecha: 2026-12-08.
- Rama: `redesign/manual-ux-2026-11-30`.
- Alcance: correcciones productivas de M4, M5 y M6.
- Criterio: conservar el orden de las figuras y mantener cada bloque de contenido en el módulo/contexto que corresponde a la fuente.

## M4 — corrección editorial y de criterios de instalación

**Archivo:** `modulos/modulo4.html`.

Cambios:
- Se retiró metatexto de las descripciones de calibre, pies de imagen y requisitos de evidencia fotográfica.
- Se sustituyó «El manual recomienda» por una instrucción directa, conservando la precaución de no desconectar la batería como práctica general y sus excepciones condicionadas al procedimiento OEM.
- Se eliminaron referencias genéricas a «la fuente técnica» en las descripciones de compatibilidad de parlante, sensor de nivel de combustible y procedimiento de micrófono, manteniendo modelos y limitaciones.
- Se aclaró que los componentes deben quedar discretos y protegidos, pero con acceso previsto para mantenimiento y diagnóstico; se eliminó la regla contradictoria de que ninguno debe quedar fácilmente accesible.

Verificación manual:
- Las nueve sustituciones se localizaron en el texto esperado.
- No quedan las frases metatextuales identificadas en MAN-M4-EDIT-001.
- Inventario de imágenes sin cambios: 27 elementos `img`.
- No se movieron ni sustituyeron figuras.

Commit: `71905757058015822ca736404d8ed2ff4b0d2a73`.

## M5 — separación entre herramientas y procedimiento de desmontaje

**Archivo:** `modulos/modulo5.html`.

Cambios:
- Se retiró del bloque de herramientas el texto procedimental duplicado de desmontaje de páginas 38–39, ya desarrollado en M6.
- Se conservaron en M5 las figuras de identificación de herramientas plásticas y palanca; sus descripciones se limitaron a la función de las herramientas, no a repetir el procedimiento.
- Se eliminó el párrafo duplicado sobre desconexión general de batería y se mantuvo una sola advertencia en el bloque correspondiente.
- Se reformuló la advertencia en lenguaje directo, sin autorreferencia al manual.
- Se eliminó el microtexto editorial «El lector debe prestar especial atención…».

Verificación manual:
- El bloque «Técnicas para desarmar plásticos» ya no aparece en M5.
- Las imágenes de herramientas `m2_prevencion_de_corto_circuito_11.png` y `_14.png` permanecen en el orden original.
- Inventario conservado: 29 elementos `img`.
- La advertencia de batería aparece una vez y no contiene «Este manual no recomienda».

Commit: `f9006f5ce216500c87890d5e06c8efa640162d10`.

## M6 — completar secuencia de desmontaje y recuperar nota importante

**Archivo:** `modulos/modulo6.html`, §6.2.

Cambios:
- Se añadió la toma de fotografías para conservar la orientación de piezas, clips y tornillos durante el reensamble, junto al paso de inspección de fijaciones.
- Se añadió el almacenamiento ordenado de piezas y la separación de tornillos/clips en bandejas o recipientes.
- Se recuperó la nota de daños accidentales con el triángulo amarillo `warning_icon.png`, después de las figuras del procedimiento y antes de la reinstalación.
- Se conserva el triángulo rojo de riesgo eléctrico en su advertencia correspondiente; no se sustituyó ni se cambió de lugar.

Verificación manual:
- Las tres figuras del procedimiento permanecen en orden: retiro de cubierta → panel de fusibles/conectores → desmontaje del tablero.
- El aviso amarillo aparece después de la última figura y antes de la reinstalación.
- Inventario actual: 8 imágenes, contando el icono amarillo añadido; no se alteraron recursos fotográficos.

Commit: `fe4bbaf898eb88a83258ad29d249d9b6acbe6812`.

## Verificación global focalizada

- M4: 27 imágenes; sin metatexto en las expresiones intervenidas.
- M5: 29 imágenes; bloque de procedimiento duplicado retirado; herramientas conservadas en orden; una sola advertencia de batería.
- M6: orden de tres imágenes de procedimiento confirmado; nota amarilla incorporada después de la secuencia visual.
- Se realizó inspección estática manual de código y referencias. No se ejecutaron suites largas ni se declara un PASS automatizado nuevo.
- `main` no fue modificado.
