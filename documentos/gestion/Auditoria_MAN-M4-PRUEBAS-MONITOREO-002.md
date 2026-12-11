# Auditoría — MAN-M4-PRUEBAS-MONITOREO-002

## Alcance
- Rama: `redesign/manual-ux-2026-11-30`
- Archivo: `modulos/modulo4.html`
- Sección: `4.3.2. Pruebas con el Centro de Monitoreo`
- Ubicación auditada: líneas 379–392 de la versión revisada.
- Restricción: modificar únicamente el bloque de 4.3.2; no alterar otros apartados del módulo ni la rama protegida `main`.

## Fuente y estado actual
Se cotejó la sección con `documentos/fuentes/manual/manual.html`, apartado 8.4 «Pruebas con Monitoreo», páginas impresas 22–23 (páginas HTML 97–98). La fuente contempla el registro de trabajo, servicio e identificadores, envío de evidencias y resumen, confirmación de recepción, llamada con el oficial, permanencia junto al vehículo, comprobación de ubicación, pruebas de botón de pánico, apertura de seguros, bloqueo/apagado remoto y periféricos, confirmación de resultados y registro de incidencias.

La sección web actual conserva parte de esos pasos, pero los concentra en seis instrucciones generales y un párrafo separado de ubicación.

## Hallazgos

| ID | Línea(s) | Hallazgo | Dependencia / impacto |
|---|---:|---|---|
| H-01 | 379–381 | El encabezado y el texto utilizan «Centro de Monitoreo», mientras que el vocabulario establecido en 4.3.1 es «Central de Monitoreo». | Inconsistencia terminológica entre apartados consecutivos. |
| H-02 | 381 | El registro menciona tipo de trabajo, servicio, IMEI/SIM y funciones, pero no exige identificar el modelo de unidad ni especifica que el lugar y las observaciones describan exactamente la instalación. | La Central puede recibir datos insuficientes para identificar y preparar la validación. |
| H-03 | 382 | «Canal autorizado» y «destinatarios que correspondan según el proceso vigente» no identifican los medios de contacto descritos en la fuente ni el destinatario concreto. | La solicitud puede enviarse sin un canal o destinatario inequívoco. Debe conservarse la protección de datos y evidencias. |
| H-04 | 383 | La confirmación, coordinación y disponibilidad aparecen en una sola instrucción; no explicita la llamada con el oficial después de confirmar la recepción. | Puede omitirse la coordinación directa que inicia las pruebas. |
| H-05 | 384 y 388 | La ubicación está integrada de forma general en el paso de pruebas y luego repetida en un párrafo separado. | Duplicación estructural; integrar posición física y puntos de referencia en un único paso verificable. |
| H-06 | 384 | «Funciones que realmente forman parte del servicio» y «procedimiento autorizado» son formulaciones generales que no indican cómo actuar durante la validación. | Precisar que el técnico informa todas las funciones instaladas y ejecuta las acciones que indique el oficial. |
| H-07 | 385 | El bloqueo/apagado se condiciona a un «procedimiento autorizado y validado» sin describir las condiciones operativas observables. | Mantener la seguridad: vehículo completamente detenido; nunca probar inmovilización en movimiento. No improvisar cortes, puentes ni intervenciones eléctricas. |
| H-08 | 386 | «Cuando existan periféricos o accesorios» es una condición abierta y no identifica la relación con los componentes físicos y la configuración activa. | Especificar que solo se prueban periféricos instalados y activos en la configuración del equipo, sin declarar funciones no verificadas. |
| H-09 | 381–388 | No queda explícito en el cierre de la sección que el oficial confirma el resultado ni qué hacer si una prueba falla. | Preservar la trazabilidad: registrar la incidencia en la Orden de Trabajo y no dar por finalizada la validación sin confirmación; mantener coherencia con 4.3.5. |
| H-10 | 379–388 | El contenido no separa con claridad el registro, envío, confirmación, pruebas y cierre. | Reorganizar la secuencia sin repetir la información que ya aparece en el modelo de mensaje de 4.3.3. |

## Criterios de implementación
1. Mantener el vocabulario «Central de Monitoreo», «Orden de Trabajo» y «plataforma».
2. Registrar tipo de trabajo y servicio, modelo de unidad, IMEI/SIM cuando corresponda, funciones instaladas, lugar y observaciones; toda la información debe coincidir con el vehículo y el trabajo realizado.
3. Indicar WhatsApp, Telegram o llamada telefónica como medios de contacto, siempre mediante canales corporativos autorizados; conservar la restricción de envío y almacenamiento de datos sensibles.
4. Separar confirmación de recepción y llamada/coordinación de inicio; el técnico permanece junto al vehículo durante toda la validación.
5. Integrar la validación de ubicación en un solo paso con posición física y puntos de referencia.
6. Explicar las acciones específicas de botón de pánico, apertura de seguros y bloqueo/apagado remoto, respetando las indicaciones del oficial y las condiciones de seguridad. El vehículo no debe estar en movimiento durante pruebas de inmovilización.
7. Limitar las pruebas de periféricos a componentes físicos instalados y activos en la configuración del equipo.
8. Mantener la confirmación del oficial y el registro de incidencias; no modificar 4.3.3–4.3.5.
9. No cambiar CSS, JavaScript, imágenes, otros apartados ni módulos.

## Tarea ejecutable
Actualizar únicamente el bloque comprendido entre el encabezado `4.3.2` y el cierre de su `div.text-block` en `modulos/modulo4.html`. Crear respaldo íntegro del archivo antes de editar, comparar el resultado con el respaldo y registrar auditoría, validación y commits en `CHANGESLOGS.md`.


## Implementación y Code Review
- Bloque actualizado: `modulos/modulo4.html`, líneas 379–400.
- Se cambió «Centro de Monitoreo» por «Central de Monitoreo» en el encabezado y en el procedimiento.
- Se precisó el registro de tipo de trabajo, servicio, IMEI/SIM cuando corresponda y la inclusión del modelo de unidad, funciones y lugar de instalación en observaciones.
- Se identificaron los medios de contacto: cuenta o número corporativo de WhatsApp/Telegram y línea telefónica de la Central de Monitoreo. Se mantuvo la protección de fotografías, identificadores y datos del cliente.
- Se separaron envío, confirmación de recepción, coordinación de inicio y permanencia junto al vehículo.
- Se integró la ubicación física y sus puntos de referencia en un único paso.
- Se detallaron las pruebas de botón de pánico, apertura de seguros y bloqueo/apagado remoto; estas dos últimas funciones se identifican como aplicables según la Orden de Trabajo. La prueba de inmovilización exige vehículo detenido y asegurado, freno de estacionamiento aplicado y prohíbe expresamente realizarla en movimiento.
- Se acotó la comprobación de periféricos a los componentes físicos instalados y activos en la configuración del equipo.
- Se incorporó la confirmación del resultado y el registro de incidencias en la Orden de Trabajo, en coherencia con 4.3.5.
- Comparación con el respaldo: únicamente cambió el bloque 4.3.2. El encabezado y el contenido de 4.3.3 en adelante permanecen idénticos.
- Code Review estático: sin hallazgos bloqueantes ni no bloqueantes. La inspección visual en navegador queda pendiente.
