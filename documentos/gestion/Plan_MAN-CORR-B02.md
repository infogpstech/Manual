# Plan de implementación — MAN-CORR-B02

- **Fase:** 2 — M1: contenido y trazabilidad didáctica.
- **Fecha:** 2026-12-07.
- **Rama:** redesign/manual-ux-2026-11-30.
- **Checkpoint de inicio:** MAN-CP-MAN-CORR-B02-INICIO-129.

## Objetivo
Restituir los atributos operativos de las 14 definiciones fuente y el término «Ubicación (Pooling)», conservando las entradas técnicas complementarias y las precauciones actuales.

## Secuencia
1. Crear respaldo exacto de modulos/modulo1.html; no versionarlo.
2. Actualizar las celdas de las 14 entradas originales con todos los atributos fuente y las aclaraciones web que aporten seguridad. **Hecho.**
3. Renombrar «Consulta de ubicación» a «Ubicación (Pooling)» y restituir definición de coordenadas en tiempo real/cartografía. **Hecho.**
4. Mantener las siete entradas complementarias al final. **Hecho.**
5. Comparar cada fila con PDF p.8/DOCX Parte I p.9. **PASS.**
6. Code Review: orden 1–14, término exacto, ausencia de pérdida de complementos, sin definiciones inventadas.
7. Mockup de tabla a 390/768/1366 px; comprobar scroll horizontal interno y ausencia de overflow de página. **PASS.**
8. Actualizar auditoría, tarea, changelog y checkpoint en commit; limpiar respaldo.

## Resultado de previsualización
- Playwright 1.57.0 / Chromium 144.0.7559.96 con las 21 filas y definiciones finales.
- 390 px: tabla 520 px, wrapper 332 px, scroll interno e hint visibles; 768/1366 px: tabla se ajusta sin scroll horizontal. No hay overflow de página.
- Code Review estático PASS; 14 términos fuente primero y 7 complementarios después.

## Aceptación
- 14 definiciones fuente completas y en orden.
- «Ubicación (Pooling)» restaurado.
- 7 entradas GNSS y datos complementarios conservados.
- Wrapper responsive sin cambios; tabla navegable en móvil.

## Siguiente tarea
MAN-CORR-B03 — resolver terminología GNSS («Triangulación»/«Trilateración»).
