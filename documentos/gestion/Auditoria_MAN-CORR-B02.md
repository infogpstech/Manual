# Auditoría focalizada — MAN-CORR-B02: glosario y terminología fuente M1

- **Fecha:** 2026-12-07.
- **Rama:** redesign/manual-ux-2026-11-30.
- **Checkpoint:** MAN-CP-MAN-CORR-B02-INICIO-129.
- **Hallazgo:** QA-VIS-003.

## Fuentes verificadas
- PDF consolidado p.8, «3. Términos y conceptos claves».
- DOCX Parte I p.9, párrafos 166–182.
- Artefacto textual run 47842603679 / artifact 16070121595.
- Artefacto de render run 47893102337 / artifact 16091319603.
- PDF SHA 2fb4f9e24421a53108803d5e1a4c140c560a8def; DOCX I SHA 49f85292df0ae2eabe6e7ec538f9025ef462ce84.

## Comparación de las 14 entradas fuente

| Término | Atributo fuente que debe conservarse | Estado web |
|---|---|---|
| Instalación nueva | montaje, conexión eléctrica y configuración inicial del GPS | omite configuración |
| Desinstalación | equipo y periféricos; sistema eléctrico vuelve al estado original sin daños | redacción actual menciona restauración/procedimiento; completar explícitamente el resultado fuente |
| Reinstalación | integridad de cableado y vigencia de configuración técnica | omite vigencia de configuración |
| Traspaso | retiro de una unidad, instalación en otra y actualización de datos en plataforma | no explicita plataforma |
| Revisión por falla | diagnóstico/corrección de mal funcionamiento del equipo o calidad de señal | definición más amplia; incorporar el alcance fuente |
| Revisión preventiva | empalmes, firmeza de conexiones, batería respaldo y funcionamiento integral | omite empalmes/firmeza |
| Bloqueo de motor (corte) | relevador, combustible/ignición y detención remota | omite relay y circuitos vitales |
| Apertura de seguros | integración GPS/cierre centralizado y desbloqueo por comandos remotos | función genérica; precisar integración |
| Botón de pánico (SOS) | conductor, alerta silenciosa e inmediata y emergencia | omite quién envía y urgencia/silencio |
| Ubicación (Pooling) | coordenadas exactas en tiempo real sobre cartografía de plataforma | sustituye término por «Consulta de ubicación» |
| Pruebas manuales | probador de línea antes y después de instalación | omite herramienta y momento |
| Pruebas de plataforma | ubicación, eventos y ejecución de comandos (cortes/aperturas) | omite ejecución de comandos |
| Orden de Trabajo (OT) | documento oficial que autoriza/detalla servicio; cliente, vehículo, materiales y estado final | omite autorización/materiales/estado final |
| Datos de instalación | vehículo, contacto, ubicación, horario, tipo de servicio; validar identidad y compatibilidad | omite datos de contacto/ubicación/horario/tipo |

## Contenido complementario
La tabla incluye GNSS, Trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID. La auditoría fuente autoriza mantenerlos como entradas complementarias, siempre después de las 14 definiciones originales y sin alterar sus términos.

## Decisiones
- No existe dependencia técnica ni ambigüedad: se restaura directamente el texto fuente.
- El término exacto «Ubicación (Pooling)» se restituye; no se conserva «Consulta de ubicación» como sustituto.
- Se mantienen las precauciones actuales de compatibilidad/autorización, procedimientos, alimentación/señales, observaciones y verificación como complemento.
- El wrapper responsive existente .table-scroll se conserva; solo cambia el contenido de celdas y el término.

## Estado
Auditoría de contenido completada; implementación autorizada. No se modificó código durante esta auditoría.
