# Plan de implementación UX024 — eliminar contenedores vacíos

**Tarea:** MAN-UX-SEM-080  
**Checkpoint de inicio:** MAN-CP-UX-AUD-122  
**Rama:** redesign/manual-ux-2026-11-30

## Objetivo
Eliminar exclusivamente tres contenedores `.text-block` que contienen solo espacios, sin contenido ni función propia.

## Archivos y respaldos
- M2: `modulos/modulo2.html`, blob `9f1eddc84869067b0fa7b3e48a9ba32941a7be60`.
- M5: `modulos/modulo5.html`, blob `bbe944894028125ea4d1ddc103b6a3d866b16bbc`.

## Cambios delimitados
- M2 línea 300: retirar el `.text-block` vacío después de la última imagen del panel.
- M5 línea 166: retirar el `.text-block` vacío antes del enlace back-to-top.
- M5 línea 289: retirar el `.text-block` vacío antes del enlace back-to-top.
- No cambiar CSS, márgenes, imágenes, textos, enlaces, IDs ni estructura de otros bloques.

## Activos revisados
- `tracklink_logo.png`: cuatro usos en dos presentaciones; ruta actual rota `../images/tracklink_logo.png`. Conservar y mantener el defecto en MAN-UX-AUD-039.
- `intro_manual_borrador_i_1.png`: sin referencias activas localizadas. Conservar por falta de evidencia para borrarlo.
- No mover ni eliminar activos en esta fase.

## Pruebas
1. Los tres contenedores ya no aparecen.
2. No se eliminan otros `.text-block`.
3. Texto visible normalizado idéntico en M2/M5.
4. Imágenes, enlaces, IDs y demás atributos preservados.
5. Los enlaces back-to-top siguen presentes; márgenes existentes conservan la separación.
6. Comparar contra blobs de respaldo y revisar diff.
7. GitHub Pages build/deploy y Code Review.
8. Navegador real pendiente de entorno autorizado.

## Aceptación
Solo se eliminan los tres contenedores vacíos, sin cambios de contenido, CSS o activos.


## Resultado de implementación — MAN-123
- Se eliminaron exactamente tres bloques vacíos: M2 1/1 y M5 2/2.
- Texto visible normalizado idéntico.
- Rutas de imágenes, enlaces e IDs conservados en el mismo orden.
- No se cambió CSS ni se modificaron activos.
- Pruebas estáticas PASS; Code Review y Pages build pendientes.


## Code Review — MAN-124
- Commit revisado: 208d6061d17c682a71985a184b8815fb8e508807.
- Blocking issues: 0. Non-blocking funcionales: 0.
- Único nitpick: whitespace-only residual sin efecto visual; no requiere cambio funcional.
- Comparación: texto visible, imágenes, enlaces e IDs preservados.
- GitHub Pages build/deploy run 46723172392: success.
- Resultado: favorable.
