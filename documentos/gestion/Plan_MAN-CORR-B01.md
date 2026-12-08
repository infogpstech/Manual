# Plan de implementación — MAN-CORR-B01

- **Fase:** 2 — M1: contenido y trazabilidad didáctica.
- **Fecha:** 2026-12-07.
- **Rama:** redesign/manual-ux-2026-11-30.
- **Checkpoint de inicio:** MAN-CP-MAN-CORR-B01-INICIO-127.

## Objetivo
Restituir los siete conocimientos y habilidades de instalación de la fuente PDF/DOCX, manteniendo las aclaraciones web como complemento y sin introducir procedimientos nuevos.

## Secuencia
1. Crear respaldo exacto de modulos/modulo1.html; no versionarlo.
2. Sustituir el párrafo introductorio genérico por el contenido fuente de propósito de las competencias.
3. Restaurar los siete títulos y descripciones completas del PDF p.7/DOCX p.8. **Hecho.**
4. Añadir después de cada competencia únicamente las aclaraciones web que aportan seguridad y trazabilidad, sin sustituir la fuente. **Hecho.**
5. Comparar el resultado con los párrafos DOCX 140–163 y PDF p.7. **PASS.**
6. Code Review: comprobar unidades, acentos, B+, ACC, Ignición, ECU, OT, no duplicación y ausencia de instrucciones nuevas. **PASS.**
7. Previsualizar 390 y 1366 px; comprobar lectura, jerarquía y ausencia de overflow. **PASS mockup.**
8. Actualizar auditoría, tarea, changelog y checkpoint en commit; limpiar respaldo.

## Resultado de previsualización
- Playwright 1.57.0 / Chromium 144.0.7559.96, mockup de la sección 1.3 con texto final.
- 390×844 y 1366×900: siete elementos, encabezado legible, sin overflow horizontal. Capturas revisadas.
- Code Review estático PASS y comparación con PDF/DOCX confirmada.

## Aceptación
- Las siete competencias fuente aparecen completas y en orden.
- Las aclaraciones web se mantienen como complemento.
- No se agregan valores, pasos, conexiones ni especificaciones nuevas.
- El contenido final coincide con la fuente en los detalles exigidos.

## Siguiente tarea
MAN-CORR-B02 — glosario y terminología fuente M1.
