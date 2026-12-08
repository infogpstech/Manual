# Auditoría — MAN-M3-BATTERY-QA-001

## Alcance
Corregir el contrato del test Chromium de orden y composición de baterías M3. No modificar la presentación productiva, las imágenes ni sus pies.

## Estado inicial
- Rama: `redesign/manual-ux-2026-11-30`.
- HEAD: `c8e409b2c04a1fc357b11d4b850d2cdd9ccd8f41`.
- Script: `scripts/qa/m3-battery-sequence.cjs`, blob `eff3e26ffe881c61b52bbe429991046a8e0cf8c4`.
- HTML: `modulos/modulo3.html`, blob `7bc6cb89d16ebc6ed863a6eb09df991509408684`.
- CSS: `assets/css/style.css`, blob `b8187d691c058d5a66ed10a11e4c361c6622385e`.

## Evidencia del fallo
- Run: `48100545365`, job `147598373178`, artefacto `16186176009`.
- Resultado: FAIL en 3 viewports y 5 incidencias.
- En 390/768/1366 px: orden de serie→paralelo→fotografías correcto, un grupo, dos figuras dentro del grupo, 30 imágenes cargadas, cero rotas, cero alt ausentes, cero overflow y cero errores JS/consola.
- El test esperaba dos columnas cuando el viewport supera 640 px, pero el CSS productivo define deliberadamente `grid-template-columns:minmax(0,1fr)` para todos los anchos. El checkpoint vigente también documenta que los diagramas se apilan en una columna incluso en escritorio.
- El test consulta solo la primera fotografía (`m1_inspeccion_de_vehiculo_8`) y exige que su pie contenga simultáneamente «serie» y «paralelo». El HTML presenta dos figuras independientes: una con pie «Instalación real: baterías conectadas en serie» y otra con pie «Instalación real: baterías conectadas en paralelo». La aserción actual es imposible.

## Causa
Las expectativas del test quedaron desactualizadas respecto al diseño y estructura actuales. No se encontró evidencia de defecto productivo en las métricas del run.

## Corrección propuesta
1. Cambiar la expectativa de columnas a una sola columna en los tres viewports, conforme al CSS y checkpoint.
2. Consultar por separado la fotografía de serie y la de paralelo.
3. Validar cada pie con el término correspondiente.
4. Mantener intactas las comprobaciones de orden, agrupación, carga, alt, overflow y errores.

## Criterios de aceptación
- 390, 768 y 1366 px: un grupo, dos diagramas, serie antes de paralelo y ambas figuras antes de la fotografía compuesta.
- Una sola columna en todos los viewports.
- Pie de cada fotografía corresponde a su conexión.
- 30 imágenes cargadas, cero rotas/alt ausentes, cero overflow y cero errores JS/consola.
- Job Chromium M3 SUCCESS.

## Exclusiones
No modificar `modulos/modulo3.html`, `assets/css/style.css` ni imágenes. La auditoría no autoriza cambiar el diseño vertical ya documentado.
