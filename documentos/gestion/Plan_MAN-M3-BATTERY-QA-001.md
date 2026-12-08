# Plan de implementación — MAN-M3-BATTERY-QA-001

## Objetivo
Alinear el test M3 con la estructura y el diseño vertical vigentes, manteniendo todas las comprobaciones funcionales.

## Respaldo
- HEAD: `c8e409b2c04a1fc357b11d4b850d2cdd9ccd8f41`.
- Script: `scripts/qa/m3-battery-sequence.cjs`.
- Blob de respaldo: `eff3e26ffe881c61b52bbe429991046a8e0cf8c4`.

## Cambio acotado
1. Esperar una columna en todos los viewports.
2. Obtener las fotografías de serie y paralelo mediante selectores independientes.
3. Verificar cada caption contra su conexión.
4. No cambiar ninguna otra aserción.

## Pruebas
Ejecutar el job «Chromium · orden de figuras de baterías M3» en 390, 768 y 1366 px. Revisar informe y capturas del artefacto.

## Aceptación
PASS en los tres viewports, manteniendo orden, contenido, carga de imágenes, accesibilidad básica, ausencia de overflow y errores.
