# Matriz de trazabilidad — M1, apartado 1.2 Fundamentos de Electrónica Vehicular

- **Fecha:** 2026-12-07.
- **Hallazgos:** QA-VIS-023, 024, 026, 040, 050, 054.
- **Fuente de extracción:** run 47842603679 / artifact 16070121595, SHA-256 981d64e6e6563f7000d72b20e6aaaacf7a8d24d6bb768cf3ed4120ec327ffc19.
- **Fuentes verificadas:** PDF SHA 2fb4f9e24421a53108803d5e1a4c140c560a8def; DOCX I 49f85292df0ae2eabe6e7ec538f9025ef462ce84; II ca4b40a7f713224b93b77fc8923445afa6a94cf0; III 3d1e74284d2afffedefe45fd91a540a8b7f69047; IV 8cd3a2a4a845585b8d93b209df58bc72fbb9642e; V 74d3f58116a5b4f46ab42037edec2c91a651e80c; VI 804fab4a4f43d580b198a750d0370ade2522cfed; VII a1804cb21d53d25f32bb5affb9dc0c79935a5c12.

## Clasificación

| Subsección | Correspondencia en fuentes | Afirmaciones sin correspondencia directa localizada | Estado / acción |
|---|---|---|---|
| 1.2.1 Magnitudes eléctricas | PDF p.7 enumera voltaje, corriente y resistencia. Parte III ¶54, ¶59–62 respalda identificación 12/24 V, vehículos ligeros/pesados y baterías en serie/paralelo. | Ley de Ohm V=I×R; potencia P=V×I; explicación de caída de tensión por mala tierra en este contexto. | **Parcial.** 12/24 V respaldado, pero redactar como general y exigir identificación real. Fórmulas y explicación ampliada requieren aprobación/fuente. |
| 1.2.2 Señales críticas | PDF p.7 enumera B+, ACC e ignición. Parte VI ¶108–116 respalda alimentación constante; ¶147–170 respalda identificación de ignición y distingue ACC en ¶158. | Clasificación general de señales analógicas 0–12 V y digitales 0/1; PWM «no usar para reporte de ignición»; regla «Use siempre Add-a-Fuse»; tipos Micro2/Mini/JCASE no localizados. | **Parcial / bloqueador crítico.** Mantener B+/ACC/IGN con matices de fuente. No publicar la regla Add-a-Fuse como universal ni la prohibición PWM/rango 0–12 V sin aprobación técnica. |
| 1.2.3 Sistema eléctrico | Fuentes distribuidas describen alimentación, conexiones, circuitos y retornos en distintos procedimientos. | Descripción completa del recorrido de corriente, sentido convencional y movimiento de electrones. No se localizó correspondencia directa en las siete fuentes. | **Ampliación sin fuente directa.** Requiere aprobación como material didáctico complementario; no presentarla como contenido fuente. |
| 1.2.4 Batería | Parte III ¶58–62 describe sistemas y conexiones serie/paralelo. Parte VII ¶1222–1230 trata estado, capacidad, pruebas y condición de batería. | Almacenamiento químico, corriente elevada de arranque y estabilización de tensión no localizados de forma directa en esas secciones. | **Parcial.** Mantener configuración y comprobación con fuente; validar/atribuir la explicación general añadida. |
| 1.2.5 Alternador | Parte VII ¶1266–1291 desarrolla diagnóstico de carga, alternador, regulador, correa, conexiones, terminales y estrategias de carga inteligente. | Conversión mecánica-eléctrica y rectificación no aparecen en el texto localizado; la cobertura del PDF consolidado difiere. | **Parcial con fuente DOCX VII.** Resolver prevalencia PDF/DOCX mediante B05 antes de armonizar. |
| 1.2.6 Fusibles y fusileras | Parte III ¶217 menciona fusilera de cabina y circuitos. Parte VII ¶797–840 cubre ubicación, identificación, comprobación, sustitución por mismo tipo/amperaje y no puentear. | Algunas descripciones generales de distribución y ubicación exacta pueden exceder la correspondencia literal. | **Respaldado en lo esencial.** Mantener referencias al manual/diagrama y no ampliar valores ni procedimientos. |
| 1.2.7 Relés | Parte III ¶106–107 trata selección de relé según voltaje; ¶246–251 describe terminales y configuración de corte. | Explicación general de bobina electromagnética y conmutación de contactos no localizada de forma literal. | **Parcial.** La función de instalación está respaldada; la explicación didáctica interna requiere atribución/aprobación. |
| 1.2.8 Masa o retorno | Parte VII ¶159–163 exige punto metálico adecuado, metal limpio, firmeza y evitar puntos dudosos. | Explicación física completa del recorrido de retorno no está desarrollada literalmente. | **Respaldado en criterio de conexión.** Mantener la advertencia de verificar punto y continuidad; la teoría adicional requiere aprobación. |
| 1.2.9 Alimentación y señales | PDF p.7 menciona B+, ACC e ignición. Parte VI ¶108–116 trata BAT+ constante; ¶147–170 trata ignición, pruebas y ubicación. | Descripción general de todas las señales como positivas, negativas, analógicas, digitales o pulsadas no se localizó en ese alcance. | **Parcial.** Mantener BAT+/IGN y ACC con sus condiciones; evitar generalizaciones o inferencias por colores. |
| 1.2.10 Ubicación de componentes | Parte III ¶217, Parte VI ¶126–137 y ¶162–170 y Parte VII ¶159–163/¶1266–1291 contienen referencias a fusileras, batería, arneses, masa y sistema de carga. | Ubicaciones exactas de alternador, relés y módulos electrónicos no se localizaron para todos los modelos; la tabla no debe interpretarse como universal. | **Parcial.** Mantener carácter orientativo y advertencia; toda ubicación específica necesita fuente por marca/modelo/año. |

## Avisos de riesgo

### 1.2.2 — «REGLA DE FUSIBLES»
El aviso afirma: «Micro2, Mini y JCASE son estándares modernos. Use siempre Add-a-Fuse». La búsqueda completa en PDF y DOCX I–VII no localizó Add-a-Fuse, Micro2, Mini ni JCASE. «Siempre» es una regla universal sin respaldo y no considera la capacidad, disposición, orientación, protección ni especificaciones del circuito. **No debe tratarse como instrucción aprobada.** Requiere decisión técnica específica antes de conservar, corregir o retirar.

### 1.2.10 — ubicación orientativa
El aviso declara que las ubicaciones no son universales y ordena confirmar el diagrama del vehículo antes de intervenir. Es una precaución coherente con las fuentes, que condicionan la ubicación al fabricante/modelo; mantenerla como advertencia.

## Inventario estructural aclarado
- El panel 1.2 contiene diez subsecciones, **una tabla** (ubicación de componentes) y dos avisos.
- La segunda tabla de M1 es el glosario 1.4, fuera del panel 1.2.
- Los dos avisos usan warning_icon.png y warning_icon1.png; su escala/semántica visual se controla por MAN-CORR-A05.

## Decisiones pendientes
1. Aprobar el apartado 1.2 como síntesis didáctica complementaria o decidir qué contenidos deben residir únicamente en sus módulos canónicos.
2. Aprobar o corregir las fórmulas, la clasificación analógica/digital, PWM y la regla Add-a-Fuse.
3. Aprobar las explicaciones ampliadas de batería, alternador y relés.
4. Determinar la prevalencia de DOCX Parte VII frente al PDF consolidado para alternador (MAN-CORR-B05).

**Estado:** matriz completada; no se modifica el contenido 1.2 hasta que las afirmaciones no respaldadas reciban aprobación.
