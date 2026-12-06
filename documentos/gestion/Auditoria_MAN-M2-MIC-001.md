# Auditoría MAN-M2-MIC-001 — migración de preparación de uniones del micrófono

- Fecha: 2026-12-06.
- Rama: `redesign/manual-ux-2026-11-30`.
- HEAD auditado: `5ba4632f488fceeaeb38edce0c2b22f2e891384f`.
- Fuente primaria: `documentos/fuentes/Manual Borrador_parte VII.docx`, párrafos 3–7.
- Destino: `modulos/modulo2.html`, sección 2.3.3 «Servicio de micrófono», líneas 387–393 del HEAD auditado.
- Respaldo exacto previo: `documentos/gestion/respaldo_MAN-M2-MIC-001/modulo2.html` (copia íntegra del blob `edbb838834eea1c697aa6b0c65cf2cf57ba31315`).

## Hallazgo

La sección 2.3.3 de M2 cubre compatibilidad, identificación por diagrama, protección del recorrido, autorización, confidencialidad, ubicación, fijación y prueba del micrófono. No desarrolla junto al procedimiento del periférico dos aspectos expresos de la fuente: la posibilidad de preparar previamente el micrófono unido al arnés antes de acudir al vehículo y el aislamiento individual de cada unión para impedir contacto entre terminales. La fuente también menciona soldadura con estaño y empalme tipo «cola de rata» como método alternativo.

## Dependencia y riesgo

M4 establece el estándar general de uniones automotrices y advierte sobre las limitaciones de la soldadura en entornos con vibración. La discrepancia de «cola de rata» frente al estándar mecánico actual está registrada en `Auditoria_MAN-PARIDAD-PARTE-VII-001.md`. No se debe trasladar la técnica como recomendación universal ni contradecir M4.

## Alcance mínimo propuesto

Añadir un único párrafo a M2 §2.3.3 que preserve la preparación previa del arnés y la necesidad de aislamiento individual; mencionar los métodos descritos en la fuente como referencias no universales y subordinar su selección al estándar mecánico automotriz vigente, al procedimiento aprobado y a las especificaciones de los conductores. No cambiar pinouts, cableado, ubicaciones, imágenes, estilos, IDs ni lógica.

## Revisión previa

- La comparación de fuente confirma los párrafos 3–7 y la omisión puntual descrita.
- El módulo ya cubre el resto del procedimiento; no se duplicarán ubicación, fijación, autorización ni confidencialidad.
- El cambio se limita al bloque del micrófono. Se comparará el diff contra este respaldo y se realizará Code Review focalizado.
- No se ejecutarán suites automatizadas locales ni se dependerá de GitHub Actions; se hará inspección estática/manual del fragmento y se registrarán las pruebas no ejecutadas.

## Estado

AUDITORÍA COMPLETADA. Implementación pendiente.


## Implementación y Code Review — 2026-12-06
- M2 §2.3.3 recibe un único párrafo después de la protección del recorrido y antes de «Autorización del servicio».
- Se conserva la preparación previa del micrófono unido al arnés y el aislamiento individual completo con termorretráctil o cinta aislante adecuada.
- Se mantienen explícitas las técnicas mencionadas en la fuente (soldadura con estaño y empalme «cola de rata»), pero se condiciona su uso al estándar mecánico automotriz vigente, las especificaciones de los conductores y un procedimiento aprobado; no se presentan como recomendación universal.
- Diff productivo: un único párrafo añadido; cero eliminaciones; sin cambios de imágenes, IDs, enlaces, estilos, JavaScript ni otros apartados.
- Code Review focalizado: PASS. El cambio se limita al alcance auditado y no contradice el estándar general de M4.
- Verificación realizada: comparación textual automatizada del archivo contra el respaldo exacto; comprobado que al retirar el párrafo nuevo se recupera exactamente el HTML anterior. Inspección estática del contexto y orden del bloque completada.
- No se ejecutó navegador, prueba física ni Beta; no se declaran.

**Estado:** MIGRACIÓN TEXTUAL DEL BLOQUE COMPLETADA; validación visual/Beta y comprobación OEM del método de unión permanecen pendientes.
