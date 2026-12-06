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


## Adenda de migración — brechas confirmadas en periféricos M2 (2026-12-06)

Se cotejaron directamente los párrafos de Parte VII con M2 §2.3.3–2.3.6. Se confirmaron e integraron omisiones puntuales; las categorías de paridad automática no se tomaron como prueba suficiente.

| Tarea | Información migrada | Estado |
|---|---|---|
| MAN-M2-MIC-001 | Preparación previa del micrófono unido al arnés; aislamiento individual. Soldadura/«cola de rata» conservadas como referencias condicionadas, no universales. | Integrada; validación visual/técnica pendiente |
| MAN-M2-SPK-001 | Fijación al bastidor o soporte metálico fijo del tablero; exclusión de paneles plásticos móviles/desmontables. | Integrada; validación visual pendiente |
| MAN-M2-BUZ-001 | Ejemplo de alerta audible al superar velocidad máxima previamente configurada, sujeto a disponibilidad/habilitación. | Integrada; validación visual pendiente |
| MAN-M2-TEMP-001 | Registro en tiempo real y detección de variaciones que puedan afectar la conservación de la carga. | Integrada; validación visual pendiente |
| MAN-M2-SPK-ISO-001 | Verificación conductor-pin y aislamiento individual para evitar contactos entre circuitos/falsos contactos. | Integrada; validación visual pendiente |
| MAN-M2-FUEL-001 | Referencia condicionada GV300W/GV310LAU, uso poco frecuente y ausencia de procedimiento único por variación de sensor/módulo. | Integrada; validación visual pendiente |
| MAN-M2-SPK-PRE-001 | Preparación previa de conductores de señal del parlante para trabajos fuera del taller, con método aprobado. | Integrada; validación visual pendiente |

Cada cambio productivo cuenta con respaldo exacto, auditoría, plan, registro de tarea, changelog y checkpoint en el commit correspondiente. Los Code Reviews fueron focalizados y estáticos; no se declara QA de navegador, prueba física ni Beta.

### Pendientes que siguen abiertos
- Resolver técnicamente la discrepancia de empalme «cola de rata» frente al estándar mecánico automotriz de M4; no se recomienda como método universal.
- Continuar triage de los 231 candidatos automáticos de Parte VII, verificando cada uno contra su contexto y evitando duplicar contenido ya cubierto.
- Completar la matriz de trazabilidad textual de las 14 fuentes. Esta adenda no cierra la migración integral.
- Mantener pospuesta la auditoría editorial/visual global hasta terminar la migración textual y gráfica de las fuentes.


## Resolución de la discrepancia «cola de rata» — 2026-12-06

**Decisión: NO MIGRAR como alternativa general.** La fuente la presenta como sustituto de soldadura, pero no establece un método verificable de alivio de tensión, resistencia a vibración ni retención mecánica para el entorno automotriz. M4 ya establece un estándar más controlado mediante terminales/remachado y empalmes mecánicos, con aislamiento y sujeción. No se recomienda una unión basada únicamente en torsión de conductores dentro de un arnés expuesto a vibración. La unión solo podría considerarse en un procedimiento específico aprobado que defina terminal, retención mecánica, protección y condiciones de uso; la fuente no aporta esa validación.

## Triage adicional de Parte VII
- Sensor de nivel de combustible: M2 limita correctamente la instalación a los modelos compatibles y remite a documentación específica del sensor/módulo; no inventar un procedimiento único.
- Lista de pruebas finales y requisitos de instalación: cobertura general en M4, M7 y M8; verificar recursos gráficos y checklist durante la fase de paridad visual.
- Pruebas con lámpara incandescente: no convertirlas en procedimiento universal sobre líneas electrónicas; priorizar los métodos de medición y límites de M5/M7.
- Cortes sobre BCM: no migrar como método genérico; requiere procedimiento OEM y evaluación específica por su interacción con múltiples sistemas.

**Resultado:** la discrepancia de «cola de rata» queda resuelta por exclusión técnica. El triage de periféricos enumerado en esta auditoría queda documentado; no cierra los 231 candidatos automáticos de Parte VII ni la paridad gráfica.
