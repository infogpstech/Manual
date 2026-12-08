# Plan — MAN-NAV-QA-001

## Objetivo
Alinear la prueba de navegación M3 con la jerarquía real de acordeones.

## Respaldo
- HEAD: `f0b5576df79c501108b87de2aee16ba8d141d432`.
- Script: `scripts/qa/navigation-manual.cjs`.
- Blob de respaldo: `9930f89e44ee33858ed3e18c26a2c9c09e0d8569`.

## Cambio acotado
Tras abrir el acordeón padre, abrir explícitamente el hijo `m3-formularios-recepcion` antes de esperar el enlace de ampliación. Mantener intactas las demás aserciones.

## Prueba
Ejecutar el job Chromium de navegación y teclado. Verificar apertura del formulario original, foco/teclado y resultados de índice lateral/retorno.

## Aceptación
Job SUCCESS sin timeouts, sin excepciones JS y con enlace original seguro y accesible.
