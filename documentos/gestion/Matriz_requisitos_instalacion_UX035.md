# Matriz de cobertura — requisitos generales de instalación GPS (UX035)

**Tarea:** MAN-SRC-097  
**Fuente:** Manual Borrador_parte VII.docx, sección 7, 8.8 y 8.9.  
**Rama:** redesign/manual-ux-2026-11-30  
**Commit de auditoría inicial:** 31ae406c6ed998fd0256cf00f55254d7872b8a3f  
**Estado:** matriz documental completada; implementación parcial. Checklist fuente 8.8 incorporado en M4 el 2026-12-08; permanecen brechas técnicas/OEM y de cobertura de antenas/periféricos.

## Criterio de lectura
- **Parcial:** existe contenido relacionado, pero no cubre todos los requisitos o está disperso.
- **Insuficiente:** solo hay una mención aislada o falta la explicación operativa necesaria.
- **Presente con reserva:** existe contenido específico, pero depende de revisión técnica/OEM antes de ampliarse.
- La presencia de una palabra clave no se considera cobertura suficiente.

## Matriz fuente → módulos web
| N.º / requisito Parte VII §7 | Módulos y secciones web actuales | Cobertura | Brecha / observación | Ubicación editorial recomendada |
|---|---|---|---|---|
| 1. Seguridad del vehículo | M5: «Medidas de Seguridad Personal y Vehicular», «Prevención de Accidentes»; M2: «Electrónica Automotriz Moderna: Redes CAN/LIN»; M9: «Casos Especiales: Híbridos y Start-Stop» | Parcial | Hay precauciones específicas, pero no una regla de factibilidad/alto para los 13 requisitos, ni una cobertura integral de sistemas críticos y condiciones de no intervención. | Mantener fundamentos y prohibiciones en M5; ampliar casos de arquitectura especial solo con fuentes OEM en M9/M10. No crear otro checklist de seguridad. |
| 2. Identificación correcta de circuitos | M5: «Probador de línea» y prevención; M7: «Identificación Avanzada de Conductores y Señales», 7.1 IGN, 7.2 START y 7.3 Push Start; M2: pinout por modelo | Parcial | Los temas existen, pero no se presenta un protocolo único de identificación/validación de cada línea en todos los estados del vehículo, ni una trazabilidad completa entre modelo y función. | Mantener procedimiento de identificación en M7 y seguridad de medición en M5; remitir a pinout validado del modelo en M2. |
| 3. Alimentación eléctrica | M1: magnitudes y señales críticas; M3: voltaje de operación en inspección; M4: ensamble/protocolo GV300; M7: identificación de alimentación e ignición | Parcial | El conocimiento está repartido; falta asegurar que el punto elegido no sea crítico y que soporte el consumo conjunto del GPS y accesorios como criterio explícito. | M1 para fundamentos; M7 para identificación; M4 para ensamble. Añadir solo criterio aprobado y evitar repetir pasos de prueba final. |
| 4. Conexión a tierra | M1: magnitudes eléctricas; M4: terminales de anillo y conexión a chasis; M7: referencias de tierra en circuitos de relé | Parcial | Hay explicación de terminales y puntos de conexión, pero no se confirma que estén cubiertos todos los criterios de metal limpio, ausencia de pintura/aislantes, firmeza y descarte de puntos dudosos. | Completar en M4 dentro de terminales/conexiones; conservar fundamentos eléctricos en M1. No replicar en checklist. |
| 5. Empalmes y conexiones | M4: «Técnicas de Empalme y Encintado», «Uso de Terminales Remachables»; M5: herramientas | Parcial | Cobertura temática fuerte, pero debe cotejarse que cada criterio de firmeza, aislamiento individual, filamentos expuestos, contacto accidental y tensión mecánica esté expresado sin contradicciones entre recomendaciones. | M4 como fuente única de técnica; revisar coherencia editorial y técnica antes de ampliar. |
| 6. Instalación y protección del cableado | M4: «Ensamble Básico del Arnés»; M5: prevención de cortocircuitos; M6: desmontaje, protección de superficies e higiene | Parcial — ampliada | M4 ya incorpora recorrido próximo al arnés original, sujeción contra vibración/roce, separación de calor/piezas móviles/bordes, prevención de aplastamiento, protección adicional y holgura. | Mantener el desarrollo en M4; M6 conserva desmontaje, protección física y limpieza. |
| 7. Instalación del dispositivo GPS | M2: modelos y conectores; M4: planificación y nueva subsección «Ubicación y fijación de la unidad GPS» | Parcial — ampliada | M4 ya incluye fijación firme, acceso a mantenimiento/diagnóstico, evitar agua/humedad/calor/golpes e interferencias, asegurar conectores y no forzar cables. La ubicación sigue sujeta a evaluación por vehículo. | Mantener criterios generales en M4; no publicar ubicaciones concretas sin revisión de seguridad/OEM. |
| 8. Antena GPS | M1: conceptos GNSS; M2 §2.3.2 antena externa; M8: diagnóstico «Sin GPS» | Parcial — actualizada | M2 ya incluye criterios generales de recepción, obstáculos metálicos, fijación y conservación del cable. La compatibilidad/obligatoriedad del accesorio, conector, longitud máxima y ubicación exacta dependen de ficha OEM por modelo/revisión; no asumir que la red móvil 2G define la necesidad de antena GNSS. | Mantener orientación general en M2/M8; completar modelos solo con ficha oficial del fabricante. |
| 9. Instalación de accesorios | M2: botón de pánico y mención general de micrófono/parlantes; M4: componentes del arnés y micrófono en lista | Parcial | No existe desarrollo integral de compatibilidad, identificación, fijación y pruebas por accesorio. Buzzer y sensores no están documentados; temperatura tiene texto fuente incompleto y combustible remite a manual específico. | M2 para compatibilidad/pinout validado; M4 para integración del arnés. Micrófono requiere aprobación de privacidad; parlante/buzzer requieren validación OEM; sensores requieren manuales específicos. |
| 10. Relays y sistemas de bloqueo | M2: funciones por modelo; M7: «Configuración y Conexión de Relés» y estrategias de inmovilización; M9/M10: casos especiales/fabricantes | Presente con reserva | Es uno de los temas más desarrollados, pero la configuración no debe universalizarse. Se mantienen riesgos de corte, alimentación constante, polaridad y compatibilidad por vehículo. | Conservar en M7; ampliar solo con aprobación técnica/OEM por modelo/año/versión. No trasladar estos procedimientos al checklist. |
| 11. Vehículos no convencionales | M9: híbridos/Start-Stop; M10: VAG, Toyota/Lexus, BMW/Mini; M2: modelos GPS | Parcial | M9 contiene advertencia HV y un caso de parabrisas térmico; M10 incluye notas de fabricante sin respaldo OEM específico localizado. No cubre toda la lista de motocicletas, pesados, refrigerados, eléctricos y alta gama. | M9 como evaluación de factibilidad; M10 únicamente con documentación OEM verificable. No añadir procedimientos de intervención HV. |
| 12. Pruebas finales obligatorias | M3: inspección/recepción; M4: fotos de certificación (energía, corte y tierra); M8: tabla mínima de fallas; M6: inspección/limpieza | Parcial | No existe en web una verificación final completa de alimentación, ignición, GNSS, ubicación, periféricos, funciones, ausencia de daños y reinstalación. Las fotos de M4 no sustituyen pruebas funcionales. | Mantener diagnóstico en M8 y pruebas técnicas en sus módulos; incorporar una sola lista final derivada de 8.8 en el protocolo de entrega. Los métodos de prueba deben validarse por circuito/modelo. |
| 13. Condición final de la instalación | M4: «Estándares de Calidad y Protocolo de Entrega» (actualmente solo fotos de certificación); M6: higiene/limpieza; M3: recepción e inspección | Parcial | La sección 20 de M4 no contiene todavía criterios de aceptación completos; la limpieza sí está desarrollada en M6, pero falta una condición final unificada y documentada. | M4 sección 20 como punto de cierre y entrega, enlazando M6, M3 y M8; no copiar el desarrollo de esos módulos. |

## Tratamiento de 8.8 y 8.9 — evitar duplicación

**8.8 «Verificación Post Instalación»** es el checklist operativo de la fuente y contiene cinco bloques: (1) pruebas manuales; (2) dispositivo y componentes; (3) reinstalación de paneles; (4) inspección visual de paneles; (5) herramientas y limpieza. La auditoría no encontró una copia equivalente de este checklist en los módulos web. M4 sección 20 existe, pero actualmente solo enumera tres fotografías de certificación (toma de energía, corte de motor y tierra de chasis).

**Propuesta:** incorporar 8.8 una sola vez dentro de M4 sección 20 «Estándares de Calidad y Protocolo de Entrega», como subsección de verificación final, conservando sus cinco bloques y adaptando solo redacción/terminología aprobada. La lista no se repetirá en M3, M6, M8 ni en los módulos de señales.

**8.9 «Requisitos de una instalación en norma»** desarrolla criterios de seguridad, instalación eléctrica, arnés, componentes, integridad física, pruebas, documentación, limpieza y aceptación. Se solapa con los 13 grupos de la sección 7 y con el checklist 8.8. Se recomienda utilizarlo como fuente de criterios editoriales para completar los módulos correspondientes, no publicarlo como un segundo checklist. Sus puntos adicionales de documentación (orden de trabajo, IMEI/SIM, funciones y fotografías) deben permanecer vinculados al flujo de M3 y al protocolo de entrega M4.

## Distribución editorial recomendada
1. **M1:** fundamentos eléctricos/GNSS; no convertirlo en lista de inspección.
2. **M2:** compatibilidad, modelos y pinouts de GPS/periféricos validados.
3. **M3:** recepción del vehículo, orden de trabajo, identificación y registro documental.
4. **M4:** arnés, conexiones, tendido, fijación, terminales y protocolo final de entrega; alojar aquí el único checklist 8.8.
5. **M5:** seguridad personal/vehicular y uso seguro de herramientas de medición.
6. **M6:** desmontaje, protección física y limpieza; no duplicar su detalle en el checklist.
7. **M7:** identificación de señales y relés; contenido de riesgo solo con revisión técnica.
8. **M8:** diagnóstico de fallas y verificación técnica; no copiar todas las casillas del 8.8.
9. **M9:** evaluación de factibilidad de vehículos especiales, sin procedimientos HV no aprobados.
10. **M10:** particularidades de fabricantes solo con fuentes OEM específicas.

## Secuencia de implementación propuesta
- **Fase A — editorial no técnica:** revisar claridad, referencias cruzadas y cobertura de M4 tendido/ubicación GPS, M4 tierra y M3 documentación. No introducir valores, pinouts ni procedimientos nuevos.
- **Fase B — checklist:** aprobar e incorporar 8.8 una sola vez en M4 sección 20; verificar que los cinco bloques no dupliquen el texto didáctico de los módulos.
- **Fase C — técnica/OEM:** validar M2 periféricos, M7 relés/bloqueos, M9/M10 vehículos especiales y antenas; mantener sensores sujetos a manual específico.
- **Fase D — QA:** comparar contra respaldos, revisar IDs/ARIA/enlaces, probar estructura, ejecutar Code Review y pruebas locales; browser test cuando el entorno autorizado esté disponible.

## Limitaciones
La auditoría se basa en contenido textual y estructura de headings/acordeones. No se afirma inspección visual completa de todas las imágenes ni validación OEM. No se realizó investigación externa porque la tarea es un cotejo interno de documentos del proyecto; no se incorporaron afirmaciones externas.


## Actualización de cobertura — MAN-CP-UX-AUD-148
M4 ya incorpora los criterios textuales de Parte VII §7.6–7.7 para tendido/protección del cableado y ubicación/fijación del GPS. M3 ya enumera los campos de registro de instalación de Parte VII §8.3. La matriz permanece como documento de trazabilidad; no se añadieron instrucciones técnicas fuera de la fuente.


## Actualización — MAN-CP-UX-AUD-150
El checklist 8.8 quedó incorporado una sola vez en M4 sección 20. Consta de cinco bloques y 27 puntos. La sección 8.9 continúa tratándose como fuente de criterios editoriales, no como una segunda lista. No se replicó el checklist en otros módulos.


## Actualización de auditoría de medios — 2026-12-01
| Medio fuente | Contenido / riesgo | Correspondencia actual | Decisión |
|---|---|---|---|
| Parte I image1.jpeg | Collage de vehículos | Portada: intro_manual_borrador_i_2.png | Ya representado; no duplicar |
| Parte I image2.jpeg | Logotipo Tracklink | logo_tracklink.png | Ya representado; no duplicar |
| Parte I image3–5 | Modelos GPS y unidades | Imágenes actuales de M2 | Ya cubiertos; no duplicar |
| Parte I image6.png | Etiqueta GV300LAU; indica 8–32 V | Añadida a M2 como m2_etiqueta_gv300lau.webp | Publicada; verificar ficha OEM |
| Parte I image7.png | Etiqueta GV300W; contiene IMEI/código de barras | Añadida como m2_etiqueta_gv300w_redacted.webp | Publicada con identificador difuminado |
| Parte I image8, image11, image12 | Conector, colores y pinout | Recursos actuales de M2 | Correspondencia funcional; no duplicar |
| Parte I image9, image10, hdphoto1.wdp | Iconos de advertencia repetidos | warning_icon.png | No duplicar |
| Parte I image13.png | Multímetro con marca de agua Depositphotos | Sin recurso autorizado | Bloqueado hasta licencia o sustituto |
| Parte I image14.jpeg | Probador incandescente | m1_herramientas_necesarias_1.png en M5 | Ya representado funcionalmente; no duplicar |
| Parte II image16.png | Infografía de cinco verificaciones del área | Texto en M3; figura no publicada | Pendiente de publicación binaria |
| Parte II image17.png | Infografía de inspección interior | M3 referencia m1_inspeccion_de_vehiculo_17.png | Correspondencia semántica; identidad binaria pendiente |
 
**Discrepancia técnica:** la fuente textual de M2 indica 8–36 V, mientras las etiquetas GV300LAU/GV300W muestran 8–32 V. No presentar un rango universal. Verificar ficha OEM de la versión exacta antes de conectar.


## Actualización de implementación — MAN-SRC-097 (2026-12-08)
El checklist fuente de Parte VII §8.8 ya está incorporado en `modulos/modulo4.html`, dentro de «Estándares de Calidad y Protocolo de Entrega», después de las tres fotos de certificación. Consta de cinco bloques y 27 puntos (6/6/5/5/5). Se conserva como checklist único de cierre; no se replica en M3/M6/M8. La ubicación de la unidad y de relés se redactó sin recomendar ocultamiento universal. Auditoría: `Auditoria_MAN-SRC-097_M4-CHECKLIST.md`.


## Actualización de cobertura — MAN-SRC-097 (2026-12-08, M4/M5)
- §7.3 Alimentación: M4 explicita que la fuente debe soportar el consumo combinado de GPS y accesorios, validado con datos técnicos y documentación del vehículo.
- §7.4 Tierra: M4 exige punto aprobado, superficie conductora limpia y libre de pintura/óxido/grasas/aislantes, firmeza y ausencia de tensión mecánica.
- §7.5 Empalmes: M4 explicita aislamiento individual, ausencia de filamentos expuestos y prevención de contacto accidental con otros conductores o chasis.
- §7.1 Seguridad: M5 reúne criterios de suspensión por falta de diagrama, circuito desconocido, método de prueba no autorizado y posible intervención de redes/sistemas críticos o alta tensión.
- §8.8: checklist único de 27 puntos ya incorporado en M4 según actualización anterior.
- Permanecen parciales/bloqueados: antena GPS (requiere especificaciones del fabricante para montaje/cableado) y periféricos/accesorios (requieren pinout, compatibilidad y procedimiento por modelo). No añadir procedimientos genéricos.


## Actualización de cobertura — MAN-SRC-097 (2026-12-08, antena GPS)
M2 §2.3.2 ya cubre orientación general, obstáculos metálicos, fijación y preservación del cable. Se corrigió la confusión entre recepción GNSS y transmisión por red móvil, y se retiraron afirmaciones universales sobre necesidad de antena y tipo de conector. La cobertura se clasifica como parcial hasta incorporar fichas OEM de cada variante que se publique.


## Actualización de cobertura — MAN-SRC-097 (2026-12-08, JC371)
El manual OEM JC371 contiene dos indicaciones de montaje contradictorias: parte inferior central del parabrisas y parte superior central detrás del retrovisor. M12 ahora declara la discrepancia y condiciona la fijación/recorrido final a confirmación de Jimi IoT para la variante y revisión exactas. No se selecciona una ubicación universal. Auditoría: `Auditoria_MAN-SRC-097_M12-UBICACION-JC371.md`.
