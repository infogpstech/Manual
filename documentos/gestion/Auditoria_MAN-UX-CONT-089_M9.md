# Auditoría de contenido — MAN-UX-CONT-089 / M9

## Alcance
Cotejo textual de la sección 6.5.6 del documento fuente `documentos/fuentes/manual/manual.html`, páginas fuente 75–76, contra `modulos/modulo9.html`. Esta actividad no es auditoría visual: no se evaluaron capturas, proporciones, alineación ni presentación responsive.

## Respaldo
- Rama: `redesign/manual-ux-2026-11-30`.
- HEAD previo: `ffae73cc9effdd42be8922ee5b036f84e73aa2fc`.
- Blob previo de M9: `7f52b43672d498732fcb455256e4c277bb566302`.
- Fuente: `documentos/fuentes/manual/manual.html`, sección 6.5.6, páginas 75–76.

## Hallazgos de cobertura
1. La sección web ya distinguía ubicación GPS y bloqueo, advertía sobre sistemas HV, contemplaba vehículos especiales y listaba modelos con restricción. Sin embargo, no conservaba el umbral fuente de 36 V para restringir el bloqueo en sistemas de accesorios de mayor tensión.
2. No se había trasladado la condición fuente para evaluar ubicación GPS con un circuito de accesorios compatible de 12 a 36 V, manteniendo alimentación, tierra e ignición fuera de sistemas críticos.
3. Faltaba precisar que en arquitecturas de encendido avanzado no se debe asumir que una línea aparentemente relacionada con ignición sea un punto válido de bloqueo.
4. La referencia a vehículos de alta gama era demasiado general y no conservaba la explicación fuente sobre arquitecturas integradas y detección/registro de modificaciones. Se mantuvo la cautela sin convertir ejemplos de marcas en restricciones universales.

## Implementación
- Se ampliaron los criterios de vehículos eléctricos, alta gama y encendido avanzado dentro de 9.1.
- Se incorporó el criterio de circuito de accesorios 12–36 V para evaluar únicamente ubicación/monitoreo, sujeto a compatibilidad de la unidad y procedimiento específico.
- Se aclaró que tensión nominal dentro del intervalo no demuestra compatibilidad y que una conexión directa a batería no es una solución genérica.
- Se preservó la advertencia de no intervenir alto voltaje/propulsión ni aplicar bloqueos sin método validado.

## Exclusiones
- No se añadieron pinouts, puntos de conexión, secuencias de corte ni procedimientos OEM no presentes en la fuente.
- No se ampliaron los casos reales de 9.2: el texto fuente consultado no aporta el desarrollo de un caso de parabrisas térmico.
- No se realizaron cambios visuales ni se ejecutó auditoría visual.

## Verificación
Revisión estática del bloque modificado y comparación textual con las páginas 75–76. No se ejecutó navegador ni prueba responsive; quedan para la etapa visual posterior.


## Complemento visual — MAN-M9-VISUAL-001 (2026-12-08)

- Las páginas fuente 075–076 se inspeccionaron visualmente; ambas están en blanco y no contienen figuras técnicas.
- M9 mantiene tres advertencias rojas por riesgo de daño eléctrico/equipo. Se añadió QA Chromium focalizado para verificar su visibilidad y proporción.
