# Auditoría de corrección — MAN-UX-SOURCE-EXTRACT-TRIGGER-001
Fecha: 2026-12-03
Rama: redesign/manual-ux-2026-11-30
HEAD auditado: effe125a93b40374bca900df3a5117b76b4bb845

## Resultado de ejecución
- GitHub Actions run 47127959034 inició correctamente por push en la rama de trabajo.
- Instalación de dependencias, compilación/prueba del extractor local, extracción DOCX/PDF, mapeo DOCX e inventario de medios finalizaron correctamente.
- Extracción: los cuatro documentos nuevos Dashcam JC371 Manual v2 y GPS Tracker ST (DOCX/PDF) generaron TXT; el mapa DOCX registró 296 referencias; inventario de medios: 645 filas, 293 archivos PDF únicos nuevos, 24 páginas fallback, 261 medios DOCX auditados, 97 duplicados reutilizados y 0 errores.
- El workflow falló en el paso «Integrate verified image16 and image17 into M3» antes de modificar archivos ni publicar artefactos.

## Hallazgo bloqueante
- Archivo: scripts/integrar_infografia_m3.py, bloque de construcción y comparación CSS.
- Respaldo exacto: blob SHA 7665a85d91621a108dc42854449b86d27defd14b.
- El script incorpora RULE16 y RULE17 cuando no encuentra sus declaraciones completas. Sin embargo, la hoja actual ya contiene una regla CSS única para cada selector (.img-container.img-area-aseguramiento img y .img-container.img-protocolo-inspeccion-visual img) con max-width:min(100%,680px).
- La validación inversa elimina RULE17 pero deja RULE16, por lo que compara un CSS con una regla añadida contra el original y aborta con «BLOCKING: diff CSS fuera de la regla image17».
- La condición de idempotencia también exige igualdad literal de reglas completas, aunque el HTML ya contiene exactamente una inserción de cada infografía y CSS ya tiene selectores únicos funcionales. Esto no reconoce el estado actual válido.
- No es un problema de extracción ni de los documentos fuente; es un falso bloqueo de idempotencia/comparación del integrador.

## Evidencia de estado actual
- modulos/modulo3.html: blob e445333b34cfc45a1f748b9c9d60444e18684ef9; inserciones HTML exactas de image16 y image17 presentes una vez cada una.
- assets/css/style.css: blob a7076183714c802902c3f299ed63e776a26b400f; ambos selectores CSS presentes exactamente una vez. No añadir reglas duplicadas.
- assets/images/m3_aseguramiento_area_trabajo.webp: existe, blob 1d18362f106989747527ef2bc2da527ad0391a1b.
- assets/images/m3_protocolo_inspeccion_visual_interior.webp: existe, blob c3e71059d3939709c47431ac5ae56ef46aa4db50.
- El paso fallido precede a cualquier escritura/commit del integrador; no hay cambios productivos atribuibles al run 47127959034.

## Corrección autorizada
1. Respaldar el integrador mediante el blob SHA indicado.
2. Corregir la condición de idempotencia para reconocer inserciones exactas únicas, assets existentes válidos y un selector CSS único por infografía, sin exigir que el formato de la regla sea idéntico a RULE16/RULE17.
3. En estados parciales, no añadir una segunda regla CSS si el selector ya existe; bloquear si hay duplicados o si la estructura no puede verificarse.
4. Mantener la comparación inversa estricta para cualquier cambio CSS que realmente se agregue; eliminar de la comparación todas y solo las reglas nuevas añadidas en esta ejecución.
5. No modificar M3, CSS productivo ni assets en esta corrección si el estado existente supera las verificaciones. No relajar validaciones de hashes ni contenido.
6. Repetir el workflow y verificar los integradores posteriores, los dos artefactos y la ausencia de commits automáticos duplicados.

## Clasificación
- Blocking: fallo de la tarea de idempotencia del integrador y publicación de artefactos omitida por set -e.
- Non-blocking: warning deprecación de API fitz observado durante extracción.
- Sin cambios en main.


## Corrección implementada del integrador — 2026-12-03
- Archivo: scripts/integrar_infografia_m3.py. Respaldo exacto: blob 7665a85d91621a108dc42854449b86d27defd14b.
- La idempotencia ahora reconoce las inserciones HTML exactas, assets WebP existentes con dimensiones esperadas y un selector CSS único para cada infografía; omite el commit duplicado cuando todo está presente.
- Si el integrador debe completar una inserción parcial, solo agrega una regla CSS cuando el selector no existe. Si el selector aparece más de una vez, bloquea.
- La comparación inversa CSS retira todas y solo las reglas nuevas de esta ejecución y exige igualdad exacta con el CSS original.
- No se cambian M3, CSS ni assets en esta corrección. Se conservan hashes de fuentes, comparaciones HTML, IDs, referencias, alt y validaciones WebP.
- Code Review estático: PASS pendiente de py_compile y de la nueva ejecución GitHub Actions.

## Cobertura del workflow para el integrador — 2026-12-03
- La corrección del integrador no activó Actions al hacer push porque scripts/integrar_infografia_m3.py no estaba incluido en on.push.paths.
- Se añade el script al filtro y a py_compile, manteniendo el resto de triggers y pasos.
- Respaldo workflow: blob 52476c81308b1f460aefac23f302eb1448edabe4.
- Esta modificación documental/CI activa la nueva ejecución; verificar compilación, extracción, integradores posteriores y artefactos.

## Segunda ejecución: nuevo bloqueo de idempotencia en image14/image15
- Run 47128863827: extracción/mapeo/inventario PASS; integrador image16/image17 PASS; falla scripts/integrar_imagenes_recepcion_m3.py.
- Respaldo script: a08f828742611520ece101683ff01b07e1219dc0.
- M3 ya contiene las dos inserciones exactas. El script elimina las dos durante comparación inversa aun cuando no las añadió en esta ejecución.
- CSS tiene selectores preexistentes; recepción aparece cinco veces en reglas de base, editorial y media query; identidad una vez. No se debe añadir otro bloque.
- Auditoría detallada y evidencia en documentos/gestion/Auditoria_MAN-UX-RECEPTION-IMG-009C-INTEGRATOR.md.

## Cobertura de QA ampliada — 2026-12-03
- Se agrega scripts/integrar_imagenes_recepcion_m3.py a las rutas de push y a la compilación previa.
- Respaldo del workflow: blob 52476c81308b1f460aefac23f302eb1448edabe4.
- La corrección del integrador se validará en la siguiente ejecución completa.
