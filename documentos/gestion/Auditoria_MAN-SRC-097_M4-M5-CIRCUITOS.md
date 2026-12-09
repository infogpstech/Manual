# Auditoría de contenido — MAN-SRC-097 / criterios de tierra, empalmes y seguridad

## Alcance
Cotejo de los requisitos generales de Parte VII §7.1 y §7.3–7.5 con M4/M5 vigentes. Actividad textual y de seguridad; no incluye auditoría visual.

## Hallazgos
1. M4 ya seleccionaba fuente según consumo combinado de GPS y accesorios, pero los criterios de contacto a tierra estaban incompletos: no explicitaban superficie conductora limpia, descarte de pintura/óxido/grasas/aislantes, punto aprobado y ausencia de tensión mecánica.
2. M4 ya pedía aislamiento de empalmes, pero no indicaba de forma expresa aislar cada unión por separado y evitar filamentos expuestos o contacto accidental entre conductores/chasis.
3. M5 ya advertía sobre CAN/LIN, airbags y pruebas con lámpara incandescente, pero no reunía criterios claros de suspensión ante falta de diagrama, señal desconocida o acceso a alta tensión.

## Implementación
- M4: criterios de punto de tierra, superficie conductora, firmeza, vibración y tensión mecánica.
- M4: aislamiento individual de empalmes, ausencia de filamentos expuestos y prevención de contacto accidental.
- M5: criterios de suspensión y derivación para señales desconocidas, documentación insuficiente, sistemas de seguridad/redes y vehículos híbridos/eléctricos.

## Límites
No se añadieron puntos de tierra concretos, valores eléctricos, pinouts, secuencias de medición ni instrucciones de intervención en alta tensión.

## Verificación
Revisión estática de los bloques M4 y M5. Sin navegador ni QA visual.


## MAN-M5-SRC-003 — verificación tras restauración (2026-12-09)

- Los criterios de suspensión previamente aprobados se recuperaron en M5 §5.3 como advertencia roja: señal desconocida/multiplexada, falta de diagrama o documentación, método no autorizado, sistemas críticos/redes y acceso a alta tensión en híbridos/eléctricos.
- Se mantiene la prohibición de pruebas exploratorias y la derivación a personal autorizado. No se añadieron valores, pinouts ni procedimientos OEM universales.
- QA visual y verificación de presencia de términos se registran en `MAN-M5-CLOSE-001`.


## MAN-M5-CLOSE-002 — alcance actualizado tras migración de herramientas (2026-12-09)

- El uso y precauciones detalladas de multímetro y probador de línea están en M1 §1.4. M5 mantiene solo el resumen de suspensión de intervención como advertencia de seguridad, evitando duplicar el procedimiento de instrumentos.
- La matriz de trazabilidad refleja ahora M1 §1.4 para herramientas y M7 para selección de relé por tensión 12/24 V.


## Cierre de aplicación en M5 — 2026-12-09

- Los criterios de suspensión aprobados en MAN-SRC-097 se mantienen en M5 §5.3 como advertencia roja resumida: conductor/señal no identificados, documentación insuficiente, método no autorizado, posible afectación de airbags/CAN/LIN/módulos y acceso a alta tensión en híbridos/eléctricos.
- El detalle de uso del multímetro y probador de línea se ubica en M1 §1.4 tras la migración del catálogo de herramientas. M5 conserva solo el resumen de seguridad para no duplicar el procedimiento.
- QA focalizado M5 run 48349571762 PASS en siete viewports.
