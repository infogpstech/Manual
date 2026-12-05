
# Plan de implementación UX028 — completar alt del diagrama de habitáculo

**Tarea:** MAN-UX-A11Y-133  
**Dependencia:** inspección visual MAN-131  
**Rama:** redesign/manual-ux-2026-11-30  
**Respaldo:** `modulos/modulo3.html`, blob `18a841465579c4bd30c49068e40c1319cbb07243`.

## Objetivo
Completar el atributo alt de `m1_inspeccion_de_vehiculo_12.png` para incluir los rótulos visibles que faltaban en la descripción anterior.

## Alcance
- Describir timón, tablero/odómetro, ventilación, intermitentes, control de parabrisas, guantera, alfombra, climatización, pedales, freno de mano, palanca, radio, encendedor, luces, embrague y claxon.
- No modificar imagen, texto técnico, estructura, src, IDs ni otras imágenes.
- No transcribir pinouts, relés ni conexiones eléctricas; requieren cotejo técnico.

## Pruebas
1. El atributo alt objetivo aparece una sola vez y el texto anterior ya no aparece.
2. El nuevo alt incorpora los rótulos relevantes visibles en el original.
3. src, orden de imágenes, IDs, hrefs y texto visible permanecen idénticos.
4. HTML parseable y diff limitado al atributo alt y registros.
5. Code Review y GitHub Pages build/deploy.

## Límites
La descripción no reemplaza la prueba de lector de pantalla ni la legibilidad a escala móvil.


## Code Review — MAN-134
- Commit revisado: `4d5fc5e528ebfe093889fffa391d9b093a8327cf`.
- Blocking issues: 0; non-blocking de código: 0; nitpicks: 0.
- El único cambio HTML es el alt de la imagen del habitáculo.
- src, IDs, hrefs, orden de imágenes y texto visible preservados.
- GitHub Pages run 46728047756: build/deploy success.
- Resultado: favorable; lector de pantalla/browser pendiente.
