# Plan de implementación — MAN-UX-011

## Objetivo
Verificar y asegurar que el título principal de la portada se presente centrado, en dos líneas, con alineación estable en escritorio, tablet y móvil.

## Requisito solicitado
- Primera línea: «Manual de capacitación».
- Segunda línea: «Técnica».
- El bloque del título debe permanecer centrado respecto al área de portada.
- Ambas líneas deben compartir el mismo eje central; no basta con centrar únicamente el contenedor padre.
- El tamaño de fuente y el interlineado deben conservar jerarquía, legibilidad y proporción en diferentes anchos de pantalla.

## Fase 1 — Auditoría previa
- Inspeccionar el HTML de `index.html` y las reglas de `.cover-page`, `.cover-copy` y `.cover-copy h1` en `assets/css/style.css`.
- Comprobar reglas heredadas, media queries y posibles conflictos de especificidad.
- Registrar evidencia del estado actual antes de cualquier ajuste.
- No modificar estilos durante esta fase.

## Fase 2 — Verificación visual
- Probar la portada en escritorio, tablet y móvil.
- Comprobar alineación horizontal del título y sus dos líneas.
- Verificar que el título no se desplace por el logo, subtítulo o imagen.
- Revisar saltos de línea, interlineado, escalado y desbordamiento.
- Confirmar que el control «Contenido» no interfiera con la alineación del título.

## Fase 3 — Corrección controlada (solo si se detectan diferencias)
- Crear respaldo exacto de cada archivo afectado.
- Aplicar el ajuste mínimo y específico.
- No duplicar reglas CSS ni alterar elementos ajenos al título.
- Comparar contra el respaldo y ejecutar Code Review.

## Fase 4 — Pruebas y cierre
- Ejecutar comprobaciones estáticas y prueba visual en los tres tamaños.
- Registrar capturas/resultados y limitaciones.
- Actualizar changelog y checkpoint.
- No cerrar la tarea si la prueba visual real no está disponible.

## Criterios de aceptación
1. «Manual de capacitación» aparece centrado.
2. «Técnica» aparece debajo y centrado con el mismo eje.
3. La alineación se conserva en escritorio, tablet y móvil.
4. No hay desbordamiento, recorte ni desplazamiento visual.
5. No se introducen cambios fuera del alcance.


## Adenda visual — 2026-12-05
- Artifact real `qa-navigation-manual-205.zip` (run 47524748894): 360 px muestra el título en tres líneas; 768 y 1366 px muestran dos líneas centradas.
- La causa está en el clamp de la media query móvil, no en el HTML ni en el eje de centrado.
- Respaldo exacto: `assets/css/style.css` blob `92ea3ae1f91dc11f5332fb890a6c32c83a61618d`; no modificar `index.html`.
- Corrección mínima: reemplazar solo `clamp(1.85rem,8vw,2.65rem)` por `clamp(1.5rem,7vw,2.65rem)` dentro de `@media(max-width:760px)`.
- Verificar capturas 320/360/390/430/768/1366, eje central, interlineado y ausencia de overflow; no tocar escritorio.


## Implementación aplicada
- Cambio único: `clamp(1.85rem,8vw,2.65rem)` → `clamp(1.5rem,7vw,2.65rem)` en la media query móvil.
- Diff limitado al valor del clamp; HTML, regla desktop/tablet, logo, subtítulo y portada sin cambios.
- Pendiente: capturas post-cambio y pruebas visuales 320/360/390/430/768/1366.


## Segunda iteración tras captura — 2026-12-05
- El primer ajuste de clamp por sí solo no evitó el salto en 360 px.
- Nueva corrección móvil: H1 con ancho `calc(100% + 32px)`, márgenes simétricos `-16px` y `white-space:nowrap`, manteniendo el clamp ya aplicado.
- Esta ampliación recupera el padding horizontal interior del contenedor sin tocar el logo, subtítulo ni imagen. Verificar visualmente 360/768/1366 y ausencia de overflow antes de cerrar.


## Cierre visual parcial — 2026-12-05
- Segunda iteración CSS del commit `3db59fae5f5de79bc38a9d251189adcbfa6272da` recupera el padding interior del contenedor para el H1 móvil y evita el salto de la primera frase.
- Capturas del artifact `qa-navigation-manual-207.zip` (run 47526513791, ID 15935029682) confirman dos líneas centradas en 360, 768 y 1366 px.
- HTML5/CSS PASS; navegación 230/230; axe 28 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete); Pages SUCCESS.
- La suite responsive global 47526513791 sigue ejecutándose; no declarar su PASS hasta consultar el resultado. La aceptación visual específica del título está satisfecha.


## Cierre final — 2026-12-05
- Capturas finales de 360/768/1366 muestran el título en dos líneas centradas.
- HTML5/CSS SUCCESS; navegación 230/230; responsive 136/136, 0 incidencias; axe 28 escaneos, 0 violaciones/0 críticas-serias (REVIEW por incomplete); Pages SUCCESS.
- **Estado:** COMPLETADA para implementación y QA automatizado. Prueba física/Beta no bloquea este cambio.
