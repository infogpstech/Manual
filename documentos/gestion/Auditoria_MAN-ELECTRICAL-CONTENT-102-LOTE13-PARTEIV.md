# Auditoría MAN-ELECTRICAL-CONTENT-102 — lote 13, Parte IV / botón de pánico

- Fecha: 2026-12-05.
- Rama: `redesign/manual-ux-2026-11-30`; HEAD auditado: `3bca3c76f50824840919a921fd4bec7e644f90bc`.
- Fuente primaria: `documentos/fuentes/Manual Borrador_parte IV.docx`, §5.5 «Botón de Pánico», líneas 55–73 del texto extraído en el artefacto `fuentes-texto-trazabilidad`, workflow run `47132772301`, artifact `15739955147`.
- Destino: `modulos/modulo2.html`, §2.3.1 «Botón de pánico», líneas 292–333.
- SHA M2 auditado: `f26444e986c28532dacdcf0010fe2d1fd0aee89d`.

## Hallazgo confirmado

M2 ya explica que el pulsador genera generalmente un pulso negativo mientras permanece presionado, su conexión a la entrada de pánico del GPS y a una referencia negativa constante, así como el criterio de acceso discreto para el conductor. La sección solo presenta una ubicación orientativa: debajo del volante.

La fuente Parte IV §5.5 presenta cuatro ejemplos de ubicación: debajo del volante; detrás de una tapa o panel desmontable; en la base o lateral del asiento del conductor; y dentro de la consola central o apoyabrazos. Por tanto, faltan tres alternativas expresamente documentadas.

## Dependencias y riesgos

- La ubicación debe permitir al conductor acceder al pulsador cuando lo necesite y evitar que quede expuesto a accionamientos accidentales.
- Los paneles, asientos y consolas varían entre vehículos; las ubicaciones de la fuente son ejemplos, no puntos universales.
- La ampliación no debe alterar el circuito, polaridad, cableado, imágenes ni procedimiento de conexión ya descritos en M2.
- No añadir ubicaciones distintas de las cuatro documentadas ni inferir instrucciones de desmontaje o perforación.

## Decisión y alcance

Añadir únicamente las tres alternativas faltantes a la lista existente de M2 §2.3.1, manteniendo la ubicación debajo del volante y formulando las cuatro como ejemplos orientativos sujetos al diseño del vehículo, acceso del conductor y fijación segura. No modificar M4 ni otros módulos.

## Investigación y trazabilidad

- Evidencia primaria: DOCX Parte IV §5.5 y su texto extraído en el artefacto indicado.
- Evidencia del destino: M2 en HEAD auditado, §2.3.1.
- No se requiere incorporar investigación externa: el cambio se limita a trasladar ubicaciones ya definidas por la fuente del proyecto; no se introducirán recomendaciones técnicas adicionales.

Estado: auditoría completada; plan registrado; implementación, backup, comparación, Code Review y QA pendientes.
