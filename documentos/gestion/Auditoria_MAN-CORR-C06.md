# Auditoría focalizada — MAN-CORR-C06: periféricos M2 y afirmaciones CAN/BCM

- Fecha: 2026-12-08.
- Rama: redesign/manual-ux-2026-11-30.
- Checkpoint de inicio: MAN-CP-MAN-CORR-C06-INICIO-149.
- Fuentes: Manual Borrador_parte VI.docx (párrs. 236–286); Manual Borrador_parte VII.docx (párrs. 4–133); Manual Borrador_parte I.docx (párrs. 222–320); Parte V (párrs. 164–169). Inventario/contexto del artefacto fuentes-texto-trazabilidad del workflow 47971849430.
- Web: modulos/modulo2.html, secciones 2.3.2–2.3.6 y 2.4.

## 1. Hallazgos por bloque

### 2.3.2 Antena GPS externa
- Fuente Parte VI: ¶236–251. GV310LAU: antena externa necesaria en las condiciones descritas; GV300W: recomendada en baja cobertura GNSS o disponibilidad limitada como 2G. Conector tipo F roscado; enroscar firmemente sin forzar ni doblar excesivamente el cable. Evitar obstáculos metálicos; discreción y fijación firme. No ocultar antena y unidad GPS en el mismo lugar. No cortar, modificar ni extender el cable.
- Web actual: expresa compatibilidad general y nombra GV310LAU/GV300W; omite la referencia a redes 2G, el tipo de conector F, evitar dobleces excesivos y la prohibición explícita de ocultar ambos elementos juntos.
- Corrección: restituir detalles exactos y la distinción entre requisito GV310LAU y recomendación GV300W, sin generalizar a otros modelos.

### 2.3.3 Servicio de micrófono
- Fuente Parte VI: ¶255–286. Compatibilidad GV300W/GV310LAU; dos conductores esmaltados con puntas estañadas; rojo al pin 1 (MICP), dorado al pin 2 (AGND), asociado al conductor gris con línea negra del arnés. Verificar colores/pines antes de conectar.
- Fuente Parte VII: ¶4–7. Soldadura con estaño recomendada; cubrir por completo cada unión por separado con termorretráctil o cinta aislante. Si no es posible soldar, se permite empalme tipo cola de rata, con aislamiento individual.
- Fuente Parte VII: ¶10–42. Dos ubicaciones de referencia: esquina superior izquierda del parabrisas y panel central de luz de cabina si hay espacio; mantener oculto, firme y con captación adecuada.
- Fuente Parte VII: ¶45–54. Servicio a solicitud del cliente; discreción/confidencialidad; comunicaciones solo con el titular del contrato y sin terceros; evitar revelar recorrido/ubicación.
- Web actual: no muestra el detalle textual rojo/MICP y dorado/AGND, ni la asociación del AGND con gris/línea negra. El párrafo de unión añade «estándar mecánico automotriz vigente» sin referencia fuente. La sección de autorización introduce «representante formalmente autorizado» y «normativa aplicable», expresiones no respaldadas por los párrafos fuente y contrarias a la norma editorial del repositorio, que prohíbe requisitos legales/autorizaciones añadidos.
- Corrección: restituir pines/conductores, preferencia de soldadura y aislamiento individual, con cola de rata solo como alternativa descrita. Ajustar confidencialidad al alcance fuente, sin lenguaje legal añadido.

### 2.3.4 Servicio de parlante
- Fuente Parte VII: ¶54–89. Función de comunicación operador-conductor; compatibilidad GV300W/GV310LAU; rojo alimentación positiva, negro GND; blanco al pin 9 morado y azul al pin 10 morado con línea negra; se recomienda derivar alimentación desde el arnés del GPS evitando conexiones flojas/expuestas; soldadura con estaño recomendada para señales de audio y preparación previa fuera de las instalaciones; ubicación detrás de paneles del tablero, fijación al bastidor/tubo metálico fijo, propagación sonora, no fijar a paneles móviles ni bloquear acceso de diagnóstico/mantenimiento.
- Web actual: conserva compatibilidad, señales de audio, ubicación/fijación y precauciones, pero omite el detalle textual de alimentación roja/negra y la recomendación concreta de derivar alimentación desde el arnés; presenta el método de unión como genérico y no conserva expresamente la recomendación de soldar las señales de audio.
- Corrección: añadir solo las asignaciones y recomendaciones expresas de la fuente; no convertirlas en pinout universal ni añadir requisitos no documentados.

### 2.3.5 Buzzer
- Fuente Parte VII: ¶95–110. Alerta audible según evento configurado; ejemplo de exceso de velocidad; negro a GND; rojo a salida programable, como referencia habitual pin 7/cable café; comprobar pin y comportamiento de salida.
- Web actual: conserva el ejemplo, polaridad, pin 7/cable café y la condición de confirmar compatibilidad.
- Resultado: conforme en el alcance cotejado; no cambiar texto ni asignación.

### 2.3.6 Sensores
- Temperatura — fuente Parte VII ¶113–122: medición/registro en tiempo real; aplicación en cargas refrigeradas; requiere módulo adicional; módulo y sensor deben configurarse y asociarse al GPS para transmitir datos a plataforma. La fuente deja ambigua la conexión con el arnés (¶122), por lo que no se debe inventar pinout.
- Web actual: describe uso y configuración, pero rebaja «requiere un módulo adicional» a «puede requerir».
- Corrección: restituir que la integración descrita requiere módulo adicional y configuración/asociación; conservar la ausencia de pinout y la ambigüedad de conexión como límite.
- Nivel combustible — fuente Parte VII ¶125–133: compatibilidad descrita para GV300W/GV310LAU; uso poco frecuente; instalación y calibración varían por sensor; consultar documentación específica.
- Web actual: conserva el alcance y la advertencia de variabilidad.
- Resultado: conforme; no añadir método, conexión ni calibración.

### 2.4 Redes CAN/LIN y BCM
- Web actual: añade «par trenzado», «nunca pinchar con lámpara de prueba» y atribuye al BCM administración de cierre/apertura de seguros.
- Fuente Parte I ¶474–475: identifica riesgos de quemar salidas lógicas de BCM/ECU y alterar redes multiplexadas/CAN; no contiene en esos párrafos una guía explicativa de CAN/LIN ni atribuye al BCM control universal del cierre.
- Fuente Parte V ¶164–169: menciona intervención de BCM para determinados métodos de apagado, pero no respalda la explicación de CAN/LIN ni la afirmación concreta de gestión de seguros.
- Decisión: no eliminar ni ampliar esas afirmaciones por inferencia. Dejarlas identificadas como añadidos sin trazabilidad directa y solicitar aprobación/fuente técnica escrita antes de publicarlas como especificación del manual.

## 2. Restricciones
- No cambiar pinouts, polaridades, colores ni compatibilidades fuera de lo escrito en la fuente.
- No agregar requisitos legales, autorizaciones individuales ni interpretación normativa.
- No introducir procedimiento de instalación/calibración de sensores de nivel.
- No completar la conexión de sensor de temperatura porque la fuente no define el arnés.
- No modificar documentos fuente DOCX/PDF.
- No modificar la sección CAN/BCM hasta recibir aprobación escrita.

## 3. Archivos auditados
- modulos/modulo2.html: bloques 2.3.2–2.3.6 y 2.4.
- Fuentes extraídas: Parte VI y VII DOCX, Parte I DOCX y Parte V DOCX.
- No se modificó código productivo durante esta auditoría.


## 4. Implementación textual — 2026-12-08
- Respaldo exacto: modulos/modulo2.html SHA `52cec5da21dc9757650ee648d23d7509460f5d6d`.
- Antena: se restauró el detalle GV310LAU/GV300W, redes 2G, conector tipo F roscado, cuidado del cable y separación de ubicación antena/GPS.
- Micrófono: se incorporó la asignación fuente rojo→pin 1 MICP y dorado→pin 2 AGND (gris/línea negra); se restituyeron conductores esmaltados/estañados, soldadura recomendada, aislamiento individual y cola de rata como alternativa. Se eliminó el lenguaje de representante autorizado y normativa no respaldada.
- Parlante: se incorporaron alimentación roja positiva/negra GND, derivación recomendada desde el arnés GPS y soldadura recomendada de señales de audio; se mantienen señales blancas/azules a pines 9/10.
- Temperatura: se corrigió «puede requerir» por «requiere» módulo adicional y se explicitó la configuración/asociación del módulo y sensor al GPS.
- Buzzer, sensor de nivel, CAN/LIN/BCM y todos los recursos permanecen intactos.
- Verificación estática: seis galerías, 14 figuras y 0 iframes en M2; no se alteraron imágenes ni referencias.
- QA HTML5/responsive/accesibilidad pendiente tras el commit.


## 5. Revisión posterior a implementación — 2026-12-08
- **Hallazgo puntual:** en 2.3.6, el párrafo principal indica que la integración del sensor de temperatura requiere un módulo adicional (Parte VII DOCX ¶118–120), pero el pie de `m2_sensor_temperatura.jpeg` decía «puede requerir». La leyenda debilitaba el requisito fuente y contradecía el párrafo inmediatamente anterior.
- **Corrección acotada:** el pie ahora dice «la integración requiere el módulo adicional indicado por el fabricante». No se modificó la fotografía, el alt, el orden ni la galería.
- **Respaldo exacto previo:** `modulos/modulo2.html` blob SHA `bd44aa3b6b157d362ed56039f0df0114736b3015`; el workflow de QA previo tiene blob SHA `3bcbc85eb438ffc269665a1c621bd54e60690463`.
- **QA focalizado:** se incorporó una verificación Chromium independiente para ocho anchos (320, 360, 390, 430, 768, 850, 1024 y 1440 px). Comprueba cuatro acordeones expandidos, seis galerías, 14 figuras, carga y texto alternativo, ausencia de overflow, consistencia del pie y errores JavaScript/consola. Resultado CI pendiente al crear este checkpoint.
- **Limitación:** Playwright no está instalado en el entorno local; se validó la sintaxis del script con `node --check`. La ejecución Chromium se realiza en el job dedicado de GitHub Actions, sin sustituir la inspección visual ni depender del resultado para continuar tareas independientes.


## 6. Resultado de QA focalizado y cierre — 2026-12-08
- Workflow `47980716636`, job `147189082274`: **QA M2 PASS, 8 viewports, 0 incidencias**. Artifact `16132575942` (`qa-m2-peripherals-318`).
- Viewports: 320/360/390/430/768/850/1024/1440 px; HTTP 200, ancho documental igual al viewport, cero overflow, seis galerías, 14 figuras, 14 imágenes cargadas, alt no vacío, pie de temperatura consistente, cero errores JS/consola.
- HTML5/conformidad: run `47980716720` SUCCESS; Stylelint 0 warnings/errores de parseo; ESLint 0 errores/warnings.
- Navegación/teclado: job `147189082570` PASS, 230/230.
- axe-core: job `147189081993` SUCCESS; M2 tuvo 0 violaciones en 390 y 1366 px. Regla `color-contrast` quedó incomplete en 4 nodos a 390 px y 3 a 1366 px porque el motor no pudo determinar el fondo por superposición. Revisión manual: texto `#646a70` sobre blanco `#ffffff` = 5.47:1; texto heredado `#25282b` sobre blanco = 14.82:1. Ambos superan 4.5:1.
- C06 se cierra en su alcance M2. El workflow visual global y el resto de módulos conservan su propio estado; sus incidencias no se atribuyen a C06 sin evidencia específica.
