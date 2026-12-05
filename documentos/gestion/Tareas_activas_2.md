# Tareas activas — continuación

Este archivo continúa `Tareas_activas.md`, cuyo tamaño supera el límite de 10,000 caracteres establecido en las normas. No sustituye ni elimina los registros anteriores.

## MAN-SRC-011 — auditoría verificable de fuentes maestras y trazabilidad completa
- **Fase:** auditoría documental detallada (sin edición de contenido del manual).
- **Estado:** en curso. Se recuperó y verificó el artefacto de extracción de las siete partes DOCX y PDF de 115 páginas; se abrió la auditoría de Parte VII con hallazgos por rangos de líneas.
- **Evidencia:** GitHub Actions run `46527226555`; artifact `15430556642`; SHA-256 `e859bcc48fc45cfbbc5549e73f953e3a7cef1b499806532390c9468009436325`. Blobs de fuente confirmados en la rama: PDF `2fb4f9e24421a53108803d5e1a4c140c560a8def`; DOCX Parte VII `a1804cb21d53d25f32bb5affb9dc0c79935a5c12`.
- **Requisitos iniciales:** cumplir NORMAS_DESARROLLO.md; no modificar HTML durante auditoría; registrar archivo, líneas, hallazgo, dependencia e impacto; convertir hallazgos en tareas; respaldar antes de editar; comparar; Code Review; pruebas; changelog y checkpoint.
- **Requisitos derivados:** cotejar cada capítulo/subcapítulo, párrafo, tabla, formulario, imagen y pie de figura de Partes I–VII contra el destino web; registrar página PDF y línea DOCX cuando estén disponibles; verificar versión/procedencia de PDF y DOCX; inspeccionar los 23 medios de Parte VII; identificar discrepancias entre fuentes; mantener separadas evidencia, hipótesis y aprobación técnica.
- **Parte VII confirmada:** periféricos (líneas 1–56), normas de instalación (57–141), pruebas posteriores (142–366), desinstalación (367–464), reactivación (465–481), diagnóstico (482–661), batería/consumo/alternador (662–901), tablas (903–924) y 23 imágenes (926).
- **Hallazgos críticos:** (1) criterios de ocultamiento/confidencialidad del micrófono sin requisitos explícitos de consentimiento/aviso a ocupantes ni marco de tratamiento de audio; (2) discrepancia de alcance entre DOCX Parte VII y PDF de 115 páginas en el diagnóstico ampliado de batería; (3) contradicción interna del criterio ±0,60 mA; (4) prueba comparativa duplicada; (5) desconexión de batería 24–48 h no universal; (6) módulos web 8–10 incompletos respecto a la fuente; (7) anchors de retorno rotos en M8/M9.
- **Tareas derivadas:**
  1. MAN-SRC-011-A: validar la versión maestra aprobada (PDF vs DOCX), reconciliar títulos, páginas, secciones y diferencias.
  2. MAN-SRC-011-B: inspeccionar y mapear uno por uno los 23 medios de Parte VII, incluidos tablas/diagramas y relación con párrafos.
  3. MAN-SRC-011-C: completar matriz de Partes I–VII por requisito, no solo por tema; incluir evidencia de texto, tabla, imagen y destino web.
  4. MAN-SRC-011-D-PRIVACY: auditar privacidad/consentimiento/avisos/retención y accesos del micrófono; no proponer instrucciones para vigilancia encubierta.
  5. MAN-SRC-011-E-BATTERY: validación técnica de descarga de batería, consumo, batería interna, pruebas de corriente, prueba temporal, batería y alternador por modelo/OEM.
  6. MAN-SRC-011-F-NAVIGATION: corregir navegación M8/M9/M10 solo después de cerrar auditoría y crear respaldo; probar enlaces con navegador.
  7. MAN-SRC-011-G-M8-M10: diseñar recuperación de contenido faltante en M8–M10, sin publicar valores o procedimientos no aprobados.
- **Pendientes:** inspección visual de los 23 medios; cotejo detallado de Partes I–VI; confirmación de cuál fuente es normativa; prueba real responsive y navegación; validación técnica autorizada de circuitos y procedimientos.
- **Criterio de cierre:** cobertura completa y trazable de cada elemento fuente, diferencias resueltas o explícitamente bloqueadas, hallazgos priorizados, revisión técnica cuando aplique, y evidencias de pruebas. No marcar completa por haber leído solo el texto extraído.

## Regla de continuidad
Al cerrar cada bloque, registrar resultados y continuar automáticamente con el siguiente bloque de auditoría que tenga evidencia disponible. No cambiar contenido técnico mientras la fase de auditoría permanezca abierta.



### MAN-SRC-011-B — inspección visual de Parte VII (avance)
- **Estado:** revisión visual inicial de los 23 medios completada mediante hoja de contacto e inspección individual; relación exacta imagen–párrafo y aprobación técnica pendientes.
- **Hallazgos prioritarios:** imágenes 1–2 ubican micrófono en revestimiento superior, una junto a etiqueta de airbag; revisar airbags frontales/de cortina y privacidad/consentimiento. Imágenes 12–13 muestran puntas metálicas en conectores, con riesgo de deformación/corto. Imagen 20 presenta comprobación de fusibles sin condiciones completas de herramienta/circuito. Imagen 22 asocia amperajes con sistemas de forma general y no debe entenderse como tabla universal.
- **Otros pendientes:** validar pinout del parlante (imagen 5), orientación/pinout GV58LAU (imagen 14), imagen de dispositivo envuelto sin contexto (15), foto de instalación (16), componente de puerta sin pie (17), e ilustración de cableado de encendido (19).
- **No realizado:** no se redactaron textos alternativos definitivos, no se movieron/reemplazaron imágenes y no se editó HTML.



### MAN-SRC-011-C — cotejo de Parte VII: pruebas, entrega, desinstalación, reactivación y fallas
- **Estado:** lectura de DOCX líneas 142–901 y contraste estructural con módulos 4, 6, 7, 8, 9 y 10 realizados; cambios de HTML bloqueados hasta completar auditoría general.
- **Pruebas/entrega:** 8.1 usa probador incandescente sin suficientes límites de uso; 8.2 requiere validar estados LED por modelo/firmware; 8.3/8.4 necesitan cotejo de formularios, canales corporativos, privacidad de IMEI/SIM/fotos y trazabilidad de monitoreo; 8.5–8.9 deben desglosarse en checklist verificable.
- **Desinstalación:** VIII 1.1–1.11 está ausente como flujo completo en web; incluye localización, identificación, restauración, pruebas, OT, fotos, monitoreo y cierre.
- **Reactivación:** IX está ausente como flujo web; diferenciar unidad vigente/descontinuada, autoridad, compatibilidad y registro.
- **Diagnóstico:** M8 solo contiene dos filas frente a las fallas X.1–X.3.4b. Fuente tiene numeración duplicada 2.4 y un punto de lista vacío; se menciona pin 85 en diagnóstico que debe cotejarse con M7.
- **Siguiente:** continuar la auditoría de la primera parte de Parte VII (líneas 1–141) y mapear todos los medios; luego continuar Partes I–VI.



### MAN-SRC-011-D — periféricos y requisitos generales de instalación (avance)
- **Estado:** cotejadas las líneas 1–141 de Parte VII contra M2, M4, M5, M7, M9 y M10.
- **Brechas:** procedimiento completo de parlante, buzzer, sensor de temperatura y combustible no está publicado; requisitos generales de seguridad, alimentación, tierra, tendido, antena, accesorios y aceptación están repartidos o parciales.
- **Riesgos:** micrófono sin consentimiento/aviso de ocupantes ni política de audio; ubicaciones superiores deben verificarse contra airbags; imagen de sondeo de conectores y uso de probador incandescente requieren límites; relés/bloqueo continúan bloqueados por contradicciones y validación OEM.
- **Editorial fuente:** frase incompleta de sensor de temperatura (línea 52), frase extensa en parlante (19) y cierre de normas con puntuación deficiente (141).
- **Siguiente:** seguir con el cotejo de Partes I–VI requisito por requisito, y continuar revisando imágenes/tablas de cada parte.


### MAN-SRC-011-E — Parte I: presaberes y glosario (avance)
- **Estado:** cotejo inicial de líneas 87–138 del DOCX Parte I contra M1 realizado; auditoría completa de Parte I aún pendiente.
- **Hallazgos:** fuente ©2026 vs tabla/footer M1 ©2025; falta reproducir/decidir dedicatoria, agradecimientos e introducción; definición de triangulación debe precisarse; siete competencias no están trazadas una por una; glosario web difiere del fuente y tiene numeración 14→16 y 17 duplicado.
- **Contenido sin fuente identificada:** comandos SMS genéricos, A-GPS/LBS detallado, magnitudes/PWM y regla «Use siempre Add-a-Fuse»; buscar procedencia en Partes II–VII/fichas OEM.
- **Pendientes:** verificar concepto de «polling», tratamiento de datos de instalación, inmovilización remota y afirmación de apagado seguro; no editar M1 hasta cerrar auditoría global.


### MAN-SRC-011-F — modelos GPS, pinouts e imágenes de Parte I (avance)
- **Estado:** cotejadas líneas 139–175 y hoja visual de 14 imágenes legibles contra M2.
- **Discrepancias críticas:** rango de alimentación GV300W/GV310LAU texto 8–36 V vs etiquetas visuales que parecen indicar 8–32 V; GV58 tiene IO programables pero M2 los presenta como funciones fijas; GV75W imagen muestra 11 conductores y M2 solo documenta cuatro; recomendación de eliminar conector sin respaldo OEM; IP67 no confirmado por texto fuente; conexión GND primero sin fuente.
- **Pendientes:** verificar fichas OEM por modelo/revisión, mapear imagen a pinout y funciones, revisar los 14 medios individualmente, y validar todas las funciones que requieren programación.
- **No se modificó M2 ni se alteró ningún pinout.


### MAN-SRC-011-G — herramientas y preparación logística (avance)
- **Estado:** cotejadas Parte I líneas 176–224 y Parte II líneas 1–132 con M5 y búsqueda de menciones en los diez HTML.
- **Hallazgos:** M5 incluye desarmadores, probador, cutter, pelacables y crimpadora; no tiene sección completa de multímetro; el checklist logístico de GPS/arnés/OT/cinta/fajillas/terminales/relé/botón SOS no está desarrollado en M5; «Otros materiales utilizados» queda sin lista.
- **Riesgos:** fuente propone pinchar conductores con puntas de multímetro y describe medición de corriente sin método suficiente; contradicción sobre probador incandescente y riesgo SRS/BCM/ECU/CAN.
- **Pendientes:** inspeccionar los 33 medios de Parte II; cotejar M5 por párrafo; confirmar herramientas avanzadas citadas en README con Partes III–VII; no modificar M5 hasta completar auditoría.


### MAN-SRC-011-D-PRIVACY — privacidad, consentimiento y confidencialidad del micrófono (revisión complementaria)
- **Estado:** auditoría de cobertura completada; cualquier redacción operativa queda bloqueada hasta aprobación de política corporativa.
- **Fuente:** Parte VII, «Consideraciones de Instalación», «Ubicación del micrófono» y «Consideraciones del Servicio»; Parte VI §6.10 «Servicio de Micrófono». Artifact 15602995648, SHA-256 ZIP a0a66e1644477cd272bea430ed4e591263d592e7c645402b8115e5c8051e34a4.
- **Hallazgo fuente:** micrófono a solicitud del cliente y servicio contratado; confidencialidad hacia terceros y discreción sobre ubicación. No se define expresamente aviso/consentimiento de conductores y ocupantes, finalidad y alcance de grabación, activación/desactivación, acceso, retención, eliminación ni gestión de solicitudes.
- **Hallazgo web:** M2 documenta pines generales de micrófono/audio (líneas 137–174); M4 solo menciona micrófonos en la planificación del arnés (línea 42). No se encontró aviso/consentimiento, controles de acceso, retención ni política de audio.
- **Riesgo:** la confidencialidad del técnico no sustituye consentimiento informado ni aviso a personas captadas. Las indicaciones de ocultar el micrófono o no revelar su ubicación no deben presentarse como autorización para grabación encubierta.
- **Dependencia:** política aprobada por la empresa/propietario del servicio que defina consentimiento, aviso, propósito, acceso autorizado, retención, eliminación y gestión de incidentes/solicitudes. No inventar política ni asesoría legal.
- **Plan:** documentos/gestion/Plan_implementacion_UX084.md.

### Resultado MAN-SRC-011-D-PRIVACY — privacidad y audio
- Revisión complementaria completada: Parte VII exige servicio a solicitud del cliente y confidencialidad, pero no define aviso/consentimiento de ocupantes, finalidad, activación, acceso, retención o eliminación.
- M2 contiene pines generales de micrófono/audio; M4 solo referencia el micrófono como componente del arnés.
- **Estado:** brecha P0 confirmada; implementación bloqueada hasta política corporativa aprobada. No se añadieron instrucciones de ocultamiento ni captación.
- Plan UX084; sin cambios de código.



### MAN-SRC-011-F-NAVIGATION — navegación M8/M9/M10: verificación estática
- **Estado:** verificación estática completada; no se detectan anchors internos rotos ni se justifica una corrección de código. Prueba real de navegador pendiente.
- **Evidencia:** M8 blob 78824c38e93bd0ce2136b8c8575353c564f18222; M9 blob bef3fddd9d9c16334f266d02fc1c73a805a8ebb6; M10 blob e362eaf4e9f084e38571280fea91176b6361e1b3; navigation.js blob 70c01ebb3c4fe39e18f6f2eb83f516c7ea73b806.
- **Hallazgos:** M8/M9/M10 contienen 1/2/3 acordeones; navigation.js asigna dinámicamente IDs tema-m8-1, tema-m9-1..2 y tema-m10-1..3 y genera enlaces correspondientes. IDs actuales únicos: 5/6/7; hashes internos revisados válidos; enlaces «Volver al Índice Principal» apuntan a ../index.html.
- **Recursos textuales:** style.css, main.js, navigation.js e image-layout.js existen en las rutas relativas auditadas. El fetch de texto no puede decodificar warning_icon.png por ser binario; no se interpreta como ruta rota.
- **Restricción:** no cambiar navigation.js ni módulos sin evidencia de fallo reproducible. No se afirma prueba de navegador real.
- **Plan:** documentos/gestion/Plan_implementacion_UX085.md.

### Resultado MAN-SRC-011-F-NAVIGATION — navegación M8/M9/M10
- Verificación estática PASS: M8/M9/M10 tienen 1/2/3 acordeones; navigation.js asigna IDs dinámicos y genera anchors a la página correspondiente.
- IDs únicos: 5/6/7; hashes internos válidos; retorno al índice presente.
- No se modifica código al no detectarse fallo reproducible. QA real de navegador/teclado/lector sigue pendiente.



### MAN-SRC-011-G-M8-M10 — recuperación segura de contenido M8–M10
- **Estado:** recuperación editorial segura implementada y revisada estáticamente; los procedimientos eléctricos detallados permanecen excluidos/bloqueados.
- **M8:** MAN-UX-EDT-143 incorpora flujo de triage de seis pasos y tabla de ocho síntomas con primera verificación no invasiva y derivación a monitoreo/técnico responsable. Commit 16fc2c17847c038eb76d9da43443361f0fa00438.
- **M9:** MAN-UX-EDT-144 incorpora evaluación de factibilidad y suspensión para híbridos/EV, Push Start/Smart Key, pesados/refrigerados, motocicletas y alta gama. Commit 61ba35d91de85e16a7cd24e0879c18119f8aeafe.
- **M10:** MAN-UX-EDT-145 elimina afirmaciones específicas no respaldadas sobre VAG/Toyota-Lexus/BMW-Mini y remite a documentación OEM por modelo/año/versión. Commit 5828ffa0c760f8d182377117331f84cae02bf0d3.
- **Límites:** no se trasladan valores de consumo/corriente, pinouts, fusibles, relés, cortes, restauración de circuitos ni procedimientos de batería. Se mantiene bloqueada la validación técnica OEM.
- **Plan:** documentos/gestion/Plan_implementacion_UX086.md.

### Resultado MAN-SRC-011-G — M8/M9/M10
- Recuperación editorial segura confirmada: M8 triage de seis pasos y ocho síntomas no invasivos; M9 evaluación de factibilidad y suspensión; M10 cautelas OEM en vez de afirmaciones no respaldadas.
- Se excluyen valores de corriente/consumo, pruebas en serie, fusibles, relés, cortes, restauración de circuitos y procedimientos de batería sin revisión técnica/OEM.
- **Estado:** alcance editorial seguro completado; procedimientos técnicos y QA de navegador permanecen pendientes.



### MAN-SRC-011-E-BATTERY — auditoría de consumo parasitario, batería y sistema de carga
- **Estado:** revisión de seguridad y cobertura completada; implementación de procedimientos bloqueada por validación técnica/OEM.
- **Fuente:** Parte VII, diagnóstico de consumo parasitario, prueba comparativa con GPS conectado/desconectado, prueba temporal de alimentación a ignición, batería interna, batería y alternador. Artifact 15602995648, SHA-256 ZIP a0a66e1644477cd272bea430ed4e591263d592e7c645402b8115e5c8051e34a4.
- **M8 actual:** blob 78824c38e93bd0ce2136b8c8575353c564f18222; solo registra el reclamo de descarga de batería y deriva a evaluación técnica, sin publicar valores ni mediciones.
- **Riesgos fuente:** criterio ±0,60 mA ambiguo/no universal; tiempos de reposo variables; multímetro en serie con riesgo de sobrecarga/fusible; prueba temporal de alimentación a ignición con posibles funciones afectadas; recomendación de desconectar batería 24–48 h no universal; valores de batería condicionados por química/temperatura/estado.
- **Decisión:** mantener M8 en triage no invasivo. No publicar umbrales, valores, pruebas en serie, alimentación temporal, desconexión de batería ni diagnósticos de alternador sin procedimiento aprobado y especificaciones OEM.
- **Plan:** documentos/gestion/Plan_implementacion_UX087.md.

### Resultado MAN-SRC-011-E-BATTERY — batería y consumo parasitario
- Revisión de seguridad completada. M8 mantiene triage no invasivo de descarga de batería.
- Se excluyen el criterio ±0,60 mA como límite universal, medición de corriente en serie, prueba temporal a ignición, desconexión 24–48 h y valores de batería/alternador sin procedimiento OEM.
- **Estado:** auditoría completada; implementación técnica bloqueada por falta de aprobación OEM/empresa. No se modifica M8.



### MAN-SRC-011-G-TOOLS — cotejo visual y textual de herramientas M5
- **Estado:** inspección de 33 medios de Parte II completada; cotejo M5 por párrafo completado; cambios HTML bloqueados hasta concluir auditoría global.
- **Fuente:** Parte I líneas 176–224 y Parte II líneas 1–132; artifact 15602995648, SHA-256 ZIP a0a66e1644477cd272bea430ed4e591263d592e7c645402b8115e5c8051e34a4.
- **Medios:** 33 archivos; 28 raster y 5 WDP/WMF/EMF. Los 5 no raster se convirtieron localmente para inspección visual; WMF/EMF muestran encendido con llave/tablero e interacción con mando de cambios. Se detectaron duplicados visuales y equivalencias ya registradas; no duplicar ni reemplazar sin cotejo de hash/identidad.
- **M5 actual:** desarmadores, multímetro básico, probador de línea, cutter, pelacables y remachadora descritos; imágenes _3/_6 quedan en «Otras Herramientas». La sección «Otros materiales utilizados» está vacía.
- **Brechas:** multímetro sin método completo ni límites seguros de corriente/continuidad; probador de línea sin advertencia específica de riesgo incandescente para SRS/BCM/ECU/CAN; otras herramientas sin descripción textual completa; no hay checklist de preparación logística; image7 terminales e image9 materiales sin integración contextual; image8 relay gris sin identidad OEM suficiente; image6 adhesivo sin justificación de uso.
- **Decisión:** no integrar image8 ni dar pinout/uso a terminales/adhesivo; no añadir mediciones eléctricas ni pasos de probador sin revisión técnica. Preparar propuesta de checklist logístico condicionado a OT/modelo, sujeto a cierre de auditoría global.
- **Plan:** documentos/gestion/Plan_implementacion_UX088.md.

### Resultado MAN-SRC-011-G-TOOLS — cotejo M5
- 33 medios de Parte II inspeccionados visualmente (28 raster y 5 WDP/WMF/EMF convertidos).
- M5 cubre texto de herramientas principales; Otras Herramientas carece de descripción y Otros materiales utilizados está vacío. Checklist logístico no incorporado.
- Probador de línea y multímetro tienen cobertura parcial; no se copiarán pasos peligrosos de sondeo/corriente ni se publicarán límites sin revisión técnica.
- Image6 adhesivo, image7 terminales, image8 relé gris e image9 materiales permanecen sin integración; image8 bloqueada por identidad/pinout no confirmados.
- **Estado:** auditoría visual/textual completada; M5 no se modifica hasta cierre de auditoría global.



### MAN-SRC-011-A-MASTER — reconciliación de versión maestra PDF/DOCX
- **Estado:** comparación textual/estructural completada; fuente normativa de contenido aún requiere confirmación del responsable.
- **Fuentes:** PDF blob 2fb4f9e24421a53108803d5e1a4c140c560a8def (13,957,866 bytes) y siete DOCX (Parte I 49f85292df0ae2eabe6e7ec538f9025ef462ce84; II ca4b40a7f713224b93b77fc8923445afa6a94cf0; III 3d1e74284d2afffedefe45fd91a540a8b7f69047; IV 8cd3a2a4a845585b8d93b209df58bc72fbb9642e; V 74d3f58116a5b4f46ab42037edec2c91a651e80c; VI 804fab4a4f43d580b198a750d0370ade2522cfed; VII a1804cb21d53d25f32bb5affb9dc0c79935a5c12).
- **Confirmación existente:** el checkpoint registra que el PDF es una compilación de los siete DOCX; la comparación actual confirma amplio solapamiento, pero no identidad de versión.
- **Diferencia material:** DOCX Parte VII contiene diagnóstico ampliado de consumo parasitario con pruebas comparativas GPS conectado/desconectado, tiempo de reposo y criterios de interpretación; el texto PDF de 115 páginas no contiene «consumo parasitario», ni la comparación A/B, ni el criterio ±0,60 mA. PDF p.109 (página impresa 34) sí incluye parte del diagnóstico de batería interna, por lo que el contenido está relacionado pero no es equivalente.
- **Resultado:** el PDF no puede tratarse como copia textual completa de los siete DOCX. No se determina automáticamente cuál es más reciente o aprobada; se requiere designación del responsable.
- **Restricción:** conservar ambos, registrar diferencias y no borrar/reemplazar fuente. No usar un contenido exclusivo de DOCX VII como normativo hasta confirmación.
- **Plan:** documentos/gestion/Plan_implementacion_UX089.md.

### Resultado MAN-SRC-011-A-MASTER — comparación de fuentes
- Comparación textual/estructural completada: el PDF de 115 páginas y los siete DOCX tienen amplio solapamiento, pero no son idénticos.
- Diferencia material: DOCX VII contiene diagnóstico ampliado de consumo parasitario y prueba A/B GPS conectado/desconectado, ausentes del PDF. PDF p.109/impresa 34 incluye parte de batería interna.
- **Estado:** comparación completada; designación de fuente maestra aprobada pendiente del responsable. No se elimina ni sustituye ninguna fuente.



### MAN-SRC-011-E-PRESABERES — cotejo de Parte I §§1–3 frente a M1
- **Estado:** auditoría de contenido completada; cambios M1 bloqueados hasta cerrar auditoría global y resolver procedencia.
- **Fuente:** Parte I DOCX líneas 87–138; PDF p.2 (dedicatoria, agradecimientos, propiedad ©2026 y datos editoriales). Blobs Parte I 49f85292df0ae2eabe6e7ec538f9025ef462ce84 y PDF 2fb4f9e24421a53108803d5e1a4c140c560a8def.
- **Cobertura:** M1 tiene introducción y §§1.1–1.4 con contenido reorganizado; presaberes no trazan individualmente las siete competencias; glosario tiene 18 entradas frente a 14 de fuente, con reordenamientos, términos añadidos y conceptos fuente ausentes.
- **Discrepancias:** fuente ©2026 vs M1/footer ©2025; dedicatoria/agradecimientos y datos editoriales no publicados; definición «Triangulación» reproduce el término fuente pero debe revisarse técnicamente (cálculo GNSS por diferencia temporal corresponde a trilateración, no triangulación).
- **Contenido web sin respaldo localizado en DOCX I–VII:** comandos SMS genéricos AT+APN/AT+SERVER/AT+REPORT, A-GPS, LBS, GLONASS, ICCID y referencias PWM; requieren procedencia/documentación de fabricante y no deben tratarse como contenido aprobado.
- **Glosario:** fuente incluye Ubicación (Pooling), Pruebas Manuales, Pruebas de Plataforma, Orden de Trabajo y Datos de instalación; M1 reordena/renombra, no conserva trazabilidad uno a uno. La palabra «Pooling» puede ser error fuente; no corregir sin decidir término correcto.
- **Plan:** documentos/gestion/Plan_implementacion_UX090.md.

### Resultado MAN-SRC-011-E-PRESABERES — auditoría inicial Parte I
- Matriz actualizada con diferencias de front matter/copyright, siete competencias, glosario y contenido técnico sin fuente.
- Se registra que M1 y la fuente no son una transcripción uno a uno. Los comandos SMS, A-GPS, LBS, GLONASS, ICCID y PWM requieren procedencia.
- **Estado:** cotejo inicial completado; auditoría completa Parte I y decisión editorial pendientes. M1 no se modifica.


### Resultado MAN-SRC-011-F — cotejo complementario de etiquetas y pinouts (2026-12-02)
- **Estado:** revisión visual de recursos publicados y auditoría estática completadas; validación OEM bloqueada.
- **GV300W/GV300LAU:** etiquetas consultadas muestran 8–32 V frente al rango textual 8–36 V; discrepancia abierta por variante/revisión.
- **GV300W/GV310LAU:** IN1/OUT1/OUT2 y señales AD requieren configuración acreditada; las funciones apertura/pánico/bloqueo publicadas en M2 no quedan demostradas solo por las etiquetas.
- **GV58LAU:** naranja IN1/OUT3, amarillo OUT2, verde OUT1; no se validan como funciones fijas de pánico/apertura/bloqueo.
- **GV75W:** once conductores visibles en etiqueta; M2 describe cuatro. IP67 y recomendación de eliminar el conector no confirmadas por evidencia disponible.
- **Audio GV300:** MICP/AGND y EARP/EARN requieren descripción exacta; no asumir que AGND equivale a negativo dedicado de micrófono.
- **Restricción:** no modificar M2 ni publicar pinouts corregidos sin manual OEM por modelo, revisión y mercado, además de configuración/firmware cuando aplique. No aplicar conexiones directas ni extrapolar funciones entre modelos.
- **Pruebas:** revisión visual de nueve imágenes web y dos etiquetas; lectura estática de M2 líneas 54–312; inventario de assets y SHA verificados. Sin pruebas eléctricas ni validación OEM.
- **Siguiente:** obtener fichas oficiales exactas, completar revisión de los 14 medios originales y resolver las asignaciones de IO antes de cualquier cambio editorial.
- **Plan:** documentos/gestion/Plan_implementacion_UX092.md.



### Resultado MAN-SRC-011-G-TOOLS — cotejo actualizado M5 (2026-12-02)
- **Estado:** auditoría documental actualizada; brechas editoriales identificadas; implementación sigue bloqueada hasta completar auditoría global y validar cualquier contenido eléctrico.
- **M5 actual:** blob `1cf9ad6ae0aaf4e52c698738e7e3456d48fa2ca7`. Se confirma sección básica de multímetro en líneas 58–68; por tanto, el registro anterior «no tiene sección completa» se actualiza a **cobertura parcial**.
- **Multímetro:** no trasladar la medición de corriente desde batería ni sondeo/pinchado de conductores descritos en fuente sin procedimiento aprobado, instrumento, protección y límites específicos.
- **Probador:** cobertura general; advertencias sobre SRS, BCM, ECU y CAN están repartidas en secciones posteriores. La fuente advierte riesgos del probador incandescente; no usarlo como recomendación general.
- **Otras herramientas:** ratchet/juego de llaves y pinza de corte aparecen en imágenes sin explicación individual suficiente.
- **Materiales/logística:** «Otros materiales utilizados» está vacío y no se localizó un checklist desarrollado de preparación logística.
- **Pruebas:** cotejo de M5 líneas 31–180 y 184–300 con el texto extraído de Parte I; no se realizaron mediciones ni pruebas eléctricas. Sin cambios HTML/CSS/JS/assets.
- **Plan:** documentos/gestion/Plan_implementacion_UX094.md.


### Resultado MAN-SRC-011-E-PRESABERES — búsqueda literal de procedencia M1
- **Estado:** búsqueda literal en el corpus documental completada para los términos señalados; auditoría global y aprobación editorial permanecen abiertas.
- **Evidencia:** artifact 15602995648; ZIP SHA-256 `a0a66e1644477cd272bea430ed4e591263d592e7c645402b8115e5c8051e34a4`; siete textos DOCX I–VII y texto PDF inspeccionados.
- **Resultado:** cero coincidencias literales para AT+APN, AT+SERVER, AT+REPORT, A-GPS, LBS, GLONASS, ICCID, PWM, Micro2 y Add-a-Fuse. «Triangulación» aparece en Parte I/PDF; «Trilateración» no aparece.
- **Decisión:** mantener esos contenidos M1 como sin fuente localizada en el corpus, no como contenido técnico aprobado. «Use siempre Add-a-Fuse» no debe considerarse regla universal. La terminología GNSS requiere revisión técnica. No modificar M1.
- **Límite:** búsqueda literal; no prueba ausencia de fuentes externas ni descarta equivalentes semánticos.
- **Plan:** documentos/gestion/Plan_implementacion_UX095.md.
