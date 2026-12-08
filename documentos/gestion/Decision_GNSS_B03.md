# Decisión técnica requerida — GNSS / M1

**Tarea:** MAN-CORR-B03  
**Hallazgos:** QA-VIS-004 y QA-VIS-049  
**Estado:** PENDIENTE DE APROBACIÓN

## Diferencia documentada

- PDF p.6 y DOCX Parte I p.7: usan «Triangulación» y mencionan latitud, longitud y altitud.
- Web M1 1.1.2: usa «Trilateración y cálculo de posición», explica el cálculo a partir de distancias/tiempo de llegada y añade constelaciones GNSS; no explicita altitud en la frase de coordenadas.

## Evaluación

El posicionamiento GNSS/GPS basado en distancias o pseudodistancias a varios satélites utiliza trilateración. «Triangulación» es el término de la fuente, pero no es el término geométrico más preciso para el método basado en distancias.

## Redacción recomendada

«Trilateración y cálculo de posición: el receptor GNSS estima su ubicación a partir de las distancias calculadas respecto de varios satélites. El resultado se expresa mediante coordenadas de latitud, longitud y altitud. La fuente original utiliza el término “triangulación”, aunque el término técnico preciso para el cálculo basado en distancias es “trilateración”.»

## Aprobación requerida

Confirmar si se autoriza publicar la redacción recomendada o indicar otra formulación.

**Hasta recibir aprobación:** no modificar modulos/modulo1.html ni cerrar QA-VIS-004/049.
