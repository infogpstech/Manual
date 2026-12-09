# Plan MAN-M2-PERIF-002 — secuencia y explicación de periféricos

## Objetivo
Alinear el apartado 2.3 de `modulos/modulo2.html` con la progresión del manual fuente, conservando íntegramente el contenido existente y colocando cada explicación junto al periférico correspondiente.

## Evidencia de referencia
- `documentos/fuentes/manual/manual.html`, apartado 6.10 «Periféricos Adicionales».
- Secuencia explícita: antena GPS externa → servicio de micrófono → parlante → buzzer o zumbador.
- El botón de pánico y los sensores ya existentes se mantienen después como contenido adicional; no se eliminan ni se reasignan a otro módulo sin evidencia documental.

## Implementación
1. Renombrar el encabezado 2.3 a «Periféricos adicionales».
2. Reordenar los cuatro periféricos de la sección 6.10 según la fuente.
3. Conservar botón de pánico y sensores después de esa secuencia.
4. Mantener imágenes y explicaciones vinculadas al periférico correcto.
5. Eliminar del contenido publicado referencias editoriales a partes o archivos fuente.

## Verificación
- Comparar los encabezados y el contenido de cada periférico contra la fuente.
- Confirmar que ninguna figura se perdió, duplicó o quedó bajo un periférico incorrecto.
- Revisar en móvil y escritorio: proporciones, alineación, secuencia, lectura y overflow.
- Ejecutar QA Chromium focalizado; corregir cualquier fallo antes de cerrar.

## Estado
Implementación inicial aplicada. QA visual y cotejo completo de figuras pendientes.

## Corrección de orden global
La fuente ubica el botón de pánico antes del apartado 6.10. El orden web final es: botón de pánico → antena GPS externa → micrófono → parlante → buzzer → sensores. El bloque de ubicaciones se conserva dentro de la explicación del botón de pánico. Cambios: HTML `645805d744b8bd194e12c1c24c796bfdbffc2fc0`; test `e4378dc6251eb74d04fc097f29ef16c81ef1f245`. QA responsive pendiente.
