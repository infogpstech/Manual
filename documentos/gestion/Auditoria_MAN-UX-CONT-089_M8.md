# Auditoría de contenido — MAN-UX-CONT-089 / M8

## Alcance
Cotejo textual de las páginas fuente 109–115 de `documentos/fuentes/manual/manual.html` contra `modulos/modulo8.html`. No es auditoría visual ni incluye capturas, proporciones o pruebas responsive.

## Respaldo
- Rama: `redesign/manual-ux-2026-11-30`.
- HEAD previo: `ecbddc360c92a58f671f327a2a0ecea617f49fc8`.
- Fuente: `documentos/fuentes/manual/manual.html`, páginas 109–115 (unidad X, revisión por falla).

## Cobertura confirmada
M8 ya conserva el triage inicial, la diferenciación entre fallas del dispositivo/instalación/vehículo, pérdida de ubicación, reportes retrasados, sustitución preferente por unidad REC, atención de reclamos, no-arranque tras bloqueo, señal de ignición, botón de pánico, accesorios, diagnóstico externo y descarga de batería. No se duplicaron estos bloques.

## Omisiones confirmadas
1. La fuente p.112 describe como causa de no-arranque los terminales del relé flojos, incorrectos, corroídos o recalentados. M8 advertía de conexiones defectuosas, pero no conservaba este caso concreto.
2. La fuente p.113 incluye el circuito expuesto/corto a tierra por aislamiento dañado o contacto con el chasis, con posible activación de protecciones o apertura de fusible. M8 no desarrollaba este caso de forma explícita.

## Implementación
- Se añadieron dos subtítulos y párrafos breves dentro del apartado «El vehículo no arranca después de una prueba de bloqueo».
- Se describen síntomas/causas y criterios de suspensión/escalamiento; no se agregan instrucciones de reparación, pinouts, puentes ni pruebas invasivas.
- Se conserva el límite de actuación del técnico GPS y la derivación a personal autorizado.

## Exclusiones
- No se añadieron secuencias de desconexión/reconexión ni pruebas de arranque que contradigan las restricciones de seguridad del manual.
- No se importaron valores eléctricos ni umbrales.
- No se realizó auditoría visual ni QA responsive.

## Verificación
Revisión estática del bloque HTML y cotejo textual con páginas 112–113. No se ejecutó navegador; la presentación se revisará en la fase visual posterior.


## Complemento visual — MAN-M8-VISUAL-001 (2026-12-08)

- Las páginas fuente 109–115 se inspeccionaron visualmente. No hay diagramas o fotografías técnicas adicionales que trasladar.
- Se registraron tres triángulos amarillos de origen y un rectángulo azul vacío en página 115. Los tres bloques web se mantienen en rojo por la regla de riesgo eléctrico del proyecto; el rectángulo no aporta contenido interpretable.
- Se añadió auditoría visual responsive específica; resultado pendiente.
