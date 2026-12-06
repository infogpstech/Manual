# Plan de implementación — MAN-PARTE-VII-FUSE-FORMATS-001

- Rama: `redesign/manual-ux-2026-11-30`.
- Base protegida: `main` (NO MODIFICAR).
- Fuente: Parte VII, imagen 23 / párrafo 838.
- Destino: M7, sección «Localización documental de fusibles, relés y circuitos».
- Backup M7: blob `a10c1cdd7c96551f43e013beae98ad637981a3c9`.

## Alcance

Migrar en texto los nombres de los formatos físicos comunes de fusibles que aparecen en la fuente, sin reproducir la tabla de colores y cargas protegidas de la imagen 22.

## Pasos

1. Añadir una lista con Micro2, Micro3, Low Profile Mini, Mini Blade/ATM, ATO/ATC Blade, Maxi Blade y PAL (terminal hembra).
2. Aclarar que la forma física no confirma por sí sola compatibilidad ni capacidad.
3. Indicar que se debe confirmar tipo, amperaje y especificación en la documentación OEM; no forzar ni adaptar otro formato.
4. Mantener la advertencia existente de M7 sobre no identificar circuitos por color.
5. Comparar el diff contra el backup y realizar Code Review focalizado.
6. Actualizar checkpoint, changelog, tareas y Beta en el commit de implementación.

## Criterios de aceptación

- Los siete formatos de la fuente quedan enumerados.
- No se incluyen asignaciones universales de colores/amperajes a sistemas del vehículo.
- No se sugiere intercambiar formatos por tener el mismo amperaje.
- Solo se modifica la sección prevista.

**Estado:** listo para implementación.


## Cierre — 2026-12-06

- Lista de siete formatos y advertencia de compatibilidad añadidas en M7.
- No se generaliza la tabla de colores/amperajes ni se asignan cargas protegidas por color.
- Diff contra backup: bloque nuevo, sin eliminaciones; Code Review focalizado PASS.
- Beta móvil/escritorio pendiente.

- Commit de implementación: `d3147433f112b90d6c2f90c0ddeaaa9f0a5d8220`.
- HTML5 conformance run `47708996207`: success; QA visual responsive run `47708996131`: in progress.
