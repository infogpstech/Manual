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
