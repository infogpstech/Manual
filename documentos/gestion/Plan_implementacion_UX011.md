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
