# Auditoría y decisión pendiente — MAN-CORR-B03: terminología GNSS M1

- **Fecha:** 2026-12-07.
- **Hallazgos:** QA-VIS-004 y QA-VIS-049.
- **Fuente:** PDF consolidado p.6; DOCX Parte I p.7, párrafo 122.
- **Web:** modulos/modulo1.html, línea 48.

## Evidencia
- PDF/DOCX usan «Triangulación» y mencionan latitud, longitud y altitud.
- Web usa «Trilateración y cálculo de posición», añade explicación basada en el tiempo de llegada de señales y distancias a satélites, y añade un bloque de constelaciones GNSS.
- La web no explicita altitud en la frase de coordenadas.

## Evaluación técnica
Para el cálculo de posición GNSS/GPS a partir de distancias o pseudodistancias a varios satélites, el término geométrico preciso es «trilateración». La triangulación se basa en ángulos y no describe con igual precisión el método de posicionamiento satelital por distancias. La fuente conserva un término extendido en materiales introductorios, pero técnicamente impreciso.

## Propuesta de redacción
«Trilateración y cálculo de posición: el receptor GNSS estima su ubicación a partir de las distancias calculadas respecto de varios satélites. El resultado se expresa mediante coordenadas de latitud, longitud y altitud. La fuente original utiliza el término “triangulación”, aunque el término técnico preciso para el cálculo basado en distancias es “trilateración”.»

## Decisión requerida
El responsable técnico debe aprobar:
- conservar «Trilateración» como término técnico y mencionar «triangulación» como término de la fuente; o
- usar otra formulación que preserve la fuente y la precisión técnica.

## Estado
BLOQUEADA. No se modifica el HTML ni se marca QA-VIS-004 como cerrado hasta recibir decisión expresa. La siguiente tarea ejecutable es MAN-CORR-B04.
