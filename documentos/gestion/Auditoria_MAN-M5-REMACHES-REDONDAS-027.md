# Auditoría — MAN-M5-REMACHES-REDONDAS-027

Fecha: 2026-12-16
Rama: `redesign/manual-ux-2026-11-30`
Base protegida: `main` (fuera del alcance).

## Alcance
Ajustar las figuras del cierre de «Técnicas para remachar» y de «Importancia de las terminales en conexiones especiales» en `modulos/modulo5.html`, con reglas CSS específicas y responsivas en `assets/css/style.css`.

## Hallazgos previos
- En el cierre de «Técnicas para remachar», la figura `m2_uso_de_terminales_remachables_3.png` aparece después del panel de texto, separada del párrafo anterior al siguiente tema. Se sustituirá por `m5_remaches_tecnica_remachado3.png` a la derecha de ese párrafo.
- El texto introductorio anterior al encabezado «Importancia de las terminales en conexiones especiales» está compuesto por dos nodos de texto sin etiquetas de párrafo; se estructurará en párrafos sin alterar su redacción y se alineará el segundo con la imagen nueva.
- El encabezado «Importancia de las terminales en conexiones especiales» está dentro de su bloque actual y debe conservar su orden/posición relativa: no se moverá por encima del texto que lo precede.
- El primer párrafo bajo el encabezado es un párrafo existente y largo. La figura `m5_terminales_redondas1.png` debe ir debajo del encabezado, a la izquierda, en una composición de dos columnas, con una columna de imagen máxima del 40 %.
- El segundo párrafo bajo el encabezado es `La terminal y el conductor...`; se alineará con `m5_terminales_redondas2.png` a la derecha.
- Los tres recursos solicitados existen en `assets/images/`. CSS actual usa reglas aisladas para remaches al final de `style.css`; se añadirán selectores específicos sin alterar reglas globales ni JavaScript.
- La figura `m2_uso_de_terminales_remachables_3.png` se retira de la presentación web por solicitud expresa y se reemplaza en su ubicación funcional por la nueva figura indicada.

## Plan
1. Respaldar íntegramente HTML y CSS.
2. Ajustar solo el bloque final de §5.5 y añadir reglas CSS específicas, incluyendo adaptación móvil.
3. Verificar orden, rutas de imagen, máximo del 40 %, conservación literal del texto, balance HTML/CSS y ausencia de la imagen retirada.
4. Registrar resultados en changelog y checkpoint, ejecutar Code Review estático y limpiar respaldos después de comparar.

## Riesgos y controles
- Riesgo de alterar el orden del encabezado: conservarlo exactamente después de los dos párrafos introductorios previos.
- Riesgo de que el 40 % se exceda en pantallas pequeñas: fijar el límite de columna en escritorio y móvil, con reducción adicional de gap.
- No se modifican otros temas, JavaScript ni archivos fuente.


## Implementación y Code Review estático
- HTML: PASS — se retiró la figura `m2_uso_de_terminales_remachables_3.png`; se incorporaron las tres imágenes solicitadas, cada una con una sola referencia.
- Orden: PASS — `m5_remaches_tecnica_remachado3.png` queda a la derecha del párrafo inmediatamente anterior al encabezado; el encabezado conserva su posición; `m5_terminales_redondas1.png` queda a la izquierda del primer párrafo bajo el encabezado y `m5_terminales_redondas2.png` a la derecha del segundo.
- Proporción: PASS — las columnas de imagen están limitadas al 38 % en escritorio y móvil, sin superar el máximo del 40 %.
- Contenido: PASS — se conserva literalmente el texto de los párrafos afectados; únicamente se añadieron contenedores y etiquetas de párrafo para la composición.
- CSS: PASS — bloque aislado `MAN-M5-REMACHES-REDONDAS-027` agregado al final; CSS previo intacto como prefijo, llaves balanceadas y sin cambios de JavaScript.
- Estructura HTML: PASS — pila de etiquetas balanceada, sin cierres cruzados ni etiquetas sin cerrar.
- Respaldos: creados antes de implementar, comparados con los archivos finales y eliminados después de la revisión.
- Blocking issues: 0. QA visual real en navegador escritorio/móvil: pendiente; no se declara ejecutado.
- Commits de implementación: HTML `37e326747c8dff5c38429d554095961636d6002d`; CSS `56885b0e2ae51828f12c35958a5ab531a6f2d14a`.
