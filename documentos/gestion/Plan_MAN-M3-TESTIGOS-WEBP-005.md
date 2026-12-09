# Plan MAN-M3-TESTIGOS-WEBP-005 — restaurar imagen de testigos

## Objetivo
Corregir la imagen en blanco manteniendo el recurso original, su nombre, ubicación y contexto.

## Ejecución
1. Verificar HEAD y localizar referencia HTML y recurso.
2. Comparar cabecera RIFF/WebP del archivo vigente con versiones históricas.
3. Respaldar blob anterior: `662b9d5544cebf14fe07e9a6ccd186e1a5241c43`.
4. Restaurar la versión histórica del mismo recurso desde `4ea9075e4526c013d906962ad38e29384a91d086`.
5. Mantener HTML y CSS sin cambios.
6. Verificar HEAD, ruta y estructura del contenedor.

## Criterios de aceptación
- Misma ruta y nombre.
- Cabecera RIFF/WebP coherente.
- Referencia HTML y presentación CSS sin cambios.
- `main` intacta.
- No declarar QA visual sin captura renderizada.

## Resultado
Recurso restaurado; QA estático de referencia y cabecera completado. Inspección visual en navegador pendiente.