# Auditoría MAN-ELECTRICAL-CONTENT-102 — lote 14, Parte III / selección de cables y terminales

- Fecha: 2026-12-05.
- Rama: `redesign/manual-ux-2026-11-30`; HEAD auditado: `7580d0af7f35c86013b177b25a753b4a42a254b3`.
- Fuente primaria: `documentos/fuentes/Manual Borrador_parte III.docx`, §2.5 «Elección de Cables y Terminales», líneas 135–141 del texto extraído en `fuentes-texto-trazabilidad`, run `47132772301`, artifact `15739955147`.
- Destino: `modulos/modulo4.html`, panel «4.1 Ensamble del Arnés Eléctrico».
- SHA M4 auditado: `8d7e203433fe7ce2d42fe3e2d50f6b3676fb2346`.

## Hallazgo confirmado

M4 describe la planificación, agrupación por función, terminales remachables, protección, tendido y compatibilidad del terminal con el calibre del conductor. Sin embargo, el bloque 4.1 no explicita el criterio general de seleccionar el calibre del cable según la corriente requerida por cada componente ni la necesidad de aislamiento adecuado. M5 explica cómo elegir la cavidad de pelacables/crimpeadora según el calibre, pero no cubre el criterio de dimensionamiento del conductor para la función eléctrica.

La fuente menciona además valores concretos (calibre 16 color café para relé/circuito de corte y calibre 22 para extensiones del arnés). No proporciona en ese bloque cálculo de corriente, longitud, caída de tensión, tipo de aislamiento, temperatura, protección ni variante de arnés que permitan validar esos valores como estándar universal.

## Dependencias y riesgos

- El calibre debe corresponder a la corriente de la carga, longitud del conductor, condiciones de instalación y especificaciones aplicables del dispositivo/vehículo.
- Generalizar calibre 16/22 o color café sin validar el equipo y el circuito podría producir una selección incorrecta o confundir un color de arnés con una función universal.
- M4 ya exige terminales compatibles con el calibre y M5 cubre el ajuste de la herramienta; no duplicar esas explicaciones.

## Decisión y alcance

Añadir en M4 4.1 un único párrafo con el criterio general de seleccionar el calibre según la corriente requerida y las especificaciones del dispositivo/vehículo, usar aislamiento adecuado y no sustituirlo por un conductor de menor capacidad. No migrar los valores 16/22 ni el color café hasta contar con validación técnica específica. No modificar pinouts, diagramas, empalmes, CSS, scripts ni otros módulos.

## Investigación y trazabilidad

- Evidencia primaria: DOCX Parte III §2.5 y su extracción textual del artefacto indicado.
- Evidencia del destino: M4 HEAD auditado; secciones 4.1 y 4.3.
- Investigación externa no requerida para el cambio genérico: no se publicarán calibres específicos ni se sustituirá la validación del fabricante por supuestos.

Estado: auditoría completada; implementación, backup, comparación, Code Review y QA pendientes.


## Implementación — lote 14 M4
- Backup exacto previo: blob `8d7e203433fe7ce2d42fe3e2d50f6b3676fb2346`, coincide con el SHA M4 auditado.
- Se añade un subtítulo y un párrafo en 4.1 con el criterio general de seleccionar el calibre según corriente requerida y especificaciones del dispositivo/vehículo, aislamiento adecuado y no sustitución por conductor de menor capacidad.
- No se incorporan los valores 16/22 ni el color café; quedan pendientes de validación técnica específica.
- Diff: dos líneas añadidas, cero eliminadas. Code Review y QA pendientes.


## Cierre de Code Review y QA — lote 14
- Code Review favorable: el subtítulo y párrafo están en el panel 4.1, antes de la distribución del cableado. No se modifican pinouts, colores, empalmes, terminales ni otros módulos; no hay IDs ni recursos nuevos.
- Comparación contra backup exacto M4 `8d7e203433fe7ce2d42fe3e2d50f6b3676fb2346`: dos líneas añadidas, cero eliminadas. El commit funcional `fc6331279df9ec38c256820d803b45f654e0e8df` solo modifica M4 en producción.
- HTML5 run `47483809354`: SUCCESS; 154 informativos, 0 errores y 0 warnings. JavaScript 3/3; CSS tinycss2 0 errores.
- Chromium run `47483809369`: SUCCESS; responsive 136/136 PASS, 0 incidencias; navegación/teclado 200/200 PASS; axe 26 escaneos, 0 violaciones y 0 críticas/serias, REVIEW por incomplete.
- Pages: no se ejecutó workflow de despliegue asociado a este commit. No se declara despliegue nuevo.
- **Resultado:** lote 14 COMPLETADO para implementación, comparación, Code Review y QA automatizado. Calibres 16/22 y color café continúan excluidos hasta validación técnica específica.
