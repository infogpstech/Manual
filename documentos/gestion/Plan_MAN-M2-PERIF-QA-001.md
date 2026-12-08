# Plan de implementación — MAN-M2-PERIF-QA-001

## Objetivo
Reparar el test focalizado de periféricos M2 para que refleje el HTML actual sin debilitar sus comprobaciones.

## Respaldo previo
- Rama: `redesign/manual-ux-2026-11-30`.
- HEAD: `3ad25527de2fcbfe48c45be5d7077fe18b9445ba`.
- Archivo: `scripts/qa/m2-peripherals.cjs`.
- Blob de respaldo: `ea16adabbc96cff6ee73634cfe300a743d175944`.
- El respaldo es el blob inmutable de Git; no se versionará una copia temporal.

## Cambio acotado
1. Introducir constantes `EXPECTED_GALLERY_COUNT = 7` y `EXPECTED_FIGURE_COUNT = 18`.
2. Reutilizar la constante de figuras en la espera de carga.
3. Reutilizar ambas constantes en las aserciones de métricas.
4. No alterar ninguna otra validación ni archivos productivos.

## Pruebas
- Ejecutar el workflow `QA visual responsive del manual` en la rama de trabajo.
- Revisar el job `Chromium · QA focalizado de periféricos M2` en los ocho anchos normativos.
- Si falla, leer el informe/artifact y corregir la causa real; no reducir aserciones ni convertir errores en advertencias.

## Aceptación
Solo se cierra con el job M2 en SUCCESS, ocho viewports completados y todas las comprobaciones originales aprobadas. La validación visual manual/Beta no se sustituye por este job.

## Exclusiones
No editar `modulos/modulo2.html`, CSS, imágenes, pinouts, instrucciones eléctricas ni textos de privacidad.


## Ajuste adicional confirmado
La jerarquía vigente de M2 tiene 3 acordeones principales (2.1, 2.2 y 2.3). El run `48101064295` confirmó 3/3 expandidos y el test falló únicamente porque esperaba 4. Añadir `EXPECTED_ACCORDION_COUNT = 3`; no cambiar el HTML ni reducir la cobertura de expansión.
