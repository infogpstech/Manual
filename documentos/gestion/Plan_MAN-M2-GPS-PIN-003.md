# Plan MAN-M2-GPS-PIN-003 — completar guía de conexión rápida GV300

## Objetivo
Completar en el módulo 2 la información fuente omitida sobre las entradas y salidas programables del GPS GV300, sin trasladar contenido que pertenece a otros capítulos ni alterar imágenes.

## Alcance
- Modificar únicamente `modulos/modulo2.html`.
- Mantener en M2 la descripción general del botón SOS y la identificación de la entrada de pánico del pin 13, así como las conexiones de audio/pines del GPS.
- No duplicar el procedimiento de instalación del botón de pánico de §5.5 (páginas 55–57), ya ubicado en M4 §4.3.
- No duplicar los periféricos de §6.10 (desde página 83), ya ubicados en M7 §7.6.
- No modificar ni mover imágenes que no pertenezcan al contenido auditado.

## Evidencia
Fuente: `documentos/fuentes/manual/manual.html`, página 11. La fuente explica que no todas las funciones nativas del GV300 se utilizan en cada instalación; que muchas entradas y salidas son programables; que los conductores no utilizados deben aislarse para evitar falsos contactos o interferencias; y que algunas funciones requieren configuración desde la plataforma o comandos del fabricante.

## Implementación aplicada
Se añadió el encabezado «Guía de conexión rápida» y tres párrafos en M2 §2.2, después de la explicación de cotejo de arnés/etiqueta y antes de las figuras de pinout.

## Respaldo
- Archivo: `modulos/modulo2.html`.
- Blob previo: `51e02ef1007dff263b30f9ac271c0d7e467f406d`.

## Verificación
1. Confirmar que el texto añadido aparece una sola vez y en el contexto GV300.
2. Confirmar que no se añadió el procedimiento del botón ni el bloque de periféricos a M2.
3. Confirmar que no cambió ninguna referencia de imagen.
4. Ejecutar QA Chromium focalizado de M2 en 8 anchos y revisar capturas de 390 y 1440 px.
5. Revisar diff contra el respaldo y confirmar que los cambios son exclusivamente los tres párrafos y el encabezado.

## Estado
Implementación aplicada en commit `96baddfcbedc271cd5059104d00c4608f8cbfc87`; QA posterior pendiente.

## Resultado final de QA
- HTML5 conformance PASS, run `48204610189`.
- Chromium focalizado M2 PASS, run `48204610295`, job `147965213456`, en 320, 360, 390, 430, 768, 850, 1024 y 1440 px.
- 16/16 imágenes cargadas en cada viewport; cero overflow, errores de página o consola.
- Capturas 390 y 1440 px revisadas visualmente. La nueva guía permanece dentro del flujo GV300, sin desplazar ni duplicar figuras.
- Diff contra el respaldo: un encabezado y tres párrafos añadidos; las referencias de imagen no cambiaron.
- Estado: COMPLETADA.
