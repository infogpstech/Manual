# Auditoría — MAN-M5-REVISION-REDACCION-017

- Fecha: 2026-12-15.
- Repositorio: `infogpstech/Manual`.
- Rama de trabajo: `redesign/manual-ux-2026-11-30`.
- Rama protegida: `main` (fuera del alcance; no modificar).
- Alcance: revisión y corrección editorial del contenido textual de `modulos/modulo5.html`; no incluye rediseño visual, cambios de funciones ni modificación de otros módulos.
- Archivo auditado: `modulos/modulo5.html`, blob `616f41c90757a63b844e7c36cbaa85d0b4c54c5b`.
- Fuente de contraste: `documentos/fuentes/manual/manual.html` y páginas fuente 47–57. Se mantienen las restricciones de conservación de contenido y recursos.

## Criterios aplicados
1. Sustituir expresiones vagas o circulares por condiciones identificables en el vehículo, el diagrama del dispositivo o la función instalada.
2. Uniformar términos de uso práctico: «relé», «Central de Monitoreo» cuando corresponda, «arnés», «lugar de instalación», «corte de motor», «corte de encendido», «terminal» y «pulsador de pánico».
3. Corregir afirmaciones técnicas imprecisas sin agregar especificaciones no documentadas ni cambiar conexiones, pasos, advertencias o condiciones de seguridad.
4. Ordenar las instrucciones conforme a la secuencia de trabajo y dividir oraciones extensas.
5. Corregir ortografía, concordancia, puntuación y títulos; mantener una extensión directa.

## Hallazgos iniciales

| ID | Ubicación | Hallazgo | Acción prevista |
|---|---|---|---|
| M5-RED-01 | Introducción y §§5.1.1–5.1.6 | Uso irregular de «relay/relé», «switch», «clúster», «fusilera», y frases extensas o redundantes. | Uniformar vocabulario práctico y simplificar sin cambiar las referencias de conexión. |
| M5-RED-02 | §5.2 Configuración del relé | Algunas definiciones presentan el relé como un medio para «apagar el vehículo» y generalizan el uso de corte de ignición/bomba; se mezclan corte de motor, encendido y arranque. | Precisar que se interrumpe el circuito identificado y distinguir la función afectada; mantener los esquemas y configuraciones existentes. |
| M5-RED-03 | §5.2 y caso Mitsubishi L200 GL 2025 | Hay referencias ambiguas a «switch», «señal negativa» y «circuito de arranque», además de oraciones extensas. | Identificar el interruptor de encendido y las líneas según su función, sin universalizar el caso particular ni alterar el cableado descrito. |
| M5-RED-04 | Apartado de motocicletas | «Relay», «corta corriente» y la explicación de funcionamiento presentan terminología irregular. | Uniformar a «relé» e «interruptor de paro» y ordenar la explicación sin modificar la configuración representada. |
| M5-RED-05 | §§5.3–5.4 Empalmes y encintado | «Wester Short» aparece como nombre de técnica; hay errores de concordancia, repeticiones y explicaciones extensas. | Corregir el nombre a «Western Short» y simplificar la explicación, conservando los pasos y las figuras. |
| M5-RED-06 | §5.5 Terminales remachables | Hay texto suelto, cambios entre «terminal» y «terminales», repeticiones y frases largas. | Corregir la redacción y mantener los criterios de compatibilidad, remachado, conexiones a chasis/batería y cableado blanco/café. |
| M5-RED-07 | §5.6 Botón de pánico | La explicación de polaridad confunde ausencia de polaridad propia del pulsador con el tipo de señal requerido por el GPS; se repiten expresiones condicionales. | Distinguir el contacto del pulsador de la señal negativa requerida por la entrada del GPS; mantener conexiones y ubicaciones documentadas. |
| M5-RED-08 | §§5.7–5.8 | Hay frases extensas y algunos términos generales que pueden expresarse con mayor precisión. | Simplificar sin cambiar las restricciones de seguridad ni los criterios de selección de alimentación. |

## Restricciones y dependencias
- No modificar `main`, `NORMAS_DESARROLLO.md`, documentos fuente, imágenes, CSS, JavaScript ni otros módulos.
- No eliminar ni resumir pasos, advertencias, conexiones, ejemplos o figuras.
- No inferir polaridades, pines, voltajes ni compatibilidades no indicados en el material.
- Mantener la estructura, los IDs, los acordeones, las rutas y el orden de las imágenes.
- La validación visual en navegador solo se declarará si se ejecuta.

## Plan ejecutable
1. Crear respaldo íntegro de `modulos/modulo5.html`.
2. Corregir únicamente los textos y encabezados del módulo, conforme a los hallazgos y al cotejo de fuente.
3. Comparar el HTML final con el respaldo y comprobar que no cambien estructura, IDs, acordeones ni referencias de imágenes.
4. Revisar ortografía, términos ambiguos y criterios de redacción; ejecutar validación estática y Code Review.
5. Registrar el resultado en `CHANGESLOGS.md` y `documentos/gestion/Checkpoint.md`.
6. Retirar el respaldo temporal después de completar la comparación y Code Review, conforme a las normas.

## Estado
Auditoría inicial completada. No se han modificado archivos productivos.


## Implementación y verificación

- Se corrigió la redacción de los bloques introductorios, ensamble del arnés, distribución de cableado, selección de conductores, configuración del relé, caso Mitsubishi L200 GL 2025, motocicletas, empalmes, encintado, terminales remachables, botón de pánico, viabilidad del corte remoto y alimentación.
- Se uniformaron «relé», «interruptor de encendido», «panel de instrumentos», «caja de fusibles del habitáculo», «interruptor de paro», «corte de encendido» y «corte remoto de motor».
- Se sustituyeron expresiones generales por criterios verificables en la Orden de Trabajo, el diagrama del modelo, la asignación de conductores, el tipo de señal y la función instalada.
- Se corrigió la explicación de polaridad del pulsador: se distingue la ausencia de polaridad propia del contacto de la señal negativa que requiere la entrada de pánico del GPS en la configuración descrita.
- Se corrigieron concordancia, puntuación, repeticiones y secuencia de instrucciones. Las listas de tendido y fijación se expresan con instrucciones directas.
- No se modificaron valores de pines, asignaciones de cables, conexiones, advertencias, imágenes, captions técnicos no afectados, IDs, estructura de acordeones ni rutas.
- Se realizaron 86 sustituciones editoriales puntuales en el HTML, distribuidas en tres commits de implementación: `5c952470c85cad65580ec35e4477c2d307c0df3d`, `02fadb8a6d8c306c24c7038b17dbecb2048849cd` y `ba6f1a951ae23c605faeabde69a9d177da4df6b1`.

## Comparación y Code Review estático

- Respaldo íntegro previo: `documentos/gestion/respaldos/MAN-M5-REVISION-REDACCION-017/modulo5.html.bak`, blob original `616f41c90757a63b844e7c36cbaa85d0b4c54c5b`.
- HTML: PASS — 735 etiquetas antes y después; el recuento y la secuencia de tipos de etiquetas se mantienen.
- IDs: PASS — todos los IDs permanecen idénticos.
- Imágenes: PASS — 38 referencias, mismas rutas y mismo orden que el respaldo.
- Acordeones: PASS — se conservan los ocho apartados principales, en el mismo orden y con sus paneles.
- Búsqueda editorial: PASS — no quedan en el texto visible los términos y expresiones auditados «relay», «relays», «Wester » (error ortográfico), «switch », «clúster», «fusilera», «cuando aplique», «cuando corresponda», «cuando sea necesario», «según corresponda», «contante», «corta corriente», «ignición», «procedimiento vigente» ni «protocolo asignado».
- Alcance: PASS — solo se modificó el texto de `modulos/modulo5.html`, además de los registros de auditoría, changelog y checkpoint. No se modificaron CSS, JavaScript, imágenes, documentos fuente, otros módulos ni `main`.
- Code Review estático: PASS — sin hallazgos bloqueantes identificados; se conservaron las conexiones y las condiciones técnicas existentes, sin introducir nuevos valores eléctricos.
- QA visual real en navegador: pendiente; no se declara ejecutado.

## Cierre

La revisión editorial y la validación estática quedaron completadas. El respaldo se retiró después de compararlo con el archivo final y completar el Code Review, conforme a las normas del proyecto. La rama protegida `main` no fue modificada.
