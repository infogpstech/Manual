# Auditoría MAN-ELECTRICAL-CONTENT-102 — lote 11, Parte II / verificación de funciones eléctricas

- Fecha: 2026-12-05.
- Rama: redesign/manual-ux-2026-11-30; HEAD auditado: c37185db57c9ca62871eca17ce41908f11708ecf.
- Fuente primaria: `documentos/fuentes/Manual Borrador_parte II.docx`, §7 «Verificación de Funciones Eléctricas» y §8 «Aspectos y funcionalidades», párrafos 164–166 de la extracción trazable; imagen 26, contexto en párrafo 299, y láminas 27–28 (contexto de párrafo 311).
- Destino: `modulos/modulo3.html`, bloque «VI. Aspectos y funcionalidades».
- SHA M3 auditado: 31a34c1272da78ceb85c32c813a76628cc1856f4.
- Backup exacto previo a edición: blob 31a34c1272da78ceb85c32c813a76628cc1856f4.

## Hallazgo

M3 ya presenta las funciones y controles que deben revisarse mediante las dos láminas ilustrativas de la fuente: luz de cabina, testigos del odómetro, cámara de retroceso, claxon, luces de emergencia, limpiaparabrisas, control remoto, radio/audio, ventanas eléctricas/seguros, luces e instrumentos de climatización.

La fuente, sin embargo, agrega una instrucción operativa expresa en §7: revisar los componentes eléctricos, comunicar cualquier anomalía al cliente, a un superior o al encargado y registrarla en la orden de trabajo. En M3, el bloque VI introduce las imágenes, pero no acompaña esa sección con esa instrucción explícita. La comunicación general de observaciones en 3.1.9 no sustituye el criterio específico asociado a la revisión funcional.

## Decisión y alcance

Añadir un único párrafo bajo el texto introductorio del bloque «VI. Aspectos y funcionalidades» y antes de las imágenes, indicando:
- revisar los componentes y controles mostrados que estén disponibles en el vehículo;
- comunicar las anomalías al cliente, a un superior o al encargado;
- registrar los hallazgos en la orden de trabajo.

No convertir las láminas en una lista universal de equipamiento; no exigir funciones que el vehículo no incorpore; no añadir procedimientos de reparación ni diagnóstico.

## Cobertura y límites

- Se conservan las dos imágenes y sus posiciones; ya representan el conjunto de ejemplos de las láminas fuente 27–28.
- M3 ya cubre la inspección física, el registro fotográfico, los testigos y la comunicación general al cliente; no se duplican esos apartados.
- El texto fuente no define un protocolo de reparación de las anomalías, por lo que no se agregará.
- Sin cambios a la producción en este commit de inicio.

Estado: auditoría completada; implementación, comparación, Code Review y QA pendientes.

 
## Implementación
- Se añade un único párrafo después de la introducción de «VI. Aspectos y funcionalidades» y antes de las imágenes fuente.
- El texto ordena revisar las funciones disponibles y comunicar/registrar anomalías en la OT, sin introducir diagnóstico o reparación.
- Las dos imágenes se conservan sin cambios. Comparación, Code Review y QA pendientes.
