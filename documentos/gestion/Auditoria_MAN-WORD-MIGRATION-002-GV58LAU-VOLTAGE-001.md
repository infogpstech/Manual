# Auditoría — MAN-WORD-MIGRATION-002-GV58LAU-VOLTAGE-001

- Fecha: 2026-12-05.
- Rama: `redesign/manual-ux-2026-11-30`; base protegida `main` sin modificaciones.
- Destino: `modulos/modulo2.html`, bloque «Modelo GV58LAU», lista «Código de Colores GV58LAU».
- Fuente: `documentos/fuentes/Manual Borrador_parte I.docx`, blob `49f85292df0ae2eabe6e7ec538f9025ef462ce84`; extracción de trazabilidad run `47522657129`, artifact `15933674195`.

## Hallazgo
M2 ya enumera los seis conductores y sus funciones para GV58LAU: blanco/ignición, rojo/positivo, negro/negativo, naranja/pánico, amarillo/apertura y verde/bloqueo. La tabla 4 de la fuente añade para el conductor rojo «Positivo 8 - 32 Voltios». El texto de M2 no expresaba el rango.

## Ambigüedad de fuente
El encabezado/contexto identifica GV58LAU, pero el párrafo 373 introduce la tabla con la denominación «GV50Lau». No se corrige ni se interpreta esa denominación. El rango se incorpora como dato que la tabla fuente registra en el bloque GV58LAU, acompañado de verificación en la etiqueta y ficha técnica de la revisión exacta. No extrapolar a GV300, GV75W u otros modelos.

## Respaldo y alcance
- Respaldo exacto previo de M2: blob `0273c2f491102fe0b8b45c172f0004f8bc6d76e1` (sin versionar copia temporal).
- Cambio mínimo: una sola frase en el elemento de lista del conductor rojo. No se cambian pines, colores, conexiones, secuencia ni otros bloques.
- Riesgo: tratar 8–32 V como especificación universal o ignorar revisiones del equipo. La advertencia explícita evita ambas interpretaciones.

## Code Review focalizado
- Blocking: ninguno identificado en el cambio acotado.
- Non-blocking: discrepancia «GV50Lau»/«GV58LAU» preservada y pendiente de confirmación editorial/OEM.
- Nitpick: se conserva el formato de lista existente, sin introducir tabla adicional.

## Verificación
- Comparación estática antes/después: una frase añadida únicamente al elemento «Rojo».
- No se ejecutaron pruebas automatizadas ni se declara QA Beta; no hubo cambios CSS/JS ni de estructura.
- Pendiente: inspección visual focalizada y validación del dato con la ficha técnica de la revisión física correspondiente.


## Contraste visual de etiqueta M2 y limitación OEM (2026-12-05)
- Se inspeccionó `assets/images/m1_modelos_de_gps_y_sus_funciones_8.png`, blob `58f7748fc085bd31ee6fcd2d815fabe828d270ba`, usado por M2 para ilustrar el GV58LAU y el arnés de seis cables.
- La etiqueta visible muestra los colores naranja/IN1-OUT3, amarillo/OUT2, verde/OUT1, blanco/IGN, negro/GND y rojo/VIN. La imagen no muestra un rango numérico de alimentación 8–32 V.
- La tabla 4 del DOCX, por su parte, registra rojo/positivo 8–32 V, pero el texto introductorio del párrafo 373 usa «GV50Lau» mientras el encabezado y el bloque de destino son GV58LAU.
- Interpretación segura: la etiqueta apoya la identificación de los conductores, pero no confirma por sí sola el rango 8–32 V ni resuelve la discrepancia de denominación. No se declara validación OEM.
- Se conserva el texto acotado ya migrado con advertencia de verificar etiqueta/ficha técnica de la revisión exacta. No se modifica el asset ni se extiende el rango a otros modelos.
