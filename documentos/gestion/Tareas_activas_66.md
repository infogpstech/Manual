# Registro de tareas activas — continuación 66

## MAN-CORR-C06 — completar fidelidad de contenido de periféricos M2 y revisar CAN/BCM

- Fecha: 2026-12-08.
- Fase: 3 — M2: modelos, pinout, periféricos e imágenes.
- Prioridad: media.
- Rama: redesign/manual-ux-2026-11-30.
- Base protegida: main — NO MODIFICAR.
- Estado: COMPLETADA en alcance M2. QA focalizado PASS 8/8; HTML5 PASS; navegación/teclado PASS 230/230; axe M2 0 violaciones y contraste incomplete revisado manualmente.
- Checkpoint de inicio: MAN-CP-MAN-CORR-C06-INICIO-149.

### Requisitos iniciales
- Completar fidelidad de los detalles fuente de antena, micrófono MICP/AGND, aislamiento, preparación/alimentación del parlante y condiciones del sensor de temperatura.
- Revisar las afirmaciones CAN/BCM añadidas sin trazabilidad directa.

### Requisitos derivados de auditoría
- Antena: especificar GV310LAU, recomendación condicionada GV300W en baja cobertura GNSS/redes limitadas como 2G; conector tipo F roscado; no forzar ni doblar excesivamente; no cortar/modificar/extender cable; antena y GPS no deben ocultarse juntos.
- Micrófono: compatibilidad GV300W/GV310LAU; rojo→pin 1 MICP; dorado→pin 2 AGND, cable gris con línea negra; conductores esmaltados con puntas estañadas; soldadura recomendada, aislamiento individual con termorretráctil/cinta; cola de rata como alternativa si no se puede soldar.
- Confidencialidad micrófono: ajustar texto al alcance fuente y norma repositorio; únicamente titular del contrato, conversación privada y sin terceros; no añadir representante autorizado ni normativa aplicable.
- Parlante: rojo positivo, negro GND; señales blanco→pin 9 morado, azul→pin 10 morado/línea negra; derivación de alimentación desde arnés GPS recomendada; soldadura de señales de audio recomendada; fijación en soporte metálico fijo.
- Buzzer: conforme; no modificar.
- Temperatura: la integración requiere módulo adicional; módulo/sensor deben configurarse y asociarse al GPS. No inventar conexión de arnés porque la fuente no la define.
- Nivel combustible: conforme; no añadir pinout/calibración.
- CAN/LIN/BCM: conservar como pendiente de aprobación/fuente técnica; no cambiar ni presentar como contenido fuente validado.

### Archivos
- modulos/modulo2.html.
- Auditoría: Auditoria_MAN-CORR-C06.md.
- Plan: Plan_MAN-CORR-C06.md.

### Resultado de implementación
- Respaldo exacto de modulos/modulo2.html: SHA 52cec5da21dc9757650ee648d23d7509460f5d6d.
- 2.3.2: restituida distinción GV310LAU/GV300W, condición 2G, conector tipo F roscado, cuidado del cable y restricción de no ocultar antena/GPS juntos.
- 2.3.3: restituido rojo→pin 1 MICP y dorado→pin 2 AGND (gris/línea negra), conductores esmaltados/estañados, soldadura recomendada, aislamiento individual y cola de rata como alternativa. Se ajustó confidencialidad al texto fuente/norma; retirados «representante formalmente autorizado» y «normativa aplicable».
- 2.3.4: incorporados rojo positivo, negro GND, recomendación de alimentación desde el arnés, soldadura de señales de audio y asignaciones fuente de pines 9/10.
- 2.3.5 y 2.3.6 nivel combustible: sin cambios por conformidad. Temperatura ahora indica que requiere módulo adicional y asociación/configuración con GPS.
- 2.4 CAN/LIN/BCM: sin cambios; sigue pendiente de aprobación/fuente directa.
- Verificación estática previa: seis galerías y 14 figuras intactas; sin cambios de recursos ni iframes.
- Diff limitado a texto de los cuatro bloques autorizados. QA integrada pendiente.

### Criterios de aceptación
1. Cada afirmación corregida está trazada a los párrafos fuente indicados.
2. No se modifican asignaciones fuera de las explícitas de fuente ni se inventan procedimientos.
3. El texto de micrófono no introduce requisitos legales/autorizaciones no presentes en fuente.
4. Las 14 figuras y seis galerías siguen presentes, con alt y proporción intactos.
5. El bloque CAN/BCM queda señalado para aprobación y no se edita sin decisión.
6. Diff acotado, respaldo exacto, Code Review y QA responsive M2 PASS.

### Siguiente tarea
MAN-CORR-C06: ejecutar QA HTML5, visual responsive y accesibilidad M2; corregir solo fallos atribuibles a estos cambios. Después continuar MAN-CORR-C07 — rastrear fuente/aprobación del bloque de configuración estándar sin fuente localizada.


## MAN-CORR-C07 — rastrear fuente y aprobación de «Configuración de instalación estándar»
- Fecha: 2026-12-08.
- Fase: 3 — M2: modelos, pinout, periféricos e imágenes.
- Prioridad: media.
- Rama: redesign/manual-ux-2026-11-30.
- Base protegida: main — NO MODIFICAR.
- Estado: AUDITORÍA DE FUENTES COMPLETADA; BLOQUEADA PARA CAMBIOS PRODUCTIVOS HASTA RECIBIR APROBACIÓN TÉCNICA.
- Checkpoints: MAN-CP-MAN-CORR-C06-QA-C07-AUDITORIA-151 y MAN-CP-MAN-CORR-C07-REGISTRO-152.
- Auditoría: Auditoria_MAN-CORR-C07.md.
- Plan: Plan_MAN-CORR-C07.md.

### Alcance
Evaluar la trazabilidad de las tres instrucciones del bloque «Configuración de instalación estándar» situado al final de 2.3.1 en modulos/modulo2.html. No reescribir, eliminar ni ampliar el bloque sin una fuente directa o aprobación escrita del responsable.

### Requisitos derivados de la revisión de fuentes
1. Medir la ubicación donde quedará oculto el dispositivo antes de cortar cables: no se localizó respaldo literal en las siete partes DOCX ni en el HTML fuente convertido.
2. Cortar en diagonal los conductores no utilizados: no se localizó respaldo; Parte I ¶318 ordena identificar las funciones requeridas y aislar correctamente los conductores no utilizados.
3. Mantener longitud de reserva para futuras expansiones o mantenimientos: no se localizó ese propósito; Parte III ¶213 exige calcular longitud suficiente según ubicación y recorrido, y ¶220 menciona longitud adicional considerando puntos definidos y funciones del arnés.
4. Parte IV ¶155 solo respalda seleccionar cuidadosamente la ubicación del botón de pánico antes de cortar o ajustar su cable; no debe generalizarse a la ubicación oculta del GPS.

### Criterios de aceptación y bloqueo
- Conservar íntegro el bloque mientras no exista decisión aprobada; no borrar contenido por ausencia de fuente.
- Obtener aprobación escrita o fuente técnica identificable para cada instrucción sin respaldo.
- Si se autoriza corrección, delimitarla a la instrucción aprobada, respaldar HTML, auditar diff y revisar el resultado.
- No declarar validación técnica de las tres instrucciones con la evidencia disponible.
- Registrar la decisión y su referencia en auditoría, changelog, Beta y checkpoint.

### Siguiente paso
Continuar con la siguiente tarea independiente no bloqueada de la fase 3. Reabrir C07 únicamente cuando se reciba aprobación o fuente verificable.


## MAN-CORR-C08 — corregir solapamiento del botón sticky «Contenido» con el encabezado 2.3.6
- Fecha: 2026-12-08.
- Fase: 3 — M2.
- Prioridad: media.
- Estado: COMPLETADA. QA Chromium PASS 8/8; gap 31–32 px en los seis viewports móviles/tablet.
- Hallazgo: QA-VIS-070, M2 móvil/tablet.
- Archivos: `modulos/modulo2.html`, `assets/css/style.css`, `scripts/qa/m2-peripherals.cjs`.
- Auditoría: Auditoria_MAN-CORR-C08.md.
- Plan: Plan_MAN-CORR-C08.md.

### Requisitos
1. El botón sticky no debe cubrir el encabezado 2.3.6 al navegar hacia él en 320/360/390/430/768/850 px.
2. El offset se aplica solo al encabezado M2 afectado; no cambiar el resto de módulos.
3. Conservar texto, orden, imágenes, seis galerías y 14 figuras.
4. QA debe medir geometría real y mantener las comprobaciones M2 ya existentes.

### Implementación
- Añadido ID `m2-sensores-temperatura-nivel` al encabezado 2.3.6.
- Regla específica móvil `scroll-margin-top:4.5rem` para ese ID.
- El script focalizado mide gap entre el encabezado y el borde inferior del botón; falla si es menor de 8 px.
- QA Chromium run 47981590596/job 147191932137 PASS 8/8, artifact 16132737052. Gap: 31–32 px en 320/360/390/430/768/850; botón oculto en 1024/1440.
- HTML5 PASS, CSS conformance PASS, navegación 230/230 PASS; axe M2 sin violaciones.
- C08 COMPLETADA.


## MAN-CORR-C09 — consolidar el offset sticky de encabezados en módulos con incidencias
- Fecha: 2026-12-08.
- Fase: 3 — responsive/navegación M1–M12.
- Prioridad: media.
- Estado: COMPLETADA. QA Chromium PASS: M1–M12, 24 páginas, 448 encabezados h1–h4, gap mínimo 31 px, cero incidencias.
- Hallazgos: QA-VIS-071 (M3), QA-VIS-073 (M4), QA-VIS-076 (M7), QA-VIS-077 (M8), QA-VIS-078 (M9), QA-VIS-080 (M11). M2 se resolvió en C08.
- Auditoría: Auditoria_MAN-CORR-C09.md.
- Plan: Plan_MAN-CORR-C09.md.

### Hallazgo común
La regla móvil de scroll-margin-top actual alcanza objetivos con ID y botones de acordeón, pero no encabezados h2/h3/h4 sin ID. Se observaron encabezados sin ID en M3, M4, M7, M8, M9 y M11, coincidentes con los módulos que registran solapamiento sticky.

### Alcance propuesto
Extender el offset a todos los encabezados h2/h3/h4 dentro de main, solo en el breakpoint móvil/tablet. Mantener el offset de 4.5rem y probar los encabezados reales en M3/M4/M7/M8/M9/M11 a 390 y 768 px. No alterar el contenido ni la posición del botón.

### Siguiente paso
Implementar el selector compartido, añadir scripts/qa/sticky-heading-offset.cjs y el job de Chromium específico; revisar todas las mediciones antes de cerrar QA-VIS-071/073/076/077/078/080.


### Implementación MAN-CORR-C09 — commit pendiente de QA
- CSS responsive extiende scroll-margin-top de 4.5rem a todos los h2/h3/h4 de main; el offset específico de M2 queda absorbido por el selector común.
- Script scripts/qa/sticky-heading-offset.cjs recorre encabezados en M3/M4/M7/M8/M9/M11 a 390/768 px y mide gap mínimo de 8 px.
- Job Chromium sticky-heading-offset añadido al workflow visual.


## MAN-CORR-C10 — completar etiqueta del arnés ST-907 y corregir marcado HTML
- Fecha: 2026-12-08.
- Fase: 3 — M11.
- Prioridad: media.
- Estado: CORRECCIÓN DESCRIPTIVA/HTML COMPLETADA; QA M11 PASS 4/4; uso de pin 87a sigue BLOQUEADO por validación técnica (BLK-006).
- Auditoría: Auditoria_MAN-CORR-C10.md.
- Plan: Plan_MAN-CORR-C10.md.
- Respaldo: modulos/modulo11.html blob 102de920e77de9aaf2f8d8b8c334008a4b89b14d.

### Cambios
1. Alt y pie de figura identifican pin 87a como cable azul, conforme a GPS Tracker ST.pdf p.1.
2. Literal `\n` eliminado entre el párrafo introductorio y la figura.
3. Tabla y advertencia que indican que pin 87a no se utiliza permanecen intactas; fuente revisada no confirma esa condición.

### Dependencia
Obtener ficha OEM o aprobación escrita del responsable técnico antes de confirmar o cambiar el estado de uso del pin 87a.


### MAN-CORR-C09 — ampliación de cobertura h1
- El render M11 encontró h1 con top 16 px frente al botón sticky bottom 56 px; overlap true en 360/390/768.
- CSS incluye h1 del header y main con scroll-margin-top 4.5rem.
- El test recorre M1–M12, h1/h2/h3/h4, en 390/768 px. Run 47983841176/job 147199318625 PASS, 448 encabezados, gap mínimo 31 px, artifact 16133677196.
- El test visual M11 falla si focus.overlap es true; run 47983841371/job 147199319559 PASS, focus.overlap=false en 360/390/768/1366, artifact 16134895107.
- C09 COMPLETADA.


### Cierre C10 — parte descriptiva/HTML
- QA M11 360/390/768/1366 PASS; 3 imágenes cargadas, cero rotas/alt ausentes, cero overflow y errores.
- QA sticky integrado verifica pin87aColor=Azul y hasLiteralSlashN=false a 390/768.
- BLK-006: la fuente no confirma que pin87a no se utilice; conservar tabla/advertencia sin cambio hasta recibir ficha OEM/aprobación.


## MAN-CORR-C11 — corregir estructura y figuras de M12 Dashcam JC371
- Fecha: 2026-12-08. Fase 3 — M12. Prioridad P2.
- Estado: IMPLEMENTACIÓN COMMITED; QA estructura PASS; accesibilidad heading/contraste corregida. Se añadió aserción explícita de ancho 760 px y scroll interno LED; QA final pendiente.
- Auditoría: Auditoria_MAN-CORR-C11.md. Plan: Plan_MAN-CORR-C11.md.
- Encabezados 01–06 y tabla de parámetros reubicados; tabla LED cromática; marcadores duplicados eliminados; pares fotográficos responsive; figura celular sin duplicado/OCR y captura limitada a 340 px; encabezado 4.7 después de 4.6.
- QA Chromium 390/768/1366 pendiente.


## MAN-CORR-C12 — secuencia de figuras del sistema de baterías M3
- Fecha: 2026-12-08. Fase 3 — M3. Prioridad P2.
- Estado: IMPLEMENTACIÓN COMMITED; QA Chromium pendiente.
- Auditoría: Auditoria_MAN-CORR-C12.md. Plan: Plan_MAN-CORR-C12.md.
- Orden corregido a diagramas serie→paralelo y luego fotografías compuestas serie izquierda/paralelo derecha; diagramas en grid responsive; alt/captions descriptivos.
- QA Chromium 390/768/1366 pendiente.
