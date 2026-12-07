# Tareas activas 38 — registro consolidado del Manual

- **Fecha:** 2026-12-07.
- **Rama:** `redesign/manual-ux-2026-11-30`.
- **HEAD al consolidar:** `cb9b5c72c7b49560c8ba0ab49879c32238bfa085`.
- **Registro maestro vigente:** este archivo; `Tareas_activas.md` es el índice corto.
- **Histórico:** `Tareas_activas_historico_2026-12-07.md` conserva íntegro el registro raíz anterior. `Tareas_activas_2.md` a `Tareas_activas_29.md` y `Tareas_activas_31.md` a `Tareas_activas_37.md` se conservan como registros históricos. `Tareas_activas_30.md` no existe en el árbol actual ni en el árbol histórico consultado; no se inventa ni se reconstruye su contenido.
- **Auditoría visual única vigente:** `documentos/gestion/Auditoria_QA_Visual_Funcional_2026-12-07.md`.
- **Restricción:** la fase de auditoría no modifica código productivo.

## P0 — MAN-QA-VISUAL-FUNCIONAL-002: auditoría visual y funcional desde cero
- **Estado:** ABIERTA; auditoría en curso. Hallazgos confirmados QA-VIS-001 a QA-VIS-016. M1: texto PDF pp. 5–8 cotejado. M2: texto de modelos PDF pp. 9–13 cotejado. M3: texto de recepción/preinstalación PDF pp. 20–35 cotejado; tres figuras fuente verificadas visualmente. Quedan pendientes cotejos visuales, Beta y validaciones técnicas.
- Comparar el PDF consolidado y las siete partes Word con M1–M10. Mantener M11/M12 como manuales complementarios diferenciados.
- Revisar contenido, jerarquía, fotografías, iconos, triángulos, infografías, formularios, órdenes, dimensiones, recortes Word, posición, proporción, secuencia, acordeones, navegación, animaciones y videos.
- **Registro único:** `documentos/gestion/Auditoria_QA_Visual_Funcional_2026-12-07.md`.
- **Plan formal:** `Plan_MAN-QA-VISUAL-FUNCIONAL-002.md`.
- **Aclaración editorial obligatoria:** portada independiente; introducción resumida/enlazada en el panel lateral y desarrollada al inicio de M1 después de la portada; tabla de contenido del PDF sustituida por navegación lateral propia; el panel debe seguir la ubicación visible del usuario; glosario al final de los módulos es correcto.
- **Avance M1:** introducción coincide con PDF p. 5; presaberes cotejados con p. 6; conocimientos y glosario presentan diferencias registradas en QA-VIS-002/003; cambio «Triangulación/Trilateración» en QA-VIS-004. La ubicación final del glosario es correcta. No se identificaron medios fuente en esos pasajes.
- **M2:** QA-VIS-005/006/007/008/009 registran precauciones GV58LAU omitidas, contradicción de conexión GV75W, especificaciones añadidas sin respaldo, punto de tierra incompleto y diferencia de versiones GV58LAU omitida. Requieren validación/corrección en fase posterior.
- **Navegación:** QA-VIS-001 confirma por inspección estática que navigation.js actualiza aria-current por hash/popstate, pero no sincroniza el scroll manual. Corrección reservada para la fase posterior.
- **Restricción:** no modificar código ni recursos productivos durante la auditoría.

## P1 — MAN-UX-NAV-STRUCTURE-001: jerarquía y lectura
- Alinear los 12 subtemas del panel lateral de M3 con bloques reales del contenido.
- Representar subtemas importantes de todos los módulos en el panel lateral.
- Mantener el panel lateral sticky/fijo y sincronizar tema activo con el contenido visible.
- Abrir el contenido inicial/contextual sin clic innecesario; los 66 acordeones de M1–M12 están cerrados por defecto (cero activos); conservar enlaces profundos y avance automático sin saltos.
- **Estado:** hallazgos confirmados; corrección posterior pendiente. La estructura editorial aclarada el 2026-12-07 (glosario al final, introducción en panel y comienzo de M1, navegación lateral en sustitución de la tabla de contenido PDF) es requisito válido, no incidencia.

## P1 — MAN-UX-IMAGE-FIDELITY-001: dimensiones, recortes y composición
- Mantener infografías con el tamaño editorial actual y el mismo límite de presentación que las órdenes.
- Calcular tamaño de fotografías/diagramas según proporción y posición fuente.
- Obtener marco, recorte `a:srcRect`, relleno y orientación de figuras Word.
- No aprobar raster extraído sin comparar el recorte visible en Word/PDF.
- Conservar figuras compuestas y secuencias originales.
- **Estado:** abierto; M4 pp.41–42, Parte II image15 y Parte IV image34/image36 coinciden visualmente en recurso/composición/contexto; escala global pendiente.

## P1 — MAN-UX-ICON-CALLOUT-001: iconos y triángulos
- Verificar Check Engine, EPC, Lock, Unlock y testigos como iconos.
- Ajustar escala del Check Engine y triángulos según fuente; el triángulo amarillo de M7 está en dos figuras de ancho completo y debe tratarse como icono.
- Restituir el indicador amarillo de nota importante ausente en M4.
- Mantener Lock/Unlock como recursos individuales (la extracción compuesta image13 no debe publicarse) y reconciliar notas contradictorias en matrices.
- **Estado:** hallazgos registrados; implementación pendiente.

## P1 — MAN-QA-RESPONSIVE-302-TRIAGE-001: 34 incidencias responsive
- Revisar run `47846422017` (149 ejecuciones, 34 incidencias).
- Clasificar por módulo, viewport, elemento, tipo y gravedad; separar avisos externos de YouTube.
- Repetir QA tras la fase de correcciones.
- **Estado:** workflow FAILURE; clasificación pendiente. axe-core y navegación/teclado SUCCESS.

## P1 — MAN-MIGRACION-INTEGRAL-PDF-DOCX-001: paridad de contenido y medios
- Continuar cotejo de siete fuentes Word y PDF consolidado; conteos automáticos no prueban cobertura.
- Completar cotejo de 21 medios restantes de Parte VI (25 medios únicos extraídos; 30 referencias contextuales).
- Resolver recortes y medios WDP/WMF/EMF y revisar páginas vectoriales/históricas.
- Mantener excluidas las imágenes con marcas de agua de Parte V hasta contar con alternativa autorizada; no importar diagramas/pinouts de Parte VI sin validación OEM.
- Revisar la discrepancia de orden F29/RY02 Ford Territory: PDF presenta F29 antes de RY02; M7 presenta RY02 antes de F29. Confirmar directamente en el DOCX antes de decidir la secuencia.
- Reconciliar estados antiguos antes de cerrar tareas.
- **Estado:** ABIERTA; prioridad alta.

## Historial de tareas y antecedentes pendientes de revalidación
- Parte I: triage textual completado; dos validaciones técnicas pendientes.
- Parte II: ocho candidatos revisados; omisiones puntuales migradas; cotejo visual de formularios/órdenes pendiente.
- Parte III: 91 candidatos revisados; 13 medios sin coincidencia perceptual cercana y Beta pendiente.
- Parte IV: 20 candidatos de omisión y 62 adicionales revisados; algunos recursos bloqueados por falta de validación OEM.
- Parte V: triage textual y 31 medios clasificados; playback y escala visual pendientes.
- Parte VI: triage textual completado; 25 medios/30 referencias, 21 medios por cotejar y recortes Word pendientes.
- Parte VII: 231 candidatos textuales triados; un bloque retenido por privacidad; cotejo gráfico pendiente.
- Estos registros históricos de tareas no se consideran evidencia de la auditoría nueva; todos los elementos deben verificarse de nuevo contra las fuentes y el código actuales.

## P2 — MAN-M7-QR-PLAYBACK-001: reproducción audiovisual
- Confirmar Play y salida real de video/audio de cuatro IDs únicos usados en seis reproductores M7.
- Revisar enlaces alternativos y viewports 360/390/768/1024/1366 px.
- **Estado:** integración estática completada; playback manual pendiente.

## P2 — MAN-PARIDAD-TECNICA-001: validaciones de fuente
- Confirmar GV50Lau/GV58LAU con fuente OEM.
- Validar afirmación del LED interno del probador digital antes de publicarla.
- Mantener pendientes medios no estándar y decisiones de privacidad/uso de micrófono hasta tener evidencia.
- Actualizar `README.txt`: sus 18 secciones aparecen marcadas como completas y no reflejan las tareas abiertas actuales.
- **Estado:** pendientes heredados; requieren reconciliación.

## Reglas de mantenimiento
1. Incorporar nuevas tareas y cambios de estado solo en este registro maestro.
2. No duplicar una tarea con otro ID; actualizar la existente y enlazar evidencia.
3. Toda incidencia de la auditoría vigente se registra exclusivamente en `documentos/gestion/Auditoria_QA_Visual_Funcional_2026-12-07.md`; no crear auditorías paralelas por módulo.
4. Conservar el historial de tareas; las auditorías obsoletas se eliminan por instrucción del responsable y no se recrean.
5. Al cerrar una tarea, registrar commit, pruebas, resultado y siguiente dependencia.


### Continuidad MAN-QA-VISUAL-FUNCIONAL-002 — M7 (2026-12-07)
- Se realizó inventario estático de `modulos/modulo7.html`: cinco acordeones principales, secciones de relés/señales/ignición/START/bomba/BCM/motocicletas, seis instancias de reproductor y cuatro IDs de video únicos.
- QA-VIS-022 registra que el mismo recurso compuesto `m7_bloqueo_seguros_iconos.png` se referencia dos veces en el apartado 7.2.2; debe compararse con la fuente antes de decidir si corresponde mantener una o ambas apariciones.
- Check Engine se encuentra en un contenedor genérico y requiere comprobación de escala en navegador; no se confirma defecto sin evidencia visual.
- El cotejo PDF/DOCX, imágenes, recortes, responsive y reproducción real de M7 sigue pendiente. No se modificó código ni assets.
- Se incorporó expresamente la aclaración de estructura editorial: glosario al final; introducción breve en el panel lateral y completa al inicio de M1; navegación lateral propia en sustitución de la tabla de contenido del PDF.

- QA estático M7: todas las rutas locales de las 53 imágenes comprobadas existen; seis reproductores con cuatro IDs; sin anclas rotas ni IDs duplicados. Las referencias repetidas quedan sujetas a cotejo contextual, no se eliminan durante auditoría.


### Continuidad MAN-QA-VISUAL-FUNCIONAL-002 — corrección de secuencia (2026-12-07)
- Se verificó que el informe vigente contiene cotejos textuales M1–M6 en orden, pero sus cierres visuales/funcionales siguen pendientes; M7 solo tiene inventario estructural/estático y no comparación completa PDF/DOCX.
- Se establece una puerta de avance estricta: completar primero todos los pendientes de M1, después M2 y así consecutivamente. No se inicia el siguiente módulo mientras el anterior tenga secciones o recursos sin clasificar.
- Próxima acción: retomar M1 y completar imágenes/medios, secuencia, tablas/formularios si existen, navegación, interacción y responsive. Los hallazgos existentes se conservan y no se duplican.
- M8–M10 no iniciados en esta auditoría. M11/M12 siguen como manuales complementarios separados.
- Restricción vigente: sin cambios de HTML/CSS/JS/assets durante auditoría.


### Continuidad MAN-QA-VISUAL-FUNCIONAL-002 — M1, sección 1.2 (2026-12-07)
- QA-VIS-023: los diez subapartados de «1.2. Fundamentos de Electrónica Vehicular» carecen de trazabilidad de fuente en el cotejo documentado (PDF pp.5–8 / DOCX Parte I párrs.109–182). Se clasifica como pendiente de evidencia, no como omisión confirmada.
- Inventario estático M1: cuatro acordeones; diez subapartados en 1.2; dos tablas en 1.2, tabla de glosario y dos iconos de advertencia; sin formularios ni iframes.
- M1 sigue abierto. No iniciar M2 hasta mapear/cotejar 1.2.1–1.2.10 y completar la cobertura visual/funcional de M1.


### Continuidad MAN-QA-VISUAL-FUNCIONAL-002 — trazabilidad de M1 1.2 (2026-12-07)
- Se inspeccionó el artefacto de extracción textual run 47842603679 / artifact 16070121595 y se verificaron los blobs actuales del PDF y las siete partes DOCX.
- La sección web M1 1.2 agrupa temas con correspondencias distribuidas entre Partes III, VI y VII; no corresponde a una sección equivalente de Parte I. QA-VIS-023 conserva el mapeo por subapartado y las diferencias pendientes.
- No se localizaron Ley de Ohm, P=V×I, PWM ni la clasificación analógica/digital en las siete fuentes principales. No usar los manuales complementarios para justificar esos contenidos.
- Diferencia entre fuentes: DOCX Parte VII incluye diagnóstico del alternador/sistema de carga; el PDF consolidado extraído no contiene «alternador».
- M1 permanece abierto; completar cotejo de 1.2 y revisión visual/responsive antes de M2.


### Continuidad MAN-QA-VISUAL-FUNCIONAL-002 — QA-VIS-024/025 (2026-12-07)
- QA-VIS-024: contenido de M1 1.2.1–1.2.3 (Ley de Ohm, P=V×I, PWM, analógico/digital y sentido de electrones) sin correspondencia directa localizada en las siete fuentes principales/PDF; aprobación técnica pendiente.
- QA-VIS-025: DOCX Parte VII párrs.1266–1291 desarrolla alternador/sistema de carga, pero el PDF consolidado no contiene ese bloque en su extracción textual; prevalencia documental pendiente.
- QA-VIS-023 sigue abierto para completar trazabilidad de 1.2. M1 continúa bloqueando M2. Sin cambios productivos.


### Continuidad MAN-QA-VISUAL-FUNCIONAL-002 — inventario visual M1
- Parte I DOCX párrs.109–182 y PDF pp.5–8 no contienen figuras didácticas para los bloques cotejados.
- Se inspeccionaron los dos usos web de warning_icon.png: triángulo amarillo con exclamación, icono de advertencia, 34×34 px en CSS; no es figura editorial.
- Las dos tablas web de M1 usan contenedor de scroll horizontal y ancho 100%; falta prueba en navegador para legibilidad, foco y scroll en 360/390/768/1366 px.
- M1 sigue abierto; no avanzar a M2.


### Requisito derivado de auditoría — QA-VIS-026 / M1 1.2 (2026-12-07)
- Registrar como criterio de evaluación y conservación las ampliaciones didácticas correctas de electrónica vehicular incorporadas después de la migración; la ausencia en el PDF/DOCX no basta para considerarlas defectos ni para retirarlas.
- Evaluar cobertura breve de corriente DC/AC, magnitudes eléctricas, polaridad, sistemas nominales 12/24 V, batería, alternador, regulación y distribución/protección eléctrica.
- Investigar y documentar de forma concisa el funcionamiento de encendido por llave, botón con Smart Key, tarjeta electrónica y arquitecturas modernas que autorizan/activan el arranque sin pulsar botón, incluyendo las que requieren pisar el freno.
- No ejecutar todavía cambios de contenido derivados de este requisito. Primero registrar evidencia y fuentes técnicas en la auditoría única; conservar el contenido complementario correcto y señalar cualquier inexactitud por separado.
- **Estado:** requisito registrado; pendiente de evaluación dentro del cierre de M1. M2 continúa bloqueado hasta completar M1.


### MAN-QA-VISUAL-FUNCIONAL-002 — avance del cotejo M1 1.2 (2026-12-07)
- Se incorporó a QA-VIS-023 una matriz individual para 1.2.1–1.2.10 con fuentes PDF/DOCX y clasificación de correspondencias directas, parciales y ampliaciones.
- Se identificaron pendientes técnicos concretos en QA-VIS-024: simplificación sobre sentido de corriente/electrones; referencia 12/24 V; rango analógico 0–12 V; prohibición general sobre PWM; instrucción universal Add-a-Fuse; alcance del sistema de carga.
- La matriz no aprueba globalmente el contenido ni cierra M1. QA-VIS-025 sigue pendiente por diferencia PDF/DOCX sobre alternador y QA-VIS-026 queda como requisito de evaluación adicional, sin implementación.
- Próximo: resolver validaciones técnicas documentales, cotejar frase por frase las tablas/avisos y revisar glosario/otros bloques de M1.


### MAN-QA-VISUAL-FUNCIONAL-002 — cotejo textual M1, 1.3 y glosario (2026-12-07)
- Se completó la comparación de 1.3 contra PDF p.7 y DOCX Parte I párrs.140–163. QA-VIS-002 conserva diferencias en fundamentos eléctricos, competencias de transmisión, herramientas, puntos B+/ACC/IGN, aislamiento y diagnóstico.
- Se completó la comparación del glosario contra PDF p.8 y DOCX Parte I párrs.166–182. QA-VIS-003 conserva los detalles fuente que deben restituirse: configuración, vigencia técnica, empalmes, firmeza de conexiones, relevador/circuitos, alerta silenciosa e inmediata, término «Ubicación (Pooling)», probador de línea/antes-después, ejecución de comandos, autorización/estado final y datos de contacto/ubicación/horario/servicio.
- Las entradas complementarias GNSS, trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID pueden conservarse; glosario al final de M1 es estructura correcta.
- No se modificó contenido productivo. Prueba visual de navegador y consulta externa técnica no disponibles en la conexión activa; quedan explícitamente pendientes y no se declaran aprobadas.


### MAN-QA-VISUAL-FUNCIONAL-002 — QA estructural estático M1 (2026-12-07)
- Inspeccionados HTML, CSS central, scripts de acordeones/navegación e inventario de recursos de M1.
- Resultado estático: 14 IDs sin duplicados; 3 enlaces internos con destino válido; dos tablas con contenedores .table-scroll; iconos warning 34×34 px; scripts locales referenciados presentes en el árbol de rama.
- La hoja CSS incluye breakpoints móvil/escritorio y estado focus-visible para .table-scroll; esto no sustituye pruebas de renderizado en navegador.
- Sin cambios productivos. Prueba visual móvil/escritorio y pruebas reales de interacción/teclado pendientes; M1 sigue abierto.


### MAN-QA-VISUAL-FUNCIONAL-002 — QA-VIS-027, introducción y presaberes M1 (2026-12-07)
- Cotejados propósito del manual y 1.1 contra PDF p.5–6 y DOCX Parte I párrs.109–138.
- El texto base se conserva. La sustitución «triangulación» → «trilateración» es precisión conceptual; se mantiene.
- Se registran como ampliaciones a validar: afirmación absoluta sobre SIM/cobertura y reportes; LBS como triangulación única; inmovilización/corte remoto «de forma segura» como garantía universal; consistencia de la lista GNSS.
- Inventario de Parte I: no se localizaron figuras didácticas en los párrafos de introducción/presaberes; los medios preliminares corresponden a portada.
- Sin cambios productivos. La consulta externa técnica no está disponible; no se inventan fuentes.
- Pendiente: cotejo final de tablas/avisos y comportamiento del contenido 1.1; revisar recursos globales y responsive de M1; obtener evidencia visual de navegador. M1 sigue abierto y M2 bloqueado.


### MAN-QA-VISUAL-FUNCIONAL-002 — QA-VIS-028, tablas/avisos y revisión estática M1 (2026-12-07)
- Cotejadas tabla 1.2.10, tabla del glosario y dos iconos de advertencia. La tabla de ubicaciones es complementaria y orientativa; los triángulos son iconos, no figuras didácticas.
- La regla universal «Use siempre Add-a-Fuse» permanece pendiente en QA-VIS-024; no se aprueba ni se convierte en instrucción general.
- Revisión estática de acordeones, navegación, búsqueda, foco y CSS responsive completada; se identifican atributos ARIA, cierre Escape, ciclo Tab y scroll de tablas.
- Chromium disponible, pero el sitio remoto no cargó en el tiempo de espera y no hay copia local. Sin capturas ni pruebas reales a 360/390/768/1366 px; no declarar PASS visual.
- Sin cambios productivos. M1 sigue abierto por restituciones editoriales y validaciones técnicas/visuales pendientes; M2 continúa bloqueado.


### MAN-QA-VISUAL-FUNCIONAL-002 — QA-VIS-029, alineación del bloque introductorio M1 (2026-12-07)
- Se detectó que `#m1-introduccion` fuerza `text-align:left`, mientras la regla general `.text-block` y `Normas_repositorio.md` requieren texto justificado.
- Confirmar si la excepción fue aprobada; si no, corregirla en la fase posterior de implementación. No modificar CSS durante auditoría.
- Estado: pendiente de resolución. M1 sigue abierto.


### Aclaración de alcance — MAN-QA-VISUAL-FUNCIONAL-002 (2026-12-07)
- La tarea actual es exclusivamente auditoría visual comparativa del manual web contra PDF y documentos Word.
- Registrar hallazgos únicamente en el archivo único de auditoría; no corregirlos durante esta fase.
- Prohibido modificar código, contenido web, CSS, JS, imágenes, estructura o recursos, así como implementar ampliaciones.
- La inspección estática de código no cuenta como comparación visual ni como evidencia de aprobación visual.
- Si no se puede visualizar el manual renderizado, dejar la comprobación visual pendiente y continuar con las comparaciones documentales que sí puedan verificarse. La implementación queda para una fase posterior con autorización expresa.


### MAN-QA-VISUAL-FUNCIONAL-002 — QA-VIS-030, comparación visual M1 (2026-12-07)
- Bloque considerado: propósito/introducción, presaberes 1.1, conocimientos 1.3 y glosario 1.4; PDF pp.5–8 y Word Parte I párrs.109–182.
- El inventario de medios Word ubica dos imágenes de Parte I en párrafos preliminares/portada (1 y 3), no en los párrafos 109–182. En HTML M1 hay dos iconos de advertencia; no son figuras fuente.
- La comparación visual lado a lado no pudo ejecutarse: sin navegador/capturas renderizadas del manual ni render de páginas PDF/Word en esta conexión. Extracción de texto, HTML o inventario no se contabilizan como prueba visual.
- Pendiente obtener evidencia visual y cotejar orden, alineación, proporciones, legibilidad, márgenes, listas, advertencias e iconos y tabla de glosario.
- No se modificó ningún archivo productivo del manual. M1 permanece abierto; M2 no inicia hasta completar auditoría visual.


### MAN-QA-VISUAL-FUNCIONAL-002 — QA-VIS-031, evidencia web M1 recuperada desde CI (2026-12-07)
- Se recuperó el artefacto `qa-visual-manual-303` del workflow Chromium/Playwright (run 47858867300; commit 77d4caf), con capturas de M1 en 320, 360, 390, 430, 768, 850, 1024 y 1440 px.
- En los ocho viewports: HTTP 200, sin overflow horizontal, dos imágenes cargadas, cero imágenes rotas/sin alt y cero errores JS/consola.
- El render web sí está disponible; queda pendiente conseguir renders de PDF pp.5–8 y Word Parte I párrs.109–182 para comparar visualmente lado a lado. La extracción textual/inventario no sustituye esos renders.
- La comparación entre el commit capturado y HEAD actual confirma que los cambios posteriores fueron documentales; no cambió el contenido productivo M1. Sin cambios en código/activos. M1 abierto; M2 bloqueado.


### MAN-QA-VISUAL-FUNCIONAL-002 — QA-VIS-032, clasificación de triángulos en M1 (2026-12-07)
- Las capturas Chromium muestran que «REGLA DE FUSIBLES» y «Importante: la ubicación no es universal» utilizan el mismo `warning_icon.png` amarillo y el mismo tratamiento visual.
- Se registra como clasificación pendiente, no como discrepancia confirmada de fuente: PDF pp.7–8 y Word Parte I párrs.109–182 no muestran figura equivalente que defina el icono.
- Contrastar el sistema visual general de notas importantes y advertencias en el resto del manual antes de proponer cambios. No modificar iconos ni estilos durante la auditoría.
- Se revisaron además los artefactos de Pages y extracción: no contienen originales PDF/DOCX ni renders M1. M1 sigue abierto; M2 bloqueado.


### MAN-QA-VISUAL-FUNCIONAL-002 — QA-VIS-033, tabla 1.2.10 comprimida en móvil (2026-12-07)
- Capturas Chromium de M1 a 320 y 390 px muestran la tabla de tres columnas excesivamente comprimida; encabezados y palabras se fragmentan en líneas muy cortas y las filas se alargan.
- El mensaje «Desliza horizontalmente» aparece aunque el reporte de M1 no detecta overflow del documento. El wrapper HTML usa `.table-scroll`, mientras la regla CSS de ancho mínimo 520 px solo se aplica a `.table-scroll--wide .control-table`; la variante no está asignada a esta tabla.
- Hallazgo responsive confirmado. La tabla es material complementario web, no una omisión de PDF pp.5–8/Word Parte I párrs.109–182.
- Corrección solo en fase posterior autorizada; no modificar HTML/CSS durante auditoría. Revisar también el glosario móvil. M1 abierto; M2 bloqueado.


### Actualización visual — QA-VIS-029 y tabla de glosario M1 (2026-12-07)
- Las capturas CI de M1 confirman visualmente que «Propósito del manual» aparece alineado a la izquierda en 390 y 1440 px, en contradicción con la norma editorial de texto justificado. QA-VIS-029 permanece confirmado; no modificar CSS durante auditoría.
- La tabla del glosario se revisó a 320/390 px: permanece dentro del viewport, sin recorte lateral evidente; los términos y definiciones se envuelven en varias líneas. Se mantiene como observación de legibilidad, sin nuevo hallazgo independiente.


### MAN-QA-VISUAL-FUNCIONAL-002 — requisitos ampliados y QA-VIS-034 (2026-12-07)
- La norma `Normas_repositorio.md` amplió los controles obligatorios: inventario de imágenes por nombre y tipo; dimensiones fuente/web y relación de aspecto; posición/alineación; ajuste de texto (en línea, cuadrado, arriba/abajo, salto, delante/detrás); escala, recorte y legibilidad; iconos funcionales en línea (Lock, Unlock, Check Engine, EPC); títulos y economía del lenguaje; navegación; metatexto, menciones innecesarias a fuentes y aclaraciones redundantes.
- Cada hallazgo gráfico/editorial debe incluir módulo/apartado, ubicación web, referencia PDF/Word, recurso, dimensiones, proporción, posición, alineación, ajuste de texto, viewport, impacto, estado y recomendación. Datos no disponibles deben declararse como tales, nunca estimarse.
- QA-VIS-034: el título web 1.3 es más extenso que los títulos fuente combinados; revisar economía del lenguaje. Se registran como metatexto a revisar las frases finales de 1.3 («Esta sección funciona como guía…») y 1.4 («Los términos describen actividades generales…»), que describen la distribución editorial del manual y no enseñan conceptos operativos.
- Referencias concretas como «Consultar el M5» se mantienen como referencias potencialmente útiles, no se clasifican automáticamente como metatexto.
- En el tramo M1 no se identificaron Lock/Unlock/Check Engine/EPC en línea; los triángulos warning son iconos de aviso independientes. Inventario de esos iconos obligatorio en módulos posteriores donde aparezcan.
- Navegación M1: etiquetas y acordeones presentes; el destino/interacción del índice global queda pendiente de validación funcional. M1 sigue abierto y M2 bloqueado.


### Corrección de trazabilidad de fuentes M1 (2026-12-07)
- Confirmado mediante árbol Git recursivo que los originales sí existen en la rama: `documentos/Manual Borrador.pdf` y `documentos/fuentes/Manual Borrador.pdf` (13,957,866 bytes; blob 2fb4f9e…), y `documentos/fuentes/Manual Borrador_parte I.docx` (2,213,477 bytes; blob 49f85292…).
- Corregir interpretación previa: la búsqueda en Library no los encontró, pero eso no significa que falten del repositorio. La tarea pendiente es obtener sus bytes/renderizados en entorno local para comparar PDF pp.5–8 y Word párrs.109–182. El conector actual rechaza PDF binario como UTF-8 y no habilitó descarga raw.
- No pedir intervención al responsable. Continuar buscando un método automatizado/local usando los documentos versionados. Sin cambios al manual ni fuentes.


### MAN-QA-VISUAL-FUNCIONAL-002 — aclaración editorial e iconográfica del responsable (2026-12-07)

- **Rótulos de imágenes:** no deben aparecer en el manual web títulos/subtítulos como «Imágenes para referencia visual» ni expresiones equivalentes. Todas las imágenes del repositorio son por naturaleza referencias visuales; el rótulo es innecesario y debe retirarse en una fase posterior autorizada. No retirar imágenes ni pies que describan contenido técnico. Durante la auditoría, localizar y registrar las apariciones sin editarlas.
- **Triángulo amarillo:** nota importante que requiere atención del técnico/usuario, pero que no implica por sí misma daño al sistema eléctrico si se ignora.
- **Triángulo rojo:** advertencia cuyo incumplimiento u omisión puede causar daños al sistema eléctrico del vehículo.
- Recursos identificados: `assets/images/warning_icon.png` (amarillo, verificado visualmente) y `assets/images/warning_icon1.png` (segundo recurso, categoría roja según el criterio del responsable).
- **Lock/Unlock:** recursos independientes `assets/images/m7_sleep_mode_locks.png` y `assets/images/m7_sleep_mode_unlocks.png`. Usar cada imagen solo para su función; no compartir una misma imagen entre ambos iconos ni sustituirlos por genéricos.
- Incorporar estos controles al recorrido de todos los módulos. Registrar archivo, contexto, ubicación, tamaño, proporción, alineación y presentación responsive. No realizar cambios productivos en esta fase.
- QA-VIS-032 debe reevaluarse semánticamente con el criterio amarillo/rojo; no dar por hecho que ambos avisos de M1 requieren el mismo nivel.


### MAN-QA-VISUAL-FUNCIONAL-002 — QA-VIS-036, primer inventario iconográfico transversal (2026-12-07)

- Recorrido estático de M1–M12: no se encontró el rótulo literal «Imágenes para referencia visual». Se localizaron expresiones descriptivas «Referencia visual» en pies de figura M4/M7 y un texto introductorio específico de variante GV58LAU en M7; distinguir encabezados redundantes de pies que aportan identificación técnica.
- Los pies que identifican calibre, componente, ubicación o procedimiento no se deben retirar por contener la frase «referencia visual» si aportan contexto técnico. La prohibición se dirige al rótulo genérico que anuncia que las imágenes son para referencia visual.
- Triángulo amarillo observado en M1 y M3; triángulo rojo (warning_icon1.png) observado en M2–M9. Clasificar cada bloque por consecuencia técnica: amarillo para nota importante que requiere atención; rojo cuando ignorar la advertencia puede dañar el sistema eléctrico. Las palabras «precaución» o «importante» por sí solas no deciden el color.
- Lock/Unlock en M7 se corresponden correctamente en HTML: línea 239 usa m7_sleep_mode_locks.png para cierre; línea 343 usa m7_sleep_mode_unlocks.png para apertura. La figura compuesta m7_bloqueo_seguros_iconos.png es independiente.
- QA-VIS-032 requiere clasificación contextual de los dos avisos M1. La inspección estática no sustituye revisión renderizada de tamaño/alineación responsive. Sin cambios productivos.

 
### Prioridad principal — comparación visual de fuentes PDF/Word contra el manual web

- La validación visual renderizada es el trabajo prioritario de cada módulo. Cotejar páginas fuente y web lado a lado para contenido, imágenes, orden, ubicación, escala, proporción, recorte, alineación, pies, títulos, tablas y flujo del texto.
- HTML/CSS, texto extraído e inventarios solo sirven como apoyo; no sustituyen el cotejo visual.
- No detenerse ante un bloqueo de acceso/renderizado: probar alternativas técnicas en la misma sesión. Documentar en auditoría y checkpoint la causa, solución, herramientas, comandos, rutas y limitaciones para que la siguiente sesión reutilice el procedimiento.
- Se creó `.github/workflows/qa-source-visual-m1.yml` para renderizar PDF pp.5–8 y páginas Word relacionadas con párrafos 109–182. Ejecución #47890510692 pendiente de finalizar/inspeccionar.
- M1 continúa abierto hasta cotejar visualmente las fuentes con capturas web. M2 no debe comenzar antes de cerrar M1.


### MAN-QA-VISUAL-FUNCIONAL-002 — QA-VIS-038 / desbloqueo de render M1 (2026-12-07)
- Se inspeccionó el log del run 47890510692. El render PDF se ejecutó; la etapa DOCX falló porque python-docx validó todo el paquete y encontró CRC defectuoso en `word/media/image5.png`.
- HEAD posterior c63ba8b ya sustituye python-docx por lectura XML directa de `word/document.xml` con zipfile/lxml; ese cambio no había sido probado porque el run anterior se ejecutó en el commit precedente.
- Se ajusta el disparador del workflow para que el checkpoint documental active la versión corregida. Próximo: ejecutar y descargar artefacto; comparar páginas fuente renderizadas con capturas web M1. No declarar PASS hasta cotejo visual real.
- **Estado:** ABIERTA. M1 no cerrado; M2 bloqueado. Sin cambios productivos.


### MAN-QA-VISUAL-FUNCIONAL-002 — QA-VIS-039 / cotejo visual M1 introducción y Parte I (2026-12-07)
- Render fuente completado: PDF pp.5–8 (1224×1584 px) y Word Parte I páginas 6–9 (1102×1426 px); LibreOffice convirtió el DOCX y PyMuPDF produjo PNG/TXT y mapa de párrafos.
- Run 47893102337/job 146888333452 SUCCESS; artifact 16091319603 `qa-source-render-m1`. Web cotejada con capturas M1 1440 px y 390 px del artifact `qa-visual-manual-303`/run 47858867300.
- Se confirma presencia del bloque introductorio, presaberes, competencias y glosario al final. No hay figuras didácticas fuente en PDF pp.5–8/Word párrs.109–182; triángulos web son iconos, no sustitutos de figuras.
- Diferencias existentes QA-VIS-002/003/004/034 quedan sustentadas con evidencia visual: «Triangulación» vs «Trilateración», ampliaciones de presaberes, título 1.3 más extenso y glosario web en tabla con siete entradas adicionales y definiciones que requieren cotejo.
- **Estado:** este bloque visual queda cotejado; M1 NO está cerrado. Siguiente: render y cotejo visual de 1.2.1–1.2.10 contra PDF pp.7, 32–33 y DOCX Partes III/VI/VII en rangos registrados en QA-VIS-039. M2 sigue bloqueado. Sin cambios productivos.


### MAN-QA-VISUAL-FUNCIONAL-002 — preparación del render M1 1.2
- El workflow separado no inició ejecución en el primer push; se integró el job como segundo job de `.github/workflows/qa-source-visual-m1.yml`, que ya tiene ejecución exitosa comprobada.
- Fuentes previstas: PDF pp.32–33; Parte III párrs.53–64,106–107,204–217,241–259; Parte VI 108–170; Parte VII 159–163,209–210,825–877,1072–1075,1222–1230,1266–1291.
- El siguiente commit documental activa el flujo combinado. No cerrar M1 ni comenzar M2 hasta comparar las páginas renderizadas con la web.


### MAN-QA-VISUAL-FUNCIONAL-002 — QA-VIS-040 / fuentes visuales M1 1.2
- Render de fuentes completado: PDF pp.32–33; Parte III páginas Word 3,4,6,12,13,16,17; Parte VI 5–8; Parte VII 8,9,33,34,35,37,47,50,51,56,57,58. Run 47894752310 SUCCESS; artifact 16094590575 `qa-source-render-m1-electrical`.
- Las figuras de baterías (PDF p.33/Parte III p.4), cableado, empalmes, relés, fusibles y alternador se clasificaron por su contexto operativo/preinstalación/diagnóstico; no se trasladan a M1 por semejanza temática. QA-VIS-040 documenta páginas y justificación.
- La tabla 1.2.10 a 390 px confirma QA-VIS-033: tres columnas comprimidas y texto excesivamente fragmentado. El glosario móvil requiere revisión de legibilidad adicional.
- **Estado:** M1 abierto. Siguiente: terminar revisión visual responsive de tablas/avisos, clasificación semántica de triángulos, navegación e interacción de acordeones; consolidar todos los hallazgos de M1 antes de iniciar M2. Sin cambios productivos.


## P0 — MAN-DEV-BLOCKER-LOG-001: registro de bloqueos y continuidad operativa
- **Estado:** norma incorporada y registro inicial creado.
- **Documento:** documentos/gestion/Registro_bloqueos_y_metodos_resolucion.md.
- **Requisito:** no detener la ejecución por fallas de conexión, comunicación, herramienta, servicio, renderizador o permiso; diagnosticar, probar alternativas verificables, continuar actividades independientes y registrar el método que resolvió el problema. Si persiste, dejarlo como bloqueo concreto sin paralizar el proyecto ni simular éxito.
- **Norma actualizada:** Normas_repositorio.md. NORMAS_DESARROLLO.md no se modifica porque contiene una prohibición expresa de edición.
- **Incidentes iniciales:** BLK-001 CRC DOCX resuelto con extracción XML directa + LibreOffice/PyMuPDF; BLK-002 workflow no disparado resuelto integrando el job al workflow conocido; BLK-003 README.md ausente resuelto usando README.txt; BLK-004 protección de ramas API false permanece parcial, sin modificar main.
- **Mantenimiento:** registro acumulativo; actualizar tarea, changelog y checkpoint en cada nuevo incidente y commit.

### MAN-QA-VISUAL-FUNCIONAL-002 — continuación M1 tras registrar bloqueos
- Se inspeccionó modulos/modulo1.html: el aviso «REGLA DE FUSIBLES» usa warning_icon.png amarillo y prescribe «Use siempre Add-a-Fuse»; la validez técnica universal permanece cuestionada en QA-VIS-024.
- El aviso «Importante: la ubicación no es universal» también usa el triángulo amarillo. Su texto exige confirmar el diagrama antes de intervenir; clasificar definitivamente el nivel de advertencia según la consecuencia técnica, sin cambiar el icono durante auditoría.
- La tabla 1.2.10 sigue en tres columnas y wrapper .table-scroll; el defecto responsive a 390 px está confirmado en QA-VIS-033. El glosario mantiene observación de legibilidad móvil.
- **Siguiente:** terminar clasificación semántica de los avisos, revisión visual/funcional de acordeones y navegación, y validación de contenido QA-VIS-024/025. M1 permanece abierto; M2 bloqueado.


### MAN-QA-VISUAL-FUNCIONAL-002 — continuación M1: cotejo visual y clasificación contextual (2026-12-07)
- **QA-VIS-042:** inspeccionados directamente los renders fuente PDF p.33 y Word Parte III p.4. Ambos presentan dos diagramas (serie/paralelo) y dos fotografías reales en el mismo orden y composición. Corresponden al bloque operativo de preinstalación «Verificación del Sistema de Baterías», no a la explicación general M1 1.2.4. No duplicar en M1; confirmar su destino y presentación en M3.
- **QA-VIS-043:** Word Parte VII p.56 muestra «2.5.7. Diagnóstico del sistema de carga y del alternador» con lista de causas y medición; PDF consolidado pp.32–33 no presenta ese desarrollo. M1 1.2.5 es introductorio y remite diagnóstico al módulo correspondiente. Se mantiene QA-VIS-025 por prevalencia documental y cotejo del módulo de destino.
- **QA-VIS-044:** el aviso de ubicación no universal requiere triángulo rojo porque omitir la consulta del diagrama antes de intervenir puede dañar el circuito; hoy usa amarillo. La regla «Use siempre Add-a-Fuse» queda sin clasificación hasta validar técnicamente su alcance y consecuencia (QA-VIS-024).
- **Restricción:** auditoría observacional; no se modificaron módulos, estilos, scripts, iconos ni documentos fuente. M1 abierto; M2 no inicia hasta cerrar M1.


### MAN-QA-VISUAL-FUNCIONAL-002 — QA-VIS-045, navegación automatizada M1
- Run 47858867300 / artifact 16076068382: 230/230 PASS.
- Verificados deep link M1, hash, apertura del acordeón destino, ubicación activa, retorno al índice, Enter/Espacio, autoavance contextual y ausencia de errores JS en escenarios ensayados.
- No se da por probado el seguimiento del panel lateral durante scroll manual (QA-VIS-001) ni la apertura/cierre manual de los cuatro acordeones en todos los viewports. M1 permanece abierto.


### MAN-QA-VISUAL-FUNCIONAL-002 — QA-VIS-046, revisión de reporte responsive transversal
- Run 47858867300, job 146767196119, artifact 16077667877: 149 ejecuciones, FAIL, 34 incidencias.
- M1 no registra fallos de HTTP, overflow global, imágenes rotas, alt ausente ni JS; QA-VIS-033 sigue confirmado por la compresión visual de tabla 1.2.10 y aviso de scroll sin scroll real.
- M4: dos figuras horizontales fuera de la expectativa fija de 260 px; pendiente cotejo fuente.
- M7: grupos de imágenes con diferencia de alineación de 11 px, imágenes de alturas/proporciones distintas y seis iframes frente a cuatro esperados; pendiente cotejo fuente y validación de duplicaciones.
- M11: tres figuras ST-907 visibles/cargadas en web frente a expectativa de dos del script; pendiente cotejo con documento complementario.
- No tratar las 34 incidencias como defectos confirmados ni modificar recursos/código. M1 sigue abierto y mantiene prioridad secuencial.


### MAN-QA-VISUAL-FUNCIONAL-002 — QA-VIS-047, accesibilidad automatizada M1
- Run 47858867300/job 146767195828, artifact 16077167032: M1 390/1366 px, HTTP 200, 0 violaciones axe-core, 0 incomplete.
- Se registra PASS automatizado; no sustituye revisión manual de lector de pantalla, contenido alternativo ni navegación completa. M1 permanece abierto.


### MAN-QA-VISUAL-FUNCIONAL-002 — QA-VIS-048, cotejo visual M1 1.3 y 1.4
- PDF pp.7–8, Word Parte I pp.8–9 y capturas web 390/1440 px inspeccionadas visualmente.
- 1.3: siete competencias y orden general conservados; se confirman diferencias de contenido ya registradas en QA-VIS-002, más párrafo introductorio/cierre editorial adicionales. Sin figuras fuente omitidas.
- 1.4: fuente presenta doce definiciones numeradas; web usa tabla de dos columnas y añade términos complementarios. Se confirman las pérdidas/cambio terminológico de QA-VIS-003. En móvil la tabla es alta y estrecha, sin recorte lateral observado.
- Sin cambios productivos. M1 continúa abierto.


### MAN-QA-VISUAL-FUNCIONAL-002 — QA-VIS-049, cotejo visual M1 presaberes
- PDF p.6, Word Parte I p.7 y capturas web 390/1440 px inspeccionadas.
- Los cuatro apartados 1.1.1–1.1.4 conservan el orden; 1.1.2 pasa de dos viñetas fuente a tres bloques explicativos web y cambia «Triangulación» por «Trilateración y cálculo de posición». La fuente explicita altitud y la web no la incluye en la frase revisada.
- QA-VIS-004 permanece abierto para validación técnica; no se cambió contenido ni código.


### MAN-QA-VISUAL-FUNCIONAL-002 — QA-VIS-050, cotejo visual M1 1.2.1–1.2.10
- [x] Inspeccionar visualmente renders PDF pp.32–33 y Word Parte III pp.3,4,6,12,13,16,17; Parte VI pp.5–8; Parte VII pp.8,9,33–35,37,47,50,51,56–58.
- [x] Comparar los apartados 1.2.1–1.2.10 con la captura Chromium móvil 390 px y referencia escritorio 1440 px.
- [x] Distinguir introducción conceptual web de procedimientos fuente: batería (preinstalación), fusibles, relé, arnés, alimentación y diagnóstico; no declarar figuras omitidas por mera semejanza temática.
- [x] Confirmar en la captura móvil la tabla 1.2.10 con palabras fragmentadas, filas altas y aviso de desplazamiento sin scroll interno real; conservar QA-VIS-033 como hallazgo activo.
- [ ] En fase de auditoría de cada módulo destino, cotejar las figuras de baterías (M3), conexiones/arnés y relé (módulo de instalación), fusibles/herramientas y diagnóstico de alternador (módulo correspondiente), verificando orden, proporción, pies y contexto.
- [ ] Mantener QA-VIS-024 pendiente de validación técnica de «Use siempre Add-a-Fuse»; el cotejo visual no valida universalidad.
- **Estado:** QA-VIS-050 registrado. M1 abierto; M2 bloqueado. Sin cambios productivos.


### MAN-QA-VISUAL-FUNCIONAL-002 — QA-VIS-051, introducción general M1
- [x] Comparar visualmente PDF p.5 y Word Parte I p.6 con capturas web M1 390/1440 px.
- [x] Confirmar que los cuatro párrafos conservan contenido y orden; identificar «Propósito del manual» como subtítulo editorial adicional.
- [x] Registrar fragmentación visual de palabras mediante guiones en cortes de línea, especialmente en móvil; no se observa pérdida de párrafos en el tramo.
- [ ] Verificar el patrón en otros anchos durante la siguiente revisión visual; mantener como hallazgo de legibilidad, sin modificar CSS ni contenido durante auditoría.
- **Estado:** QA-VIS-051 registrado. Solo hallazgos; sin cambios productivos.


- [x] Ampliar QA-VIS-051 con inspección visual de 320/360/390/430/768/1024/1440 px; confirmar patrón de palabras fragmentadas en los siete anchos, más notorio en 320/360 px.


### MAN-QA-VISUAL-FUNCIONAL-002 — QA-VIS-052, fuente HTML convertida del PDF
- [x] Localizar la fuente en la ruta real `documentos/fuentes/manual/manual.html` y verificar 115 páginas HTML más 115 PNG asociados.
- [x] Verificar visualmente PNG de portada y páginas con imágenes (p.1, p.9–10) y comprobar que p.5–8 tienen texto como capa HTML aunque el PNG esté casi blanco.
- [x] Registrar mapeo inicial de páginas originales: p.5 introducción; p.6 presaberes; p.7 conocimientos; p.8 términos; p.9 inicio de Parte II.
- [x] Incorporar la fuente como referencia visual de ubicación/orden de imágenes y contenido, sin copiar su diseño ni sustituir el manual web actual.
- [ ] Continuar cotejo M1 sección por sección con las capas de texto y PNG de la página fuente correspondiente.
- **Restricción vigente:** auditoría observacional; registrar hallazgos únicamente. No resolver código ni modificar producción.


### QA-VIS-053 — jerarquía y numeración del HTML fuente frente a M1
- [x] Comparar visualmente/textualmente las capas HTML y páginas PNG fuente 6–8 con las secciones web equivalentes.
- [x] Registrar correspondencias: fuente 1.1–1.4 frente a web 1.1.1–1.1.4; fuente 2.1 (siete competencias) frente a web 1.3; fuente «3. Términos...» frente a web 1.4.
- [x] Verificar que las páginas fuente 5–8 no incluyen figuras de contenido; no registrar imágenes omitidas en estos apartados. Página 9 incluye cuatro GPS rotulados y se reserva para auditoría de Parte II.
- [x] Verificar que las dos rutas del PDF consolidado apuntan al mismo blob SHA; no constituyen versiones independientes.
- [x] Reconsultar evidencia QA-VIS-049: PDF p.6 y Word Parte I p.7 confirman temas y secuencia, pero no consignan en el registro la numeración individual.
- [ ] Determinar prevalencia de numeración solo con evidencia explícita de los renders PDF/Word; mientras tanto, conservar la diferencia como observación HTML-web y no afirmar discrepancia confirmada PDF/Word. No renumerar ni corregir durante auditoría.
- **Estado:** hallazgo de estructura/numeración abierto; sin cambios productivos.


### MAN-QA-VISUAL-FUNCIONAL-002 — continuación M1 / QA-VIS-054 (2026-12-07)
- **Avance:** cotejo complementario de 1.2.8–1.2.10 con páginas 5–9 de `documentos/fuentes/manual/manual.html` y revisión estática de `modulos/modulo1.html`/CSS.
- **Resultado:** 1.2.8–1.2.10 son ampliaciones editoriales web sin bloque/figuras equivalentes en páginas fuente 5–8. La página 9 pertenece a Parte II; sus cuatro dispositivos no deben moverse a M1. QA-VIS-033 permanece confirmado para la tabla 1.2.10; QA-VIS-024 y QA-VIS-044 siguen abiertos por clasificación técnica de avisos.
- **Limitación:** no se generó nueva captura de navegador ni se probó scroll manual; se reutiliza evidencia renderizada registrada en QA-VIS-033/050. No se declara cierre visual ni funcional de M1.
- **Siguiente:** completar pendientes de M1 QA-VIS-001/002/003/004/024/025/029/033/034/044 y controles manuales Beta. No iniciar M2 antes de resolver el cierre secuencial de M1.
