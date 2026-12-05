# Plan de implementación — MAN-UX-SOURCE-EXTRACT-TRIGGER-001

Fecha: 2026-12-03  
Rama: redesign/manual-ux-2026-11-30

## Hallazgo
Los documentos fuente añadidos en commit 8279f285 (Dashcam JC371 Manual v2 y GPS Tracker ST, DOCX/PDF) no dispararon `extraccion-fuentes.yml`: el filtro `on.push.paths` solo contempla el workflow y scripts, no `documentos/fuentes/**`.

## Cambio
1. Añadir `documentos/fuentes/**` a `on.push.paths`.
2. Mantener el artefacto completo `fuentes-extraidas`.
3. Añadir un artefacto ligero `fuentes-texto-trazabilidad` con `extraccion/*.txt` y `extraccion/*.tsv` para inspeccionar texto, contexto e inventario sin descargar todos los medios.

## Validación
- El push del workflow debe iniciar Actions.
- Verificar que los cuatro archivos nuevos se extraen a texto.
- Verificar que el mapa `docx_image_context.tsv` e inventario `inventario_medios_fuentes.tsv` incluyen los medios de los nuevos documentos.
- Revisar que los integradores idempotentes omitan M3/M5/M7 ya integrados; no permitir duplicados ni cambios no autorizados.
- Confirmar que main permanece intacta.


## Implementación — 2026-12-03
- Se añade `documentos/fuentes/**` al filtro `on.push.paths` para que nuevas fuentes activen la extracción.
- Se conserva el artefacto completo `fuentes-extraidas` y se agrega `fuentes-texto-trazabilidad` con TXT/TSV.
- Backup workflow: 9ae4722228b0f88e2a257ccbb61dd721c211e51b; nuevo blob 52476c81308b1f460aefac23f302eb1448edabe4.
- Ejecutar Actions; revisar los dos manuales nuevos y comprobar que integradores no generen cambios duplicados.

## Auditoría de la primera ejecución y corrección iterativa — 2026-12-03
- Run 47127959034: dependencias, extracción DOCX/PDF, mapa de imágenes e inventario terminaron correctamente. Se obtuvieron TXT de Dashcam JC371 Manual v2 y GPS Tracker ST; 296 referencias DOCX; 645 filas de inventario; 0 errores.
- Bloqueo en el integrador image16/image17: las inserciones y assets ya existen; cada selector CSS está presente una vez, pero las declaraciones no son idénticas a las constantes RULE16/RULE17. La comparación inversa retira solo RULE17 y deja RULE16, causando falso positivo.
- Respaldo exacto del integrador: blob 7665a85d91621a108dc42854449b86d27defd14b.
- Corrección: ajustar idempotencia para aceptar el HTML exacto y selectores CSS únicos ya existentes; no anexar reglas duplicadas. En caso de cambios reales, comparar contra el original retirando exclusivamente todas las reglas añadidas por la ejecución.
- No se modificó M3/CSS/assets durante el run fallido. Los artefactos no se publicaron porque set -e detuvo el workflow.
- Repetir Actions y validar el resto de integradores, los dos artefactos y la ausencia de commits duplicados.

## Corrección del integrador
Se ajusta scripts/integrar_infografia_m3.py para reconocer la integración existente y validar una sola regla por selector, sin exigir igualdad textual de declaraciones CSS ya funcionales. En integración parcial, el script solo agrega reglas para selectores ausentes y la comparación inversa verifica que no existan cambios fuera de esas reglas. La rama productiva M3/CSS/assets permanece sin cambios. Validación pendiente: py_compile y ejecución completa de Actions.

## Activación de QA por cambios del integrador
El filtro on.push.paths incorpora scripts/integrar_infografia_m3.py y el paso de validación compila ese script junto con los extractores. Esto permite que una corrección futura del integrador active automáticamente el mismo flujo de extracción y validación. Respaldo workflow: blob 52476c81308b1f460aefac23f302eb1448edabe4.

## Segundo bloqueo detectado en QA
El integrador scripts/integrar_imagenes_recepcion_m3.py retira image14 e image15 en la comparación inversa aunque ya estén presentes en el HTML base. La corrección debe rastrear las inserciones nuevas, eliminarlas solo si fueron añadidas en esta ejecución y comparar el resto exactamente. Para CSS, aceptar selectores preexistentes y no duplicarlos; preservar las reglas responsive existentes. Respaldo exacto: a08f828742611520ece101683ff01b07e1219dc0.

## Corrección del integrador image14/image15
Se rastrean las inserciones HTML agregadas en esta ejecución y la comparación inversa elimina únicamente esas inserciones. La idempotencia reconoce assets WebP existentes y selectores CSS ya definidos, incluso si se distribuyen entre estilos base/editoriales/media query. No se agregan reglas duplicadas. El workflow ahora compila y activa este integrador por push.
