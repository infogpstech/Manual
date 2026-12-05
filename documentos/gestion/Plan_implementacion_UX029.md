# Plan de implementación UX029 — corregir rutas de imágenes de presentaciones

**Tarea:** MAN-UX-IMG-135  
**Hallazgo:** MAN-UX-AUD-039  
**Rama:** redesign/manual-ux-2026-11-30  
**Commit base:** 6e06231ef4ca761627a0c8cccc3e8c6627f4ed27

## Objetivo
Corregir las rutas relativas de imágenes en las dos presentaciones para que apunten al directorio versionado `assets/images/`.

## Respaldos
- `presentaciones/Capacitacion_Tecnica_GPS.html`: blob actual registrado en auditoría de implementación.
- `presentaciones/Plantilla.html`: blob actual registrado en auditoría de implementación.

## Cambio delimitado
- Reemplazar `../images/` por `../assets/images/` en 11 referencias de Capacitacion_Tecnica_GPS.html.
- Reemplazar `../images/` por `../assets/images/` en 2 referencias de Plantilla.html.
- No cambiar nombres de archivo, atributos alt, estructura, texto, CSS ni imágenes originales.

## Pruebas
1. 13/13 referencias antiguas eliminadas.
2. 13/13 nuevas rutas resuelven a archivos versionados del árbol Git.
3. Texto visible, alt, IDs, orden y número de imágenes preservados.
4. Comparación de cada archivo tras revertir el prefijo: idéntica al respaldo.
5. Code Review y GitHub Pages build/deploy.

## Límites
La existencia de archivos y la resolución relativa se prueban estáticamente; la visualización real de las presentaciones requiere navegador autorizado.


## Code Review — MAN-136
- Commit revisado: `f7f0b096316c7e62ff0cf5dab2be8a41c6513203`.
- Blocking issues: 0; non-blocking funcionales: 0; nitpicks: 0.
- 13/13 rutas nuevas resuelven; texto, alt, IDs, hrefs y orden preservados.
- GitHub Pages run 46728537038: build/deploy success.
- Resultado: favorable; validación visual real pendiente.
