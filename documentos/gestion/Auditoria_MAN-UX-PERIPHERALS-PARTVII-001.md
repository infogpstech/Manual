# Auditoría de cobertura — periféricos adicionales de Parte VII

- Fecha: 2026-12-04.
- Rama: `redesign/manual-ux-2026-11-30`; HEAD: `6dac0b4bc020c3897b041b40ebd79cd5d104e340`.
- Fuentes: `Manual Borrador_parte VI.docx` y `Manual Borrador_parte VII.docx`, extracción de texto y contexto DOCX del run 47254852055.
- Alcance: secciones VI 6.5.6–6.10 y VII 7.1–7.2, con cotejo contra M3–M10.

## Cobertura ya presente

| Fuente | Módulo actual | Resultado |
|---|---|---|
| VI 6.5.6, vehículos no aptos para bloqueo | M9, casos especiales | PASS; incluye Chevrolet, Ford, Mazda, Chery y Deepal, con evaluación por año/versión |
| VI 6.6, terminales tipo unión | M4 §4.3 y M5, herramientas | PASS; terminales, crimpeado, protección |
| VI 6.7, alimentación permanente | M4, selección de fuente/voltaje y verificación | PASS general; no se debe convertir en una ubicación universal |
| VI 6.8, señal de ignición | M4 y M7 | PASS general con identificación y restricciones |
| VI 6.9, apertura de seguros | M7 §7.2.2 | PASS; verificación de estados y restricciones |
| VI 6.10, micrófono/antena | M4 (mención del micrófono en ensamble), M3/M4 (antena) | PARCIAL; falta resumen del servicio de micrófono y consentimiento |
| VII 7.2, normas de seguridad/cableado | M3–M5, M6, M8 y M9 | Distribuido; no requiere duplicar un capítulo completo |
| VII 8, pruebas/documentación/monitoreo | M3 y M4 §4.4.1–4.4.6; diagnóstico M8 | Cobertura general presente |
| VII VIII, desinstalación | M6 | PASS |
| VII IX, reactivación | M6 | PASS |
| VII X, revisión por fallas | M8 | PASS |

## Brecha confirmada: periféricos adicionales

La sección VII 7.1 (párrafos 43–133) incluye cinco periféricos. El HTML actual no contiene un resumen de instalación/compatibilidad para cuatro de ellos; M8 solo los menciona como categorías de diagnóstico:

1. **Micrófono:** M4 solo lo menciona como componente del arnés; falta registrar que es un servicio adicional sujeto a solicitud del cliente/contrato y a confidencialidad. M8 solo lo trata como posible falla.
2. **Parlante:** no hay sección de instalación en M4; M8 solo lo menciona en diagnóstico. La fuente limita compatibilidad a GV300W/GV310LAU y aporta pin 9/10, pero no se transferirán esos pines sin validar la variante exacta de arnés y documentación OEM.
3. **Buzzer:** no hay sección de instalación en M4; M8 solo lo menciona en diagnóstico. La fuente indica salida programable y pin 7/cable café, pero no se publicará como asignación universal.
4. **Sensor de temperatura:** no hay mención específica en módulos; la fuente indica que requiere módulo adicional y configuración.
5. **Sensor de nivel de combustible:** no hay mención específica en módulos; la fuente indica compatibilidad para GV300W/GV310LAU, con variación de sensor, conexión y calibración.

## Límites de privacidad y seguridad

- La fuente describe que el micrófono debe quedar oculto y que no se divulgue su ubicación. No se trasladarán instrucciones de ocultamiento o instalación encubierta. El resumen debe limitarse a servicio solicitado expresamente, contrato, compatibilidad, confidencialidad y pruebas autorizadas.
- No se incorporarán pines, colores ni pasos de conexión del parlante/buzzer hasta validar variante exacta, firmware y diagrama del fabricante. La fuente original no demuestra que una asignación sea universal.
- Para sensores de temperatura/combustible, no se publicará un esquema genérico; se indicará la necesidad de módulo/documentación específicos.
- No se modifica la sección M7 de bloqueo ni el contenido de otros módulos dentro de esta tarea.

## Decisión

Crear en M4 una sección breve de periféricos adicionales con alcance, compatibilidad, consentimiento/contrato y criterios de verificación, sin pinouts ni instrucciones de ubicación encubierta. Los detalles técnicos de conexión quedan como dependencia OEM. M8 conserva el diagnóstico general de estos accesorios.

## Baseline QA
- Run 47329906264: navegación/teclado 150/150 PASS; responsive 71/71 PASS en 360, 390, 768 y 1366; axe 0 violaciones (incomplete externo en iframes).
- Pages run 47329904698 SUCCESS.
