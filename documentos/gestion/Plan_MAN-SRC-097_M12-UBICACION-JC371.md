# Plan de implementación — MAN-SRC-097 / ubicación JC371 M12

## Objetivo
Resolver editorialmente la contradicción de montaje presente en el manual OEM JC371 sin inventar una ubicación definitiva.

## Cambios
1. Identificar las dos posiciones que aparecen en la fuente: parte inferior central y parte superior central detrás del retrovisor.
2. Evitar que cualquiera se interprete como regla universal.
3. Condicionar la fijación de la base y el recorrido final del cable a la confirmación de Jimi IoT o la documentación de la revisión exacta.
4. Conservar el requisito de no obstruir la cámara 2 ni la visibilidad del conductor.

## Archivos
- Producción: `modulos/modulo12.html`.
- Auditoría: `Auditoria_MAN-SRC-097_M12-UBICACION-JC371.md`.
- Matriz UX035, registro maestro, changelog y checkpoint.

## Aceptación
- Se declara la discrepancia OEM de forma explícita.
- No se escoge una ubicación sin confirmación del fabricante.
- El paso de cableado no fuerza un punto de montaje contradictorio.
- Registros y checkpoint se actualizan en el mismo commit.

## Pruebas
Revisión estática del texto y diff. Sin QA visual.
