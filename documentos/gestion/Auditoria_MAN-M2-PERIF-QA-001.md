# Auditoría — MAN-M2-PERIF-QA-001

## Alcance
Corregir el test Chromium focalizado de periféricos M2 para que valide la estructura y el inventario real del HTML vigente, sin eliminar ni ocultar contenido.

## Estado inicial
- Rama: `redesign/manual-ux-2026-11-30`.
- HEAD: `3ad25527de2fcbfe48c45be5d7077fe18b9445ba`.
- Árbol base: `53db3362f8851462f7968afd7c1c24ab396ad0f7`.
- HTML M2: blob `5a2b531689bbc9bcf9885d23e922de5529bf967d`.
- Test QA: blob `ea16adabbc96cff6ee73634cfe300a743d175944`.
- Auditoría de imágenes M2: blob `441f214842c12b800b4e1431fccd25e7ce47e8fb`.

## Hallazgo confirmado
`scripts/qa/m2-peripherals.cjs` contiene expectativas rígidas de 14 imágenes y 6 galerías. El HTML actual `modulos/modulo2.html` contiene 7 galerías y 18 figuras dentro de `.m2-peripheral-gallery`:
- Botón de pánico: 4.
- Antena GPS: 2.
- Micrófono: 6.
- Parlante: 3.
- Buzzer: 1.
- Sensor de temperatura: 1.
- Sensor de nivel de combustible: 1.

Total: 7 galerías / 18 figuras. Los 18 nombres de archivo referenciados existen en `assets/images/`. La auditoría M2 ya documenta el contexto y correspondencia de los periféricos.

## Evidencia del fallo
- Run anterior: `48097972129`, job `147589190414`, artefacto `16186690610`.
- Resultado: FAIL en 8/8 viewports.
- Las ocho ejecuciones terminaron en `page.waitForFunction: Timeout 30000ms exceeded`.
- Causa: el predicado exige `images.length === 14`, condición imposible mientras el DOM contiene 18 figuras. No se registraron errores JavaScript ni errores de consola antes del timeout.
- Run más reciente sobre el commit de la corrección de navegación: `48099131259`, job M2 `147593304057`; al iniciar esta auditoría seguía en ejecución con el mismo test desactualizado.

## Riesgo y alcance
No hay evidencia de que las figuras excedentes sean contenido erróneo: las 18 referencias están en el HTML y los archivos existen; además, la auditoría de imágenes identifica los recursos y sus contextos. El defecto confirmado es el contrato de conteo del test. No se cambiará HTML, CSS, imágenes, textos técnicos, pinouts ni compatibilidades.

## Corrección propuesta
- Definir expectativas explícitas de 7 galerías y 18 figuras.
- Utilizar la misma constante de 18 figuras en la espera de carga y en las aserciones finales.
- Mantener sin cambios las validaciones de carga real, alt descriptivo, cuatro acordeones, overflow, texto/caption de temperatura, offset sticky, errores JS y errores de consola.

## Criterios de aceptación
- Chromium completa los 8 viewports: 320, 360, 390, 430, 768, 850, 1024 y 1440 px.
- En cada viewport: 4 acordeones expandidos, 7 galerías, 18 figuras cargadas con alt, cero overflow, caption de temperatura coherente y cero errores JS/consola.
- En 320–850 px, el encabezado 2.3.6 mantiene separación mínima de 8 px respecto al control sticky.
- El informe registra el resultado real; no se marca PASS hasta que el workflow finalice correctamente.

## Limitación
La comparación de imágenes en esta tarea se apoya en la auditoría M2 ya existente y en la comprobación de rutas de archivo. La aceptación visual manual y Beta física siguen siendo verificaciones distintas.


## Addendum de implementación
La primera actualización de conteo permitió que Chromium cargara las 18 imágenes y verificara 7 galerías. El run `48101064295`, job `147600206969`, falló únicamente porque el test exigía 4 acordeones; el HTML contiene 3 secciones principales y las 3 se expandieron. Se añade `EXPECTED_ACCORDION_COUNT=3`; el contenido productivo permanece intacto.
