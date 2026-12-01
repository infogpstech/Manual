# Plan UX042 — normalización de la secuencia de secciones de M3

**Tarea:** MAN-UX-EDT-147  
**Checkpoint de inicio:** MAN-CP-UX-EDT-147-START  
**Rama:** redesign/manual-ux-2026-11-30  
**Commit base:** 941b709e8de6dea7c092700cd6a35df546265c2f

## Auditoría
Los encabezados principales del módulo 3 muestran la secuencia 1, 2, 3, 4, 6, 7, 8 y 9. El contenido del apartado 6 «Procedimiento estándar de Inspección» aparece inmediatamente después de la sección 4 «Aproximación Inicial con el Cliente», por lo que el ordinal 5 falta y los tres apartados posteriores están desplazados.

## Alcance
Cambiar exclusivamente el ordinal visible de cuatro encabezados:
- 6. Procedimiento estándar de Inspección → 5.
- 7. Inspección Física del Interior del Vehículo → 6.
- 8. Inspección Física del Exterior del Vehículo → 7.
- 9. Comunicación de Resultados al Cliente → 8.

No modificar el orden, textos descriptivos, IDs, imágenes, CSS, JavaScript ni navegación.

## Respaldo
Copia exacta de modulos/modulo3.html guardada en documentos/gestion/respaldo/2026-12-01_MAN-UX-EDT-147/modulos__modulo3.html. Blob original: b8fbcc451c257f4f72717790eb32787bea5bc7bd.

## Verificación
1. Comparar el archivo final contra el respaldo y confirmar que solo cambian cuatro pares de ordinales (texto visible y data-toc-label).
2. Validar secuencia 1–8, unicidad de IDs y balance de etiquetas HTML.
3. Revisar que los IDs y data-toc-label no cambien.
4. Code Review estático con clasificación blocking/non-blocking/nitpicks.
5. Ejecutar build disponible y registrar si GitHub Pages se ejecuta. No declarar prueba visual de navegador sin ejecutarla.

## Riesgos y límites
La tarea no modifica el contenido técnico ni los recursos visuales. La matriz de imágenes MAN-UX-RECEPTION-IMG-009 sigue abierta por autorización de uso y transferencia binaria; no debe confundirse con esta corrección editorial.
