# Auditoría — MAN-M4-CRITERIOS-REDACCION-003

## Alcance
- Rama de trabajo: `redesign/manual-ux-2026-11-30`
- Rama protegida: `main` (sin modificaciones).
- Archivo: `modulos/modulo4.html`
- Alcance editorial: desde §4.3.2 hasta el cierre del módulo (§4.3.5 y advertencia final).
- Se excluyen §4.1, §4.2 y cualquier archivo de estilos, scripts o módulos distintos.
- Criterios: eliminar autorreferencias y condiciones vagas; unificar terminología; precisar acciones técnicas; ordenar las instrucciones; corregir gramática y controlar la extensión.

## Fuentes y estado inicial
- Normativa revisada: `documentos/gestion/NORMAS_DESARROLLO.md`.
- Se revisó el bloque completo de §4.3.2–§4.3.5 en `modulos/modulo4.html`.
- Se cotejó la terminología y los datos de registro con la sección de pruebas y con los apartados de fotografías del manual fuente disponible en `documentos/fuentes/manual/manual.html`.
- El archivo actual contiene §4.3.2 ya reorganizada. Los apartados siguientes aún conservan expresiones generales como «canal autorizado», «formulario vigente», «cuando corresponda», «procedimiento autorizado», «responsable correspondiente» y referencias genéricas a Monitoreo.

## Hallazgos iniciales

| ID | Sección | Hallazgo | Acción editorial prevista |
|---|---|---|---|
| H-01 | 4.3.2 | El uso de «cuando correspondan» para IMEI/SIM no define el criterio de registro. | Vincular el registro de cada identificador con los datos físicos del dispositivo y los campos de la Orden de Trabajo, sin inventar identificadores. |
| H-02 | 4.3.3 | Se usa «Monitoreo» sin el nombre uniforme «Central de Monitoreo»; «canal autorizado» y «datos que correspondan» no indican el canal ni el origen de los datos. | Usar Central de Monitoreo, WhatsApp, Telegram o llamada telefónica por medios corporativos; tomar datos de la Orden de Trabajo y de la instalación realizada. |
| H-03 | 4.3.3 | El ejemplo mezcla funciones, accesorios y lugar de trabajo; no distingue claramente lugar de instalación y observaciones. | Ordenar el mensaje por tipo de trabajo/servicio, funciones instaladas, lugar de instalación y observaciones. |
| H-04 | 4.3.4 | «Formulario vigente», «cuando corresponda al procedimiento y al servicio» y «según el procedimiento autorizado» son referencias circulares o abiertas. | Referir el registro al servicio indicado en la Orden de Instalación, al formulario de ese servicio y a las conexiones realmente realizadas. |
| H-05 | 4.3.4 | Las conexiones de toma de energía, corte de motor y tierra de chasis aparecen como una lista general sin precisar el alcance real. | Aclarar que se fotografían las conexiones realizadas y exigidas para el servicio; conservar la distinción «corte de motor» y no equipararlo automáticamente con corte de encendido. |
| H-06 | 4.3.4 | «Personal autorizado», «canales internos autorizados» y «sistema interno aprobado» no identifican el destino de la evidencia. | Mantener la protección de datos y limitar el envío a los canales corporativos de Central de Monitoreo y al almacenamiento interno con acceso restringido, sin divulgar datos sensibles. |
| H-07 | 4.3.5 | «Puntos aplicables», «pruebas con Monitoreo que correspondan» y «funciones no aplicables» no definen qué se debe evaluar. | Relacionar las pruebas con las funciones instaladas y el servicio indicado en la Orden de Instalación/Orden de Trabajo; identificar como no instaladas las funciones ausentes. |
| H-08 | 4.3.5 | «Responsable correspondiente» es una referencia sin cargo o función identificable. | Evitar inventar una autoridad. Mantener la exigencia de autorización y dejar registrada la limitación si la documentación del proyecto no identifica el cargo competente. |
| H-09 | Advertencia final | «Documentación del dispositivo y del periférico para la variante exacta» no explica qué debe comprobarse antes de conectar. | Precisar que se debe identificar la información de conexión del modelo exacto; ante ausencia de datos, detener la conexión y consultar al responsable técnico. |
| H-10 | 4.3.2–4.3.5 | Se alternan «Monitoreo», «oficial de monitoreo», «canal autorizado», «formulario vigente» y «Orden de Trabajo». | Uniformar los términos y eliminar repeticiones sin retirar requisitos técnicos o de seguridad. |

## Riesgos y límites
- No se cambiarán las condiciones de seguridad de las pruebas remotas ni se afirmará que «corte de motor» y «corte de encendido» son equivalentes.
- No se añadirán funciones, requisitos fotográficos, canales ni cargos que no estén sustentados por el texto del proyecto.
- Se conservarán los requisitos de privacidad de fotografías, IMEI/SIM, datos del cliente y ubicación de dispositivos/botones de pánico.
- La referencia a la autoridad para cierres administrativos excepcionales requiere un cargo definido por el proyecto; no se sustituirá por un cargo supuesto.

## Tarea ejecutable
Crear respaldo íntegro de `modulos/modulo4.html`, editar únicamente el contenido textual de §4.3.2–§4.3.5 y la advertencia final, comparar el archivo con el respaldo, verificar estructura HTML y registrar los cambios en `CHANGESLOGS.md`.
