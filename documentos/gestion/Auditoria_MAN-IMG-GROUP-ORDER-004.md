# Auditoría — MAN-IMG-GROUP-ORDER-004, orden de imágenes del conector GV300 en M2

- Fecha: 2026-12-05.
- Repositorio: `infogpstech/Manual`.
- Rama: `redesign/manual-ux-2026-11-30`.
- HEAD auditado: `95d90f3bc84ac72adf8647d5268523e5cb04040d`.
- Archivo afectado: `modulos/modulo2.html`.
- Blob exacto previo: `f26444e986c28532dacdcf0010fe2d1fd0aee89d`.

## Hallazgo
En M2, dentro de la sección «Serie GV300», aparecen dos contenedores consecutivos en orden inverso:
1. `m1_modelos_de_gps_y_sus_funciones_6.png`, cuyo propio rótulo visible es «IMAGEN 3» y presenta la unidad GV310LAU con su infografía lateral.
2. `m1_modelos_de_gps_y_sus_funciones_5.png`, que contiene las vistas identificadas como «IMAGEN 1» y «IMAGEN 2» del conector de 16 pines.

## Evidencia de fuente
- Artifact `fuentes-texto-trazabilidad`, run `47522657129`, ID `15933674195`.
- `docx_image_context.tsv` vincula la fuente `Manual Borrador_parte I.docx` con la figura «IMAGEN 3» en el contexto de la guía de conexión.
- El texto extraído de la Parte I indica primero «En las imágenes 1 y 2 se muestran las diferentes disposiciones de colores en los pines del conector» y después «Al realizar la instalación… comparar el cableado del arnés con la infografía lateral de la unidad (Imagen 3)».
- Por tanto, el orden editorial correcto es imagen 1/2 y luego imagen 3. La inspección visual confirma que el asset `_5` contiene las dos primeras vistas y el asset `_6` contiene la tercera.

## Cambio autorizado
- Mover el bloque completo de `_5.png` antes del bloque `_6.png` en M2.
- Mantener idénticos los atributos `src` y `alt`, el contenido de ambos assets, el texto que los precede/sigue y la estructura `img-container`.
- No cambiar pines, colores, conexiones, descripciones, CSS, JavaScript ni otros módulos.

## Respaldo y aceptación
- Backup exacto no versionado: blob M2 `f26444e986c28532dacdcf0010fe2d1fd0aee89d`.
- Diff post-cambio limitado a mover dos bloques contiguos.
- Orden final: `_5.png` (IMAGEN 1/2) → `_6.png` (IMAGEN 3).
- Code Review favorable; HTML5 y QA visual/responsive/navegación según workflows disponibles.

## Estado
Auditoría completada. Sin cambios productivos en el commit de inicio.


## Implementación (2026-12-05)
- Se movió el contenedor `_5.png` (IMAGEN 1/2) delante de `_6.png` (IMAGEN 3).
- Comparación estructural contra el backup exacto: al retirar ambos bloques de ambas versiones, el resto del HTML coincide byte por byte. El cambio solo invierte la posición de esos dos contenedores.
- Se mantienen los 18 recursos y sus atributos alt; no se modifica texto, CSS, JS ni otros módulos.
- Code Review y QA pendientes.


## Code Review y QA inicial — 2026-12-05
- Code Review interno favorable: orden de figuras 1/2→3 confirmado por texto y contexto del DOCX fuente; no se altera contenido técnico.
- HTML5 run `47524748899` SUCCESS. Chromium responsive/navegación/axe run `47524748894` en ejecución al actualizar este registro.
- Diff de producción limitado al movimiento de dos bloques contiguos; backup exacto y assets preservados.


## Cierre QA — 2026-12-05
- HTML5 run `47524748899` SUCCESS.
- Chromium responsive run `47524748894` SUCCESS: 136 ejecuciones, 0 incidencias.
- Navegación/teclado: 230/230 PASS.
- axe-core: 28 escaneos, 0 violaciones y 0 hallazgos críticos/serios; estado REVIEW por comprobaciones incompletas, sin certificación WCAG global.
- Pages run `47524748851` SUCCESS.
- Code Review favorable; el diff se limita a mover los dos bloques y mantiene intactos atributos, assets y contenido técnico.
- **Estado:** COMPLETADA.
