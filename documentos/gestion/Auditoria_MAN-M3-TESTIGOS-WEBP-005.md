# Auditoría MAN-M3-TESTIGOS-WEBP-005 — recurso WebP en blanco

- Fecha: 2026-12-09.
- Rama: `redesign/manual-ux-2026-11-30`.
- HEAD auditado: `2494aca6c59079392c86e739b701f35dba2b5a29`.

## Hallazgos
1. La referencia HTML existe y apunta a la ruta correcta: `modulos/modulo3.html:273` usa `../assets/images/m3_testigos_tablero_compacto.webp`.
2. El blob actual `662b9d5544cebf14fe07e9a6ccd186e1a5241c43` está dañado: la cabecera RIFF declara 0x2354 bytes, cantidad superior al tamaño almacenado en Git (5,817 bytes). El contenedor no puede decodificarse correctamente.
3. Se localizó una versión anterior del mismo recurso en el historial, commit `4ea9075e4526c013d906962ad38e29384a91d086`. Su cabecera RIFF/WebP declara 7,690 bytes posteriores a la cabecera RIFF, con 7,698 bytes totales, coherentes con los datos recuperados.
4. No se requiere cambiar HTML ni CSS. La clase relacionada `.img-testigos-compactos` se encuentra en CSS, líneas 377, 378, 901, 902.

## Impacto y corrección
- Archivo afectado: `assets/images/m3_testigos_tablero_compacto.webp`.
- Impacto: la figura compacta de testigos aparece en blanco o no se representa.
- Se restaura el mismo recurso histórico en la misma ruta y nombre; no se recrea ni sustituye la imagen.
- Respaldo del blob reemplazado: `662b9d5544cebf14fe07e9a6ccd186e1a5241c43`.
- HTML y CSS permanecen intactos.

## Resultado
Restauración del recurso ejecutada. QA estático de referencia y estructura WebP completado; inspección visual renderizada pendiente de captura real.