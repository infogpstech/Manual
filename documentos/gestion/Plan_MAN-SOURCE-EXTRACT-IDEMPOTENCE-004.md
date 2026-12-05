# Plan MAN-SOURCE-EXTRACT-IDEMPOTENCE-004

1. Inspeccionar el error del workflow y el estado real de M11.
2. Hacer que el integrador reconozca la figura de arnés ya validada sin debilitar la detección de visores PDF.
3. Asegurar que `[parity-only]` omita todos los integradores productivos, no solo los de M3/M5/M7.
4. Validar compilación/sintaxis y observar el workflow disparado por el cambio.
5. No ejecutar suites visuales completas ni regenerar módulos en un cambio de automatización documental.

Aceptación: extracción y paridad pueden ejecutarse sin sobrescribir M11/M12/M4 cuando el commit está marcado como paridad; las integraciones productivas continúan disponibles para commits normales.


## Cierre — 2026-12-05
- Run `47522657129` SUCCESS. Compilación Python y self-test PASS; extracción, mapeo, inventario y paridad SUCCESS; 645 registros de medios y 0 errores.
- Confirmado que los integradores productivos M3/M5/M7, ST-907, Dashcam y motocicletas se omiten en modo `[parity-only]`; no hubo escrituras ni commits automáticos.
- Estado: COMPLETADA.
