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


## Triage adicional de bloques 522–808 — diagnóstico y descarga de batería (2026-12-06)

### Bloques 522–533 — periféricos
- M8 §8.1 contiene una tabla de primera verificación para accesorios que no responden; M2 §2.3 cubre instalación y compatibilidad de micrófono, parlante, buzzer, sensor y periféricos; M4 cubre calidad de conexiones, fijación y protección del arnés.
- La recomendación de rehacer una instalación completa cuando existan múltiples conexiones defectuosas se mantiene como criterio de intervención ya cubierto por las normas de calidad de M4; no se añade texto duplicado.
- Resultado: cobertura general equivalente; queda pendiente cotejo gráfico de los recursos de la fuente.

### Bloques 535–571 — reclamo de no arranque
- M8 §8.1 ya contempla confirmar la falla, revisar la instalación, aislar el GPS solo cuando el procedimiento autorizado lo permita, restaurar conexiones originales y escalar cuando el vehículo continúe sin arrancar.
- La revisión de fusibles y el diagnóstico de zumbido del relé, antes omitidos, se integraron en M7 mediante las tareas `MAN-PARTE-VII-NOSTART-FUSE-001` y `MAN-PARTE-VII-RELAY-CHATTER-001`.
- No se duplican las verificaciones de voltaje/terminales que ya están cubiertas por M7 y M8. Toda desconexión o restauración del GPS queda sujeta al procedimiento autorizado; no se recomienda desconectar la batería.

### Bloques 572–592 — señal IGN y botón de pánico
- M8 contiene una primera verificación para movimiento registrado con el vehículo apagado y remite a la revisión de la señal de ignición; M7 ya identifica la entrada IGN independiente y las verificaciones de estado.
- M2 y M4 cubren instalación, fijación y protección del botón de pánico y su cableado; M8 incluye comprobación de estado físico y recepción de señal con Monitoreo.
- No se generalizan las referencias concretas de unión de cable blanco/café/pin 85, porque dependen de la configuración del arnés y del dispositivo. La revisión detallada de esos casos específicos queda pendiente de cotejo por modelo.

### Bloques 593–808 — descarga de batería y consumo parasitario
- M8 §8.4.1–8.4.6 ya contiene la distinción entre batería interna del GPS y batería del vehículo, cálculo de consumo acumulado, revisión de instalación y líneas, comparación de consumo con GPS conectado/desconectado, medición segura, evaluación de batería, sistema de carga y causas externas.
- Los valores de ejemplo 0,58 mA, 180/35 mA y 20–50 mA aparecen como referencias orientativas, no como límites universales. M8 evita utilizar una diferencia fija de ±0,60 mA como criterio universal.
- La fuente menciona aislar la batería del vehículo durante 24–48 horas. M8 conserva esa posibilidad únicamente como prueba de banco autorizada y advierte que no debe aplicarse automáticamente en el vehículo, debido a los efectos posibles sobre módulos y memorias. Esto respeta la norma de no recomendar la desconexión de batería como paso general.
- La prueba temporal de alimentación por ignición verificada, coordinación con Monitoreo y restauración de funciones se integró en M8 §8.4.4 mediante `MAN-PARTE-VII-BATTERY-IGN-TRIAL-001`.
- Resultado: paridad textual de la mayor parte del grupo confirmada; las discrepancias específicas indicadas quedan registradas y no justifican duplicar contenido.

**Alcance:** este triage resuelve los grupos descritos, pero no cierra todos los 231 candidatos automáticos de Parte VII ni la paridad gráfica de las 14 fuentes.


## Triage textual Parte VII — lote prioritario 1 (bloques de menor similitud)

- Alcance: primeros 60 de los 231 candidatos `POSIBLE_OMISION` de Parte VII, ordenados por menor puntuación automática.
- Resultado: cobertura equivalente confirmada en M1–M9 para recepción/fotografías, instalación, periféricos, cierre de paneles, diagnóstico de no arranque, consumo parasitario, relay con zumbido, batería y coordinación con Monitoreo.
- El bloque 564 (solicitud vigente de bloqueo por usuario/tercero autorizado) quedó migrado a M8 §8.1.2 en `MAN-PDF-BLOCK-ACTIVE-LOCK-001`.
- Los bloques 464, 624, 703, 723, 756, 802 y 805 tienen cobertura en M8 §8.2/8.4; no duplicar métricas ni umbrales como valores universales.
- Los bloques 249, 236, 248, 250, 241, 184, 229 y 333 están cubiertos por M4/M5/M6, incluyendo reinstalación, cuidado de piezas, documentación y limpieza exterior.
- Los bloques 153, 149 y 150 se cubren mediante el procedimiento de puesta en marcha; no se copia una secuencia LED universal.
- Los bloques 32, 30 y 40 están cubiertos en M2 (parlante y sensor de temperatura).
- Los bloques 568 y 513 están cubiertos por M8 (evaluación de relé con zumbido/vibración y cambios repetidos de estado).
- El bloque 9 (micrófono oculto a simple vista) queda **pendiente de revisión de privacidad/aviso**; no se migra como requisito de ocultamiento.
- Resultado del lote: **59 candidatos cubiertos o migrados; 1 retenido por privacidad**. No se detectó otra omisión segura nueva en este lote.

**Alcance:** el lote no cierra los 171 candidatos restantes de Parte VII.


## Triage textual Parte VII — lote prioritario 2 (candidatos 61–120)

- Alcance: candidatos 61–120 de 231, ordenados por menor puntuación automática.
- Resultado: los 60 bloques tienen cobertura equivalente en M1–M9 o corresponden a encabezados/acciones ya integradas; no se confirma una nueva omisión segura.
- Cableado: los calibres 16 AWG para el tramo de relé y 22 AWG para extensiones de señal, además de la conservación del código de colores, están cubiertos en M4.
- Alimentación y batería: no desconectar batería como paso general, verificar puntos de alimentación y esperar reposo del vehículo están cubiertos en M4/M8.
- Señales y periféricos: antena, parlante, botón de pánico, señales de ignición/bloqueo y funciones de inmovilización están cubiertos en M2/M7.
- Arranque y diagnóstico: indicadores condicionados por modelo, pruebas posteriores, consumo parasitario, activación de relé y fallas de arranque están cubiertos en M4/M8.
- El bloque de ocultamiento del micrófono del lote 1 sigue retenido por privacidad/aviso.
- Resultado acumulado: **120/231 revisados; 119 cubiertos o migrados y 1 retenido por privacidad**. Quedan 111 candidatos para triage.



## Triage textual Parte VII — lote prioritario 3 (candidatos 121–180)

- Alcance: candidatos 121–180 de 231.
- Resultado: 60/60 tienen cobertura equivalente en M1–M12; no se confirma una nueva omisión segura.
- Diagnóstico de ubicación, pérdida de cobertura, retrasos y antena externa: cubierto en M2/M8.
- Seguridad de conexiones, calibre, aislamiento, recorrido del arnés, empalmes y relés discretos: cubierto en M4/M5/M7.
- Comprobación de batería: umbrales orientativos, sistema de carga, consumo, períodos de estacionamiento y trayectos cortos cubiertos en M8; las lecturas se presentan como orientativas y no como diagnóstico único.
- Formularios Tracklink/ControlCar, comunicación con Monitoreo, recepción de fotografías y verificación funcional: cubierto en M3/M4/M12.
- Retiro de dispositivos, restauración de circuitos y evaluación de unidad REC/soporte: cubierto en M6/M8/M9.
- Resultado acumulado: **180/231 revisados; 179 cubiertos o migrados y 1 retenido por privacidad**. Quedan 51 candidatos para triage.



## Triage textual Parte VII — cierre de los 231 candidatos

- Lote 1: 60 revisados; 59 cubiertos/migrados y 1 retenido por privacidad.
- Lote 2: 60 revisados; 60 cubiertos.
- Lote 3: 60 revisados; 60 cubiertos.
- Lote 4: 51 revisados; 51 cubiertos.
- Total: **231/231 revisados; 230 cubiertos/migrados o clasificados como no universal/modelo-específico; 1 retenido por privacidad/aviso**.
- El bloque de micrófono oculto no se incorpora como instrucción de ocultamiento. La ubicación del micrófono se mantiene sujeta a autorización del servicio y requisitos de privacidad aplicables.
- No se identificó otra omisión textual segura durante el triage.

**Estado:** triage textual Parte VII completado; pendiente únicamente la resolución de privacidad del bloque señalado.
