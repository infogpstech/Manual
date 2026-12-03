# Auditoría — MAN-WORD-MIGRATION-002 / lote 2B: conservación de filamentos

- Fecha: 2026-12-03.
- Rama: `redesign/manual-ux-2026-11-30`.
- Archivo productivo: `modulos/modulo5.html`, sección 5.1 «Herramientas y Equipo de Medición», subsección «Pelacables», líneas 115–129 del HEAD auditado.
- Fuente primaria: `documentos/fuentes/Manual Borrador_parte II.docx`, apartado «Pela cable o desguarnizador».
- Blob SHA de la fuente DOCX en el HEAD y en el commit de extracción `e510c262b85e269b15b4897d55941c81cd39acf3`: `ca4b40a7f713224b93b77fc8923445afa6a94cf0`.

## Hallazgo
M5 ya explica seleccionar la ranura adecuada, aplicar presión moderada, retirar solo el aislamiento necesario y comprobar que los filamentos no presenten cortes, marcas o daños. La fuente Word añade un criterio operativo explícito que no aparece en el módulo: conservar la mayor cantidad posible de filamentos, especialmente en conductores de alimentación y tierra, para mantener una buena capacidad de conducción eléctrica.

## Dependencias y riesgos
- No se modifica la herramienta ni se introduce un procedimiento distinto.
- La precisión complementa la verificación de daños que ya existe.
- No se añaden calibres, valores de corriente, longitudes de pelado ni especificaciones no documentadas.

## Acción propuesta
Añadir una sola frase en el bloque «Uso correcto» de Pelacables, después de la comprobación visual de filamentos. Mantener el resto de M5 intacto.


## Implementación
- Respaldo exacto previo de `modulos/modulo5.html`: blob no versionado `39bad30c222eb50c0d88bf0ac4eb93311733e5bf`.
- Se añadió una sola viñeta al bloque «Uso correcto», inmediatamente después de la comprobación de filamentos dañados. No se modificaron las demás líneas de M5.
- QA y revisión automatizada pendientes.


## QA
- Run `47197732692`, commit probado `3e2fa1c61e569ff0aa41f45f38cd22d8afa1f7f1`: responsive, navegación/teclado y axe-core PASS; 69/69 ejecuciones, cero incidencias.
