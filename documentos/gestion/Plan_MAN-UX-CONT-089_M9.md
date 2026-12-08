# Plan de implementación — MAN-UX-CONT-089 / M9

## Objetivo
Completar en M9 los criterios textuales de la sección fuente 6.5.6 (páginas 75–76) que no estaban representados completamente en la sección 9.1.

## Cambios
1. Precisar la restricción de bloqueo remoto cuando el sistema eléctrico de accesorios supera 36 V.
2. Incorporar la evaluación independiente de ubicación GPS con circuito de accesorios compatible de 12–36 V, sin intervención de sistemas críticos.
3. Añadir cautela para arquitecturas de alta gama y sistemas de encendido avanzados.
4. Mantener la validación por año, versión, motorización, ficha del GPS y documentación OEM; no publicar conexiones universales.

## Archivos
- Producción: `modulos/modulo9.html`.
- Evidencia: `documentos/gestion/Auditoria_MAN-UX-CONT-089_M9.md`.
- Continuidad: `documentos/gestion/checkpoint.md`.
- Registro incremental: `documentos/gestion/CHANGESLOGS.md`.

## Respaldo y revisión
Blob previo M9: `7f52b43672d498732fcb455256e4c277bb566302`. Comparar el cambio limitado a la sección 9.1. No tocar fuentes Word/PDF, assets, CSS, JS ni la rama `main`.

## Aceptación
- Todos los criterios añadidos están respaldados por las páginas 75–76.
- Se distingue aptitud para ubicación de aptitud para bloqueo.
- No se convierte 12–36 V en compatibilidad automática: se exige validar la ficha de la unidad y el procedimiento del vehículo.
- No se añaden pinouts ni conexiones sin fuente específica.
- El registro y checkpoint quedan incluidos en el mismo commit que la modificación.

## Pruebas
Revisión estática del diff y lectura de contexto. La previsualización visual y QA responsive se reservan para la etapa posterior de verificación visual del módulo.
