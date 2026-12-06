# Auditoría MAN-PARIDAD-PARTE-VII-001 — periféricos y requisitos de instalación

Fecha: 2026-12-06  
Fuente: `Manual Borrador_parte VII.docx`; contraste con M2 y M4.

## Candidatos revisados y cobertura existente

| Tema de la fuente | Ubicación actual | Decisión |
|---|---|---|
| Micrófono discreto, protegido y firmemente sujeto; evitar vibración y revelar ubicación (bloques 5, 9 y 14) | M2 §2.3.3: ubicación/fijación, autorización y confidencialidad | Cubierto por equivalencia; no duplicar. |
| Conexión de señales de audio (bloques 23 y 26) | M2 §2.3.4: referencia de pines 9/10 para GV300W/GV310LAU, condicionada a confirmación de modelo/revisión | Cubierto con cautela específica; no convertir pinout en universal. |
| Fijación del parlante a estructura firme, evitar paneles móviles, vibraciones y obstrucción de diagnóstico (bloques 30–33) | M2 §2.3.4: ubicación detrás del tablero, fijación estructural, evitar piezas móviles y preservar acceso de mantenimiento | Cubierto por equivalencia. |
| Buzzer y activación por salida programable (bloques 35–38) | M2 §2.3.5: compatibilidad, referencia de fuente pin 7/cable café, confirmación obligatoria en ficha oficial | Cubierto por equivalencia y validación por modelo. |
| Sensor de temperatura y monitoreo de carga (bloques 40–41) | M2 §2.3.6: compatibilidad sensor/interfaz/unidad, configuración y documentación | Cubierto por equivalencia. |
| Requisitos de calidad, conexiones firmes/aisladas y no interferir con sistemas originales (bloques 50, 54, 58, 64 y 69) | M4: selección de conductores, protección de empalmes, circuitos sensibles y advertencias de seguridad | Cobertura general; los criterios puntuales restantes continúan en triage. |

## Discrepancia pendiente — empalme tipo «cola de rata»

El bloque 4 de la fuente permite utilizar un empalme tipo «cola de rata» cuando no sea posible soldar. M4 actualmente prioriza empalmes mecánicos automotrices, terminales remachables y uniones tipo Western Union; no presenta la «cola de rata» como alternativa recomendada. No se migra esta indicación de forma automática porque puede entrar en conflicto con el estándar de resistencia a vibración y sujeción mecánica del arnés. Requiere validación técnica antes de decidir si se incorpora con límites o se excluye.

## Alcance y límites

- Este cotejo resuelve únicamente los grupos enumerados; no cierra los 231 candidatos automáticos clasificados como `POSIBLE_OMISION` para Parte VII.
- Los candidatos automáticos incluyen títulos, resúmenes, fragmentos repetidos y paráfrasis; cada uno requiere lectura contextual antes de considerarse omisión.
- No se ha iniciado la auditoría visual/editorial global, conforme al orden de trabajo acordado.
