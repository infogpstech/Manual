# Auditoría MAN-PARIDAD-PARTE-VI-001 — criterios de viabilidad del bloqueo remoto

Fecha: 2026-12-06  
Fuente: `Manual Borrador_parte VI.docx`, bloques 8–20 del inventario de paridad.

## Omisión confirmada e integración

M4 no contenía un criterio explícito para separar la viabilidad del servicio de ubicación GPS de la viabilidad de aplicar un bloqueo remoto. Se integró una subsección nueva, «Evaluación de viabilidad del bloqueo remoto», que conserva los criterios de la fuente:

- evaluar arquitectura eléctrica/electrónica, encendido, alimentación, método de inmovilización y documentación específica;
- no improvisar cuando no exista un método comprobado;
- no aplicar bloqueo en sistemas auxiliares de vehículos eléctricos por encima de 36 V ni intervenir alta tensión o propulsión;
- permitir evaluar solo ubicación GPS cuando exista una alimentación auxiliar compatible de 12 a 36 V y pueda obtenerse sin afectar sistemas críticos;
- limitar a ubicación los vehículos de arquitectura avanzada sin método de bloqueo validado;
- detener cortes o derivaciones cuando no haya diagramas o antecedentes fiables.

## Ajuste editorial de seguridad

La fuente menciona conectar directamente a batería como ejemplo para vehículos de alta gama. La versión migrada evita convertirlo en instrucción universal: exige una alimentación autorizada, compatible y protegida, conforme a la documentación del vehículo y del dispositivo. También evita presentar marcas comerciales como una categoría técnica cerrada.

## Verificación

- La sección se inserta antes del apartado de identificación de cables especiales y circuitos sensibles.
- No se agregan pinouts, puntos de conexión ni instrucciones específicas de modelos.
- Pendiente: HTML5, Pages y revisión Beta responsive.


## Cierre de triage restante — 2026-12-06

Se revisaron los grupos restantes de Parte VI contra los módulos vigentes:

| Contenido fuente | Cobertura / decisión |
|---|---|
| Señal IGN independiente del circuito interrumpido (párrs. 148–160) | M7 ya exige que la entrada IGN del GPS sea independiente del tramo interrumpido y no se tome del lado que queda abierto. Cubierto. |
| Señales de apertura, polaridad negativa/positiva/resistiva y comportamiento en estados apagado/encendido (párrs. 174–231) | M7 §7.2.2 contempla polaridades y sistemas resistivos/multiplexados, verificación de doble estado, salida UNLOCK documentada y riesgos de unir líneas. Cubierto. |
| Sensor de puerta/pestillo para simular cierre (párrs. 120, 182–184) | No migrar el método de desmontar/desconectar sensores o forzar el pestillo con herramientas. M7 contiene una advertencia expresa de no desconectar sensores ni forzar el mecanismo; usar modo de servicio OEM o detenerse. |
| Prueba de señales con métodos invasivos o lámpara de prueba incandescente (párrs. 141, 196–198 y 244–262) | No trasladar como procedimiento genérico. M7 exige medición no invasiva, instrumentos adecuados y procedimientos OEM; evitar carga de prueba sobre circuitos electrónicos. |
| Antena externa y periféricos de audio (párrs. 237–286) | Cobertura correspondiente en M8/M2 y referencias de instalación/compatibilidad. No duplicar. |
| CDI–bobina de alta AC/pulsante (párrs. 3–5) | Migrado a M7 mediante `MAN-PARTE-VI-MOTO-CDI-AC-001`; se añadió advertencia de frecuencia variable con RPM y compatibilidad de interfaz. |

**Resultado:** no se identifican otras omisiones seguras y confirmadas en los grupos restantes revisados. El triage textual de Parte VI queda completado; la inspección de recursos gráficos y Beta visual continúa pendiente. No equivale a cierre global de las 14 fuentes.
